---
name: system-architecture
description: Choose component boundaries, service ownership, interfaces and migration paths. Use for architecture decisions, system decomposition, integration plans and reliability tradeoffs across components.
license: MIT
---

# System architecture

State the decision in one sentence. Identify which choices are already settled, who owns the change, its lifetime and whether implementation is authorized. Read current interfaces, repository boundaries and operational evidence. Mark inferred dependencies separately.

## Model the current system

Trace one successful request and one interrupted request across components. For each boundary, name the caller, owner, data transferred, decision authority, persistence point and recovery action. Identify the system of record for each fact. Draw a diagram only where it clarifies order, topology or trust.

## Choose and stage the change

1. Translate requirements into constraints that can be checked. Separate measured load and service objectives from estimates. Document which unknown could reverse the decision.
2. Compare the current design and viable alternatives against the same criteria. Include consistency, latency, failure isolation, security, operational load, compatibility, cost and reversibility. Reject an option that violates a hard constraint before comparing convenience.
3. Walk a failure across the preferred design. Consider retries, duplicate delivery, ownership during a partition, queue growth and stale reads. Bound work and specify what the caller observes while recovery runs.
4. Define the smallest reversible slice that retires the largest uncertainty. Assign each interface a version and owner. Sequence data migration, old and new readers, reconciliation, cutover and rollback. Identify the first point after which restoring code alone would lose data.

## Verify

Exercise the decisive assumption with a trace, contract test, isolated prototype or calculation with units. For a service extraction, interrupt the flow immediately after persistence and demonstrate which component can resume it. If measurement is unavailable, record the required observation and keep the decision provisional.

## Deliver

Produce a short decision record with status, alternatives, reasons, consequences, migration checkpoints and a trigger for revisiting the choice. Preserve a planning-only boundary. Keep proposed components and deployed components visibly distinct.
