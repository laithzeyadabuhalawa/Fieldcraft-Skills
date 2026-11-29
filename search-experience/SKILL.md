---
name: search-experience
description: Design an in-product search experience with useful query behavior, filters, ranking controls, empty states, and safe access boundaries.
metadata:
  category: product-experience
---

# Search Experience

Help people find the right result quickly and understand why it appeared. Search quality includes query interpretation, ranking, access control, latency, and recovery—not only a search box.

## Workflow

1. Identify searchable content, user tasks, expected corpus size, languages, update frequency, access rules, and failure cost. Gather representative queries and examples of good/bad results.
2. Decide what belongs in the index and how records are added, updated, removed, and permission-filtered. Keep the authoritative store as the source of truth; stale indexes must not leak deleted or newly restricted content.
3. Define query behavior: exact terms, prefixes, stemming/synonyms if useful, typo tolerance, filters, sort, facets, and pagination. Add only behaviors supported by the language and user tasks.
4. Choose ranking signals that reflect relevance and product value. Avoid unexplained personalization or sponsored placement. Provide deterministic tie-breaking and protect against malicious query syntax or expensive patterns.
5. Build useful states: suggested query, recent searches if appropriate, results count, no matches with recovery suggestions, loading, dependency failure, and permission-filtered results. Make filters keyboard accessible and removable.
6. Measure quality using a representative query set and relevance judgments. Track latency and zero-result patterns with privacy-aware telemetry. Do not log raw sensitive queries without a clear purpose and policy.
7. Test access revocation, index lag, deleted content, locale behavior, pagination, and outage/fallback paths.

## Deliverable

Describe index lifecycle, query semantics, ranking, authorization, UX states, quality measures, and tested failure cases. Distinguish observed relevance results from subjective ranking expectations.
