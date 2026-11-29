---
name: component-foundry
description: Design or implement reusable interface components with clear responsibilities, accessible behavior, composable APIs, and reliable states.
metadata:
  category: interface-engineering
---

# Component Foundry

Create components that make common product patterns easier to implement consistently. Reuse is useful when behavior or meaning is shared; avoid abstractions that only hide a small amount of markup.

## Workflow

1. Inspect nearby components, design tokens, framework conventions, and how consumers compose existing patterns. Identify the repeated behavior and user-facing contract before extracting code.
2. Define the component’s purpose, supported variants, required data, events, and ownership. Keep business rules at the level that owns them; keep presentational components independent of unrelated global state.
3. Use semantic native elements where possible. Define accessible names, keyboard behavior, focus management, loading/disabled/error states, and responsive constraints as part of the API, not as undocumented consumer work.
4. Keep props and slots composable. Prefer a few meaningful variants over boolean combinations that create contradictory states. Use sensible defaults and make invalid combinations difficult to express.
5. Apply existing tokens and shared primitives. Avoid introducing a second styling system or adding a dependency for a component the project can build with current tools.
6. Add examples or stories for important variants and edge states if the project has a component catalog. Include a regression check at the appropriate layer.
7. Migrate one or two real consumers and inspect behavior before broad replacement. Remove the abstraction if it makes actual use less clear.

## Deliverable

Describe the component contract, accessibility and state behavior, representative consumers, and verification. Document intentional limitations so callers do not mistake unsupported behavior for a bug.
