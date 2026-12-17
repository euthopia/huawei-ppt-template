"""List patterns, or the editable text slots of one pattern.

    python scripts/inspect_pattern.py                 # catalog of the patterns in the library
    python scripts/inspect_pattern.py --library my_lib/ 12   # same, for a private library (or set HWPPT_LIBRARY)
    python scripts/inspect_pattern.py 33              # named slots (with char limits) and units of pattern 33
    python scripts/inspect_pattern.py 33 --shapes                     # every shape incl. pictures/groups
    python scripts/inspect_pattern.py --deck other.pptx 12            # text shapes of slide 12 of another deck

The same slot tables are pre-generated in references/slots.md.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hwppt import _iter_shapes, _load_patterns, resolve_library  # noqa: E402
from pptx import Presentation  # noqa: E402

E = 914400


def external(path, n):
    """List every text shape of slide n in another deck, for add_external()."""
    prs = Presentation(str(path))
    s = prs.slides[n - 1]
    print(f"slide {n} of {path} (layout: {s.slide_layout.name})\n"
          f"Clone it with d.add_external({str(path)!r}, {n}), then set() or delete() these shape ids:\n")
    for sh in _iter_shapes(s.shapes):
        if not sh.has_text_frame or not sh.text_frame.text.strip():
            continue
        L = lambda v: round((v or 0) / E, 2)  # noqa: E731
        t = sh.text_frame.text.strip().replace("\n", " / ")
        print(f"{sh.shape_id:>5} x{L(sh.left):<5} y{L(sh.top):<5} w{L(sh.width):<5} h{L(sh.height):<5} {t[:90]}")


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "--deck":
        return external(sys.argv[2], int(sys.argv[3]))
    argv = sys.argv[1:]
    library = None
    if "--library" in argv:
        i = argv.index("--library"); library = argv[i + 1]; del argv[i:i + 2]
    lib, pat_path, schema_path = resolve_library(library)
    pats, _ = _load_patterns(pat_path)
    sys.argv = [sys.argv[0]] + argv
    if len(sys.argv) == 1:
        for p in pats:
            print(f"{p['n']:>2}  {p['id']:<30} {p['category']:<12} {p['use_when']}")
        return
    key = sys.argv[1]
    p = next(x for x in pats if x["id"] == key or str(x["n"]) == key)
    prs = Presentation(str(lib))
    s = prs.slides[p["n"] - 1]
    print(f"{p['n']} {p['id']} — {p['name']}\n{p['looks']}\ntitle id: {p['title_id']}  thumb: {p['thumb']}\n")
    sch = json.loads(schema_path.read_text(encoding="utf-8")).get(p["id"], {}) if schema_path.exists() else {}
    if sch and "--shapes" not in sys.argv:
        print(f"{'name':<16}{'max':>5}  {'pt':>5}  placeholder")
        for name, v in sch["slots"].items():
            print(f"{name:<16}{v['max_chars']:>5}  {v['pt']:>5g}  {v['sample'][:70]}")
        for u, v in sch.get("units", {}).items():
            print(f"{u:<16} group of: {', '.join(v['slots'])}")
        return
    allsh = "--shapes" in sys.argv
    for sh in _iter_shapes(s.shapes):
        t = sh.text_frame.text.strip().replace("\n", " / ") if sh.has_text_frame else ""
        if not allsh and not t:
            continue
        L = lambda v: round((v or 0) / E, 2)  # noqa: E731
        kind = str(sh.shape_type).split(" ")[0] if sh.shape_type else "?"
        print(f"{sh.shape_id:>5} {kind:<12} x{L(sh.left):<5} y{L(sh.top):<5} w{L(sh.width):<5} h{L(sh.height):<5} {sh.name[:18]:<18} {t[:80]}")


if __name__ == "__main__":
    main()
