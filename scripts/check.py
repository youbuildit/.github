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
png = (brand / "social-preview.png").read_bytes()
if png[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", png[16:24]) != (1200, 630):
    raise SystemExit("Social preview must be a 1200 x 630 PNG.")
if len(png) >= 1_000_000:
    raise SystemExit("Social preview exceeds the 1 MB sharing budget.")
svg = ElementTree.parse(brand / "social-preview.svg")
if svg.find("{http://www.w3.org/2000/svg}title") is None:
    raise SystemExit("Social SVG needs a title.")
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
print(f"Validated {len(manifest)} assets, social dimensions, size, SVG title, and local links.")
