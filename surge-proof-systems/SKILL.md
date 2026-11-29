---
name: surge-proof-systems
description: Model service capacity and improve resilience under expected growth, bursts, slow dependencies, or sustained high load.
metadata:
  category: reliability
---

# Surge-Proof Systems

Help a system remain useful under its expected traffic and fail in a controlled way outside that envelope. Load testing is an operational activity: define a safe target and stop conditions before generating traffic.

## Workflow

1. Establish the workload model: realistic user journeys, arrival rate/concurrency, request mix, data size, geographic/device mix, peak duration, and expected growth. Confirm the test environment and explicit authorization. Do not direct a stress test at production by default.
2. Define success from user and business needs: latency percentiles, successful completion/error rate, queue age, resource saturation, and recovery time. Set thresholds with the service owner instead of copying generic numbers.
3. Inspect likely bottlenecks: database plans and pool limits, cache behavior, connection reuse, payload sizes, synchronous work, third-party calls, queue throughput, and per-tenant fairness. Add bounded timeouts and retries with backoff; avoid retry storms.
4. Run gradually in staging or an approved isolated environment. Start below target, ramp predictably, observe all dependencies, and establish abort conditions for unexpected impact or runaway cost. Include a baseline, target load, a controlled burst, and recovery; add soak testing only when it answers a real leak or stability question.
5. Correlate latency/errors with app, database, cache, queue, and infrastructure metrics. Find saturation and queueing points, then improve the cause: backpressure, admission control, concurrency limits, query/index changes, caching with invalidation, or asynchronous work.
6. Re-run the same workload and compare throughput, user-facing latency, errors, saturation, and cost. Document the tested environment and the margin before saturation.

## Deliverable

Provide the workload assumptions, target/abort criteria, environment, results, bottleneck, changes, and remaining risks. Never describe a system as supporting a concurrency figure that was not demonstrated under a representative workload.
