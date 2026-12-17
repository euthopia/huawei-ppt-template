"""Zip the skill for upload (Claude apps) or copying: dist/huawei-ppt-template.zip.

    python tools/package_skill.py            # as in the repo
    python tools/package_skill.py --claude   # dist/huawei-ppt-template.skill for the Claude app:
                                             # icon archives replaced by sprites (no .zip inside, < 200 files)

The zip holds one top-level folder, huawei-ppt-template/, with SKILL.md and only the files
the skill needs at run time (no docs/ images or build tools).
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "huawei-ppt-template"
KEEP = ["SKILL.md", "START-HERE.md", "AGENTS.md", "README.md", "README.zh-CN.md", "LICENSE", "THIRD_PARTY_NOTICES.md",
        "assets", "scripts", "references", "examples"]

import subprocess
import sys

CLAUDE = "--claude" in sys.argv
if CLAUDE:
    for d in ("assets/icons", "assets/library/icons"):
        subprocess.run([sys.executable, str(ROOT / "tools" / "build_sprite.py"), str(ROOT / d)], check=True)
out = ROOT / "dist" / (f"{NAME}.skill" if CLAUDE else f"{NAME}.zip")
out.parent.mkdir(exist_ok=True)
n = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for k in KEEP:
        p = ROOT / k
        for f in ([p] if p.is_file() else sorted(p.rglob("*"))):
            if not f.is_file() or "__pycache__" in f.parts:
                continue
            if CLAUDE and f.name == "icons.zip":
                continue
            if not CLAUDE and f.name.startswith("icons-sprite."):
                continue
            z.write(f, f"{NAME}/{f.relative_to(ROOT)}"); n += 1
print(f"{out} ({n} files, {out.stat().st_size / 1e6:.1f} MB)")
