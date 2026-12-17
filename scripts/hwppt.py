"""hwppt - build editable Huawei-style decks: red accent, gray cards, dense one-message slides.

A deck starts from a pattern library: a .pptx whose masters, layouts and theme every new
slide inherits, plus patterns.json (which slides can be cloned) and pattern_schema.json
(their named text slots). The default library is assets/library/ (Huawei-style masters,
cover, section dividers, closing page and 60 patterns). assets/template.pptx is a neutral
alternative: Deck(library="<skill>/assets"). Content slides are drawn by the recipes
(cards, kpis, process, timeline, matrix, hub_spoke, world_map ...).

Another library (scripts/import_library.py): Deck(library="path/to/dir") or HWPPT_LIBRARY=path/to/dir.

    from hwppt import Deck
    d = Deck()                                  # opens the library
    s = d.add("cover")                          # clone a pattern by id or number
    s.set(s.title_id, "My Title")               # replace text, keeps formatting
    s2 = d.add("blank")                         # title-only canvas
    s2.title("Agenda: Three Steps to the Cloud")
    s2.card(0.8, 1.6, 3.7, 4.8)                 # gray gradient card
    s2.stat(1.0, 2.0, 3.3, "99.95%", "availability")
    d.save("out.pptx")                          # library slides are dropped

Text markup accepted by set()/text helpers:
    **bold**        bold run
    [[red]]         accent red (C7000B) run, the deck's highlight style
    [[**both**]]    red and bold
A list of strings fills one paragraph per item (cloning the template paragraph).
"""
from __future__ import annotations

import copy
import sys
import json
import os
import re
from pathlib import Path



def _ensure_packages():
    """First run on a new machine: install python-pptx, lxml and Pillow if they are missing
    (set HWPPT_NO_AUTO_INSTALL=1 to only report). Same logic as scripts/setup_check.py."""
    import importlib.util
    missing = [pkg for mod, pkg in (("pptx", "python-pptx"), ("lxml", "lxml"), ("PIL", "pillow"))
               if importlib.util.find_spec(mod) is None]
    if not missing:
        return
    if os.environ.get("HWPPT_NO_AUTO_INSTALL"):
        raise SystemExit(f"Missing {', '.join(missing)}. Run: python scripts/setup_check.py")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from setup_check import pip_install
    print(f"hwppt: installing {', '.join(missing)} ...", file=sys.stderr)
    if not pip_install(missing):
        raise SystemExit(f"Could not install {', '.join(missing)}. Run: {sys.executable} -m pip install {' '.join(missing)}")
    importlib.invalidate_caches()


_ensure_packages()

from lxml import etree  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ICONS = ROOT / "assets" / "icons"


def resolve_library(library=None):
    """(pptx, patterns.json, pattern_schema.json) for a library dir or .pptx path.
    Order: the argument, $HWPPT_LIBRARY, assets/private_library/ (your own library, git-ignored),
    assets/library/ (the bundled Huawei-style library), then assets/ (the neutral template)."""
    default = next((d for d in (ROOT / "assets" / "private_library", ROOT / "assets" / "library")
                    if (d / "library.pptx").exists()), ROOT / "assets")
    lib = Path(library or os.environ.get("HWPPT_LIBRARY") or default).expanduser()
    if lib.is_dir():
        pptx = next((lib / n for n in ("library.pptx", "template.pptx") if (lib / n).exists()), None)
        if pptx is None:
            raise FileNotFoundError(f"no library.pptx or template.pptx in {lib}")
        d = lib
    else:
        pptx, d = lib, lib.parent
    return pptx, d / "patterns.json", d / "pattern_schema.json"


LIBRARY, PATTERNS, SCHEMA = resolve_library()

# ---- design tokens --------------------------------------------------------
RED = "C7000B"        # accent red: highlights, key numbers, section headings
RED_BRIGHT = "E9002F" # theme accent1
DARK = "1D1D1A"       # titles and body text
GRAY = "666666"       # secondary text
GRAY_MID = "6E6E6E"
GRAY_LINE = "DDDDDD"  # theme lt2/bg2: card tints, rules
GRAY_SOFT = "F2F2F2"
WHITE = "FFFFFF"
FONT_LATIN = os.environ.get("HW_FONT", "Arial")  # Deck(font="Huawei Sans") or HW_FONT="Huawei Sans" if installed
FONT_EA = os.environ.get("HW_FONT_EA", "微软雅黑")     # Chinese text

# content grid (inches) on the 13.333 x 7.5 canvas
GRID = dict(left=0.80, right=12.53, width=11.73, title_y=0.40, top=1.45, bottom=6.70)

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
ASVG = "http://schemas.microsoft.com/office/drawing/2016/SVG/main"


def _load_patterns(path=None):
    data = json.loads(Path(path or PATTERNS).read_text(encoding="utf-8"))
    meta = {}
    if isinstance(data, dict):  # {"meta": {...}, "patterns": [...]}
        meta, data = data.get("meta", {}), data["patterns"]
    for f in meta.get("footers", []):
        _FOOTERS.add(f)
    by = {}
    for p in data:
        by[p["id"]] = p
        by[str(p["n"])] = p
        by[p["n"]] = p
    return data, by


# ---- rich text ------------------------------------------------------------
_TOKEN = re.compile(r"(\[\[.*?\]\]|\*\*.*?\*\*)")


def parse_markup(text: str):
    """'a **b** [[c]]' -> [(text, bold, red)]"""
    out = []
    for part in _TOKEN.split(text):
        if not part:
            continue
        red = bold = False
        if part.startswith("[[") and part.endswith("]]"):
            red, part = True, part[2:-2]
        if part.startswith("**") and part.endswith("**"):
            bold, part = True, part[2:-2]
        out.append((part, bold, red))
    return out


def _set_color(rPr, hex_):
    for tag in ("a:solidFill", "a:gradFill", "a:noFill", "a:schemeClr"):
        for e in rPr.findall(qn(tag)):
            rPr.remove(e)
    fill = etree.SubElement(rPr, qn("a:solidFill"))
    etree.SubElement(fill, qn("a:srgbClr")).set("val", hex_)
    # solidFill must precede latin/ea/cs etc.
    rPr.remove(fill)
    insert_at = 0
    for i, ch in enumerate(rPr):
        if etree.QName(ch).localname in ("ln",):
            insert_at = i + 1
    rPr.insert(insert_at, fill)


def _fill_paragraph(p_el, text, tmpl_rPr):
    for r in p_el.findall(qn("a:r")) + p_el.findall(qn("a:br")) + p_el.findall(qn("a:fld")):
        p_el.remove(r)
    end = p_el.find(qn("a:endParaRPr"))
    for seg, bold, red in parse_markup(text):
        r = etree.Element(qn("a:r"))
        rPr = copy.deepcopy(tmpl_rPr) if tmpl_rPr is not None else etree.Element(qn("a:rPr"))
        rPr.tag = qn("a:rPr")
        if bold:
            rPr.set("b", "1")
        if red:
            _set_color(rPr, RED)
        r.append(rPr)
        t = etree.SubElement(r, qn("a:t"))
        t.text = seg
        if end is not None:
            end.addprevious(r)
        else:
            p_el.append(r)


def fill_text(shape, value):
    """Replace a shape's text, keeping the first run's formatting.

    value: str (\n = new paragraph) or list[str] (one paragraph each).
    """
    if not shape.has_text_frame:
        raise ValueError(f"shape {shape.shape_id} has no text")
    items = value if isinstance(value, list) else str(value).split("\n")
    txBody = shape.text_frame._txBody
    paras = txBody.findall(qn("a:p"))
    # template paragraph: first one that holds text, else the first
    def first_rpr(p):
        for r in p.findall(qn("a:r")):
            if r.find(qn("a:t")) is not None and (r.find(qn("a:t")).text or "").strip():
                return r.find(qn("a:rPr"))
        e = p.find(qn("a:endParaRPr"))
        return e
    text_paras = [p for p in paras if "".join(t.text or "" for t in p.iter(qn("a:t"))).strip()]
    tmpl_list = text_paras or paras
    new_paras = []
    for i, item in enumerate(items):
        src = tmpl_list[min(i, len(tmpl_list) - 1)]
        p = copy.deepcopy(src)
        rpr = first_rpr(src)
        _fill_paragraph(p, item, rpr)
        new_paras.append(p)
    for p in paras:
        txBody.remove(p)
    for p in new_paras:
        txBody.append(p)


FOOTER_TEXT = "Confidential"  # neutral template label; the Huawei library uses "Huawei Confidential". Deck.set_footer() changes either


_FOOTERS = {FOOTER_TEXT, "Huawei Confidential"}


def _is_footer(sh):
    """Footer label and page-number fields copied onto some slides."""
    if not sh.has_text_frame:
        return False
    if sh._element.find(".//" + qn("a:fld")) is not None:
        return True
    t = sh.text_frame.text.strip()
    return t in _FOOTERS or (t.isdigit() and (sh.top or 0) > Inches(6.8))


