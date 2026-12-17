# Huawei PPT Builder (华为PPT生成器)

**English** · [中文](README.zh-CN.md)

**An AI agent skill that builds editable Huawei-style PowerPoint decks in English or Chinese.** Use it for product briefings, solution overviews, 汇报 and 专项 pages, one-page summaries and customer proposals.

![Template frames: cover, section divider, content page and Thank-you page](docs/template-preview.jpg)

## What it does

- **Native, editable .pptx.** Real text boxes, shapes and charts on the Huawei masters, with the original cover, section dividers, footer, page numbers, logo and Thank-you page.
- **Dense review tables.** `d.review(...)` turns rows of evidence into native, editable tables with a summary line and a decision band. Row heights are measured, and long tables continue on extra pages with the header repeated.
- **60 patterns and 20+ auto-layout recipes.** Solution overview, rows × columns matrix, hub and spoke, semicircle, strategy house, staircase, world map, timeline, process, KPIs, cards, tables and native charts. Every text block is measured, so nothing overflows or collides.
- **English and Chinese.** 微软雅黑 for Chinese, labels that never split a Chinese word, no lone characters (孤字), red bold title lead-ins (`专项名：结论`), full-width punctuation.
- **Quality checks.** A saved-file audit (text fit in shapes and table cells, overlaps, footer zone, bounds, wording, and **spacing**: empty stretches inside cards and panels, slides that stop well above the footer, empty bands between blocks; and **content depth**: thin slides and cards, repeated lines, with a research-first fix) and an **unslop** check against AI-looking design and copy: hype words, emoji, placeholder numbers, unsourced claims, too much red, off-scale type.
- **Icons.** 171 Huawei icons (industries, products, chips, flags; use the `hw:` prefix) plus 172 line icons and 75 round flags.
- **Any agent.** One folder with `SKILL.md`, Python scripts and assets. It works in Claude Code, the Claude apps, Codex, CodeArts Agent, Cursor, Copilot, Gemini CLI and others.

## Install

### Download a release (quickest)

