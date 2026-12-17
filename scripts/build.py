"""Build a Huawei-style deck from a JSON spec (handy for agents that prefer data over code).

    python scripts/build.py spec.json out.pptx

Spec:
{
  "library": "~/.hwppt/my_lib",          # optional; a private library from import_library.py
  "footer": "Internal use only",         # optional; overrides the default Huawei Confidential footer
  "logo": "my_logo.png",                 # optional; a logo you have the right to use
  "font": "Huawei Sans",                 # optional; default Arial
  "strict": false,                       # true: over-limit text is an error, not a warning
  "slides": [
    {"pattern": "cover", "title": "Deck title", "subtitle": "Audience · Date"},
    {"pattern": "blank", "title": "Agenda",
     "components": [{"type": "agenda", "items": ["Why change", "The platform", "Roll-out"]}]},
    {"pattern": "divider", "title": "Section name"},
    {"pattern": "blank", "title": "沿着三条路径突破", "prefix": "智算专项",       # red bold lead-in
     "components": [{"type": "matrix", "rows_": ["场景", "目标客户"],
                     "columns_": [{"title": "场景一", "cells": [["..."], {"lead": "客户甲", "body": "..."}]}]}]},
    {"pattern": "blank", "title": "Headline",
     "components": [
        {"type": "cards", "items": [{"icon": "cloud", "heading": "Scale", "bullets": ["one", "two"]}]},
        {"type": "chart", "kind": "bar", "x": 5, "y": 1.6, "w": 4, "h": 4,
         "categories": ["2024", "2025"], "series": {"Revenue": [10, 12]}},
        {"type": "key_message", "value": "One-line takeaway"},
        {"type": "source", "value": "Source: ..."}   # goes into the speaker notes
     ],
     "text": {"title": "..."},               # fill named slots (see inspect_pattern.py <id>)
     "delete": ["unit_2"],                   # slot/unit names or shape ids to remove
     "notes": "Speaker notes"},
    {"pattern": "closing", "subtitle": "Next step: ..."}
  ]
}
Markup in any text: **bold**, [[red]].
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hwppt import Deck  # noqa: E402


def build(spec, out):
    d = Deck(library=spec.get("library"), font=spec.get("font"), strict=spec.get("strict", False))
    if spec.get("footer"):
        d.set_footer(spec["footer"])
    if spec.get("logo"):
        d.set_logo(spec["logo"])
    for i, sd in enumerate(spec["slides"], 1):
        if sd.get("pattern")=="review" or ("pattern" not in sd and "rows" in sd):
            d.review(**{k:v for k,v in sd.items() if k!="pattern"})
            continue
        s = d.add(sd["pattern"])
        if "title" in sd:
            s.title(sd["title"], prefix=sd.get("prefix"))
        if "subtitle" in sd:
            s.subtitle(sd["subtitle"])
        for k, v in (sd.get("text") or {}).items():
            s.set(k, v)
        for k, v in (sd.get("pictures") or {}).items():
            s.replace_picture(k, v)
        if sd.get("delete"):
            s.delete(*sd["delete"])
        for c in sd.get("components") or []:
            c = dict(c)
            kind = c.pop("type")
            getattr(s, kind)(**c)
        if sd.get("clear_rest"):
            s.clear_untouched(keep=sd.get("keep", []))
        if sd.get("notes"):
            s.notes(sd["notes"])
    left = d.leftovers()
    issues = d.check()
    d.save(out)
    print(f"wrote {out} ({len(d.slides)} slides)")
    if left:
        print("\nSample text still on slides (set it, delete it, or use clear_rest):")
        for n, pid, sid, t in left:
            print(f"  slide {n} [{pid}] id {sid}: {t!r}")
    from audit import combined, report
    findings = combined(out)
    print("\n" + report(findings).replace("unslop:", "QA:"))
    if spec.get("qa_strict") and (left or issues or any(f["severity"] != "note" for f in findings)):
        raise ValueError("Draft saved for inspection. Resolve findings before delivery.")
    if issues:
        print("\nLayout warnings (fix before delivering):")
        for n, pid, m in issues:
            print(f"  slide {n} [{pid}] {m}")
    else:
        print("Pre-save checks clear. Review the saved-file report and render every page.")
    return left, issues


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2])
