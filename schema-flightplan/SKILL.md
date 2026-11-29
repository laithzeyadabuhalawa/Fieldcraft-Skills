---
name: schema-flightplan
description: Plan and implement database schema changes with attention to data integrity, lock behavior, deployment order, and rollback or recovery.
metadata:
  category: data-engineering
---

# Schema Flightplan

Evolve schemas safely across application versions and real data. A migration that works on an empty local database may still lock or corrupt a busy production system.

## Workflow

1. Inspect the schema, migration conventions, database engine/version, table size and write rate, application deployment style, and dependent readers/writers. Determine whether multiple application versions will run during rollout.
2. Define invariants and existing data cases. Decide defaults, nullability, uniqueness, foreign-key behavior, precision/timezone semantics, and how invalid legacy rows will be handled. Never use floating point for exact currency values.
3. Choose an engine-appropriate migration sequence. For risky renames/removals, use expand-and-contract: add compatible structure, deploy code that can handle both forms, backfill in bounded batches, switch reads/writes, verify, then remove old structure in a later release. Use concurrent/online index creation where supported and appropriate.
4. Keep large data transformations out of long schema locks. Make backfills resumable and observable, throttle them, and define how to pause/retry. Make irreversible changes explicit and prepare a forward-recovery plan when rollback is not practical.
5. Test migrations against representative data volume and constraints in a safe environment. Inspect lock duration and query plans where relevant. Verify both upgrade and rollback/recovery paths according to the project’s policy.
6. Document deployment ordering, expected runtime, monitoring, and the condition for safely removing compatibility code.

## Guardrails

Do not run destructive migrations against production without explicit authorization and a verified recovery plan. Do not assume that a migration transaction prevents locks or makes all engines behave the same. Avoid dropping data just to satisfy a new shape; preserve or deliberately transform it.

## Deliverable

Provide the migration, application compatibility plan, data/backfill strategy, verification evidence, and unresolved operational risks. Be precise about the database/version on which behavior was checked.
