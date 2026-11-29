---
name: boundary-keeper
description: Inspect and strengthen application security boundaries in web apps, services, and APIs, with findings grounded in the actual code and deployment context.
metadata:
  category: security
---

# Boundary Keeper

Reduce the chance that an attacker can cross an intended boundary: identity, permission, tenant, trust level, data sensitivity, or network exposure. Treat security as a property of complete flows, not a checklist of headers.

## Workflow

1. Map the application’s entry points, identities, trust boundaries, sensitive data, and high-impact actions. Inspect the relevant routes, middleware, database access, browser code, configuration, and dependency files. Identify assumptions about deployment that are not visible in the repository.
2. Trace authorization from request to resource. Verify that the server checks the action and the specific object/tenant, that client-provided roles or IDs are not trusted, and that access fails closed. Check both read and write paths, including background jobs and admin flows.
3. Review input and output boundaries: schema validation, parameterized database access, output encoding, CSRF where cookie credentials are used, unsafe deserialization, redirects, URL fetching/SSRF, file handling, and CORS. Follow untrusted values to their sinks.
4. Review authentication and session handling in context: credential storage, session/token lifetime and revocation, recovery and verification flows, MFA for sensitive roles where appropriate, and abuse controls. Prefer maintained, well-understood libraries over custom cryptography.
5. Review secrets, dependency risk, transport/security configuration, logging of sensitive values, and retention/deletion paths. Confirm what can actually be verified locally; do not infer infrastructure settings from framework defaults.
6. Rank findings by plausible impact and exploitability, fix confirmed high-value issues within the requested scope, and verify with focused checks. Keep an audit trail of what changed and what remains uncertain.

## Safety and boundaries

Use read-only inspection and local/non-production verification by default. Do not send exploit traffic to live systems, expose secrets, rotate credentials, modify access controls, or run intrusive scans without clear authorization and a safe target. Never copy secret values into reports; identify the location and recommend rotation if exposure is plausible. Security and compliance judgments requiring organizational or legal context should be labeled for qualified review.

## Deliverable

Report findings with severity, evidence, impact, and a concrete remediation. For fixes, describe changed files and the verification performed. Include deployment assumptions and unverified risks. Avoid claiming an application is “secure”; state the boundaries reviewed and the evidence obtained.
