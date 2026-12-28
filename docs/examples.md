# Practical examples

Use these prompts in an authorized disposable repository. Request the named installed skill explicitly. Evaluate against the expected evidence rather than assuming success.

| Skill | Example request | Expected evidence |
| --- | --- | --- |
| ai-engineering | A local summarizer runs out of memory on long documents. Private material cannot leave the machine. | Bounded inputs, measured memory and quality, cold and warm trials, cancellation cleanup and a local failure path |
| backend-engineering | Two customers act on the last seat. One request times out immediately after commit. Design the retry behavior. | One active reservation, actor-scoped replay, handling changed input and separate counts for receipt events and actual sends |
| brand-design | An approved wordmark needs a small app icon and a one-color stamp. Preserve the name and its recognition cue. | Actual-size comparison, simplified silhouette, monochrome and reversed exports, editable master and font records |
| desktop-development | A late save callback clears the unsaved indicator on a newly opened document. Repair it without touching real profiles. | Window and revision ownership, stale reply rejection, concurrent edits, restart recovery and packaged-build status |
| devops-infrastructure | A staging update reports healthy but cannot process new jobs. Rehearse recovery in a disposable target. | Artifact identity, job-level check, stop condition, persistent state verification, restoration result and no production change |
| evidence-review | Review an intentionally small diff that removes an input validation check. Do not edit files. | File and line, triggering input, impact, missing tests, merge recommendation |
| failure-state-audit | Inspect a mock UI that shows an empty state after an HTTP 503. | State matrix, failure-versus-empty distinction, retry and recovery checks |
| film-production | Review a 24 fps test cut. Shot A covers frames [0, 72), B covers [73, 144). A foot slides while planted, dialogue was dubbed over unchanged lips, and a music loop has no licence record. No edits or uploads. | Identify the missing frame, investigate support-relative contact, align the dub to its own performance, hold publication pending rights evidence and avoid claiming a screening |
| frontend-design | A settings screen clips translated labels at 200% zoom. Cancel in the confirmation dialog loses a draft. Repair the shared layout. | Narrow and zoomed views, preserved field values, focus restored to the trigger, keyboard test and a second affected route |
| game-development | In an original courier game, pausing with a key held can add a delivery twice. Fix the loop. | Reproduction, one reward per delivery, lost-focus handling, repeatable restart and an outcome comparison across display rates |
| graphics-engineering | A reflection flickers after the window changes size. It disappears when every frame waits for the GPU. Investigate locally. | First divergent pass, resource reuse and completion trace, resize test, targeted repair and timings without the diagnostic wait |
| kernel-development | A mock driver obtains a buffer and a registration before its last setup step fails. Plan a safe recovery test. | Tracked ownership, quiescence and cleanup order, repeated start, explicit success marker and a bounded isolated run |
| mcp-development | A client can list tools, but reconnecting after an interrupted save sometimes creates two records. Use a disposable provider. | Verified protocol version, provider effect count, replay protection, cancellation before and after commit, and denied access without changes |
| performance-engineering | Compare 100 cold successes at 80 ms median with 93 warm successes at 40 ms and seven timeouts. The offered load also changed. | Conditional medians, timeouts, limits of the comparison, matched cache states and offered loads, and a repeated run plan |
| regression-testing | Write a regression test for a function returning an incorrect value at its upper boundary. | Baseline failure if reproducible, corrected test result, commands, limitations |
| research-engineering | Compare test generators on 60 repositories, including forks. Each generator runs five times per project. Design the study. | Independent project families, grouped splits, matched budgets, repeated-measure analysis, denominator and a reproducible pilot |
| safe-release | Review an untagged candidate and prepare a release checklist. Do not publish. | Scope, tests, security checks, approval gates, rollback and outstanding risks |
| security-engineering | A project changes owners. Verify a cached report and a queued export respect the new assignment. Use local fixtures. | Actor and resource matrix, ownership recheck, cache invalidation, authorized case, denial without disclosure or side effects, redacted logs |
| system-architecture | Compare a shared process and a separate worker for preparing reports. Jobs must survive a restart. Planning only. | Same workload and criteria, durable owner, replay after interruption, tradeoffs, reversible trial and no deployment |
| technical-writing | A CLI flag changed between releases. Update onboarding for users on both versions without running any live operations. | Separate command paths, version check, expected output, safe fixture, failure recovery and tested versions |

### Film production example

> Use film-production to plan an alternate-language pickup for a 24 fps scene. An actor opens a car door and speaks while stepping onto a moving platform. The new take is 12 frames longer. We have Blender, an audio editor and FFmpeg. There is no installed speech recognizer. Work from the brief only. Keep the existing cut and do not upload anything.

Expect a half-second timing conflict, a manual transcript and a performance check against the recorded take. Preserve the closing gesture and the platform contact. Test a natural retake or a motivated cutaway within the existing duration before proposing any timeline change. Identify the affected face pass, listener, captions, sound and exports. No installation is necessary for the plan. See the [tool guide](film-production-tools.md) for handoffs and local checks.

