#!/usr/bin/env python3
"""Validate skill structure, metadata, local links, and generated discovery files."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

from skilllib import (
    CATEGORY_LABELS,
    GROUPS,
    ROOT,
    discover_skills,
    render_catalog,
    render_readme_dashboard,
    render_skill_index,
)

ALLOWED_FIELDS = {"name", "description", "license", "allowed-tools", "metadata"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLACEHOLDERS = re.compile(r"\b(?:TODO|TBD|FIXME)\b|\[(?:INSERT|TODO|TBD):", re.IGNORECASE)
LINK_RE = re.compile(r"(?<!)\[[^\]]*\]\(([^)]+)\)")


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def check_local_links(path: Path, text: str, errors: list[str]) -> None:
    for raw_target in LINK_RE.findall(text):
        target = raw_target.split("#", 1)[0].strip()
        if not target or target.startswith(("https://", "http://", "mailto:", "tel:")):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            fail(f"{path.relative_to(ROOT)}: broken local link {raw_target}", errors)


def main() -> int:
    errors: list[str] = []
    skill_files = sorted(
        path for path in ROOT.glob("*/SKILL.md")
        if path.parent.is_dir()
    )
    skills = discover_skills()

    if not skill_files:
        fail("No skill folders found.", errors)

    grouped_categories = {category for _, categories in GROUPS for category in categories}
    if grouped_categories != set(CATEGORY_LABELS):
        missing = sorted(set(CATEGORY_LABELS) - grouped_categories)
        unknown = sorted(grouped_categories - set(CATEGORY_LABELS))
        fail(f"Skill taxonomy mismatch; ungrouped={missing}, unknown={unknown}.", errors)

    seen_names: set[str] = set()
    for skill in skills:
        path = ROOT / skill["path"]
        frontmatter = skill["frontmatter"]
        body = skill["body"]
        name = frontmatter.get("name")
        description = frontmatter.get("description")
        metadata = frontmatter.get("metadata")

        if not isinstance(name, str) or not NAME_RE.fullmatch(name):
            fail(f"{path.relative_to(ROOT)}: name must use lowercase hyphen-case.", errors)
        elif name != skill["directory"]:
            fail(f"{path.relative_to(ROOT)}: name does not match folder.", errors)
        if name in seen_names:
            fail(f"Duplicate skill name: {name}", errors)
        seen_names.add(name)

        unknown = set(frontmatter) - ALLOWED_FIELDS
        if unknown:
            fail(f"{path.relative_to(ROOT)}: unsupported frontmatter fields {sorted(unknown)}.", errors)
        if not isinstance(description, str) or len(description.strip()) < 40:
            fail(f"{path.relative_to(ROOT)}: description is missing or too short.", errors)
        elif len(description.strip()) > 1024:
            fail(f"{path.relative_to(ROOT)}: description exceeds 1024 characters.", errors)
        if not isinstance(metadata, dict):
            fail(f"{path.relative_to(ROOT)}: metadata.category is required.", errors)
        elif metadata.get("category") not in CATEGORY_LABELS:
            fail(f"{path.relative_to(ROOT)}: unknown or missing metadata.category.", errors)
        if skill["word_count"] < 150:
            fail(f"{path.relative_to(ROOT)}: body is too short to be a complete skill.", errors)
        if PLACEHOLDERS.search(body):
            fail(f"{path.relative_to(ROOT)}: unfinished placeholder found.", errors)
        check_local_links(path, path.read_text(encoding="utf-8"), errors)

    catalog_path = ROOT / "catalog.json"
    index_path = ROOT / "docs" / "skills.md"
    if not catalog_path.is_file() or not index_path.is_file():
        fail("Generated catalog files are missing; run scripts/build_catalog.py.", errors)
    else:
        import json

        expected_catalog = render_catalog(skills)
        expected_index = render_skill_index(skills)
        try:
            actual_catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            if actual_catalog != expected_catalog:
                fail("catalog.json is stale; run scripts/build_catalog.py.", errors)
        except (json.JSONDecodeError, OSError) as error:
            fail(f"catalog.json cannot be read: {error}", errors)
        if index_path.read_text(encoding="utf-8") != expected_index:
            fail("docs/skills.md is stale; run scripts/build_catalog.py.", errors)

    readme = ROOT / "README.md"
    if not readme.is_file():
        fail("README.md is missing.", errors)
    else:
        readme_text = readme.read_text(encoding="utf-8")
        check_local_links(readme, readme_text, errors)
        start = "<!-- FIELDCRAFT-DASHBOARD:START -->"
        end = "<!-- FIELDCRAFT-DASHBOARD:END -->"
        if readme_text.count(start) != 1 or readme_text.count(end) != 1:
            fail("README.md must contain one dashboard start and end marker.", errors)
        else:
            start_index = readme_text.index(start) + len(start)
            end_index = readme_text.index(end)
            actual = readme_text[start_index:end_index].strip()
            if actual != render_readme_dashboard(skills).strip():
                fail("README dashboard is stale; run scripts/build_catalog.py.", errors)

    for doc in ROOT.rglob("*.md"):
        if ".git" in doc.parts:
            continue
        check_local_links(doc, doc.read_text(encoding="utf-8"), errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} issue(s).", file=sys.stderr)
        return 1

    total_words = sum(skill["word_count"] for skill in skills)
    print(f"Validated {len(skills)} skills ({total_words:,} instruction words), generated catalog, and local links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
