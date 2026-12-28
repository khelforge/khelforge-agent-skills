---
name: film-production
description: Teach, plan, make or review an original narrative film from screenplay through delivery. Use for animatic corrections, unclear openings, overlapping hands and props, missing background sound, title reveals, screenwriting, character arcs, film bibles, cinematic 3D or live action, multilingual performance, physically grounded motion, photoreal vehicles and environments, VFX, render optimization and recovery after interruptions, score, editorial continuity, clearances and YouTube release. Adapt to the authorized stage.
license: MIT
---

# Film production

Make the audience understand a decision before spending a frame on its consequences. Work from the supplied private film master. This workflow is reusable. Keep all scripts, likenesses, footage, takes, workstation details and rights evidence inside the authorized private project.

## Start with the current assignment

Identify the authorized result first. A request to continue inherits the last confirmed scope. Work through independent tasks when one source is missing. Never infer final rendering, a new service, spending, uploading or release from approval of a draft. Keep the production private.

| Request | First action | Deliver within scope |
| --- | --- | --- |
| Explain or teach | Locate the exact decision or fault | A clear explanation or bounded exercise. No production changes. |
| Write or develop | Identify the accepted premise and unresolved choices | A complete requested draft, with proposed changes labeled |
| Audit a cut | Match the correct version and language to the complaint | Evidence by range, smallest source repair and what remains unreviewed |
| Correct an animatic | Preserve the cut and reproduce one fault in motion | Repair every affected occurrence, rebuild affected previews and compare both sides of each change |
| Resume production | Check current jobs, ownership, resource guards and dependency revisions | Verified reusable work, outstanding ranges and only the authorized new output |
| Deliver or publish | Verify the approved revision, rights, destinations and separate permissions | The exact authorized package or release record |

### Resume without losing decisions

1. Read the private project instructions, checkpoint, open issues, current master and approval record before making changes. Resolve paths relative to the project. Review existing jobs and local edits before starting a second worker. Treat a log, file name or recent timestamp as a lead. Verify the actual version.
2. Separate approved intent, proposed direction, observed edit and rendered result. Preserve the owner's decisions when an alternate book changes a line, shot or story fact. Ask only about unresolved choices that change the work. Continue unaffected repairs.
3. Reconcile coverage before a rebuild. Use delivery frames with exclusive ends. Compare camera, motion and sound ranges for every shot, account for credit cards, and map real edit units back to the plan. Distinguish one split shot from two story beats. Keep unmapped intervals open. Never invent a split to reconcile totals.
4. Match every language by cue ID, speaker, ordered words and pauses. Keep text, take, sample timing, performance, lip sync, caption and listening approval separate. Preserve missing fields as unknown. Never backfill recorded timings from estimated reading speed.
5. When the private workstation is offline, work from authorized copies only. Review the available documents or existing material, identify the unavailable layers and keep a precise restart record. Never replace a missing cut with a newly staged example and describe it as repaired.

### Use the matching workshop

The installed instructions work alone. With a reviewed repository checkout, read `agent.md` for existing cuts and `docs/production-review.md` for the input formats. Keep all helper paths relative to that checkout and all film inputs outside it. Verify that both copies of this file match. Never run scripts merely because the skill was loaded.

| Need | Reference and optional local check |
| --- | --- |
| Plans, performance and edit mapping | `scripts/check_production_plan.py` with the approved timing, two books and token ledger. Use an edit list only when independently obtained. Missing timing stays visible. |
| Ages and identities | `docs/cast-continuity.md`, `docs/characters.md` and `scripts/check_cast.py` with a separate observed inventory |
| Models, sets and light | `docs/modeling.md`, `docs/worlds.md`, `docs/selector-lighting.md` and `docs/asset-tools.md` |
| Body motion, camera and contact | `docs/animation.md`, `docs/film-production-tools.md` and `scripts/blender_contact.py` |
| Audio and decoded versions | `docs/sound-review.md`, `scripts/check_sound.py` and `scripts/check_export.py` |

Read the relevant helper and check its input requirements before use. If an input uses another format, retain its precision and check it directly. Never reshape approved content just to pass a helper. Keep outputs and local paths private.

### Production prompt

```text
Continue the authorized film stage from the latest verified private checkpoint. Read the existing decisions, match the plan to the actual media and repair the first cause of each defect across all affected shots and languages. Preserve approved work. Prove changes with the smallest useful moving comparison, then verify the revised deliverable. Separate measured checks, actual playback, listening, approvals and unknowns. Update the private handoff with the result, unresolved evidence and rollback path.
```

## 1. Establish scope and evidence

