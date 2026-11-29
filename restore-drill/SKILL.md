---
name: restore-drill
description: Plan and conduct a safe backup restoration exercise that proves data can be recovered within the organization’s recovery needs.
metadata:
  category: reliability
---

# Restore Drill

A backup is useful only if the organization can restore it. Verify a recovery path safely, with scope and success criteria defined before touching backup data.

## Workflow

1. Identify the critical datasets and services, backup locations, encryption/access controls, retention, dependencies, and existing recovery objectives. Confirm which team owns restore access.
2. Define the exercise scope, isolated target environment, source backup/time, expected data loss window, acceptable recovery duration, and stop conditions. Never overwrite production as part of a routine drill.
3. Confirm required keys and credentials are available through approved access paths. Ensure the restore target is isolated and access-controlled; use synthetic/redacted data for validation where possible.
4. Restore using documented procedures. Record elapsed time, errors, missing dependencies, permission problems, and manual steps. Validate application-level consistency, not merely that files or database processes started.
5. Test dependent recovery: schema/version compatibility, object storage, secrets/configuration, queues, search indexes, DNS/routing, and application startup as included in scope.
6. Measure actual recovery point and recovery time against the organization’s targets. Record gaps and assign corrective actions with owners and dates.
7. Securely dispose of temporary restored data and revoke temporary access.

## Guardrails

Do not access or copy production backups outside approved environments. Treat backups as containing production-sensitive data even if the drill environment is private.

## Deliverable

Provide scope, source backup, restore steps, timing, validation evidence, gaps, corrective owners, and cleanup confirmation. Do not state that disaster recovery is proven by a backup-success notification alone.
