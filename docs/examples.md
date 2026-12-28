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
