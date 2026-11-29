---
name: web-vitals-lab
description: Diagnose and improve frontend loading, responsiveness, and visual stability using field data, lab tools, and focused code changes.
metadata:
  category: performance
---

# Web Vitals Lab

Improve real user-perceived performance by finding the dominant bottleneck before changing code. Separate lab measurements from field measurements; they answer different questions.

## Workflow

1. Define affected pages, devices, networks, user populations, and the target outcome. Inspect existing real-user monitoring and synthetic tests. Use current authoritative Web Vitals documentation for metric definitions and passing thresholds rather than relying on remembered values.
2. Capture a repeatable baseline. Record the page/build, viewport, device or CPU/network profile, cache state, route, and measurement tool. Compare field distributions by device/route when data is available; do not treat a single Lighthouse run as proof of production performance.
3. Find the dominant cause: server response, render-blocking resources, large images, font loading, JavaScript execution, long tasks, layout shifts, hydration, third-party code, or interaction handlers. Use browser performance/network traces and bundle analysis as appropriate.
4. Fix the highest-impact cause with the smallest sound change. Reserve media dimensions and request an appropriate size; prioritize only the actual largest-content image; reduce unnecessary script and third-party work; split code where it helps; avoid repeated layout reads/writes; defer noncritical work; and prevent unstable content insertion.
5. Keep fixes compatible with accessibility and product behavior. Do not lazy-load an above-the-fold image by default, preload every font, add permanent will-change hints, or virtualize a list without evidence.
6. Repeat the same measurement after each meaningful change. Compare like with like, inspect regressions at other routes/devices, and add a performance budget or regression check only where the project can maintain it.

## Deliverable

Report baseline and post-change evidence, environment/tool details, the bottleneck addressed, files changed, and remaining measurement gaps. If only lab data was available, say so; field results require a production or representative-user data source.
