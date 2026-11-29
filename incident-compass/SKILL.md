---
name: incident-compass
description: Prepare an incident response process or help coordinate a live service incident with clear roles, communication, mitigation, and follow-up.
metadata:
  category: operations
---

# Incident Compass

Restore service and reduce user harm while preserving enough information to understand what happened. Keep the response calm, explicit, and blameless.

## Preparation

Define how an incident is declared, severity/impact criteria, who can lead, how technical and communications roles are assigned, escalation paths, internal coordination channels, customer/status-page ownership, and where runbooks live. Prepare contact and dependency information outside the system that might be down. Practice the process with realistic scenarios.

## During an incident

1. Establish a lead and a shared timeline. State what is known, what is being investigated, user impact, and the next update time.
2. Stabilize first: stop risky changes, reduce load, disable a feature, fail over, or roll back only when the action is understood and authorized. Preserve evidence needed for diagnosis. Avoid speculative fixes that expand the blast radius.
3. Assign one owner per investigation/action and keep a record of decisions, commands, deploys, and observed results. Track recovery separately from root-cause analysis.
4. Communicate confirmed impact in plain language at the cadence appropriate to severity. Do not expose personal data, secrets, or unverified cause. Give support teams practical guidance.
5. Verify recovery through user-facing indicators and dependency health, not only a green process check. Continue monitoring for recurrence before closing.

## After recovery

Write a blameless review focused on system conditions and learning: impact/timeline, detection, response, contributing factors, what helped, and concrete follow-up actions with owners and dates. Separate urgent remediation from longer-term improvements. Track actions to completion and update runbooks/alerts.

## Deliverable

For preparation work, produce a concise playbook, role map, communication template, and exercise scenario. For an active incident, prioritize concise updates and concrete actions; do not invent access, impact, or root cause.
