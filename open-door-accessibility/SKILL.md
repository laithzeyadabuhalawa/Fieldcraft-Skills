---
name: open-door-accessibility
description: Audit and improve the accessibility of a web or app experience, covering semantics, keyboard use, assistive technology, contrast, motion, and forms.
metadata:
  category: accessibility
---

# Open Door Accessibility

Make the requested experience work for people with different ways of seeing, hearing, moving, and understanding. Combine automated checks with manual evaluation; no single score or scanner proves accessibility.

## Workflow

1. Identify the target journey, platform, framework, and applicable accessibility target if the user has one. Inspect rendered pages and code. State what tools, browsers, and assistive technologies are available.
2. Check structure and names: landmarks, heading hierarchy, native buttons/links/forms, labels, instructions, table headers, image alternatives, accessible names, and status/error announcements. Prefer native HTML semantics over recreating them with ARIA.
3. Complete the core journey with keyboard only. Check logical focus order, visible focus, skip navigation when useful, operation of menus/dialogs/comboboxes, escape/close behavior, and focus restoration. Check there is no keyboard trap.
4. Test the rendered experience with representative screen-reader/browser combinations when available. Inspect announcements, relationships, dynamic updates, modal behavior, and content order. Check zoom/text resizing, reflow, contrast, non-color cues, and reduced motion.
5. Run an automated accessibility tool on representative states. Treat results as leads: reproduce each issue, remove false positives with evidence, and look for gaps the tool cannot detect. Fix issues by user impact and frequency; prefer shared component fixes.
6. Re-run the same checks after changes and add regression coverage where the project supports it.

## Prioritization

Fix blockers in primary flows first, especially inaccessible names, keyboard-inoperable actions, lost focus, unreadable content, and form errors that cannot be found or corrected. Do not add ARIA attributes unless they provide a needed semantic or state that native markup cannot supply. Follow the project’s stated standard and version; do not claim legal compliance from a scan or partial review.

## Deliverable

For a review, provide findings with affected users, exact page/component and state, reproducible steps, severity, and a fix direction. For implementation work, make focused fixes and report manual and automated verification separately, including which assistive technology combinations were not checked.