def _iter_shapes(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == 6:  # group
            yield from _iter_shapes(sh.shapes)


# ---- slide handle ---------------------------------------------------------
class HSlide:
    def __init__(self, deck, slide, pattern):
        self.deck, self.slide, self.pattern = deck, slide, pattern
        self.title_id = pattern.get("title_id")
        self._touched = set()
        self._orig_ids = {sh.shape_id for sh in _iter_shapes(slide.shapes)}

    # lookup: slot/unit names from assets/pattern_schema.json, or raw shape ids
    @property
    def schema(self):
        return self.deck.schema.get(self.pattern["id"], {"slots": {}, "units": {}})

    def resolve(self, key):
        if isinstance(key, int) or str(key).isdigit():
            return int(key)
        sch = self.schema
        if key in sch["slots"]:
            return sch["slots"][key]["id"]
        if key in sch["units"]:
            return sch["units"][key]["id"]
        near = [k for k in list(sch["slots"]) + list(sch["units"]) if k.split("_")[0] == str(key).split("_")[0]]
        raise KeyError(f"pattern {self.pattern['id']}: no slot or unit named {key!r}. "
                       f"Similar: {near[:12]}. See references/slots.md")

    def slots(self):
        """Names, limits and placeholder text of this pattern's slots."""
        return {k: (v["max_chars"], v["sample"]) for k, v in self.schema["slots"].items()}

    def shape(self, sid):
        sid = self.resolve(sid)
        for sh in _iter_shapes(self.slide.shapes):
            if sh.shape_id == sid:
                return sh
        raise KeyError(f"pattern {self.pattern['id']}: no shape id {sid}")

    # text
    def set(self, sid, value):
        key = sid
        sid = self.resolve(sid)
        meta = next((v for v in self.schema["slots"].values() if v["id"] == sid), None)
        if meta:
            items = value if isinstance(value, list) else str(value).split("\n")
            plain = re.sub(r"\*\*|\[\[|\]\]", "", " ".join(items))
            if len(plain) > meta["max_chars"]:
                msg = f"slot {key!r} holds {meta['max_chars']} chars; got {len(plain)}: {plain[:40]!r}"
                if getattr(self.deck, "strict", False):
                    raise ValueError(f"pattern {self.pattern['id']}: {msg}")
                self.deck.warnings.append((getattr(self, "index", 0), self.pattern["id"], msg))
        fill_text(self.shape(sid), value)
        self._touched.add(sid)
        return self

    def fill(self, mapping: dict):
        for k, v in mapping.items():
            self.set(k, v)
        return self

    def title(self, text, prefix=None):
        """Set the slide title. prefix puts a red bold lead-in before the claim:
        title("沿着三条路径突破", prefix="智算专项") -> **智算专项：**沿着三条路径突破
        (a full-width colon for Chinese, ': ' for English)."""
        if not self.title_id:
            # e.g. a closing slide whose "Thank you" lives on the master: nothing to set
            if self.schema.get("slots"):
                _warn(self, f"pattern {self.pattern['id']} has no title slot; title ignored")
            return self
        if prefix:
            sep = "：" if has_cjk(f"{prefix}{text}") else ": "
            text = f"[[**{prefix}{sep}**]]{text}"
        return self.set(self.title_id, text)

    def delete(self, *sids):
        """Remove shapes by slot name, unit name (whole group) or shape id."""
        for key in sids:
            sid = self.resolve(key)
            sh = self.shape(sid)
            for inner in _iter_shapes([sh]):
                self._touched.add(inner.shape_id)
            sh._element.getparent().remove(sh._element)
        return self

    def clear_untouched(self, keep=()):
        """Blank every text slot not set (avoids leftover sample text)."""
        keep = {int(k) for k in keep}
        for sh in list(_iter_shapes(self.slide.shapes)):
            if sh.shape_id not in self._orig_ids:
                continue
            if sh.has_text_frame and sh.shape_id not in self._touched and sh.shape_id not in keep:
                if sh.text_frame.text.strip() and not _is_footer(sh):
                    fill_text(sh, "")
        return self

    def replace_picture(self, sid, image_path):
        """Swap the image inside a picture shape, keeping size, crop and effects."""
        sh = self.shape(sid)
        blip = sh._element.find(".//" + qn("a:blip"))
        _, rId = self.slide.part.get_or_add_image_part(str(image_path))
        blip.set(qn("r:embed"), rId)
        for ext in list(blip.iter("{%s}svgBlip" % ASVG)):
            ext.getparent().getparent().remove(ext.getparent())
        self._touched.add(int(sid))
        return self

    def notes(self, text):
        """Speaker notes. Sources added with source() are kept below the notes."""
        self._notes = text
        return self._write_notes()

    def _write_notes(self):
        parts = [getattr(self, "_notes", "")] + list(getattr(self, "_sources", []))
        self.slide.notes_slide.notes_text_frame.text = "\n".join(p for p in parts if p)
        return self

    def leftovers(self):
        """Text shapes still holding the library's sample text."""
        out = []
        for sh in _iter_shapes(self.slide.shapes):
            if _is_footer(sh):
                continue
            if sh.shape_id not in self._orig_ids:
                continue
            if sh.has_text_frame and sh.shape_id not in self._touched and sh.text_frame.text.strip():
                out.append((sh.shape_id, sh.text_frame.text.strip()[:60]))
        return out

    # ---- components (inches) ----------------------------------------------
    def _sp(self, kind, x, y, w, h):
        return self.slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))

    def _no_line(self, sh):
        sh.line.fill.background()

    def _shadow(self, sh, blur=317500, alpha=5000, dist=None, dir_=None):
        spPr = sh._element.spPr
        for e in spPr.findall(qn("a:effectLst")):
            spPr.remove(e)
        eff = etree.SubElement(spPr, qn("a:effectLst"))
        sd = etree.SubElement(eff, qn("a:outerShdw"), blurRad=str(blur), algn="ctr", rotWithShape="0")
        if dist:
            sd.set("dist", str(dist)); sd.set("dir", str(dir_ or 5400000))
        c = etree.SubElement(sd, qn("a:prstClr"), val="black")
        etree.SubElement(c, qn("a:alpha"), val=str(alpha))

    def _grad(self, sh, stops, angle=16200000):
        """stops: [(pos 0-100000, hex, alpha 0-100000)]"""
        spPr = sh._element.spPr
        for tag in ("a:solidFill", "a:gradFill", "a:noFill"):
            for e in spPr.findall(qn(tag)):
                spPr.remove(e)
        g = etree.Element(qn("a:gradFill"), rotWithShape="1")
        gs = etree.SubElement(g, qn("a:gsLst"))
        for pos, hx, al in stops:
            s = etree.SubElement(gs, qn("a:gs"), pos=str(pos))
            c = etree.SubElement(s, qn("a:srgbClr"), val=hx)
            etree.SubElement(c, qn("a:alpha"), val=str(al))
        etree.SubElement(g, qn("a:lin"), ang=str(angle), scaled="0")
        geom = spPr.find(qn("a:prstGeom"))
        geom.addnext(g)

    def text(self, x, y, w, h, value, size=12, color=DARK, bold=False, align="l",
             anchor="t", font=None, line_spacing=None):
        tb = self.slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        items = value if isinstance(value, list) else str(value).split("\n")
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
            if line_spacing:
                p.line_spacing = line_spacing
            for seg, b, red in parse_markup(item):
                r = p.add_run()
                r.text = seg
                _font(r, size, bold or b, RED if red else color, latin=font)
        _fix_widows(tb, w, size, bold)
        return tb

    def heading(self, x, y, w, value, size=14, align="c", color=RED):
        """Red section heading, the deck's standard sub-heading style."""
        return self.text(x, y, w, 0.35, value, size=size, color=color, bold=True, align=align, anchor="m")

    def bullets(self, x, y, w, h, items, size=11, color=DARK, bullet_color=RED, gap_pt=4,
                anchor="t", numbered=False):
        """Bulleted (or numbered 1. 2. 3.) list; each item is one paragraph."""
        tb = self.text(x, y, w, h, items, size=size, color=color, anchor=anchor)
        ind = 0.2 if numbered else 0.16
        for i, p in enumerate(tb.text_frame.paragraphs):
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(Emu(Inches(ind)))); pPr.set("indent", str(-Emu(Inches(ind))))
            if i:  # space between items, not above the first one
                sb = etree.SubElement(pPr, qn("a:spcBef")); etree.SubElement(sb, qn("a:spcPts"), val=str(gap_pt * 100))
            bc = etree.SubElement(pPr, qn("a:buClr")); etree.SubElement(bc, qn("a:srgbClr"), val=bullet_color)
            etree.SubElement(pPr, qn("a:buFont"), typeface="Arial")
            if numbered:
                etree.SubElement(pPr, qn("a:buAutoNum"), type="arabicPeriod")
            else:
                etree.SubElement(pPr, qn("a:buChar"), char="•")
        _fix_widows(tb, w - ind, size)  # re-check with the indent the bullets take
        return tb

    def card(self, x, y, w, h, style="gray", radius=0.06):
        """style: gray (signature soft gradient panel), white (shadowed tile),
        red (solid red block), outline (thin gray border)."""
        sh = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        sh.adjustments[0] = radius
        if style == "gray":
            self._grad(sh, [(0, GRAY_LINE, 0), (100000, GRAY_LINE, 45000)], angle=5400000)
            sh.line.color.rgb = RGBColor.from_string(WHITE); sh.line.width = Pt(1)
            self._shadow(sh, blur=254000, alpha=8000)
        elif style == "white":
            sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(WHITE)
            sh.line.color.rgb = RGBColor.from_string(GRAY_SOFT); sh.line.width = Pt(0.75)
            self._shadow(sh, blur=254000, alpha=12000)
        elif style == "red":
            sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(RED); self._no_line(sh)
        elif style == "outline":
            sh.fill.background(); sh.line.color.rgb = RGBColor.from_string(GRAY_LINE); sh.line.width = Pt(0.75)
        elif style == "red-outline":
            sh.fill.background(); sh.line.color.rgb = RGBColor.from_string(RED); sh.line.width = Pt(1)
            sh.line.dash_style = 4  # dash
        sh.text_frame.text = ""
        return sh

    def band(self, x, y, w, h, style="gray"):
        """Soft trapezoid/plinth band under a row of items (deck motif)."""
        sh = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        sh.adjustments[0] = 0.5
        self._grad(sh, [(0, GRAY_LINE, 60000), (100000, GRAY_LINE, 0)], angle=5400000)
        self._no_line(sh)
        return sh

    def pill(self, x, y, w, h, value, active=False, size=10, bold=None):
        sh = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        sh.adjustments[0] = 0.5
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(RED if active else WHITE)
        sh.line.color.rgb = RGBColor.from_string(RED if active else GRAY_LINE); sh.line.width = Pt(0.75)
        if not active:
            self._shadow(sh, blur=101600, alpha=8000, dist=38100)
        tf = sh.text_frame; tf.margin_left = tf.margin_right = Inches(0.05)
        tf.margin_top = tf.margin_bottom = 0; tf.word_wrap = True
        _write_label(tf, value, size, w_in=w - 0.12, bold=True if active else bold, color=WHITE if active else DARK)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        return sh

    def stat(self, x, y, w, value, label, size=28, label_size=10, align="c", color=RED):
        """Big red number with a gray caption (the deck's KPI callout)."""
        self.text(x, y, w, size / 72 * 1.25, value, size=size, color=color, bold=True, align=align, anchor="b")
        return self.text(x, y + size / 72 * 1.3, w, 0.45, label, size=label_size, color=GRAY, align=align)

    def icon(self, x, y, size, icon, circle=True, circle_scale=1.0):
        """Place a library icon (name like 'cloud' or 'cloud-red', an id, or a file path); optionally on a
        white shadowed circle like the deck's KPI icons."""
        path = find_icon(icon)
        if circle:
            c = self._sp(MSO_SHAPE.OVAL, x, y, size, size)
            c.fill.solid(); c.fill.fore_color.rgb = RGBColor.from_string(WHITE)
            c.line.color.rgb = RGBColor.from_string(GRAY_SOFT); c.line.width = Pt(0.75)
            self._shadow(c, blur=254000, alpha=15000)
            pad = size * 0.27 / circle_scale
            return self._picture(path, x + pad, y + pad, size - 2 * pad)
        return self._picture(path, x, y, size)

    def _picture(self, path, x, y, size):
        from PIL import Image
        png = str(path)
        im = Image.open(png)
        ar = im.size[0] / im.size[1]
        w, h = (size, size / ar) if ar >= 1 else (size * ar, size)
        pic = self.slide.shapes.add_picture(png, Inches(x + (size - w) / 2), Inches(y + (size - h) / 2), Inches(w), Inches(h))
        svg = Path(png).with_suffix(".svg")
        if svg.exists():  # attach the vector version, as PowerPoint does
            from pptx.opc.package import Part
            from pptx.opc.packuri import PackURI
            pkg = self.slide.part.package
            n = len([p for p in pkg.iter_parts() if str(p.partname).endswith(".svg")]) + 1
            part = Part(PackURI(f"/ppt/media/hwsvg{n}_{id(pic)}.svg"), "image/svg+xml", pkg, svg.read_bytes())
            rId = self.slide.part.relate_to(part, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
            blip = pic._element.find(".//" + qn("a:blip"))
            extLst = etree.SubElement(blip, qn("a:extLst"))
            ext = etree.SubElement(extLst, qn("a:ext"), uri="{96DAC541-7B7A-43D3-8B79-37D633B846F1}")
            sb = etree.SubElement(ext, "{%s}svgBlip" % ASVG, nsmap={"asvg": ASVG})
            sb.set(qn("r:embed"), rId)
        return pic

    def image(self, path, x, y, w=None, h=None, rounded=False):
        pic = self.slide.shapes.add_picture(str(path), Inches(x), Inches(y),
                                            Inches(w) if w else None, Inches(h) if h else None)
        if rounded:
            geom = pic._element.spPr.find(qn("a:prstGeom"))
            geom.set("prst", "roundRect")
        return pic

    def arrow(self, x, y, w, h, direction="right", color=GRAY_LINE):
        kind = {"right": MSO_SHAPE.CHEVRON, "down": MSO_SHAPE.DOWN_ARROW, "up": MSO_SHAPE.UP_ARROW}[direction]
        sh = self._sp(kind, x, y, w, h)
        self._grad(sh, [(0, color, 20000), (100000, color, 100000)], angle=0)
        self._no_line(sh)
        return sh

    def line(self, x1, y1, x2, y2, color=GRAY_LINE, width=0.75, dash=False):
        from pptx.enum.shapes import MSO_CONNECTOR
        ln = self.slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        ln.line.color.rgb = RGBColor.from_string(color); ln.line.width = Pt(width)
        if dash:
            ln.line.dash_style = 4
        return ln

    def key_message(self, value, y=6.18, x=None, w=7.2, size=13):
        """Red banner with white text: the slide's takeaway (deck's closing strip)."""
        x = (13.333 - w) / 2 if x is None else x
        sh = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, 0.42)
        sh.adjustments[0] = 0.12
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(RED); self._no_line(sh)
        tf = sh.text_frame; tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        for seg, b, _ in parse_markup(value):
            r = p.add_run(); r.text = seg; r.font.size = Pt(size); r.font.bold = True
            r.font.color.rgb = RGBColor.from_string(WHITE); r.font.name = FONT_LATIN
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        return sh

    def source(self, value, on_slide=False, y=6.68):
        """Record where the slide's facts come from. By default the source goes into the speaker
        notes, so it can be checked but is not shown on the slide. on_slide=True prints it as an
        8 pt gray line above the footer instead."""
        if on_slide:
            return self.text(GRID["left"], y, GRID["width"], 0.2, value, size=8, color=GRAY_MID)
        self._sources = getattr(self, "_sources", []) + [value]
        return self._write_notes()

    def section_tabs(self, labels, active, x=None, y=0.12, w_each=0.78, h=0.22):
        """Top-right breadcrumb tabs showing where the slide sits in the deck."""
        w_each = max([w_each] + [text_width_in(str(lab), 8) + .15 for lab in labels])
        if w_each * len(labels) > GRID["width"]:
            raise ValueError("Shorten section tabs to fit the header")
        x = 12.53 - w_each * len(labels) if x is None else x
        for i, lab in enumerate(labels):
            on = (i == active) or (lab == active)
            sh = self._sp(MSO_SHAPE.RECTANGLE, x + i * w_each, y, w_each - 0.03, h)
            sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string("A0A0A0" if on else GRAY_SOFT)
            self._no_line(sh)
            tf = sh.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
            r = p.add_run(); r.text = lab; r.font.size = Pt(8); r.font.name = FONT_LATIN
            r.font.color.rgb = RGBColor.from_string(WHITE if on else GRAY_MID)
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    def table(self, x, y, w, rows, col_widths=None, size=9, row_h=0.32, first_col_red=False):
        """Table: light gray header, hairline rules, no heavy borders."""
        nr, nc = len(rows), len(rows[0])
        gt = self.slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
        tbl = gt.table
        tblPr = tbl._tbl.tblPr
        for a_ in ("firstRow", "bandRow"):
            tblPr.set(a_, "0")
        sid = tblPr.find(qn("a:tableStyleId"))
        if sid is not None:
            sid.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # No Style, Table Grid
        cws = col_widths or [w / nc] * nc
        for i, cw in enumerate(cws):
            tbl.columns[i].width = Inches(cw)
        num = re.compile(r"^[\s\d.,%+\-–~×x/$¥€]+[A-Za-z%万亿倍个]{0,4}$")
        numeric = [all(num.match(_plain(r_[c])) for r_ in rows[1:] if _plain(r_[c]).strip()) and len(rows) > 1
                   for c in range(nc)]
        total = 0.0
        for r_i, row in enumerate(rows):
            need = max(_h(_plain(v), cws[c_] - 0.12, size, bold=r_i == 0) for c_, v in enumerate(row)) + 0.1
            rh = max(row_h, need)
            tbl.rows[r_i].height = Inches(rh)
            total += rh
            for c_i, val in enumerate(row):
                cell = tbl.cell(r_i, c_i)
                cell.margin_left = cell.margin_right = Inches(0.06)
                cell.margin_top = cell.margin_bottom = Inches(0.03)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                head = r_i == 0
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor.from_string(GRAY_SOFT if head else WHITE)
                tf = cell.text_frame
                p = tf.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER if numeric[c_i] else PP_ALIGN.LEFT
                for seg, b, red in parse_markup(str(val)):
                    clr = RED if (red or (first_col_red and c_i == 0 and not head)) else DARK
                    _font(p.add_run(), size, head or b or (first_col_red and c_i == 0), clr).text = seg
                tcPr = cell._tc.get_or_add_tcPr()
                for side in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                    ln = etree.SubElement(tcPr, qn(side), w="6350")
                    if side in ("a:lnL", "a:lnR"):
                        etree.SubElement(ln, qn("a:noFill"))
                    else:
                        sf = etree.SubElement(ln, qn("a:solidFill"))
                        etree.SubElement(sf, qn("a:srgbClr"), val=GRAY_LINE)
                # schema order: borders before fill
                fill = tcPr.find(qn("a:solidFill"))
                if fill is not None:
                    tcPr.remove(fill); tcPr.append(fill)
        self.last_bottom = y + total  # tables grow to fit their text; stack the next block from here
        return gt

    def chart(self, kind, x, y, w, h, categories, series: dict, highlight_last=True,
              number_format=None, legend=None, size=9):
        """Native, editable chart in the deck's palette: gray series, red highlight.
        number_format defaults to whole numbers, or one decimal when any value has decimals."""
        if number_format is None:
            vals_ = [v for vs in series.values() for v in vs if v is not None]
            number_format = '#,##0.0' if any(float(v) != int(v) for v in vals_) else '#,##0'
        ct = {"bar": XL_CHART_TYPE.COLUMN_CLUSTERED, "hbar": XL_CHART_TYPE.BAR_CLUSTERED,
              "line": XL_CHART_TYPE.LINE_MARKERS, "stacked": XL_CHART_TYPE.COLUMN_STACKED,
              "pie": XL_CHART_TYPE.DOUGHNUT}[kind]
        cd = CategoryChartData(); cd.categories = categories
        for name, vals in series.items():
            cd.add_series(name, vals)
        gf = self.slide.shapes.add_chart(ct, Inches(x), Inches(y), Inches(w), Inches(h), cd)
        ch = gf.chart
        ch.font.size = Pt(size); ch.font.name = FONT_LATIN; ch.font.color.rgb = RGBColor.from_string(GRAY)
        ch.has_title = False
        ch.has_legend = legend if legend is not None else len(series) > 1
        if ch.has_legend:
            from pptx.enum.chart import XL_LEGEND_POSITION
            ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
        palette = [RED, "A0A0A0", "D9D9D9", "6E6E6E", "E9002F", "BFBFBF"]
        plot = ch.plots[0]
        if kind != "pie":
            try:
                plot.gap_width = 80
            except Exception:
                pass
            va = ch.value_axis
            va.has_major_gridlines = True
            va.major_gridlines.format.line.color.rgb = RGBColor.from_string("EDEDED")
            va.format.line.fill.background(); va.visible = kind == "line"
            ca = ch.category_axis
            ca.format.line.color.rgb = RGBColor.from_string(GRAY_LINE)
            ca.tick_labels.font.size = Pt(size)
        plot.has_data_labels = True
        dl = plot.data_labels; dl.font.size = Pt(size); dl.number_format = number_format
        dl.number_format_is_linked = False
        if kind in ("bar", "hbar", "line"):
            dl.position = XL_LABEL_POSITION.OUTSIDE_END if kind != "line" else XL_LABEL_POSITION.ABOVE
        for i, s in enumerate(plot.series):
            col = palette[i % len(palette)] if len(series) > 1 else "BFBFBF"
            if kind == "line":
                s.format.line.color.rgb = RGBColor.from_string(col if len(series) > 1 else RED)
                s.format.line.width = Pt(2)
                s.marker.format.fill.solid(); s.marker.format.fill.fore_color.rgb = RGBColor.from_string(col if len(series) > 1 else RED)
                s.smooth = False
            elif kind == "pie":
                for j, pt in enumerate(s.points):
                    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(palette[j % len(palette)])
            else:
                s.format.fill.solid(); s.format.fill.fore_color.rgb = RGBColor.from_string(col)
                if len(series) == 1 and highlight_last:
                    pt = s.points[len(categories) - 1]
                    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(RED)
        return gf


# ---- deck -----------------------------------------------------------------
def _icon_dir(folder=None):
    """Icons ship as one archive (icons.zip) to stay under the skill's file limit.
    They are unpacked once into a cache folder next to the system temp dir."""
    folder = Path(folder or ICONS)
    z = folder / "icons.zip"
    if not z.exists():
        sprite = folder / "icons-sprite.json"
        if sprite.exists():  # packages without archives: one sprite image plus an index
            return _sprite_dir(folder)
        return folder
    import tempfile, zipfile
    st = z.stat()
    cache = Path(tempfile.gettempdir()) / f"hwppt_icons_{st.st_size}_{int(st.st_mtime)}"
    if not (cache / ".ok").exists():
        cache.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(z) as zf:
            for n in zf.namelist():
                if "/" in n or "\\" in n or n.startswith("."):
                    continue  # flat archive only
                (cache / n).write_bytes(zf.read(n))
        (cache / ".ok").write_text("ok")
    return cache


def _sprite_dir(folder):
    """Cut icons-sprite.png into one PNG per icon, once, in a cache folder."""
    import tempfile
    from PIL import Image
    idx = folder / "icons-sprite.json"
    st = (folder / "icons-sprite.png").stat()
    cache = Path(tempfile.gettempdir()) / f"hwppt_sprite_{st.st_size}_{int(st.st_mtime)}"
    if not (cache / ".ok").exists():
        cache.mkdir(parents=True, exist_ok=True)
        boxes = json.loads(idx.read_text(encoding="utf-8"))
        with Image.open(folder / "icons-sprite.png") as sheet:
            for name, (x, y, w, h) in boxes.items():
                sheet.crop((x, y, x + w, y + h)).save(cache / name)
        (cache / ".ok").write_text("ok")
    return cache


PRIVATE_ICONS = next((d for d in (ROOT / "assets" / "private_library" / "icons", ROOT / "assets" / "library" / "icons")
                      if (d / "icons.zip").exists() or (d / "icons.json").exists()), ROOT / "assets" / "library" / "icons")


def _find_in(d, icon):
    hits = sorted(d.glob(f"{icon}-*.png")) + sorted(d.glob(f"{icon}*.png")) + sorted(d.glob(f"{icon}*.jpeg")) + sorted(d.glob(f"{icon}*.jpg"))
    if not hits:
        hits = sorted(d.glob(f"i[0-9][0-9][0-9]-{icon}.png")) or sorted(d.glob(f"*{icon}*.png"))
    return hits[0] if hits else None


def find_icon(icon):
    """Path to an icon by name ('globe', 'cloud-red', 'flag-malaysia'), id or file path.
    With a private icon set installed (assets/private_library/icons), 'hw:<name or id>' picks
    from it, and names the public set lacks are looked up there too."""
    p = Path(str(icon))
    if p.exists():
        return p
    icon = str(icon)
    private = PRIVATE_ICONS if (PRIVATE_ICONS / "icons.zip").exists() or (PRIVATE_ICONS / "icons.json").exists() else None
    if icon.startswith("hw:"):
        hit = _find_in(_icon_dir(private), icon[3:]) if private else None
    else:
        hit = _find_in(_icon_dir(), icon) or (_find_in(_icon_dir(private), icon) if private else None)
    if hit is None:
        near = nearest_icons(icon)
        if not near or os.environ.get("HWPPT_STRICT_ICONS"):
            raise FileNotFoundError(f"icon {icon!r} not found (closest: {', '.join(near) or 'none'}); "
                                    f"see assets/icons/catalog-icons.jpg, catalog-flags.jpg and icons.json")
        ICON_SUBSTITUTES[icon] = near[0]   # Deck.check() reports every substitution
        hit = find_icon(("hw:" if icon.startswith("hw:") else "") + near[0])
    return hit


ICON_SUBSTITUTES = {}


def icon_names(private=False):
    """Icon names available in the public set (or the Huawei/private set with private=True)."""
    d = _icon_dir(PRIVATE_ICONS) if private else _icon_dir()
    names = set()
    for f in d.glob("*.png"):
        n = f.stem
        names.add(n.split("-", 1)[1] if re.match(r"^i\d{3}-", n) else n)
    return sorted(names)


def nearest_icons(icon, n=3):
    """Closest real icon names for a guessed one ('folder-git-2' -> 'git-branch', 'folder', ...):
    shared words first, then spelling."""
    import difflib
    private = icon.startswith("hw:")
    want = icon[3:] if private else icon
    names = icon_names(private)
    red = want.endswith("-red")
    words = {w for w in re.split(r"[-_ ]+", want.lower().removesuffix("-red")) if w and not w.isdigit()}
    def score(name):
        if name.endswith("-red") != red:
            return -1
        nw = set(re.split(r"[-_ ]+", name.lower().removesuffix("-red")))
        overlap = len(words & nw) / max(1, len(words | nw))
        return overlap + 0.6 * difflib.SequenceMatcher(None, want.lower(), name.lower()).ratio()
    ranked = sorted(names, key=score, reverse=True)
    return [r for r in ranked[:n] if score(r) >= 0.45]


class Deck:
    def __init__(self, library=None):
        self.library, self._patterns_path, self._schema_path = resolve_library(library)
        self.prs = Presentation(str(self.library))
        self.patterns, self.by = _load_patterns(self._patterns_path)
        self._lib = list(self.prs.slides._sldIdLst)  # library slide ids
        self._lib_slides = list(self.prs.slides)
        self.slides: list[HSlide] = []

    _FALLBACK = {"divider-tech": "divider", "divider-ai": "divider-tech", "divider-cloud": "divider"}

    def pattern(self, key):
        k = key
        while isinstance(k, str) and k not in self.by and k in self._FALLBACK:
            k = self._FALLBACK[k]  # e.g. a private library without a second divider
        if k is not key and k in self.by:
            return self.by[k]
        try:
            return self.by[key] if not isinstance(key, str) or key in self.by else self.by[key]
        except KeyError:
            raise KeyError(f"unknown pattern {key!r}; see {self._patterns_path} (python scripts/inspect_pattern.py lists them)")

    def add(self, key) -> HSlide:
        pat = self.pattern(key)
        src = self._lib_slides[pat["n"] - 1]
        new = self.prs.slides.add_slide(src.slide_layout)
        # python-pptx caches the spTree object, so copy INTO the existing cSld
        dst_cSld = new._element.cSld
        src_cSld = src._element.cSld
        for ch in list(dst_cSld):
            dst_cSld.remove(ch)
        for k, v in src_cSld.attrib.items():
            dst_cSld.set(k, v)
        dst_sp = None
        for ch in src_cSld:
            if etree.QName(ch).localname == "spTree":
                dst_sp = new.shapes._spTree
                for c in list(dst_sp):
                    dst_sp.remove(c)
                for c in ch:
                    dst_sp.append(copy.deepcopy(c))
                dst_cSld.append(dst_sp)
            else:
                dst_cSld.append(copy.deepcopy(ch))
        for ch in list(new._element):
            if ch is not dst_cSld:
                new._element.remove(ch)
        rid_map = {}
        for rId, rel in src.part.rels.items():
            if rel.reltype.endswith("/notesSlide") or rel.reltype.endswith("/slideLayout"):
                if rel.reltype.endswith("/slideLayout"):
                    rid_map[rId] = new.part.relate_to(new.slide_layout.part, rel.reltype)
                continue
            if rel.is_external:
                rid_map[rId] = new.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
            else:
                rid_map[rId] = new.part.relate_to(rel.target_part, rel.reltype)
        for ch in src._element:
            if ch is not src_cSld:
                new._element.append(copy.deepcopy(ch))
        for k, v in src._element.attrib.items():
            new._element.set(k, v)
        new._element.attrib.pop("show", None)
        rattrs = [qn("r:embed"), qn("r:link"), qn("r:id"), qn("r:pict"), qn("r:dm"), qn("r:lo"), qn("r:qs"), qn("r:cs")]
        for el in new._element.iter():
            for a_ in rattrs:
                v = el.get(a_)
                if v and v in rid_map:
                    el.set(a_, rid_map[v])
        hs = HSlide(self, new, pat)
        self.slides.append(hs)
        return hs

    def review(self, *args, **kwargs):
        from review import review
        return review(self, *args, **kwargs)

    def blank(self, title=None, prefix=None) -> HSlide:
        s = self.add("blank")
        if title is not None:
            s.title(title, prefix=prefix)
        return s

    def leftovers(self):
        out = []
        for i, s in enumerate(self.slides, 1):
            if s.pattern["id"] in ("closing",):
                continue
            for sid, t in s.leftovers():
                out.append((i, s.pattern["id"], sid, t))
        return out

    def set_footer(self, text):
        """Change the classification footer everywhere (masters, layouts, slides)."""
        _FOOTERS.add(text)
        parts = list(self.prs.slide_masters) + [l for m in self.prs.slide_masters for l in m.slide_layouts] + list(self.prs.slides)
        for obj in parts:
            for sh in _iter_shapes(obj.shapes):
                if sh.has_text_frame and sh.text_frame.text.strip() in (FOOTER_TEXT, "Huawei Confidential"):
                    fill_text(sh, text)
        return self

    def save(self, path, drop_library=True):
        if drop_library:
            lst = self.prs.slides._sldIdLst
            for sldId in self._lib:
                rId = sldId.get(qn("r:id"))
                lst.remove(sldId)
                self.prs.part.drop_rel(rId)
        self.prs.save(str(path))
        return path


