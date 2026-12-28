---
name: backend-engineering
description: Build or evolve service endpoints, database schemas, transactions and asynchronous workers. Use for API contracts, migrations, retries, competing requests and data integrity.
license: MIT
---

# Backend engineering

Trace one real request from the boundary through policy, validation, persistence and downstream effects. Identify callers, ownership, transaction boundaries, existing helpers, rollout constraints and what must remain true after any failure. Keep unrelated formats and clients working.

## Implement the contract

1. Describe the request, response, stable identifiers, error categories, nullability, ordering and limits. Distinguish missing, empty and explicit deletion. Test both an existing caller and the new path.
2. Resolve the authenticated actor and tenant through trusted server context. Bind resource selection and authorization to that scope. Validate writable fields explicitly and constrain queries, page size and work per request.
3. Enforce shared invariants at the storage boundary. Choose a transaction, uniqueness constraint or version check that handles concurrent writers. Document which conflict is retryable. Avoid holding database locks across remote calls.
4. For repeatable commands, scope the operation key to the actor and operation. Bind it to the request content, record the outcome consistently with the write, and define how a retry with changed input fails. For downstream delivery, use the project's durable event mechanism and make consumers tolerate repeats. Verify how the provider deduplicates an accepted request whose reply was lost. Where it cannot, report the remaining risk before retrying.
5. For a schema transition, add compatible fields first. Support mixed readers and writers, backfill in restartable batches and reconcile counts and values. Remove the old path only after retirement is authorized and recovery has been rehearsed.

## Verify

Use disposable data and exercise real storage semantics where they matter. Race two requests at a synchronization point. Simulate a timeout after commit, a duplicate event, a stale version and an unauthorized scope. Count committed rows, outstanding work and external effects separately. A stub cannot establish database isolation.

## Deliver

Provide the patch or requested design, request examples, invariant tests, migration sequence, observability and rollback limits. State which operations touched a real service. Keep live migrations, destructive cleanup and external side effects within explicit authorization.
