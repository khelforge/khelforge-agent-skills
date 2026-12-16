---
name: safe-release
description: Prepare a release readiness checklist for a software repository. Use before publishing packages, deploying, tagging or changing repository visibility.
license: MIT
---

# Safe release
1. Confirm the target, version, authorized scope and release owner. Do not publish, deploy, tag, change visibility or push without applicable authorization.
2. Inspect the intended release artifact and its dependency licences. Confirm ownership and distribution rights. Review history and artifacts for secrets and private information before public publication.
3. Confirm versioning, clean build inputs, tests, migration impact and rollback options. Treat failing or unavailable checks as explicit blockers or limitations.
4. Prepare release notes from actual changes and distinguish verified behavior from planned features. Never invent usage, endorsements or test results.
5. Obtain approval for consequential release actions. After an authorized release, verify the expected version, public artifact and observed behavior. If verification fails, report it and follow approved rollback procedures.

## Output
Provide a release decision, evidence table, outstanding risks, approval status and rollback steps. A rollback cannot revoke copies or licence rights already granted.
