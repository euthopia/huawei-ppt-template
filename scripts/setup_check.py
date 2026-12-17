"""Check (and install) what the skill needs before building a deck.

    python scripts/setup_check.py              # check; install missing Python packages with pip
    python scripts/setup_check.py --no-install # only report
    python scripts/setup_check.py --render     # also try to install LibreOffice + poppler for previews

Required: Python 3.9+, python-pptx, lxml, Pillow. Optional: LibreOffice (soffice) and poppler
(pdftoppm) so scripts/render.py can draw slide previews; on Windows with PowerPoint installed,
scripts/powerpoint_qa.py can render instead. Exit code 0 means decks can be built.
"""
import argparse
import importlib
import os
import platform
import shutil
import subprocess
import sys

PACKAGES = [("pptx", "python-pptx"), ("lxml", "lxml"), ("PIL", "pillow")]


def say(ok, text):
    print(("  ok   " if ok else "  --   ") + text)


def pip_install(names):
    base = [sys.executable, "-m", "pip", "install", "--quiet", *names]
    for extra in ([], ["--user"], ["--break-system-packages"]):  # venv, user site, managed system Python
        if subprocess.call(base + extra) == 0:
            return True
    return False


def find_soffice():
    for name in ("soffice", "libreoffice"):
        if shutil.which(name):
            return shutil.which(name)
    for path in (r"C:\Program Files\LibreOffice\program\soffice.exe",
                 r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
                 "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if os.path.exists(path):
            return path
    return None


def render_commands():
    system = platform.system()
    if system == "Windows":
        return [["winget", "install", "-e", "--id", "TheDocumentFoundation.LibreOffice"],
                ["winget", "install", "-e", "--id", "oschwartz10612.Poppler"]]
    if system == "Darwin":
        return [["brew", "install", "--cask", "libreoffice"], ["brew", "install", "poppler"]]
    if shutil.which("apt-get"):
        return [["sudo", "apt-get", "install", "-y", "libreoffice-impress", "poppler-utils"]]
    if shutil.which("dnf"):
        return [["sudo", "dnf", "install", "-y", "libreoffice-impress", "poppler-utils"]]
    return []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-install", action="store_true", help="only report; install nothing")
    ap.add_argument("--render", action="store_true", help="also install LibreOffice and poppler for previews")
    a = ap.parse_args()
    ready = True
    print("huawei-ppt-builder setup check")
    say(sys.version_info >= (3, 9), f"Python {platform.python_version()} (3.9+ needed)")
    ready &= sys.version_info >= (3, 9)

    missing = []
    for mod, pkg in PACKAGES:
        try:
            importlib.import_module(mod)
            say(True, pkg)
        except ImportError:
            missing.append(pkg)
    if missing and not a.no_install:
        print(f"  ..   installing {', '.join(missing)}")
        if pip_install(missing):
            importlib.invalidate_caches()
            still = [pkg for mod, pkg in PACKAGES if importlib.util.find_spec(mod) is None]
            for pkg in missing:
                say(pkg not in still, pkg + (" (installed)" if pkg not in still else " (install failed)"))
            missing = still
    for pkg in missing:
        say(False, f"{pkg} missing: run  {sys.executable} -m pip install {pkg}")
    ready &= not missing

    soffice, pdftoppm = find_soffice(), shutil.which("pdftoppm")
    if (not soffice or not pdftoppm) and a.render and not a.no_install:
        for cmd in render_commands():
            print("  ..   " + " ".join(cmd))
            try:
                subprocess.call(cmd)
            except OSError as e:
                print(f"       could not run it: {e}")
        soffice, pdftoppm = find_soffice(), shutil.which("pdftoppm")
    say(bool(soffice), "LibreOffice for slide previews (optional)" + ("" if soffice else ": not found"))
    say(bool(pdftoppm), "poppler pdftoppm for slide previews (optional)" + ("" if pdftoppm else ": not found"))
    if not (soffice and pdftoppm):
        cmds = render_commands()
        if cmds:
            print("       to install: " + "  &&  ".join(" ".join(c) for c in cmds))
            print("       or run: python scripts/setup_check.py --render")
        if platform.system() == "Windows":
            print("       with PowerPoint installed, scripts/powerpoint_qa.py renders previews without LibreOffice")
        print("       without a renderer, rely on d.check() and scripts/audit.py --strict (they need no renderer)")

    print("ready to build decks" if ready else "NOT ready: fix the items marked --")
    return 0 if ready else 1


if __name__ == "__main__":
    raise SystemExit(main())
