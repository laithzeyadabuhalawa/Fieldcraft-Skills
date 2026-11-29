---
name: responsive-composition
description: Adapt a product interface to different viewport sizes, input methods, content lengths, and user settings without losing task clarity.
metadata:
  category: interface-engineering
---

# Responsive Composition

Responsive design is more than shrinking desktop components. Keep the user’s task clear as available space, input method, content, and settings change.

## Workflow

1. Identify the supported journeys, actual content, viewport range, primary input methods, orientation needs, and existing breakpoints. Inspect designs and implementation at intermediate widths, not only named device presets.
2. Let layout respond to content and available space. Choose breakpoints where the composition fails, not from a device list. Use flexible tracks, intrinsic sizing, wrapping, and sensible max-widths before accumulating one-off overrides.
3. Decide which content can reflow, scroll, collapse, or move. Preserve reading and interaction order. Do not hide essential actions or information simply because the screen is narrow.
4. Adapt complex components deliberately: tables may need selected columns, a card/list transformation, or labeled horizontal scrolling; navigation needs clear expanded state and keyboard operation; dialogs must fit and remain usable at zoom.
5. Check touch targets and spacing for touch without making desktop pointer interactions awkward. Support keyboard, focus visibility, hover alternatives, text zoom, orientation, and reduced motion. Avoid relying on hover alone.
6. Test representative short and long content, translated strings, validation errors, loading states, and user settings. Check overflow, sticky content, virtual keyboard behavior, and scroll/focus interactions.

## Deliverable

Implement responsive behavior with the project’s design system. Report the content/interaction rules at narrow widths and the viewports, input methods, and states reviewed. Distinguish visual review from automated layout tests.
