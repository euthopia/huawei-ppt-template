# AGENTS.md

Instructions for AI coding agents (Codex, Cursor, GitHub Copilot, Gemini CLI, Windsurf, Claude Code and others) working with this repository.

## What this repository is

An agent skill that builds **editable Huawei-style PowerPoint decks** (.pptx) in English or Chinese with Python. Independent personal project, not affiliated with Huawei.

**Read `SKILL.md` first.** It is the full playbook: workflow, recipes, language rules and QA. The `references/` files go deeper.

## When the user asks for slides

1. Read `SKILL.md`, then `references/content-guide.md` (story, titles, content → recipe table).
2. Write a Python build script (start from `examples/demo_aster_cloud.py` or `examples/demo_chinese.py`) or a JSON spec for `scripts/build.py`.
3. Run it, then fix every warning it prints (`d.check()` layout check and `scripts/unslop_check.py`).
4. If LibreOffice is installed, run `python scripts/render.py out.pptx` and look at every slide image before delivering.
5. Deliver the .pptx. Keep the build script so the user can edit and rebuild.

Setup: `pip install python-pptx lxml pillow` (Python 3.9+).

## Rules

- Use only the bundled template and assets, or a private library the user built with `scripts/import_library.py` (`Deck(library=...)` / `HWPPT_LIBRARY`).
- Never add logos, photos or slides the user has no right to use. Never commit a private library, a source deck or generated .pptx files (see `.gitignore`).
- Check facts about the current state of the world before putting them on a slide; add a `source()` line to every slide with figures.
- Titles are messages with no final period, at most two lines. One message per slide.
- Don't shrink fonts to make text fit: shorten the text, split the slide or change the recipe.
- Keep the unslop credit (Damir Sokolovsky, CC BY 4.0) in any copy of `references/unslop.md`.

## Changing the engine

- Engine: `scripts/hwppt.py`. Recipes are functions attached to `HSlide`; they take inches and return the bottom y.
- After changing `assets/template.pptx` or `assets/patterns.json`, run `python scripts/make_schema.py`.
- Regenerate artwork and assets with the scripts in `tools/` (`art.py`, `build_template.py`, `build_icons.py`, `build_map.py`, `build_catalog.py`, `build_gallery.py`).
- Test by building both examples and running `scripts/unslop_check.py` on the results; both should report no errors or warnings.
