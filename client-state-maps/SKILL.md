---
name: client-state-maps
description: Model frontend interaction state for complex forms, dialogs, async workflows, and multi-step product experiences.
metadata:
  category: interface-engineering
---

# Client State Maps

Make interface state explicit when multiple steps, asynchronous actions, or failure paths make scattered booleans hard to reason about. State modeling should clarify possible behavior, not add a framework for a simple toggle.

## Workflow

1. List the user-visible states, events, side effects, and rules for entering/leaving each state. Include loading, success, validation failure, network failure, cancellation, retry, and stale response behavior where applicable.
2. Draw a compact state diagram or transition table. Identify impossible combinations, such as success and loading at once, and represent them so the implementation cannot enter those combinations accidentally.
3. Separate server state, local interaction state, and derived display state. Avoid copying server data into multiple unsynchronized stores. Cancel or ignore outdated requests when the user changes context.
4. Keep side effects tied to explicit transitions or well-defined handlers. Ensure retries are safe, duplicate submissions are controlled, and navigation/unmount behavior does not lose meaningful progress.
5. Preserve keyboard focus and accessible announcements when dialogs, errors, or async results change the page. Make back, close, and escape behavior intentional.
6. Implement in the project’s existing state pattern. Add tests for key transitions and invariants, not every possible path permutation.
7. Exercise delayed responses, rejected requests, double activation, route changes, and recovery in a representative UI.

## Deliverable

Show the state model, key invariants, code changes, and scenarios checked. Explain any persistence or synchronization choice and note race conditions that are intentionally handled.
