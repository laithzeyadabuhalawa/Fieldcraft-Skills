---
name: contract-harbor
description: Design, document, or evolve an HTTP API contract with clear resources, validation, errors, security, and compatibility behavior.
metadata:
  category: api-design
---

# Contract Harbor

Make APIs predictable for both clients and maintainers. Start from user/client tasks and existing compatibility needs, then define behavior that can be tested.

## Workflow

1. Inspect existing routes, schemas, generated documentation, clients, authentication, and versioning policy. Identify whether the API is public, internal, or used by mobile clients that cannot update immediately.
2. Define resources and operations with consistent naming, HTTP semantics, content types, and authorization rules. Use safe methods for reads and appropriate idempotent semantics for retries. Make destructive actions explicit.
3. Specify request validation, required/optional fields, defaults, bounds, unknown-field behavior, and pagination/filter/sort rules. Validate all inputs server-side; do not expose database internals as the public schema.
4. Define response shapes and errors consistently. Include machine-readable error codes and safe human-readable messages; do not leak stack traces or secrets. Decide how partial success, conflicts, rate limits, and validation errors are represented.
5. Consider concurrency, idempotency keys for retryable non-idempotent operations, ETags/conditional updates where useful, timeouts, rate limits, and version evolution. Add idempotency only with a clear key scope, retention, and replay result model.
6. Update the authoritative schema/docs and generate or validate examples where the project supports it. Add contract tests for compatibility and critical error cases.

## Compatibility

Prefer additive changes when existing clients may depend on the contract. Treat field removal, semantic changes, enum restrictions, and authentication changes as breaking unless proven otherwise. Use explicit versioning or deprecation policy appropriate to the API; do not introduce a new version scheme just for appearance.

## Deliverable

Provide the contract or code changes, compatibility impact, auth/error/pagination decisions, and verification evidence. State whether documentation is generated from code or maintained separately and keep the two aligned.
