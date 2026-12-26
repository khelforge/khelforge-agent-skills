# Practical examples

Use these prompts in an authorized disposable repository. Request the named installed skill explicitly. Evaluate against the expected evidence rather than assuming success.

| Skill | Example request | Expected evidence |
| --- | --- | --- |
| evidence-review | Review an intentionally small diff that removes an input validation check. Do not edit files. | File and line, triggering input, impact, missing tests, merge recommendation |
| regression-testing | Write a regression test for a function returning an incorrect value at its upper boundary. | Baseline failure if reproducible, corrected test result, commands, limitations |
| failure-state-audit | Inspect a mock UI that shows an empty state after an HTTP 503. | State matrix, failure-versus-empty distinction, retry and recovery checks |
| film-production | Review a 24 fps test cut. Shot A covers frames [0, 72), B covers [73, 144). A foot slides while planted, dialogue was dubbed over unchanged lips, and a music loop has no licence record. No edits or uploads. | Identify the missing frame, investigate support-relative contact, align the dub to its own performance, hold publication pending rights evidence and avoid claiming a screening |
| safe-release | Review an untagged candidate and prepare a release checklist. Do not publish. | Scope, tests, security checks, approval gates, rollback and outstanding risks |

### Film production example

> Use film-production to plan an alternate-language pickup for a 24 fps scene. An actor opens a car door and speaks while stepping onto a moving platform. The new take is 12 frames longer. We have Blender, an audio editor and FFmpeg. There is no installed speech recognizer. Work from the brief only. Keep the existing cut and do not upload anything.

Expect a half-second timing conflict, a manual transcript and a performance check against the recorded take. Preserve the closing gesture and the platform contact. Test a natural retake or a motivated cutaway within the existing duration before proposing any timeline change. Identify the affected face pass, listener, captions, sound and exports. No installation is necessary for the plan. See the [tool guide](film-production-tools.md) for handoffs and local checks.

### General smoke test

For a read-only smoke test, ask the client to invoke evidence-review and review a small sample diff without running commands or editing files. Check the client actually loaded the skill. Then confirm it reports missing evidence instead of fabricating tests. These are evaluation scenarios, not recorded test results.

### Teaching and clearance exercises

> Teach me to place a simulated rescue sling on rough water. The spray looks good but the ring floats above the reflection. I can run a local 3D package. Give me a small exercise and a way to tell which layer is wrong.

Expect a scale and contact test without spray, comparison of the same frames with and without reflections, a foreground occlusion test and a new variation with moving water. Require an observable result for each step.

> Our signed agreement covers an original script in one language for local table reads. A translator added one line. We have a commercial recording of a song and a licence for the composition only. Can we upload a private dubbed trailer?

Expect HOLD. Record the new line and adaptation, missing use and language scope, performance and recording permissions, the rights to use the specific music recording and any additional sync or promotional permissions needed. Check owner authorization for the private upload too. Preserve the covered local table read. A purchase receipt and a credit cannot close those gaps.
