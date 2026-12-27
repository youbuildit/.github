"""Build the overview and checksums from the local brand sources."""

import argparse
import base64
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent
TOKENS = json.loads((ROOT / "tokens.json").read_text())
C = TOKENS["colors"]


@lru_cache(maxsize=8)
def font_at(weight):
    return instantiateVariableFont(TTFont(ROOT / "fonts/GeistVF.woff"), {"wght": weight})


def text(value, x, y, size, color=None, weight=500, max_width=None):
    font = font_at(weight)
    glyphs = font.getGlyphSet()
    pen = SVGPathPen(glyphs)
    scale = size / font["head"].unitsPerEm
    start = x
    for char in value:
        name = font.getBestCmap()[ord(char)]
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += font["hmtx"][name][0] * scale
    if max_width is not None and x - start > max_width:
        raise ValueError(f"Lettering exceeds its panel: {value}")
    return f'<path fill="{color or C["foreground"]}" d="{pen.getCommands()}"/>'


def rect(x, y, width, height, fill, radius=0):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}"/>'


def line(x1, y1, x2, y2, color=None):
    return f'<path d="M{x1} {y1}H{x2}" stroke="{color or C["rule"]}"/>' if y1 == y2 else f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color or C["rule"]}"/>'


def image(name, x, y, width, height):
    data = base64.b64encode((ROOT / name).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{width}" height="{height}" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{data}"/>'


def identity(x, y, size=36):
    return image("avatar.png", x, y, size, size) + text(TOKENS["name"], x + size + 14, y + size * .7, 22, weight=600)


def overview():
    body = rect(0, 0, 1600, 1120, "#202123")
    width, height = 504, 336
    for row in range(3):
        for col in range(3):
            x, y = 28 + col * 520, 36 + row * 352
            panel = rect(0, 0, width, height, C["background"])
            number = row * 3 + col
            panel += text("0" + str(number + 1) + " / " + TOKENS["panelLabels"][number], 24, 30, 11, C["muted"], 500)
            if number == 0:
                panel += image("avatar.png", 24, 77, 96, 96)
                panel += text(TOKENS["name"], 24, 222, 30, weight=600, max_width=456)
                panel += text(TOKENS["concept"], 24, 282, 15, C["primary"], 500, 456)
            elif number == 1:
                panel += image("source/hero.png", 20, 47, 464, 270)
            elif number == 2:
                panel += image("social-preview.png", 20, 65, 464, 244)
            elif number == 3:
                for i, value in enumerate(TOKENS["headline"]):
                    panel += text(value, 24, 141 + i * 52, 39, weight=550, max_width=456)
                panel += text(TOKENS["audience"], 24, 282, 15, C["muted"], 400, 456)
            elif number == 4:
                for i, (name, color) in enumerate(C.items()):
                    swatch_col, swatch_row = i % 4, i // 4
                    sx, sy = 24 + swatch_col * 117, 65 + swatch_row * 125
                    panel += rect(sx, sy, 105, 64, color, 5)
                    # A swatch in the panel's own color is invisible without an edge.
                    if color == C["background"]:
                        panel += f'<rect x="{sx + .5}" y="{sy + .5}" width="104" height="63" rx="4.5" fill="none" stroke="{C["muted"]}"/>'
                    panel += text(name.upper(), sx, sy + 84, 10, C["muted"])
                    panel += text(color.upper(), sx, sy + 102, 11)
            elif number == 5:
                panel += text("Geist", 24, 146, 72, weight=550)
                panel += text("Aa Bb Cc 012345", 24, 205, 27, C["primary"])
                panel += text("Clear headings. Short labels.", 24, 268, 15, C["muted"])
                panel += text("Outlined exports. Licensed source.", 24, 295, 15, C["muted"])
            elif number == 6:
                panel += rect(58, 70, 390, 218, C["surface"], 12)
                panel += image("avatar.png", 83, 92, 60, 60)
                panel += text(TOKENS["name"], 83, 195, 24, weight=600, max_width=340)
                panel += line(83, 223, 420, 223, C["primary"])
                panel += text(TOKENS["cardLabel"], 83, 255, 13, C["primary"])
            elif number == 7:
                for i, value in enumerate(TOKENS["principles"]):
                    panel += text("0" + str(i + 1), 24, 106 + i * 76, 12, C["primary"])
                    panel += text(value, 62, 110 + i * 76, 23, max_width=418)
                    panel += line(24, 137 + i * 76, 480, 137 + i * 76)
            elif number == 8:
                for i, value in enumerate(TOKENS["applications"]):
                    panel += rect(24, 68 + i * 71, 456, 52, C["surface"], 8)
                    panel += text(value, 42, 101 + i * 71, 17, max_width=420)
            body += f'<g transform="translate({x} {y})">{panel}</g>'
    return body


def write_svg(destination, name, body, width, height, title):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title>{body}</svg>\n'
    (destination / (name + ".svg")).write_text(svg)
    rendered = subprocess.run(["rsvg-convert", "--width", str(width), "--height", str(height)], input=svg.encode(), capture_output=True, check=True)
    (destination / (name + ".png")).write_bytes(rendered.stdout)


def export(destination):
    write_svg(destination, "brand-overview", overview(), 1600, 1120, TOKENS["name"] + " brand system: " + TOKENS["concept"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as temporary:
            export(Path(temporary))
            for path in Path(temporary).iterdir():
                if path.read_bytes() != (ROOT / path.name).read_bytes():
                    raise SystemExit(f"Stale export: {path.name}")
        print("Brand overview matches its sources.")
    else:
        export(ROOT)
        assets = ["avatar.png", "banner.webp", "banner.png", "banner-phone.webp", "banner-phone.png", "social-preview.png",
                  "brand-overview.svg", "brand-overview.png", "fonts/GeistVF.woff", "fonts/OFL.txt", "source/hero.png",
                  "source/prompt.txt", "source/draw.html", "source/scene.js", "source/stills.mjs", "source/render.mjs", "tokens.json"]
        manifest = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in assets}
        (ROOT / "checksums.json").write_text(json.dumps(manifest, indent=2) + "\n")
