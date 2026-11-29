---
name: container-craft
description: Build or review container images and local container workflows for predictable builds, smaller attack surface, and safe runtime behavior.
metadata:
  category: platform-engineering
---

# Container Craft

Make containers reproducible, understandable, and appropriate for how they run. A container image is part of the software supply chain and should be treated as a deployable artifact.

## Workflow

1. Inspect the application runtime, build system, existing image, deployment platform, required files, and local development needs. Separate development tooling from production runtime.
2. Use a supported base image appropriate to the runtime and architecture. Pin reproducibly according to the project’s update policy; provide a regular path to security updates rather than freezing forever.
3. Use multi-stage builds where they materially exclude compilers, test tools, and source artifacts from the final image. Copy only required runtime files and use a suitable ignore file to prevent secrets and large local state from entering the build context.
4. Run as a non-root user when compatible. Set ownership/permissions deliberately, handle writable paths, signals, graceful shutdown, and health/readiness in a platform-appropriate way.
5. Avoid embedding credentials or environment-specific configuration in the image. Define required settings and safe defaults; never bake private keys, tokens, or production data into layers.
6. Consider resource limits, filesystem needs, architecture, ports, and outbound network behavior. Keep the entrypoint predictable and avoid shell tricks that swallow process signals.
7. Build and run locally with representative configuration. Inspect image size and layers, verify the process identity, test shutdown and health behavior, and scan using existing approved tooling.

## Deliverable

Provide the image/build changes, runtime assumptions, security tradeoffs, build/run commands, and evidence checked. Note base-image lifecycle or deployment settings that need platform-owner follow-up.
