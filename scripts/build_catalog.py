#!/usr/bin/env python3
"""Regenerate the README dashboard and skill catalogs from frontmatter."""
from skilllib import discover_skills, write_generated_files

skills = discover_skills()
if not skills:
    raise SystemExit("No skill folders containing SKILL.md were found.")
write_generated_files(skills)
print(f"Built catalog for {len(skills)} skills.")
