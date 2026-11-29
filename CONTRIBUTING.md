# Contributing

Contributions that make a skill clearer, safer, or more useful are welcome.

## Before opening a pull request

1. Choose an existing skill or explain the user task a new skill will address.
2. Read the [authoring guide](docs/authoring-guide.md), [quality bar](docs/quality-bar.md), and [taxonomy](docs/taxonomy.md).
3. Keep each skill focused and portable. Improve the closest existing skill when the workflow overlaps.
4. If a change depends on a current standard, provider behavior, or changing product interface, use an authoritative source and note the relevant date/version.
5. Update catalog metadata and regenerate the README dashboard and directory when a name, description, or category changes.

## Local validation

Install the development dependency and regenerate the indexes:

    python3 -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements-dev.txt
    python scripts/build_catalog.py
    python scripts/validate_skills.py

The pull request workflow runs the same validation and checks that generated files are current.

## Pull request description

Explain the user task, problem with the current guidance, decisions changed, and any important limitations. For new skills, state why existing skills do not already cover the same workflow. Keep unrelated style changes out of the pull request.

## Review expectations

Reviewers look for accurate discovery descriptions, useful decision criteria, self-contained instructions, honest verification, appropriate privacy/safety boundaries, and a clear fit in the taxonomy. A longer skill is not automatically a better skill.
