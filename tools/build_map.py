"""Draw assets/world_map.png (gray dot map) and world_map.json from Natural Earth land (world-atlas, ISC).

    npm install world-atlas topojson-client
    node tools/land.js > land.geojson
    python tools/build_map.py land.geojson assets/
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

src, out = sys.argv[1], Path(sys.argv[2] if len(sys.argv) > 2 else "assets")
LON0, LON1, LAT0, LAT1 = -170.0, 190.0, 84.0, -58.0
W = 2400
H = int(W * (LAT0 - LAT1) / (LON1 - LON0))


def xy(lon, lat):
    if lon < LON0:
        lon += 360
    return ((lon - LON0) / (LON1 - LON0) * W, (LAT0 - lat) / (LAT0 - LAT1) * H)


g = json.load(open(src))
mask = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(mask)
feats = g["features"] if g["type"] == "FeatureCollection" else [g]
for f in feats:
    geom = f["geometry"]
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    for poly in polys:
        for k, ring in enumerate(poly):
            d.polygon([xy(lo, la) for lo, la in ring], fill=0 if k else 255)
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(img)
step, r = 17, 5.2
for yy in range(step // 2, H, step):
    for xx in range(step // 2, W, step):
        if mask.getpixel((xx, yy)):
            dd.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(190, 192, 196, 255))
img.save(out / "world_map.png")
json.dump({"lon0": LON0, "lon1": LON1, "lat0": LAT0, "lat1": LAT1, "w": W, "h": H}, open(out / "world_map.json", "w"))
print("map", W, H)
