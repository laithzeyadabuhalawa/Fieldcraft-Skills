"""Shared catalog and frontmatter helpers for Fieldcraft Skills."""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

CATEGORY_LABELS = {
    "product": "Product discovery",
    "product-experience": "Product experience",
    "visual-design": "Visual design",
    "accessibility": "Accessibility",
    "interaction-design": "Interaction design",
    "interface-engineering": "Interface engineering",
    "content-design": "Content design",
    "localization": "Localization",
    "discoverability": "Discoverability",
    "design-systems": "Design systems",
    "data-experience": "Data experience",
    "security": "Security",
    "identity": "Identity",
    "api-design": "API design",
    "data-engineering": "Data engineering",
    "background-work": "Background work",
    "data-security": "File and data security",
    "payments": "Payments",
    "web-platform": "Web platform",
    "performance": "Performance",
    "readiness": "Launch readiness",
    "observability": "Observability",
    "testing": "Testing",
    "reliability": "Reliability",
    "privacy": "Privacy",
    "release-engineering": "Release engineering",
    "operations": "Operations",
    "messaging": "Messaging",
    "software-design": "Software design",
    "software-quality": "Software quality",
    "software-maintenance": "Software maintenance",
    "documentation": "Documentation",
    "platform-engineering": "Platform engineering",
}

GROUPS = [
    ("Product discovery", ["product"]),
    ("Experience design and interface", [
        "product-experience", "visual-design", "accessibility", "interaction-design",
        "interface-engineering", "content-design", "localization", "discoverability",
        "design-systems",
    ]),
    ("Application and data engineering", [
        "data-experience", "identity", "api-design", "data-engineering",
        "background-work", "payments", "web-platform", "software-design",
        "software-maintenance",
    ]),
    ("Security and privacy", ["security", "data-security", "privacy"]),
    ("Quality and delivery", [
        "testing", "software-quality", "release-engineering", "documentation",
    ]),
    ("Platform and operations", [
        "performance", "readiness", "observability", "reliability", "operations",
        "platform-engineering", "messaging",
    ]),
]

GROUP_DESCRIPTIONS = {
    "Product discovery": "Understand user problems, test assumptions, and shape a clear first scope.",
    "Experience design and interface": "Design readable, accessible, localized, and coherent product experiences.",
    "Application and data engineering": "Build application flows, APIs, data systems, and reliable integrations.",
    "Security and privacy": "Protect identities, files, tenants, personal data, and trust boundaries.",
    "Quality and delivery": "Find defects, improve verification, and deliver changes with confidence.",
    "Platform and operations": "Measure performance, operate services, and recover from failure.",
}

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)


def read_skill(path: Path) -> dict:
    """Read a skill and return its path, parsed frontmatter, body, and word count."""
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{path.relative_to(ROOT)}: missing or malformed YAML frontmatter")
    metadata = yaml.safe_load(match.group(1))
    if not isinstance(metadata, dict):
        raise ValueError(f"{path.relative_to(ROOT)}: frontmatter must be a YAML mapping")
    body = text[match.end():].strip()
    return {
        "directory": path.parent.name,
        "path": path.relative_to(ROOT).as_posix(),
        "frontmatter": metadata,
        "body": body,
        "word_count": len(re.findall(r"\b[\w'-]+\b", body)),
    }


def discover_skills() -> list[dict]:
    skills = []
    for folder in ROOT.iterdir():
        skill_file = folder / "SKILL.md"
        if folder.is_dir() and not folder.name.startswith(".") and skill_file.is_file():
            skills.append(read_skill(skill_file))
    return sorted(skills, key=lambda skill: skill["frontmatter"].get("name", ""))


def render_catalog(skills: list[dict]) -> dict:
    return {
        "schema_version": 1,
        "repository": "fieldcraft-skills",
        "skill_count": len(skills),
        "skills": [
            {
                "name": skill["frontmatter"]["name"],
                "description": skill["frontmatter"]["description"].strip(),
                "category": skill["frontmatter"]["metadata"]["category"],
                "path": skill["path"],
            }
            for skill in skills
        ],
    }


