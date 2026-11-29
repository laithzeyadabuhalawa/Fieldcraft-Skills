# Installation

Each top-level skill folder is designed to be installed independently. This library does not assume a specific assistant, editor, or agent framework.

## Install one skill

1. Find the skill in the [directory](skills.md).
2. Open its folder and review SKILL.md and any supporting files it links to.
3. Copy the whole skill folder to the skills directory supported by your chosen tool.
4. Follow that tool’s current documentation to refresh or discover skills.
5. Start a task that clearly matches the skill’s stated purpose and inspect the result.

The exact installation path and discovery behavior depend on the tool. Keep the skill folder name and SKILL.md together.

## Install from a ZIP

Create a package from the repository root:

    python3 -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements-dev.txt
    python scripts/package_skills.py open-door-accessibility --output dist

Extract the resulting ZIP so that the open-door-accessibility folder, including SKILL.md, is placed in the target tool’s supported skills directory.

## Use directly from the repository

If a tool can read skills from a workspace or repository path, point it at the selected skill folder. Do not load the whole collection when only one task-specific skill is needed.

## Compatibility notes

Skills use a folder with a SKILL.md containing YAML frontmatter and Markdown instructions. Optional supporting resources can live beside it. Tools differ in naming limits, metadata support, installation paths, and whether they load linked references automatically; consult the tool’s current documentation before relying on optional fields or discovery behavior.
