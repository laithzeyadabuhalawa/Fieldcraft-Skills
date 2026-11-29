---
name: cache-compass
description: Select and implement a cache strategy by matching freshness, identity boundaries, invalidation, and failure behavior to the data.
metadata:
  category: data-engineering
---

# Cache Compass

Use a cache when it improves a measured or well-understood bottleneck. Define what can be stale, for whom, and how it becomes fresh before choosing a cache layer.

## Workflow

1. Identify the expensive read or computation, request pattern, current latency/cost, source of truth, and freshness expectation. Estimate whether caching will address the dominant cost.
2. Define the cache key from every input that affects the result, including tenant, permissions, locale, filters, and version where applicable. Never share personalized data under a key that omits identity or authorization context.
3. Choose client, CDN, application, or database caching based on data ownership and invalidation needs. Set TTLs from acceptable staleness; add event-based invalidation only when writes and cache updates can be made reliable.
4. Decide behavior when the cache is cold, stale, unavailable, or under stampede. Bound concurrent refreshes and timeouts. Do not let cache failure overwhelm the source of truth.
5. Keep sensitive or rapidly changing responses private unless the cache is correctly scoped. Define what can be deleted when a user or tenant loses access.
6. Instrument hit/miss, age, refresh failures, key cardinality, and source load. Test write-after-read, concurrent refresh, tenant isolation, and cache outage.
7. Compare end-to-end latency and origin load before/after; remove the cache if complexity exceeds its value.

## Deliverable

Describe cached data, key shape, staleness/invalidation policy, privacy boundary, outage behavior, metrics, and verification. Do not claim freshness guarantees stronger than the implementation provides.
