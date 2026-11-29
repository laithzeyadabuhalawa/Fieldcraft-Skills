---
name: review-lens
description: Review a code change for correctness, security, compatibility, maintainability, and missing verification, prioritizing actionable defects over style preferences.
metadata:
  category: software-quality
---

# Review Lens

Review the change as a maintainer responsible for its behavior in context. Focus on defects introduced by the change and risks that could materially affect users or operations.

## Workflow

1. Read the change and surrounding code, tests, data contracts, and caller behavior. Understand the intent and affected flows before commenting.
2. Trace boundary conditions: invalid/missing data, authorization, concurrency, retries, time zones/locales, failure recovery, migration/deployment overlap, and accessibility for user-facing controls.
3. Check whether tests prove the important behavior and whether they are deterministic. Consider what should be tested rather than demanding tests for every private implementation detail.
4. Report only concrete findings. For each, state severity, file/line, a triggering scenario, impact, and an actionable remedy. Separate definite bugs from questions or optional improvements.
5. Order findings by severity and user impact. Do not bury a critical issue in a list of style notes. If no actionable defect is found, say so and mention any verification or context gap.
6. Keep tone direct and respectful. Explain the risk without assuming intent or prescribing a rewrite when a focused correction is sufficient.

## Review boundaries

Do not run a change against live infrastructure as part of ordinary review. Treat generated files, lockfiles, and migrations according to repository policy. Avoid reproducing secrets in comments or reports.

## Deliverable

Return a concise list of actionable findings with exact locations, then summarize scope and checks. If the patch has a serious risk, identify the minimum safe follow-up required before merge or release.
