---
name: swift-listing
description: Design or improve a searchable, filterable, paginated data listing with efficient queries and clear loading, empty, and error behavior.
metadata:
  category: data-experience
---

# Swift Listing

Build list and table experiences that remain understandable as data volume grows. Choose the data, API, and rendering strategy from the actual access patterns and expected scale.

## Workflow

1. Establish the row fields, filters, sort order, relationships, user permissions, update frequency, approximate volume, and expected interaction. Read the existing schema and request path before proposing indexes or caches.
2. Define stable ordering. Add a unique tie-breaker to sort keys so adjacent pages do not repeat or lose rows as data changes. Use offset pagination for modest datasets when its cost is acceptable; consider cursor pagination when deep pages or frequent updates make offsets expensive. Keep filtering and authorization on the server.
3. Return only fields the view needs. Batch or eager-load related data based on query plans; avoid per-row database calls. Add indexes that support measured or expected filter/sort combinations, not every referenced column automatically. Consider the write and storage cost of each index.
4. Give the API a bounded page size and a clear response contract. Include totals only when they are needed and affordable; otherwise use `has_more` or cursor metadata. Validate filters and sort fields against an allowlist. Scope cached data by tenant and authorization context, and define invalidation before adding a cache.
5. Build the interface around explicit states: initial load, refresh/page transition, populated, no matches, no records yet, and recoverable failure. Keep useful context during refresh where appropriate. Provide accessible sort/filter controls and maintain the user’s position when practical.
6. Tune images and row rendering to the content. Reserve image dimensions, request suitable sizes and formats supported by the stack, defer below-the-fold work, and virtualize only when measured DOM/rendering cost justifies it.

## Verification

Inspect the generated SQL or ORM queries and query count for a realistic page. Use the database’s query plan tooling on representative data; verify that latency and rows scanned make sense, not merely that an index appears. Confirm bounds and authorization server-side, stable pagination, cache behavior if present, and all visible states. Measure with a representative device/network profile when performance is part of the request.

## Deliverable

Implement the listing using project conventions and report the pagination choice, important query/index decisions, state behavior, and verification evidence. Call out any unknown data volume or production-only metric as an assumption rather than presenting it as proven.
