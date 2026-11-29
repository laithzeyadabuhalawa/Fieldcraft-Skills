---
name: crafted-interface
description: Improve an existing product interface so its visual language feels coherent, intentional, and specific to the product. Use for a focused UI polish pass, not a rebrand or feature redesign.
metadata:
  category: visual-design
---

# Crafted Interface

Refine an existing interface while keeping its product purpose, established identity, and interaction model recognizable. Make specific improvements supported by the code and screen context; do not apply a generic “modern” style.

## Workflow

1. **Read the context.** Inspect the relevant page, shared components, theme tokens, copy, and nearby screens. Identify the primary user task and the strongest existing design choices. If a requested reference or brand asset is available, treat it as evidence.
2. **Find repeated friction.** Look for inconsistent spacing, type hierarchy, surface treatment, button and input variants, icon use, visual emphasis, content density, and unfinished states. Separate genuine inconsistencies from deliberate variation.
3. **Set a narrow direction.** State the few changes that will make the page more cohesive. Reuse existing tokens and components where they fit. Preserve brand colors, typography, layout, and voice unless the request explicitly opens them up for change.
4. **Make the changes in the project’s idiom.** Use its framework and component conventions. Prefer correcting shared primitives when that safely fixes multiple instances. Use the icon set already present; do not replace meaningful emoji or user content automatically.
5. **Review the rendered experience.** Check relevant screen sizes and interaction states when a preview is available. Look for regressions in hierarchy, contrast, focus visibility, clipping, and consistency with neighboring screens.

## Judgment

- Cohesion comes from repeated decisions, not from forcing every surface to look identical. Keep meaningful distinctions between primary actions, secondary actions, warnings, and content.
- Remove stock filler and vague marketing copy only where it weakens understanding. Preserve product terminology and a distinctive brand voice.
- Use decoration only when it reinforces meaning, hierarchy, or brand expression. Avoid adding gradients, blur, shadows, motion, or cards solely to make a screen seem “polished.”
- Do not add a dependency for a visual improvement that can be made with the project’s existing tools.
- Check focus and reduced-motion behavior when changing interactive styling or animation. A visual polish pass must not make the interface harder to use.

## Deliverable

Implement the requested polish when working in a codebase. Summarize the design direction, the main files or shared components changed, and any visible limitation you could not verify. For a review-only request, provide prioritized findings with concrete examples and suggested corrections.
