---
name: tenant-guard
description: Audit or implement tenant isolation across application queries, caches, jobs, files, exports, and administrative paths.
metadata:
  category: security
---

# Tenant Guard

Make tenant boundaries explicit and enforce them on every path that reads or changes tenant-owned resources. A tenant identifier supplied by a client is a selector, not proof of access.

## Workflow

1. Map tenant-owned entities, global/shared entities, tenant identity resolution, roles, service accounts, and cross-tenant administrative operations.
2. Trace each request from identity to tenant scope. Verify the server resolves allowed tenant membership and applies it in database queries and writes. Check nested resources, bulk operations, search, exports, and object-storage access.
3. Review asynchronous paths: queued jobs, scheduled tasks, webhook handlers, caches, notifications, and analytics. Ensure payloads bind to the correct tenant and cannot be replayed in another scope.
4. Inspect database constraints and query helpers. Consider row-level security or equivalent defense in depth where supported, with explicit connection/session context and tests against context leakage in pooled connections.
5. Test cross-tenant IDs, missing tenant context, role changes, cache-key collisions, job replay, file URL guessing, and administrative exceptions. Prefer automated negative tests for each critical boundary.
6. Log security-relevant access with safe tenant identifiers and correlation data. Avoid logging tenant secrets or unnecessary personal information.
7. Review migration and support procedures for accidental broad access.

## Guardrails

Never rely on frontend filtering or obscurity of IDs. Avoid “admin bypass” behavior without auditable authorization. Do not use production customer data to construct cross-tenant tests.

## Deliverable

Provide a data-flow map, findings/fixes, negative test cases, and any infrastructure assumptions such as database policy configuration that could not be verified.
