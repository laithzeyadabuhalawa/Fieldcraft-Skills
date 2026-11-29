---
name: visual-regression
description: Set up or improve visual regression checks that catch meaningful interface changes without drowning teams in flaky screenshot diffs.
metadata:
  category: software-quality
---

# Visual Regression

Use screenshots to catch unintended rendering changes in important interface states. A screenshot diff is a signal to review, not proof that the change is wrong.

## Workflow

1. Identify critical routes, supported browsers/viewports, themes, localization, and state variants that matter. Keep the initial set small and high-value.
2. Make the capture environment repeatable: deterministic data, fixed time, stable fonts/assets, controlled viewport, disabled or settled animations, and known browser version. Avoid production personal data.
3. Capture meaningful states, including menus/dialogs/errors when they are important. Ensure screenshot tests wait for application readiness rather than arbitrary long sleeps.
4. Choose a diff tolerance that catches layout/color regressions without reacting to harmless antialiasing or platform font variation. Mask only genuinely nondeterministic regions and document why.
5. Review diffs in context. Update baselines only when the rendered change is intentional and approved; do not blindly accept all snapshots after a refactor.
6. Keep test ownership and artifact retention clear. Avoid storing sensitive screen content or excessive screenshot artifacts.
7. Combine visual checks with semantic/accessibility checks; screenshots cannot validate names, keyboard behavior, or correct underlying data.

## Deliverable

List routes/states/viewports covered, repeatability controls, diff policy, and known blind spots. For a new setup, use the project’s existing browser-test tooling where possible.