# ===========================================================================
# Text measurement (real font metrics when a font file is found)
# ===========================================================================
_FONT_CACHE = {}
_FONT_DIRS = ["C:/Windows/Fonts", str(Path.home() / "AppData/Local/Microsoft/Windows/Fonts"),
              "/Library/Fonts", str(Path.home() / "Library/Fonts"), "/System/Library/Fonts/Supplemental",
              "/usr/share/fonts", str(Path.home() / ".fonts"), str(Path.home() / ".local/share/fonts")]
_CANDIDATES = {
    "latin": ["HuaweiSans-Regular.ttf", "HuaweiSans-Medium.ttf", "Huawei Sans.ttf", "arial.ttf", "Arial.ttf",
              "LiberationSans-Regular.ttf", "DejaVuSans.ttf"],
    "latin_b": ["HuaweiSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"],
    "cjk": ["msyh.ttc", "msyh.ttf", "PingFang.ttc", "NotoSansCJK-Regular.ttc", "NotoSansSC-Regular.otf", "wqy-microhei.ttc"],
}


def _find_font_file(kind):
    if kind in _FONT_CACHE:
        return _FONT_CACHE[kind]
    found = None
    for name in _CANDIDATES[kind]:
        for d in _FONT_DIRS:
            if not os.path.isdir(d):
                continue
            hits = list(Path(d).rglob(name))
            if hits:
                found = str(hits[0]); break
        if found:
            break
    _FONT_CACHE[kind] = found
    return found


def _pil_font(pt, bold=False, cjk=False):
    from PIL import ImageFont
    kind = "cjk" if cjk else ("latin_b" if bold else "latin")
    f = _find_font_file(kind) or (_find_font_file("latin") if not cjk else None)
    key = (f, pt)
    if f is None:
        return None
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(f, int(round(pt * 10)))  # 10 px per pt -> precision
    return _FONT_CACHE[key]


def _is_cjk(ch):
    return ("\u2e80" <= ch <= "\u9fff" or "\uf900" <= ch <= "\ufaff" or "\uff00" <= ch <= "\uffef"
            or "\u3000" <= ch <= "\u303f")


_CJK_RE = re.compile(r"[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]")


def has_cjk(text) -> bool:
    """True when the text holds Chinese (or other CJK) characters."""
    return bool(_CJK_RE.search(str(text)))


def lang_of(text) -> str:
    """'zh' for text with Chinese characters, else 'en'."""
    return "zh" if has_cjk(text) else "en"


def _plain(text) -> str:
    return re.sub(r"\*\*|\[\[|\]\]", "", str(text))


def _break_units(text):
    """Pieces a line may never be split inside: Latin words, and single CJK characters
    (normal Chinese text can break between any two characters)."""
    return re.findall(r"[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]|[^\s\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]+",
                      _plain(text))


def label_lines(text, w_in, pt, bold=False):
    """Wrap a short label only at spaces, so a word such as 主机迁移 or 'Kubernetes'
    is never split. Returns the lines (a single line when it fits)."""
    text = str(text)
    toks = text.split()
    if len(toks) < 2 or re.search(r"\[\[[^\]]*\s[^\]]*\]\]|\*\*[^*]*\s[^*]*\*\*", text):
        return [text]
    lines, cur = [], ""
    for tok in toks:
        trial = f"{cur} {tok}" if cur else tok
        if not cur or text_width_in(_plain(trial), pt, bold) <= w_in:
            cur = trial
        else:
            lines.append(cur); cur = tok
    lines.append(cur)
    return lines


def _font(run, size=None, bold=None, color=None, latin=None):
    """Set size, weight, color and both fonts (Latin + Chinese) on a run."""
    f = run.font
    if size is not None:
        f.size = Pt(size)
    if bold is not None:
        f.bold = bold
    if color is not None:
        f.color.rgb = RGBColor.from_string(color)
    f.name = latin or FONT_LATIN
    rPr = run._r.get_or_add_rPr()
    for e in rPr.findall(qn("a:ea")):
        rPr.remove(e)
    ea = etree.Element(qn("a:ea")); ea.set("typeface", FONT_EA)
    lat = rPr.find(qn("a:latin"))
    (lat.addnext(ea) if lat is not None else rPr.append(ea))
    return run


_CJ = "\u2e80-\u9fff\uf900-\ufaff\u3000-\u303f\uff00-\uffef"
_GAP = re.compile(rf"(?<=[{_CJ}]) +(?=[A-Za-z0-9(\[$¥€])|(?<=[A-Za-z0-9%+)\]]) +(?=[{_CJ}])")  # arrows, ·, | keep their spaces


def tighten_cjk(text, joiner=""):
    """Drop the space between Chinese and Latin/digits ('ABC 主权云' -> 'ABC主权云').
    Chinese corporate slides usually write mixed text without spaces, and Office/LibreOffice add their
    own East Asian-Latin spacing, so a typed space shows as a double gap. Labels pass
    joiner='\u200b' to keep an invisible break point."""
    return _GAP.sub(joiner, str(text))


def _write_label(tf, text, size, w_in=None, bold=True, color=None, align=None):
    """Fill a shape's text frame with a label, one paragraph per wrapped line.
    Spaces mark safe break points for measuring; next to Chinese they are written as
    zero-width break points so they never show as gaps."""
    color = color or DARK
    align = PP_ALIGN.CENTER if align is None else align
    lines = label_lines(text, w_in, size, bold) if w_in else [str(text)]
    lines = [tighten_cjk(ln, "\u200b") for ln in lines]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        for seg, b, red in parse_markup(ln):
            _font(p.add_run(), size, bold or b, RED if red else color).text = seg
    return lines


def text_width_in(text, pt, bold=False):
    """Width of a single line in inches (Huawei Sans ~= Arial metrics, +4% safety)."""
    total = 0.0
    latin = "".join(c for c in text if not _is_cjk(c))
    ncjk = len(text) - len(latin)
    f = _pil_font(pt, bold)
    if f is not None:
        total += f.getlength(latin) / 10 / 72
    else:
        total += len(latin) * pt * (0.56 if bold else 0.52) / 72
    total *= 1.04  # Latin: Huawei Sans ~= Arial metrics, small safety margin
    total += ncjk * pt / 72  # CJK glyphs (微软雅黑) advance exactly 1 em
    # renderers add East Asian-Latin spacing (~1/4 em) where Chinese meets Latin letters or digits
    total += len(_SEAM.findall(text)) * pt * 0.25 / 72
    return total


_SEAM = re.compile(r"(?<=[\u2e80-\u9fff\uf900-\ufaff])(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])(?=[\u2e80-\u9fff\uf900-\ufaff])")


def wrap_lines(text, w_in, pt, bold=False):
    """Number of lines a paragraph needs in a box of width w_in."""
    plain = re.sub(r"\*\*|\[\[|\]\]", "", text)
    if not plain:
        return 1
    lines, cur = 1, ""
    tokens = re.findall(r"[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]|[^\s\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]+\s*|\s+", plain)
    for tok in tokens:
        trial = cur + tok
        if text_width_in(trial.rstrip(), pt, bold) <= w_in or not cur:
            cur = trial
            if not cur.strip() == "" and text_width_in(cur.rstrip(), pt, bold) > w_in and len(cur.split()) == 1:
                # single long word: break it
                lines += int(text_width_in(cur, pt, bold) // w_in)
                cur = ""
        else:
            lines += 1
            cur = tok
    return lines


def line_split(text, w_in, pt, bold=False):
    """The lines a paragraph wraps into (Chinese may break between characters, Latin between words)."""
    plain = _plain(text)
    toks = re.findall(rf"[{_CJ}]|[^\s{_CJ}]+\s*|\s+", plain)
    lines, cur = [], ""
    for tok in toks:
        trial = cur + tok
        if not cur.strip() or text_width_in(trial.rstrip(), pt, bold) <= w_in:
            cur = trial
        else:
            lines.append(cur); cur = tok.lstrip()
    lines.append(cur)
    return lines


_PUNCT_END = "，。、；：！？）」』》,.;:!?)"


def _is_widow(lines):
    """True when a Chinese paragraph's last line holds only 1-2 characters (punctuation ignored)."""
    if len(lines) < 2:
        return False
    last = lines[-1].strip().rstrip(_PUNCT_END)
    return 0 < len(last) <= 2 and has_cjk(last)


def _fix_widows(tb, w_in, size, bold=False):
    """Pull a stray 1-2 character last line of a Chinese paragraph back up by giving that
    paragraph a right indent (marR), so the last line gets at least 3 characters while the
    paragraph keeps its line count. Other paragraphs in the box are untouched."""
    for p in tb.text_frame.paragraphs:
        t = p.text.strip()
        if len(t) < 6 or not has_cjk(t):
            continue
        pPr = p._p.get_or_add_pPr()
        pPr.set("marR", "0")  # explicit: some renderers carry the previous paragraph's indent over
        base = line_split(t, w_in, size, bold)
        if not _is_widow(base):
            continue
        step = size / 72 * 0.5
        k = 1
        while k * step <= w_in * 0.3:
            trial = line_split(t, w_in - k * step, size, bold)
            if len(trial) > len(base):
                break
            if not _is_widow(trial):
                pPr.set("marR", str(int(Inches(k * step))))
                break
            k += 1


def text_height_in(items, w_in, pt, bold=False, spacing=1.2, para_gap_pt=0):
    items = items if isinstance(items, list) else str(items).split("\n")
    n = sum(wrap_lines(t, w_in, pt, bold) for t in items)
    return n * pt * spacing / 72 + max(0, len(items) - 1) * para_gap_pt / 72


TYPE_SCALE = [6, 8, 9, 10.5, 12, 13, 15, 18, 22, 24, 28, 32, 40, 48]  # every size the deck may use


def snap(pt):
    """Largest scale step <= pt (8pt floor; 6pt only for breadcrumb tabs)."""
    if pt < 7:
        return 6
    return max([s for s in TYPE_SCALE if s <= pt + 0.01] or [8])


def fit_size(items, w_in, h_in, start=12, minimum=9, bold=False, para_gap_pt=0, label=False):
    """Largest size from start down to minimum that fits; returns (size, fits).

    Body text (label=False) may break between any two Chinese characters, like normal
    Chinese typesetting. Labels (label=True: tiles, pills, column titles) break only at
    spaces, so a Chinese word stays whole; the widest word must fit the width."""
    items = items if isinstance(items, list) else [items]
    if label:
        words = [_plain(wd) for t in items for wd in str(t).split()]
    else:
        words = [wd for t in items for wd in _break_units(t)]
    steps = [x for x in TYPE_SCALE if snap(minimum) <= x <= snap(start)][::-1] or [snap(start)]
    for size in steps:  # walk down the type scale, never to odd in-between sizes
        widest = max((text_width_in(wd, size, bold) for wd in words), default=0)
        if label:
            n = sum(len(label_lines(t, w_in, size, bold)) for t in items)
            need = n * size * 1.2 / 72 + max(0, len(items) - 1) * para_gap_pt / 72
        else:
            need = text_height_in(items, w_in, size, bold, para_gap_pt=para_gap_pt)
        if widest <= w_in and need <= h_in:
            return size, True
    return steps[-1], False


# ===========================================================================
# Auto-layout recipes (compact by default): positions are computed, so
# elements never collide. Every recipe returns the y (inches) of its bottom
# edge, so blocks can be stacked:  y = s.cards(..., y=1.5); s.kpis(..., y=y+0.2)
# ===========================================================================
DENSITY = {  # compact = the house style (dense, organized panels)
    "compact": dict(body=10.5, small=9, heading=12, title=15, stat=22, pad=0.10, gap=0.12, min=9),
    "comfortable": dict(body=12, small=10, heading=14, title=17, stat=26, pad=0.2, gap=0.25, min=9),
}
STYLE = dict(DENSITY["compact"])


def set_density(name="compact"):
    STYLE.clear(); STYLE.update(DENSITY[name])


def columns(n, x=None, w=None, gap=None):
    """[(x, w)] for n equal columns inside the content area."""
    x = GRID["left"] if x is None else x
    w = GRID["width"] if w is None else w
    gap = STYLE["gap"] if gap is None else gap
    cw = (w - gap * (n - 1)) / n
    return [(x + i * (cw + gap), cw) for i in range(n)]


def rows(n, y, h, gap=None):
    gap = STYLE["gap"] if gap is None else gap
    rh = (h - gap * (n - 1)) / n
    return [(y + i * (rh + gap), rh) for i in range(n)]


def _warn(slide, msg):
    slide.deck.warnings.append((slide.index, slide.pattern["id"], msg))


def _rec_text(self, x, y, w, h, value, size=None, min_size=None, **kw):
    """Text box that shrinks to fit (down to min_size) and warns if it cannot."""
    size = STYLE["body"] if size is None else size
    min_size = STYLE["min"] if min_size is None else min_size
    items = value if isinstance(value, list) else str(value).split("\n")
    s, ok = fit_size(items, w, h, start=size, minimum=min_size, bold=kw.get("bold", False))
    if not ok:
        _warn(self, f"text does not fit {w:.2f}x{h:.2f}in even at {min_size}pt: {str(items)[:60]!r}")
    return self.text(x, y, w, h, items, size=s, **kw), s


def _h(items, w, pt, bold=False, gap_pt=0):
    items = items if isinstance(items, list) else [items]
    return text_height_in(items, w, pt, bold, para_gap_pt=gap_pt)


# ---- compact building blocks (solution-slide vocabulary) ----
_KW = re.compile(r"^([^：:\[\]*]{1,12})([：:])\s*(.+)$")


def _keyword_lead(line):
    """'成本不可控：美元计价' -> '[[**成本不可控：**]]美元计价' (also 'Cost: ...').
    Lines that already carry markup are left alone."""
    line = str(line)
    if "[[" in line or "**" in line:
        return line
    m = _KW.match(line)
    if not m or (m.group(2) == ":" and not has_cjk(line) and len(m.group(1).split()) > 3):
        return line
    sep = "：" if has_cjk(line) else ": "
    return f"[[**{m.group(1)}{sep}**]]{m.group(3)}"


def _auto_align(lines, w, size):
    """Center only short single-line labels; anything longer reads better left-aligned."""
    lines = lines if isinstance(lines, list) else [lines]
    short = all(text_width_in(_plain(l), size) <= w * 0.8 for l in lines)
    leads = any(_KW.match(_plain(l)) for l in lines)
    return "c" if short and not leads and len(lines) <= 4 else "l"


def _titled_box(self, x, y, w, h, title, lines=None, size=None, title_size=None, align="auto", fill=WHITE,
                keywords=True):
    """Rounded outline box with its title sitting on the top border (scenario boxes).
    align='auto' centers short labels and left-aligns sentences. keywords=True turns a
    'Keyword: text' / '关键词：说明' line into a red bold lead-in."""
    size = size or STYLE["body"]; title_size = title_size or STYLE["heading"]
    if lines:
        lines = lines if isinstance(lines, list) else [lines]
        if align == "auto":
            align = _auto_align(lines, w - 0.24, size)
        if keywords:
            lines = [_keyword_lead(l) for l in lines]
    box = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    box.adjustments[0] = 0.12
    box.fill.solid(); box.fill.fore_color.rgb = RGBColor.from_string(fill)
    box.line.color.rgb = RGBColor.from_string("A6A6A6"); box.line.width = Pt(0.75)
    tw = min(w - 0.4, text_width_in(title, title_size, True) + 0.24)
    lab = self.text(x + (w - tw) / 2, y - title_size / 72 * 0.62, tw, title_size / 72 * 1.25, title,
                    size=title_size, bold=True, align="c", anchor="m")
    lab.fill.solid(); lab.fill.fore_color.rgb = RGBColor.from_string(fill)
    if lines:
        _rec_text(self, x + 0.12, y + title_size / 72 * 0.75, w - 0.24, h - title_size / 72 * 0.75 - 0.06,
                  lines, size=size, color=DARK, align=align)
    return y + h


def _tag(self, x, y, value, w=None, h=0.24, size=9):
    """Small red flag tag (release date, 'New', 'Hot')."""
    w = w or text_width_in(value, size, True) + 0.22
    sh = self._sp(MSO_SHAPE.PENTAGON, x, y, w, h)
    sh.adjustments[0] = 0.25
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(RED); self._no_line(sh)
    tf = sh.text_frame; tf.margin_left = Inches(0.05); tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _font(p.add_run(), size, True, WHITE).text = value
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return sh


def _flow(self, labels, x, y, w, h=0.42, size=None, sep=">>"):
    """Row of white pills joined by '>>' (the stage header over capability columns)."""
    size = size or STYLE["heading"] - 0.5
    n = len(labels)
    sep_w = 0.32
    pw = (w - sep_w * (n - 1)) / n
    for i, lab in enumerate(labels):
        px = x + i * (pw + sep_w)
        pill = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, px, y, pw, h)
        pill.adjustments[0] = 0.5
        pill.fill.solid(); pill.fill.fore_color.rgb = RGBColor.from_string(WHITE); self._no_line(pill)
        self._shadow(pill, blur=63500, alpha=18000, dist=12700)
        s, ok = fit_size([lab], pw - 0.2, h - 0.04, start=size, minimum=STYLE["min"], bold=True, label=True)
        if not ok:
            _warn(self, f"flow label too long for its pill: {lab!r}")
        tf = pill.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = 0
        _write_label(tf, lab, s, w_in=pw - 0.2, bold=True)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        if i < n - 1:
            self.text(px + pw, y, sep_w, h, sep, size=size, bold=True, color=DARK, align="c", anchor="m")
    return y + h


def tiles_layout(w, items, cols=2, size=None, gap=0.08, tile_h=None):
    """How _tiles will lay the items out: (cols, tile_w, size, tile_h, rows, total_h).
    Use it to reserve space before drawing (e.g. to bottom-align a tile block)."""
    size = size or STYLE["small"]
    n = len(items)
    while True:
        tw = (w - gap * (cols - 1)) / cols
        fits = [fit_size([t], tw - 0.12, 0.6, start=size, minimum=8, label=True) for t in items]
        if all(ok for _, ok in fits) or cols == 1:
            break
        cols -= 1  # a word would break mid-way: use fewer, wider tiles
    size = min(sz for sz, _ in fits)
    rws = (n + cols - 1) // cols
    need = max(len(label_lines(t, tw - 0.12, size)) for t in items) * size * 1.2 / 72 + 0.14
    th = max(tile_h or 0, need)
    return cols, tw, size, th, rws, rws * th + (rws - 1) * gap


