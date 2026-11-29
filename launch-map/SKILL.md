---
name: launch-map
description: Review an application or product for launch readiness, identify evidence-backed risks, and turn the findings into a prioritized action plan.
metadata:
  category: readiness
---

# Launch Map

Give a practical, risk-based view of whether a product is ready for its intended audience and launch scale. This is a review framework, not a certification or legal sign-off.

## Choose the review scope

Use the requested scope if one was given. Otherwise inspect the project and establish a sensible first-pass scope: primary user journeys, deployment/release path, data handling, service health, and user-facing failure behavior. State relevant assumptions about audience, platform, stage, and traffic. Ask only for missing facts that would materially change a high-impact conclusion; mark unverified areas as unknown.

## Review areas

Select areas that apply to the product and record evidence for each:

- Core journeys: sign-up or entry, main task, recovery from mistakes, account exit or deletion where applicable.
- Access and trust: authorization boundaries, sensitive data handling, transport, secrets, uploads, and dependencies.
- Usability: accessibility, responsive behavior, localization, forms, empty/error/loading states, and content clarity.
- Correctness: automated checks, critical-flow coverage, data integrity, migrations, and failure handling.
- Operations: logs and metrics, alert ownership, backups and restore evidence, capacity, dependency failure behavior, and rollback.
- Product-specific needs: payments, search visibility, email, analytics consent, offline behavior, or external integrations.

Do not score a capability as present just because a package is installed or a document exists. Look for code paths, configuration, a recent verification result, or an owner who can explain it. Mark non-applicable items with a reason.

## Finding format and priority

For each finding include: area, evidence and location, user or operational impact, likelihood/context, severity, proposed next step, and verification needed. Use a small severity scale (critical, high, medium, low) and explain critical/high ratings. Separate confirmed defects from risks, assumptions, and missing evidence. Group duplicate symptoms under their root cause.

Prioritize risks that expose users or data, block a core journey, or prevent recovery first. Then address reliability and quality improvements in proportion to the launch’s audience and team capacity. Do not claim universal compliance or readiness from a checklist score.

## Delivery

For a review, provide an executive summary, prioritized findings, applicable unknowns, and a short go/no-go recommendation tied to the stated launch context. Name the conditions that would change the recommendation. For an implementation request, fix authorized and clearly scoped issues, verify them with existing project checks where appropriate, then list unresolved risks separately. Do not run high-volume or production-affecting probes as part of a routine code review.
