"""Draw assets/icons/catalog-icons.jpg and catalog-flags.jpg from icons.json (labeled grids)."""
import json
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

root = Path(sys.argv[1] if len(sys.argv) > 1 else "assets/icons")
cat = json.loads((root / "icons.json").read_text())
z = zipfile.ZipFile(root / "icons.zip")
try:
    font = ImageFont.truetype("DejaVuSans.ttf", 15)
    head = ImageFont.truetype("DejaVuSans-Bold.ttf", 26)
except OSError:
    font = head = ImageFont.load_default()


def sheet(items, title, out, cols=12, cell=(170, 150), icon=72):
    rows = -(-len(items) // cols)
    W, H = cols * cell[0] + 40, rows * cell[1] + 90
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 22), title, fill=(29, 29, 26), font=head)
    for i, it in enumerate(items):
        x = 20 + (i % cols) * cell[0]
        y = 80 + (i // cols) * cell[1]
        ic = Image.open(z.open(it["file"])).convert("RGBA").resize((icon, icon), Image.LANCZOS)
        im.paste(ic, (x + (cell[0] - icon) // 2, y + 10), ic)
        label = it["name"][5:] if it["kind"] == "flag" else it["name"]
        tw = d.textlength(label, font=font)
        while tw > cell[0] - 8 and len(label) > 4:
            label = label[:-2] + "…"; tw = d.textlength(label, font=font)
        d.text((x + (cell[0] - tw) / 2, y + icon + 22), label, fill=(102, 102, 102), font=font)
    im.save(root / out, quality=88)
    print(out, len(items))


icons = [c for c in cat if c["kind"] == "icon" and not c["name"].endswith("-red")]
sheet(icons, f"Icons ({len(icons)}, each also as <name>-red)  ·  Lucide, ISC license", "catalog-icons.jpg")
flags = [c for c in cat if c["kind"] == "flag"]
sheet(flags, f"Flags ({len(flags)}, use flag-<country>)  ·  flag-icons, MIT license", "catalog-flags.jpg")
