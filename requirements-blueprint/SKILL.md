---
name: requirements-blueprint
description: Turn an ambiguous feature request into a concise, testable product brief with user outcomes, scope, edge cases, and acceptance signals.
metadata:
  category: product
---

# Requirements Blueprint

Translate a request into a shared description of the problem and intended outcome. Keep the brief small enough to guide implementation and specific enough to reveal disagreements early.

## Workflow

1. Restate the user or business problem without prescribing a solution. Identify the audience, current behavior, desired change, and why it matters now.
2. Define the primary user journey and success outcome. Capture observable behavior rather than implementation details when the product decision is still open.
3. List in-scope behavior, explicit exclusions, assumptions, constraints, dependencies, and affected surfaces. Make the first release boundary clear.
4. Describe important scenarios: normal path, permissions, invalid input, empty data, loading, failure, retry, cancellation, duplicate action, and accessibility/localization needs where relevant.
5. Define acceptance criteria that can be demonstrated. Separate user-visible criteria, data/business rules, nonfunctional needs, and rollout/operational needs. Avoid arbitrary performance thresholds; derive them from context or label them as targets to agree.
6. Identify open questions and rank them by whether they block design, implementation, or release. Resolve what can be inferred from existing product behavior; ask focused questions for genuinely consequential gaps.
7. Review the brief with the implementation owner or stakeholder and revise contradictions before treating it as ready.

## Quality bar

A requirement should be understandable without private meeting context, testable without prescribing a specific code structure, and traceable to a user need or risk. Keep decisions and assumptions distinguishable from confirmed facts.

## Deliverable

Produce a concise brief with problem, audience, outcome, journey, scope, scenarios, acceptance criteria, dependencies, rollout notes, and unresolved questions. Do not invent policy or silently turn optional suggestions into commitments.
