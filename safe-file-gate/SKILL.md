---
name: safe-file-gate
description: Design or improve a file-upload pipeline that validates, stores, processes, and serves user-provided files safely.
metadata:
  category: data-security
---

# Safe File Gate

Treat every uploaded file as untrusted input, even when the browser, extension, or declared MIME type claims it is safe. Design the entire lifecycle from request limits to later download and deletion.

## Workflow

1. Identify supported file types, user/tenant ownership, maximum sizes/counts, processing needs, retention, public/private visibility, and expected traffic. Inspect proxy, application, storage, and delivery paths.
2. Enforce request, file-count, and decompressed-size limits at the earliest practical layers. Stream large uploads where supported instead of buffering arbitrary bodies in memory. Validate extension, declared type, and file signature as complementary signals; no one check is sufficient.
3. Store new uploads in quarantine or an inaccessible private location until validation and required scanning/processing complete. Use opaque server-generated identifiers and enforce authorization when creating, listing, previewing, downloading, or deleting objects.
4. Treat parsers, archive extraction, image/document conversion, and preview generation as attack surfaces. Keep libraries updated, constrain CPU/memory/time, reject path traversal and archive bombs, and isolate risky processing when the threat model warrants it. Do not execute uploaded content.
5. Decide how to serve content safely: private authenticated delivery or scoped, expiring URLs where appropriate; correct content type and disposition; avoid serving active content from the application origin when risk warrants isolation. Define revocation and cache behavior for deleted or permission-changed files.
6. Minimize metadata exposure. Strip EXIF or other embedded data when appropriate to the product, but preserve originals only when users need them and retention/storage policy allows it. Malware scanning is a risk-based layer, not a substitute for validation and access control.
7. Test oversized, malformed, mismatched, duplicate, unauthorized cross-tenant, deleted, and parser-failure cases. Verify cleanup of abandoned/quarantined objects.

## Deliverable

Describe limits, validation, processing isolation, storage access model, retention/deletion behavior, and tests. Identify infrastructure controls that cannot be verified from application code alone.
