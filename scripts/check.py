"""Check distributed profile images, checksums, and local Markdown links."""

import hashlib
import json
from pathlib import Path
import re
import struct
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
brand = ROOT / "assets/brand"
manifest = json.loads((brand / "checksums.json").read_text())
for name, digest in manifest.items():
    path = brand / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Asset checksum differs: {name}")


def png_size(data):
    return struct.unpack(">II", data[16:24]) if data[:8] == b"\x89PNG\r\n\x1a\n" else None


def webp_size(data):
    # An animated WebP opens with a VP8X chunk holding the canvas size, less one, in 24 bits each.
    if data[:4] != b"RIFF" or data[8:16] != b"WEBPVP8X":
        return None
    return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1


for name, dimensions in [
    ("banner.png", (1692, 818)),
    ("banner.webp", (1692, 818)),
    ("banner-phone.png", (960, 915)),
    ("banner-phone.webp", (896, 854)),
    ("social-preview.png", (1200, 630)),
    ("brand-overview.png", (1600, 1120)),
]:
    data = (brand / name).read_bytes()
    if (png_size if name.endswith(".png") else webp_size)(data) != dimensions:
        raise SystemExit(f"Incorrect dimensions for {name}: expected {dimensions}")
    # The overview is a repository page's picture; the others load for every visitor or shared link.
    if name != "brand-overview.png" and len(data) >= 1_000_000:
        raise SystemExit(f"{name} exceeds the 1 MB page and sharing budget.")
svg = ElementTree.parse(brand / "brand-overview.svg")
title = svg.find("{http://www.w3.org/2000/svg}title")
if title is None or not title.text:
    raise SystemExit("brand-overview SVG needs a title.")
if svg.findall(".//{http://www.w3.org/2000/svg}text"):
    raise SystemExit("brand-overview SVG lettering must be outlined.")
for path in ROOT.rglob("*.md"):
    content = path.read_text()
    links = re.findall(r"\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)", content)
    links = [link[1:-1] if link.startswith("<") else link for link in links]
    links += re.findall(r'src="([^\"]+)"', content)
    for link in links:
        if ":" not in link and not link.startswith("#"):
            target = path.parent / link.split("#")[0]
            if not target.exists():
                raise SystemExit(f"Missing local link in {path.relative_to(ROOT)}: {link}")
    if any(line.rstrip() != line for line in content.splitlines()):
        raise SystemExit(f"Trailing whitespace in {path.relative_to(ROOT)}")
print(f"Validated {len(manifest)} assets, image dimensions and weights, the overview's title and outlined type, and local links.")
