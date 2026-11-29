---
name: signal-room
description: Design or improve application observability so teams can detect failures, understand user impact, and trace causes without exposing sensitive data.
metadata:
  category: observability
---

# Signal Room

Give operators the signals needed to answer: Is the service working? Who is affected? What changed? Where should we look next? Add observability around real user and service outcomes, not just more log volume.

## Workflow

1. Map user-critical journeys, services, dependencies, deployment model, and current monitoring. Identify who receives alerts and what action they can take.
2. Define a small set of service-level indicators, such as successful-request ratio, latency distributions, traffic, and saturation. Add product-specific outcomes where they help identify broken journeys. Choose targets from user needs and service budgets; do not copy universal thresholds.
3. Instrument structured logs with timestamps, severity, service/version, and a request or trace correlation field. Use metrics for trends and rates; traces for following work across boundaries. Avoid high-cardinality labels and never log credentials, tokens, full payment data, or unnecessary personal information.
4. Instrument critical dependencies and failure paths. Preserve useful error context while separating expected client failures from service failures. Ensure telemetry transport failures do not take down the application.
5. Design alerts around actionable symptoms and sustained impact. Include the affected service, threshold/window, dashboard or query, runbook, owner/escalation path, and a deduplication strategy. Use warning dashboards for conditions that do not need immediate paging.
6. Verify signals by inducing safe, local or staging examples: a failed dependency, elevated latency, and a representative application error. Confirm the event is visible, correctly attributed, and routes to the right responder.

## Health endpoints

Separate process liveness from readiness where the platform uses both. Liveness should not depend on every downstream service in a way that causes restart loops; readiness should reflect whether the instance can safely accept work. Protect diagnostic endpoints according to the deployment’s exposure model.

## Deliverable

Describe the indicators, instrumentation points, alert rules, ownership, privacy choices, and verification performed. Identify missing production access or telemetry as unknown; do not claim an alert is operational until its delivery path and response are tested.
