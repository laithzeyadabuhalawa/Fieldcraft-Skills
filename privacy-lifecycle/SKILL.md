---
name: privacy-lifecycle
description: Map personal data through collection, use, access, retention, export, and deletion so product behavior matches privacy commitments.
metadata:
  category: privacy
---

# Privacy Lifecycle

Understand what data exists, why it is needed, where it goes, and how it stops being used. This is an engineering and product workflow, not legal advice or a compliance certification.

## Workflow

1. Inventory data fields and inferred identifiers across databases, files, logs, analytics, support tools, vendors, backups, and derived datasets. Record the source, purpose, sensitivity, owner, and access path.
2. Check necessity and minimization. Remove fields or collection points with no current purpose. Avoid collecting sensitive data “just in case.”
3. Map lifecycle transitions: collection, consent or other policy basis as determined by the organization, use/sharing, correction, access/export, retention, deletion, backup expiry, and legal hold where applicable.
4. Trace user requests through related records, caches, queues, search indexes, analytics, and third-party processors. Define deletion propagation, retry behavior, proof of completion, and what must be retained under organizational policy.
5. Minimize data in logs, events, and URLs. Use access controls, audit trails, retention jobs, and secure deletion appropriate to each storage system.
6. Test with synthetic records representing relationships and external integrations. Verify that deleted or restricted data is not reintroduced by delayed jobs, restore procedures, or stale caches.
7. Review the inventory when data sources, product purposes, or vendors change.

## Guardrails

Retention and user rights depend on jurisdiction, contract, and product context. Escalate policy interpretation to the organization’s privacy/legal owner. Do not promise erasure of backups or third-party data unless the system can demonstrate it.

## Deliverable

Provide a data map, purpose and retention decisions, deletion/export flow, verification evidence, and unresolved policy questions. Avoid including personal data in the report.
