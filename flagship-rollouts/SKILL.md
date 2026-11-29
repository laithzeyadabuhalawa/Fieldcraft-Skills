---
name: flagship-rollouts
description: Plan controlled software releases using feature flags, progressive exposure, health signals, and a clear rollback path.
metadata:
  category: release-engineering
---

# Flagship Rollouts

Reduce release risk by making exposure observable and reversible. A flag does not replace testing, compatibility, or a safe data migration.

## Workflow

1. Identify the change’s blast radius, affected users/tenants, dependencies, data compatibility, and failure consequence. Choose whether a feature flag, canary, staged deployment, or ordinary release is appropriate.
2. Define the rollout population and sequence from actual risk and sample size. Use stable, privacy-appropriate assignment so a user does not see inconsistent states. Keep internal/test cohorts separate from real customers where possible.
3. Define health signals and stop conditions before exposure increases. Include user outcomes, error/latency signals, support reports, and data integrity where relevant. Ensure someone can see the signal and act during the rollout.
4. Make the fallback real. Verify that disabling a flag or rolling back code is compatible with any writes, schema changes, queued jobs, and external side effects already produced.
5. Expose gradually, pause at meaningful observation points, and compare cohorts against the baseline. Do not increase exposure while a stop condition is active or the sample is too small to interpret.
6. Remove temporary flags and compatibility code after the rollout is stable. Record owner, creation date, expiry/review date, and cleanup path so flags do not become permanent hidden branches.

## Guardrails

Do not use flags as access control or security boundaries. Keep secrets and sensitive decisions on the server. Avoid a percentage rollout schedule that ignores user impact, traffic volume, or the time needed to observe results.

## Deliverable

Describe the rollout sequence, cohort rules, health/stop signals, rollback behavior, owner, and flag cleanup plan. Identify any irreversible side effect that makes rollback incomplete.
