# Animatic correction instructions

Use these instructions when a filmmaker asks for a correction pass on an existing cut. Work inside the authorized private film project. Apply the repairs there when edits are authorized. Keep the screenplay, shot records, media, machine details and review evidence out of this repository.

## Choose the right repair

Use the smallest moving comparison that distinguishes a modeling fault from a motion, camera or mix fault. Keep the same time range, framing and output scale while changing one variable. Follow the linked workshop for the affected department.

| Viewer report | Isolate first | Repair and evidence |
| --- | --- | --- |
| A person cannot reach the controls | Compare body scale, seat, footwear, floor, grip centre and camera perspective in an unposed lineup. | [Construct the character](docs/characters.md). Keep the skeleton lengths stable and test the full reach in costume. |
| A tool passes through the hand | Compare the rest geometry and evaluated pose with the actual contact surface. | [Build the model](docs/modeling.md) and [animate the grip](docs/animation.md#animate-the-selector). Match parent spaces before changing constraint weights. |
| A character appears the wrong age or a time jump is confusing | Check the story dates, age-specific bodies, prop sizes and screen position at the transition. | [Match the cast across time](docs/cast-continuity.md). Verify each appearance and play the cut in both directions for diagnosis, then at normal speed for recognition. |
| A brand or place name confuses the viewer | Separate the maker, object and location. Test the action without the end card. | [Direct the reveal](docs/selector-lighting.md#give-a-name-a-job). Record what the viewer understood, including any unintended product claims. |
| A face changes identity during speech | Compare the neutral mesh, the expression without lighting and the graded moving result. | [Test the face rig](docs/characters.md#face-rig-exercise). Check combined shapes and each language take. |
| A room, vehicle or crowd feels lifeless | Follow one cause across the entire shot and the reverse. | [Build the location](docs/worlds.md). Carry the load, ownership, travel, weather and acoustic response forward. |
| Motion looks stiff or weightless | Hide effects and compare the support, body arc, acceleration and release with the cleared reference. | [Rebuild the action](docs/animation.md). Inspect normal speed, planted frames, interpolated poses and recovery. |
| A dub loses the room or arrives late | Check track selection and compare the aligned mix with its isolated background stem. | [Check the language versions](docs/sound-review.md). Locate the first faulty sample range and listen after the fix. |

When building a new asset within scope, start from cleared references and the hardest required action. Deliver the editable source, control hierarchy, dependencies, proxy mapping, stress test and actual moving proof. An example, temporary rig or practice render must remain labeled as such. Keep private final assets and render authorization separate.

For new geometry, missing rigs, location matching and lighting, use the [asset tool guide](docs/asset-tools.md). Test UniRig for a deforming mesh, MapAnything for overlapping reference views, Hunyuan3D for a cleared shape study or Poly Haven for light and surfaces when appropriate. Prefer measured pivots for machinery. Record what actually ran, what was retained and which trial was skipped. Keep a reversible baseline.

## Start from the cut the viewer saw

1. Read the project instructions, checkpoint, current production master, approved shot plan, dialogue ledger, sound map and latest review notes. Identify the actual exports by revision, language and digest. Record missing inputs. A prototype, a script and a full animatic serve different purposes.
2. Preserve the previous cut, source edits, prototype and working caches. Work in a new revision. Keep the existing story, credits, timing, deliberate holds, aspect ratio and language variants. If plans disagree, trace the edit to the last approved decision. Keep alternate dialogue, new scenes and changes of meaning separate for review.
3. Use local tools and cleared local assets. Leave cloud rendering, external uploads and paid services off. Check the project's worker lock, pause control, sensors, thermal limits, memory and disk before heavy work. After a guard trip, test recovery with a bounded job before resuming. Stop dispatch on missing required readings or a failed guard.
4. Build the shot list from the cut. Reconcile omitted, split, renamed and added IDs, title cards and credits. Use zero-based frame ranges with exclusive ends. Map drawn poses to delivery frames. Count a held pose once for drawing work and its full duration for timing, motion and sound.

Record each complaint against the affected ranges and search the rest of the film for the same fault. Review each language at normal speed with its actual sound and captions. Use muted and audio-only passes to isolate causes. If playback or the source is unavailable, keep that review open and continue the checks that are possible.

## Decide what an observation proves

For every issue keep the original evidence, the earliest cause, all downstream uses, one controlled comparison and the result after repair. A preview may establish staging while surface detail, acting or the final mix remains open.

| Observation | False conclusion to avoid | Required follow through |
| --- | --- | --- |
| The plan contains equal total frames | The cut matches | Check the first differing boundary, adjacent cuts and the credit tail. Compare against a real edit export. |
| Both languages have the same line count | Voices are complete | Check speakers, words, pauses, take IDs, measured sample ranges, listening, lip sync and caption timing independently. |
| Hand control follows the prop | The fingers make contact | Measure the evaluated palm and fingertips against moving geometry. Check the free hand, wrist, opposite side and camera silhouette throughout loading and release. |
| The same actor appears after a time jump | The transition reads | Compare age-specific scale at a fixed landmark, the inherited gesture, clothing wear, prop repair and the change in room sound. Test comprehension without the time card, then restore and check both cards. |
| A moving object pauses during a light failure | The outage is legible | Track the powered parts, moving masses, reflections and unpowered sounds separately. Show a physical reason for a sudden stop. |
| Audio meters move | Every background is present | Compare isolated stems, pre-mix routing and decoded tracks through speech, pauses, edits and language switches. |
| An export check passes | A person watched the movie | Record who watched or listened, the ranges and versions covered and the review still needed. |

Use the [production review](docs/production-review.md) when the two books, ledger and actual edit disagree. Keep the real edit and proposed variants separate. Never revise an approved story, invent a take or silently remove an unresolved interval to obtain a pass.

## Direct the correction pass

Start with the earliest moment where the viewer loses the thread. A confusing reaction may originate in a missing look two shots earlier. A floating tool may come from a bad attachment in a previous shot. Trace the cause before changing a later symptom.

| Pass | Work at this stage | Evidence to keep |
| --- | --- | --- |
| Story and edit | Identify the choice, its cost and the change that carries into the next scene. Compare a short alternative against the original at equal loudness. | First misunderstood beat and a fresh retelling |
| Blocking and acting | Use simple geometry, audible dialogue, readable hands and a stable camera. Solve direction, weight and intent. | Continuous action across the cut from the viewing camera and a diagnostic angle |
| Picture and world | Check the same action with costume, hair, moving background, practical light, effects and lens treatment. | Clean and finished moving excerpts at the same time and size |
| Sound and language | Track the room under every line, identify the lead sound, check each dub against its own performance and inspect the actual captions. | Aligned stems and a decoded clip from each language |
| Continuity | Screen the rebuilt sequence in context, then the full revision. Check new problems introduced upstream and downstream. | Exact versions, reviewed intervals, unresolved defects and rollback files |

Keep a private row for each cut. Record the outgoing action and sound, the first meaningful detail after the cut, the information the audience now has, and what changes if the shot disappears. Use this to diagnose repetition or a missing link. Preserve deliberate pauses, disorientation and dramatic irony when the approved story calls for them.

## Make the opening understandable

Watch from the first frame through the first change of time or place without reading the synopsis. Reconstruct the sequence using only what a viewer can see or hear.

| Beat | Repair in the existing edit | What the viewer should be able to tell |
| --- | --- | --- |
| Orientation | Hold a readable location and show the people sharing a specific activity. Let the room sound establish the space. | Where are we, who is together and what matters to them? |
| Interruption | Separate the signal, the reaction and the decision. Keep the direction of the look and the exit clear. | Who leaves or acts, and what prompted it? |
| Consequence | Show a working object before it fails. Link a visible change to the change in sound, then show the person affected and the response. | What stopped, who is at risk and what did someone do about it? |
| Transition | Carry one distinctive gesture, object or framing across the cut. Use an approved time cue if the visual match alone is ambiguous. | Who are we following now and how much time has passed? |

Preserve any mystery about the underlying cause. Fix staging, contrast, sound perspective and reading time first. Keep dedication and title text readable in each language. Propose any new exposition separately. Ask an unbriefed viewer to retell the opening in their own words. Record misunderstandings and the exact cut reviewed. An editor's prediction cannot stand in for this test.

### Diagnose where the opening fails

- **The viewer remembers the event but cannot name the person affected.** Show the relationship through a repeated behavior before the interruption. Hold the listener's reaction long enough for the consequence to register. Check whether titles compete with the decisive look.
- **The viewer hears danger but sees no change.** Establish a moving part or reflected light in its normal state. Repeat the framing when it changes. Let an affected person respond to that specific change. Test the sequence muted.
- **The viewer thinks the next scene follows immediately.** Compare wardrobe, surroundings, object wear, a repeated gesture and any approved time card. Carry one recognizable detail through the cut and let another reveal elapsed time. Check that a continuing sound does not imply continuous action by mistake.
- **The viewer thinks a later exception breaks a rule.** Reconstruct the first demonstration, the exception and the payoff side by side. Show the relevant difference in place, equipment or behavior before it matters. When a barrier matters, put the effect and the protected side in one readable composition.

For a fresh screening, ask for a retelling before providing names or explaining rules. Record the first point of confusion using the viewer's own words. A second viewing by the same person tests whether a clue is discoverable. Use a new unbriefed viewer to test first impressions after a repair.

## Direct the performance across the cut

1. Write the immediate objective of each person in the scene. Mark when the speaker commits, when the listener understands and when the audience can tell. Give each change a visible consequence such as a grip stopping halfway, a glance away or a delayed reply. Avoid a gesture on every word.
2. Watch the listener alone. Check the actual target of the gaze, convergence at close range, head follow, breath and recovery. Vary blink timing with attention. Verify that nobody reacts to a sound or disclosure before they could perceive it unless the script establishes prior knowledge.
3. Match the acting to the selected take. Mark breaths, stressed syllables, lip closures, contact sounds and overlaps. Compare jaw, cheeks and tongue through the whole phrase. Test the silent lead-in and return to rest. Keep the speaker listening after their line ends.
4. For a dub, preserve the intent, form of address, interruption, reaction and physical sync points. If the meaning lands later, adjust the localized take or face timing within the approved cut. Escalate changes to story timing. Keep the review for each language separate.
5. With captions enabled, check the fastest exchange, longest translated line, darkest shot, tightest face and every on-screen notice. Break lines by meaning. Preserve combining marks, names and speaker identity. Retest on a small screen and prevent text from giving away a reveal early.

## Make camera movement and geography legible

- Draw a small overhead map for a difficult sequence. Mark entrances, light sources, action axis, eyeline targets and the travel of each actor and prop. Check screen direction through a reverse. If the camera crosses the axis, show the crossing or re-establish the new geography.
- Name what a move reveals or withholds. Compare a locked view with the move from the same start. Check acceleration, landing, horizon, foreground clearance and the moment the eye reaches the subject. Let focus travel to the relevant depth without repeatedly searching.
- Track the point of attention at the cut. If a viewer misses the handoff, compare the outgoing and incoming silhouettes, contrast, gaze direction and action phase. Test earlier and later cuts using handles in a private alternate. Keep approved duration and sync points intact.
- For fast action, screen once without shake, motion blur or particles. Establish who initiates, where force lands, which support takes the load and where each person recovers. Restore the effects one at a time and retest readability at normal speed.

## Distinguish a place from the film title

- Check each on-screen name against its role in the approved script. Preserve a deliberately different venue name, translated sign or earlier identity. Flag accidental spelling differences separately.
- Establish the original sign in context with enough light and time to read it. If the ending combines separate surfaces, show where the second element comes from. Motivate the change with actual light, action or camera travel. Check parallax, masks and reflections throughout the move.
- Hold the resolved title at the intended viewing size. Check letterforms, spacing, crops, subtitle clearance, translated text and the cut into credits. See whether an unbriefed viewer can name the place, read the final title and explain the change.

## Repair contact and overlap throughout the film

1. Mark every reach, handoff, planted foot, grip, release, embrace, seated pose and interaction with machinery. Include background people, hair, clothing, accessories, supports, doors and moving vehicles. Check scale, costume, device placement, handedness and object ownership across cuts.
2. Review at speed, then step through approach, first touch, load, hold, release and recovery. Include in-betweens, held poses and the two adjacent cuts where available. Inspect the delivery camera, an unblurred silhouette and a second angle or depth view. Separate intentional overlap in projection from actual mesh penetration, floating contact, sliding or a broken wrist pose.
3. Correct the source. For a bad grip, fit fingers and thumb to the surface, align wrist and elbow, match the prop pivot and blend the constraint into and out of contact. Check pressure, weight transfer, cloth clearance, shadows and follow-through. For a moving support, measure drift in its local coordinates and check the gap separately. A hovering hand can have zero drift.
4. For a hidden action with sound geometry, adjust staging or framing to separate silhouettes. Keep faces, headroom, sightlines, hands and essential props readable. Never conceal a collision with a crop, darkness, blur or a subtitle.
5. Check the repaired motion on the preview rig and repeat on the detailed rig when available. Mark untested versions pending. Retest every use of a changed shared rig, animation routine or prop, including reverse shots.

### Debug a difficult grip

| Symptom | Inspect first | Repair and confirm |
| --- | --- | --- |
| Thumb disappears inside a handle | Evaluated skin after retargeting, corrective shapes and subdivision | Fit the thumb pad to the actual surface. Check opposing fingers individually under load. |
| Prop jumps at pickup | World transforms immediately before and after switching parents | Match the incoming transform and velocity. Blend influence without driving the prop twice. |
| Two people seem to own the same prop | Giving grip, receiving grip and the frame where the load transfers | Allow a brief shared hold. Keep one continuous object path and show the giver releasing after support arrives. |
| A planted foot swims on a vehicle | Heel and toe positions relative to the moving floor | Pin the loaded area, then roll through the toe. Preserve vehicle motion and body balance. |
| Sleeve cuts the wrist only in motion | Interpolated poses, cloth cache, collision thickness and shutter interval | Correct the source path or simulation. Rebuild with preroll and inspect fractional frames around contact. |
| A hand vanishes behind a face | Depth view, opposite angle and silhouette of the delivery camera | Separate the action in time or space. Recheck that the same gaze and intent survive the repair. |

For a closed prop, use the optional [Blender contact exercise](docs/film-production-tools.md#inspect-a-moving-grip-in-blender) on one intended contact patch at a time. Pair it with the [drift test](docs/film-production-tools.md#a-measurable-contact-test). Record the tolerances and the reason for them. Sample the actual motion between keys. A clean numerical result leaves unsampled surfaces, camera visibility and acting to visual review.

## Make effects change the world

Trace one cause through the foreground, middle distance, background and soundtrack. Keep a record of what returns to normal and what stays changed. Use the approved rules of the world for impossible effects.

| Event | Visible response | Continuity check |
| --- | --- | --- |
| Light or power change | Source, cast shadow, bounce on skin, reflection in glass and any residual glow | Compare both angles with exposure held fixed. Check that unrelated sources retain their own behavior. |
| Impact or heavy movement | Anticipation, compression, recoil, displaced objects, dust and settling | Match direction, mass, reaction delay, contact sound and the final resting place through the next cut. |
| Rain, wind or spray | Shelter boundaries, cloth and hair response, wet edges, runoff and disturbed surfaces | Carry wetness and wind direction across reverses. Change sound perspective when moving indoors. |
| Moving crowd or vehicle | Individual routes, wheel contact, boarding, passengers, braking and bystanders | Track a recognizable extra or object through occlusion. Check speed, spacing, reflections and the absence of looping resets. |

Compare a clean render, effects only and the composite over consecutive frames. Inspect hair edges, depth overlaps, contact shadows, reflected movement, motion vectors, exposure pumping and denoiser shimmer. Compare the encoded result with the source at equal scale. If the defect first appears after encoding, investigate the export before rebuilding a scene.

## Restore the world behind the dialogue

Spot every interval against picture. Mark ordinary ambience, deliberately reduced perspective, unscored action and protected digital silence separately. An instruction to leave out music still allows the sounds of the room.

- **Find the missing layer.** Solo dialogue, background, Foley, effects, music and returns. Compare the source, edit, bus routing, mute automation, sidechain gain, language mix, selected export track and decoded file. Speech can hide an empty background. Inspect under lines as well as between them.
- **Follow the space.** Establish an appropriate bed for each location. Carry it through reverse shots, changing distance and filtering with doors, windows, weather and point of view. Time breaths, fabric, steps, switches, impacts and machinery to the visible cause. Let a failing device lose its own sound while the rest of the world continues as directed.
- **Protect deliberate quiet.** Preserve subjective dips and music rests. Where the master requires exact zero, derive sample boundaries from the timeline and actual sample rate. Stop sends, tails and crossfades before the interval. Check every channel of the lossless master and each aligned decoded export. Check the moments immediately outside both edges for clipped actions, unwanted leaks and late returns. Never mute the test input to make it pass.
- **Listen again.** Compare the revised mix at matched level on headphones, small speakers and in mono where available. Confirm dialogue clarity, spatial continuity, synchronization and a natural return from quiet. Inspect unexplained drops, repeated loops and peaks. A nonzero signal or a successful decode cannot prove the right sounds are present.

For repeatable checks, use the workshop exercises on [background gaps](docs/film-production-tools.md#find-a-missing-background-under-speech) and [protected silence](docs/film-production-tools.md#check-a-protected-interval-for-digital-silence). Keep the results beside the private cut.

### Build a continuous sound perspective

1. Walk through the scene by ear. For each change of viewpoint, record the space, distance, barrier, continuing sounds, new sounds and the one detail the listener should notice. A room can remain alive while its dominant machine stops.
2. At each transition, decide whether the incoming sound starts early, the outgoing sound carries over or the perspective changes exactly on the cut. Check the transition with the score muted. Keep a hard break where the story calls for one.
3. Compare the original score entrance, a delayed entrance and an unscored pass at matched listening level. Choose the version that best supports the decision on screen. Preserve the room under the music. Remove a cue that masks an important clue or predicts the turn too soon.
4. Compare language mixes at the same picture event. If one loses ambience, inspect the dialogue sidechain, gain automation and effects returns during that actual take. Check consonants, soft reactions and effects after mono summing. Listen to the exported track selected by the player.

Use the [worked sequence](docs/film-production-tools.md#direct-a-fault-across-four-shots) to practise a complete repair from setup through playback.

## Rebuild and verify

- Reconcile every spoken cue against each language ledger. Check listener reactions, pronunciation, lip sync, subtitle timing, line breaks, script shaping and closing notices. Keep text clear of faces, actions and signs. Obtain a fluent review for each dub and label temporary voices.
- Rebuild changed shots, temporal dependencies, affected mixes, captions and exports only. Invalidate shared work by its actual inputs. Keep a reproducible list of reused outputs. Recheck duration, first and last frames, cadence, chapters, audio offsets and caption coverage on each decoded copy.
- Save short before and after clips with adjacent action and sound for the opening, each defect class and the title reveal. Screen every revised copy continuously. State whether each check was measured, watched, heard or still needs a person. Sampled stills and automated checks leave playback pending.
- Keep the previous revision available until the replacement passes. On regression, restore the last good revision for review and preserve the failed evidence. A corrected preview grants no approval for final rendering, publication or release.

For each compatible single-language file, run the [decoded export check](docs/asset-tools.md#check-the-delivered-file) with the actual approved frame count, size, rate and sound intervals. Keep any failed range in the private review log. Check the background stem separately when dialogue could hide missing ambience.

## Private handoff

Separate a blocking defect, an unreviewed item and a polish suggestion. Hold the affected version for a broken causal link, impossible contact, lost line, missing sound, protected silence leak, unreadable title or other failed acceptance criterion. A missing playback review remains open. Describe optional refinements separately so they cannot hide a blocker.

Use the existing issue tracker or a table with one row per defect and affected version.

| Shot and range | Language | Observed fault | Source repair | Evidence and retest | Owner or open decision |
| --- | --- | --- | --- | --- | --- |
| ID and [in, out) | Picture or mix | What the viewer saw or heard | Changed input and dependants | Before and after clips, test result, reviewer | Remaining blocker or acceptance |

Update the private checkpoint with the revised files, rollback location, missing evidence and outstanding decisions. Keep unresolved comprehension, contact, audio and localization defects open even when technical checks pass.