- Resolve the project root, film master, current brief, approved exceptions, release owner, maximum running time including credits, frame rate, languages, delivery formats and permitted actions. Record the approved picture size as rendered pixels, for example native 3840 by 2160. Separate writing, development, prototype, full production, external transfers and release. Respect active jobs. A request for the script alone ends with a complete script.
- Try a user-specified path first. If given a project folder, check its private docs for a single clearly matching film master. Resolve conflicting versions by evidence. Ask only if an unresolved conflict changes the work. If starting from zero, mark choices as proposals and produce the requested original material.
- Keep one private master with a revision record. For each item use proposed, built, observed, approved or blocked and attach the relevant source, version, cut time, test or decision. A green command establishes only what it measured. Preserve prior accepted work and recheck dependants of changed items.
- Use original people, fictional worlds and distinct designs. Translate style references into craft attributes such as scale, dramatic restraint and coherent light. Never import another production's characters, signature shots, branding, music or recordings as shortcuts.

### Choose tools by task

Start with the approved project pipeline. The examples below are alternatives where relevant. Reading this workflow requires no media installation. Inventory only the tools needed now. Record versions, local availability, rights, inputs, outputs and one representative check. Treat an untested feature as unverified. Ask before any unapproved install, paid job or external transfer. When a tool is missing, continue independent work and flag the exact affected deliverable.

| Task | Example tools | Handoff and acceptance |
| --- | --- | --- |
| Script, continuity, rights | Markdown, CSV, Git for approved text | One master plus cue, shot and rights records. Check IDs, versions and time budgets. Keep restricted files private. |
| Boards and pacing | Blender cameras, Kdenlive proxies | Time a continuous rough cut with temporary sound. Keep the working frame rate and mark temporary assets. |
| Cast and wardrobe | MPFB, Blender sculpting, materials, hair and cloth | Save a rigged character with licensed inputs. Test skin, clothing, eyes and hair in motion under neutral light. |
| Unrigged deforming meshes | UniRig on a duplicate | Verify bind pose, joint placement, weights, retargeting and contacts for each age. Keep rigid mechanisms separate. |
| Measured locations | MapAnything with the reviewed Apache checkpoint | Solve from overlapping views. Test scale on a second measure and reproject a reserved view. |
| Prop studies | Hunyuan3D 2.1 where terms and memory allow | Inspect hidden surfaces, retopologize and rebuild grips and joints. |
| Surface and light references | Poly Haven | Track the asset and license, check scale, reflected light and motion, then reopen with local dependencies. |
| Body and hand acting | Rigify or existing armature, BVH motion, Blender constraints | Retarget to actual proportions. Verify planted feet, balance and loaded grips against the moving support. |
| Dialogue and dubs | Microphone and Ardour, or authorized Qwen VoiceDesign and Chatterbox models | Keep one approved identity per role and one WAV per take and language. Review pronunciation, breath and intent. |
| Facial acting and captions | Blender shape keys, Whisper or faster-whisper, Kdenlive | Correct the transcript and time mouth shapes to each take. Export reviewed captions separately. Recognition cannot prove lip sync. |
| Sets, vehicles and wildlife | Blender geometry, Geometry Nodes, armatures and constraints | Instance distant details. Rig moving parts and hero creatures. Test contact, wheel rotation, glass, doors and wind across cuts. |
| Effects | Blender cloth, rigid bodies, gas, fluid and particle systems | Bake versioned caches. Check collisions, scale, secondary motion, damage and settling through the next cut. |
| Light and picture | Blender viewport or EEVEE for layout, Cycles for finals, OptiX on tested hardware | Inspect a representative frame and a moving segment. Keep resumable image sequences with approved colour treatment. |
| Composite and grade | Blender Compositor, OpenEXR, project colour configuration | Preserve linear passes where needed. Check edges, flicker, skin and shadows after the intended display transform. |
| Music, Foley and mix | Ardour, Audacity, cleared instruments and samples | Compose original cues, edit clean sources and deliver separate aligned stems. Check speech and intentional silence on actual playback. |
| Edit and delivery | Kdenlive, FFmpeg, ffprobe | Relink full-resolution sources. Inspect streams and timestamps, decode all required tracks, then watch each finished version. |
| Release | Rights ledger, checksums, destination review tools | Match approvals to final files. Use YouTube Studio only for authorized actions. Inspect the actual delivered tracks and captions. |

Where a tool improves a shot, run a bounded local trial on cleared inputs and compare with the original in motion. Check code and weight terms separately. Record actual use, skips and rollback. With the repository available, follow `docs/asset-tools.md` for the procedures and use `scripts/check_export.py` for compatible single-language exports. The instructions remain usable without these optional programs.

When a take changes, review the mouth pass, listener, captions and mix for that language. When a cut length changes, recheck both adjoining shots, downstream timing, effects, music, credits and exports. Keep verified unrelated work.

### Teach through a working shot

When asked to teach, use the requested craft level and build one continuous scene in stages. For every lesson show the intended audience reaction, prerequisites, tool choices, exact operations, a worked example, a variation for practice, a common failure, a repair and a review test. Explain why the change works. Supply a readable exercise or a playable result as authorized. Compare the same frames before and after. Do not assume learning or approval from an example.

