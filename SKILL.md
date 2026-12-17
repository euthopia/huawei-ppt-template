---
name: huawei-ppt-builder
description: 华为PPT生成器 (Huawei PPT Builder). Build and check editable Huawei and Huawei Cloud PowerPoint (.pptx) decks in English or Chinese from the Huawei template (cover, section dividers, Thank-you page, 60 patterns, logo, footer) - dense business reviews and evidence tables, solution overviews, matrices, hub-and-spoke, roadmaps, world maps, KPIs and native charts, plus 汇报/专项/一页纸 slides. Use for any Huawei-style presentation, for layout, pagination, wording and overlap checks, or to polish (unslop) a Huawei deck.
metadata:
  display_name: Huawei PPT Builder
  display_name_zh: 华为PPT生成器
  version: "1.2.0"
---

# 华为PPT生成器 (Huawei PPT Builder)

This skill makes **editable .pptx** files in Huawei style, in **English or Chinese**. Every slide inherits the masters, theme, footer, page numbers and logo of the library in `assets/library/`: the original cover (mountain above clouds), two section dividers (clouds, AI), the Thank-you page and 60 pattern slides. Content goes in through named slots or through auto-layout **recipes** that measure every text block (with Chinese-aware line breaking), to reduce overflow and collisions.

It builds both:
- **Full decks**: cover → agenda → dividers and content slides → closing.
- **Single slides or short sets** (一页纸, a 专项 page for a review meeting): one or a few dense content slides on `blank`, with no cover or closing unless asked.

## Default for substantive slides

Prefer a dense business review unless the user requests a different style. Read [the review workflow](references/dense-review.md) before planning. Start with a finding, compare evidence on a common basis and close with the implication or decision. Use only supplied or verified details. Combine related fragments, remove repeated prose and keep the body at 10.5 pt where possible. Preserve diagrams and charts when they explain relationships better.

For comparable records use **Deck.review** or the JSON review pattern in [the English and Chinese example](examples/review.json). It builds native editable tables, measures rows and repeats headings on continuation pages. Run the saved-file audit on every deck, including existing decks. Do not promise collision-free output from code alone.

## Files

| Path | What it is |
|---|---|
| `assets/library/library.pptx` | The default library: Huawei masters, layouts, theme, footer, logo, cover, dividers, Thank-you page and 60 pattern slides (neutral placeholder text) |
| `assets/library/patterns.json`, `pattern_schema.json`, `patterns.md` | Pattern ids, what each looks like and when to use it; named text slots with character limits |
| `assets/library/thumbs/patterns-1..6.jpg` | Contact sheets of all 60 patterns, labeled with their ids. Look before choosing. |
| `assets/library/icons/` | Huawei icon set (`hw:` prefix): industry icons, product images, logos, flags; `catalog-1.jpg`, `catalog-2.jpg` |
| `assets/icons/` | 172 Lucide line icons in gray and `-red`, 75 round flags; `catalog-icons.jpg`, `catalog-flags.jpg` |
| `assets/template.pptx` | A neutral template (gray art, no logo) for non-Huawei decks: `Deck(library="<skill>/assets")` |
| `assets/world_map.png` | Dot map drawn from Natural Earth (public domain) |
| `references/content-guide.md` | Storyline, titles in English and Chinese, content → recipe mapping, density, fact check, QA |
| `references/design-system.md` | Grid, colors, type scale, fonts, components |
| `references/patterns.md`, `references/slots.md` | How to use patterns and other libraries; every slot and limit |
| `references/unslop.md` | The unslop method for slides: direction, region plan, nine passes, checklist |
| `scripts/hwppt.py` | Engine: decks, patterns, slots, recipes, layout check, fonts, logo |
| `scripts/build.py` | Build a deck from a JSON spec |
| `scripts/import_library.py` | Build a **private** library from a template you are allowed to use |
| `scripts/inspect_pattern.py` | List patterns, or one pattern's named slots |
| `scripts/render.py` | Render to JPG plus a contact sheet (needs LibreOffice and poppler) |
| `scripts/review.py` | `Deck.review(...)`: measured, editable evidence tables that continue on extra pages with the header repeated |
| `scripts/setup_check.py` | Checks and installs what the skill needs (Python packages; `--render` for LibreOffice and poppler) |
| `scripts/audit.py` | Saved-file audit: text fit in shapes and table cells, bounds, footer zone, overlaps, spacing (voids in cards, early-ending slides, empty bands), content depth (thin slides and cards, repeated lines), wording, plus the unslop check (`--strict`, `--json`) |
| `scripts/powerpoint_qa.py` | Optional: render and check text bounds in desktop PowerPoint (Windows + pywin32), read-only |
| `scripts/unslop_check.py` | Checker: hype (EN + 中文), punctuation, emoji, placeholder data, unsourced claims, red overuse, off-scale type, empty containers |
| `scripts/test_review.py` | Tests for the review tables (`python scripts/test_review.py`) |
| `references/dense-review.md` | The dense business-review workflow: arrangement by material, build, review the saved deck |
| `examples/demo_aster_cloud.py` | A complete English deck (16 slides, fictional company) |
| `examples/demo_chinese.py` | A short Chinese set: solution-overview 专项 slide and matrix slide |
| `examples/review.json` | A review table in English and Chinese, built with `build.py` |