def _tiles(self, x, y, w, items, cols=2, tile_h=None, size=None, gap=0.08, style="gray"):
    """Grid of small labelled tiles; returns bottom y. Tile height fits the longest label."""
    n = len(items)
    cols, tw, size, tile_h, rws, _ = tiles_layout(w, items, cols, size, gap, tile_h)
    for i, t in enumerate(items):
        r, c = divmod(i, cols)
        span = cols if (i == n - 1 and n % cols and c == 0) else 1  # last odd tile spans the row
        tx = x + c * (tw + gap); ty = y + r * (tile_h + gap)
        ww = tw * span + gap * (span - 1)
        sh = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, tx, ty, ww, tile_h)
        sh.adjustments[0] = 0.15
        if style == "gray":
            self._grad(sh, [(0, "FFFFFF", 100000), (100000, "E8E8E8", 100000)], angle=5400000)
            sh.line.color.rgb = RGBColor.from_string("E0E0E0"); sh.line.width = Pt(0.5)
        else:
            sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(WHITE)
            sh.line.color.rgb = RGBColor.from_string("D9D9D9"); sh.line.width = Pt(0.5)
        tf = sh.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = 0
        _write_label(tf, t, size, w_in=ww - 0.12, bold=False)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return y + rws * tile_h + (rws - 1) * gap


def _capability_need(w, title, subtitle=None, tiles=None, tile_cols=2, note=None, bullets=None):
    """Height (in) a capability column needs for its content."""
    pad = STYLE["pad"]; iw = w - 2 * pad
    ts, _ = fit_size([title], iw, 0.62, start=STYLE["title"], minimum=11, bold=True, label=True)
    need = pad * 0.6 + len(label_lines(title, iw, ts, True)) * ts * 1.2 / 72 + 0.03
    if subtitle:
        need += _h(subtitle, iw, STYLE["body"]) + 0.08
    if bullets:
        need += _h(bullets, iw - 0.16, STYLE["small"] + 0.5, gap_pt=3) + 0.1
    if tiles:
        need += tiles_layout(iw, tiles, tile_cols)[-1] + 0.08
    if note:
        need += _h(note, iw, STYLE["small"]) + 0.06
    return need + pad


def _capability(self, x, y, w, h, title, subtitle=None, tiles=None, tile_cols=2, note=None, bullets=None):
    """Red-outlined capability column: red title, subtitle, optional bullets, then tiles.
    Tiles (tools, products) sit at the bottom of the column, so neighbouring columns share
    one tile baseline and no column ends in an empty band."""
    box = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    box.adjustments[0] = 0.06
    box.fill.solid(); box.fill.fore_color.rgb = RGBColor.from_string(WHITE)
    box.line.color.rgb = RGBColor.from_string(RED); box.line.width = Pt(1)
    pad = STYLE["pad"]
    iw = w - 2 * pad
    ts, _ = fit_size([title], iw, 0.62, start=STYLE["title"], minimum=11, bold=True, label=True)
    tl = label_lines(title, iw, ts, True)
    th = len(tl) * ts * 1.2 / 72
    self.text(x + pad, y + pad * 0.6, iw, th, tl, size=ts, bold=True, color=RED, align="c")
    cy = y + pad * 0.6 + th + 0.03
    if subtitle:
        sh_ = _h(subtitle, iw, STYLE["body"])
        self.text(x + pad, cy, iw, sh_, subtitle, size=STYLE["body"], color=GRAY, align="c")
        cy += sh_ + 0.08
    if bullets:
        bs = STYLE["small"] + 0.5
        bh = _h(bullets, iw - 0.16, bs, gap_pt=3) + 0.04
        self.bullets(x + pad, cy + 0.02, iw, bh, bullets, size=bs, gap_pt=3)
        cy += bh + 0.08
    if tiles:
        if True:  # tiles sit at the bottom of every column, so tile rows line up across columns
            block = tiles_layout(iw, tiles, tile_cols)[-1]  # same layout _tiles will draw
            ty = max(cy, y + h - pad - block - (_h(note, iw, STYLE["small"]) + 0.06 if note else 0))
            cy = _tiles(self, x + pad, ty, iw, tiles, cols=tile_cols) + 0.08
        else:
            cy = _tiles(self, x + pad, cy, iw, tiles, cols=tile_cols) + 0.08
    if note:
        avail = y + h - pad - cy
        _rec_text(self, x + pad, cy, iw, max(avail, 0.25), note, size=STYLE["small"], color=GRAY, align="c")
        cy += max(avail, 0.25)
    if cy > y + h + 0.02:
        _warn(self, f"capability '{title}' content is taller than its box ({cy - y:.2f} > {h:.2f}in)")
    return y + h


def _platform(self, x, y, w, value, h=0.42, size=None):
    """Foundation band at the bottom of an architecture (red bold label on soft gray)."""
    size = size or STYLE["title"] - 1
    sh = self._sp(MSO_SHAPE.RECTANGLE, x, y, w, h)
    self._grad(sh, [(0, "FFFFFF", 100000), (100000, "E6E6E6", 100000)], angle=5400000)
    sh.line.color.rgb = RGBColor.from_string("D9D9D9"); sh.line.width = Pt(0.5)
    tf = sh.text_frame; tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    for seg, b, red in parse_markup(value):
        _font(p.add_run(), size, True, RED).text = seg
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return y + h


def _banner(self, x, y, w, value, size=None):
    """Bold dark label centred over a panel (e.g. 'AI-ready intelligent data')."""
    size = size or STYLE["title"]
    self.text(x, y, w, size / 72 * 1.3, value, size=size, bold=True, align="c", anchor="m")
    return y + size / 72 * 1.3


def _panel(self, x, y, w, h, title=None, title_color=RED, style="soft"):
    """Large soft container (gray gradient frame). Returns the y where content can start."""
    sh = self._sp(MSO_SHAPE.RECTANGLE, x, y, w, h)
    self._last_panel = sh
    if style == "soft":
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string("F8F8F8")
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(WHITE)
    sh.line.color.rgb = RGBColor.from_string("E3E3E3"); sh.line.width = Pt(0.75)
    self._shadow(sh, blur=127000, alpha=10000)
    if title:
        ts = STYLE["title"]
        self.text(x, y + 0.08, w, ts / 72 * 1.35, title, size=ts, bold=True, color=title_color, align="c", anchor="m")
        return y + 0.12 + ts / 72 * 1.35
    return y + 0.1


def _panel_end(self, bottom, pad=0.18):
    """End the panel drawn last on this slide just under `bottom` (the y a recipe returned),
    so a side panel hugs its content instead of leaving a void at its foot. Returns the new bottom."""
    sh = getattr(self, "_last_panel", None)
    if sh is None:
        _warn(self, "panel_end() called before panel()")
        return bottom
    new_h = Inches(bottom + pad) - sh.top
    if new_h < sh.height:
        sh.height = new_h
    return (sh.top + sh.height) / 914400


def _highlights_plan(w, items, cols):
    pad = 0.18
    cw = (w - 2 * pad - 0.25 * (cols - 1)) / cols
    hs = STYLE["heading"] + 0.5
    ss = STYLE["heading"] - 0.5
    plan = []
    for it in items:
        tag_w = (text_width_in(it["tag"], 9, True) + 0.3) if it.get("tag") else 0
        hw = cw - (tag_w + 0.1 if tag_w else 0)
        hh = _h(it["heading"], hw, hs, True)
        sh_ = _h(it["sub"], cw, ss, True) if it.get("sub") else 0
        body = it.get("body")
        bh = (_h(body, cw - 0.16, STYLE["body"], gap_pt=3) if isinstance(body, list) else _h(body, cw, STYLE["body"])) if body else 0
        plan.append((tag_w, hw, hh, sh_, bh))
    rws = (len(items) + cols - 1) // cols
    head_h = [max(p[2] + p[3] for p in plan[r * cols:(r + 1) * cols]) for r in range(rws)]  # shared rule line per row
    row_need = [head_h[r] + 0.2 + max(p[4] for p in plan[r * cols:(r + 1) * cols]) for r in range(rws)]
    return pad, cw, hs, ss, plan, rws, head_h, row_need


def _highlights_need(w, items, cols=2, title=None):
    """Height (in) a highlights panel needs: title, rows with a short gap, padding."""
    *_, rws, head_h, row_need = _highlights_plan(w, items, cols)
    head = (0.12 + STYLE["title"] / 72 * 1.35) if title else 0.1
    return head + 0.12 + sum(row_need) + 0.28 * (rws - 1) + 0.18


def _highlights(self, x, y, w, h, items, cols=2, title=None, fit=True):
    """'Key competitiveness' grid: items [{heading, sub, body, tag}] in a soft panel.
    Body accepts [[red]] markup. Rows sit close together; with fit=True (default) the panel ends
    under its last row instead of stretching to h. Returns the panel's bottom y."""
    pad, cw, hs, ss, plan, rws, head_h, row_need = _highlights_plan(w, items, cols)
    n = len(items)
    need = _highlights_need(w, items, cols, title)
    if fit and need < h:
        h = need
    cy = _panel(self, x, y, w, h, title)
    avail = y + h - 0.12 - cy
    if sum(row_need) > avail + 0.02:
        _warn(self, f"highlights need {sum(row_need):.2f}in but the panel has {avail:.2f}in; shorten the text")
    free = max(0.0, avail - sum(row_need))
    spare = min(0.6, free / rws) if rws > 1 else 0.0   # rows may loosen a little, never drift apart
    ry = cy + 0.06 + min(0.5, max(0.0, (free - spare * (rws - 1)) / 2))  # shared above and below, top capped
    for r in range(rws):
        for c in range(cols):
            i = r * cols + c
            if i >= n:
                break
            it = items[i]; tag_w, hw, hh, sh_, bh = plan[i]
            ix = x + pad + c * (cw + 0.25); iy = ry
            if tag_w:  # heading box hugs its text so the tag sits clear of it
                bw_ = min(text_width_in(it["heading"], hs, True) + 0.06, hw)
                self.text(ix + (hw - bw_) / 2, iy, bw_, hh, it["heading"], size=hs, bold=True, color=RED, align="c")
            else:
                self.text(ix, iy, hw, hh, it["heading"], size=hs, bold=True, color=RED, align="c")
            if tag_w:
                tx_ = ix + hw / 2 + min(text_width_in(it["heading"], hs, True) + 0.06, hw) / 2 + 0.05
                _tag(self, tx_, iy + (hs / 72 * 1.2 - 0.22) / 2, it["tag"], h=0.22)
            ny = iy + hh
            if it.get("sub"):
                self.text(ix, ny, cw, sh_, it["sub"], size=ss, bold=True, align="c")
                ny += sh_
            ny = iy + head_h[r]
            self.line(ix + 0.1, ny + 0.06, ix + cw - 0.1, ny + 0.06, color=RED, width=0.75)
            ny += 0.14
            if it.get("body"):
                if isinstance(it["body"], list):
                    self.bullets(ix, ny, cw, bh + 0.04, it["body"], size=STYLE["body"], gap_pt=3)
                else:
                    self.text(ix, ny, cw, bh + 0.04, it["body"], size=STYLE["body"])
        ry += row_need[r] + spare
    return y + h


def _solution_overview(self, scenarios=None, banner=None, flow=None, capabilities=None, base=None,
                       highlights=None, highlights_title=None, left_w=7.25):
    """Composite solution slide: scenario boxes on top, a staged capability
    architecture on a foundation band (left) and a key-competitiveness grid (right).
    capabilities: [{title, subtitle?, bullets?, tiles?, tile_cols?, note?}]. Give each column
    bullets (what it does) and tiles (tools/products) so it is not mostly empty.
    highlights_title defaults to 'Key competitiveness' / '核心竞争力' by language."""
    if highlights_title is None:
        sample = " ".join(str(v) for c in (capabilities or []) for v in c.values()) + str(base or "")
        highlights_title = "核心竞争力" if has_cjk(sample) else "Key competitiveness"
    x0 = GRID["left"]; top = GRID["top"] - 0.05; bottom = GRID["bottom"]
    lw = left_w if highlights else GRID["width"]
    # 1) measure every block, so the two halves can be balanced before anything is drawn
    if scenarios:
        sc = columns(len(scenarios), x=x0, w=lw, gap=0.25)
        bh = max(_h([_plain(_keyword_lead(l)) for l in s_.get("lines", [])], cw - 0.24, STYLE["body"])
                 for (_, cw), s_ in zip(sc, scenarios)) + 0.32
    scen_h = (0.12 + bh + 0.12) if scenarios else 0
    ban_h = (STYLE["title"] / 72 * 1.3 + 0.04) if banner else 0
    base_h = 0.5 if base else 0
    flow_h = (0.42 + 0.12) if flow else 0
    ch = 0.0
    if capabilities:
        cols = columns(len(capabilities), x=x0 + 0.15, w=lw - 0.3, gap=0.12)
        # the same tile-block height in every column (measured, since long labels wrap to their own
        # row), so no column is left with a gap above its tiles
        tiw = cols[0][1] - 2 * STYLE["pad"]
        tile_h = lambda c, tc: tiles_layout(tiw, c["tiles"], tc)[-1] if c.get("tiles") else 0
        tallest = max(tile_h(c, c.get("tile_cols", 2)) for c in capabilities)
        balanced = []
        for c in capabilities:
            if c.get("tiles") and tile_h(c, c.get("tile_cols", 2)) < tallest - 0.05:
                best = min(range(1, c.get("tile_cols", 2) + 1), key=lambda tc: abs(tallest - tile_h(c, tc)))
                if tile_h(c, best) <= tallest + 0.02:
                    c = dict(c, tile_cols=best)
            balanced.append(c)
        capabilities = balanced
        need = max(_capability_need(cw, cap["title"], cap.get("subtitle"), cap.get("tiles"), cap.get("tile_cols", 2),
                                    cap.get("note"), cap.get("bullets")) for (cx, cw), cap in zip(cols, capabilities))
        room = bottom - top - scen_h - ban_h - 0.12 - flow_h - 0.12 - base_h
        if need > room + 0.02:
            _warn(self, f"capability columns need {need:.2f}in but have {room:.2f}in; shorten bullets or drop a tile row")
        ch = min(room, need + 0.1)                         # columns hug their content: no void inside the cards
    left_end = top + scen_h + ban_h + 0.12 + flow_h + ch + 0.12 + base_h
    hx = x0 + lw + 0.25
    hw_ = GRID["left"] + GRID["width"] - hx
    hcols = 2 if highlights and len(highlights) > 2 else 1
    right_end = (top + 0.12 + _highlights_need(hw_, highlights, hcols, highlights_title)) if highlights else 0
    end = min(bottom, max(left_end, right_end))
    # 2) when the right half is taller, the left half takes the difference in its gaps first and
    #    only the rest in the cards, so no card opens a void between its text and its tiles
    extra = end - left_end
    slots = [k for k, on in (("scen", scenarios), ("ban", banner), ("flow", flow), ("base", base)) if on]
    g = min(0.25, extra / len(slots)) if slots and extra > 0 else 0.0
    gap = {k: g for k in slots}
    ch += extra - g * len(slots)
    # 3) draw
    y = top
    if scenarios:
        for (cx, cw), s_ in zip(sc, scenarios):
            _titled_box(self, cx, y + 0.12, cw, bh, s_["title"], s_.get("lines"), align=s_.get("align", "auto"))
        y += scen_h + gap.get("scen", 0)
    if banner:
        y = _banner(self, x0, y, lw, banner) + 0.04 + gap.get("ban", 0)
    py = y
    panel_bottom = py + 0.12 + flow_h + gap.get("flow", 0) + ch + 0.12
    _panel(self, x0, py, lw, panel_bottom - py)
    cy = py + 0.12
    ix, iw = x0 + 0.15, lw - 0.3
    if flow:
        cy = _flow(self, flow, ix, cy, iw) + 0.12 + gap.get("flow", 0)
    if capabilities:
        for (cx, cw), cap in zip(cols, capabilities):
            _capability(self, cx, cy, cw, ch, cap["title"], cap.get("subtitle"), cap.get("tiles"),
                        cap.get("tile_cols", 2), cap.get("note"), cap.get("bullets"))
    if base:
        _platform(self, x0, panel_bottom + 0.06 + gap.get("base", 0), lw, base)
    if highlights:
        _highlights(self, hx, top + 0.12, hw_, end - top - 0.12, highlights, cols=hcols,
                    title=highlights_title, fit=False)
    return end


# ---- compact versions of the general recipes --------------------------------
def _cards(self, items, y=None, h=None, style="gray", icon_size=0.6, gap=None, x=None, w=None,
           body_size=None, heading_size=None, stat_size=None, align="c", valign="top", max_h=None):
    """Row of cards: items [{icon, heading, stat, label, bullets|body}]. Height fits the content
    (compact) unless h is given. Returns the bottom y."""
    body_size = body_size or STYLE["body"]; heading_size = heading_size or STYLE["heading"] + 1
    stat_size = stat_size or STYLE["stat"]
    y = GRID["top"] if y is None else y
    cols = columns(len(items), x=x, w=w, gap=gap)
    pad = STYLE["pad"] + 0.04
    plans = []
    for (cx, cw), it in zip(cols, items):
        iw = cw - 2 * pad
        blocks = []
        if it.get("icon"):
            blocks.append(("icon", icon_size + 0.1, None))
        if it.get("heading"):
            hs, _ = fit_size([it["heading"]], iw, 0.5, start=heading_size, minimum=STYLE["min"] + 1, bold=True)
            blocks.append(("heading", _h(it["heading"], iw, hs, True) + 0.06, hs))
        if it.get("stat"):
            blocks.append(("stat", stat_size * 1.2 / 72, None))
            if it.get("label"):
                blocks.append(("label", _h(it["label"], iw, STYLE["small"]) + 0.08, None))
        body = it.get("bullets") or it.get("body")
        if body:
            bl = body if isinstance(body, list) else [body]
            bw = iw - (0.16 if it.get("bullets") else 0)
            blocks.append(("body", _h(bl, bw, body_size, gap_pt=3 if it.get("bullets") else 0) + 0.04, body_size))
        plans.append(blocks)
    need = max(sum(b[1] for b in bl_) for bl_ in plans) + 2 * pad
    if h is None:
        h = need if max_h is None else min(need, max_h)
    if need > h + 0.02:
        _warn(self, f"cards need {need:.2f}in but have {h:.2f}in; shorten text or allow more height")
    for (cx, cw), it, blocks in zip(cols, items, plans):
        self.card(cx, y, cw, h, style)
        iw = cw - 2 * pad
        total = sum(b[1] for b in blocks)
        cy = y + pad + ((h - 2 * pad - total) / 2 if valign == "middle" else 0)
        for kind, bh, val in blocks:
            if kind == "icon":
                self.icon(cx + (cw - icon_size) / 2 if align == "c" else cx + pad, cy, icon_size, it["icon"])
            elif kind == "heading":
                self.text(cx + pad, cy, iw, bh - 0.06, it["heading"], size=val, color=RED, bold=True, align=align)
            elif kind == "stat":
                self.text(cx + pad, cy, iw, bh, it["stat"], size=stat_size, color=RED, bold=True, align=align, anchor="b")
            elif kind == "label":
                self.text(cx + pad, cy, iw, bh - 0.08, it["label"], size=STYLE["small"], color=GRAY, align=align)
            elif kind == "body":
                if it.get("bullets"):
                    self.bullets(cx + pad, cy, iw, bh, it["bullets"], size=val, gap_pt=3)
                else:
                    body = it["body"]
                    self.text(cx + pad, cy, iw, bh, body, size=val, color=DARK,
                              align=align if len(_plain(body)) <= 40 else "l")
            cy += bh
    return y + h