**Practice scene at 24 fps.** A ferry pilot has room to rescue one swimmer. Her missing father taught her a three-tap signal. She hears it from the water behind the boat just as she reaches a stranger. She commits the only sling to the stranger. Work entirely in simulation for dangerous action.

1. **Write and edit.** Draw the two sound sources and the exit on a plan. Cut three beats on a 144-frame timeline. Wide [0,48) establishes the swimmer and trailing wake. Close [48,96) starts on the pilot's hand as the taps pull her gaze aft. Over her shoulder [96,144) lets us see the sling land and her hand stay open. Carry the final tap across the cut. First try her saying “Take it.” Then test silence. Ask which version makes her decision clearer and whether a first viewer needs an earlier setup for the signal.
2. **Direct the performance.** Put the sling pivot in the palm. Block the planted foot and moving deck first, then hips, reaching shoulder and individual fingers. Match object and hand transforms on release, preserve momentum and animate the lighter returning arm. Track the sole in deck space. A fixed foot in world space slides on a pitching boat. Compare at speed and from the side.
3. **Build the effect.** Solve the landing point with a proxy surface before adding spray. Animate displacement from first contact, carry the ring on the current, then add directional droplets, fine mist, local foam and wetness. Cache each dependency with handles outside the cut. Keep the passing rail in front, and put the sling's reflection, occlusion and contact in the water render. If the ring floats, inspect surface height and contact shadows before increasing splash size.
4. **Integrate the shot.** Render a low-resolution beauty and diagnostic layers. Inspect the silhouette without motion blur. Compare a clean plate or base render with the composite. Restore matched shutter, defocus and grain once. Check a high-contrast edge against light and dark backgrounds. Solo the taps and impact before adding engine and score. If the rescue reads only with music, restage the hand and eyeline.
5. **Prove transfer.** Repeat with the boat turning and a longer dub. Preserve the choice, re-evaluate contact, world velocity, reflection, wind and sound direction. Supply a timecoded correction and list what remains blocked. An unresolved dub grant stops that use. Continue with an authorized silent version if within scope.

For a longer walkthrough, read `docs/film-production-tools.md` in the collection or the separate guide supplied by the user when available. The exercise above also works with this file alone.

### Mandatory rights review

Apply this production rule at intake, before each new use and again at delivery. The MIT notice covers reusable repository material. It grants no permission over a separate film. Keep private works and agreements out of shared prompts, public examples and test fixtures.

1. **Freeze the writing.** Give the premise, treatment, sources, screenplay, scene revisions, dialogue, improvisations, lyric sheets, translations, subtitles, dub scripts, title cards and promotional copy stable IDs and version digests. Record the actual author, adapter, contributor, source, human edits and any model, terms and input provenance. Leave unknowns explicit. Map every line in every language to evidence. One documented grant may cover many IDs when its scope does. Do not assume exclusive ownership, registration or copyright in each phrase.
2. **Trace permission.** Link every element to an evidenced basis for the precise use, such as documented original creation with chain of title, a signed agreement, applicable licence or verified public-domain basis. Check adaptation, translation, performance, recording, editing, accessibility, sync, promotion, platforms, commercial use, territories, duration, credit, payment conditions and permitted redistribution. Request qualified review where the basis is uncertain. Never sign, certify or invent permission.
3. **Separate layers.** Track performance, likeness, voice reference, synthetic recreation, training and reuse separately. Check guardians and locations where relevant. Separate lyrics, melody, arrangement, performers, samples and master recording. Audit footage, motion, characters, textures, fonts, marks, tools, weights and model outputs. Preserve restrictions, attribution and required notices in the actual deliverable.
4. **Decide by use.** Record item ID, revision, locale, grant ID, scope, private evidence reference, reviewer, review date, expiry, required obligations, affected outputs and decision. Missing, expired, disputed, changed or out-of-scope evidence means HOLD for the affected use. Exclude or replace the material, then recheck every derivative. Continue independent authorized work. A credit, receipt, platform check or AI output alone cannot resolve a gap.
5. **Check both directions.** From each locked export walk back to its used items and grants. From a changed line walk forward through recordings, face passes, subtitles, promos and archived cuts. Require documented clearance of every included use and separate owner approval of the exact delivery. A missing ledger or a blank entry cannot pass. Keep evidence private even after release.

## 2. Write a film that can be cut

