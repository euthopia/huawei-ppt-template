"""Pack an icon set into one sprite image plus an index, for hosts that refuse archives
inside a skill (the Claude app allows no .zip and at most 200 files).

    python tools/build_sprite.py assets/icons            # reads icons.zip, writes icons-sprite.png/.json
    python tools/build_sprite.py assets/library/icons

hwppt.find_icon() reads icons.zip when present, otherwise the sprite. PNGs only; icons larger
than 512 px are scaled down to fit 512 px.
"""
import io
import json
import sys
import zipfile
from pathlib import Path

from PIL import Image

folder = Path(sys.argv[1])
MAX, WIDTH = 512, 4096
with zipfile.ZipFile(folder / "icons.zip") as z:
    items = []
    for n in sorted(z.namelist()):
        if n.lower().endswith(".png") and "/" not in n:
            im = Image.open(io.BytesIO(z.read(n))).convert("RGBA")
            im.thumbnail((MAX, MAX))
            items.append((n, im))
items.sort(key=lambda t: -t[1].height)            # shelf packing, tallest first
x = y = shelf = 0
boxes = {}
for n, im in items:
    if x + im.width > WIDTH:
        x, y, shelf = 0, y + shelf, 0
    boxes[n] = [x, y, im.width, im.height]
    x += im.width
    shelf = max(shelf, im.height)
sheet = Image.new("RGBA", (WIDTH, y + shelf), (0, 0, 0, 0))
for n, im in items:
    sheet.paste(im, tuple(boxes[n][:2]))
sheet.save(folder / "icons-sprite.png")
(folder / "icons-sprite.json").write_text(json.dumps(boxes, separators=(",", ":")), encoding="utf-8")
print(folder, len(boxes), "icons", sheet.size)
