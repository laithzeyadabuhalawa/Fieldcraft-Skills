---
name: test-orchard
description: Build a practical, risk-based testing strategy or improve existing automated checks for an application, library, or service.
metadata:
  category: testing
---

# Test Orchard

Use tests to reduce meaningful uncertainty. The right mix depends on architecture, failure impact, feedback speed, and existing test reliability—not on a fixed pyramid percentage.

## Workflow

1. Inspect the existing test commands, CI configuration, architecture, fixtures, and recent failure patterns. Map the most important behaviors and failure costs.
2. Choose the cheapest layer that can prove each behavior: unit tests for isolated logic, integration tests for database/service boundaries, contract tests for interfaces between independently changing systems, and end-to-end tests for a few critical user journeys.
3. Test observable outcomes and boundary cases: valid and invalid input, permissions, empty and failure states, retries/idempotency, time boundaries, concurrency assumptions, and data migration compatibility as relevant. Avoid tests coupled to private implementation details.
4. Make tests deterministic. Control time, randomness, network, and data setup; clean up resources; isolate external dependencies unless their behavior is the subject of the test. Use realistic fixtures without copying production personal data.
5. Integrate fast, reliable checks into the normal developer loop and CI. Keep slower suites separate where needed, but make critical coverage discoverable. Avoid hiding flaky tests with broad retries; investigate and remove nondeterminism.
6. Run the most relevant checks after changes. Report tests not run, their reason, and any environment limitation honestly.

## Coverage choices

Prioritize high-impact business rules, authorization, payment/data integrity, important API contracts, migration safety, and primary journeys. Do not chase a percentage at the expense of useful assertions. If a bug motivated the work, add a regression test at the lowest useful layer.

## Deliverable

Provide the test layers and behaviors covered, commands/results when executed, and important gaps. When changing a codebase, use its existing runner and conventions before adding new test infrastructure.
