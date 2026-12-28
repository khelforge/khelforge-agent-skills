---
name: security-engineering
description: Design and verify protective controls for an owned application. Use for authorization rules, tenant isolation, session handling, sensitive logging, secrets management and secure defaults.
license: MIT
---

# Defensive security engineering

Define the protected operation, owner, data classification and approved environment. Work from supplied code, policy and controlled fixtures. Keep the work defensive. Do not probe live targets, collect credentials, construct exploits or design new cryptography.

## Translate policy into controls

1. Build a table of actor, resource owner, action, context, allowed outcome and required audit record. Include signed out, authorized, revoked, wrong tenant and unavailable policy service. Surface ambiguous policy before changing access.
2. Trace the decision through each supported entry point, including background work, file delivery, exports and caches. Derive identity and scope from trusted context. Apply [server-side authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) on every protected operation. Deny access when a required decision cannot be established.
3. Enforce policy close to the protected resource. Scope stored queries and cached results consistently. Invalidate access on role or session changes according to the documented contract. Keep denials distinguishable from service outages without disclosing protected data.
4. Use maintained authentication and secret-storage components. Keep secrets out of arguments, fixtures, reports and telemetry. Prefer minimal, structured events with a correlation ID and policy result. For suspected exposure, preserve redacted evidence and follow the owner's incident process.

## Verify

Use synthetic principals and disposable records to exercise the policy table through the project's own test harness. Check for absent protected content, unchanged state and zero downstream notifications on denial. Repeat with a warm cache and after revocation. Confirm valid work still succeeds and audit events contain only allowed fields.

## Deliver

Return a control matrix tied to changed code and observed tests, unsatisfied policy decisions, deployment dependencies and recovery steps. Identify the exact boundary tested. Keep credential rotation and live access changes separate from the local patch.
