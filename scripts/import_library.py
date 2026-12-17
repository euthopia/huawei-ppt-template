"""Build a PRIVATE pattern library from a deck you are allowed to use (your company's template,
a deck you own). The result stays on your machine: never commit it to a public repository.

    python scripts/import_library.py my_template.pptx --out ~/.hwppt/my_lib \
        --cover 1 --divider 2 --blank 5 --closing 40 --slides 6-12,15,20

    # then build with it
    HWPPT_LIBRARY=~/.hwppt/my_lib python examples/demo_aster_cloud.py
    # or in code:  Deck(library="~/.hwppt/my_lib")

Roles (--cover, --divider, --blank, --closing) become patterns with those ids, so recipes and
d.blank() work unchanged. Every slide in --slides becomes a pattern named slide-<n>
(rename them in patterns.json if you like). The script:
  * keeps only the chosen slides (masters, layouts, theme and media they use come along),
  * removes speaker notes, comments and author / company metadata,
  * optionally replaces sample text with neutral filler (--neutralize) and shrinks large
    images (--max-image-px, default 2400),
  * detects the classification footer text so the engine never treats it as content,
  * writes library.pptx, patterns.json, pattern_schema.json and slots.md into --out,
  * renders thumbnails (thumbs.jpg) when LibreOffice is installed.
"""
from __future__ import annotations

import argparse
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from lxml import etree  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.oxml.ns import qn  # noqa: E402
from pptx.util import Inches  # noqa: E402

E = 914400
APP_XML = (b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
           b'<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
           b'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
           b'<Application>Microsoft Office PowerPoint</Application></Properties>')


