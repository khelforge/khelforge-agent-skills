# Animatic correction instructions

Use these instructions when a filmmaker asks for a correction pass on an existing cut. Work inside the authorized private film project. Apply the repairs there when edits are authorized. Keep the screenplay, shot records, media, machine details and review evidence out of this repository.

## Start from the cut the viewer saw

1. Read the project instructions, checkpoint, current production master, approved shot plan, dialogue ledger, sound map and latest review notes. Identify the actual exports by revision, language and digest. Record missing inputs. A prototype, a script and a full animatic serve different purposes.
2. Preserve the previous cut, source edits, prototype and working caches. Work in a new revision. Keep the existing story, credits, timing, deliberate holds, aspect ratio and language variants. If plans disagree, trace the edit to the last approved decision. Keep alternate dialogue, new scenes and changes of meaning separate for review.
3. Use local tools and cleared local assets. Leave cloud rendering, external uploads and paid services off. Check the project's worker lock, pause control, sensors, thermal limits, memory and disk before heavy work. After a guard trip, test recovery with a bounded job before resuming. Stop dispatch on missing required readings or a failed guard.
4. Build the shot list from the cut. Reconcile omitted, split, renamed and added IDs, title cards and credits. Use zero-based frame ranges with exclusive ends. Map drawn poses to delivery frames. Count a held pose once for drawing work and its full duration for timing, motion and sound.

Record each complaint against the affected ranges and search the rest of the film for the same fault. Review each language at normal speed with its actual sound and captions. Use muted and audio-only passes to isolate causes. If playback or the source is unavailable, keep that review open and continue the checks that are possible.

## Make the opening understandable

Watch from the first frame through the first change of time or place without reading the synopsis. Reconstruct the sequence using only what a viewer can see or hear.

| Beat | Repair in the existing edit | What the viewer should be able to tell |
| --- | --- | --- |
| Orientation | Hold a readable location and show the people sharing a specific activity. Let the room sound establish the space. | Where are we, who is together and what matters to them? |
| Interruption | Separate the signal, the reaction and the decision. Keep the direction of the look and the exit clear. | Who leaves or acts, and what prompted it? |
| Consequence | Show a working object before it fails. Link a visible change to the change in sound, then show the person affected and the response. | What stopped, who is at risk and what did someone do about it? |
| Transition | Carry one distinctive gesture, object or framing across the cut. Use an approved time cue if the visual match alone is ambiguous. | Who are we following now and how much time has passed? |

Preserve any mystery about the underlying cause. Fix staging, contrast, sound perspective and reading time first. Keep dedication and title text readable in each language. Propose any new exposition separately. Ask an unbriefed viewer to retell the opening in their own words. Record misunderstandings and the exact cut reviewed. An editor's prediction cannot stand in for this test.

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

## Restore the world behind the dialogue

Spot every interval against picture. Mark ordinary ambience, deliberately reduced perspective, unscored action and protected digital silence separately. An instruction to leave out music still allows the sounds of the room.

- **Find the missing layer.** Solo dialogue, background, Foley, effects, music and returns. Compare the source, edit, bus routing, mute automation, sidechain gain, language mix, selected export track and decoded file. Speech can hide an empty background. Inspect under lines as well as between them.
- **Follow the space.** Establish an appropriate bed for each location. Carry it through reverse shots, changing distance and filtering with doors, windows, weather and point of view. Time breaths, fabric, steps, switches, impacts and machinery to the visible cause. Let a failing device lose its own sound while the rest of the world continues as directed.
- **Protect deliberate quiet.** Preserve subjective dips and music rests. Where the master requires exact zero, derive sample boundaries from the timeline and actual sample rate. Stop sends, tails and crossfades before the interval. Check every channel of the lossless master and each aligned decoded export. Check the moments immediately outside both edges for clipped actions, unwanted leaks and late returns. Never mute the test input to make it pass.
- **Listen again.** Compare the revised mix at matched level on headphones, small speakers and in mono where available. Confirm dialogue clarity, spatial continuity, synchronization and a natural return from quiet. Inspect unexplained drops, repeated loops and peaks. A nonzero signal or a successful decode cannot prove the right sounds are present.

For repeatable checks, use the workshop exercises on [background gaps](docs/film-production-tools.md#find-a-missing-background-under-speech) and [protected silence](docs/film-production-tools.md#check-a-protected-interval-for-digital-silence). Keep the results beside the private cut.

## Rebuild and verify

- Reconcile every spoken cue against each language ledger. Check listener reactions, pronunciation, lip sync, subtitle timing, line breaks, script shaping and closing notices. Keep text clear of faces, actions and signs. Obtain a fluent review for each dub and label temporary voices.
- Rebuild changed shots, temporal dependencies, affected mixes, captions and exports only. Invalidate shared work by its actual inputs. Keep a reproducible list of reused outputs. Recheck duration, first and last frames, cadence, chapters, audio offsets and caption coverage on each decoded copy.
- Save short before and after clips with adjacent action and sound for the opening, each defect class and the title reveal. Screen every revised copy continuously. State whether each check was measured, watched, heard or still needs a person. Sampled stills and automated checks leave playback pending.
- Keep the previous revision available until the replacement passes. On regression, restore the last good revision for review and preserve the failed evidence. A corrected preview grants no approval for final rendering, publication or release.

## Private handoff

Use the existing issue tracker or a table with one row per defect and affected version.

| Shot and range | Language | Observed fault | Source repair | Evidence and retest | Owner or open decision |
| --- | --- | --- | --- | --- | --- |
| ID and [in, out) | Picture or mix | What the viewer saw or heard | Changed input and dependants | Before and after clips, test result, reviewer | Remaining blocker or acceptance |

Update the private checkpoint with the revised files, rollback location, missing evidence and outstanding decisions. Keep unresolved comprehension, contact, audio and localization defects open even when technical checks pass.
