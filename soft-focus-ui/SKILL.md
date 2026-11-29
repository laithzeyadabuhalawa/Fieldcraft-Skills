---
name: soft-focus-ui
description: Improve the comfort and readability of a digital interface through careful contrast, typography, surfaces, spacing, and motion without imposing a new visual identity.
metadata:
  category: visual-design
---

# Soft Focus UI

Make interfaces easier to read and use over time. Comfort is contextual: respect the product’s visual identity, information density, user preferences, and accessibility needs rather than prescribing one palette or one screen brightness.

## Workflow

1. Inspect the target pages, theme tokens, content, interaction states, and supported devices. Identify whether the pain is readability, contrast, density, motion, glare, focus visibility, or a combination.
2. Review text and controls against their actual backgrounds. Use WCAG contrast criteria as a baseline for applicable content, and assess focus indicators, states that rely on color alone, text resizing, zoom, and readable content width. Automated contrast values do not replace checking the rendered state.
3. Improve hierarchy and rhythm with the current type and spacing system. Consider line length, line height, paragraph spacing, label clarity, and dense data. Use warm or cool neutrals only when they suit the brand and content; pure white and pure black are not automatically wrong.
4. Make motion purposeful and short enough to support feedback. Respect `prefers-reduced-motion`, avoid flashing or distracting repetition, and ensure that users can pause or stop content that moves for an extended period. Do not use motion as the only signal for state change.
5. Check light and dark themes, responsive breakpoints, hover/focus/pressed/disabled states, and representative long content. Preserve user settings and avoid a comfort change that reduces contrast or brand legibility elsewhere.

## Scope

This skill covers visual comfort and interaction feel. When the request is primarily about measured page speed, Core Web Vitals, bundles, or runtime bottlenecks, use a performance workflow and report comfort changes separately. When it is a broad accessibility audit, include the relevant accessibility workflow rather than treating comfort as full conformance.

## Deliverable

Implement focused improvements where code is available. Summarize the observed friction, the changes made, and the states or devices reviewed. For review-only work, provide prioritized findings with examples and practical alternatives.
