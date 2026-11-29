---
name: release-train
description: Prepare a software release with traceable versions, accurate change notes, compatibility checks, and a usable rollback or recovery plan.
metadata:
  category: release-engineering
---

# Release Train

Turn merged work into a release people can install, operate, and understand. Release mechanics differ between applications, libraries, mobile apps, and content, so follow the project’s established versioning policy.

## Workflow

1. Identify the release artifact, audience, supported versions, deployment method, and release owner. Inspect the current tag, changelog, build, migration, and rollback conventions.
2. Collect user-visible changes, fixes, security notes that can be disclosed, compatibility changes, deprecations, and known issues. Group changes by impact rather than copying commit subjects.
3. Choose a version according to the project’s policy and compatibility impact. Check package/container/mobile metadata, generated artifacts, and dependency lockfiles for consistent version references.
4. Verify build provenance and release contents. Ensure the artifact corresponds to the reviewed source revision and includes required notices, migrations, assets, and documentation.
5. Prepare release notes in language appropriate to users and operators. Explain breaking changes and migration steps plainly; omit internal implementation noise that does not help the audience.
6. Define deploy order, health signals, stop conditions, rollback limitations, and forward-recovery steps for irreversible schema or data changes.
7. Publish only through the authorized release process. Record the source revision, artifact/checksum where used, date, and outcome.

## Deliverable

Provide the release checklist, version rationale, notes, artifact/source trace, and recovery plan. Identify anything that cannot be rolled back cleanly before release approval.