1. State the dramatic question, personal need, opposing belief, deadline, irreversible choice and price. Give each major character a private objective, blind spot and an action that changes the outcome. Limit the audience to information earned on screen.
2. Start with a physical event that matters. Integrate creator credit and purpose into the action. Map every setup to a payoff, every rule to an observable test and every revelation to an earlier clue. Resolve this installment before inviting the next. Credits and required notices consume screen time.
3. Write every scene in full. Record place, time, incoming action, specific obstacle, dialogue and silence, listener behavior, turn, outgoing motion or sound and next location. Read it aloud. Cut explanations already conveyed by blocking. Distinguish a laugh of fear from a gag that cancels grief.
4. Chart geography, travel time, weather, damage, costume, knowledge, screen direction and prop custody. For each cut identify the unanswered question, eyeline or motion, outgoing sound and first meaningful detail of the incoming frame. Establish a new axis before reversing it. Show a visible reason for any time jump.
5. Assign stable scene, shot and utterance IDs. Use integer frames and inclusive in, exclusive out. Check that contiguous intervals cover the film once. Budget overlaps explicitly. Reconcile screen time against story clocks and explain ellipses. Time a table read in each language, then a full animatic with room tone, temp effects, title and end cards.

### Build the story from a choice

- Give the audience a concrete question, a reason to care now and two plausible outcomes with different costs. Show the protagonist solving an ordinary problem with a habit that will later fail. Let the opposition protect something a reasonable person could value.
- Work backward from the final action. Plant the ability, relationship, rule and price it requires. Test the rule on a small consequence before relying on it at scale. Make a reversal change what an earlier detail meant. Pay off the central choice before introducing an open question.
- For every scene record whose plan drives it, the tactic, resistance, new information, decision, cost and what becomes possible next. Track what each person and the audience know separately. Remove a scene in a paper edit. If no later decision changes, combine it with another beat or give it a consequence.
- Read the scenes straight through. Swap two speakers' lines as a diagnostic. If they still fit, change the tactic, rhythm or withheld fact in a proposed revision. Test the silent cut with a fresh viewer before explaining the story. Record their actual reading.

## 3. Cast and direct people

### Build assets for the performance

1. Begin with the closest planned camera, an agreed scale reference, moving envelope and most difficult contact. Place the cast, seats, ground, tools and route in a shared blockout. Test the full action before detailing the mesh.
2. Separate rigid pieces by real pivot, sliding axis or attachment. Fit surface loops to actual bends. Test silhouette, topology, normals, UV stretch, material response and wear under a moving light. Give the proxy and final asset matching landmarks, roots, grip offsets and control semantics.
3. Build a performer in stages. Test skull and eye placement, lid closure, mouth interior, finger opposition, shoulder reach, foot roll and combined expressions. Check skin, garment layers, rigid devices and groom in motion. Keep a neutral lineup and moving deformation tests.
4. For a location, follow doors, stock, weather, utility states, individual crowd routes and working vehicles across the reverse. Let objects keep a changed state. Build what the action, camera, reflections and sound actually need.
5. Preserve the native editable file. Reopen and test the heaviest pose, proxy swap, caches, effects and external dependencies. Record the asset version and the observed limitations.

### Animate in passes

Block the decision and consequence with stepped keys. Add breakdowns that define the motion path, then inspect the curves for unintended stops or overshoot. Match world pose and velocity before a space switch. Check planted contact in support space and balance in world space. Retarget by elapsed time, repair contacts and preserve the source. Direct the eyes and listener before polishing lip shapes for each language. Add secondary motion after the driving action works. Review a clean view, a diagnostic angle and the final composite across both cuts.

For stories spanning years, map each appearance to an age, model, rig, wardrobe and physical state. Refit the body proportions, rig and movement for each stage. Preserve a recognizable habit, match a fixed location anchor and show a change with a cause. Check translated time cards, reflected people, wear, hand size, support, sound perspective and simulation history across the edit. For a requested brand, clarify the maker, setting and fictional capabilities through action. See `docs/cast-continuity.md` and `docs/selector-lighting.md` in the full repository.

When the complete repository is available, consult `docs/modeling.md`, `docs/characters.md`, `docs/worlds.md`, `docs/animation.md` and `docs/sound-review.md` for practical exercises. The example selector and audio checker are optional local tools. Review them before use. Keep private scenes, sound maps and reports out of this repository.

