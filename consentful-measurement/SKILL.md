---
name: consentful-measurement
description: Plan or improve product analytics with data minimization, clear event semantics, consent controls, and privacy-aware retention.
metadata:
  category: privacy
---

# Consentful Measurement

Collect only product signals that answer a stated question. Analytics design must respect user expectations and the organization’s privacy obligations.

## Workflow

1. Write the product questions and decisions the measurement should support. If an event has no clear use, do not collect it.
2. Create an event inventory with name, trigger, properties, purpose, owner, destination, retention, and whether it contains identifiers or sensitive data. Prefer coarse, useful properties over free-text payloads, precise location, or full URLs/query strings.
3. Map consent and preference behavior by region, product context, and data destination. Gate optional analytics where required by the organization’s policy and applicable rules. Keep essential service telemetry distinct from optional product analytics; do not use that distinction to relabel tracking.
4. Minimize identity linkage. Avoid sending secrets, payment details, message contents, or unnecessary personal data to analytics vendors. Use controlled identifiers and access/retention policies; document joins that can reidentify users.
5. Make the preference experience clear and operable. Store and honor choices across pages/devices as product policy requires, provide a way to change them, and ensure vendor tags do not fire before the appropriate state.
6. Validate events in a test environment: trigger conditions, consent states, duplication, logout/account switching, blocked network, and deletion/retention behavior. Monitor schema drift and vendor changes.

## Guardrails

Privacy and consent requirements depend on jurisdiction, audience, and data use. Do not present a technical implementation as legal advice or claim compliance from a banner alone. Involve the responsible privacy/legal owner for policy decisions.

## Deliverable

Provide the event inventory or schema changes, consent behavior, data minimization choices, verification, and open policy questions. Do not expose raw user data in screenshots or sample events.
