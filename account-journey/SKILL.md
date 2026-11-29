---
name: account-journey
description: Design, audit, or implement secure account flows including registration, sign-in, verification, recovery, sessions, MFA, and account removal.
metadata:
  category: identity
---

# Account Journey

Build account experiences that are secure, understandable, and recoverable. Treat authentication and authorization as different concerns: proving identity does not grant every action.

## Map the lifecycle

Inspect the identity provider or current implementation, account model, session storage, high-risk roles, and user requirements. Map only the flows the product needs: registration/invitation, sign-in, email/phone verification, recovery, MFA/enrollment/reset, session renewal/revocation, identity changes, deactivation/deletion, and support/admin access.

## Design and implementation

- Prefer a maintained identity provider or framework-supported authentication primitives over custom password/token cryptography. Never store plaintext passwords; use the stack’s recommended password hashing or delegate credentials to a trusted provider.
- Protect sessions using the platform’s secure mechanisms. For cookies, review Secure, HttpOnly, SameSite, domain/path scope, expiry, rotation, and CSRF risk together. For token systems, consider storage exposure, audience/scope, expiry, refresh rotation, revocation, and device/session visibility.
- Verify authorization on the server for every resource and action, including tenant boundaries and background operations. Never treat client-hidden controls as authorization.
- Make recovery tokens random, short-lived, single-use, and invalidated after successful use. Do not reveal whether an account exists through inconsistent public responses; preserve a usable next step.
- Rate-limit and monitor credential guessing, recovery abuse, verification spam, and MFA attacks. Balance throttling with accessible recovery; avoid permanent lockout policies that let attackers deny service to a victim.
- Require stronger verification for sensitive account changes where warranted. Notify users of important security events without leaking credentials or exposing an account to attacker-controlled destinations.
- Make deletion and deactivation semantics explicit. Revoke sessions, handle owned/shared data and retention obligations, and avoid promising immediate erasure when asynchronous work or legal retention applies.

## Verification

Test normal, expired, replayed, cross-account, and unauthorized paths. Check session rotation/revocation and permission enforcement on the server. Exercise accessible keyboard and error states. Keep tests in local/staging environments; do not run credential attacks against real user accounts.

## Deliverable

Describe the flows implemented, server-side protections, user feedback, and verification. Note identity-provider settings or policy decisions that require access beyond the codebase.