- Design identity sheets with age, scale, proportions, posture, voice, gaze, asymmetry, habitual gesture, relationship to touch and change under stress. Include extras, offscreen voices, children, machines and crowd reactions. Respect performer consent, access needs and age-appropriate direction.
- Review the same face in front, profile, three-quarter, movement and neutral light. Check skull and jaw landmarks, eyelid contact, gaze convergence, wet line, tear ducts, teeth, tongue, pores, skin variation, hair roots, brows and cloth fit. Use scale-correct light transport and varied roughness. Preserve real texture through grading. Reject plastic highlights, floating hair, doubled eye rotations, face drift or emotion read backwards.
- Test a thought before a line, interruption, swallow, listening hold and a restrained emotion change. Let gaze, breath, shoulders and hands react to information. Animate the listener. Time purposeful stillness. Capture authorized body and face reference where useful. Retarget to actual limb lengths, then correct contacts and silhouette by hand.
- Block walking from rest through acceleration, turns, changes in grade, stop and recovery. Track planted heel, ball and toe in world space or the moving support's space. Check pelvis travel, loaded knee, push-off, weight shift, counter-rotation and asymmetry. For a sprint show lean, acceleration, flight when appropriate, braking steps, sweat, exertion and settling. Do not accelerate a walk loop to fake a run.
- For reach, grip, lift and release show target acquisition, approach, finger preshape, first contact, compression, resistance, counterforce and recoil. Test both hands from the reverse angle. Clothing, hair and attached loads follow acceleration with distinct lag. For impact trace force through the body into support and environment. Stage dangerous action with qualified professionals or simulation.
- Lock a licensed, consented voice per role and locale. Never assume permission for cloning, reuse or training. Label each take with speaker, cue, language, intent, breath, overlap, pronunciation and exact audio in/out. Derive mouth timing from that take. Check closures, teeth and lip contact, rounded vowels, tongue placement, coarticulation and return to rest. Avoid amplitude-only jaw motion.
- Adapt each dub for meaning, register and breath. Write in the character sheet how each pair address each other in every language. In Hindi choose among तू, तुम and आप and treat a change as a story beat. Record at natural speed. Compare with a fluent listener. Reanimate visible mouth and facial timing per language when needed. Preserve reaction cuts and sync to physical events. Track ADR, pickups, accessibility captions and inconsistencies.

### Build a character an actor can play

1. Give each principal a past event, the rule they learned from it, a useful skill, a contradiction, a private desire and a limit. Express the history in an observable action. Mark proposed history separately from the approved script. Give supporting roles a task that continues outside the frame.
2. For each key relationship, specify what each person wants from the other, what they withhold, who has leverage and which action shifts it. Stage an early behavior, a costly variation and a final echo. Let a character resist change if the cost of staying the same is visible.
3. Connect design to performance. Lock scale, silhouette, facial landmarks, garment construction, repairs, handedness and voice. Record injury, fatigue, wetness and prop custody at every cut. Direct the same request in private, in public and under pressure. Check the listener's change before the reply.
4. For photographic work, test an ungraded head turn, dialogue in each locale, an uncut walk through a turn and stop, a sprint with recovery, a loaded grip and the hardest interaction. Inspect a clean wide and delivery close-up. Diagnose performance, deformation, contact or shading separately. Hold expansion where a flaw survives normal playback.

### Word and performance pass

1. Read each exchange aloud. Write what the speaker wants, the tactic of each phrase, what the listener hears and the precise beat that changes the scene. Replace repeated exposition with a decision or a visible piece of business. Preserve approved wording. Submit meaning changes as a separate revision.
2. Assign a stable turn ID. Index each spoken token by locale, take and ordinal. Exclude stage directions. Mark stressed words, pauses, breaths and overlaps from the performance. Link each token to measured audio offsets and to visible mouth events when the face is seen. Do not distribute timing by character count or add a gesture to every syllable.
3. Review visible consonants at speed and frame by frame. Compare anticipation, closure, release, cheek movement, jaw, tongue and the next vowel to the sound. Check the cut before and after each line. Mark offscreen words as such. Keep an edit log for lines that change, including dependent captions and reactions.
4. Example record fields are turn, locale, token, ordinal, source take, measured sample in, sample out, frame range, visibility, mouth event, breath, listener, retake reason and reviewer. Keep unmeasured values empty. A line is ready only after a human checks intent, continuity and pronunciation.

### World and action pass

- Survey the route from one set to the next. Account for steepness, access, travel time, weather, power, sightlines, local work and daily routines. Give each home evidence of its occupants through repairs, furniture, tools and use. Let tailoring, repairs, material, space, dryness and transport distinguish incomes without reducing a person to a stereotype.
- Inventory each visible, reflected or audible object by shot and location. Track its support, owner, starting pose, trigger, path, resistance, contact, secondary motion, sound, settled state and next appearance. Hold unforced objects still. Match position and velocity at handoffs. Preserve changed counts, stains, creases, wear and damage through occlusion and later returns.
- In homes, test locks, doors, drawers, furniture, cookware, taps, appliances, fabric, glass and switches with actual users at scale. Follow loads, airflow, fluid levels, light spill and room sound through each action. In markets, follow one sale through stock, weighing, wrapping, payment and pickup. Coordinate hands, sightlines, cart clearance, queues, weather and independent work at every depth. Audit reverse views against the same event.
- Give each vehicle a job, colour, size, turning path, drive type and sound. Show occupancy, door release, boarding, belt and seat movement, start, mirrors, steering, pedals, window operation, braking, stopping, exit and closure where motivated. Match tyre distance to rotation, load to suspension, and cabin sound to glass height. Track damage and wetness.
- Anchor distant action in real terrain. Set wind, current, sea state, rain, drainage, cloud, light and time together. Place grass, trees and debris where they could grow or settle. Animate root-to-tip response, footsteps, spray, wakes and reflected light. Give animals species-specific contacts, flight, flock spacing, rest and responses. Avoid duplicated loops, unsafe live interaction and spectacle without narrative purpose.
- For a fight or larger conflict, establish objectives, fronts, civilian routes, sightlines and a way out before the first collision. Track screen direction, moving surfaces, casualties, fatigue, force, vehicle counts and physical aftermath. Start recoil at or after contact, motivate any earlier flinch and let the attacker recover balance too. Favor readable wide action and reactions over constant cutting. Use safe simulation or qualified stunt supervision. Return to the personal consequence.