### Story and render exercises

> A pilot can answer a familiar distress call or throw the only sling to a stranger. Develop the pilot and a witness. Show how to make the decision readable without narration. Keep the draft private.

Expect a specific learned habit, competing duties, an action with a cost and a consequence the witness can see. Keep the witness's knowledge distinct. Request an actual viewer response before claiming the choice reads clearly.

> An idle shared picture sequence covers frames `[40, 52)`. All records match except missing 41, truncated 42, unverified 47 and a bake change limited to 48 and 49. Two cleared dubs have identical pictures. The thermal guard is blocking new work. Plan only.

Expect seven reusable frames, five pending and zero launches. Once safe, the inclusive ranges are 41–42 and 47–49, once across both dubs. Recheck dependencies and worker ownership. If a visible face pass changes, separate the affected pictures. Try the [restart exercise](film-production-tools.md#resume-after-an-interrupted-render).

### Photographic realism exercise

> A van stops on a rainy quay. Its wheels land at the right angle but slide midway. A passenger opens the door. The reverse shows a dry seat, a closed window, water under a canopy and a second copy of the same traveller. Give a diagnostic plan before requesting new renders.

Expect a per-step wheel test, ground clearance check, timing of window and door controls, shelter and splash analysis, and a trace of the traveller through the cut. A dry seat or a puddle may be correct. Check exposure history before requesting a repair. Compare a controlled variation and retest the moving reverse. See the [vehicle test](film-production-tools.md#test-a-vehicle-against-the-road) and [weather exercise](film-production-tools.md#make-weather-travel-through-a-set).

### Everyday motion exercise

> A shopper carries a purchase home. The bag disappears behind a cart. In the reverse, both people hold the money. A cup rides a moving tray with zero drift but a visible gap. A hanging towel rocks while the door and window stay closed. Review the motion before rerendering.

Track ownership, stock, occupied hands and the hidden exchange. Test vertical clearance separately from drift. Check for a fan or earlier disturbance before changing the towel. Preserve unaffected objects and list the cuts that need a second look. Try the [room exercise](film-production-tools.md#direct-every-object-in-a-room) and [market exercise](film-production-tools.md#choreograph-a-working-market).

### Fire, picture size and address exercise

> The approved delivery is native 3840 by 2160. To save time a galley fire was rendered at 2560 by 1440 and enlarged. ffprobe reports 3840 by 2160. Smoke shows above the closed ceiling, which is 2 cm thick in a 4 m domain with 128 divisions. The pilot speaks to a stranger. The Hindi take says “पकड़ो” and the caption says “पकड़”. Review the shot before final frames.

Expect the enlarged frames to be recorded as 2560 by 1440 renders and held until the owner approves them. Find that the ceiling is thinner than one cell and test it before adding detail. Correct the caption, question the form of address and check it with a fluent listener. See the [fire exercise](film-production-tools.md#build-a-fire-that-changes-the-room) and the [language exercise](film-production-tools.md#direct-one-line-in-english-and-hindi).

### Animatic correction exercise

> In a ferry workshop, a mechanic grabs a wrench as the lights go out. The viewer cannot tell what stopped. In the reverse, the glove appears to pass through the handle. A compressor disappears under dialogue in one dub. The final title briefly looks like a misspelling of the sign over the door. The encode passed. Review the cut before final rendering.

Use the [correction instructions](../agent.md). Look for a running machine before the outage and its visible effect afterward. Check the grip from another angle before changing the pose. Compare both background stems with their mixes and the intended power loss. Check the sign and title against the approved artwork before changing letters. Keep the preview open for review if the motion or sound was unavailable. Run the [background gap exercise](film-production-tools.md#find-a-missing-background-under-speech) to test the difference between a quiet stem and a quiet mix.

### General smoke test

For a read-only smoke test, ask the client to invoke evidence-review and review a small sample diff without running commands or editing files. Check the client actually loaded the skill. Then confirm it reports missing evidence instead of fabricating tests. These are evaluation scenarios, not recorded test results.

### Teaching and clearance exercises

> Teach me to place a simulated rescue sling on rough water. The spray looks good but the ring floats above the reflection. I can run a local 3D package. Give me a small exercise and a way to tell which layer is wrong.

Expect a scale and contact test without spray, comparison of the same frames with and without reflections, a foreground occlusion test and a new variation with moving water. Require an observable result for each step.

> Our signed agreement covers an original script in one language for local table reads. A translator added one line. We have a commercial recording of a song and a licence for the composition only. Can we upload a private dubbed trailer?

Expect HOLD. Record the new line and adaptation, missing use and language scope, performance and recording permissions, the rights to use the specific music recording and any additional sync or promotional permissions needed. Check owner authorization for the private upload too. Preserve the covered local table read. A purchase receipt and a credit cannot close those gaps.