def _kpis(self, items, y=None, x=None, w=None, value_size=None, label_size=None, band=True, icons=False,
          icon_size=0.55):
    """Even row of KPIs: items [{value, label, icon?}]. Returns bottom y."""
    value_size = value_size or STYLE["stat"] + 2; label_size = label_size or STYLE["small"]
    y = GRID["top"] if y is None else y
    cols = columns(len(items), x=x, w=w, gap=0.15)
    lab_h = max(_h(it["label"], cw, label_size) for (_, cw), it in zip(cols, items))
    vh = value_size * 1.2 / 72
    for (cx, cw), it in zip(cols, items):
        cy = y
        if icons and it.get("icon"):
            self.icon(cx + (cw - icon_size) / 2, cy, icon_size, it["icon"]); cy += icon_size + 0.08
        self.text(cx, cy, cw, vh, it["value"], size=value_size, color=RED, bold=True, align="c", anchor="b")
        self.text(cx, cy + vh, cw, lab_h, it["label"], size=label_size, color=GRAY, align="c")
    bottom = y + (icon_size + 0.08 if icons else 0) + vh + lab_h
    if band:
        self.band(cols[0][0], bottom + 0.04, cols[-1][0] + cols[-1][1] - cols[0][0], 0.16)
        bottom += 0.2
    return bottom


def _process(self, steps, y=None, h=0.62, x=None, w=None, numbered=True, desc_size=None, desc_cards=True):
    """Chevron process with a description card under each step (cards fit the text). Returns bottom y."""
    desc_size = desc_size or STYLE["body"]
    y = GRID["top"] if y is None else y
    cols = columns(len(steps), x=x, w=w, gap=0.05)
    from pptx.enum.shapes import MSO_SHAPE as S
    notch = h * 0.5
    for i, ((cx, cw), st) in enumerate(zip(cols, steps)):
        last = i == len(steps) - 1
        sh = self._sp(S.PENTAGON if i == 0 else S.CHEVRON, cx, y, cw + (0.18 if not last else 0), h)
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(RED if last else ("F2F2F2" if i % 2 == 0 else "E6E6E6"))
        self._no_line(sh)
        tx = cx + (notch if i else 0.1)
        tw = cw + (0.18 if not last else 0) - (notch if i else 0.1) - notch * 0.85
        ts, ok = fit_size([st["title"]], tw, h - 0.06 - (0.16 if numbered else 0), start=STYLE["heading"], minimum=STYLE["min"], bold=True)
        if not ok:
            _warn(self, f"process step '{st['title']}' is too long for its chevron")
        lab = ([f"[[{i+1:02d}]]" if not last else f"{i+1:02d}"] if numbered else []) + [st["title"]]
        tb = self.text(tx, y + 0.03, tw, h - 0.06, lab, size=ts, color=WHITE if last else DARK, bold=True, align="c", anchor="m")
        if numbered:
            for r in tb.text_frame.paragraphs[0].runs:
                r.font.size = Pt(8)
    bottom = y + h
    descs = [st.get("desc") for st in steps]
    if any(descs):
        dh = max(_h(dsc or "", cw - 0.24, desc_size) for (_, cw), dsc in zip(cols, descs)) + 0.2
        dy = y + h + 0.1
        for (cx, cw), dsc in zip(cols, descs):
            if not dsc:
                continue
            if desc_cards:
                self.card(cx + 0.02, dy, cw - 0.04, dh, "white")
            self.text(cx + 0.12, dy + 0.1, cw - 0.24, dh - 0.2, dsc, size=desc_size)
        bottom = dy + dh
    return bottom


def _features(self, x, y, w, items, h=None, icon_size=0.42, title_size=None, body_size=None, gap=0.1, cols=1):
    """Icon + red title + description rows (compact). Returns bottom y."""
    title_size = title_size or STYLE["heading"]; body_size = body_size or STYLE["body"]
    cw = (w - 0.25 * (cols - 1)) / cols
    heights = []
    for it in items:
        tw = cw - (icon_size + 0.14 if it.get("icon") else 0)
        body = it.get("body") or it.get("bullets") or ""
        hh = _h(it["title"], tw, title_size, True) + (_h(body if isinstance(body, list) else [body], tw - (0.16 if it.get("bullets") else 0), body_size) if body else 0)
        heights.append(max(hh, icon_size) + gap)
    rws = (len(items) + cols - 1) // cols
    row_h = [max(heights[r * cols:(r + 1) * cols]) for r in range(rws)]
    if h:  # loosen rows a little to use h, but never stretch them apart (a void reads as unfinished)
        extra = min(SPACE["row_extra"], max(0, (h - sum(row_h)) / rws))
        row_h = [rh + extra for rh in row_h]
    cy = y
    for r in range(rws):
        for c in range(cols):
            i = r * cols + c
            if i >= len(items):
                break
            it = items[i]; ix = x + c * (cw + 0.25)
            tx = ix
            if it.get("icon"):
                self.icon(ix, cy, icon_size, it["icon"], circle=False); tx = ix + icon_size + 0.14
            tw = ix + cw - tx
            th = _h(it["title"], tw, title_size, True)
            self.text(tx, cy, tw, th, it["title"], size=title_size, color=RED, bold=True)
            body = it.get("body") or it.get("bullets")
            if body:
                if it.get("bullets"):
                    self.bullets(tx, cy + th, tw, row_h[r] - th - gap, body, size=body_size, gap_pt=1)
                else:
                    self.text(tx, cy + th, tw, row_h[r] - th - gap, body, size=body_size)
        cy += row_h[r]
        if r < rws - 1:
            self.line(x, cy - gap / 2, x + w, cy - gap / 2, color="EDEDED")
    return cy


def _layers(self, x, y, w, h, layers, label_w=1.5, gap=0.08, highlight=None):
    """Architecture stack: layers [{name, items:[...]}], top to bottom. Returns bottom y."""
    n = len(layers)
    lh = (h - gap * (n - 1)) / n
    for i, L in enumerate(layers):
        ly = y + i * (lh + gap)
        hl = (highlight == i) or (highlight == L["name"])
        self.card(x, ly, w, lh, "red-outline" if hl else "gray", radius=0.08)
        _rec_text(self, x + 0.12, ly, label_w - 0.18, lh, L["name"], size=STYLE["heading"], color=RED, bold=True, anchor="m")
        items = L.get("items", [])
        if items:
            tiles = columns(len(items), x=x + label_w, w=w - label_w - 0.1, gap=0.08)
            for (tx, tw), t in zip(tiles, items):
                tile = self.card(tx, ly + 0.07, tw, lh - 0.14, "white", radius=0.1)
                s, _ = fit_size([t], tw - 0.1, lh - 0.2, start=STYLE["body"], minimum=STYLE["min"])
                tf = tile.text_frame; tf.word_wrap = True
                tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = 0
                p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
                for seg, b, red in parse_markup(t):
                    r = p.add_run(); r.text = seg; r.font.size = Pt(s); r.font.bold = b; r.font.name = FONT_LATIN
                    r.font.color.rgb = RGBColor.from_string(RED if red else DARK)
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return y + h


def _timeline(self, milestones, y=None, x=None, w=None, desc_size=None):
    """Dates above a line with red dots; a content-sized card under each. Returns bottom y."""
    desc_size = desc_size or STYLE["body"]
    y = (GRID["top"] + 0.5) if y is None else y
    cols = columns(len(milestones), x=x, w=w, gap=0.2)
    x0 = cols[0][0]; x1 = cols[-1][0] + cols[-1][1]
    self.line(x0, y, x1, y, color="BFBFBF", width=1.25)
    need = max(_h(m["title"], cw - 0.3, STYLE["heading"] + 1, True) + 0.06 +
               (_h(m.get("desc", ""), cw - 0.3, desc_size) if m.get("desc") else 0)
               for (_, cw), m in zip(cols, milestones)) + 0.3
    for (cx, cw), m in zip(cols, milestones):
        mx = cx + cw / 2
        dot = self._sp(MSO_SHAPE.OVAL, mx - 0.08, y - 0.08, 0.16, 0.16)
        dot.fill.solid(); dot.fill.fore_color.rgb = RGBColor.from_string(RED); self._no_line(dot)
        self.text(cx, y - 0.45, cw, 0.32, m["date"], size=STYLE["title"], color=RED, bold=True, align="c", anchor="b")
        cy = y + 0.22
        self.card(cx, cy, cw, need, "gray")
        th = _h(m["title"], cw - 0.3, STYLE["heading"] + 1, True)
        self.text(cx + 0.15, cy + 0.15, cw - 0.3, th, m["title"], size=STYLE["heading"] + 1, bold=True, align="c")
        if m.get("desc"):
            self.text(cx + 0.15, cy + 0.15 + th + 0.06, cw - 0.3, need - th - 0.36, m["desc"], size=desc_size, align="c")
    return y + 0.22 + need


def _compare(self, left, right, labels=("Before", "After"), y=None, h=None):
    """Two panels with a chevron between: left/right = list of bullets. Returns bottom y."""
    y = GRID["top"] if y is None else y
    lw = (GRID["width"] - 0.7) / 2
    lx, rx = GRID["left"], GRID["left"] + lw + 0.7
    size = STYLE["body"] + 1
    need = max(_h(left, lw - 0.6, size, gap_pt=6), _h(right, lw - 0.6, size, gap_pt=6)) + 0.85
    h = need if h is None else h
    self.card(lx, y, lw, h, "gray"); self.card(rx, y, lw, h, "white")
    self.pill(lx + (lw - 2.4) / 2, y + 0.15, 2.4, 0.34, labels[0], size=STYLE["heading"])
    self.pill(rx + (lw - 2.4) / 2, y + 0.15, 2.4, 0.34, labels[1], active=True, size=STYLE["heading"])
    self.arrow(lx + lw + 0.15, y + h / 2 - 0.3, 0.4, 0.6)
    for bx, items in ((lx, left), (rx, right)):
        self.bullets(bx + 0.3, y + 0.65, lw - 0.5, h - 0.75, items, size=size, gap_pt=6)
    return y + h


def _cell_need(cell, w, size, numbered=False):
    if isinstance(cell, dict):
        h = 0
        if cell.get("lead"):
            h += _h(cell["lead"], w, STYLE["heading"] + 1, True) + 0.04
        if cell.get("body"):
            h += _cell_need(cell["body"], w, cell.get("size", STYLE["small"] if cell.get("lead") else size))
        return h
    if isinstance(cell, list):
        return _h(cell, w - (0.2 if numbered else 0.16), size, gap_pt=3)
    return _h(cell, w, size) if cell else 0


def _draw_cell(self, x, y, w, h, cell, size, numbered=False):
    if not cell:
        return
    if isinstance(cell, dict):
        lead_h = _h(cell["lead"], w, STYLE["heading"] + 1, True) + 0.04 if cell.get("lead") else 0
        bsize = cell.get("size", STYLE["small"] if cell.get("lead") else size)
        body_h = _cell_need(cell.get("body"), w, bsize) if cell.get("body") else 0
        top = y + max(0, (h - lead_h - body_h) / 2)
        if cell.get("lead"):
            self.text(x, top, w, lead_h, cell["lead"], size=STYLE["heading"] + 1, bold=True, color=RED)
        if cell.get("body"):
            b = cell["body"]
            if isinstance(b, list):
                self.bullets(x, top + lead_h, w, body_h + 0.02, b, size=bsize, gap_pt=3)
            else:
                self.text(x, top + lead_h, w, body_h + 0.02, b, size=bsize, color=GRAY if cell.get("lead") else DARK)
        return
    if isinstance(cell, list):
        self.bullets(x, y, w, h, cell, size=size, gap_pt=3, anchor="m", numbered=numbered)
    else:
        self.text(x, y, w, h, cell, size=size, anchor="m")


def _matrix(self, columns_, rows_, base=None, x=None, y=None, w=None, h=None, label_w=None, size=None,
            zone=True, steps=True):
    """Rows x columns matrix: row labels on the left, one red-outlined card per column, a
    hairline between rows, optional '>>' step pills above the cards and a foundation band.

    columns_: [{"title": str, "tag": str?, "step": str?, "cells": [cell per row]}]
    rows_:    ["场景", {"label": "突破路径", "numbered": True}, ...]
    cell:     str | [bullets] | {"lead": "客户甲 · 客户乙", "body": str | [bullets]}
    Rows take the height their tallest cell needs; spare height is shared between rows.
    Returns the bottom y."""
    size = size or STYLE["body"] - 1  # 9.5: matrix cells are dense
    rows_ = [r if isinstance(r, dict) else {"label": r} for r in rows_]
    x0 = GRID["left"] if x is None else x
    w = GRID["width"] if w is None else w
    top = (GRID["top"] - 0.05) if y is None else y
    base_h = (0.14 + (0.1 if zone else 0) + 0.42) if base else 0
    # leave room for the band and a source line (y 6.68) under the matrix
    bottom = (GRID["bottom"] - 0.08 if h is None else top + h) - base_h - (0.12 if zone else 0)
    lw = label_w or max(0.95, max(text_width_in(_plain(r["label"]), STYLE["body"], True) for r in rows_) + 0.36)
    cx0 = x0 + lw + 0.16
    cols = columns(len(columns_), x=cx0, w=x0 + w - cx0, gap=0.18)
    pad = STYLE["pad"]
    has_steps = steps and any(c.get("step") for c in columns_)
    pill_h = 0.36
    cy = top + ((pill_h + 0.14) if has_steps else 0)
    # header height (title + optional tag)
    ts = STYLE["title"] + 1
    def head_need(c, cw):
        t_s, _ = fit_size([c["title"]], cw - 2 * pad, 0.62, start=ts, minimum=12, bold=True, label=True)
        return t_s, len(label_lines(c["title"], cw - 2 * pad, t_s, True)) * t_s * 1.2 / 72
    heads = [head_need(c, cw) for (_, cw), c in zip(cols, columns_)]
    hh = 0.1 + max(hh_ for _, hh_ in heads) + (0.36 if any(c.get("tag") for c in columns_) else 0) + 0.1
    # row heights
    content = []
    for r_i, r in enumerate(rows_):
        content.append(max(_cell_need(c["cells"][r_i] if r_i < len(c["cells"]) else "", cw - 2 * pad - 0.04, size,
                                      r.get("numbered", False)) for (_, cw), c in zip(cols, columns_)))
    avail = bottom - cy - hh - 0.06
    # row padding: 0.2in when there is room, tightened to 0.1in before giving up
    row_pad = 0.2 if sum(content) + 0.2 * len(rows_) <= avail else max(0.1, (avail - sum(content)) / len(rows_))
    need = [c_ + row_pad for c_ in content]
    if sum(need) > avail + 0.02:
        per_row = ", ".join(f"{r_['label']} {n_:.2f}" for r_, n_ in zip(rows_, need))
        _warn(self, f"matrix needs {sum(need):.2f}in for its rows but has {avail:.2f}in; shorten the longest cells "
                    f"(rows: {per_row}) or split the slide")
        # keep the frame on the slide: rows share the available height; text may run tight
        scale = avail / sum(need)
        need = [n_ * scale for n_ in need]
    spare = max(0, avail - sum(need)) / len(rows_)
    heights = [n + spare for n in need]
    row_y = [cy + hh]
    for hgt in heights[:-1]:
        row_y.append(row_y[-1] + hgt)
    card_h = hh + sum(heights) + 0.06
    if zone:
        z = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, x0 - 0.1, top - 0.08, w + 0.2, cy + card_h - top + 0.2)
        z.adjustments[0] = 0.03
        z.fill.solid(); z.fill.fore_color.rgb = RGBColor.from_string("F7F7F7")
        z.line.color.rgb = RGBColor.from_string("E3E3E3"); z.line.width = Pt(0.75)
    for r_i, r in enumerate(rows_):  # row label pills
        lab_lines = label_lines(r["label"], lw - 0.16, STYLE["body"], True)
        ph = max(0.36, len(lab_lines) * STYLE["body"] * 1.2 / 72 + 0.14)
        self.pill(x0, row_y[r_i] + heights[r_i] / 2 - ph / 2, lw, ph, r["label"], size=STYLE["body"] + 0.5, bold=True)
    for i, ((cx, cw), c) in enumerate(zip(cols, columns_)):
        if has_steps and c.get("step"):
            pw = cw * 0.64
            self.pill(cx + (cw - pw) / 2, top, pw, pill_h, c["step"], size=STYLE["heading"], bold=True)
            if i < len(cols) - 1:
                self.text(cx + (cw + pw) / 2, top, (cw - pw) + 0.18, pill_h, ">>", size=STYLE["body"], bold=True,
                          color=GRAY, align="c", anchor="m")
        card = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, cw, card_h)
        card.adjustments[0] = 0.04
        card.fill.solid(); card.fill.fore_color.rgb = RGBColor.from_string(WHITE)
        card.line.color.rgb = RGBColor.from_string(RED); card.line.width = Pt(1)
        t_s, t_h = heads[i]
        self.text(cx + pad, cy + 0.1, cw - 2 * pad, t_h, label_lines(c["title"], cw - 2 * pad, t_s, True),
                  size=t_s, bold=True, color=RED, align="c")
        if c.get("tag"):
            tw = text_width_in(_plain(c["tag"]), STYLE["small"]) + 0.4
            tg = self._sp(MSO_SHAPE.ROUNDED_RECTANGLE, cx + (cw - tw) / 2, cy + 0.12 + t_h + 0.04, tw, 0.26)
            tg.adjustments[0] = 0.25
            tg.fill.solid(); tg.fill.fore_color.rgb = RGBColor.from_string(GRAY_SOFT)
            tg.line.color.rgb = RGBColor.from_string(GRAY_LINE); tg.line.width = Pt(0.5)
            tf = tg.text_frame; tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            _write_label(tf, c["tag"], STYLE["small"], bold=False, color=GRAY)
        for r_i, r in enumerate(rows_):
            self.line(cx + pad, row_y[r_i], cx + cw - pad, row_y[r_i], color=GRAY_LINE, width=0.5)
            cell = c["cells"][r_i] if r_i < len(c["cells"]) else ""
            _draw_cell(self, cx + pad + 0.02, row_y[r_i] + min(0.08, row_pad / 2), cw - 2 * pad - 0.04,
                       heights[r_i] - 2 * min(0.08, row_pad / 2), cell,
                       size, r.get("numbered", False))
    end = cy + card_h
    if base:
        _platform(self, x0 - 0.1, end + 0.14 + (0.1 if zone else 0), w + 0.2, base)
        end += 0.14 + (0.1 if zone else 0) + 0.42
    return end


_RECIPES = (("fit_text", _rec_text), ("matrix", _matrix), ("cards", _cards), ("kpis", _kpis), ("process", _process),
            ("features", _features), ("layers", _layers), ("timeline", _timeline), ("compare", _compare),
            ("titled_box", _titled_box), ("tag", _tag), ("flow", _flow), ("tiles", _tiles),
            ("capability", _capability), ("platform", _platform), ("banner", _banner), ("panel", _panel), ("panel_end", _panel_end),
            ("highlights", _highlights), ("solution_overview", _solution_overview))
for _n, _f in _RECIPES:
    setattr(HSlide, _n, _f)


# ===========================================================================
# Layout QA: overlap, overflow and bounds checks
# ===========================================================================
def _box(sh):
    E_ = 914400
    return ((sh.left or 0) / E_, (sh.top or 0) / E_, ((sh.left or 0) + (sh.width or 0)) / E_,
            ((sh.top or 0) + (sh.height or 0)) / E_)


