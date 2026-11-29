---
name: lingua-layout
description: Localize an interface for additional languages and scripts, including right-to-left layout, pluralization, locale formatting, and mixed-direction content.
metadata:
  category: localization
---

# Lingua Layout

Make a localized experience feel native to each supported language without breaking the source language or product behavior. Translation, locale formatting, and layout direction are related but distinct concerns.

## Workflow

1. Identify supported locales, source language, routing and fallback rules, user language preference, and any translation workflow. Inspect the framework’s internationalization support before adding custom plumbing.
2. Find hard-coded user-facing strings, concatenated sentences, locale-sensitive date/number/currency formatting, and assumptions about text length or grammatical order. Move strings into the project’s message system and use placeholders/plural/select rules instead of sentence fragments. Avoid acting as translator when no translation was requested or qualified copy is required.
3. Use locale-aware formatting APIs and explicit time-zone behavior. Keep storage formats independent from display locale. Verify plural rules with representative counts for each locale rather than assuming English singular/plural.
4. Apply direction at the document or component boundary based on locale. Prefer CSS logical properties such as margin-inline and inset-inline for directional layout. Isolate bidirectional user-generated values such as identifiers, emails, URLs, and numbers where needed. Flip directional icons only when their meaning is directional.
5. Check font coverage, shaping, fallback, line breaks, truncation, and mixed-script rendering. Test Arabic with actual Arabic content and mixed Arabic/Latin values; setting the page to RTL alone is not a full RTL implementation.
6. Test all supported locales for overflow, flexible controls, tables, dialogs, menus, punctuation, and page metadata/alternate URLs where public localized pages are indexed.

## Guardrails

Keep message IDs stable and meaningful. Do not assemble sentences by concatenating translated fragments. Do not change stored business values or timezone semantics just to match one display locale. Preserve a user’s explicit language choice according to product policy.

## Deliverable

List the locale behaviors covered, files/messages changed, and representative locale checks performed. Note untranslated or linguistically unreviewed text clearly; machine-generated translations should not be presented as human-reviewed.
