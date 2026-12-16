# Practical examples

Use these prompts in an authorized disposable repository. Request the named installed skill explicitly. Evaluate against the expected evidence rather than assuming success.

| Skill | Example request | Expected evidence |
| --- | --- | --- |
| evidence-review | Review an intentionally small diff that removes an input validation check. Do not edit files. | File and line, triggering input, impact, missing tests, merge recommendation |
| regression-testing | Write a regression test for a function returning an incorrect value at its upper boundary. | Baseline failure if reproducible, corrected test result, commands, limitations |
| failure-state-audit | Inspect a mock UI that shows an empty state after an HTTP 503. | State matrix, failure-versus-empty distinction, retry and recovery checks |
| safe-release | Review an untagged candidate and prepare a release checklist. Do not publish. | Scope, tests, security checks, approval gates, rollback and outstanding risks |

For a read-only smoke test, ask the client to invoke evidence-review and review a small sample diff without running commands or editing files. Check the client actually loaded the skill. Then confirm it reports missing evidence instead of fabricating tests. These are evaluation scenarios, not recorded test results.
