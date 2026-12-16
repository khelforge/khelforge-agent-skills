---
name: regression-testing
description: Plan and implement targeted regression tests for bug fixes, API changes, and schema evolution. Use when a change might break an existing contract.
license: MIT
---

# Regression testing
1. Identify the changed behavior and the contract that must remain true. Read existing tests and project instructions before choosing a framework.
2. Reproduce the defect with the smallest deterministic fixture. If possible, run the new test against the unchanged baseline and record the actual failure; never invent baseline evidence.
3. Cover the expected behavior and relevant boundary or failure cases. Test public behavior rather than implementation details unless the implementation is itself the contract.
4. Reuse existing test helpers. Isolate time, randomness, network and persistent state using existing facilities. Never run destructive tests against production.
5. Run the focused test and the appropriate related suite; record exact commands, exit codes and limitations. Do not silently skip a failing test.

## Output
Report the contract, test files, baseline reproduction, post-change results and remaining gaps. Mark unavailable evidence as unverified.
