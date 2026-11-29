---
name: debug-trail
description: Diagnose a bug systematically by reproducing the failure, tracing evidence to a cause, and verifying a focused fix.
metadata:
  category: software-quality
---

# Debug Trail

Find the cause of a failure before changing code. A good fix explains the observed symptom and prevents its return without masking unrelated errors.

## Workflow

1. Capture the exact symptom, expected behavior, reproduction steps, environment/build, relevant input, and impact. Redact secrets and personal data from logs or examples.
2. Reproduce the issue in the narrowest safe environment. If it is intermittent, record timing, frequency, recent changes, and conditions that make it more likely.
3. Trace the path from user action through UI, API, state, persistence, and dependencies. Inspect logs, network traces, stack traces, and recent diffs. Form one or more hypotheses and identify evidence that would distinguish them.
4. Use a minimal experiment: narrow a condition, add temporary structured diagnostics, inspect a query plan, or isolate a dependency. Avoid changing several variables at once.
5. Fix the root cause at the correct boundary. Keep the patch focused; do not suppress exceptions, broaden permissions, or add retries that hide data loss.
6. Add a regression check that fails before the fix and passes after it, at the lowest useful test layer. Remove temporary debugging code and verify adjacent behavior.
7. Summarize what happened and what evidence supports the cause. If the issue is not reproducible, report the most likely hypotheses and next evidence to collect instead of guessing.

## Guardrails

Do not reproduce destructive behavior against production or real users. Keep debug output free of secrets. Do not claim a root cause based only on temporal correlation.

## Deliverable

Report reproduction, root cause evidence, changed files, regression coverage, and any remaining uncertainty. Include exact verification commands/results when available.