Requirements: Python 3.9+, `pip install python-pptx lxml pillow`. LibreOffice + poppler only for `render.py`.

## Workflow

0. **Set up once per machine:** `python scripts/setup_check.py`. It installs python-pptx, lxml and Pillow if missing (the engine also does this on first import) and says how to get LibreOffice and poppler for previews (`--render` installs them). Without a renderer, rely on `d.check()` and `audit.py --strict`.
1. **Settle the format and language.** Full deck or single slides; English, Chinese or both. Write slide text in the language of the request.
2. **Write the direction** (`references/unslop.md` §1): product, audience, character, moments, signature.
3. **Check the facts before writing them** (`references/content-guide.md`, "Fact check"). Look up anything about the current state (availability, prices, policies, customer names). Record the source of every figure with `s.source(...)`: it goes into the speaker notes, not onto the slide.
4. **Plan the story.** Deck: cover → agenda → for each part a divider and content slides → closing. One message per slide. Titles are claims with no final period, at most 2 lines: `Topic: What It Means` in English, `专项名：结论` in Chinese (use `prefix=` for the red bold lead-in).
5. **Start with the dense review workflow above**, then choose a recipe for each slide from the mapping table in the content guide. Plan dense slides region by region before building.
6. **Build** with `python scripts/build.py spec.json out.pptx` or in Python (below). Keep text compact: 10.5 pt body, 9 pt small; don't inflate fonts to fill space.
7. **Fix every warning** from `d.check()` / `build.py`: overflow, overlaps, titles over 2 lines, shapes outside the safe area, leftover sample text, spacing and content depth (see **Spacing** and **Content depth** below).
8. **Unslop.** `python scripts/audit.py out.pptx --strict` (build.py runs it). Fix errors and warnings; read the notes. Template test: if another company's name would fit the slide, rewrite it.
9. **Visual QA:** Prefer `python scripts/powerpoint_qa.py out.pptx preview` on Windows with PowerPoint and pywin32. Otherwise use `python scripts/render.py out.pptx` and look at every slide. Fix and render again.

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from hwppt import Deck, GRID
d = Deck()                                    # Arial + 微软雅黑; Deck(font="Huawei Sans") if installed
# The Huawei default is "Huawei Confidential". Use d.set_footer("Internal use only") to override it.

s = d.add("cover"); s.set("title", "Deck Title: The Main Message"); s.subtitle("Audience · Date")
d.blank("Agenda").agenda(["Why change", "The platform", "Roll-out"])
d.add("divider").title("Why Change")

s = d.blank("Three Pressures Must Be Solved Together")
y = s.cards([{"icon": "hw:i034", "heading": "Global", "bullets": ["...", "..."]}, ...])
s.kpis([{"value": "35%", "label": "lower run cost"}, ...], y=y + 0.2)
s.source("Source: ...")                       # kept in the speaker notes, not shown on the slide

s = d.blank("沿着三条路径突破，探索算力高价值场景", prefix="智算专项")
s.matrix(rows_=["场景", "目标客户", {"label": "突破路径", "numbered": True}, "竞争力"],
         columns_=[{"title": "场景一：智能体", "tag": "AI 工厂", "step": "AI 应用落地",
                    "cells": [["...", "..."], {"lead": "客户甲", "body": "延伸：..."}, ["...", "..."], ["..."]]}, ...],
         base="AI 全栈底座：...")
d.add("closing")                              # the Thank-you page is fixed: nothing to fill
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

**Evidence tables:** `d.review(title, headers, rows, summary="", decision="", source="", widths=None, notes="")` on the deck (not a slide) returns one or more slides; see `references/dense-review.md`.

**General:** `cards`, `kpis`, `process`, `timeline`, `compare`, `features`, `layers`, `table` (next block starts at `s.last_bottom`), `chart` (native, editable), `key_message`, `source`, `section_tabs`.

**Building blocks:** `panel`, `panel_end`, `titled_box`, `flow`, `capability`, `tiles`, `platform`, `banner`, `highlights`, `tag`, `card`, `band`, `pill`, `icon`, `heading`, `stat`, `bullets` (also `numbered=True`), `fit_text`, `text`, `line`, `arrow`, `image`.

Grid helpers: `columns(n, x, w)`, `rows(n, y, h)`. The content area runs from x 0.80 to 12.53 and from y 1.45 to 6.70.

## Patterns: fill by slot name

Look at `assets/library/thumbs/patterns-*.jpg` and read `assets/library/patterns.md` to pick a pattern when your content has the same shape; otherwise draw on `blank` with recipes. Ids include `cover`, `divider` (clouds), `divider-tech` (AI), `contents-3col`, `blank`, `company-hero-stats`, `world-map-regions`, `closing` and 52 more.

