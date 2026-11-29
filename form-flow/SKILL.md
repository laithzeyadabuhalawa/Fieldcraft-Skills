---
name: form-flow
description: Design or improve forms so people can complete them confidently, recover from mistakes, and understand what happens to submitted information.
metadata:
  category: interaction-design
---

# Form Flow

Treat a form as a task with a clear purpose and outcome. Reduce avoidable effort while collecting only information the product genuinely needs.

## Workflow

1. Identify the user’s goal, required data, consequences of submission, conditional paths, and validation rules. Confirm which fields can be removed, deferred, or inferred from context.
2. Group related questions and choose control types that match the data. Label every field persistently; use examples as hints, not replacements for labels. Explain why sensitive or unusual information is needed.
3. Choose inline or submit-time validation based on when a rule can be evaluated without interrupting the user. Validate on the server even if the client provides faster feedback. Keep entered values on recoverable errors.
4. Make errors specific, actionable, and associated programmatically with the relevant field. Move focus or provide an error summary when a submission has multiple errors, without surprising the user. Preserve keyboard and screen-reader context.
5. Mark required/optional fields clearly, support autofill and appropriate input modes, and avoid arbitrary formatting restrictions. Ensure date, address, phone, and name inputs do not assume one locale where the product serves multiple regions.
6. Make submission state explicit: submitting, success, validation failure, network/server failure, and duplicate/retry behavior. Prevent accidental duplicate effects where needed. Confirm what was saved and what comes next.
7. Review on small screens, zoom, keyboard, and screen reader. Test invalid, partial, slow-network, and resubmission paths.

## Deliverable

Implement the form using existing design-system components when possible. Summarize reduced/retained fields, validation timing, error recovery, submission behavior, and accessibility checks. Do not imply legal or privacy compliance from form UX alone.
