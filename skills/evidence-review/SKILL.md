---
name: evidence-review
description: Review a code change for correctness, security, compatibility, and missing test evidence. Use before merging a pull request or accepting an agent implementation.
license: MIT
---

# Evidence review
1. Read the intended scope, repository guidance and the diff against the intended base. Do not modify the working tree unless asked.
2. Trace the changed call paths, inputs, outputs, permissions and error handling. Check backwards compatibility and affected tests.
3. Prioritize reproducible defects over speculative improvements. For each finding, identify file and line, triggering conditions, impact and a minimal correction.
4. Check whether verification commands actually ran on the reviewed revision. Distinguish tool output from claims in summaries. Do not expose credentials or private logs.
5. State blockers explicitly. No findings is not a guarantee of correctness.

## Output
List actionable findings in severity order, then verified checks, limitations and a merge recommendation. If evidence is insufficient, request the missing evidence rather than inventing it.
