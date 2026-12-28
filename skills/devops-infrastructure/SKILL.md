---
name: devops-infrastructure
description: Prepare infrastructure changes, build pipelines, service configuration, observability and deployment recovery. Use for reproducible environments, configuration drift, staged rollout or rollback rehearsal.
license: MIT
---

# DevOps and infrastructure

Identify the intended environment, service owner, current artifact, data stores, connected services, permitted operations and recovery objective. Start with read-only evidence. Keep secret values and private topology out of shared reports.

## Establish a reversible change

1. Compare desired configuration with observed state. Record drift, dependencies, provider versions, resource ownership, blast radius and changes that would replace or delete persistent resources. Distinguish a stale snapshot from a live observation.
2. Build once from a reviewed revision using pinned dependencies. Verify artifact identity and promote the same artifact across environments. Restrict job permissions and credential lifetime. Keep build output, caches and sensitive plans inside their allowed storage boundary.
3. Review the rendered configuration and change plan in the intended context. Exercise migrations, compatibility with the prior application, backup restoration and failure recovery in an isolated environment. A backup listing provides no evidence that restoration succeeded.
4. Before an authorized rollout, specify an observable success condition, failure threshold, observation interval, rollback owner and last working configuration. Use the project's existing thresholds. If none exist, label proposals and collect a baseline before live use.
5. Stage only the authorized change. Check readiness, a representative user operation, error rates, latency, queue depth and dependent services before increasing exposure. On a stop condition halt progression, preserve evidence and follow the approved recovery procedure.

## Verify

Rehearse a failed health check or incompatible configuration in a disposable target. Confirm traffic remains on a healthy version, the pipeline reports failure and recovery preserves data. Recheck service behavior after rollback. Avoid retrying an operation with uncertain completion until its state is reconciled.

## Deliver

Give the reviewed plan or applied diff, target, artifact identity, test results, drift, changes to persistent state and recovery evidence. Separate preview, applied change and verified service health. Production rollout, DNS changes, destructive replacement and secret rotation require authorization for those operations.
