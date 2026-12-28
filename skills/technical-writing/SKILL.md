---
name: technical-writing
description: Write, revise and verify technical documentation, tutorials, API references, migration guides, runbooks or release notes. Use when readers need reliable instructions or a precise explanation of versioned behavior.
license: MIT
---

# Technical writing

Identify the reader, starting state, supported version and task they should be able to finish. Inspect the current implementation, public interface, tests, help output and documentation conventions. Resolve discrepancies before documenting behavior as available. Label proposed changes separately.

## Choose a format

| Reader need        | Structure                                                                                        |
| ------------------ | ------------------------------------------------------------------------------------------------ |
| Learn a task       | Goal, prerequisites, runnable sequence, observable result and cleanup                            |
| Look up a contract | Inputs, defaults, units, errors, permissions, return values and examples                         |
| Recover a service  | Symptoms, safe diagnosis, decision points, recovery, verification and escalation                 |
| Migrate versions   | Affected users, compatibility window, before and after examples, rollback and irreversible steps |

## Write and verify

1. Lead with the task and its result. Define unfamiliar terms at first use. Preserve actual labels, flags, identifiers, case and units. Organize alternate platforms and versions into clearly separated paths.
2. Put each prerequisite and risk before the step that depends on it. State the working directory, shell, expected permissions and test data. Use synthetic values and clearly marked placeholders. Keep secrets out of commands, screenshots and logs.
3. Pair consequential steps with a visible check. Include recovery from the most likely failure and an explicit point to stop when state is uncertain. Explain what a rollback preserves and what it cannot recover.
4. Run safe examples from a clean fixture against the stated version. Verify paths, anchors, navigation, code blocks, output and cleanup. Test the failure example separately. When execution is unavailable, distinguish illustrative output from observed output.
5. Use the project's pinned documentation checks. Review generated pages at narrow widths, check heading order and text alternatives, and ensure related translations or generated references follow their source.

## Deliver

Return the finished documentation or patch, version tested, supporting sources, steps executed, failures encountered and any remaining review. Preserve stable links or provide redirects within the requested scope. Keep publication separate from drafting.
