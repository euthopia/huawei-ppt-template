"""Zip the skill for upload (Claude apps) or copying: dist/huawei-ppt-template.zip.

    python tools/package_skill.py

The zip holds one top-level folder, huawei-ppt-template/, with SKILL.md and only the files
the skill needs at run time (no docs/ images or build tools).
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "huawei-ppt-template"
KEEP = ["SKILL.md", "LICENSE", "THIRD_PARTY_NOTICES.md", "assets", "scripts", "references", "examples"]

out = ROOT / "dist" / f"{NAME}.zip"
out.parent.mkdir(exist_ok=True)
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for k in KEEP:
        p = ROOT / k
        for f in ([p] if p.is_file() else sorted(p.rglob("*"))):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f"{NAME}/{f.relative_to(ROOT)}"); n += 1
print(f"{out} ({n} files, {out.stat().st_size / 1e6:.1f} MB)")