### Check photographic realism across the frame

- Match the intended lens, movement and light to cleared real references. Keep one measured layout, material scale, weather timeline and asset history across cameras. Track travel, contact, visibility, reflection, sound and persistent changes for every shot. Include effects outside the frame that cast light, move air or appear in glass.
- Test vehicles under load, including steering, independent wheel paths, contact patches, suspension, stopping, occupants and cargo. Follow doors, wipers, mirrors and seals through a reverse. Check cable tension, hull displacement or rotor airflow where applicable. Bank an aircraft to match its speed and turn radius. Tilt a drone or helicopter into its acceleration. Tie surface response, wake, spray, debris and sound to the same motion.
- Trace a gust, a runoff path and a moving light from source to consequence. Check shelter, drainage, rooted plants, local currents, wet fabric, animal footing and crowd reactions. Match parallax, haze and focus from foreground to skyline. Reject sliding textures, synchronized extras, disappearing damage and abrupt changes of detail.
- Compare a neutral pass, an unblurred contact view, the graded moving shot and both adjoining cuts. Review at delivery size and speed with and without sound. Record the frame, reference, visible fault, affected dependencies, repair and retest. Keep unseen work unverified. The workshop includes a wheel measurement and wet terminal exercise.

## 4. Photograph and finish

- Establish the set in real units with blocking, exits and light sources. Record lens, sensor, height, axis, distance, focus, movement motivation, shutter, exposure and color transform. Use perspective, negative space, foreground and parallax for scale. Keep action legible in silhouette. Match rain, eye lights, shadows, reflections, wetness and depth across edits.
- Budget one representative dialogue close-up, full-body movement and hardest layered effect before committing the sequence. Review in motion and at delivery crop. If human realism fails, isolate the failure and compare a corrected test with authorized performance capture or filmed plates before expanding scope.
- Build reusable geometry and rigs with deformation correctives. Use true spatial staging for camera travel, anatomy and physical interaction. Avoid warping stills to simulate acting. Track versions for assets, tracking data, holdouts, set extensions, simulations, render layers and grades.
- For each effect define cause, onset, scale reference, travel, contact, secondary response, residue and sound. For smoke and fire show the fuel, the spread, the layer under the ceiling, the light on nearby surfaces and the soot that stays. Test collision, conservation of direction, gravity, water runoff, cloth settling, heat, light spill, motion blur at birth and death, contact shadows and occlusion. Cache approved simulations with handles. Compare adjoining shots for resets.
- Composite in a known working space. Keep linear intermediates where applicable. Inspect masks, edges, black level, depth, lens match, denoise shimmer, clipped highlights and texture crawl. Apply one intended display transform. Review compressed dark gradients, subtitles and skin on a small display.
- Design original motifs for competing ideas, then a cue sheet with entry, exit, perspective, instrumentation and silence. Separate dialogue, ADR, Foley, effects, atmospheres, music and music-and-effects exports. Time transient effects against visible impacts and plausible distance. Check dialogue on headphones, speakers, mono and quiet playback. Measure loudness and true peaks on final decodes. Keep an unclipped master.

### Spot music and small sounds

When comparing language versions, check the bed independently under dialogue. Compare common physical events using isolated transient windows at several points. Record missing hits, a fixed offset and changes in offset separately. Verify sample origins and codec delay before editing sync. Use approved zero intervals for exact silence. Missing stems or timing references leave those checks open.

Run the cut once without score. Mark the exact frame a character learns something, then the frame the audience learns it. Decide whose point of view leads. Choose score, music in the scene, both, effects and dialogue only, or intentional silence for every interval. Split a shot when the decision changes. Background music earns its entry by changing the reading of a beat. Test an earlier entrance, a later entrance and no music at matched playback level.

- Give each cue a purpose, in and out frames, source or motif, arrangement, perspective, transition, priority sound, allowed tail, stems, rights ID and reviewer. Keep music across a cut when the question continues. End it when the next sound must land alone. Track tails on returns, delays and the master bus too.
- Map the small layers. Listen for lips, cloth, jewellery, soles, finger pressure, hinge, latch, window seals, glass, seat springs, motor load, distant traffic, insects, wind direction, room tone, reflections and the change across a threshold. Pick a lead and a supporting layer. Mute anything that competes without adding information.
- In the ferry exercise let the motor carry the wide. Clear space for three taps by thinning its upper harmonics. Test an original low string entrance only after the fingers release. Compare it with water alone. If the cue announces the decision early or masks the tap, move the entrance or remove the part. Preserve the same story priority in each dub.
- Route dialogue, breaths, Foley, backgrounds, hard effects, designed effects, source music, underscore and vocals separately where practical. Print aligned stems with documented shared effects and bus processing. Check the reconstructed mix, a dialogue-free international mix, mono, small speakers, captions, tails and the final compressed playback. Do not force every sound into every shot.

