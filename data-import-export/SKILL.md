---
name: data-import-export
description: Design reliable data import and export workflows with validation, previews, privacy controls, resumability, and clear error handling.
metadata:
  category: data-engineering
---

# Data Import and Export

Help people move data without corrupting records, leaking information, or leaving them confused about partial results. Import and export are workflows with authorization, validation, and recovery requirements.

## Import workflow

1. Define supported formats, size/row limits, ownership, duplicate behavior, and whether imports are atomic or partially applied.
2. Parse files defensively with bounded memory and time. Validate schema, encoding, types, references, and business rules on the server. Reject formulas or active content where exported files could be opened by spreadsheet software.
3. Preview proposed changes when the impact is significant. Show row-level errors with stable identifiers and correction guidance; avoid returning sensitive values in error reports.
4. Make large imports resumable and observable. Use a job with progress, cancellation policy, deduplication, and a clear partial-failure contract. Avoid holding long database transactions for huge files.

## Export workflow

1. Check authorization at export creation and again at download when appropriate. Scope every row to the requester’s tenant and current permissions.
2. Include only requested fields, define time zones and locale formatting, and escape values safely for the target format.
3. Protect generated files with private storage, limited access/expiry where appropriate, retention cleanup, and audit logging for sensitive exports.
4. Explain whether export reflects a point-in-time snapshot or data as processing proceeds.

## Verification

Test malformed/oversized input, duplicate rows, partial failure, permission loss, cross-tenant access, cancellation, retries, and cleanup. Keep test data synthetic.

## Deliverable

Document formats, limits, atomicity/partial-result behavior, privacy controls, job lifecycle, and user feedback. State what was verified with representative data volume.
