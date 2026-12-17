"""Regenerate assets/pattern_schema.json and references/slots.md from the library.

    python scripts/make_schema.py                       # the bundled library in assets/
    python scripts/make_schema.py --library my_lib/     # a private library (import_library.py runs this for you)

Run it after you add or change a pattern slide (add the pattern to patterns.json first).

Each text shape gets a readable name built from its role and its reading order:
    title, heading_1.., kpi_1.. (number + caption), number_1.., subheading_1.., label_1.., body_1.., note_1..
and a character limit worked out from the box size and font size. Groups of
shapes holding 2+ slots become deletable units (unit_1..) so surplus items can be
removed in one call.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hwppt import ROOT, _is_footer, _load_patterns, resolve_library, text_width_in  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402

E = 914400


def _pt(sh, slide=None):
    for tag in ("a:rPr", "a:defRPr", "a:endParaRPr"):
        for r in sh._element.iter(qn(tag)):
            if r.get("sz"):
                return int(r.get("sz")) / 100
    if slide is not None and sh.is_placeholder:  # size inherited from the layout placeholder
        idx = sh.placeholder_format.idx
        for lp in slide.slide_layout.placeholders:
            if lp.placeholder_format.idx == idx:
                for r in lp._element.iter(qn("a:defRPr"), qn("a:rPr")):
                    if r.get("sz"):
                        return int(r.get("sz")) / 100
        if idx == 0:
            for r in slide.slide_layout.slide_master._element.find(qn("p:txStyles")).iter(qn("a:defRPr")):
                if r.get("sz"):
                    return int(r.get("sz")) / 100
    return 12.0


def _flags(sh):
    x = sh._element
    red = any(c.get("val") in ("C7000B", "C00000", "E9002F", "CC0000", "FF0000") for c in x.iter(qn("a:srgbClr")))
    bold = any(r.get("b") == "1" for r in x.iter(qn("a:rPr")))
    return red, bold


def _role(text, pt, red, bold, is_title):
    if is_title:
        return "title"
    t = text.strip()
    first = t.split("\n")[0].strip()
    if re.search(r"\d", first) and len(first) <= 14:
        return "kpi" if "\n" in t else "number"
    if red and pt >= 11.5:
        return "heading"
    if pt >= 13.5 or (bold and pt >= 11):
        return "subheading"
    if pt <= 8.5:
        return "note"
    if len(t) > 55:
        return "body"
    return "label"


def _capacity(w, h, pt, sample_len):
    lines = max(1, int((h * 72) // (pt * 1.2) + 0.25))
    cpl = max(1, int(w / (text_width_in("abcdefghij klmnopqrs", pt) / 20)))
    est = int(lines * cpl * 0.92)
    return max(est, int(sample_len * 1.1), 3)


def walk(shapes, top=None):
    for sh in shapes:
        if sh.shape_type == 6:
            yield from walk(sh.shapes, top or sh)
        else:
            yield sh, top


def build(library=None, slots_md=None):
    lib, pat_path, schema_path = resolve_library(library)
    pats, _ = _load_patterns(pat_path)
    prs = Presentation(str(lib))
    schema = {}
    md = ["# Text slots of every pattern\n",
          "Fill slots by **name** (`s.set(\"heading_1\", ...)`). `max` is the character limit for that box at its font size; "
          "build warns past it. `units` are groups you can delete in one call (`s.delete(\"unit_2\")`) when you have fewer items.\n"]
    for p in pats:
        s = prs.slides[p["n"] - 1]
        found = []
        for sh, top in walk(s.shapes):
            if not sh.has_text_frame or _is_footer(sh):
                continue
            text = sh.text_frame.text
            if not text.strip():
                continue
            pt = _pt(sh, s)
            red, bold = _flags(sh)
            box = [round((sh.left or 0) / E, 2), round((sh.top or 0) / E, 2), round((sh.width or 0) / E, 2), round((sh.height or 0) / E, 2)]
            role = _role(text, pt, red, bold, sh.shape_id == p.get("title_id"))
            if sh.is_placeholder and "SUBTITLE" in str(sh.placeholder_format.type):
                role = "subtitle"
            cap_box = box if role != "title" else [box[0], box[1], box[2], max(box[3], pt * 2.4 / 72)]  # titles may use 2 lines
            found.append(dict(id=sh.shape_id, role=role, pt=pt, box=box, paras=len([q for q in sh.text_frame.paragraphs if q.text.strip()]),
                              sample=text.strip().replace("\n", " / ")[:90], top=top.shape_id if top is not None else None,
                              max_chars=_capacity(cap_box[2], cap_box[3], pt, len(text.strip()))))
        found.sort(key=lambda d: (round(d["box"][1] / 0.3), d["box"][0]))
        counts, slots = {}, {}
        for d in found:
            if d["role"] == "title":
                name = "title"
            else:
                counts[d["role"]] = counts.get(d["role"], 0) + 1
                name = f"{d['role']}_{counts[d['role']]}"
            d["name"] = name
            slots[name] = {k: d[k] for k in ("id", "role", "max_chars", "pt", "paras", "box", "sample")}
        units, members = {}, {}
        for d in found:
            if d["top"] is not None:
                members.setdefault(d["top"], []).append(d["name"])
        k = 0
        for gid, names in sorted(members.items(), key=lambda kv: min(slots[n]["box"][1] * 100 + slots[n]["box"][0] for n in kv[1])):
            if len(names) >= 2:
                k += 1
                units[f"unit_{k}"] = {"id": gid, "slots": names}
        schema[p["id"]] = {"n": p["n"], "slots": slots, "units": units}
        md.append(f"\n## {p['n']:02d} {p['id']} — {p['name']}\n")
        md.append(f"{p['looks']}  \nUse when: {p['use_when']}  \nPicture: `{p['thumb']}` (tile {p['n']:02d})\n")
        md.append("| name | max | pt | box x,y,w,h | placeholder |")
        md.append("|---|---|---|---|---|")
        for d in found:
            md.append(f"| {d['name']} | {d['max_chars']} | {d['pt']:g} | {','.join(str(v) for v in d['box'])} | {d['sample'].replace('|', '/')[:60]} |")
        if units:
            md.append("\nUnits: " + "; ".join(f"`{u}` = {', '.join(v['slots'][:6])}{'…' if len(v['slots']) > 6 else ''}" for u, v in units.items()))
    schema_path.write_text(json.dumps(schema, ensure_ascii=False, indent=0), encoding="utf-8")
    md_path = Path(slots_md) if slots_md else (ROOT / "references" / "slots.md" if library is None else schema_path.parent / "slots.md")
    md_path.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"schema written for {len(schema)} patterns, {sum(len(v['slots']) for v in schema.values())} slots")


if __name__ == "__main__":
    a = sys.argv[1:]
    build(a[a.index("--library") + 1] if "--library" in a else None)