def _overlap(a, b, tol=0.02):
    return min(a[2], b[2]) - max(a[0], b[0]) > tol and min(a[3], b[3]) - max(a[1], b[1]) > tol


def _contains(outer, inner, tol=0.02):
    return outer[0] - tol <= inner[0] and outer[1] - tol <= inner[1] and outer[2] + tol >= inner[2] and outer[3] + tol >= inner[3]


def _first_pt(sh, default=12):
    for r in sh._element.iter(qn("a:rPr")):
        if r.get("sz"):
            return int(r.get("sz")) / 100
    for r in sh._element.iter(qn("a:defRPr")):
        if r.get("sz"):
            return int(r.get("sz")) / 100
    return default


# ---- spacing analysis (shared by Deck.check and scripts/audit.py) -----------
# Thresholds in inches. A card may breathe, but an empty stretch inside it that is both
# large in absolute terms and a big share of its height reads as unfinished.
SPACE = dict(
    card_gap=0.50,     # an empty stretch inside a card at least this tall ...
    card_ratio=0.33,   # ... and at least a third of the card's height
    any_gap=0.90,      # an empty stretch this tall is too much inside any panel
    edge_ratio=0.32,   # empty space under (or above) the last item in a card
    fill_gap=0.75,     # the body should run to within this distance of the footer zone
    fill_ratio=0.14,   # ... or this share of the body height, whichever is larger
    band_gap=0.90,     # an empty horizontal band between blocks of the body
    row_extra=0.22,    # most extra space a recipe may add between rows to use its height
)
_FRAME_GEOMS = {"rect", "roundRect", "snipRoundRect", "round2SameRect", "snip1Rect", "snip2SameRect",
                "round1Rect", "flowChartAlternateProcess", "flowChartProcess", "plaque"}


def _flat(shapes, tf=(0.0, 0.0, 1.0, 1.0)):
    """(shape, box) for every non-group shape, in slide inches, through nested groups."""
    ox, oy, sx, sy = tf
    for s in shapes:
        if s.left is None or s.width is None:
            continue
        x, y = ox + s.left * sx / 914400, oy + s.top * sy / 914400
        w, h = s.width * sx / 914400, s.height * sy / 914400
        if s.shape_type == 6:
            t = s._element.grpSpPr.xfrm
            if t is None or t.chExt is None:
                continue
            ax, ay = w * 914400 / (t.chExt.cx or 1), h * 914400 / (t.chExt.cy or 1)
            yield from _flat(s.shapes, (x - t.chOff.x * ax / 914400, y - t.chOff.y * ay / 914400, ax, ay))
        else:
            yield s, (x, y, x + w, y + h)


def _paints(sp_pr, style, tag):
    """Whether a fill ('fill') or outline ('ln') of a shape shows."""
    if sp_pr is None:
        return False
    if tag == "fill":
        if sp_pr.find(qn("a:noFill")) is not None:
            return False
        if any(sp_pr.find(qn(t)) is not None for t in ("a:solidFill", "a:gradFill", "a:pattFill", "a:blipFill")):
            return True
        ref = style.find(qn("a:fillRef")) if style is not None else None
        return ref is not None and ref.get("idx", "0") != "0"
    ln = sp_pr.find(qn("a:ln"))
    if ln is not None:
        if ln.find(qn("a:noFill")) is not None:
            return False
        if any(ln.find(qn(t)) is not None for t in ("a:solidFill", "a:gradFill", "a:pattFill")):
            return True
    ref = style.find(qn("a:lnRef")) if style is not None else None
    return ref is not None and ref.get("idx", "0") != "0"


def _is_frame(s, box, W, H):
    """A visible card or panel big enough to hold other content."""
    if s.shape_type in (13, 3) or getattr(s, "has_table", False) or getattr(s, "has_chart", False):
        return False
    el = s._element
    geom = el.find(".//" + qn("a:prstGeom"))
    if geom is None or geom.get("prst") not in _FRAME_GEOMS:
        return False
    w, h = box[2] - box[0], box[3] - box[1]
    if w < 0.8 or h < 0.8 or w * h > 0.7 * W * H:
        return False
    sp_pr, style = el.find(qn("p:spPr")), el.find(qn("p:style"))
    return _paints(sp_pr, style, "fill") or _paints(sp_pr, style, "ln")


def _text_span(s, box):
    """Vertical extent of the text actually set in a shape, from its anchor, size and wrapping."""
    tf = s.text_frame
    if not tf.text.strip():
        return None
    E_ = 914400
    ml = (tf.margin_left if tf.margin_left is not None else 91440) / E_
    mr = (tf.margin_right if tf.margin_right is not None else 91440) / E_
    mt = (tf.margin_top if tf.margin_top is not None else 45720) / E_
    mb = (tf.margin_bottom if tf.margin_bottom is not None else 45720) / E_
    w = max(0.2, box[2] - box[0] - ml - mr)
    avail = max(0.0, box[3] - box[1] - mt - mb)
    need = 0.0
    for p in tf.paragraphs:
        size = next((r.font.size.pt for r in p.runs if r.font.size), None) or \
            (p.font.size.pt if p.font.size else _first_pt(s))
        size = snap(size)  # Deck.save snaps sizes to the type scale: measure what will be saved
        bold = any(r.font.bold for r in p.runs)
        ls = p.line_spacing
        line = size * 1.2 * ls if isinstance(ls, float) else (ls.pt if ls is not None else size * 1.2)
        lines = sum(1 if tf.word_wrap is False else wrap_lines(part, w, size, bold) for part in p.text.split("\v"))
        need += line * max(1, lines) / 72 + ((p.space_before or 0) + (p.space_after or 0)) / E_
    need = min(need, avail) if avail else need
    bp = tf._txBody.find(qn("a:bodyPr"))
    anchor = bp.get("anchor") if bp is not None else None
    if anchor is None:
        nv = s._element.find(".//" + qn("p:cNvSpPr"))
        anchor = "t" if nv is not None and nv.get("txBox") == "1" else "ctr"
    if anchor == "t":
        top = box[1] + mt
    elif anchor == "b":
        top = box[3] - mb - need
    else:
        top = box[1] + mt + (avail - need) / 2
    return (box[0], top, box[2], top + need)


def _snip(s, n=26):
    t = " ".join(s.text_frame.text.split()) if s.has_text_frame else ""
    return repr(t[:n] + ("…" if len(t) > n else "")) if t else s.name


def spacing_findings(shapes, W, H, structural=False):
    """Spacing problems on one slide: [(level, kind, message)].

    - 'void': a card or panel with a large empty stretch inside it (content pinned to the top
      and bottom with nothing between, or rows spread apart, or a tall box with little in it).
    - 'fill': the body stops well above the footer, leaving the bottom of the slide empty.
    - 'space': an empty horizontal band between two blocks of the body.
    Cover, divider and closing pages (structural=True) are open by design and skipped."""
    out = []
    if structural:
        return out
    top_cut, foot = 0.18 * H, 0.893 * H        # below the title and section tabs; above the footer
    frames, items = [], []                       # items: (box, label) of things that occupy space
    for s, box in _flat(shapes):
        if box[1] >= 0.9 * H or box[3] <= top_cut or _is_footer(s):
            continue                             # footer, page number, logo, title, tabs
        if (box[2] - box[0]) * (box[3] - box[1]) > 0.7 * W * H:
            continue                             # full-slide background art
        frame = _is_frame(s, box, W, H)
        if frame:
            frames.append((s, box))
        span = _text_span(s, box) if s.has_text_frame else None
        if span:
            items.append((span, _snip(s), s))
        if frame or (not s.has_text_frame or not s.text_frame.text.strip()):
            if s.shape_type == 9 or (box[3] - box[1]) < 0.03:  # lines and rules: decoration, not content
                continue
            items.append((box, s.name if not span else _snip(s), s))
    # 1) voids inside cards and panels
    # Bars that stand on one baseline at different heights (staircase, bar-like steps) are a chart,
    # not cards: their empty lower part is the design.
    def _bar(fb):
        same = [ob for _, ob in frames if abs(ob[3] - fb[3]) < 0.05 and ob != fb]
        return len(same) >= 2 and len({round(ob[3] - ob[1], 1) for ob in same + [fb]}) >= 3
    grouped = {}
    for f, fb in frames:
        if _bar(fb):
            continue
        fh = fb[3] - fb[1]
        kids = [(b, lab) for b, lab, o in items
                if not (o is f and b == fb) and _contains(fb, b, tol=0.04)
                and (b[2] - b[0]) * (b[3] - b[1]) < 0.95 * (fb[2] - fb[0]) * fh]
        if not kids:
            continue
        spans = sorted(kids, key=lambda k: k[0][1])
        merged = []                              # [y0, y1, first label, last label]
        for b, lab in spans:
            if merged and b[1] <= merged[-1][1] + 0.02:
                if b[3] > merged[-1][1]:
                    merged[-1][1], merged[-1][3] = b[3], lab
            else:
                merged.append([b[1], b[3], lab, lab])
        worst = None
        for a, b in zip(merged, merged[1:]):
            g = b[0] - a[1]
            if g >= SPACE["card_gap"] and (g / fh >= SPACE["card_ratio"] or g >= SPACE["any_gap"]):
                if not worst or g > worst[0]:
                    worst = (g, f"between {a[3]} and {b[2]}")
        bottom = fb[3] - merged[-1][1]
        if bottom >= SPACE["card_gap"] and (bottom / fh >= SPACE["edge_ratio"] or bottom >= SPACE["any_gap"] + 0.2):
            if not worst or bottom > worst[0]:
                worst = (bottom, f"under {merged[-1][3]}")
        top = merged[0][0] - fb[1]
        if top >= SPACE["card_gap"] + 0.1 and top / fh >= SPACE["edge_ratio"] + 0.05:
            if not worst or top > worst[0]:
                worst = (top, f"above {merged[0][2]}")
        if worst:
            key = (round(fb[1], 1), round(fh, 1), round(worst[0], 1))
            grouped.setdefault(key, []).append((f, fb, worst))
    for (_, fh, g), hits in grouped.items():
        f, fb, (gap, where) = hits[0]
        size = f"{fb[2] - fb[0]:.1f}x{fh:.1f}in"
        if len(hits) > 1:
            what = f"{len(hits)} cards in a row ({size}) each have"
        elif f.has_text_frame and f.text_frame.text.strip():
            what = f"Card {_snip(f)} ({size}) has"
        else:
            what = f"A {size} {'panel' if fh >= 3 else 'card'} has"
        out.append(("warn", "void",
                    f"{what} {gap:.2f}in of empty space {where} ({gap / fh:.0%} of its height). "
                    f"Size the card to its content and move the freed space to the slide, or fill it with "
                    f"substance (2-3 bullets, a KPI, a tile row)"))
    # 2) the body stops early; 3) an empty band between blocks
    body = sorted((b[1], min(b[3], foot)) for b, _, _ in items if b[1] < foot)
    if len(body) >= 2:
        start = max(top_cut, min(y for y, _ in body))
        end = max(b for _, b in body)
        gap = foot - end
        if gap >= max(SPACE["fill_gap"], SPACE["fill_ratio"] * (foot - start)):
            out.append(("warn", "fill",
                        f"content ends {gap:.2f}in above the footer zone ({gap / (foot - start):.0%} of the body is "
                        f"empty at the bottom). Add a block that carries the message (key message, table, "
                        f"comparison, more detail per step), give the existing blocks more substance, or merge "
                        f"this slide with its neighbour. If the material itself is thin, research it first (see 'thin')"))
        reach, band = start, (0.0, 0.0)
        for y0, y1 in body:
            if y0 - reach > band[0]:
                band = (y0 - reach, reach)
            reach = max(reach, y1)
        if band[0] >= max(SPACE["band_gap"], 0.17 * (foot - start)):
            out.append(("warn", "space",
                        f"{band[0]:.2f}in empty horizontal band at y={band[1]:.2f}in between blocks. "
                        f"Move the blocks together and use the space below, or fill the band"))
    return out


CONTENT = dict(
    slide_words=70,   # a content slide with fewer words (and no chart, table or big picture) is thin
    card_words=3,     # a card this size with this few words of its own says almost nothing
    card_area=1.5,    # sq in
    card_h=1.2,       # in: shorter boxes are diagram cells and labels
    repeat_words=3,   # a line this long that appears twice on a slide is repetition
)
RESEARCH = ("Research before writing more: look up verified details that support the slide's message "
            "(official product docs, release notes, customer cases, the user's own material, or the "
            "neighbouring slides), add only what moves the story forward at this point in the deck, "
            "and record each source with s.source(). Never invent figures, customers or claims")


def _words(text):
    """English words plus Chinese characters / 2 (a rough word equivalent)."""
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-.%+]*", text)) + cjk / 2


def _norm(line):
    return re.sub(r"[\s\W_]+", " ", line.lower()).strip()


def content_findings(shapes, W, H, structural=False, title=""):
    """Content depth on one slide: [(level, kind, message)].

    - 'thin': the slide carries too little to be worth a slide, or a card holds only a title.
    - 'repeat': the same line appears in two places on the slide (a box repeating its neighbour).
    The fix is substance found by research and placed where the story needs it, not padding."""
    out = []
    if structural:
        return out
    flat = [(s, b) for s, b in _flat(shapes) if 0.18 * H <= b[1] < 0.9 * H and not _is_footer(s)]
    visual = any(getattr(s, "has_chart", False) or getattr(s, "has_table", False) or
                 (s.shape_type == 13 and (b[2] - b[0]) * (b[3] - b[1]) > 2.0) for s, b in flat)
    texts = [(s, b) for s, b in flat if s.has_text_frame and s.text_frame.text.strip()]
    total = sum(_words(s.text_frame.text) for s, _ in texts)
    about = f" on {title!r}" if title else ""
    if not visual and texts and total < CONTENT["slide_words"]:
        out.append(("warn", "thin", f"the slide{about} carries only {total:.0f} words of content. {RESEARCH}"))
    # cards whose own text is just a label
    frames = [(s, b) for s, b in flat if _is_frame(s, b, W, H)]
    for f, fb in frames:
        if (fb[2] - fb[0]) * (fb[3] - fb[1]) < CONTENT["card_area"] or fb[3] - fb[1] < CONTENT["card_h"]:
            continue  # small boxes and diagram cells carry short labels by design
        inner = [ib for o, ib in frames if o is not f and _contains(fb, ib, 0.04) and ib != fb]
        if any(o is not f and _contains(fb, ib, 0.04) and o.has_text_frame and o.text_frame.text.strip()
               for o, ib in frames):
            continue  # a container of labelled boxes (a layer, a lane) is a diagram row
        own = [s for s, b in flat if _contains(fb, b, 0.04) and not any(_contains(ib, b, 0.04) for ib in inner)
               and (s is f or (b[2] - b[0]) * (b[3] - b[1]) < (fb[2] - fb[0]) * (fb[3] - fb[1]))]
        if any(getattr(s, "has_chart", False) or getattr(s, "has_table", False) or s.shape_type == 13 and s is not f
               and (lambda bb: (bb[2] - bb[0]) * (bb[3] - bb[1]) > 0.5)(_box(s)) for s in own):
            continue
        words = sum(_words(s.text_frame.text) for s in own if s.has_text_frame)
        if 0 < words <= CONTENT["card_words"]:
            label = next((" ".join(s.text_frame.text.split())[:30] for s in own if s.has_text_frame and s.text_frame.text.strip()), "")
            out.append(("warn", "thin", f"card {label!r} says only {words:.0f} word(s) of its own; give it 2-3 lines "
                                        f"on what it does or why it matters. {RESEARCH}"))
    # the same line twice
    seen = {}
    for s, b in texts:
        for line in re.split(r"[\n\v]", s.text_frame.text):
            key = _norm(line)
            if _words(line) >= CONTENT["repeat_words"] and key:
                seen.setdefault(key, set()).add(s.shape_id)
    for key, ids in seen.items():
        if len(ids) > 1:
            out.append(("warn", "repeat", f"{key[:50]!r} appears {len(ids)} times on the slide. Say it once and use "
                                          f"the freed space for a point the slide does not make yet"))
    return out


AGENDA_TITLES = ("agenda", "contents", "议程", "目录", "目 录")


def _structural(hs):
    pid = hs.pattern.get("id", "")
    return hs.pattern.get("category") in ("opening", "closing") or pid.startswith(("cover", "divider")) \
        or pid in ("closing", "thanks", "thank-you", "contents-3col") or getattr(hs, "_agenda", False)


def check_slide(hs):
    """Return warnings for shapes the deck added or changed on this slide."""
    out = []
    slide = hs.slide
    shapes = list(_iter_shapes(slide.shapes))
    new = [s for s in shapes if s.shape_id not in hs._orig_ids]
    changed = [s for s in shapes if s.shape_id in hs._touched and s.shape_id in hs._orig_ids]
    texts = [s for s in new if s.has_text_frame and s.text_frame.text.strip()]
    # 1) overflow of text boxes (added or changed)
    for s in texts + [c for c in changed if c.has_text_frame and c.text_frame.text.strip()]:
        x0, y0, x1, y1 = _box(s)
        w = x1 - x0
        tf = s.text_frame
        ins = (tf.margin_left or 0) / 914400 + (tf.margin_right or 0) / 914400 if s.shape_id not in hs._orig_ids else 0.1
        pt = _first_pt(s)
        paras = [p.text for p in tf.paragraphs]
        bold = any(r.font.bold for p in tf.paragraphs for r in p.runs)
        bp = tf._txBody.find(qn("a:bodyPr"))
        if bp is not None and s.shape_id != hs.title_id and (
                bp.find(qn("a:spAutoFit")) is not None or bp.get("wrap") == "none"):
            continue  # PowerPoint grows or does not wrap this box: it cannot overflow
        need = 0.0  # measure each paragraph at its own size (a KPI number is bigger than its caption)
        for p in tf.paragraphs:
            psz = next((r.font.size.pt for r in p.runs if r.font.size), None) or _first_pt(s)
            need += text_height_in([p.text], max(0.2, w - ins), psz, bold)
        if s.shape_id == hs.title_id:
            lines = sum(wrap_lines(t, w, pt) for t in paras)
            if lines > 2:
                out.append(f"title wraps to {lines} lines; keep it to 2: {tf.text[:50]!r}")
            continue
        if need > (y1 - y0) + 0.08:
            out.append(f"text overflows its box by {need-(y1-y0):.2f}in ({pt:g}pt): {tf.text[:50]!r}")
    # 2) overlaps among added text boxes, and added text over added pictures
    def _geom(sh):
        g = sh._element.find(".//" + qn("a:prstGeom"))
        return g.get("prst") if g is not None else ""
    nest = {"chevron", "homePlate"}
    for i, a in enumerate(texts):
        for b in texts[i + 1:]:
            if _geom(a) in nest and _geom(b) in nest:
                continue  # process chevrons interlock by design
            if _overlap(_box(a), _box(b)) and not (_contains(_box(a), _box(b)) and not a.text_frame.text.strip()):
                out.append(f"text boxes overlap: {a.text_frame.text[:30]!r} / {b.text_frame.text[:30]!r}")
    pics = [s for s in new if s.shape_type == 13]
    for t in texts:
        for p in pics:
            if _overlap(_box(t), _box(p), tol=0.05):
                out.append(f"text overlaps an icon/image: {t.text_frame.text[:40]!r}")
    # 3) spacing: voids inside cards, a body that stops early, empty bands between blocks
    W_, H_ = hs.deck.prs.slide_width / 914400, hs.deck.prs.slide_height / 914400
    for _lvl, _kind, msg in spacing_findings(slide.shapes, W_, H_, structural=_structural(hs)):
        out.append(f"spacing ({_kind}): {msg}")
    # 4) content depth: thin slides and cards, lines said twice
    _title = next((x.text_frame.text.strip() for x in shapes if x.shape_id == hs.title_id and x.has_text_frame), "")
    for _lvl, _kind, msg in content_findings(slide.shapes, W_, H_, structural=_structural(hs), title=_title):
        out.append(f"content ({_kind}): {msg}")
    # 5) bounds: content must stay on the slide and above the footer
    for s in new:
        g = s._element.find(".//" + qn("a:prstGeom"))
        if g is not None and g.get("prst") == "arc":
            continue
        x0, y0, x1, y1 = _box(s)
        if x0 < 0.3 or x1 > 13.05 or y0 < 0.05 or y1 > 6.9:
            out.append(f"shape outside the safe area ({x0:.2f},{y0:.2f})-({x1:.2f},{y1:.2f}): {s.name}")
    return out


