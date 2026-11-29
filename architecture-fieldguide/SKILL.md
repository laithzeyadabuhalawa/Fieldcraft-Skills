---
name: architecture-fieldguide
description: Evaluate or design application architecture by tracing requirements, quality attributes, boundaries, tradeoffs, and operational consequences.
metadata:
  category: software-design
---

# Architecture Fieldguide

Choose architecture to support concrete product and team needs. Prefer the least complex design that meets the important quality attributes and leaves room for likely change.

## Workflow

1. Gather the system’s purpose, key user journeys, deployment context, team ownership, integration points, scale constraints, data sensitivity, and expected evolution. Mark unknowns.
2. Map the current system or proposed components, data flows, trust boundaries, and sources of truth. A small diagram and a few representative flows are usually more useful than an exhaustive box inventory.
3. Identify quality attributes that actually matter: availability, latency, security, privacy, auditability, cost, portability, developer throughput, or offline behavior. Define concrete scenarios for the most important ones.
4. Compare plausible options, including keeping the current structure. Explain benefits, costs, operational burden, failure modes, migration path, and reversibility. Avoid selecting distributed services, a new framework, or an event bus solely because they are fashionable.
5. Review boundaries: which component owns each rule and datum, how calls fail, how authorization crosses boundaries, and how changes remain compatible during deployment.
6. Make the decision easy to revisit. Record the chosen option, alternatives considered, evidence, assumptions, and conditions that would justify a future change.
7. Validate critical assumptions with a small spike, prototype, load experiment, or failure simulation before an expensive commitment.

## Principles

Do not treat an architecture diagram as proof of runtime behavior. Keep operational ownership, observability, deployment, recovery, and cost in the design. Make the consequences of a decision visible to maintainers.

## Deliverable

Provide a context diagram or component map when useful, the key scenarios, tradeoff table, chosen direction, risks, and validation plan. For a review, tie each finding to a concrete requirement or failure mode.
