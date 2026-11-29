# Fieldcraft Skills

**Practical, portable workflows for the work behind great digital products.**

Fieldcraft is a curated library of skill folders for product discovery, interface design, software engineering, security, quality, and operations. Each skill is self-contained, evidence-minded, and ready to install independently in a compatible skill system.

**No single assistant, framework, cloud provider, or hidden runtime is required.**

[Browse the full skill directory](docs/skills.md) · [Search the JSON catalog](catalog.json) · [Install a skill](docs/installation.md) · [Contribute](CONTRIBUTING.md)

<!-- FIELDCRAFT-DASHBOARD:START -->

### Collection dashboard

| Collection | Skills | What you will find |
|---|---:|---|
| [Product discovery](docs/skills.md#product-discovery) | 2 | Understand user problems, test assumptions, and shape a clear first scope. |
| [Experience design and interface](docs/skills.md#experience-design-and-interface) | 14 | Design readable, accessible, localized, and coherent product experiences. |
| [Application and data engineering](docs/skills.md#application-and-data-engineering) | 12 | Build application flows, APIs, data systems, and reliable integrations. |
| [Security and privacy](docs/skills.md#security-and-privacy) | 5 | Protect identities, files, tenants, personal data, and trust boundaries. |
| [Quality and delivery](docs/skills.md#quality-and-delivery) | 8 | Find defects, improve verification, and deliver changes with confidence. |
| [Platform and operations](docs/skills.md#platform-and-operations) | 9 | Measure performance, operate services, and recover from failure. |
| **Total** | **50** | **6 collections** |

#### Coverage by collection

The table above provides the exact counts; the chart is a quick visual overview.

```mermaid
pie showData
    title Skills by collection
    "Product discovery" : 2
    "Experience design and interface" : 14
    "Application and data engineering" : 12
    "Security and privacy" : 5
    "Quality and delivery" : 8
    "Platform and operations" : 9
```

GitHub renders Mermaid diagrams in Markdown. If your viewer does not render the chart, use the accessible count table above. [About diagrams in GitHub Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).

<!-- FIELDCRAFT-DASHBOARD:END -->

## Find a skill for the task

| If you need to… | Start with… |
|---|---|
| Understand a user problem before building | [product-discovery](product-discovery/SKILL.md), [requirements-blueprint](requirements-blueprint/SKILL.md) |
| Improve an existing screen | [crafted-interface](crafted-interface/SKILL.md), [soft-focus-ui](soft-focus-ui/SKILL.md), [type-foundry](type-foundry/SKILL.md) |
| Make a product work for more people | [open-door-accessibility](open-door-accessibility/SKILL.md), [lingua-layout](lingua-layout/SKILL.md), [responsive-composition](responsive-composition/SKILL.md) |
| Build a common interface pattern | [component-foundry](component-foundry/SKILL.md), [form-flow](form-flow/SKILL.md), [client-state-maps](client-state-maps/SKILL.md) |
| Improve search or listings | [search-experience](search-experience/SKILL.md), [search-craft](search-craft/SKILL.md), [swift-listing](swift-listing/SKILL.md) |
| Protect accounts, tenants, files, or data | [account-journey](account-journey/SKILL.md), [tenant-guard](tenant-guard/SKILL.md), [safe-file-gate](safe-file-gate/SKILL.md), [privacy-lifecycle](privacy-lifecycle/SKILL.md) |
| Design an API or data change | [contract-harbor](contract-harbor/SKILL.md), [schema-flightplan](schema-flightplan/SKILL.md), [data-import-export](data-import-export/SKILL.md) |
| Find a performance bottleneck | [query-plan-lens](query-plan-lens/SKILL.md), [web-vitals-lab](web-vitals-lab/SKILL.md), [surge-proof-systems](surge-proof-systems/SKILL.md) |
| Debug, review, or test a change | [debug-trail](debug-trail/SKILL.md), [review-lens](review-lens/SKILL.md), [test-orchard](test-orchard/SKILL.md), [visual-regression](visual-regression/SKILL.md) |
| Prepare to ship or operate a service | [launch-map](launch-map/SKILL.md), [release-train](release-train/SKILL.md), [signal-room](signal-room/SKILL.md), [incident-compass](incident-compass/SKILL.md) |
| Plan payments or customer messages | [payment-rails](payment-rails/SKILL.md), [inbox-delivery](inbox-delivery/SKILL.md), [notification-craft](notification-craft/SKILL.md) |

Not sure where two skills differ? Read the [taxonomy guide](docs/taxonomy.md).

## What a Fieldcraft skill gives you

- **A focused job:** one skill handles one recognizable kind of work.
- **A practical workflow:** inspect the context, make decisions from evidence, then implement or review.
- **Useful boundaries:** guidance says where a technique applies and what it cannot prove.
- **A clean handoff:** results distinguish facts, assumptions, verification, and unresolved risk.
- **Portable instructions:** plain Markdown with a small YAML header; no bundled executable behavior or extra permissions.

Skills are workflow guidance. They do not install themselves, grant tool access, approve external actions, or replace qualified legal, security, privacy, or accessibility review.

## Use a skill

1. Choose a folder from the [skill directory](docs/skills.md).
2. Read its SKILL.md and any linked resources.
3. Copy the whole folder into the skills location documented by your tool, or use it from a workspace path if supported.
4. Give the skill the project context, constraints, and outcome you want. The skill adds a workflow; your tool still needs access to the relevant files or systems.

See [installation and compatibility notes](docs/installation.md).

### Example request

> Use product-discovery to understand why new users abandon setup. Review the onboarding flow and the available feedback, separate evidence from assumptions, and recommend the smallest experiment that could clarify the cause.

A good request names the task and the evidence available. It does not need a special command syntax unless your skill system requires one.

## Package one skill as a ZIP

Use this when you want to move a skill without copying the repository:

    python3 -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements-dev.txt
    python scripts/package_skills.py open-door-accessibility --output dist

Package all skills:

    python scripts/package_skills.py --all --output dist

The ZIP keeps the skill folder as its root, so SKILL.md stays beside any resources. The package command is for maintainers; installing a single folder directly does not require Python.

On Windows PowerShell, use py -m venv .venv, activate with .venv\Scripts\Activate.ps1, then run the same Python commands.

## Repository dashboard and discovery

The dashboard above is generated from skill frontmatter. Its table gives exact collection counts alongside the chart, so the data remains readable if your Markdown viewer does not render Mermaid.

The catalog is available in two forms:

- [Human-readable directory](docs/skills.md): browse collections and open each skill.
- [catalog.json](catalog.json): use names, descriptions, categories, and paths in scripts or other tooling.

Browse the [taxonomy](docs/taxonomy.md) when a request touches adjacent areas—for example, public search visibility versus in-product search, or general security versus tenant isolation.

## Contribute

Help improve a skill, fix an unclear instruction, or propose a missing workflow.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [authoring guide](docs/authoring-guide.md).
2. Check the [quality bar](docs/quality-bar.md) and [taxonomy](docs/taxonomy.md) to avoid overlap.
3. Use the [skill proposal issue template](.github/ISSUE_TEMPLATE/skill-proposal.md) for a new workflow or the [problem template](.github/ISSUE_TEMPLATE/skill-problem.md) for an existing one.
4. Update generated catalog files after changing a skill name, description, or category.
5. Run the repository validator before opening a pull request.

The project also has a [code of conduct](CODE_OF_CONDUCT.md), [support guide](SUPPORT.md), and [security reporting policy](SECURITY.md).

## Maintain the library

Set up an isolated Python environment and install the single development dependency:

    python3 -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements-dev.txt

Regenerate the searchable indexes and dashboard, then validate the library:

    python scripts/build_catalog.py
    python scripts/validate_skills.py

Create ZIP packages with scripts/package_skills.py. The GitHub Actions workflow repeats catalog generation and validation on pushes and pull requests; it checks that generated files are committed.

On Windows PowerShell, create the environment with py -m venv .venv and activate it with .venv\Scripts\Activate.ps1.

## Repository map

| Path | Purpose |
|---|---|
| Skill folders at the repository root | Independently installable workflows. |
| README.md | Project overview and generated collection dashboard. |
| docs/skills.md | Full human-readable directory, generated from skill metadata. |
| catalog.json | Structured skill catalog for scripts and integrations. |
| docs/ | Installation, portability, taxonomy, authoring, and quality guidance. |
| scripts/ | Catalog generation, skill validation, and ZIP packaging. |
| .github/ | Contribution templates, automated validation, and dependency updates. |
| LICENSE, SECURITY.md, SUPPORT.md | Reuse terms, security reporting, and maintainer support paths. |

## Frequently asked questions

### Are these tied to one AI assistant?

No. Each skill is a folder with a SKILL.md and standard Markdown/YAML content. Tool-specific installation and optional metadata support vary; check your tool’s current documentation.

### Do I need to install all 50?

No. Install only the skill or skills that match your work. The repository is organized so a single folder can be copied or packaged independently.

### Does a skill run code or change my project by itself?

No. A skill describes a workflow. Its result depends on the tools and permissions of the system applying it.

### How do I suggest a new skill?

Use the [proposal template](.github/ISSUE_TEMPLATE/skill-proposal.md). Explain the task, audience, evidence for the need, and why current skills do not cover it.

## License

Fieldcraft Skills is available under the [MIT License](LICENSE).