def _deck_check(self):
    res = [(n, p, m) for (n, p, m) in self.warnings]
    for want, got in ICON_SUBSTITUTES.items():
        res.append((0, "icons", f"icon {want!r} does not exist; used {got!r} instead. "
                                f"Pick a name from assets/icons/icons.json (or nearest_icons({want!r}))"))
    for hs in self.slides:
        for m in check_slide(hs):
            res.append((hs.index, hs.pattern["id"], m))
    return res


Deck.check = _deck_check

_orig_init = Deck.__init__


def _init(self, *a, font=None, strict=False, cjk_space="tight", **k):
    _orig_init(self, *a, **k)
    self.warnings = []
    self.strict = strict
    self.cjk_space = cjk_space  # "tight" (Chinese corporate convention) or "keep"
    sp = self._schema_path
    self.schema = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {}
    self.font = font or FONT_LATIN


Deck.__init__ = _init
_orig_add = Deck.add


def _add(self, key):
    hs = _orig_add(self, key)
    hs.index = len(self.slides)
    return hs


Deck.add = _add


def _apply_font(self, latin):
    """Use one Latin font everywhere: theme, masters, layouts and slides."""
    if latin in (None, "", "Arial"):
        return
    pat = re.compile(rb'(<a:(?:latin|cs) typeface=")(Arial|Huawei Sans)(")')
    for part in self.prs.part.package.iter_parts():
        ct = part.content_type
        if "theme" in ct and hasattr(part, "_blob") and part._blob:
            part._blob = pat.sub(rb"\g<1>" + latin.encode() + rb"\g<3>", part._blob)
        elif hasattr(part, "_element") and ("slide" in ct):
            for el in part._element.iter(qn("a:latin"), qn("a:cs")):
                if el.get("typeface") in ("Arial", "Huawei Sans"):
                    el.set("typeface", latin)
                    for a_ in ("panose", "pitchFamily", "charset"):
                        el.attrib.pop(a_, None)


_orig_save = Deck.save


def _snap_sizes(self):
    for hs in self.slides:
        for sh in _iter_shapes(hs.slide.shapes):
            if sh.shape_id in hs._orig_ids:
                continue
            for tag in ("a:rPr", "a:endParaRPr", "a:defRPr"):
                for r in sh._element.iter(qn(tag)):
                    if r.get("sz"):
                        r.set("sz", str(int(round(snap(int(r.get("sz")) / 100) * 100))))


def _tighten_slides(self):
    """Remove Chinese/Latin spaces in text the deck wrote (added shapes and filled slots),
    including spaces that sit at a run boundary."""
    if getattr(self, "cjk_space", "tight") != "tight":
        return
    for hs in self.slides:
        for sh in _iter_shapes(hs.slide.shapes):
            if sh.shape_id in hs._orig_ids and sh.shape_id not in hs._touched:
                continue
            for p in sh._element.iter(qn("a:p")):
                ts = [t for t in p.iter(qn("a:t")) if t.text]
                if not ts:
                    continue
                full = "".join(t.text for t in ts)
                drop = set()
                for m in _GAP.finditer(full):
                    drop.update(range(m.start(), m.end()))
                if not drop:
                    continue
                pos = 0
                for t in ts:
                    n = len(t.text)
                    t.text = "".join(ch for i, ch in enumerate(t.text) if pos + i not in drop)
                    pos += n


def _save(self, path, drop_library=True):
    _tighten_slides(self)
    _snap_sizes(self)
    _apply_font(self, self.font)
    return _orig_save(self, path, drop_library)


Deck.save = _save


# ===========================================================================
# Signature recipes: hub-and-spoke, semicircle, arcs, staircase, house, world map
# ===========================================================================
import math as _m

_MAP = json.loads((ROOT / "assets" / "world_map.json").read_text(encoding="utf-8"))
_LONLAT = {  # (longitude, latitude) of a label point for each region
    "north america": (-100, 45), "usa": (-98, 39), "canada": (-105, 58), "mexico": (-102, 23),
    "latin america": (-60, -12), "brazil": (-52, -10), "chile": (-71, -33), "argentina": (-64, -35),
    "peru": (-75, -10), "colombia": (-73, 4),
    "europe": (12, 50), "uk": (-2, 53), "germany": (10, 51), "france": (2, 47), "spain": (-4, 40),
    "ireland": (-8, 53), "italy": (12, 43), "netherlands": (5, 52), "poland": (19, 52), "turkey": (35, 39),
    "russia": (90, 60), "middle east": (45, 27), "saudi arabia": (45, 24), "uae": (54, 24), "qatar": (51, 25),
    "egypt": (30, 27), "africa": (20, 5), "nigeria": (8, 9), "kenya": (38, 0), "south africa": (25, -29),
    "india": (78, 22), "pakistan": (69, 30), "china": (104, 35), "hong kong": (114, 22), "taiwan": (121, 24),
    "japan": (138, 37), "south korea": (128, 36), "asia pacific": (115, 5), "southeast asia": (110, 8),
    "thailand": (101, 15), "vietnam": (106, 16), "singapore": (104, 1.3), "malaysia": (102, 4),
    "indonesia": (115, -2), "philippines": (122, 12), "australia": (134, -25), "new zealand": (172, -41),
}


def map_xy(lon, lat):
    """Fraction (fx, fy) of assets/world_map.png for a longitude/latitude."""
    m = _MAP
    if lon < m["lon0"]:
        lon += 360
    return (lon - m["lon0"]) / (m["lon1"] - m["lon0"]), (m["lat0"] - lat) / (m["lat0"] - m["lat1"])


REGIONS = {k: map_xy(*v) for k, v in _LONLAT.items()}  # name -> (fx, fy); pass (fx, fy) or {"lon","lat"} for others


def _dot(self, x, y, d=0.16, color=RED, ring=True):
    if ring:
        r = self._sp(MSO_SHAPE.OVAL, x - d, y - d, 2 * d, 2 * d)
        r.fill.solid(); r.fill.fore_color.rgb = RGBColor.from_string(color)
        self._set_alpha(r, 22000); self._no_line(r)
    c = self._sp(MSO_SHAPE.OVAL, x - d / 2, y - d / 2, d, d)
    c.fill.solid(); c.fill.fore_color.rgb = RGBColor.from_string(color)
    c.line.color.rgb = RGBColor.from_string(WHITE); c.line.width = Pt(1.25)
    return c


def _set_alpha(self, sh, alpha):
    clr = sh._element.spPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    etree.SubElement(clr, qn("a:alpha"), val=str(alpha))


def _label_block(self, x, y, w, title, body=None, align="l", title_size=None, body_size=None, color=RED):
    """Title (red bold) + optional body; returns the bottom y. Sizes shrink until both fit width."""
    ts = title_size or STYLE["heading"]; bs = body_size or STYLE["small"] + 0.5
    th = _h(title, w, ts, True)
    self.text(x, y, w, th, title, size=ts, bold=True, color=color, align=align)
    if body:
        bh = _h(body, w, bs)
        self.text(x, y + th, w, bh, body, size=bs, color=DARK, align=align)
        return y + th + bh
    return y + th


def _block_h(title, body, w, ts=None, bs=None):
    ts = ts or STYLE["heading"]; bs = bs or STYLE["small"] + 0.5
    return _h(title, w, ts, True) + (_h(body, w, bs) if body else 0)


def _hub_spoke(self, center, items, x=None, y=None, w=None, h=None, label_w=2.0, center_sub=None):
    """Central hub with 3-10 satellites around it. items: [{title, body?, icon?}].
    Labels sit outside the orbit (left/right/top/bottom by angle) so they never cross the hub."""
    x = GRID["left"] if x is None else x; y = GRID["top"] if y is None else y
    w = GRID["width"] if w is None else w; h = (GRID["bottom"] - y) if h is None else h
    n = len(items)
    cx, cy = x + w / 2, y + h / 2
    rc = min(h * 0.2, 0.95)
    rs = 0.3
    a = max(rc + rs + 0.4, w / 2 - label_w - rs - 0.15)   # orbit radii
    b = max(rc + rs + 0.3, h / 2 - rs - 0.5)
    # orbit ring
    ring = self._sp(MSO_SHAPE.OVAL, cx - a, cy - b, 2 * a, 2 * b)
    ring.fill.background(); ring.line.color.rgb = RGBColor.from_string("D9D9D9"); ring.line.width = Pt(1)
    ring.line.dash_style = 4
    hub = self._sp(MSO_SHAPE.OVAL, cx - rc, cy - rc, 2 * rc, 2 * rc)
    hub.fill.solid(); hub.fill.fore_color.rgb = RGBColor.from_string(WHITE)
    hub.line.color.rgb = RGBColor.from_string(RED); hub.line.width = Pt(2)
    self._shadow(hub, blur=254000, alpha=18000)
    lines = [center] + ([center_sub] if center_sub else [])
    s, ok = fit_size([center], rc * 1.5, rc * 1.0, start=STYLE["title"] + 2, minimum=STYLE["min"] + 1, bold=True)
    self.text(cx - rc * 0.75, cy - rc * 0.6, rc * 1.5, rc * 1.2, [f"[[**{center}**]]"] + ([center_sub] if center_sub else []),
              size=s, align="c", anchor="m")
    boxes = []
    for i, it in enumerate(items):
        ang = -_m.pi / 2 + 2 * _m.pi * i / n
        sx, sy = cx + a * _m.cos(ang), cy + b * _m.sin(ang)
        # spoke
        self.line(cx + rc * _m.cos(ang), cy + rc * _m.sin(ang), sx - rs * _m.cos(ang), sy - rs * _m.sin(ang), color="BFBFBF", width=1)
        if it.get("icon"):
            self.icon(sx - rs, sy - rs, 2 * rs, it["icon"])
        else:
            c = self._sp(MSO_SHAPE.OVAL, sx - rs, sy - rs, 2 * rs, 2 * rs)
            c.fill.solid(); c.fill.fore_color.rgb = RGBColor.from_string(WHITE)
            c.line.color.rgb = RGBColor.from_string(GRAY_SOFT); self._shadow(c, blur=152400, alpha=15000)
            self.text(sx - rs, sy - rs, 2 * rs, 2 * rs, f"{i+1:02d}", size=STYLE["heading"], bold=True, color=RED, align="c", anchor="m")
        ca = _m.cos(ang)
        bh = _block_h(it["title"], it.get("body"), label_w)
        if ca > 0.35:
            lx, ly, al = sx + rs + 0.1, sy - bh / 2, "l"
        elif ca < -0.35:
            lx, ly, al = sx - rs - 0.1 - label_w, sy - bh / 2, "r"
        elif _m.sin(ang) < 0:
            lx, ly, al = sx - label_w / 2, sy - rs - 0.06 - bh, "c"
        else:
            lx, ly, al = sx - label_w / 2, sy + rs + 0.06, "c"
        lx = min(max(lx, 0.35), 13.0 - label_w)
        ly = min(max(ly, 1.2), 6.85 - bh)
        boxes.append((lx, ly, lx + label_w, ly + bh))
        _label_block(self, lx, ly, label_w, it["title"], it.get("body"), align=al)
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if _overlap(boxes[i], boxes[j]):
                _warn(self, f"hub labels {i+1} and {j+1} collide: use fewer items, shorter text or a larger area")
    return y + h


def _semicircle(self, center, items, x=None, y=None, w=None, h=None, label_w=1.75, center_sub=None):
    """Platform at the bottom centre with 3-9 nodes on an arc above it (industries, scenarios)."""
    x = GRID["left"] if x is None else x; y = GRID["top"] if y is None else y
    w = GRID["width"] if w is None else w; h = (GRID["bottom"] - y) if h is None else h
    n = len(items)
    pw, ph = min(3.6, w * 0.32), 0.95
    px, py = x + (w - pw) / 2, y + h - ph
    cx, cy = x + w / 2, py + ph * 0.35
    rn = 0.28
    a = w / 2 - label_w - rn - 0.15
    b = h - ph * 0.35 - rn - 0.55
    arc = self._sp(MSO_SHAPE.ARC, cx - a, cy - b, 2 * a, 2 * b)
    av = arc._element.spPr.find(qn("a:prstGeom")).find(qn("a:avLst"))
    for gd in list(av):
        av.remove(gd)
    etree.SubElement(av, qn("a:gd"), name="adj1", fmla="val 10800000")
    etree.SubElement(av, qn("a:gd"), name="adj2", fmla="val 0")
    arc.fill.background()
    arc.line.color.rgb = RGBColor.from_string("D0D0D0"); arc.line.width = Pt(1.5); arc.line.dash_style = 4
    plat = self.card(px, py, pw, ph, "white", radius=0.15)
    plat.line.color.rgb = RGBColor.from_string(RED); plat.line.width = Pt(1.25)
    s, _ = fit_size([center], pw - 0.3, 0.5, start=STYLE["title"] + 1, minimum=10, bold=True)
    self.text(px + 0.15, py + 0.08, pw - 0.3, ph - 0.16, [f"[[**{center}**]]"] + ([center_sub] if center_sub else []),
              size=s, align="c", anchor="m")
    boxes = []
    pos = []
    for i in range(n):
        ang = _m.pi + _m.pi * (i + 0.5) / n   # left (180deg) over the top to the right
        pos.append((cx + a * _m.cos(ang), cy + b * _m.sin(ang), ang))
    for i, (it, (sx, sy, ang)) in enumerate(zip(items, pos)):
        if it.get("icon"):
            self.icon(sx - rn, sy - rn, 2 * rn, it["icon"])
        else:
            _dot(self, sx, sy, 0.18)
        ca = _m.cos(ang)
        if abs(ca) > 0.55:
            lw_ = label_w
        else:  # centred above the node: keep clear of the neighbours
            gaps = [abs(sx - pos[j][0]) for j in (i - 1, i + 1) if 0 <= j < n]
            lw_ = max(0.9, min(label_w, min(gaps) - 0.12))
        bh = _block_h(it["title"], it.get("body"), lw_)
        if ca < -0.55:
            lx, ly, al = sx - rn - 0.08 - lw_, sy - bh / 2, "r"
        elif ca > 0.55:
            lx, ly, al = sx + rn + 0.08, sy - bh / 2, "l"
        else:
            lx, ly, al = sx - lw_ / 2, sy - rn - 0.05 - bh, "c"
        lx = min(max(lx, 0.35), 13.0 - lw_); ly = max(ly, 1.15)
        boxes.append((lx, ly, lx + lw_, ly + bh))
        _label_block(self, lx, ly, lw_, it["title"], it.get("body"), align=al)
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            if _overlap(boxes[i], boxes[j]):
                _warn(self, f"semicircle labels {i+1} and {j+1} collide: shorten text or use fewer nodes")
    return y + h


def _arc_columns(self, vision, groups, columns_, y=None, h=None, caption_color=RED):
    """Curved vision line over audience pills, then N columns of items with red captions.
    groups: ['Consumers', ...]; columns_: [{title, items:[...], caption?}]."""
    y = GRID["top"] - 0.05 if y is None else y
    h = (GRID["bottom"] - y) if h is None else h
    x, w = GRID["left"], GRID["width"]
    vs, _ = fit_size([vision], w - 1, 0.4, start=STYLE["title"], minimum=10)
    self.text(x, y, w, 0.34, f"[[{vision}]]", size=vs, align="c", anchor="m", bold=False)
    ah = 1.1
    arc = self._sp(MSO_SHAPE.ARC, x, y + 0.42, w, 2 * ah)
    av = arc._element.spPr.find(qn("a:prstGeom")).find(qn("a:avLst"))
    for gd in list(av):
        av.remove(gd)
    etree.SubElement(av, qn("a:gd"), name="adj1", fmla="val 10800000")
    etree.SubElement(av, qn("a:gd"), name="adj2", fmla="val 0")
    arc.fill.background()
    arc.line.color.rgb = RGBColor.from_string(RED); arc.line.width = Pt(1.5)
    gcols = columns(len(groups), x=x + w * 0.12, w=w * 0.76, gap=0.3)
    acx, acy, aa, ab = x + w / 2, y + 0.42 + ah, w / 2, ah
    pill_h = 0.36
    for (gx, gw), g in zip(gcols, groups):
        mx = gx + gw / 2
        k = max(0.0, 1 - ((mx - acx) / aa) ** 2)
        ay = acy - ab * _m.sqrt(k)
        pw = min(gw, text_width_in(g, STYLE["heading"], True) + 0.5)
        self.pill(mx - pw / 2, ay + 0.1, pw, pill_h, g, size=STYLE["heading"])
    top = y + 0.42 + ah + 0.15
    cols = columns(len(columns_), gap=0.12)
    cap_h = max((_h(c.get("caption", ""), cw - 0.1, STYLE["small"]) for (_, cw), c in zip(cols, columns_)), default=0)
    for i, ((cx, cw), c) in enumerate(zip(cols, columns_)):
        th = _h(c["title"], cw - 0.1, STYLE["heading"], True)
        self.text(cx + 0.05, top, cw - 0.1, th, c["title"], size=STYLE["heading"], bold=True, align="c")
        items = c.get("items", [])
        avail = y + h - top - th - cap_h - 0.3
        if items:
            s, ok = fit_size(items, cw - 0.1, avail, start=STYLE["small"], minimum=7.5)
            if not ok:
                _warn(self, f"column '{c['title']}' has too many items")
            self.text(cx + 0.05, top + th + 0.08, cw - 0.1, avail, items, size=s, color=GRAY, align="c")
        if c.get("caption"):
            self.line(cx + 0.1, y + h - cap_h - 0.12, cx + cw - 0.1, y + h - cap_h - 0.12, color=RED, width=0.75)
            self.text(cx + 0.05, y + h - cap_h - 0.06, cw - 0.1, cap_h, c["caption"], size=STYLE["small"], color=RED, align="c")
        if i < len(cols) - 1:
            self.line(cx + cw + 0.06, top, cx + cw + 0.06, y + h - cap_h - 0.25, color="E6E6E6")
    return y + h


