---
name: type-foundry
description: Create or refine a digital product’s typography system for clear hierarchy, consistent rhythm, and reliable rendering across languages and screens.
metadata:
  category: visual-design
---

# Type Foundry

Use typography to make content easier to scan and read while fitting the product’s brand, content, and language needs. A type system should be coherent, but it need not force every page into a rigid scale.

## Workflow

1. Inspect the current font files/imports, type tokens, component styles, content types, language/script coverage, and loading behavior. Identify brand constraints before proposing a replacement.
2. Map type roles: display/marketing, page and section headings, body, UI labels, metadata, numeric data, and code where relevant. Make hierarchy visible through a controlled combination of size, weight, line height, measure, and spacing.
3. Choose or retain fonts based on legibility, script coverage, available weights/styles, licensing/hosting context, variable font support, and loading cost. Test actual sample text, including accents, Arabic shaping, mixed-direction text, punctuation, numerals, and fallback behavior when those scripts are in scope. Do not assume that two fonts with similar names or brand narratives have compatible metrics.
4. Define a compact, usable scale and responsive behavior. Fluid sizing can use `clamp()` when it improves continuity; keep comfortable minimum and maximum sizes and avoid breaking dense controls. Specify line heights by role, use tabular numerals where aligned comparisons need them, and avoid forced tracking on scripts where it harms shaping or readability.
5. Load fonts responsibly: include only needed styles/subsets, use appropriate fallback stacks and display behavior, avoid unnecessary preloads, and preserve layout where font swaps change metrics. Confirm license terms from authoritative project/vendor materials when the user asks for font adoption.
6. Apply tokens consistently and review representative pages with real content at narrow and wide viewports, browser zoom, and supported languages.

## Principles

- Use the existing brand system unless the request permits changing it.
- Favor readable hierarchy over a mathematically perfect ratio. A type scale is a tool, not a requirement that every value be generated from one formula.
- Keep body copy comfortable at the user’s default zoom and avoid extremely light weights on complex or low-resolution displays.
- Ensure headings, labels, links, and data remain distinguishable without relying on size alone.

## Deliverable

Provide the chosen roles and tokens, font/loading decisions, files changed, and any language or browser conditions that need visual review. If font licensing or a target script cannot be verified from available information, state that clearly.
