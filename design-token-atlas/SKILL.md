---
name: design-token-atlas
description: Create, document, or rationalize design tokens that connect product decisions to reusable colors, type, spacing, surfaces, and motion.
metadata:
  category: design-systems
---

# Design Token Atlas

Create a vocabulary of design decisions that teams can use consistently across components and themes. Tokens should express intent and reduce duplication without hiding every value behind unnecessary indirection.

## Workflow

1. Inventory current CSS variables, theme files, component styles, design source, and repeated values. Identify platform/framework constraints and whether tokens must be shared with another tool.
2. Group decisions by role: color, typography, spacing, sizing, border, elevation, motion, and component-specific aliases when justified. Separate raw palette values from semantic intent (for example, text-primary, surface-raised, action-danger).
3. Build semantic aliases around actual interface states and themes. Check contrast and state distinction in rendered use. Avoid naming tokens by one current component if they are meant for broader reuse.
4. Keep the system small enough to understand. Consolidate true duplicates, preserve meaningful variants, and leave isolated values local when tokenizing them would create ceremony without reuse.
5. Define theme behavior and fallback. Ensure tokens resolve correctly in light/dark/high-contrast or brand themes as required. Document which values are stable foundations and which are component-level decisions.
6. Migrate incrementally. Replace repeated literals in shared primitives first, compare rendered output, and remove old tokens only after references are gone. Avoid a mass rename that obscures visual changes or creates unsupported aliases.
7. Add documentation or examples only where they help contributors choose the right semantic token. Validate contrast and responsive modes after changes.

## Deliverable

Provide the token groups and naming logic, mapping from old to new tokens when relevant, files changed, and visual/theme verification. Keep the project’s chosen design-token interchange format if one already exists; do not force a format without a consumer.
