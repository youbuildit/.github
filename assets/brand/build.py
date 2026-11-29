"""Export an organization banner with outlined type, technology marks and pixel art."""

import argparse
import base64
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


def text(value, x, y, size, color, weight=500):
    font = instantiateVariableFont(TTFont(ROOT / "fonts/GeistVF.woff"), {"wght": weight})
    glyphs = font.getGlyphSet()
    pen = SVGPathPen(glyphs)
    scale = size / font["head"].unitsPerEm
    for char in value:
        name = font.getBestCmap()[ord(char)]
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += font["hmtx"][name][0] * scale
    if x > 1136:
        raise ValueError(f"Lettering exceeds the safe margin: {value}")
    return f'<path fill="{color}" d="{pen.getCommands()}"/>'


def export(destination):
    colors = TOKENS["colors"]
    logo = base64.b64encode((ROOT / "avatar.png").read_bytes()).decode()
    body = f'<rect width="1200" height="630" fill="{colors["background"]}"/>'
    artwork = base64.b64encode((ROOT / "source/hero.png").read_bytes()).decode()
    body += f'<image x="606" y="30" width="570" height="570" href="data:image/png;base64,{artwork}"/>'
    body += f'<image x="58" y="40" width="56" height="56" href="data:image/png;base64,{logo}"/>'
    body += text(TOKENS["name"], 130, 77, 25, colors["foreground"], 600)
    for index, line in enumerate(TOKENS["headline"]):
        body += text(line, 58, 230 + index * 66, 48, colors["foreground"], 550)
    lines = TOKENS.get("descriptionLines", [TOKENS["descriptor"]])
    for index, line in enumerate(lines):
        body += text(line, 58, 352 + index * 27, 18, colors["muted"], 400)
    body += text("BUILT WITH", 58, 440, 10, colors["muted"], 500)
    for index, technology in enumerate(TOKENS["technologies"]):
        x = 58 + index * 120
        icon = ElementTree.parse(ROOT / "icons" / (technology["slug"] + ".svg")).getroot()
        paths = "".join(ElementTree.tostring(child, encoding="unicode") for child in icon if child.tag.endswith("}path"))
        body += f'<g transform="translate({x} 463) scale(1.2)" fill="{colors["muted"]}">{paths}</g>'
        body += text(technology["name"], x, 514, 11, colors["muted"], 400)
    title = escape(TOKENS["name"] + ". " + " ".join(TOKENS["headline"]))
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" role="img" aria-labelledby="title"><title id="title">{title}</title>{body}</svg>\n'
    (destination / "social-preview.svg").write_text(svg)
    result = subprocess.run(["rsvg-convert", "--width", "1200", "--height", "630"], input=svg.encode(), capture_output=True, check=True)
    (destination / "social-preview.png").write_bytes(result.stdout)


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
        print("Brand exports match their sources.")
    else:
        export(ROOT)
        assets = ["avatar.png", "social-preview.svg", "social-preview.png", "fonts/GeistVF.woff", "fonts/OFL.txt", "source/hero.png", "icons/LICENSE.md"]
        assets += ["icons/" + technology["slug"] + ".svg" for technology in TOKENS["technologies"]]
        manifest = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in assets}
        (ROOT / "checksums.json").write_text(json.dumps(manifest, indent=2) + "\n")
