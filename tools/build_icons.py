"""Render the icon set into ./icons (then zip into assets/icons/icons.zip).

    npm install lucide-static flag-icons
    python tools/build_icons.py [node_modules]
"""
import json, os, re, io, sys, zipfile
import cairosvg
from PIL import Image, ImageDraw
NM = sys.argv[1] if len(sys.argv) > 1 else "node_modules"
LU = f"{NM}/lucide-static/icons"
FL = f"{NM}/flag-icons/flags/1x1"
NAMES = """cloud cloud-cog cloud-upload cloud-download server server-cog database database-zap hard-drive cpu memory-stick circuit-board
network container boxes box package layers layers-3 layout-grid blocks workflow git-branch git-merge code code-xml braces terminal square-terminal
bot brain brain-circuit cog settings wrench hammer rocket target crosshair trending-up trending-down chart-line chart-column chart-bar chart-pie
gauge activity shield shield-check shield-alert lock lock-keyhole key-round fingerprint eye scan search file-text file-check files folder folder-open
refresh-cw repeat link share-2 map-pin map globe earth satellite radio-tower wifi signal smartphone monitor laptop tablet-smartphone
factory warehouse building building-2 landmark store shopping-cart shopping-bag truck ship plane train-front car bus fuel zap battery-charging plug sun
wind leaf recycle droplet flame thermometer stethoscope heart-pulse hospital pill microscope graduation-cap book-open school users user user-check
users-round handshake briefcase badge-check award trophy medal star thumbs-up message-square messages-square mail phone headset calendar clock timer
hourglass check circle-check circle-alert triangle-alert circle-x info circle-help list-checks list-todo clipboard-check scale banknote coins wallet
credit-card receipt piggy-bank percent calculator line-chart bar-chart-3 pie-chart presentation lightbulb puzzle compass navigation route milestone
flag-triangle-right goal mountain earth-lock server-crash cloud-off unplug arrow-right arrow-up-right move-right git-pull-request""".split()
FLAGS = """cn hk tw sg my id th vn ph jp kr in pk bd au nz ae sa qa kw om bh tr eg za ng ke ma dz et gh tz ug zm zw br mx ar cl co pe ec bo py uy us ca gb ie fr de es it pt nl be ch at se no dk fi pl cz hu ro ru ua kz uz il jo lb iq ir""".split()
CN = {"cn":"china","hk":"hong-kong","tw":"taiwan","sg":"singapore","my":"malaysia","id":"indonesia","th":"thailand","vn":"vietnam","ph":"philippines",
"jp":"japan","kr":"south-korea","in":"india","pk":"pakistan","bd":"bangladesh","au":"australia","nz":"new-zealand","ae":"uae","sa":"saudi-arabia",
"qa":"qatar","kw":"kuwait","om":"oman","bh":"bahrain","tr":"turkey","eg":"egypt","za":"south-africa","ng":"nigeria","ke":"kenya","ma":"morocco",
"dz":"algeria","et":"ethiopia","gh":"ghana","tz":"tanzania","ug":"uganda","zm":"zambia","zw":"zimbabwe","br":"brazil","mx":"mexico","ar":"argentina",
"cl":"chile","co":"colombia","pe":"peru","ec":"ecuador","bo":"bolivia","py":"paraguay","uy":"uruguay","us":"usa","ca":"canada","gb":"uk","ie":"ireland",
"fr":"france","de":"germany","es":"spain","it":"italy","pt":"portugal","nl":"netherlands","be":"belgium","ch":"switzerland","at":"austria","se":"sweden",
"no":"norway","dk":"denmark","fi":"finland","pl":"poland","cz":"czechia","hu":"hungary","ro":"romania","ru":"russia","ua":"ukraine","kz":"kazakhstan",
"uz":"uzbekistan","il":"israel","jo":"jordan","lb":"lebanon","iq":"iraq","ir":"iran"}
out = "icons"; os.makedirs(out, exist_ok=True)
cat = []; n = 0; missing = []
def png(svg_bytes, size=256):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg_bytes, output_width=size, output_height=size))).convert("RGBA")
for name in NAMES:
    f = f"{LU}/{name}.svg"
    if not os.path.exists(f):
        missing.append(name); continue
    svg = open(f).read()
    for color, suffix in (("#6E6E6E", ""), ("#C7000B", "-red")):
        s = svg.replace('stroke="currentColor"', f'stroke="{color}"').replace('stroke-width="2"', 'stroke-width="1.6"')
        n += 1; iid = f"i{n:03d}"; fn = f"{iid}-{name}{suffix}"
        png(s.encode()).save(f"{out}/{fn}.png")
        open(f"{out}/{fn}.svg", "w").write(s)
        cat.append({"id": iid, "name": name + suffix, "file": fn + ".png", "svg": fn + ".svg", "kind": "icon", "source": "Lucide (ISC)"})
for code in FLAGS:
    f = f"{FL}/{code}.svg"
    if not os.path.exists(f):
        missing.append(code); continue
    im = png(open(f, "rb").read(), 256)
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).ellipse([2, 2, 253, 253], fill=255)
    im.putalpha(mask)
    ring = ImageDraw.Draw(im); ring.ellipse([2, 2, 253, 253], outline=(210, 210, 210, 255), width=3)
    n += 1; iid = f"i{n:03d}"; nm = "flag-" + CN[code]; fn = f"{iid}-{nm}"
    im.save(f"{out}/{fn}.png")
    cat.append({"id": iid, "name": nm, "file": fn + ".png", "svg": None, "kind": "flag", "source": "flag-icons (MIT)"})
json.dump(cat, open(f"{out}/icons.json", "w"), indent=1)
print("icons", n, "missing", missing)
