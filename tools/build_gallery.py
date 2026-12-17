"""Compose the README images in docs/images from rendered slide PNGs.

    pdftoppm -png -r 144 demo.pdf hi/en ; pdftoppm -png -r 144 cn.pdf hi/cn
    python tools/build_gallery.py hi docs/images
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
BG = (244, 244, 245)
INK, GRAY, RED = (29, 29, 26), (110, 110, 110), (199, 0, 11)


def font(size, bold=False):
    for f in (("NotoSansCJK-Bold.ttc" if bold else "NotoSansCJK-Regular.ttc"),
              "/usr/share/fonts/opentype/noto/" + ("NotoSansCJK-Bold.ttc" if bold else "NotoSansCJK-Regular.ttc"),
              ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), "Arial.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def card(slide, w):
    im = Image.open(slide).convert("RGB")
    h = round(w * im.height / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=max(6, w // 90), fill=255)
    return im, mask


def paste_card(canvas, slide, x, y, w):
    im, mask = card(slide, w)
    sh = Image.new("RGBA", (w + 80, im.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 48, 40 + w, 48 + im.height], radius=14, fill=(0, 0, 0, 46))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    canvas.paste(sh, (x - 40, y - 40), sh)
    canvas.paste(im, (x, y), mask)
    return im.height


def grid(files, cols, w, gap, pad, header=None, name="grid.jpg"):
    rows = -(-len(files) // cols)
    ch = round(w * 9 / 16)
    top = 170 if header else pad
    W = pad * 2 + cols * w + (cols - 1) * gap
    H = top + rows * ch + (rows - 1) * gap + pad
    c = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(c)
    if header:
        t, sub = header
        d.ellipse([pad, 70, pad + 22, 92], fill=RED)
        d.text((pad + 40, 50), t, fill=INK, font=font(44, True))
        d.text((pad + 40, 112), sub, fill=GRAY, font=font(24))
    for i, f in enumerate(files):
        x = pad + (i % cols) * (w + gap)
        y = top + (i // cols) * (ch + gap)
        paste_card(c, f, x, y, w)
    c.save(out / name, quality=90, optimize=False)
    print(name, c.size)


E = lambda n: src / f"en-{n:02d}.png"  # noqa: E731
C = lambda n: src / f"cn-{n}.png"  # noqa: E731

grid([E(1), E(7), E(8), E(11), C(4), E(4)], 3, 760, 56, 80,
     ("huawei-ppt-template", "Editable Huawei-style PowerPoint decks from one prompt · English and 中文 · any AI coding agent"),
     "hero.jpg")
grid([E(n) for n in (2, 5, 9, 10, 12, 13, 14, 15)] + [C(3), E(3), E(6), E(16)], 4, 560, 44, 64, None, "all-slides.jpg")

singles = {"cover": E(1), "agenda": E(2), "solution-overview": E(7), "hub-spoke": E(8), "process-compare": E(9),
           "layers": E(10), "world-map": E(11), "timeline-kpis": E(12), "chart": E(13), "strategy-house": E(14),
           "staircase": E(4), "cards-features": E(5), "next-steps": E(15), "divider": E(3), "divider-tech": E(6),
           "closing": E(16), "cn-solution-overview": C(3), "cn-matrix": C(4), "cn-agenda": C(2)}
for k, f in singles.items():
    im = Image.open(f).convert("RGB").resize((1600, 900), Image.LANCZOS)
    c = Image.new("RGB", (1602, 902), (221, 221, 221))
    c.paste(im, (1, 1))
    c.save(out / f"slide-{k}.jpg", quality=86)
print("singles", len(singles))
