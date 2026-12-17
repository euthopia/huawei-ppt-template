"""Render a deck to JPGs (and a contact sheet) for visual QA.

    python scripts/render.py out.pptx [outdir]

Needs LibreOffice (soffice) and pdftoppm (poppler). Fonts that are not installed
(Huawei Sans, 微软雅黑) are previewed with metric-compatible substitutes, so line
breaks can differ slightly from PowerPoint with the real fonts.
"""
import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path


def soffice():
    for c in ("soffice", "libreoffice", "/Applications/LibreOffice.app/Contents/MacOS/soffice",
              r"C:\Program Files\LibreOffice\program\soffice.exe"):
        if shutil.which(c) or os.path.exists(c):
            return c
    sys.exit("LibreOffice not found: install it or check slides in PowerPoint instead.")


FONTCONF = """<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>
<include ignore_missing="yes">/etc/fonts/fonts.conf</include>
<alias binding="same"><family>Huawei Sans</family><prefer><family>Liberation Sans</family><family>Arial</family></prefer></alias>
<alias binding="same"><family>微软雅黑</family><prefer><family>Noto Sans CJK SC</family><family>Microsoft YaHei</family></prefer></alias>
</fontconfig>"""


def main(pptx, outdir=None):
    pptx = Path(pptx).resolve()
    outdir = Path(outdir or pptx.with_suffix("")).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    if sys.platform.startswith("linux"):  # map Huawei Sans to Arial metrics when it is not installed
        cf = outdir / "fonts.conf"; cf.write_text(FONTCONF, encoding="utf-8")
        env.setdefault("FONTCONFIG_FILE", str(cf))
    subprocess.run([soffice(), "--headless", "--convert-to", "pdf", "--outdir", str(outdir), str(pptx)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900, env=env)
    pdf = outdir / (pptx.stem + ".pdf")
    for f in glob.glob(str(outdir / "slide-*.jpg")):
        os.remove(f)
    subprocess.run(["pdftoppm", "-jpeg", "-r", "100", str(pdf), str(outdir / "slide")], check=True)
    files = sorted(glob.glob(str(outdir / "slide-*.jpg")))
    try:
        from PIL import Image
        ims = [Image.open(f) for f in files]
        w, h = ims[0].size
        tw, th = w // 3, h // 3
        cols = 3
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th), "white")
        for i, im in enumerate(ims):
            sheet.paste(im.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
        sheet.save(outdir / "contact-sheet.jpg", quality=85)
    except Exception as e:  # noqa: BLE001
        print("contact sheet skipped:", e)
    print("\n".join(files))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(*sys.argv[1:])