## 5. Produce under real limits

### Correct an existing animatic

For a correction request, repair the authorized preview in a new private revision. Keep the original and any approved prototype intact. Work locally. Leave final rendering and release locked until separately authorized. The repository's optional `agent.md` expands this procedure. These steps also work with this file alone.

1. Match the viewer's cut to the checkpoint, approved story, shot list, language ledgers and sound map. Reconcile actual shot IDs, held drawings, delivery frames, credits and timecode. Keep unresolved alternatives separate. Log each complaint and check the entire cut for repeats.
2. Test the opening without a synopsis. Show the relationship through action, then the interruption, choice, visible consequence and response. Establish a working object before it fails. Carry a recognizable detail through any time jump. Ask a fresh viewer what changed and who is at risk. Preserve the intended mystery.
3. Distinguish an in-world sign from the release title. Establish the sign earlier. If light or perspective transforms it, show the contributing surfaces, motivate their alignment and hold the finished title legibly. Verify each language at viewing size.
4. Step through every contact from approach to release, including intervening poses and adjacent cuts. Use a second angle to distinguish occlusion from penetration. Repair scale, pose, grip, support, cloth, prop ownership or constraint timing at source. Measure both drift and separation. Recheck loaded motion, shadows and silhouettes at speed. Retest detailed rigs separately.
5. Map ambient beds, Foley, dialogue, effects, music and intentional quiet per interval. Solo backgrounds under speech and between lines. Trace missing sound through routing and each decoded export. Restore perspective and transitions. Leave unscored passages unscored. Check protected silence sample by sample on every channel of the master and aligned decodes, including a listening check on both sides.
6. Rebuild affected dependencies under the project guards. Check every cue, translated glyph, caption, face and essential action. Screen each revised language continuously with sound, muted and audio only. Save before and after clips, exact ranges, measured results, actual viewing and listening coverage, fluent review status and rollback location. Leave unobserved checks pending. A still sequence or passing encode cannot close a motion, sound or comprehension issue.

### Trace the first failure across cuts

Work backward from the first confusing frame or missing sound to the earliest incorrect state. Keep an outgoing and incoming record of action phase, gaze target, screen direction, light, prop ownership, audible space and audience knowledge. Repair one cause at a time. Compare the complete transition at matched playback level.

- **Story and camera.** For a missed decision, separate the stimulus, recognition, choice and consequence. Test the listener's performance and the direction of attention with the sound off. For a confusing exception to a rule, show what differs before the exception matters. Test new viewers without explaining the intended reading.
- **Contact.** Inspect each loaded finger separately against the moving prop. Test the evaluated skin at fractional frames through constraint changes. Distinguish local sliding, inward penetration, an air gap and a camera obstruction. Check handoffs for a continuous object path as the load changes hands. The optional repository exercise in `docs/film-production-tools.md` measures signed distances on a closed mesh. Treat results as candidates for visual inspection.
- **World and effects.** Compare clean motion, effects and the finished composite on identical frames. Follow a change through reflected light, shadows, material response, displaced objects, environmental sound and what stays changed in the next shot. Verify recovery in motion.
- **Mix and localization.** Listen across each transition without score. Keep the continuing space audible when one device stops, except during a directed change of perspective or silence. Check the language-specific take, reaction, caption and background automation together. An alternate dub can change the timing of a clue.

Separate a confirmed defect, missing evidence and optional polish. Retest at the original failure time and on either side, then in context. Record the exact version and evidence before closing a finding.

### Resume a render

1. **Inspect before starting.** Resolve the approved revision, active worker, lock, output paths and last committed frame records. If a worker is active, observe it. If ownership is unclear, hold the queue. Never start a competing job, clear a lock on age alone or interrupt unrelated work.
2. **Identify reusable work.** Use the project's frame manifest. Freeze the expected IDs for each shot, pass and picture variant, including handles. Key each ID to the inputs that affect it, including scene and asset versions, camera, animation, simulation state, time mapping, seed, renderer, settings, resolution and colour pipeline. Keep preview and final keys separate. Share unchanged picture across languages only when timing, visible performance, text and all other picture inputs match and reuse is permitted.
3. **Reconcile once.** Compare every expected ID with a trusted completion record for that key and the current output digest. Reuse matching bytes already decoded and checked. Recover an orphan only with independent input provenance and fresh validation. Queue gaps, corrupt files and changed dependencies. Keep active files out of the queue. Never infer completion from the highest filename, file size or process exit.
4. **Schedule only the gaps.** Group adjacent pending IDs by scene and settings. Convert each `[start, stop)` to start through stop minus one for inclusive tools. Reuse a warm worker within the measured memory budget. For stateful effects, restore a compatible bake or replay from a verified earlier state with preroll. Include temporal dependencies around repairs. Write only the needed outputs.
5. **Commit each frame.** Use a unique staging path on the destination filesystem. After close, fully decode and check ID, dimensions, format and required channels. Hash the bytes, atomically promote to a new version, then atomically record the key and digest. Preserve the accepted cut. On interruption, reconcile again. Cap retries and isolate repeat failures with the last error.
6. **Respect resource guards.** Check headroom before scene builds, bakes, renders and assembly. Follow project limits for RAM, VRAM, heat, disk, job count and priority. Pause dispatch on pressure. Resume only after the configured recovery margin and stable interval. Stop affected work safely if a required guard fails. Preserve checkpoints. Never trade away quality, disable protections or start paid workers to meet an estimate.

