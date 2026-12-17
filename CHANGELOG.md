# Changelog

Versions follow [semantic versioning](https://semver.org): **MAJOR.MINOR.PATCH**.

- **MAJOR**: a change that breaks existing build scripts or JSON specs (a renamed or removed function, recipe or slot).
- **MINOR**: something new that keeps old scripts working (a recipe, pattern, icon set, check or language rule).
- **PATCH**: fixes and wording (layout, overlap or text-fit fixes, documentation).

The installed version is in the `VERSION` file inside the skill folder.

## 1.2.0 - 2026-12-17

Spacing awareness: slides come out compact, and the checks catch the voids they used to miss.

- New spacing checker, shared by `d.check()` and `scripts/audit.py`:
  - `void`: a card or panel with a large empty stretch inside it (text at the top, tiles at the bottom and nothing between; rows drifting apart; a tall box with little in it).
  - `fill`: the body stops well above the footer, leaving the bottom of the slide empty.
  - `space`: an empty horizontal band between two blocks.
  Text is measured where it actually sits (anchor, wrapping, the type-scale size it is saved at), so the build check and the saved-file audit agree. Cover, divider, agenda and closing pages are skipped, and so are staircase bars. Thresholds are in `SPACE` in `scripts/hwppt.py`.
- Recipes hug their content instead of stretching to fill:
  - `solution_overview`: capability columns are as tall as their content; the left and right halves end on one line, with extra height going into the gaps between blocks first; tile blocks are balanced to the same height in every column.
  - `highlights`: rows stay close; the panel ends under its last row (`fit=True` by default) and returns its bottom.
  - `strategy_house`: pillars are as tall as their content, with the foundation right under them.
  - `features`: rows loosen by at most a little instead of spreading over the whole height.
- New `s.panel_end(bottom)`: ends the last `panel()` under its content, for example `s.panel_end(s.features(...))`.
- SKILL.md has a Spacing section: what each warning means and how to fix it without stretching boxes or inflating fonts.
- Both example decks updated so they pass the new checks.
- New content-depth checker in `d.check()` and `audit.py`: `thin` (a content slide under ~70 words with no chart, table or big picture, or a card that only says its title) and `repeat` (the same line twice on a slide). SKILL.md tells the agent to research verified facts for the slide's message and place them where the story needs them, with sources in the notes, and never to pad or invent.
- New `scripts/setup_check.py` checks and installs what the skill needs (`--render` installs LibreOffice and poppler). The engine installs missing Python packages itself on first import (`HWPPT_NO_AUTO_INSTALL=1` to turn that off).
- An unknown icon name no longer stops the build: the closest real icon is used and `d.check()` reports the substitution. `nearest_icons(name)` lists candidates; `HWPPT_STRICT_ICONS=1` restores the error.

## 1.1.2 - 2026-12-17

- The Chinese name is now **华为PPT生成器** (it was 华为风格PPT生成器).

## 1.1.1 - 2026-12-17

- The skill has a Chinese name, **华为风格PPT生成器**, for skill pages that need one. It is in the title of `SKILL.md`, at the start of the description, and in `metadata.display_name_zh`.

## 1.1.0 - 2026-12-17

- The skill is renamed **huawei-ppt-builder** (it was huawei-ppt-template), because some skill pages already have another skill with the old name. The GitHub repository keeps its address.
- `SKILL.md` now sits at the top level of the zip and the `.skill` file, so skill uploaders that look for it there (for example "未找到 SKILL.md") accept the package.
- To install by hand, unzip into a folder named `huawei-ppt-builder`. If you installed 1.0.0, rename its `huawei-ppt-template` folder to `huawei-ppt-builder` (or delete it) so the agent does not load both.
- The release workflow checks that `SKILL.md` is at the top level of both packages.

## 1.0.0 - 2026-12-17

First release.

- Huawei library: cover, section dividers, Thank-you page, 60 patterns, 171 Huawei icons, 172 line icons, 75 round flags, world map
- 20+ auto-layout recipes: solution overview, matrix, hub and spoke, staircase, strategy house, world map, timeline, KPIs, native charts
- `Deck.review`: measured, editable evidence tables with a summary and a decision, continued on extra pages with the header repeated
- Saved-file audit (text fit, table cells, overlaps, footer zone, wording) plus the unslop check; optional desktop PowerPoint check on Windows
- Sources go to the speaker notes, not onto slides
- English and Chinese typesetting rules (微软雅黑, no lone characters, red title lead-ins)
- Downloads: a zip for any AI assistant, a `.skill` package for the Claude app, and `SKILL.md` alone