def parse_list(spec):
    out = []
    for part in (spec or "").split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def _iter(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == 6:
            yield from _iter(sh.shapes)


def guess_title(slide):
    best = None
    for sh in _iter(slide.shapes):
        if sh.is_placeholder and sh.placeholder_format.idx == 0 and sh.has_text_frame:
            return sh.shape_id
        if sh.has_text_frame and sh.text_frame.text.strip() and (sh.top or 0) < Inches(1.2) and (sh.width or 0) > Inches(6):
            if best is None or (sh.top or 0) < (best.top or 0):
                best = sh
    if best is None:  # covers and dividers: the largest text
        def size(sh):
            szs = [int(r.get("sz")) for r in sh._element.iter(qn("a:rPr")) if r.get("sz")]
            return max(szs) if szs else 0
        cands = [sh for sh in _iter(slide.shapes) if sh.has_text_frame and sh.text_frame.text.strip()]
        best = max(cands, key=size, default=None)
    return best.shape_id if best is not None else None


def detect_footers(prs):
    """Short, non-numeric text near the bottom of masters and layouts (e.g. 'Internal use only')."""
    found = {}
    for m in prs.slide_masters:
        for obj in [m] + list(m.slide_layouts):
            for sh in _iter(obj.shapes):
                if not sh.has_text_frame or sh.is_placeholder or sh._element.find(".//" + qn("a:fld")) is not None:
                    continue
                t = sh.text_frame.text.strip()
                if any(c in t for c in "\n\x0b") or t.upper().startswith("RGB"):
                    continue
                if t and not t.isdigit() and len(t) <= 60 and (sh.top or 0) > Inches(6.6):
                    found[t] = found.get(t, 0) + 1
    return [t for t, _ in sorted(found.items(), key=lambda kv: -kv[1])]


_WORDS = "Sample text for this box".split()


def neutral(text):
    if re.fullmatch(r"[\d\s.,%+\-~<>$€¥]+", text):
        return text  # keep numbers as size hints
    cjk = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
    if cjk > len(text) / 3:
        return ("示例文字" * (len(text) // 4 + 1))[:max(2, len(text))]
    out, i = [], 0
    while len(" ".join(out)) < len(text):
        out.append(_WORDS[i % len(_WORDS)]); i += 1
    return " ".join(out)[:max(4, len(text))]


def shrink_images(prs, max_px):
    from PIL import Image
    n = 0
    for part in prs.part.package.iter_parts():
        if not part.content_type.startswith("image/") or part.content_type in ("image/svg+xml", "image/x-emf", "image/x-wmf"):
            continue
        try:
            im = Image.open(io.BytesIO(part.blob))
        except Exception:
            continue
        if max(im.size) <= max_px and len(part.blob) < 1_500_000:
            continue
        im.thumbnail((max_px, max_px))
        buf = io.BytesIO()
        if part.content_type == "image/png":
            im.save(buf, "PNG")
        else:
            im.convert("RGB").save(buf, "JPEG", quality=85)
        if buf.tell() < len(part.blob):
            part._blob = buf.getvalue(); n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deck")
    ap.add_argument("--out", required=True, help="output folder (kept private)")
    ap.add_argument("--blank", type=int, required=True, help="slide number of a title-only content slide")
    ap.add_argument("--cover", type=int)
    ap.add_argument("--divider", type=int)
    ap.add_argument("--closing", type=int)
    ap.add_argument("--slides", default="", help="more pattern slides, e.g. 6-12,15")
    ap.add_argument("--neutralize", action="store_true", help="replace sample text with neutral filler")
    ap.add_argument("--max-image-px", type=int, default=2400)
    ap.add_argument("--no-thumbs", action="store_true")
    a = ap.parse_args()

    prs = Presentation(a.deck)
    total = len(prs.slides)
    roles = {k: getattr(a, k) for k in ("cover", "divider", "blank", "closing") if getattr(a, k)}
    extra = [n for n in parse_list(a.slides) if n not in roles.values()]
    keep = sorted(set(list(roles.values()) + extra))
    bad = [n for n in keep if not 1 <= n <= total]
    if bad:
        sys.exit(f"slide numbers out of range 1-{total}: {bad}")

    # 1 keep only the chosen slides, in the order given
    slides = list(prs.slides)
    lst = prs.slides._sldIdLst
    ids = list(lst)
    for n, sldId in enumerate(ids, 1):
        if n not in keep:
            prs.part.drop_rel(sldId.get(qn("r:id")))
            lst.remove(sldId)
    order = list(roles.values()) + extra
    by_n = {n: ids[n - 1] for n in keep}
    for el in list(lst):
        lst.remove(el)
    for n in order:
        lst.append(by_n[n])

    # 2 strip notes, comments, metadata
    for n in keep:
        part = slides[n - 1].part
        for rid, rel in list(part.rels.items()):
            if rel.reltype.endswith("/notesSlide") or rel.reltype.endswith("/comments"):
                part.drop_rel(rid)
    cp = prs.core_properties
    for f in ("author", "last_modified_by", "title", "subject", "keywords", "comments", "category", "content_status"):
        setattr(cp, f, "")
    cp.revision = 1
    for part in prs.part.package.iter_parts():
        if str(part.partname) == "/docProps/app.xml":
            part._blob = APP_XML
    for rid, rel in list(prs.part.rels.items()):
        if rel.reltype.endswith("/commentAuthors"):
            prs.part.drop_rel(rid)

    # 3 optional text neutralizing and image shrinking
    if a.neutralize:
        for n in keep:
            for sh in _iter(slides[n - 1].shapes):
                if sh.has_text_frame:
                    for t in sh._element.iter(qn("a:t")):
                        if t.text and t.text.strip():
                            t.text = neutral(t.text)
    shrunk = shrink_images(prs, a.max_image_px) if a.max_image_px else 0

    footers = detect_footers(prs)
    pats = []
    for i, n in enumerate(order, 1):
        role = next((k for k, v in roles.items() if v == n), None)
        s = slides[n - 1]
        pats.append({"n": i, "id": role or f"slide-{n}", "name": role.title() if role else f"Slide {n} of source deck",
                     "category": {"cover": "opening", "divider": "structure", "closing": "closing"}.get(role, "content"),
                     "title_id": guess_title(s), "looks": f"Slide {n} of {Path(a.deck).name}",
                     "use_when": "Describe when to use this pattern.", "text_slots": None, "thumb": "thumbs.jpg"})

    out = Path(a.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    prs.save(str(out / "library.pptx"))
    (out / "patterns.json").write_text(json.dumps({"meta": {"source": Path(a.deck).name, "footers": footers,
                                                            "private": True}, "patterns": pats},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "README.txt").write_text("Private pattern library built by import_library.py. Do not publish it.\n", encoding="utf-8")

    import make_schema
    make_schema.build(str(out))

    if not a.no_thumbs and (shutil.which("soffice") or shutil.which("libreoffice")):
        try:
            subprocess.run([sys.executable, str(HERE / "render.py"), str(out / "library.pptx"), str(out / "_render")],
                           check=True, capture_output=True, timeout=600)
            sheet = out / "_render" / "contact-sheet.jpg"
            if sheet.exists():
                shutil.copy(sheet, out / "thumbs.jpg")
        except Exception as e:  # thumbnails are optional
            print("thumbnails skipped:", e)
    print(f"library: {out / 'library.pptx'}  patterns: {len(pats)}  footers: {footers}  images shrunk: {shrunk}")
    print(f"use it with  Deck(library={str(out)!r})  or  HWPPT_LIBRARY={out}")


if __name__ == "__main__":
    main()
