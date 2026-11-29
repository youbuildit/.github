"""Build the preview and overview from the local brand sources."""

import argparse
import base64
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from xml.sax.saxutils import escape
from xml.etree import ElementTree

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


def technology_marks(x, y, gap, size=24):
    body = ""
    for index, technology in enumerate(TOKENS["technologies"]):
        icon = ElementTree.parse(ROOT / "icons" / (technology["slug"] + ".svg")).getroot()
        paths = "".join(ElementTree.tostring(child, encoding="unicode") for child in icon if child.tag.endswith("}path"))
        left = x + index * gap
        body += f'<g transform="translate({left} {y}) scale({size / 24})" fill="{C["foreground"]}">{paths}</g>'
        body += text(technology["name"], left + size + 9, y + size * .72, 12, C["muted"], 500)
    return body


def preview():
    colors = TOKENS["colors"]
    logo = base64.b64encode((ROOT / "avatar.png").read_bytes()).decode()
    body = f'<rect width="1200" height="630" fill="{colors["background"]}"/>'
    body += f'<image x="64" y="48" width="48" height="48" href="data:image/png;base64,{logo}"/>'
    body += text(TOKENS["name"], 130, 82, 29, colors["foreground"], 600)
    body += text("LEARN BY MAKING THE REAL THING", 710, 79, 12, colors["muted"], 500)
    for index, value in enumerate(TOKENS["headline"]):
        body += text(value, 58, 223 + index * 96, 86, colors["foreground"], 600)
    body += text("Real projects.", 878, 184, 22, colors["foreground"], 500)
    body += text("Your language.", 878, 216, 22, colors["foreground"], 500)
    body += text("Your pace.", 878, 248, 22, colors["foreground"], 500)
    projects = [(64, "01 / COMMAND LINE", "cat  /  grep  /  wc", "Small tools. Real behavior."),
                (428, "02 / DATA", "JSON  /  CSV", "Parse it. Understand it."),
                (792, "03 / NETWORKING", "HTTP  /  web server", "Build the request path.")]
    for x, label, name, detail in projects:
        body += f'<rect x="{x}" y="385" width="344" height="155" rx="4" fill="#F5F7F2"/>'
        body += f'<path d="M{x + 24} 431h296" stroke="#CEDBCF"/>'
        body += text(label, x + 24, 415, 11, "#26754E", 600)
        body += text(name, x + 24, 474, 24, "#10251E", 600)
        body += text(detail, x + 24, 509, 15, "#466653", 400)
    body += technology_marks(64, 563, 160)
    body += text("github.com/youbuildit", 941, 587, 14, colors["foreground"], 500)
    return body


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
                panel += '<g transform="translate(20 65) scale(.386)">' + preview() + '</g>'
            elif number == 3:
                for i, value in enumerate(TOKENS["headline"]):
                    panel += text(value, 24, 141 + i * 52, 39, weight=550, max_width=456)
                panel += text(TOKENS["audience"], 24, 282, 15, C["muted"], 400, 456)
            elif number == 4:
                for i, (name, color) in enumerate(C.items()):
                    swatch_col, swatch_row = i % 4, i // 4
                    sx, sy = 24 + swatch_col * 117, 65 + swatch_row * 125
                    panel += rect(sx, sy, 105, 64, color, 5)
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
    write_svg(destination, "social-preview", preview(), 1200, 630, TOKENS["name"] + ". " + " ".join(TOKENS["headline"]))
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
        print("Preview and brand overview match their sources.")
    else:
        export(ROOT)
        assets = ["avatar.png", "social-preview.svg", "social-preview.png", "brand-overview.svg", "brand-overview.png", "fonts/GeistVF.woff", "fonts/OFL.txt", "source/hero.png", "source/prompt.txt", "tokens.json", "icons/LICENSE.md"]
        assets += ["icons/" + technology["slug"] + ".svg" for technology in TOKENS["technologies"]]
        manifest = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in assets}
        (ROOT / "checksums.json").write_text(json.dumps(manifest, indent=2) + "\n")