### Measure and review

- Render finals at the approved pixel size. Treat enlarging a smaller render as a change of approved quality. Compare it with a native render of the same moving segment at delivery size, record the rendered size and the method, and use it only after the owner approves it. The frame size of a finished file does not show the size it was rendered at.
- Compare the same representative frames and moving segment at locked delivery settings. Measure startup, warm render, validation, peak memory and elapsed time separately. Test one change at a time. Reject speed gains that introduce flicker, noise, missing passes or continuity errors.
- Report verified unique frames, pending ranges, active work, blocked work and replacements without double counting. Estimate remaining time by shot class from observed throughput, including startup, retries and planned retakes. Separate unknown pauses and postproduction. See the optional restart exercise in `docs/film-production-tools.md` when available.
- Before assembly verify exact coverage once per expected ID, cadence, handles, first and last frames, audio sample counts and subtitles. Screen continuously, then muted, audio only and frame by frame at contacts, cuts and repairs. Check both neighbors and derivative exports. Log defects by timecode, severity, owner and retest. An unseen cut or unheard track stays unreviewed.

## 6. Clear and deliver

1. Repeat the mandatory rights review for each export and promotion. Reconcile obligations against the final credits, description and file hashes. Hold unresolved uses and any cut with a blocking defect.
2. After a replacement, invalidate affected caches, recheck neighboring cuts, update the manifest and screen the revised output.
3. Prepare a textless picture master, each language master, synchronized captions including meaningful sounds, audio stems, accessible alternatives as agreed, credits, checksum manifest, poster, honest title, synopsis and trailer. Verify the destination's current official rules for eligibility, audience, synthetic disclosure, promotions, licensing and encoding. Never promise audience size or revenue.
4. Distinguish local package, upload, visibility change and public release. Record approval for the exact target, versions and visibility. After authorized delivery, inspect actual playback, processing, sound, tracks, captions, credits, restrictions and links. Preserve the previous version. On a defect hold release, retain evidence and follow only authorized withdrawal or replacement steps.

## 7. Prepare the private production book

When a user asks for an entire film in one document, deliver one linked Markdown master containing the premise, spoiler-safe summary, full opening, every scene and dialogue, ending, credits, continuity rules, character and voice sheets, language cues, shot timing, camera, world, action, effects, score, delivery checks, rights matrix and a reusable continuation prompt. Mark missing media evidence explicitly. Put optional machine-readable ledgers beside it. Keep plot, specific lines and release records out of shared skill repositories.

For local release candidates, separate the generic workflow from private work. Validate links, cue coverage, frame continuity, credits, safe archive paths, checksums and a clean extraction. A documentation release never implies a motion-picture release. State limitations of client discovery, media review, clearance and publication.

## Hand off the actual state

Report the exact revision and the artifact inspected. For each issue give language, shot, delivery range, observed cause, repair, dependency changes, comparison and result. Separate technical checks from normal-speed viewing, listening, comprehension, fluent review and owner approval. Give counts with denominators and list any unexamined ranges. A probe of one joint cannot clear other contact pairs. A passing mix cannot prove a background stem was present.

For authorized edits, update the private checkpoint with the last known good version, candidate paths, reversible changes, unresolved evidence, active jobs and next safe operation. For a read-only review, give that information in the response. Do not leave a new approval requirement for work the owner already authorized.

## Review record

| Unit | Minimum review evidence |
| --- | --- |
| Scene | Intent, obstacle, choice, cost, continuity in and out, timing |
| Shot | Frame interval, lens and blocking, physical contacts, assets, dependencies, reference and reviewed result |
| Line | Source text, dub, take and timing, acting beat, listener, mouth sync, caption, reviewer |
| Sound | Start and end, music decision, perspective, priority, small details, tails, stems, grant, review |
| Asset | Origin, rights evidence, consent, credit, affected outputs, decision |
| Release | Build and hashes, language, inspections, missing evidence, authorized scope, recovery path |

Close with the actual artifact, measured results, remaining risks and the next decision that requires the owner. Never describe a plan, still image, voice transcript or short test as a finished film.
