---
name: offline-weave
description: Add deliberate offline and reconnect behavior to a web application, including cache policy, queued actions, conflicts, and updates.
metadata:
  category: web-platform
---

# Offline Weave

Offline support is a product promise about which screens and actions work without a network. Define that promise before adding a service worker or caching strategy.

## Workflow

1. Identify the important offline tasks, supported browsers/devices, data sensitivity, freshness requirements, and what should happen when queued work reconnects. Separate read-only access from actions that change shared state.
2. Choose a cache strategy by resource. Static versioned assets can often be cached aggressively; public data may use bounded freshness; personalized or sensitive responses need careful isolation and may need no persistent cache. Do not cache every response with one broad rule.
3. Provide an honest connection and freshness state. Distinguish “available offline,” “saved locally,” “pending sync,” and “synced.” Let users understand which actions are delayed and what data may be stale.
4. Queue writes only when the product can safely replay them. Include durable operation identifiers, idempotent server handling, ordering/dependency rules, expiry, and conflict resolution. Do not silently overwrite another user’s change. Keep local queues resilient to tab/browser termination where the platform supports it.
5. Plan service-worker versioning and update behavior. Avoid leaving users indefinitely on mixed old/new assets; offer a clear update/reload path when safe. Make failures recoverable and retain a way to disable a broken cache release.
6. Test first visit offline, repeat visit, stale content, failed sync, duplicate replay, multi-tab use, logout/account switching, storage pressure, app update, and reconnect. Verify that private data is not shown to the next user of a shared device.

## Deliverable

State exactly what works offline, cache and freshness rules, queued-write semantics, conflict behavior, and tested browser conditions. Do not call an application “offline-first” if it only caches its shell.
