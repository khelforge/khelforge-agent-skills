---
name: failure-state-audit
description: Audit user interfaces for loading, empty, error, and retry states. Use when a fetch failure may be presented as an empty result or success.
license: MIT
---

# Failure state audit
1. Identify the data source and each state: initial loading, success with data, success with no data, failure and retry. Review the existing state model first.
2. Exercise an authorized test environment with deterministic success, empty and failure responses. Avoid modifying live services or exposing user data.
3. Confirm that failure cannot appear as a successful empty result. Check accessible error text, retry behavior, stale data handling and duplicate submissions.
4. Verify recovery after a failed request and distinguish a retry from an unrelated refresh. Reuse existing UI primitives and testing tools.
5. Record the observed response, expected result and actual UI behavior. Capture evidence only with sensitive data removed.

## Output
Return a state matrix with expected behavior, observed behavior, evidence and unresolved cases. Label untested states explicitly.
