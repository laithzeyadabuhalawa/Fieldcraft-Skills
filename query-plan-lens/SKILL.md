---
name: query-plan-lens
description: Diagnose slow database operations by tracing application queries, inspecting representative query plans, and fixing measured causes.
metadata:
  category: data-engineering
---

# Query Plan Lens

Improve database performance by understanding real query shape and data distribution. An index appearing in a plan is not by itself proof that a query is fast or correct.

## Workflow

1. Identify the affected operation, latency distribution, request frequency, data size, database engine/version, and relevant filters/sorts. Capture a representative query without sensitive literal values.
2. Trace the query from application code and inspect generated SQL, parameterization, result volume, repeated queries, locks, and connection-pool behavior.
3. Reproduce the plan with representative statistics and data where safe. Use the database’s explain tooling; use actual execution analysis only in a safe environment because some modes execute the query.
4. Look for rows scanned vs returned, estimates vs actuals, join order, sort/hash spills, repeated loops, lock waits, and payload volume. Distinguish an expected sequential scan for a small table from an avoidable scan on a hot large table.
5. Choose a fix supported by evidence: query rewrite, projection, pagination, appropriate composite/partial index, batching, eager loading, denormalization, or workload change. Account for write cost, index size, freshness, and migration locks.
6. Compare the same representative workload before/after. Check correctness and concurrency, not just one microbenchmark.

## Guardrails

Do not run expensive analysis or load experiments on production without authorization. Never log raw personal data or credentials from queries. Avoid adding indexes by mechanically indexing every predicate.

## Deliverable

Provide the query, plan evidence, bottleneck, selected fix, expected tradeoff, and before/after measurements. State data size and environment so results are interpretable.
