---
name: huawei-ppt-template
description: Build editable Huawei-style PowerPoint (.pptx) decks or single dense slides in English or Chinese - red accent, gray cards, compact one-message slides - with auto-layout recipes (solution overview, matrix, hub-and-spoke, staircase, world map, timeline, KPIs ...), 170 line icons, 75 flags and a built-in check against AI-looking design and copy. Use for Huawei-style or Chinese corporate presentations, 汇报/专项/一页纸 slides, or to polish (unslop) such a deck. Independent project, not affiliated with Huawei.
---

# Huawei-style PPT template

This skill makes **editable .pptx** files in a Huawei-inspired corporate style, in **English or Chinese**. Every slide inherits the masters, theme and footer of a pattern library. Content goes in through auto-layout **recipes** that measure every text block (with Chinese-aware line breaking), so nothing overflows or collides.

> Independent personal project. Not affiliated with, endorsed by or sponsored by Huawei Technologies Co., Ltd. "Huawei" is a trademark of its owner and is used only to describe the visual style. The bundled template, artwork, icons and map are original or open-licensed; no Huawei logo, photo or slide is included.

It builds both:
- **Full decks**: cover → agenda → dividers and content slides → closing.
- **Single slides or short sets** (一页纸, a 专项 page for a review meeting): one or a few dense content slides on `blank`, with no cover or closing unless asked.

## Files

| Path | What it is |
|---|---|
| `assets/template.pptx` | The bundled library: original masters, theme, cover and divider art, 5 patterns (`cover`, `divider`, `divider-tech`, `blank`, `closing`) |
| `assets/patterns.json`, `assets/pattern_schema.json` | Pattern ids and descriptions; named text slots with character limits |
| `assets/thumbs/patterns.jpg` | The five patterns at a glance |
| `assets/icons/` | `icons.zip` (172 Lucide line icons in gray and `-red`, 75 round flags), `icons.json`, `catalog-icons.jpg`, `catalog-flags.jpg` |
| `assets/world_map.png` | Dot map drawn from Natural Earth (public domain) |
| `references/content-guide.md` | Storyline, titles in English and Chinese, content → recipe mapping, density, fact check, QA |
| `references/design-system.md` | Grid, colors, type scale, fonts, components |
| `references/patterns.md`, `references/slots.md` | Patterns and private libraries; every slot and limit |
| `references/unslop.md` | The unslop method for slides: direction, region plan, nine passes, checklist |
| `scripts/hwppt.py` | Engine: decks, patterns, slots, recipes, layout check, fonts, logo |
| `scripts/build.py` | Build a deck from a JSON spec |
| `scripts/import_library.py` | Build a **private** library from a template you are allowed to use |
| `scripts/inspect_pattern.py` | List patterns, or one pattern's named slots |
| `scripts/render.py` | Render to JPG plus a contact sheet (needs LibreOffice and poppler) |
| `scripts/unslop_check.py` | Checker: hype (EN + 中文), punctuation, emoji, placeholder data, unsourced claims, red overuse, off-scale type, empty containers |
| `examples/demo_aster_cloud.py` | A complete English deck (16 slides, fictional company) |
| `examples/demo_chinese.py` | A short Chinese set: solution-overview 专项 slide and matrix slide |

Requirements: Python 3.9+, `pip install python-pptx lxml pillow`. LibreOffice + poppler only for `render.py`.

## Workflow

1. **Settle the format and language.** Full deck or single slides; English, Chinese or both. Write slide text in the language of the request.
2. **Write the direction** (`references/unslop.md` §1): product, audience, character, moments, signature.
3. **Check the facts before writing them** (`references/content-guide.md`, "Fact check"). Look up anything about the current state (availability, prices, policies, customer names). Keep a source line on each slide that shows figures.
4. **Plan the story.** Deck: cover → agenda → for each part a divider and content slides → closing. One message per slide. Titles are claims with no final period, at most 2 lines: `Topic: What It Means` in English, `专项名：结论` in Chinese (use `prefix=` for the red bold lead-in).
5. **Choose a recipe for each slide** from the mapping table in the content guide. Plan dense slides region by region before building.
6. **Build** with `python scripts/build.py spec.json out.pptx` or in Python (below). Keep text compact: 10.5 pt body, 9 pt small; don't inflate fonts to fill space.
7. **Fix every warning** from `d.check()` / `build.py`: overflow, overlaps, titles over 2 lines, shapes outside the safe area, leftover sample text, mostly empty containers.
8. **Unslop.** `python scripts/unslop_check.py out.pptx` (build.py runs it). Fix errors and warnings; read the notes. Template test: if another company's name would fit the slide, rewrite it.
9. **Visual QA:** `python scripts/render.py out.pptx` and look at every slide. Fix and render again.

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from hwppt import Deck, GRID
d = Deck()                                    # Arial + 微软雅黑; Deck(font="Huawei Sans") if installed
d.set_footer("Internal use only")             # optional; default label is "Confidential"
d.set_logo("my_logo.png")                     # optional; only a logo you have the right to use

s = d.add("cover"); s.set("title", "Deck Title: The Main Message"); s.subtitle("Audience · Date")
d.blank("Agenda").agenda(["Why change", "The platform", "Roll-out"])
d.add("divider").title("Why Change")

s = d.blank("Three Pressures Must Be Solved Together")
y = s.cards([{"icon": "banknote", "heading": "Cost", "bullets": ["...", "..."]}, ...])
s.kpis([{"value": "35%", "label": "lower run cost"}, ...], y=y + 0.2)
s.source("Source: ...")

