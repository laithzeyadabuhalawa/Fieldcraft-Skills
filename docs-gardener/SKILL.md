---
name: docs-gardener
description: Create or improve project documentation so users and contributors can install, understand, operate, and change a system successfully.
metadata:
  category: documentation
---

# Docs Gardener

Documentation is part of the product interface. Write for a specific reader and task, then verify instructions against the current project instead of relying on memory.

## Workflow

1. Identify the reader and the task: first use, configuration, API integration, troubleshooting, contribution, operations, or design rationale. Locate the existing source of truth and avoid duplicating it.
2. Inspect implementation, CLI help, schemas, configuration, and current docs. Record which statements are verified and which depend on external systems.
3. Organize information in task order. Put prerequisites and expected outcomes near instructions. Explain terms at first use and distinguish required steps from optional paths.
4. Include examples that run with safe synthetic values. Never include secrets, real personal data, or misleading values that look like credentials.
5. Add troubleshooting for likely failure points with symptoms, diagnostics, and recovery. Document destructive or irreversible operations clearly before the command.
6. Update links, screenshots, generated references, and version-specific behavior. Prefer generated API/config docs where the code is the authority.
7. Follow each command or example in a clean environment where practical. Check links and spelling using existing project tooling without creating noisy edits.

## Principles

Keep docs close to the code they describe. Add an architecture decision record for a consequential choice when future maintainers will need the context. Delete stale instructions instead of layering new text on top.

## Deliverable

Summarize the intended reader, docs added/updated, verification performed, and any facts requiring owner confirmation.
