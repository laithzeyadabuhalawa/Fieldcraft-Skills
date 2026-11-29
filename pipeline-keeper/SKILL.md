---
name: pipeline-keeper
description: Design or improve a build and delivery pipeline that gives fast, trustworthy feedback and deploys artifacts safely.
metadata:
  category: release-engineering
---

# Pipeline Keeper

Make the path from change to artifact understandable and repeatable. Optimize for trustworthy feedback and recovery, not for the longest list of CI jobs.

## Workflow

1. Map repository triggers, build artifacts, checks, environments, deployment approvals, credentials, and current bottlenecks. Identify which branch or tag is allowed to deploy.
2. Keep checks proportional to change risk. Run quick static/format/schema validation early, focused tests next, and heavier integration or end-to-end checks where they prove a meaningful boundary. Avoid duplicating slow checks without a reason.
3. Make builds reproducible and artifacts immutable between verification and deployment. Pin or constrain toolchains and dependencies according to project policy; record source revision and useful provenance.
4. Limit credentials to the job and environment that need them. Prefer short-lived identity where supported, mask outputs, and avoid running untrusted pull-request code with privileged secrets.
5. Define cache keys from relevant dependency inputs. Treat caches as performance hints, not as authoritative build outputs. Ensure a cache miss still produces a correct build.
6. Make deployments observable and recoverable: environment-specific config, health signals, staged exposure or approval where appropriate, stop conditions, and rollback/forward-recovery path.
7. Keep workflow permissions minimal. Review action versions and sources, and update them through the repository’s normal dependency process.
8. Explain failures clearly and retain only artifacts/logs needed for diagnosis and audit, with privacy-aware retention.

## Deliverable

Provide a pipeline map or change summary, trust/permission choices, artifact flow, failure behavior, and verification. Do not claim a deploy completed unless the environment reports success.