s = d.blank("沿着三条路径突破，探索算力高价值场景", prefix="智算专项")
s.matrix(rows_=["场景", "目标客户", {"label": "突破路径", "numbered": True}, "竞争力"],
         columns_=[{"title": "场景一：智能体", "tag": "AI 工厂", "step": "AI 应用落地",
                    "cells": [["...", "..."], {"lead": "客户甲", "body": "延伸：..."}, ["...", "..."], ["..."]]}, ...],
         base="AI 全栈底座：...")
d.add("closing").subtitle("Next step: ...")
for w in d.check(): print(w)
d.save("out.pptx")
```

## Recipes (call on `blank`; all return their bottom y)

**Signature visuals:**

| Recipe | Makes |
|---|---|
| `solution_overview(scenarios, banner, flow, capabilities, base, highlights)` | The standard solution slide: scenario boxes, a ">>" stage header, red-outlined capability columns with tool tiles, a foundation band and a 2×2 competitiveness panel |
| `matrix(columns_, rows_, base)` | Rows × columns comparison with row-label pills, one red-outlined card per column, optional tags and ">>" step pills |
| `hub_spoke(center, items)` | A central hub with 3–10 satellites |
| `semicircle(center, items)` | A platform with 3–9 nodes on an arc: industries or scenarios |
| `arc_columns(vision, groups, columns)` | A vision arc over audience pills, then N domain columns |
| `staircase(steps, goal)` | Rising maturity levels toward a red goal |
| `strategy_house(roof, pillars, foundations)` | Mission roof, pillars, foundation bands |
| `world_map(regions, kpis)` | Map pins with callouts; regions by name (`REGIONS`: countries and regions) or `{"lon", "lat"}` |
| `agenda(items, active=None)` | Numbered agenda list; `active=n` dims the other parts |

**General:** `cards`, `kpis`, `process`, `timeline`, `compare`, `features`, `layers`, `table` (next block starts at `s.last_bottom`), `chart` (native, editable), `key_message`, `source`, `section_tabs`.

**Building blocks:** `panel`, `titled_box`, `flow`, `capability`, `tiles`, `platform`, `banner`, `highlights`, `tag`, `card`, `band`, `pill`, `icon`, `heading`, `stat`, `bullets` (also `numbered=True`), `fit_text`, `text`, `line`, `arrow`, `image`.

Grid helpers: `columns(n, x, w)`, `rows(n, y, h)`. The content area runs from x 0.80 to 12.53 and from y 1.45 to 6.70.

## Patterns and private libraries

The bundled library has five structural patterns; recipes draw the content. Fill a pattern by slot name: `python scripts/inspect_pattern.py <id>` lists slots (`title`, `subtitle_1` …) with character limits. `s.title(text, prefix=None)`, `s.subtitle(text)`, `s.set(slot, value)`, `s.delete(...)`.

To use **your own company template** (one you have the right to use), build a private library and keep it out of any public repository:

```bash
python scripts/import_library.py our_template.pptx --out ~/.hwppt/our_lib \
    --cover 1 --divider 2 --blank 5 --closing 30 --slides 6-14
export HWPPT_LIBRARY=~/.hwppt/our_lib      # or Deck(library="~/.hwppt/our_lib")
```

The same recipes then draw on your masters, logo, footer and photography, and the extra slides become patterns (`slide-6` …). `d.add_external(path, n)` clones any slide of another deck you may use. See `references/patterns.md`.

## Language

- **Chinese text** uses 微软雅黑 automatically. Body text may break between any two characters; **labels** (tiles, pills, column titles) break only at spaces. Put a space where a label may break.
- **Chinese–Latin spacing:** on save, spaces between Chinese and Latin words or numbers in running text are removed (PowerPoint adds its own East Asian–Latin spacing). `Deck(cjk_space="keep")` turns this off.
- **No lone characters (孤字):** a paragraph that would end with a 1–2 character line gets a small right indent.
- **Punctuation:** full-width `，：；（）` inside Chinese, half-width in English. No final `。` or `.` on titles, headings and labels.
- **Keyword lead-ins:** `成本不可控：…` or `Cost: …` in scenario boxes gets a red bold keyword.
- **Recipe defaults follow the language** (`核心竞争力` / `Key competitiveness`).

## Unslop

When asked to unslop, de-AI or polish a deck, follow `references/unslop.md`: run the checker and render, decide the size of the change, write the direction, fix in nine passes, re-check. The method is adapted from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0. Keep this credit.

## Density, fonts, icons

- One type scale: 6 section tabs · 8 source · 9 small · 10.5 body · 12–13 heading · 15 column title · 18 · 22–28 figures · 24 title · 32 cover · 48 dividers. `compact` is the default; `set_density("comfortable")` for keynote-style decks.
- Latin text is **Arial** by default (installed everywhere). `Deck(font="Huawei Sans")` or `HW_FONT="Huawei Sans"` switches it, if that font is installed on every presenting PC. Chinese uses **微软雅黑**.
- Icons: open `assets/icons/catalog-icons.jpg` / `catalog-flags.jpg`; pass a name (`"cloud"`, `"shield-check-red"`, `"flag-malaysia"`) to `icon()` or as `"icon"` in a recipe item.

## Options and limits

- Charts inside patterns keep their sample data; put real data in `chart()` on `blank`.
- Recipes warn rather than squeeze. If you see "does not fit" or "mostly empty", change the content or the recipe, not the font size.
- Never put third-party logos, photos or slides you have no right to use into a deck or a library.