def render_skill_index(skills: list[dict]) -> str:
    by_category: dict[str, list[dict]] = {}
    for skill in skills:
        category = skill["frontmatter"]["metadata"]["category"]
        by_category.setdefault(category, []).append(skill)

    lines = [
        "# Skill directory",
        "",
        f"Browse {len(skills)} independent, portable skills. Each entry opens the skill instructions.",
        "",
        "Use the category and description to find a focused workflow. Skills are self-contained and can be used independently.",
        "",
    ]
    for group_name, categories in GROUPS:
        grouped = [
            skill
            for category in categories
            for skill in by_category.get(category, [])
        ]
        if not grouped:
            continue
        lines.extend([f"## {group_name}", "", "| Skill | Focus |", "|---|---|"])
        for skill in sorted(grouped, key=lambda item: item["frontmatter"]["name"]):
            frontmatter = skill["frontmatter"]
            lines.append(
                f"| [{frontmatter['name']}](../{skill['directory']}/SKILL.md) "
                f"| {frontmatter['description'].strip()} |"
            )
        lines.append("")
    lines.extend([
        "## Structured catalog",
        "",
        "The root catalog.json file contains the same names, descriptions, categories, and paths in JSON for scripts and other tooling.",
        "",
    ])
    return "\n".join(lines)


def render_readme_dashboard(skills: list[dict]) -> str:
    by_category: dict[str, list[dict]] = {}
    for skill in skills:
        category = skill["frontmatter"]["metadata"]["category"]
        by_category.setdefault(category, []).append(skill)

    populated_groups = []
    for group_name, categories in GROUPS:
        group_skills = [
            skill
            for category in categories
            for skill in by_category.get(category, [])
        ]
        if group_skills:
            populated_groups.append((group_name, group_skills))

    lines = [
        "### Collection dashboard",
        "",
        "| Collection | Skills | What you will find |",
        "|---|---:|---|",
    ]
    for group_name, group_skills in populated_groups:
        anchor = group_name.lower().replace(" ", "-")
        lines.append(
            f"| [{group_name}](docs/skills.md#{anchor}) "
            f"| {len(group_skills)} | {GROUP_DESCRIPTIONS[group_name]} |"
        )
    lines.extend([
        f"| **Total** | **{len(skills)}** | **{len(populated_groups)} collections** |",
        "",
        "#### Coverage by collection",
        "",
        "The table above provides the exact counts; the chart is a quick visual overview.",
        "",
    ])
    fence = chr(96) * 3
    lines.extend([fence + "mermaid", "pie showData", "    title Skills by collection"])
    for group_name, group_skills in populated_groups:
        lines.append(f'    "{group_name}" : {len(group_skills)}')
    lines.extend([
        fence,
        "",
        "GitHub renders Mermaid diagrams in Markdown. If your viewer does not render the chart, use the accessible count table above. [About diagrams in GitHub Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).",
    ])
    return "\n".join(lines)


def write_generated_files(skills: list[dict]) -> None:
    import json

    catalog = render_catalog(skills)
    (ROOT / "catalog.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (ROOT / "docs" / "skills.md").write_text(
        render_skill_index(skills),
        encoding="utf-8",
    )
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    start = "<!-- FIELDCRAFT-DASHBOARD:START -->"
    end = "<!-- FIELDCRAFT-DASHBOARD:END -->"
    if readme.count(start) != 1 or readme.count(end) != 1:
        raise ValueError("README.md must contain one dashboard start and end marker.")
    start_index = readme.index(start) + len(start)
    end_index = readme.index(end)
    if start_index >= end_index:
        raise ValueError("README.md dashboard markers are out of order.")
    updated = (
        readme[:start_index]
        + "\n\n"
        + render_readme_dashboard(skills)
        + "\n\n"
        + readme[end_index:]
    )
    readme_path.write_text(updated, encoding="utf-8")