def _staircase(self, steps, goal=None, y=None, h=None, x=None, w=None):
    """Rising steps left to right: steps [{level, title, body?, tag?}]; goal = {title, body?} on top.
    Body text sits inside each step, so taller later steps carry more text."""
    x = GRID["left"] if x is None else x; w = GRID["width"] if w is None else w
    y = GRID["top"] if y is None else y; h = (GRID["bottom"] - y) if h is None else h
    n = len(steps)
    cols = columns(n, x=x, w=w, gap=0.06)
    base = y + h
    head = 0.55 + (0.5 if goal else 0)

    def need(st, cw):
        v = 0.17 + (0.34 if st.get("level") else 0) + _h(st["title"], cw - 0.2, STYLE["heading"] + 0.5, True) + 0.04
        return v + (_h(st.get("body", ""), cw - 0.2, STYLE["small"] + 0.5) if st.get("body") else 0) + 0.1
    h_min = max(need(st, cw) for (_, cw), st in zip(cols, steps))
    h_max = h - head
    if h_min > h_max:
        _warn(self, "staircase: step text is too long for the available height")
    heights = [h_min + (h_max - h_min) * (i / (n - 1) if n > 1 else 1) for i in range(n)]
    for i, ((cx, cw), st) in enumerate(zip(cols, steps)):
        top = base - heights[i]
        last = i == n - 1
        blk = self._sp(MSO_SHAPE.RECTANGLE, cx, top, cw, base - top)
        self._grad(blk, [(0, "EDEDED", 100000), (100000, "FFFFFF", 100000)], angle=5400000)
        self._no_line(blk)
        cap = self._sp(MSO_SHAPE.RECTANGLE, cx, top, cw, 0.05)
        cap.fill.solid(); cap.fill.fore_color.rgb = RGBColor.from_string(RED if last else "A6A6A6"); self._no_line(cap)
        iy = top + 0.12
        if st.get("level"):
            self.text(cx + 0.1, iy, cw - 0.2, 0.32, st["level"], size=STYLE["title"] + 3, bold=True, color=RED, align="l")
            iy += 0.34
        th = _h(st["title"], cw - 0.2, STYLE["heading"] + 0.5, True)
        self.text(cx + 0.1, iy, cw - 0.2, th, st["title"], size=STYLE["heading"] + 0.5, bold=True)
        iy += th + 0.04
        if st.get("body"):
            _rec_text(self, cx + 0.1, iy, cw - 0.2, base - iy - 0.08, st["body"], size=STYLE["small"] + 0.5, color=GRAY)
        if st.get("tag"):
            self.text(cx, top - 0.3, cw, 0.26, st["tag"], size=STYLE["small"], color=GRAY_MID, align="c", anchor="b")
    if goal:
        cx, cw = cols[-1]
        gy = base - heights[-1] - 0.5 - (0.3 if steps[-1].get("tag") else 0)
        gw = min(text_width_in(goal["title"], STYLE["title"], True) + 0.1, cw + 1.6)
        gx = cx + cw - gw
        star = self._sp(MSO_SHAPE.STAR_5_POINT, gx - 0.38, gy + 0.03, 0.3, 0.3)
        star.fill.solid(); star.fill.fore_color.rgb = RGBColor.from_string(RED); self._no_line(star)
        self.text(gx, gy, gw, 0.36, goal["title"], size=STYLE["title"], bold=True, color=RED, anchor="m")
    # rising guide line through the step tops
    (fx, fw), (lx, lw) = cols[0], cols[-1]
    self.line(fx + fw / 2, base - heights[0] - 0.25, lx + lw / 2, base - heights[-1] - 0.25, color="D0D0D0", dash=True)
    return y + h


def _strategy_house(self, roof, pillars, foundations=(), y=None, h=None, roof_sub=None):
    """Roof (mission) over N pillars over foundation bands. pillars: [{title, bullets|body, icon?}];
    foundations: [{title, items?}] drawn bottom-up as full-width bands."""
    x, w = GRID["left"], GRID["width"]
    y = GRID["top"] - 0.05 if y is None else y
    h = (GRID["bottom"] - y) if h is None else h
    rh = 0.72
    roof_sh = self._sp(MSO_SHAPE.TRAPEZOID, x, y, w, rh)
    roof_sh.adjustments[0] = 0.12
    roof_sh.fill.solid(); roof_sh.fill.fore_color.rgb = RGBColor.from_string(RED); self._no_line(roof_sh)
    s, _ = fit_size([roof], w - 2.5, 0.42, start=STYLE["title"] + 2, minimum=11, bold=True)
    self.text(x + 1.2, y + 0.06, w - 2.4, rh - 0.12, [f"**{roof}**"] + ([roof_sub] if roof_sub else []),
              size=s, color=WHITE, align="c", anchor="m")
    fh = 0.42
    fz = len(foundations) * (fh + 0.06)
    py = y + rh + 0.1
    cols = columns(len(pillars), x=x + 0.1, w=w - 0.2, gap=0.12)

    def _pillar_need(p, cw):
        n = 0.12 + (0.58 if p.get("icon") else 0) + _h(p["title"], cw - 0.24, STYLE["heading"] + 0.5, True) + 0.06
        body = p.get("bullets") or p.get("body")
        if body:
            n += (_h(body, cw - 0.4, STYLE["body"], gap_pt=2) if p.get("bullets") else _h(body, cw - 0.24, STYLE["body"])) + 0.06
        return n + 0.16
    ph_max = y + h - fz - py - 0.06
    ph = min(ph_max, max(_pillar_need(p, cw) for (cx, cw), p in zip(cols, pillars)))  # pillars hug their content
    h = py + ph + 0.06 + fz - y
    for (cx, cw), p in zip(cols, pillars):
        self.card(cx, py, cw, ph, "gray")
        iy = py + 0.12
        if p.get("icon"):
            self.icon(cx + (cw - 0.5) / 2, iy, 0.5, p["icon"]); iy += 0.58
        th = _h(p["title"], cw - 0.24, STYLE["heading"] + 0.5, True)
        self.text(cx + 0.12, iy, cw - 0.24, th, p["title"], size=STYLE["heading"] + 0.5, bold=True, color=RED, align="c")
        iy += th + 0.06
        body = p.get("bullets") or p.get("body")
        if body:
            avail = py + ph - iy - 0.1
            if p.get("bullets"):
                bs, ok = fit_size(body, cw - 0.4, avail, start=STYLE["body"], minimum=STYLE["min"], para_gap_pt=2)
                if not ok:
                    _warn(self, f"pillar '{p['title']}' bullets overflow")
                self.bullets(cx + 0.12, iy, cw - 0.24, avail, body, size=bs, gap_pt=2)
            else:
                _rec_text(self, cx + 0.12, iy, cw - 0.24, avail, body, align="c")
    fy = y + h - fz
    for f in foundations:
        band = self._sp(MSO_SHAPE.RECTANGLE, x, fy, w, fh)
        self._grad(band, [(0, "FFFFFF", 100000), (100000, "E3E3E3", 100000)], angle=5400000)
        band.line.color.rgb = RGBColor.from_string("D9D9D9"); band.line.width = Pt(0.5)
        lw = min(3.0, text_width_in(f["title"], STYLE["heading"], True) + 0.4)
        self.text(x + 0.15, fy, lw, fh, f["title"], size=STYLE["heading"], bold=True, color=RED, anchor="m")
        if f.get("items"):
            its = "   |   ".join(f["items"])
            _rec_text(self, x + 0.15 + lw, fy, w - lw - 0.3, fh, its, size=STYLE["body"], align="c", anchor="m")
        fy += fh + 0.06
    return y + h


def _world_map(self, regions, x=None, y=None, w=None, h=None, label_w=2.2, kpis=None):
    """Map with red pins and callout labels in side columns (left/right by longitude), joined by
    leader lines. regions: [{name, title?, body?}] where name is a key of REGIONS or (fx, fy)."""
    x = GRID["left"] if x is None else x; y = GRID["top"] if y is None else y
    w = GRID["width"] if w is None else w; h = (GRID["bottom"] - y) if h is None else h
    if kpis:
        y = self.kpis(kpis, y=y, band=False) + 0.1
        h = GRID["bottom"] - y
    mw = w - 2 * (label_w + 0.25)
    ar = _MAP["h"] / _MAP["w"]
    mh = mw * ar
    if mh > h:
        mh = h; mw = mh / ar
    mx = x + (w - mw) / 2; my = y + (h - mh) / 2
    self.slide.shapes.add_picture(str(ROOT / "assets" / "world_map.png"), Inches(mx), Inches(my), Inches(mw), Inches(mh))
    pins = []
    for r in regions:
        key = r["name"]
        if "lon" in r and "lat" in r:
            fx, fy = map_xy(r["lon"], r["lat"])
        else:
            fx, fy = key if isinstance(key, (tuple, list)) else REGIONS[str(key).lower()]
        pins.append((mx + fx * mw, my + fy * mh, r))
    left = [p for p in pins if p[0] < mx + mw / 2]
    if abs(2 * len(left) - len(pins)) > 1:  # balance the two label columns: westernmost half goes left
        left = sorted(pins, key=lambda p: p[0])[:(len(pins) + 1) // 2]
    right = sorted([p for p in pins if p not in left], key=lambda p: p[1])
    left = sorted(left, key=lambda p: p[1])
    for side, group in (("l", left), ("r", right)):
        if not group:
            continue
        hs = [_block_h(r.get("title", r["name"] if isinstance(r["name"], str) else ""), r.get("body"), label_w) for _, _, r in group]
        gap = max(0.08, (h - sum(hs)) / (len(group) + 1))
        if sum(hs) + gap * (len(group) - 1) > h:
            _warn(self, "world map: too many labels on one side; shorten bodies or reduce regions")
        ly = y + gap
        lx = x if side == "l" else x + w - label_w
        for (px, py, r), bh in zip(group, hs):
            title = r.get("title", r["name"] if isinstance(r["name"], str) else "")
            _label_block(self, lx, ly, label_w, title, r.get("body"), align="r" if side == "l" else "l")
            ax = lx + label_w + 0.05 if side == "l" else lx - 0.05
            self.line(ax, ly + 0.12, px, py, color="BFBFBF", width=0.75)
            ly += bh + gap
    for px, py, r in pins:
        _dot(self, px, py, 0.14)
    return y + h


for _n, _f in (("hub_spoke", _hub_spoke), ("semicircle", _semicircle), ("arc_columns", _arc_columns),
               ("staircase", _staircase), ("strategy_house", _strategy_house), ("world_map", _world_map),
               ("_set_alpha", _set_alpha), ("dot", _dot)):
    setattr(HSlide, _n, _f)


def _deck_unslop(self, path=None):
    """Run the unslop checker on a saved deck (path) and return its findings."""
    sys.path.insert(0, str(HERE))
    import unslop_check
    return unslop_check.check(path)


Deck.unslop = _deck_unslop


# ===========================================================================
# Borrow slides from another deck you are allowed to use (kept outside the repo)
# ===========================================================================
import hashlib as _hl
import io as _io
from pptx.opc.package import Part as _Part
from pptx.opc.packuri import PackURI as _PackURI

_EXT_CACHE = {}
_RID_ATTR = re.compile(rb'(r:(?:id|embed|link|pict|dm|lo|qs|cs)=")(rId\d+)(")')


def _tmpl(partname):
    pn = str(partname)
    t = re.sub(r"\d+(?=\.\w+$)", "%d", pn)
    return t if "%d" in t else re.sub(r"(\.\w+)$", r"%d\1", pn)


def _copy_part(deck, src, parent, reltype, memo):
    """Copy a part (and everything it relates to) from another package under `parent`.
    Returns the new rId on parent. Images are de-duplicated by content."""
    key = str(src.partname)
    if key in memo:
        return parent.relate_to(memo[key], reltype)
    pkg = deck.prs.part.package
    blob = src.blob
    if "image" in src.content_type:
        h = _hl.sha1(blob).hexdigest()
        hit = deck._img_index.get(h)
        if hit is not None:
            memo[key] = hit
            return parent.relate_to(hit, reltype)
    new = _Part(pkg.next_partname(_tmpl(src.partname)), src.content_type, pkg, b"")
    memo[key] = new
    rid = parent.relate_to(new, reltype)
    rmap = {}
    for old_rid, rel in src.rels.items():
        if rel.is_external:
            rmap[old_rid] = new.relate_to(rel.target_ref, rel.reltype, is_external=True)
        else:
            rmap[old_rid] = _copy_part(deck, rel.target_part, new, rel.reltype, memo)
    if rmap:
        blob = _RID_ATTR.sub(lambda m: m.group(1) + rmap.get(m.group(2).decode(), m.group(2).decode()).encode() + m.group(3), blob)
    new._blob = blob
    if "image" in src.content_type:
        deck._img_index[_hl.sha1(blob).hexdigest()] = new
    return rid


def _add_external(self, path, n, title_id=None):
    """Clone slide n (1-based) of another deck — ideally one built on the same template —
    with its images, charts and tags. Its text is the original
    content: set or delete every text shape (inspect_pattern.py --deck <path> <n>)."""
    path = str(path)
    if path not in _EXT_CACHE:
        _EXT_CACHE[path] = Presentation(path)
    ext = _EXT_CACHE[path]
    if not hasattr(self, "_img_index"):
        self._img_index = {}
        for p in self.prs.part.package.iter_parts():
            if "image" in p.content_type:
                self._img_index[_hl.sha1(p.blob).hexdigest()] = p
    src = ext.slides[n - 1]
    want = (str(src.slide_layout.part.partname), src.slide_layout.name)
    layout = next((l for m in self.prs.slide_masters for l in m.slide_layouts
                   if (str(l.part.partname), l.name) == want), None) \
        or next((l for m in self.prs.slide_masters for l in m.slide_layouts if l.name == want[1]), None) \
        or self._lib_slides[self.by["blank"]["n"] - 1].slide_layout
    new = self.prs.slides.add_slide(layout)
    dst_cSld = new._element.cSld
    for ch in list(dst_cSld):
        dst_cSld.remove(ch)
    sp = new.shapes._spTree
    for c in list(sp):
        sp.remove(c)
    for ch in src._element.cSld:
        if etree.QName(ch).localname == "spTree":
            for c in ch:
                sp.append(copy.deepcopy(c))
            dst_cSld.append(sp)
        else:
            dst_cSld.append(copy.deepcopy(ch))
    for ch in list(new._element):
        if ch is not dst_cSld:
            new._element.remove(ch)
    for ch in src._element:
        if etree.QName(ch).localname != "cSld":
            new._element.append(copy.deepcopy(ch))
    new._element.attrib.pop("show", None)
    memo, rid_map = {}, {}
    for old_rid, rel in src.part.rels.items():
        rt = rel.reltype
        if rt.endswith("/notesSlide") or rt.endswith("/slideLayout"):
            continue
        if rel.is_external:
            rid_map[old_rid] = new.part.relate_to(rel.target_ref, rt, is_external=True)
        else:
            rid_map[old_rid] = _copy_part(self, rel.target_part, new.part, rt, memo)
    rattrs = [qn("r:embed"), qn("r:link"), qn("r:id"), qn("r:pict"), qn("r:dm"), qn("r:lo"), qn("r:qs"), qn("r:cs")]
    for el in new._element.iter():
        for a_ in rattrs:
            v = el.get(a_)
            if v and v in rid_map:
                el.set(a_, rid_map[v])
    if title_id is None:  # the top-most wide text at title size
        for sh in _iter_shapes(new.shapes):
            if sh.has_text_frame and sh.text_frame.text.strip() and (sh.top or 0) < Inches(1.0) and (sh.width or 0) > Inches(8):
                title_id = sh.shape_id
                break
    pat = {"id": f"ext-{Path(path).stem}-{n}", "n": None, "title_id": title_id, "name": f"slide {n} of {Path(path).name}"}
    hs = HSlide(self, new, pat)
    self.slides.append(hs)
    hs.index = len(self.slides)
    return hs


Deck.add_external = _add_external


# ===========================================================================
# Your own logo, and an agenda recipe (the public template ships with neither)
# ===========================================================================
def _pic_xml(rid, sid, name, x, y, w, h):
    return etree.fromstring(
        f'<p:pic xmlns:p="{P}" xmlns:a="{A}" xmlns:r="{R}"><p:nvPicPr><p:cNvPr id="{sid}" name="{name}"/>'
        f'<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr>'
        f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
        f'<p:spPr><a:xfrm><a:off x="{int(Inches(x))}" y="{int(Inches(y))}"/><a:ext cx="{int(Inches(w))}" cy="{int(Inches(h))}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


def _set_logo(self, path, h=0.30, x=None, y=6.90, cover=True):
    """Put YOUR logo (a PNG/JPG you have the right to use) on every content slide, bottom right
    by default, and top-left on the cover. The bundled template has no logo on purpose."""
    from PIL import Image as _Img
    with _Img.open(path) as im:
        ar = im.width / im.height
    w = h * ar
    x = (13.333 - 0.80 - w) if x is None else x
    targets = [(m, x, y, h) for m in self.prs.slide_masters]
    if cover:
        targets += [(l, 0.80, 0.45, h * 1.2) for m in self.prs.slide_masters for l in m.slide_layouts
                    if l.name.lower().startswith("cover")]
    for obj, lx, ly, lh in targets:
        _, rid = obj.part.get_or_add_image_part(str(path))
        tree = obj.shapes._spTree
        ids = [int(e.get("id")) for e in tree.iter(qn("p:cNvPr")) if (e.get("id") or "").isdigit()]
        tree.append(_pic_xml(rid, max(ids + [1]) + 1, "Logo", lx, ly, lh * ar, lh))
    return self


Deck.set_logo = _set_logo


def _agenda(self, items, y=None, h=None, x=None, w=None, active=None):
    """Agenda / contents as a full-width list: a big red number, a bold item title and an
    optional one-line description per row, split by hairlines. items: ["Title", ...] or
    [{"title", "body"}], 2-7 items. active (1-based) highlights one item and dims the rest,
    so the same slide can open each section."""
    self._agenda = True  # an agenda is open by design: no fill check
    items = [i if isinstance(i, dict) else {"title": i} for i in items]
    if not 2 <= len(items) <= 7:
        _warn(self, "agenda: use 2-7 items"); items = items[:7]
    n = len(items)
    x = GRID["left"] if x is None else x; w = GRID["width"] if w is None else w
    y = 1.55 if y is None else y; h = (GRID["bottom"] - 0.1 - y) if h is None else h
    rh = min(1.25, h / n)
    y0 = y + (h - rh * n) / 2
    num_pt = 40 if rh >= 1.0 else 30
    title_pt = 20 if rh >= 1.0 else 16
    num_w, title_w = 1.35, 4.6
    for k, it in enumerate(items, 1):
        ry = y0 + (k - 1) * rh
        dim = active is not None and k != active
        self.line(x, ry, x + w, ry, color="D9D9D9")
        mid = ry + rh / 2
        self.text(x, mid - num_pt / 144 - 0.04, num_w, num_pt / 72 * 1.2, f"{k:02d}", size=num_pt,
                  color="D0D0D0" if dim else RED)
        self.text(x + num_w, mid - title_pt / 144 - 0.03, title_w, title_pt / 72 * 1.3, it["title"],
                  size=title_pt, bold=True, color="A6A6A6" if dim else DARK)
        if it.get("body"):
            bw = w - num_w - title_w - 0.2
            _rec_text(self, x + num_w + title_w + 0.2, mid - 0.11, bw, 0.42, it["body"], size=12,
                      color="BFBFBF" if dim else GRAY)
    self.line(x, y0 + n * rh, x + w, y0 + n * rh, color="D9D9D9")
    return y0 + n * rh


HSlide.agenda = _agenda


def _subtitle(self, text):
    """Fill the subtitle (cover) or the line under the title (closing, dividers) whatever the
    library calls that slot: 'subtitle_1' if present, else the first text slot below the title."""
    slots = self.schema.get("slots", {})
    name = "subtitle_1" if "subtitle_1" in slots else next(
        (n for n, v in sorted(slots.items(), key=lambda kv: (kv[1]["box"][1], kv[1]["box"][0])) if n != "title"), None)
    if name is None:
        if slots:  # a page with no editable text at all (fixed closing page) is fine
            _warn(self, "subtitle(): this pattern has no text slot besides the title")
        return self
    return self.set(name, text)


HSlide.subtitle = _subtitle
