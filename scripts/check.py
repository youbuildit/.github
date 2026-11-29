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
for name, dimensions in [("social-preview", (1200, 630)), ("brand-overview", (1600, 1120))]:
    png = (brand / (name + ".png")).read_bytes()
    if png[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", png[16:24]) != dimensions:
        raise SystemExit(f"Incorrect dimensions for {name}: expected {dimensions}")
    if name == "social-preview" and len(png) >= 1_000_000:
        raise SystemExit("Social preview exceeds the 1 MB sharing budget.")
    svg = ElementTree.parse(brand / (name + ".svg"))
    title = svg.find("{http://www.w3.org/2000/svg}title")
    if title is None or not title.text:
        raise SystemExit(f"{name} SVG needs a title.")
    if svg.findall(".//{http://www.w3.org/2000/svg}text"):
        raise SystemExit(f"{name} SVG lettering must be outlined.")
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
print(f"Validated {len(manifest)} assets, preview and overview dimensions, sharing size, SVG titles, outlined type, and local links.")
