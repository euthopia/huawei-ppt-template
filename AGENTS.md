# AGENTS.md

Instructions for AI coding agents (Codex, Cursor, GitHub Copilot, Gemini CLI, Windsurf, Claude Code and others) working with this repository.

## What this repository is

An agent skill that builds **editable Huawei-style PowerPoint decks** (.pptx) in English or Chinese with Python.

**Read `SKILL.md` first.** It is the full playbook: workflow, recipes, language rules and QA. The `references/` files go deeper.

## When the user asks for slides

1. Read `SKILL.md`, then `references/content-guide.md` (story, titles, content → recipe table).
2. Write a Python build script (start from `examples/demo_aster_cloud.py` or `examples/demo_chinese.py`) or a JSON spec for `scripts/build.py`.
3. Run it, then fix every warning it prints (spacing: size blocks to content; thin content: research verified facts for the slide's message, never pad or invent), and run `python scripts/audit.py out.pptx --strict` on the saved file. For status, delivery and comparison material, use `d.review(...)` (see `references/dense-review.md`).
4. If LibreOffice is installed, run `python scripts/render.py out.pptx` and look at every slide image before delivering.
5. Deliver the .pptx. Keep the build script so the user can edit and rebuild.

Setup: `python scripts/setup_check.py` (Python 3.9+; installs python-pptx, lxml and Pillow if missing; `--render` adds LibreOffice and poppler).

## Rules

- Use the bundled library (`assets/library/`, the default), the neutral template (`Deck(library="<skill>/assets")`) or a library the user built with `scripts/import_library.py`.
- Don't commit generated .pptx files or a user's own library (see `.gitignore`).
- Check facts about the current state of the world before putting them on a slide; record the source of every figure with `source()`, which writes it to the speaker notes (not on the slide).
- Titles are messages with no final period, at most two lines. One message per slide.
- Don't shrink fonts to make text fit: shorten the text, split the slide or change the recipe.
- Keep the unslop credit (Damir Sokolovsky, CC BY 4.0) in any copy of `references/unslop.md`.

## Changing the engine

- Engine: `scripts/hwppt.py`. Recipes are functions attached to `HSlide`; they take inches and return the bottom y.
- After changing a library's .pptx or patterns.json, run `python scripts/make_schema.py` (default library) or `--library <dir>`.
- Regenerate artwork and assets with the scripts in `tools/` (`art.py`, `build_template.py`, `build_icons.py`, `build_map.py`, `build_catalog.py`, `build_sprite.py`, `package_skill.py`).
- Releases: bump `VERSION`, add a `CHANGELOG.md` entry, then publish a GitHub release tagged `v<VERSION>`; `.github/workflows/release.yml` builds and attaches the downloads.
- Test with `python scripts/test_review.py`, then build both examples and `examples/review.json` and run `scripts/audit.py --strict` on each; all should report no errors or warnings.