Open the [latest release](https://github.com/euthopia/huawei-ppt-template/releases/latest) and download the file for your tool. The number in each name is the version.

| File | Use it for |
|---|---|
| `huawei-ppt-builder-vX.Y.Z.zip` | Any AI assistant (ChatGPT, Gemini, Copilot, Codex, Cursor, Trae, CodeArts Agent, Claude Code). Upload it to a skill or chat page as it is (`SKILL.md` is at the top level of the zip), or make a `huawei-ppt-builder` folder in your tool's skills folder and unzip into it. [START-HERE.md](START-HERE.md) has the steps and a first prompt. |
| `huawei-ppt-builder-vX.Y.Z.skill` | The Claude app. Upload it under **Settings → Capabilities → Skills**. |
| `SKILL.md` | Only the instructions, for a Custom GPT, Gem or Project instruction box. Without the zip there are no templates or scripts, so use the zip when you can. |

Older versions stay on the [releases page](https://github.com/euthopia/huawei-ppt-template/releases). To see which version you have, open the `VERSION` file in the skill folder.

### Or install from source

You need **Python 3.9+** and three packages. One command checks everything and installs what is missing (the engine also installs the packages itself on first use):

```bash
python scripts/setup_check.py            # or: pip install python-pptx lxml pillow
python scripts/setup_check.py --render   # optional: LibreOffice + poppler for slide previews
```

LibreOffice and poppler are optional. With them, the agent can render slide previews and check them. Without them, the build check and `audit.py` still catch overflow, overlaps, spacing and thin content.

| Tool | Install |
|---|---|
| **Claude Code** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.claude/skills/huawei-ppt-builder` |
| **Claude app** (desktop / claude.ai) | Download `huawei-ppt-builder-vX.Y.Z.skill` from the [latest release](https://github.com/euthopia/huawei-ppt-template/releases/latest), or run `python tools/package_skill.py --claude` and use the file in `dist/`. Upload it under **Settings → Capabilities → Skills**. (The app accepts at most 200 files and no .zip inside, so this packs the icons into sprite images.) |
| **Codex** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.agents/skills/huawei-ppt-builder`, restart Codex, then type `$huawei-ppt-builder` |
| **CodeArts Agent** | `git clone https://github.com/euthopia/huawei-ppt-template ~/.codeartsdoer/skills/huawei-ppt-builder`, or `npx skills add euthopia/huawei-ppt-template -a codearts-agent` |
| **Cursor / Copilot / Gemini CLI / others** | Clone into your project (for example `.agents/skills/huawei-ppt-builder`) and add one line to your rules, `AGENTS.md` or `GEMINI.md`: *"For slides, follow .agents/skills/huawei-ppt-builder/SKILL.md."* |

## How to use it

Tell the agent the audience, the content, the language and the format.

> Use the huawei-ppt-builder skill. Make a 12-slide English deck for a bank CIO: "Moving card processing to the cloud in 18 months". Story: why now → the platform → roll-out → next steps. Use a solution overview, a hub-and-spoke for the AI agents and a timeline with KPIs. Numbers are in the notes below. Render it and fix every warning.

> 用 huawei-ppt-builder 技能做一页中文专项汇报：「智算专项：沿着三条路径突破」。用矩阵版式，行为场景 / 目标客户 / 突破路径 / 竞争力，三列场景。内容如下：……

Tips:

1. **One message per slide.** Ask for titles that state the conclusion (`Cloud Migration: 35% Lower Run Cost in Year One`), not just the topic.
2. **Name the layout when you know the shape**: matrix, hub and spoke, staircase, world map, solution overview. The [content guide](references/content-guide.md) maps content to layouts.
3. **Give real numbers, or ask the agent to research them** The sources go into the speaker notes, not onto the slides.
4. **For status, delivery or comparison material, ask for a review table**: "Make it a review table with a decision at the bottom."
5. **Review the render**, then ask for changes by slide number: "Slide 6: split it into two slides."
6. **Unslop any deck**: "Unslop this deck" runs the check and fixes what it finds.
7. **Keep the build script.** The agent writes a short Python file for each deck. Edit the text there and rebuild.

## In Python

```python
import sys; sys.path.insert(0, "huawei-ppt-builder/scripts")
from hwppt import Deck

d = Deck()
s = d.add("cover"); s.set("title", "AI-Ready Core Banking"); s.subtitle("Board briefing · 2027")
d.add("divider").title("Why Change")
s = d.blank("Three Pressures Must Be Solved Together")
s.cards([{"icon": "hw:i034", "heading": "Cost", "bullets": ["Run costs grow 9% a year"]},
         {"icon": "timer", "heading": "Speed", "bullets": ["New products take 9-12 months"]},
         {"icon": "shield-check", "heading": "Risk", "bullets": ["Fraud is now real-time"]}])
s.source("Source: internal finance review, 2026")   # goes into the speaker notes
d.add("closing")
d.save("deck.pptx")
```

To build without the Huawei logo and photos, use the neutral template: `Deck(library="huawei-ppt-builder/assets")`. The footer reads "Huawei Confidential"; change it with `d.set_footer("Internal use only")`.

More examples are in [`examples/`](examples). Other useful files:
- [`SKILL.md`](SKILL.md): the full workflow, all recipes and the language rules.
- [`assets/library/patterns.md`](assets/library/patterns.md): the 60 patterns and when to use each one.
- [`scripts/build.py`](scripts/build.py): build a deck from a JSON spec instead of Python.

| Command | Does |
|---|---|
| `python scripts/render.py deck.pptx` | Slide images and a contact sheet for review |
| `python scripts/audit.py deck.pptx --strict` | Saved-file audit: text fit, overlaps, footer zone, spacing, wording and design |
| `python scripts/build.py examples/review.json review.pptx` | Build a review table deck from JSON |
| `python scripts/powerpoint_qa.py deck.pptx preview` | Windows only: render and check text in desktop PowerPoint |
| `python scripts/inspect_pattern.py [id]` | List patterns, or the slots of one pattern |
| `python scripts/import_library.py ...` | Turn another template into a library |

## Repository layout

```
SKILL.md          the skill (agents read this)
AGENTS.md         short instructions for coding agents
assets/library/   Huawei masters, cover, dividers, Thank-you page, 60 patterns, icons
assets/           neutral template, line icons, flags, world map
scripts/          engine (hwppt.py), build, render, checks, import
references/       design system, content guide, patterns, slots, unslop
examples/         an English deck and a Chinese 专项 set
docs/             the README preview image
tools/            build scripts for the neutral template, icons, map and skill ZIP
```

## License and credits

The code is under the [MIT License](LICENSE). The line icons are from [Lucide](https://lucide.dev) (ISC), the flags from [flag-icons](https://github.com/lipis/flag-icons) (MIT), and the map data from [Natural Earth](https://www.naturalearthdata.com). The unslop method is adapted from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Versions and updates

Versions follow **MAJOR.MINOR.PATCH** ([semantic versioning](https://semver.org)). Every change is listed in [CHANGELOG.md](CHANGELOG.md).

| Part | Changes when | Your old scripts |
|---|---|---|
| **MAJOR** (2.0.0) | a function, recipe or slot is renamed or removed | may need edits; read the changelog |
| **MINOR** (1.1.0) | something new is added: a recipe, pattern, icon set or check | keep working |
| **PATCH** (1.0.1) | a layout, text-fit or wording fix | keep working |

**To update:**

- **Installed with `git clone`:** run `git pull` in the skill folder.
- **Installed from a zip:** download the new zip, empty the old `huawei-ppt-builder` folder and unzip the new one into it.
- **Claude app:** download the new `.skill` file and upload it again. It replaces the old version.

To be told about new versions, click **Watch → Custom → Releases** at the top of the GitHub page.

### Publishing a new version (maintainers)

1. Change `VERSION` and `metadata.version` in `SKILL.md` (for example to `1.2.0`) and add a section at the top of `CHANGELOG.md`.
2. Commit and push to `main`.
3. On GitHub, open **Releases → Draft a new release**, create the tag `v1.2.0` (the letter v and the same number as `VERSION`), paste the changelog section as the notes and click **Publish release**.

The **Release downloads** workflow then builds `huawei-ppt-builder-v1.2.0.zip`, the `.skill` file and `SKILL.md`, tests them, and attaches them to the release within a few minutes. If `VERSION` and the tag don't match, it stops and says so. To rebuild the files for an existing release, run the workflow by hand under **Actions → Release downloads → Run workflow** with the tag.