- `python scripts/inspect_pattern.py <id>` (or `references/slots.md`) lists the slots (`title`, `heading_1`, `kpi_2` …) with **character limits**, plus **units** to delete in one call. Chinese characters count one each.
- `s.set("kpi_1", ["[[213,000]]", "employees"])`: a list fills one paragraph per item. Markup: `**bold**`, `[[red]]`, `[[**red bold**]]`.
- `s.delete("unit_3")` removes surplus items; `s.clear_untouched()` blanks any slot you did not set; never leave placeholder text.
- `s.title("…", prefix="…")`, `s.subtitle("…")` (the cover subtitle holds about 47 characters).
- `s.replace_picture(<id>, "logo.png")` fills LOGO placeholders and photos (`inspect_pattern.py <id> --shapes`).
- The `closing` page ("Thank you.", mission line, copyright, logo) is part of the master: just `d.add("closing")`.

Other libraries: `Deck(library="<skill>/assets")` uses the neutral template. `scripts/import_library.py` turns another template into a library (`Deck(library=...)`, `HWPPT_LIBRARY`, or put it at `assets/private_library/` to make it the default). `d.add_external(path, n)` clones a slide from another deck built on the same template. See `references/patterns.md`.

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

- One type scale: 8 section tabs · 8 source · 9 small · 10.5 body · 12–13 heading · 15 column title · 18 · 22–28 figures · 24 title · 32 cover · 48 dividers. `compact` is the default; `set_density("comfortable")` for keynote-style decks.
- Latin text is **Arial** by default (when installed). `Deck(font="Huawei Sans")` or `HW_FONT="Huawei Sans"` switches it, if that font is installed on every presenting PC. Chinese uses **微软雅黑**.
- An unknown icon name no longer stops the build: the closest real icon is used and `d.check()` reports the substitution (`nearest_icons("folder-git-2")` lists candidates; `HWPPT_STRICT_ICONS=1` makes unknown names an error). Icons: Huawei icons with an `hw:` prefix by id or name (`"hw:i034"`, `"hw:ascend-910c-chip"`, `"hw:flag-china"`; browse `assets/library/icons/catalog-1.jpg`, `catalog-2.jpg`), or Lucide line icons and flags by name (`"cloud"`, `"shield-check-red"`, `"flag-malaysia"`; `assets/icons/catalog-icons.jpg`, `catalog-flags.jpg`). Pass them to `icon()` or as `"icon"` in a recipe item.

## Spacing: compact, no voids

A slide reads as finished when its blocks hug their content and the body runs down to the footer. The recipes size every card and panel to its content, and `d.check()` and `audit.py` report three spacing problems:

| Warning | Means | Fix it by |
|---|---|---|
| `void` | A card or panel has a large empty stretch inside it: text at the top, tiles at the bottom, nothing between; rows drifting apart; a tall box with little in it | Give the card substance (2-3 bullets on what it does, a KPI, a tile row), move material into it from a duplicate block, or let it shrink. For a side `panel()` with `features()` in it, end it under the content: `s.panel_end(s.features(...))` |
| `fill` | The body stops well above the footer, so the bottom of the slide is empty | Add a block that carries the message: a `key_message(...)` at `y = last_bottom + 0.3`, a comparison, a gate or criteria row, more detail per step. Or merge the slide with a neighbour |
| `space` | An empty band between two blocks, often a block pinned at a fixed `y` | Place each block at the bottom y the previous recipe returned (+0.25 to 0.35 in), not at a fixed position |

Never fix spacing by stretching boxes, enlarging fonts beyond the scale, or adding decoration. Cover, divider, agenda and closing pages are open by design and are not checked. Thresholds are in `SPACE` in `scripts/hwppt.py`.

## Content depth: research, don't pad

Every content slide should show something the audience did not know. `d.check()` and `audit.py` flag:

| Warning | Means |
|---|---|
| `thin` | The slide carries under ~70 words and no chart, table or big picture, or a card says only its own title |
| `repeat` | The same line appears twice on one slide (for example scenario boxes that repeat the cards below them) |

When a slide is thin, **research before writing more**, with the search and knowledge tools you have (web search, product documentation, the user's files and earlier messages):

1. Restate the slide's message (its title) and where it sits in the story: what the previous slide established and what the next slide needs.
2. Look for verified details that prove or explain that message: capabilities from official docs, release notes, published customer cases and figures, standards, prices with dates. Prefer the vendor's own pages and dated sources.
3. Add only what moves the story forward at this point: a bullet that explains what a card does, a proof point under a claim, a comparison or a gate row. Keep the house density (10.5 pt body).
4. Record every source with `s.source(...)` (speaker notes). If nothing verified is found, say so to the user, and shorten or merge the slide; never invent figures, customers or claims.

## Options and limits

- Charts inside patterns keep their sample data; put real data in `chart()` on `blank`.
- Recipes warn rather than squeeze or stretch. If you see "does not fit" or a spacing warning, change the content or the recipe, not the font size.
- Customer and partner logos go in only with permission.
