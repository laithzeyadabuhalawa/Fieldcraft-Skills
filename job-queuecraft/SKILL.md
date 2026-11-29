---
name: job-queuecraft
description: Design or improve asynchronous and scheduled work with safe retries, idempotent effects, observability, and graceful failure handling.
metadata:
  category: background-work
---

# Job Queuecraft

Move work off a request path when it is slow, retryable, scheduled, or independently scalable. A queue does not guarantee exactly-once execution; design for duplicate delivery and partial failure.

## Workflow

1. Identify the job’s trigger, expected volume, latency requirement, payload sensitivity/size, side effects, ordering needs, and acceptable delay. Check whether a queue already exists and how workers are deployed.
2. Define a minimal, versionable payload. Prefer stable identifiers and re-fetch current authoritative data when appropriate. Avoid secrets and large object snapshots in messages. Define what happens if the referenced object was deleted or changed.
3. Make side effects idempotent using durable keys, unique constraints, transactional outbox/inbox patterns, or provider idempotency support as appropriate. Make the boundary between database commit and enqueue visible; do not silently lose work on process crashes.
4. Set bounded retries with backoff and jitter for transient failures. Distinguish permanent validation/configuration errors from transient dependency failures. Define dead-letter handling and replay safety; do not retry non-idempotent effects blindly.
5. Control concurrency and rate to protect dependencies. Add timeouts, cancellation/shutdown behavior, per-job progress where useful, and explicit scheduling/timezone rules. Avoid duplicate schedulers or overlapping runs unless the job is designed for it.
6. Instrument enqueue delay, queue depth/age, attempt count, duration, success/failure, and dead-letter volume. Alert on user-impacting backlog, not just raw message count.
7. Test duplicate delivery, worker crash, timeout, dependency outage, retry exhaustion, and deployment with old/new payload versions.

## Deliverable

Describe the job lifecycle, idempotency key/effect boundary, retry and replay policy, capacity controls, monitoring, and tests. Mark external provider behavior or queue guarantees that were not verified.
