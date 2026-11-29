---
name: cloud-cost-sense
description: Find avoidable cloud and service costs by connecting billing signals to product usage, architecture, reliability, and ownership.
metadata:
  category: operations
---

# Cloud Cost Sense

Reduce waste without creating hidden reliability or user-experience costs. Optimize measured spend in context of workload, service value, and recovery requirements.

## Workflow

1. Define the systems, environments, time window, currency, and product workload being reviewed. Identify billing exports, budgets, tags, and cost owners available.
2. Group spend by service, environment, tenant/product area, and unit of usage where possible. Separate baseline, growth, one-off, and unexpected charges. Check for missing attribution before recommending changes.
3. Look for high-confidence opportunities: idle nonproduction resources, oversized always-on compute, excessive logs/metrics retention, duplicate storage, unbounded egress, inefficient queries, or cache/queue use that costs more than it saves.
4. For each option estimate savings, implementation effort, operational risk, latency/capacity impact, data retention effect, and reversibility. Consider reserved commitments only when demand is predictable and the owner understands the lock-in.
5. Confirm with service owners before changing production capacity, retention, redundancy, or backup settings. Do not “save money” by silently removing disaster recovery or security controls.
6. Add budgets or anomaly alerts tied to owners and response steps. Review cost per meaningful unit, not only total monthly spend.
7. Verify savings after changes against a comparable workload and period; account for seasonality and growth.

## Deliverable

Provide current spend signals, prioritized options with confidence and tradeoffs, owner, and a measurement plan. Mark estimates separately from billing facts and avoid claiming savings before they appear in observed usage.
