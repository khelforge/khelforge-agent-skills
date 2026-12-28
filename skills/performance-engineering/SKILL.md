---
name: performance-engineering
description: Diagnose and improve latency, throughput, responsiveness, memory, startup time or resource contention. Use for reproducible profiling, performance budgets and evidence of regressions or gains.
license: MIT
---

# Performance engineering

Define the user-visible operation, measurement boundaries, workload, target device and correctness requirements. Record the existing budget and baseline source. Separate a requested target from a measured result. Prefer the project's benchmark harness and representative inputs.

## Isolate the bottleneck

1. Pin the build, dataset, hardware configuration, power mode, concurrency and background load. Record caches, thermal limits, warmup and sampling overhead. Measure cold start and steady operation separately.
2. Capture an end-to-end trace. Attribute time to active work, scheduling, I/O, serialization, queues, allocation or GPU waits. Follow the critical path. Avoid summing overlapping spans or optimizing a busy component that the user does not wait for.
3. State one mechanism and the observation that would disprove it. Change one variable and preserve a reversible baseline. For a cache, test hit rate, invalidation, memory growth, scope isolation and a cold miss.
4. Interleave baseline and candidate runs when drift is possible. Keep inputs, environment and sample rules fixed. Preserve raw measurements. Include timeouts, errors, dropped frames and incomplete operations in the outcome counts. Label success-only timings and explain how the timeout bound affects the tail. Compare distributions at the same offered load.

## Verify

Report sample counts, units, median, useful tail statistics and variability. Use an adequate sample for any percentile claim. Never average per-run percentiles into an overall percentile. If noise dominates the measured change, label it inconclusive and identify the next discriminating measurement.

For a lower-is-better metric, the relative reduction is `(baseline - candidate) / baseline` for a positive baseline. Report absolute units alongside the ratio. Verify unchanged outputs, visual or numerical tolerance and resource tradeoffs. Repeat a representative run with intrusive profiling disabled.

## Deliver

Provide reproduction steps, revisions, workload, environment, before and after data, the change made, correctness checks, tradeoffs and a rollback trigger. Distinguish observed speedups from estimates on other hardware.
