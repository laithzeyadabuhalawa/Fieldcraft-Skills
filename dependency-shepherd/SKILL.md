---
name: dependency-shepherd
description: Maintain software dependencies safely by assessing update risk, security advisories, compatibility, licensing, and reproducible builds.
metadata:
  category: software-maintenance
---

# Dependency Shepherd

Keep dependencies current enough to reduce security and maintenance risk without treating every update as a routine blind upgrade.

## Workflow

1. Inspect package manifests, lockfiles, supported runtime versions, dependency ownership, release cadence, and current update/security tooling. Confirm the repository’s versioning and review policy.
2. Identify the reason for an update: vulnerability, compatibility, bug fix, feature need, end-of-life, or routine maintenance. Verify advisories and supported versions from the package’s primary source and the relevant security database.
3. Review the full dependency path, including transitive dependencies, peer constraints, native binaries, generated files, and license notices. Do not infer reachability or impact from a scanner label alone.
4. Update the smallest necessary set. Preserve reproducible lockfile changes and avoid broad version-range changes that silently expand future install behavior.
5. Read release notes for breaking changes and migration steps. Check runtime/toolchain support, configuration changes, security defaults, and behavior changes.
6. Run project checks that exercise the affected integration. For security fixes, verify the vulnerable version is removed from the resolved dependency tree and consider whether a secret, artifact, or deployed image also needs rotation/rebuild.
7. Record intentional pins, incompatible updates, and a review date. Avoid leaving a high-risk dependency unsupported without an owner.

## Guardrails

Do not paste private advisory details or secret registry credentials into public reports. Do not claim “secure” because a scanner is clean; scanners have coverage and reachability limits.

## Deliverable

Summarize the reason, packages and lockfile changes, compatibility evidence, checks performed, and unresolved upgrade risk. Link primary advisories or release notes when external facts informed the decision.
