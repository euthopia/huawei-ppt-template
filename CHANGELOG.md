# Changelog

Versions follow [semantic versioning](https://semver.org): **MAJOR.MINOR.PATCH**.

- **MAJOR**: a change that breaks existing build scripts or JSON specs (a renamed or removed function, recipe or slot).
- **MINOR**: something new that keeps old scripts working (a recipe, pattern, icon set, check or language rule).
- **PATCH**: fixes and wording (layout, overlap or text-fit fixes, documentation).

The installed version is in the `VERSION` file inside the skill folder.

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
