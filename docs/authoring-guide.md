# Authoring guide

## Skill folder

Create a lowercase hyphen-case folder at the repository root. It must contain SKILL.md. Add references, scripts, or assets only when they directly support that skill’s workflow.

## Frontmatter

Use a short name that matches the folder, a discriminating description, and a category from scripts/skilllib.py:

    ---
    name: example-skill
    description: Explain the task this skill handles and when it applies.
    metadata:
      category: product
    ---

The description is used for discovery. Keep it accurate, concise, and specific. The category powers the generated catalog.

## Body

A useful body usually explains:

1. The outcome and task boundaries.
2. What context to inspect and which facts matter.
3. A flexible workflow and decision criteria.
4. Risks, exclusions, and constraints that genuinely affect the task.
5. How to verify the result and what to report.

Use headings that help readers scan. Keep the skill self-contained. If advanced guidance is lengthy or needed only for one mode, put it in a focused reference and link it from SKILL.md with a sentence explaining when to read it.

## Supporting resources

Scripts belong in a skill’s scripts directory only when they perform a repeatable task. References belong in references when they contain focused domain guidance needed by a workflow. Assets belong in assets when they are copied into a deliverable. Avoid duplicate manuals, empty folders, setup scaffolds, and examples that are not useful.

## Submit and regenerate

After adding or changing a name, description, or category, run:

    python scripts/build_catalog.py
    python scripts/validate_skills.py

Include the generated README dashboard and catalog changes in the same contribution. Explain the intended user task and why the workflow adds useful guidance.
