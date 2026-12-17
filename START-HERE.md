# Using this skill in any AI assistant

This folder is an agent skill: instructions (`SKILL.md`) plus Python scripts and assets that build
editable Huawei-style PowerPoint decks. It works in any assistant that can read files and run Python
(ChatGPT with code execution, Gemini, Copilot, Manus, Kimi, Doubao, DeepSeek with tools, and coding agents).

## Chat assistants (ChatGPT, Gemini, Copilot, ...)

1. Download `huawei-ppt-builder-vX.Y.Z.zip` from the [latest release](https://github.com/euthopia/huawei-ppt-template/releases/latest), then upload it to the chat (or to a Custom GPT / Gem / Project as a knowledge file).
2. Send this first message (or paste it into the Custom GPT / Gem instructions):

   > Unzip the zip into a folder named huawei-ppt-builder. Read huawei-ppt-builder/SKILL.md and follow it for every slide request.
   > Run python huawei-ppt-builder/scripts/setup_check.py first (it installs what is missing).
   > Build decks with scripts/hwppt.py, run scripts/audit.py on the saved file and fix every warning.
   > When a slide is flagged thin, research verified facts for it before adding text, and note the sources.
   > Then give me the .pptx to download.

3. Then ask for your deck, for example: "Make a 10-slide English deck for a bank CIO on moving card
   processing to the cloud. Use a solution overview, a review table and a timeline."

## Coding agents (Codex, Cursor, Trae, CodeArts Agent, Claude Code, Gemini CLI, ...)

Make a folder named `huawei-ppt-builder` in the tool's skills folder and unzip into it, so that `SKILL.md`
sits directly inside it. For example `~/.codex/skills/huawei-ppt-builder`,
`~/.cursor/skills/huawei-ppt-builder`, `~/.trae/skills/huawei-ppt-builder`,
`~/.codeartsdoer/skills/huawei-ppt-builder` or `~/.claude/skills/huawei-ppt-builder`.
See README.md for every tool.

## Requirements

Python 3.9+. Run `python scripts/setup_check.py` to install the packages (or `pip install python-pptx lxml pillow`). LibreOffice and poppler are optional (slide previews; `setup_check.py --render`).
