"""Unslop checker for any .pptx: flags AI-slop in copy, type, color, layout and data.

    python scripts/unslop_check.py deck.pptx           # readable report
    python scripts/unslop_check.py deck.pptx --json    # findings as JSON

Adapted for slides from unslop by Damir Sokolovsky (@heydamir), CC BY 4.0.
See references/unslop.md for the passes behind each check. Severity:
  error  - fix before delivering (hype, exclamation, emoji, placeholder data, overflowing red)
  warn   - usually slop; fix unless there is a reason (unsourced claims, too many sizes, repeated layouts)
  note   - worth a look (loose slide, empty band, mostly empty box, long slide, italic,
           half-width punctuation in Chinese, stacked 套话)

Works on English and Chinese text: Chinese hype words, 。/！ punctuation and Chinese claims
(第一、首个、唯一、最大、N倍) are checked as well.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu
from pptx.oxml.ns import qn

E = 914400
HYPE = [
    r"unlock(?:s|ing)?", r"empower(?:s|ing|ment)?", r"revolutioni[sz](?:e|es|ing)", r"revolutionary", r"seamless(?:ly)?",
    r"supercharg(?:e|es|ing)", r"game[- ]chang(?:er|ing)", r"next[- ]gen(?:eration)?", r"cutting[- ]edge", r"world[- ]class",
    r"best[- ]in[- ]class", r"magic(?:al)?", r"unleash(?:es|ing)?", r"skyrocket", r"turbocharg\w*", r"effortless(?:ly)?",
    r"limitless", r"paradigm shift", r"synerg(?:y|ies|istic)", r"harness(?:es|ing)? the power", r"elevate(?:s)? your",
    r"in today's (?:fast[- ]paced|digital)", r"delve", r"tapestry", r"unparalleled", r"state[- ]of[- ]the[- ]art",
]
HYPE_CN = ["颠覆", "革命性", "极致", "无缝", "赋能千行百业", "引领未来", "开启新篇章", "一站式解决所有",
           "重新定义", "史无前例", "前所未有", "遥遥领先", "全方位赋能", "全面赋能", "强势来袭", "震撼"]
FILLER_CN = ["赋能", "抓手", "打通", "闭环", "底层逻辑", "顶层设计", "组合拳"]  # fine once; a note when stacked
CJK = re.compile(r"[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]")
# half-width punctuation inside Chinese text (，：；（）？ are the Chinese forms)
HALF_IN_CN = re.compile(r"[\u4e00-\u9fff][,;?]|[\u4e00-\u9fff]:(?!\d)|[,;:?][\u4e00-\u9fff]|\([\u4e00-\u9fff]")
CLAIM = [r"\bno\.?\s?1\b", r"\b(?:world|industry|market|china)'?s first\b", r"\bthe first\b(?! line| step| time)",
         r"\b(?:market|industry|global) lead(?:er|ing)\b", r"\bleading provider\b", r"\bbest\b", r"\b\d+(?:\.\d+)?x\b",
         r"\bthe only\b", r"\bfastest\b", r"\blargest\b", r"第一(?![道步阶期批个次轮年季天周梯线时部章条项])", r"领先", r"首个", r"首家", r"唯一",
         r"最大", r"最快", r"最强", r"业界最", r"\d+(?:\.\d+)?\s?倍"]
PLACEHOLDER = [r"\bX{2,}\b", r"\[[^\]]{0,12}\]", r"\bTBD\b", r"\blorem\b", r"\bipsum\b", r"(?<![\d.,])0{2,}(?:[.,]0+)?%?(?![\d])",
               r"\b123,?456\b", r"\bsample\b.*\btext\b", r"Slide Title:", r"Click to (?:add|edit)"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]")
RED = {"C7000B", "C00000", "E9002F", "FF0000", "CC0000"}
FOOT = {"Huawei Confidential", "Confidential", "Internal use only"}  # plus any footer the library declares (patterns.json meta)
try:  # share the engine's footer set when it is importable
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import hwppt as _hw
    _ENGINE_FOOT = _hw._FOOTERS
except Exception:  # noqa: BLE001
    _ENGINE_FOOT = set()


def walk(shapes):
    for sh in shapes:
        if sh.shape_type == 6:
            yield from walk(sh.shapes)
        else:
            yield sh


def text_frames(sh):
    if sh.has_text_frame:
        yield sh, sh.text_frame
    elif getattr(sh, "has_table", False) and sh.has_table:
        for row in sh.table.rows:
            for c in row.cells:
                yield sh, c.text_frame


def is_title(sh):
    return (sh.top or 0) < 1.0 * E and (sh.width or 0) > 8 * E and sh.has_text_frame and any(
        (r.font.size and r.font.size.pt >= 20) for p in sh.text_frame.paragraphs for r in p.runs)


def run_color(r):
    try:
        if r.font.color and r.font.color.type is not None and r.font.color.rgb is not None:
            return str(r.font.color.rgb)
    except Exception:
        pass
    return None


def layout_signature(slide):
    """Coarse fingerprint: rounded positions of large containers (detects repeated equal-card rows)."""
    boxes = []
    for sh in slide.shapes:
        if sh.width and sh.height and sh.width > 2.5 * E and sh.height > 1.5 * E and (sh.top or 0) > 1.2 * E:
            boxes.append((round(sh.left / E, 0), round(sh.width / E, 0)))
    return tuple(sorted(set(boxes)))


def dead_band(slide, min_gap=1.3):
    """Largest vertical gap (in) inside the content area with nothing in it, or None."""
    spans = []
    for sh in walk(slide.shapes):
        if sh.top is None or not sh.height or not sh.width:
            continue
        t, b = sh.top / E, (sh.top + sh.height) / E
        if b < 1.3 or t > 6.75 or sh.width / E > 12.9:  # title area, footer, full-slide backgrounds
            continue
        spans.append((max(t, 1.3), min(b, 6.75)))
    if not spans:
        return None
    spans.sort()
    best, cur_end = None, spans[0][1]
    for t, b in spans[1:]:
        if t - cur_end >= min_gap and (best is None or t - cur_end > best[1] - best[0]):
            best = (cur_end, t)
        cur_end = max(cur_end, b)
    return best


def empty_containers(slide):
    """Large boxes whose contents stop in the top half, or tall panels that leave a band
    of more than 0.8in empty at the bottom: stretched, mostly empty containers."""
    shapes = [s_ for s_ in walk(slide.shapes) if s_.width and s_.height and s_.top is not None]
    out = []
    for c in shapes:
        if c.has_text_frame and c.text_frame.text.strip():
            continue
        if c.shape_type == 13:
            continue
        x0, y0 = c.left / E, c.top / E
        x1, y1 = x0 + c.width / E, y0 + c.height / E
        if y1 - y0 < 1.2 or x1 - x0 < 1.0 or y0 < 1.0 or y1 > 7.0 or x1 > 13.2:
            continue  # off-slide template art and full-slide backgrounds are not containers
        g = c._element.find(".//" + qn("a:prstGeom"))
        if g is not None and g.get("prst") in ("arc", "ellipse", "line", "straightConnector1", "blockArc"):
            continue  # orbit rings and arcs are drawn larger than what they show
        inner = []
        for o in shapes:
            if o is c:
                continue
            a0, b0 = o.left / E, o.top / E
            a1, b1 = a0 + o.width / E, b0 + o.height / E
            if a0 >= x0 - 0.02 and b0 >= y0 - 0.02 and a1 <= x1 + 0.02 and b1 <= y1 + 0.02 and (b1 - b0) < (y1 - y0) * 0.98:
                inner.append(b1)
        if not inner:
            continue
        filled = (max(inner) - y0) / (y1 - y0)
        dead = y1 - max(inner)
        if filled < 0.55 or (dead > 0.8 and filled < 0.82 and y1 - y0 > 2.5):  # stretched box, or a tall panel with a dead bottom band
            out.append(f"{x1 - x0:.1f}x{y1 - y0:.1f}in, {dead:.1f}in empty at the bottom")
    if not out:
        return []
    return [f"{len(out)} box(es) mostly empty below their content ({', '.join(sorted(set(out)))}); "
            f"fill them or size them to the content"]


def widows(slide):
    """Chinese paragraphs whose last line would hold only 1-2 characters (estimated with the
    skill's font metrics; skipped when hwppt cannot be imported)."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from hwppt import line_split, _is_widow, has_cjk
    except Exception:
        return []
    found = []
    for sh in walk(slide.shapes):
        if not sh.has_text_frame or not sh.width:
            continue
        tf = sh.text_frame
        w = (sh.width - (tf.margin_left or 0) - (tf.margin_right or 0)) / E
        if not tf.word_wrap and tf.word_wrap is not None:
            continue
        for p in tf.paragraphs:
            t = p.text.strip()
            if len(t) < 6 or not has_cjk(t):
                continue
            size = next((r.font.size.pt for r in p.runs if r.font.size), None)
            if not size:
                continue
            pPr = p._p.pPr
            ind = (int(pPr.get("marL", 0)) + int(pPr.get("marR", 0))) / E if pPr is not None else 0
            if _is_widow(line_split(t, max(0.3, w - ind), size)):
                found.append(t[-6:])
    return found


def check(path):
    prs = Presentation(str(path))
    findings = []
    fmt_seen = Counter()
    prev_sig = []

    def add(n, sev, kind, msg):
        findings.append({"slide": n, "severity": sev, "kind": kind, "message": msg})

    for n, slide in enumerate(prs.slides, 1):
        if slide._element.get("show") == "0":
            continue
        sizes = Counter(); runs = 0; red_runs = 0; chars = 0; red_chars = 0; words = 0; has_number = False; has_source = False
        claims = []
        if slide.has_notes_slide:  # a source kept in the speaker notes counts
            for line_ in slide.notes_slide.notes_text_frame.text.splitlines():
                if line_.strip().lower().startswith(("source", "sources", "note", "来源", "数据来源", "说明")):
                    has_source = True
        y_min, y_max = 99, 0
        content = False
        for sh in walk(slide.shapes):
            if sh.top is not None and sh.height and (sh.top / E) > 1.2 and (sh.top + sh.height) / E < 6.95:
                y_min = min(y_min, sh.top / E); y_max = max(y_max, (sh.top + sh.height) / E); content = True
            for owner, tf in text_frames(sh):
                full = tf.text.strip()
                if not full or full in FOOT or full in _ENGINE_FOOT or full.isdigit():
                    continue
                low = full.lower()
                if low.startswith(("source", "sources", "note", "来源", "数据来源")):
                    has_source = True
                    continue
                title = is_title(owner)
                words += len(re.findall(r"[A-Za-z]+", full)) + len(re.findall(r"[一-鿿]", full)) // 2
                for p in tf.paragraphs:
                    pt = p.text.strip()
                    if not pt:
                        continue
                    if "!" in pt or "！" in pt:
                        add(n, "error", "copy", f"exclamation mark: {pt[:60]!r}")
                    if EMOJI.search(pt):
                        add(n, "error", "icons", f"emoji in text: {pt[:60]!r}")
                    for h in HYPE:
                        m = re.search(rf"\b{h}\b", pt, re.I)
                        if m:
                            add(n, "error", "copy", f"hype word '{m.group(0)}': {pt[:60]!r}")
                    for h in HYPE_CN:
                        if h in pt:
                            add(n, "error", "copy", f"空话/hype '{h}': {pt[:40]!r}")
                    fill_hits = [h for h in FILLER_CN if h in pt]
                    if len(fill_hits) >= 2:
                        add(n, "note", "copy", f"套话 stacked ({'、'.join(fill_hits)}); say what it does: {pt[:40]!r}")
                    if CJK.search(pt) and HALF_IN_CN.search(pt):
                        add(n, "note", "copy", f"half-width punctuation in Chinese text; use ，：；（）: {pt[:40]!r}")
                    for ph in PLACEHOLDER:
                        if re.search(ph, pt, re.I):
                            add(n, "error", "data", f"placeholder content: {pt[:60]!r}")
                            break
                    for c in CLAIM:
                        if re.search(c, pt, re.I):
                            claims.append(pt[:60]); break
                    if re.search(r"\d", pt):
                        has_number = True
                        for tok in re.findall(r"\d[\d,.]*\d|\d", pt):
                            fmt_seen["comma" if "," in tok and len(tok) > 4 else "plain4" if re.fullmatch(r"\d{4,}", tok) and not re.fullmatch(r"(19|20)\d\d", tok) else "ok"] += 1
                    short = (not sh.has_table and len(pt) < 42 and pt.count(". ") == 0 and any(r.font.bold for r in p.runs) and len(pt.split())<=6 and not re.search(r"[，。；]",pt[:-1]))
                    if not sh.has_table and (title or short) and ((pt.endswith(".") and not pt.endswith("...")) or pt.endswith("。")):
                        add(n, "warn", "copy", f"period at the end of a title/label: {pt[:60]!r}")
                    caps = [w_ for w_ in re.findall(r"[A-Za-z]{3,}", pt) if w_.isupper()]
                    lower = re.findall(r"[a-z]", pt)
                    # acronyms such as 'ERP · CRM' or 'API' are fine; shouted labels are not
                    if not lower and (len(caps) >= 3 or any(len(w_) >= 7 for w_ in caps)):
                        add(n, "warn", "type", f"all-caps label: {pt[:40]!r}")
                    for r in p.runs:
                        if not r.text.strip():
                            continue
                        runs += 1
                        chars += len(r.text.strip())
                        if r.font.size and r.font.size.pt > 7 and not title:  # the title size is fixed by the master
                            sizes[round(r.font.size.pt * 2) / 2] += 1
                        if (run_color(r) or "").upper() in RED:
                            heading = r.font.bold and r.font.size and r.font.size.pt >= 11
                            red_runs += 1; red_chars += len(r.text.strip()) * (0.5 if heading else 1)
                        if r.font.italic:
                            add(n, "note", "type", f"italic emphasis: {r.text[:40]!r}")
                if title:
                    if re.search(r"\b(?:unlock|empower|revolution|future of|journey|transform(?:ing)? the way)\b", full, re.I):
                        add(n, "error", "copy", f"generic title: {full[:60]!r}")
                    if full.endswith(".") or full.endswith("。"):
                        add(n, "warn", "copy", f"title ends with a period: {full[:60]!r}")
        share = red_chars / chars if chars else 0
        if chars >= 120 and share > 0.35:
            add(n, "error", "color", f"red is {share:.0%} of the text; keep red for headings and key figures (~25% max)")
        elif chars >= 120 and share > 0.27:
            add(n, "warn", "color", f"red is {share:.0%} of the text; trim red to what the audience must remember")
        off = [s_ for s_ in sizes if s_ not in (6, 8, 9, 10.5, 12, 13, 15, 18, 22, 24, 28, 32, 40, 48)]
        if len(sizes) > 6:
            add(n, "warn", "type", f"{len(sizes)} font sizes on one slide ({', '.join(f'{s_:g}' for s_ in sorted(sizes))}); keep to 4-6")
        if off and n > 1:
            add(n, "note", "type", f"sizes off the type scale: {', '.join(f'{s_:g}' for s_ in sorted(off))}")
        if claims and not has_source:
            add(n, "warn", "copy", f"superlative/claim without a source (add source() to the notes): {claims[0]!r}")
        if has_number and not has_source and n > 1 and runs > 10:
            add(n, "note", "data", "figures on the slide but no source (add source() to the notes)")
        band = dead_band(slide)
        if band and n > 1 and runs > 3:
            add(n, "note", "layout", f"empty band of {band[1] - band[0]:.1f}in between y={band[0]:.1f} and y={band[1]:.1f}; "
                                     f"move the lower block up, add content, or let the upper block use the space")
        if content and y_max - y_min < 2.6 and runs > 3 and n > 1:
            add(n, "note", "layout", f"loose slide: content spans only {y_max - y_min:.1f}in of ~5.2in; add substance or merge")
        if words > 190:
            add(n, "note", "copy", f"{words} words: fine for a one-page summary slide, heavy for a deck slide (split it or move detail to notes)")
        for msg in empty_containers(slide):
            add(n, "note", "layout", msg)
        sig = layout_signature(slide)
        if sig and len(sig) >= 3:
            prev_sig.append((n, sig))
    # repeated layouts: the same equal-card row three slides in a row
    for i in range(len(prev_sig) - 2):
        (a, s1), (b, s2), (c, s3) = prev_sig[i:i + 3]
        if s1 == s2 == s3 and b == a + 1 and c == b + 1:
            findings.append({"slide": a, "severity": "warn", "kind": "layout",
                             "message": f"slides {a}-{c} share the same card layout; vary the rhythm"})
    if fmt_seen["comma"] and fmt_seen["plain4"]:
        findings.append({"slide": 0, "severity": "warn", "kind": "data",
                         "message": "numbers mix '1,200' and '1200' formats; use one format across the deck"})
    return findings


def report(findings):
    if not findings:
        return "unslop: no findings. The deck passes."
    order = {"error": 0, "warn": 1, "note": 2}
    out = []
    c = Counter(f["severity"] for f in findings)
    out.append(f"unslop: {c['error']} error(s), {c['warn']} warning(s), {c['note']} note(s)")
    for f in sorted(findings, key=lambda f: (order[f["severity"]], f["slide"])):
        out.append(f"  [{f['severity']:5}] slide {f['slide']:>2} {f['kind']:<7} {f['message']}")
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    fs = check(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(fs, ensure_ascii=False, indent=1))
    else:
        print(report(fs))
    sys.exit(1 if any(f["severity"] == "error" for f in fs) else 0)
