# Film production workshop

Start with the [portable workflow](../skills/film-production/SKILL.md). These lessons use an original simulated ferry rescue. Each exercise changes the same short scene. Carry the best take forward. Keep a failed version for comparison. The point of the effect is to make the pilot's decision visible.

**Teaching prompt**

```text
Use film-production to teach me this sequence at my current level. Choose the smallest exercise that exposes the hardest problem. Name the tool, input, exact steps, reason for each choice, output and review method. Show a failure, diagnose it, change one thing and compare the same frames at speed. Then give me a different condition that tests whether the fix generalizes. Use only authorized material and actions. Mark demonstrations, untested settings, human decisions and measured results separately. Make the private rights review part of every lesson.
```

## Choose a path

For step-by-step asset work, start with the [model and material guide](modeling.md). Continue with [characters](characters.md), [sets and vehicles](worlds.md) and the [animation workshop](animation.md). Use the [local sound review](sound-review.md) for repeatable comparisons across language mixes.

| Job | Start with | Pass forward | If unavailable |
| --- | --- | --- | --- |
| Write or review | Private Markdown, CSV, timecoded notes | Scene, shot, line, sound and rights IDs | Read aloud and time a paper edit |
| Plan | Blender viewport, Kdenlive proxy edit | Blocked cameras and a timed cut | Timed boards with temporary local sound |
| Perform | Approved actors and reference, MPFB for a starting mesh, Rigify or the existing armature | Character, action, face and costume versions | Use scale proxies for staging. Leave acting unapproved |
| Voice | Microphone into Ardour, Audacity for single edits | Dry WAV takes and corrected script | Local scratch read. Test a permitted model only with suitable identity and language rights |
| Time speech | Manual waveform review, optional Whisper or faster-whisper | Corrected word cues, face keys and subtitles | Mark by ear with a fluent listener |
| Simulate | Blender geometry, constraints, cloth, rigid bodies, fluid and particles | Scene in real units, baked caches and contact sheet | Animate a proxy collision to settle timing first |
| Photograph | Blender tracking, EEVEE for layout, Cycles for final tests | Lens data, image sequences, beauty and useful passes | Reuse approved camera and renderer. Record limitations |
| Composite | Blender Compositor and OpenEXR | Scene-linear comp, viewing transform and display reference | Use the project's existing managed compositor |
| Score and mix | Ardour with cleared instruments, Audacity for cleanup | Full mix, music and effects, stems, cue sheet | Spot music on paper. Never substitute a commercial song |
| Deliver | Kdenlive, FFmpeg, ffprobe | Checked masters, captions, hashes and review log | Hold missing exports and list the exact gap |

Start with the existing versions. Check a feature on the installed build before relying on a menu name. New software, cloud transfer and paid compute require matching authority. A whole editing pipeline is unnecessary for a script review.

## 1. Build the scene before the spectacle

**Problem.** A ferry pilot recognizes a family signal behind her as a stranger reaches for the last rescue sling. One action must cost her something.

1. Establish the three taps in an earlier, unhurried exchange. Show a specific answer in the pilot's hand. Hide the source during the rescue. If the pilot reacts without setup, the viewer has to guess what the taps mean.
2. Draw the bow, pilot, rail, swimmer and second sound source. Put cameras on one side of the throw. The swimmer stays ahead on screen and the pilot must look back for the taps. Use a neutral wide to earn a reversal.
3. Build a six-second sequence at 24 fps with three 48-frame shots. Label first frame zero and exclude each out frame. Cut on the pilot's attention, then on the release. Let the last tap decay into the throw. Keep handles outside editorial duration.
4. Make a proxy edit with only motor, taps, breath and splash. Watch once muted. Can a new viewer point to both directions and name the risk? Listen without picture. Can they tell when she commits? If the geography fails, widen the first view before adding coverage.

**Dialogue exercise.** Record two authorized readings of “Take it.” In one she orders, in the other she almost apologizes. Keep the listener reaching. Mark the actual stressed syllable and the delay before the swimmer responds. Use the take that changes what the swimmer does. Test the silent version. For a dub, translate intention, give the performer a natural breath and measure that new take. A twelve-frame overrun costs half a second here. Try a pickup or an earlier offscreen entry before moving the splash.

### Direct a fault across four shots

Try this separate ten-second exercise on the same ferry before departure. A mechanic hears the workshop compressor cut out and chooses a hand tool. The audience should understand the failure without a line explaining it. Shoot a temporary version with the compressor missing throughout, the tool hidden on pickup and the mechanic looking toward the wrong wall. Keep the broken cut for comparison.

The example uses 24 fps, zero-based frames and exclusive ends. The time allocations are proposed for this exercise. Preserve an existing film's approved timing.

| Picture frames | Camera and performance | Sound and physical state | Test the cut |
| --- | --- | --- | --- |
| 0–60 | A wide view connects a running motor on the left, the mechanic and a bench on the right. Show a loose tag vibrating on the housing. | Motor buzz and deck vibration sit over distant water. A trainee starts a line. | Can a viewer point to the working machine and the person who needs it? |
| 60–108 | In a closer view, a relay opens. The fan coasts down, the tag settles and the mechanic looks left. | Relay click, falling motor pitch, then the same water under the rest of the line. | With eyes closed, can the listener hear which sound ended? Does either dub lose the water? |
| 108–180 | Follow the gaze back to the bench. Show the thumb finding a wrench, fingers closing and the other hand steadying the work. | The sleeve brushes the bench. Metal scrapes only when the tool moves. Let the breath interrupt the reply. | Step through the grip. Keep the wrist relaxed until load transfers. Confirm a continuous path into the next angle. |
| 180–240 | In the reverse, the nut turns, resistance releases and the trainee takes over. The motor stays still behind them. | Match the ratchet to its actual action. Retain the exterior sound and hold back music for this comparison. | Does the viewer understand the workaround? Does the prop stay in the same hand until the transfer? |

**Rehearse the failure.** Move the relay sound earlier in a disposable edit. The look may now feel late. Restore sync and try obscuring only the tag. If the loss of motion becomes unreadable, change the contrast behind the tag. Then remove the exterior bed under just one language and run the [background check](#find-a-missing-background-under-speech). Revert each deliberate fault before the next experiment.

**Review.** Compare the two complete cuts at matched level. Ask a fresh viewer what stopped and why the mechanic reached for the wrench. Record the earliest incorrect inference and its frame range. Check the hearing, movement and picture evidence separately. Save the complete transition in the private review copy.

### Write a character through three decisions

**First pass.** The pilot is brave. She throws a sling. That description gives the actor little to play. Give her a reason to wait and a visible way to change her mind.

**Proposed backstory.** As a child she learned the three taps from her father by knocking on opposite sides of a cabin wall. She always answered before he finished. Now she trains deckhands to wait for confirmation. She breaks her own rule only for him.

1. **Plant the habit.** At the berth, let her correct a trainee who casts too soon. An old recording plays the first two taps. Her knuckles answer before the third. Keep her hand and the trainee in one composition. Test whether the audience recognizes that she made an exception.
2. **Force the choice.** In the rescue, the first two taps come from astern. She lifts her knuckles to answer. The stranger's hand slips. She opens the same fingers and casts forward. Play the scene once with the pilot staring at the swimmer throughout. Compare which take reveals what she might lose.
3. **Show the cost.** Once the swimmer has the sling, let the trainee reach for the empty hook. The pilot taps the rail and waits. Stay on the listening pair. The throw resolves the immediate rescue. Leave the source of the taps unconfirmed unless the larger story earns another answer.

Keep the setup and consequence outside the six-second action insert. Write a second version from the trainee's point of view. The trainee can see the pilot hesitate but cannot know who taught her the signal. Remove any line that gives the trainee that knowledge. Ask a fresh viewer what the pilot expected, when she decided and what she gave up. A confused answer points to the missing beat.

### Carry a performance into a second language

Try the original practice line “Take it.” Mark the push on “Take”, the release into “it” and where the swimmer begins to reach. Compare a tentative Hindi read of “पकड़ो” with a fluent performer. Check the opening lip closure against that recording. Preserve the instant the listener understands the command. Let the language change the face timing.

Give each spoken token its own row with cue ID, locale, take, ordinal, word, source sample interval, stress, breath, visible mouth event, listener response and caption ID. Keep stage directions separate. Leave unheard positions blank. At 48 kHz and 24 fps, a hypothetical interval `[4000, 8500)` from the common zero overlaps picture frames 2, 3 and 4. Round the in down and out up for review. Preserve the original sample positions. Test the first and last consonants, hand release, response and caption together at speed.

### Direct one line in English and Hindi

The pilot calls one command to three different people. In English it stays “Take it.” In Hindi the form shows the relationship. “पकड़” suits someone very close or a child, “पकड़ो” an equal and “पकड़िए” a stranger shown respect.

1. **Choose the relationship.** Write the form of address for each pair in the character sheet before translating. Note what the pilot would use under pressure. If she changes it later, play the listener's reaction. Check verb endings against the gender of the speaker and the person addressed.
2. **Find the weight.** Hindi usually places the verb last, so the decisive word can land later than in English. Mark the stressed word in each take. Let the gesture and the listener follow that take.
3. **Watch the mouth.** “Take it” needs no lip closure. “पकड़ो” opens on one and ends rounded. “पकड़िए” ends spread. Look for closures on प, ब, भ and म. Follow the recording for फ, which may be a closure or an f, and for व, which may sound closer to v or w. Leave tongue positions hidden behind the teeth alone.
4. **Check the text.** Compare the caption with the recording, including vowel signs, the dot in ड़ and joined letters. View it in the delivery font and player. Have a fluent listener judge each language without hearing the other.

**Break and repair.** Put the English face animation under the Hindi take. Mark the missing opening closure and the wrong last vowel. Give the Hindi take its own face pass. Then confirm that the sling still leaves the hand at the same picture event. If a recognizer writes “पकड़” for “पकड़ो”, correct it. The error changes the relationship as well as the word.

## 2. Direct the body and face

1. Model in metres. Match deck height to the pilot's actual reach. Mark the loaded foot, free foot, wrist, sling grip and gaze target. For motion capture, verify permission, source axes, rest pose, unit conversion, root path and sample rate. Retarget hips before extremities. Bake a copy for corrections.
2. Block extremes with stepped keys. Shift weight over the support, rotate the pelvis, let the chest follow, then the shoulder, elbow and fingertips. Break simultaneous finger releases. The eyes catch the second sound while the shoulders still resist. At release match the sling's world transform and preserve its incoming velocity.
3. In Blender parent a contact marker to the deck. Follow the heel and toe with separate markers. Pin only the part actually bearing weight. Animate the transition from heel to ball during push-off. View paths from above and from the side. A stiff knee suggests an unreachable target or wrong hip height. Fix reach before adding smoothing.
4. Build a face test under broad neutral light, a grazing source and the intended light. Compare the neutral scan or approved design with a blink, jaw opening and cheek compression. Use asymmetric correctives on stretched eyelids, mouth corners, knuckles and knees. Fix scale, albedo, roughness and subsurface response before adding microdetail. Check pores and fine lines that stretch with the expression, peach fuzz, beard roots, wet eyes, tongue, gum line and fabric seams in moving close-up.
5. Set line markers from the take. For a test phrase containing a visible lip closure, mark entry, sealed lips and release. Lead into the next vowel with cheeks and jaw. Check the result at speed with the other actor visible. If it feels mechanical, remove recurring beats, give a thought time to register and keep the listener alive.

**Transfer.** Run down an incline, stop at the moving rail, catch a sleeve and kneel. Rebuild acceleration, foot flights, negative acceleration, support changes and fabric lag. Do a second take carrying weight. Compare paths and recovery time. A hand that opens while the load still hangs is a failed contact.

### A measurable contact test

In Blender's Python console or a text block in an authorized test scene, identify two objects with the exact names below. Place the origin of SoleContact at the planted point and Deck on the rigid support. Use unit scale for both and set one scene unit to one metre. Adjust the inclusive contact frames to the actual planted interval. The script reads evaluated transforms, changes the scene time temporarily and restores it. Use a disposable copy without frame-change side effects.

```python
import bpy

scene = bpy.context.scene
original = scene.frame_current, scene.frame_subframe
points = []
try:
    for frame in range(12, 25):
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        deck = bpy.data.objects["Deck"].evaluated_get(graph).matrix_world
        sole = bpy.data.objects["SoleContact"].evaluated_get(graph).matrix_world
        points.append((deck.inverted() @ sole).translation.copy())
finally:
    scene.frame_set(original[0], subframe=original[1])

print("Maximum drift in scene units", max((p - points[0]).length for p in points))
```

For the control, parent the marker to the moving deck and leave the local position fixed. Repeat with 0.02 units of local sideways motion from frame 12 to 24. Expect near zero, then about 0.02. Choose a working tolerance from subject scale and projected image size. A constant gap above the deck can still give zero drift. Check contact height, shadow and visible skin or shoe deformation separately.

### Inspect a moving grip in Blender

The [optional local probe](../scripts/blender_contact.py) measures a patch of evaluated skin or cloth against a closed prop. Use the drift exercise above to check sliding separately. Review the Python source before running it. Work on a trusted, disposable copy under the project's local resource limits. The probe changes scene time temporarily and restores it in a `finally` block. It never saves the scene. Avoid scenes with frame-change side effects or missing simulation caches.

**Try the control first.** From a reviewed repository checkout, run the [synthetic exercise](../tests/blender_contact_scene.py) in its own fresh background process. It needs Blender, uses factory geometry and requires no movie files.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python tests/blender_contact_scene.py
```

The exercise rotates and translates a cube under a deforming contact pad. Frames 1 and 2 touch. At frame 1.5 the pad enters by 2 mm. At frame 3 it lifts by 3 mm. The test compares whole-frame and half-frame samples, checks the unit conversion and verifies time restoration after a missing group. These measurements describe the artificial control only.

**Prepare one real contact.**

1. Pick a short interval where one finger should bear weight. Map the editorial frames through the actual retime and handles to Blender's timeline. For a one-to-one shot starting at editorial frame 100 and Blender frame 1, editorial `[111, 124)` maps to Blender `[12, 25)`. Keep approach, deliberate release and a change of support outside this test.
2. In a private test copy, give the intended pad vertices a distinct vertex group, for example `ThumbPad`. All positive weights participate. Use a separate group for the index finger. Check it on the evaluated mesh after skin deformation and modifiers. Prefer stable topology and inspect the same pose in the delivery rig.
3. Use one closed mesh for the target, with outward normals, positive world determinant and no overlapping shells. Check scene unit scale against a known dimension. Confirm that the background session evaluates the correct view layer, caches and poses. If disabled drivers or missing dependencies change them, keep the test unverified.
4. Set independent tolerances from the actual surface softness, mesh precision, object scale and projected size. The numbers below only illustrate the command. Use the checkout as the working directory and substitute a real path and object names. Keep output in the private workspace.

```sh
blender --background --factory-startup --disable-autoexec /path/to/private-copy.blend \
  --python-exit-code 1 --python scripts/blender_contact.py -- \
  --source Glove --group ThumbPad --target Handle \
  --start 12 --stop 25 --substeps 2 --gap-mm 1 --penetration-mm 0.5
```

Require successful execution and a final `CONTACT_SUMMARY`. Each `CONTACT` line contains JSON. The sample time is `frame + substep / substeps`. The example produces 26 samples from 12 through 24.5. The reported vertex is the evaluated vertex with the lowest signed distance in the group. Check the flagged count separately from the process exit status.

| Reading | Interpretation | What to inspect |
| --- | --- | --- |
| `possible_penetration` | At least one sampled point is farther inward than allowed. | Check the flagged point, nearby faces, opposite camera angle, constraint blend and intended compression. |
| `possible_gap` | Even the closest sampled point is beyond the allowed gap. | Check the contact interval, pivot, lost constraint, rig scale and shape of the glove. |
| `within_limits` | The sampled patch met the two numerical limits at that instant. | Check the rest of the grip, sliding, force, shadows and visibility. |
| Missing summary or an error | The run is incomplete. | Verify mesh validity, group, object mode, active layer, scale, frame mapping and evaluated topology before repeating. |

**Limits.** The sign comes from the nearest face normal. Sharp corners, concavities, degenerate faces and self-intersections can give misleading values. Vertex samples can miss intersecting edges, other body parts and motion between samples. The probe cannot establish object ownership, believable compression, the visibility of an action or complete collision freedom. Confirm candidates in moving picture and a diagnostic view before editing.

## 3. Build a place that responds

- Block the terminal, cabins and both shores at the right travel distance. Use one worn handle, a fresh repair, an expensive dry coat and a commuter drying shoes to establish different lives. Weathering follows use. Put water in seams and wear where a hand actually lands.
- Instance distant grass with a density mask. Suppress growth on footpaths. Pin roots, vary the bend toward tips and run one gust through reeds, coat, mist and water with delays. Give a foreground gull its own rig. Anticipate takeoff, load the feet, drive down, then glide. Break crowd synchronization by giving each group a different sightline and response delay.
- For the launch, separate hull, cabin door, latch, sliding glass, throttle and occupants. Place pivots on real hinges, constrain travel, stage fingertip pressure before movement and let the catch engage after compression. Automate cabin filtering as glass rises. Match the wake and motor load to acceleration and turns.
- For a road variation, keep one vehicle identity, wheelbase, tyre radius, colour, seating chart and damage map. For rolling without slip use wheel angle in radians = signed travel along that wheel's path divided by rolling radius. Test straight travel first, then inside and outside wheels on a turn. Add suspension compression, body roll and seat response. A window that disappears in the reverse angle needs a shared controller across both shots.
- For a simulated conflict, sketch the rescue lane, opposing forces and bystanders before close coverage. Block intent, evasion, apparent contact, recoil, recovery and changed ability to move. Reuse one master timeline for background positions and accumulating damage. Keep hazardous action virtual or under qualified supervision.

### Direct every object in a room

In the pilot's kitchen, stage a person returning with a wet coat, taking a cup from a cupboard, pouring water and leaving the cup near a window. Carry the action into a reverse and a later return. Use a private inventory of everything visible, audible or reflected. Include the items that stay still.

1. **Place the room.** Mark hinge axes, handles, countertop depth, tap reach, floor slope, furniture feet, outlet location and the line of sight to the window. Give the door clearance over the rug. With a wide lens, check the return walls and the room visible through the gap. Put heavy objects on supports and prove contact under a neutral lamp.
2. **Work the entrance.** The thumb retracts the latch before the panel turns. The closer resists, a bag clears the edge, the seal compresses and the latch catches. A hanging coat loads the hook, swings, drips and settles. Trace each drop to the floor or mat. Keep the wet edge in the next view.
3. **Use the kitchen.** Fingers pull a drawer along its runners. A loose spoon can shift when the drawer stops. A fitted divider stays attached. Transfer the cup from shelf to palm at the contact pose. Tip the jug, form the stream at the lip and raise the receiving level as the source empties. Keep liquid moving briefly after the cup stops. Check rim reflections, the last drop, the ring left on the counter and the same fill in the reverse.
4. **Load soft surfaces.** Separate the frame, cushion, fabric and occupant. Let the cushion compress under the hips, a seam pull sideways and a loose cover recover after the person rises. Keep a crease under a book. A blanket pinned by a knee cannot slide out freely. On a bed, sink the mattress under the hips first, then under the shoulders and head. Pull the sheet creases toward the load and let the hollow recover after the person rises. Give a carpet pile a direction and keep the rug edge stable unless a foot catches it.
5. **Change the air and power.** Latch, sash travel and curtain clearance determine the opening. Match admitted wind, light and exterior noise. A motor coasts when switched off. Separate the switch click, relay, visible light change, reflected change and sound decay. A closed window can still transmit muffled traffic. Check every mirror for the correct room state and camera clearance.

**Contact exercise.** Use the [marker test](#a-measurable-contact-test) during the planted interval only. Place the Deck reference on the flat top of a tray with local +Z pointing out of the surface. Place SoleContact on the actual bottom rim of a cup. Keep unit scale. After collecting the support-relative points, run these checks.

```python
origin = points[0]
drift = max((p.xy - origin.xy).length for p in points)
print("Horizontal drift in metres", drift)
print("Signed contact height range in metres", min(p.z for p in points), max(p.z for p in points))
```

Translate and gently rotate the tray about its vertical axis. With the cup fixed on the surface expect near-zero values. Raise it 0.01 m locally throughout the interval. Drift should still be near zero while both height limits read +0.01 m. Negative height indicates penetration. Repeat around the base to catch tilt. During handoff compare poses and velocities immediately before and after changing support. A deliberate slide must have a force, friction and a stopping point.

### Choreograph a working market

Follow one purchase from the landing to the ferry. Give the seller, shopper, porter, bystander and animal separate destinations and reasons to wait. Keep one continuous reference take even if the cut uses inserts.

- **Stock and payment.** Start with a counted display. The shopper tests one fruit, returns it to a different gap and chooses another. The scale pan sinks and settles under load. A bag opens, takes weight and pulls on the seller's fingers. A woven basket flexes at the rim and creaks as the fruit settles. The buyer closes a grip before the seller releases. Transfer the payment and change once. Carry the reduced stock, heavier bag and occupied hand through occlusion.
- **Work in progress.** Let a vendor stir, stop to answer, put the utensil down and resume only when the hand is free. Keep the pot moving after the stir ends. Let steam rise, bend around the cover and disperse. Track the paper wrapping, damp thumb mark and used counter space. A fixed sign, tied corner and heavy crate should hold position under the same gust that lifts a loose edge.
- **Shared space.** Give the porter a clear view of a crossing child. Unload the front wheel to mount a lip, let the load follow, then check the rear wheels. Vary yielding, sidesteps, glances and delays. Preserve a clear exit and accessibility route. Trace a distinctive shopper beyond both edges of an obstruction. A second angle must not clone them.
- **Street response.** Follow awning tension through the tie and pole to runoff at the low corner. Let the puddle react to a boot, then a wheel. Stagger canopy flaps, hanging tags, trapped cloth and birds according to their actual exposure. Layer calls, footsteps and a rolling cart at their screen positions. Let a nearby conversation win the mix.

**Break and repair.** Hide the transfer behind a passerby. Deliberately reset the bag to empty in the reverse, repeat the payment and let a stall leg slide. Trace the last shared frame of hands, stock, contact and shadows. Restore the same prop state and timing across both cameras. Screen the wide muted, then the cut with sound. Ask who has the bag, what changed on the counter and why the crowd made space.

### Test a vehicle against the road

Use a synthetic test at the ferry terminal. A loaded van turns off wet paving, stops beside a line of waiting people and opens its passenger door. Hold the same action in a continuous wide, a low wheel view and the passenger's reverse. Compare with cleared footage of a similar vehicle and surface. Mark any differences in speed, lens, load and weather.

1. **Measure and block.** Mark the wheelbase, track, loaded rolling radius, axle centres, door swing and ground profile in actual units. Animate a slow turn with separate steering pivots. Trace each tyre along its own path. The inside and outside wheels travel different distances. Keep wheel spin separate from steering and body roll. Check clearance under the sill and at the kerb.
2. **Load the vehicle.** Set ride height from the load. On braking, let the front compress and the rear unload before settling. Match the driver's gaze, steering hand, shifted weight, passenger restraint and delayed cargo motion. A sliding crate stops against a real restraint. Show the brake lights and their wet reflections from the same controller.
3. **Operate the cabin.** Release the latch before hinge travel. Give the passenger space to unweight the cushion, plant a foot and move clear of the door. Check hands, seals, glass thickness, mirrors and the view through the open gap. Carry the same wipe arc, drops, headrest occlusion and window height into the reverse. Change the sound perspective with the opening.
4. **Finish in motion.** Check unblurred tyre contact, then restore the intended shutter. Follow a chipped rim, a tread mark, a road seam and a reflected lamp across the cut. If the tyre holds its mark but the reflection swims, repair the surface mapping or compositing track. Validate the result at speed and at delivery resolution.

### Measure rolling error

Isolate one rigid wheel rolling straight along world +X on a flat static surface at Z = 0. Use metres, unit scale, an unparented hub named `TestWheel` with unapplied spin stored as continuous XYZ Euler Y angles, no constraints, tilt, slip or steering. Positive Y rotation rolls toward +X. Adjust the radius and inclusive sample frames to the test. Run this read-only measurement in a disposable Blender scene without frame-change side effects.

```python
import bpy

scene = bpy.context.scene
wheel = bpy.data.objects["TestWheel"]
radius = 0.32
original = scene.frame_current, scene.frame_subframe
previous = None
slip, gap = [], []
try:
    for frame in range(1, 26):
        scene.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        hub = wheel.evaluated_get(graph)
        x, _, z = hub.matrix_world.translation
        angle = hub.rotation_euler.y
        gap.append((abs(z - radius), frame))
        if previous is not None:
            dx = x - previous[0]
            roll = radius * (angle - previous[1])
            slip.append((abs(dx - roll), frame))
        previous = x, angle
finally:
    scene.frame_set(original[0], subframe=original[1])

print("Peak rolling residual in metres and ending frame", max(slip))
print("Peak contact offset in metres and frame", max(gap))
```

**Control.** At each integer sample set X to `0.04 * (frame - 1)` metres, Y rotation to `X / radius` radians and Z to the radius. Expect near-zero residuals. Advance only the rotation at frame 13 by 0.25 radians. Expect a 0.08 m rolling error on both adjoining steps despite the correct end pose. Restore rotation, then lift the hub by 0.02 m at frame 19. Only the contact check should respond. Compare magnitudes with numerical tolerance. A tied maximum may report either step.

**Limits.** This checks discrete samples and modelled radius. It cannot validate tyre deformation, motion between samples or perceived realism. For a turn, use the signed path integral along each wheel's own rolling direction and spin relative to its steering carrier. For suspension on uneven ground use contact geometry and the local surface normal. For intentional slip, compare with the approved reference and corresponding marks, sound and spray.

### Fly a machine with weight

A small aircraft circles the ferry while a search drone leaves the quay. Work out the motion before adding blur, spray or sound.

1. **Aircraft.** In a steady level turn the tangent of the bank angle equals speed squared divided by gravity times radius. At 40 m/s and a 250 m radius the bank is about 33 degrees. Roll in as the path begins to curve and roll out as it straightens. On touchdown compress the landing gear and spin up the wheels.
2. **Drone.** Bring the rotors up to speed before lift. Tilt the body into its acceleration and back to brake. At constant height and without drag, 3 m/s² needs about 17 degrees. A stabilised camera can stay level while the body tilts.
3. **Helicopter.** Tilt the rotor disc and let the body follow. Flatten grass and drive ripples outward below it. Weaken both with height.
4. **Cable car.** Keep the hanger close to vertical while the slope of the cable changes. Add swing at the start, at each tower and at the stop.

**Check.** Read speed, radius and tilt from the animation at three frames and compare them with the calculation. The two formulas cover steady motion without wind. Use cleared reference footage for gusts and hard manoeuvres.

### Stage a short fight

Two deckhands struggle over the throttle while the ferry drifts. One wants to turn back and the other to hold course. Use simulation or a qualified stunt team.

1. **Purpose.** Let the throttle show who is winning. Give each person a reason to stop.
2. **Reach.** Place the feet, the rail and the distance first. Start each blow from the feet and hips. Hold the preparation long enough to read.
3. **Contact.** Mark the contact frame. For a hit close the gap at that frame and start the recoil there or later. Motivate an earlier flinch by what the person sees. For a staged miss use the camera side that hides the gap and keep the timing true.
4. **Recovery.** Let both bodies lose and regain balance. Carry breath, bruises, a torn seam and moved objects into the next shot.

**Break and repair.** Start the head three frames before contact and play it at speed. Ask which moment feels false. Restore the order, then mute the impact and check that the hit still reads.

### Make weather travel through a set

Run one moving shot from inside the terminal to the wet quay. Let a gust arrive as the van stops. Use the same world timing in every camera. Capture a neutral reference, a view without effects, the intended composite and a reverse with overlapping frames.

- **Ground and buildings.** Survey steps, drains, thresholds, wall thickness, hand height and the waterline. Let puddles collect in depressions. Place stains beneath outlets and scuffs in actual foot traffic. Check one close seam under grazing light. Vary material roughness and edge wear by exposure. Hold texture scale through a camera move. Fix obvious repeat patterns before adding grain.
- **Light and glass.** Keep the sun, sky and practical sources registered in world space. Trace one moving headlamp through its cast shadow, reflection on wet stone, visible source in the mirror and light on a face. A canopy blocks direct rain and changes the light. Check the dry strip underneath, splashback at the boundary and the sound under shelter.
- **Wind, water and vegetation.** Place a flag, reeds and a loose sleeve at different distances along the gust. Let exposure, stiffness, shelter and inertia shape each response. Keep roots planted. Separate long swell, local chop, current, hull wake, foam and fine spray. In a river run the current faster in mid-channel and along the outside of a bend, and slower at the banks. Let foam and leaves travel with it while the wave behind a stone stays in place. Carry water down a wall to a drain and into the next cut. Test a lull without deleting accumulated wetness.
- **People and wildlife.** Give each traveller a destination, visible cue and reaction delay. Verify planted feet, carried weight, eye targets and reflections. Keep one person recognizable across a foreground wipe. A resting bird loads its feet before takeoff, gains lift and clears the roof. Check flock spacing and occlusion. Use animation or cleared reference for animal reactions.
- **Machines and aftermath.** Trace the movement from control to joint, contact, deformation and rest. Check the collision proxy against the visible outline. Inspect shadows, reflections and debris after changing cameras. Preserve the previous cache until every affected shot, including later returns, has been checked.

**Repair exercise.** Reverse the wind in world space for one camera only, reset the window and repeat a pedestrian. Ask the reviewer to locate each break without a hint. Restore the shared simulation, rig and background tracks. Compare the repaired frames, their neighbors and the complete cut with sound. When thinning distant geometry for speed, compare silhouettes, shadows, reflections and frame-to-frame stability against the full-detail test. Hold final approval if the discrepancy survives playback.

## 4. Shoot and integrate the water

**A. Camera and plate.** Start with a static proxy camera, then add a short motivated move. For authorized photographed footage, record sensor, focal length, shutter, focus, distortion reference, grey and chrome references, empty plate and scale measurements. Track fixed features at near and far depths. Exclude the moving sea. Undistort with overscan, solve, set floor and scale, project a test grid and compare corners and horizon over time. If features slide together, revisit camera motion. If only the edges swim, revisit distortion. Pure rotation gives weak depth information. Use surveyed geometry or a more suitable shot.

**B. Surface and impact.** Separate long swells from short ripples. Establish the contact point on the displaced surface at the first touching frame. Align the simulation volume with real dimensions. Test one simplified rigid proxy and low-resolution water region with preroll. Adjust collision thickness and time resolution if fast objects leak. Drive the close splash from the approved impact motion. Blend its edges into the ocean without counting displacement twice.

**C. Secondary motion.** Derive spray direction from the impact, wind and surface normal. Start larger droplets near the crown. Advect fine mist farther, decay foam along the wake and leave wet cloth darker after impact. Cache primary water, secondary droplets and wet masks by input revision. Render before, at and after contact, then the full move. Hide secondary layers to catch a floating object or an early splash.

**D. Light transport.** Put the sling and water in a shared lighting test. Keep geometry present for reflections, refraction, shadow and indirect light even if split out of the camera view. Compare the combined result to separated layers before committing. Do not paste a duplicate shadow onto an already shadowed beauty pass. Test the leading edge and the hero skin in motion against the bright horizon.

## 5. Composite, diagnose and repair

1. **Build a reference.** Choose one frame with the sling over the sky, one crossing the rail and one at contact. Render a beauty, useful object mattes, motion or depth data if needed and a clean background with matching camera and shutter. Keep colour in a known scene-linear space and data channels as data. Inspect EXR channel names, range and alpha convention.
2. **Assemble back to front.** Match the background plate to the working colour pipeline. Combine distant water, contact region and actor, then place rail holdouts and near spray at their real depths. Use a feathered edge only where optics justify it. Render transparent crossings together when a single depth value loses information. Check reflections behind translucent water and fine hair across the sky.
3. **Inspect edges.** View alpha alone and over black, white and a saturated colour. When adjusting straight colour on a premultiplied element, unpremultiply safely where alpha is valid, correct and premultiply once. Use the correct alpha-over convention. Remove leaking background colour upstream. A blanket edge blur erodes the rope and hides the diagnosis.
4. **Recreate the camera.** Match blur and focus once. Inspect rapidly entering and dying particles with shutter handles. End their contribution at the last valid position. Sudden moves to a hidden location can draw long streaks. Match distortion back to the original plate, crop overscan once and add only the grain the image lacks. Keep the linear master separate from the final display transform.
5. **Prove the fix.** Wipe between the combined reference and the composite. Loop each cut with handles. Check mobile contrast, fine droplets, black levels, shimmer, texture crawl and skin. Temporarily disable denoise, motion blur and grade one at a time. Retain the cheapest fix that survives continuous playback. Recheck affected layers after relighting.

| Visible fault | Isolate | Repair and retest |
| --- | --- | --- |
| Water looks miniature | Compare gravity, spray travel and horizon scale with a measured object | Correct units and timing before increasing detail |
| Dust arrives before a break | Solo collider, fracture and emission frames | Drive emission from the first separation and test adjacent frames |
| Impact lacks weight | Mute the hit and hide particles | Rework anticipation, support reaction and settling, then restore sound |
| A flash sits on top of the image | Inspect nearby surfaces and eyes | Add an interactive source in 3D and check falloff, shadow and exposure recovery |
| Rain crosses a roof | Solo depth groups and occluders | Stop emission or mask at the roof and carry runoff down the correct side |
| A crowd feels copied | Compare silhouettes and response times | Change initial activity, sightlines, gait phase, clothing and paths in the foreground |

**Second effects exercise.** A storm tears a fictional sail away. Build the tension before the seam gives. Pin cloth at actual fittings, pre-roll under gravity, release the seam progressively, then let pressure fall. Use a simplified collision hull. Add fibre motion, rain shedding and the shadow sweep only after cloth timing works. Change wind direction and reproduce the test. Breaking the same edge at the same time regardless of load deserves investigation.

### Build a fire that changes the room

A rag beside the galley stove catches fire. Smoke gathers under the ceiling until the pilot opens the door. The reverse shows the passage outside. Keep the fire in simulation.

1. **Cause and fuel.** Show the flame reach the rag. Spread the burning area along the fuel and let it shrink when the fuel is spent.
2. **One room, one simulation.** Enclose the galley and the passage in one gas domain so both cameras share the smoke. Make the walls, ceiling and door collision objects. A cell is the longest side of the domain divided by Resolution Divisions, about 3 cm for 4 m and 128 divisions. Give each barrier at least two cells.
3. **Prove the ceiling.** Bake a small test with the ceiling and one without it. In a small Blender 5.3.1 test a ceiling 0.6 cells thick was ignored without a warning and as much smoke rose above it as with no ceiling. Compare the smoke above the ceiling before raising the detail.
4. **Settle the motion.** Approve it at the final Resolution Divisions because a change alters the movement. Add noise for fine detail afterwards. For a long bake use the Modular cache with Resumable. Bake All cannot be paused and resumed.
5. **Light and air.** Drive the light on faces, walls and steam from the flame. Let dense smoke dim the ceiling lamp. When the door opens, move the hot layer out along the top and draw clearer air in below.
6. **Aftermath.** Carry haze, soot, the burnt rag and the smell in the pilot's reaction into the reverse and into later returns. Match the crackle to the size of the flame.

**Break and repair.** Clear the smoke at the cut and leave the firelight unchanged after the rag burns out. Ask a reviewer to find both faults without a hint. Restore the shared cache and link the light to the flame again. Check the reverse at speed.

### Resume after an interrupted render

**Start at the cut.** The sail tears in the wide. The next reverse angle uses the intact cloth cache. Compare the last wide frame and first reverse with handles, including the rail shadow, wet fibres, reflections and the sound of the flapping cloth. Match the collision shape to the visible hull. Correct the shared cache and find every shot that reads the changed state. A close-up may still reflect it. Keep an unrelated take. Preview the transition in motion before rendering final replacements.

**Plan one pass.** In the private project, use the approved queue and its manifest first. The following read-only Python 3.11+ example shows how to reconcile a trusted, idle PNG sequence. Adapt the reader to the existing naming and records. Never rename production files to fit the example.

- In a trusted sequence directory, use an independent current plan `expected.json` with integer `first`, exclusive `stop` and ordered `keys`, one distinct lowercase SHA-256 hex digest per frame. Derive each key from the frame ID, shot, pass, picture variant and its current render inputs in a stable serialization. Include dependency digests and temporal neighbors that affect the pixels. Exclude unrelated changes such as a new mix on a textless shot.
- For frame 48, pair `000048.png` with `000048.ok`. The completion record contains two space-separated fields, the original input key and the SHA-256 digest of the finished PNG. Only a trusted worker that fully decoded and checked the rendered frame may commit this record. Never generate records from a directory listing. Keep versions separate and inspect ambiguous duplicates before planning.
- Run the example in that directory. A bad plan or unreadable storage stops planning. A missing or invalid receipt leaves its frame pending. Review pending IDs for recoverable outputs and active work before dispatch. This example reads local files and prints a plan. It neither launches a renderer nor establishes visual approval.

```python
import hashlib
import json
import re
from pathlib import Path

plan = json.loads(Path("expected.json").read_text(encoding="utf-8"))
first, stop, keys = plan["first"], plan["stop"], plan["keys"]
if not (
    type(first) is int
    and type(stop) is int
    and 0 <= first < stop
    and isinstance(keys, list)
    and len(keys) == stop - first
    and all(isinstance(k, str) and re.fullmatch("[0-9a-f]{64}", k) for k in keys)
    and len(set(keys)) == len(keys)
):
    raise ValueError("Invalid frame plan")


def reusable(frame, key):
    image = Path(f"{frame:06d}.png")
    record = image.with_suffix(".ok")
    try:
        fields = record.read_bytes().split()
        if len(fields) != 2 or fields[0] != key.encode() or not image.stat().st_size:
            return False
        with image.open("rb") as source:
            digest = hashlib.file_digest(source, "sha256").hexdigest()
        return fields[1] == digest.encode()
    except FileNotFoundError:
        return False


ranges = []
verified = 0
for frame, key in enumerate(keys, first):
    if reusable(frame, key):
        verified += 1
    elif ranges and ranges[-1][1] == frame:
        ranges[-1][1] += 1
    else:
        ranges.append([frame, frame + 1])

print(json.dumps({"verified": verified, "pending_ranges": ranges}))
```

**Rehearse a crash.** In a disposable eight-frame sequence `[48, 56)`, leave 49 absent, truncate 50, change the planned lighting key for 53 and leave 55 with only a temporary file. Expect four verified frames and pending ranges `[[49, 51], [53, 54], [55, 56]]`. An inclusive renderer needs 49–50, 53 and 55. Complete those four in staging, validate, then reconcile the candidate again. Expect eight verified and no pending frames. Repeat without edits and expect zero render calls. Keep the last accepted sequence selectable throughout.

**Measure the saving.** Log cold load, warm frame times, validation and peak memory on the same host. Compare complete restart and selective repair at identical settings. Count frames skipped separately from wall time saved. If warmed workers retain too much memory, shorten batches or unload at a safe boundary. Check resource headroom before scene building, baking, rendering and assembly. Keep measured waits separate from failed attempts.

**Review the cut.** Confirm the last good frame and both neighbors after a stop. Compare repaired ranges with the reference at delivery size, then loop their boundaries at speed. Require matching handles and cache history before using nonconsecutive frames from a simulation. Roll back by selecting the previous verified cut with its matching mix, captions and rights records.

## 6. Hear the small decisions

Start by spotting the cut without score. Create markers for each change of viewpoint. The following is a proposed edit, with frame zero at the start and exclusive ends.

| Frames | Music decision | Lead sound and detail | Lesson |
| --- | --- | --- | --- |
| 0–48 | No music | Engine, intermittent hull slap, wet rope against paint | Establish distance and vessel speed |
| 48–76 | No music | First two taps, nail on grip, sleeve resisting | Leave the taps just enough space to be recognized |
| 76–96 | No music | Last tap, breath catching, motor still loaded | Let recognition arrive before the throw |
| 96–120 | Test an original low string after release | Palm separates, rope pays out, final tap tail | Compare the entry with an unscored pass |
| 120–144 | End the cue before contact | Short splash, then displaced water and the swimmer's breath | Keep the small human sound audible |

1. Record or design separate local layers for body, surface and space. Automate dry and reflected sound with distance, viewpoint, shelter and glass. Join adjacent shots with continuous atmosphere unless subjective silence is intended. A cut does not reset the ocean.
2. For hybrid orchestral rock, try a restrained acoustic texture for doubt, a low string answer after commitment and one electric accent only if the impact leaves space. Introduce a full kit later when the action earns it. Compose from new material with cleared performances. Keep dialogue consonants free by thinning the arrangement first.
3. In Ardour group voices, breaths, Foley, backgrounds, effects, source music, score and vocals. Test the score at equal perceived level against the dry cut. Check small speakers, mono, full-range playback, both languages and a music-and-effects export. Make the visible contact the sync reference. Carry reverb across natural cuts but stop all sends and tails for absolute silence.
4. For a quiet beat, solo the return tracks and listen before and after the boundary. At 24 fps and 48 kHz each frame spans 2,000 sample frames. Check a lossless print at sample precision and the decoded web copy by ear. Record codec padding or leakage separately. Confirm captions carry important offscreen signals without spoiling a reveal.

### Find a missing background under speech

Take a scene with a continuous atmosphere and a line across a cut. In a disposable version, mute half a second of only the background under the line. Export the aligned background stem and the mix. Run these read-only checks from their directory.

```sh
ffmpeg -nostdin -hide_banner -v info -i ./background.wav -map 0:a:0 -af "silencedetect=noise=-60dB:d=0.25:mono=1" -f null -
ffmpeg -nostdin -hide_banner -v info -i ./mix.wav -map 0:a:0 -af "silencedetect=noise=-60dB:d=0.25:mono=1" -f null -
```

Check exit codes before reading the channel reports. The example settings flag intervals of at least a quarter second below the selected threshold per channel. Set the threshold using known good room tone and the duration using the shortest gap of concern. Keep both settings in the report. Align the reported times to the cut using the stem start offset.

Expect a gap on the muted stem, while the voice may keep the mix above the threshold. Compare each candidate with the approved sound map and listen on both sides. A quiet perspective change can be correct. Missing ambience covered by hum can escape detection. If the stem is intact but the mix loses the room, compare the background bus before and after ducking, then inspect export routing. Fix the source, repeat both passes and listen to the actual delivery file.

### Check a protected interval for digital silence

Use this read-only exercise only where the sound map calls for exact zero. Start with a lossless signed integer PCM WAV at its original precision. Sample frame zero must correspond to picture frame zero. For exports, first verify track selection, time origin, codec delay, trim and duration. Avoid gain changes, downmixing, dithering or reducing precision. Check floating-point decodes directly in a sample editor that preserves their values.

The function expects an exact frame rate, a zero-based start and an exclusive end. It rejects fractional sample boundaries so the production's rounding policy can be resolved explicitly. It raises on unsupported input or missing samples. A result of `None` means all channels are zero inside this interval. Otherwise it returns the first nonzero sample frame and channel, both zero-based.

```python
import wave
from fractions import Fraction


def first_leak(path, start, stop, fps):
    if not all(type(n) is int for n in (start, stop)) or not 0 <= start < stop:
        raise ValueError("Expected a nonempty frame range")
    if not isinstance(fps, (int, Fraction)) or isinstance(fps, bool) or fps <= 0:
        raise ValueError("Use a positive integer or Fraction for fps")
    with wave.open(str(path), "rb") as track:
        width = track.getsampwidth()
        channels = track.getnchannels()
        rate = track.getframerate()
        if track.getcomptype() != "NONE" or width not in (2, 3, 4) or rate <= 0:
            raise ValueError("Expected 16, 24 or 32 bit integer PCM")
        step = Fraction(rate, 1) / fps
        first, end = start * step, stop * step
        if first.denominator != 1 or end.denominator != 1:
            raise ValueError("Resolve fractional sample boundaries first")
        if end > track.getnframes():
            raise ValueError("Interval exceeds the available audio")
        position, limit = int(first), int(end)
        track.setpos(position)
        frame_bytes = width * channels
        while position < limit:
            count = min(8192, limit - position)
            block = track.readframes(count)
            if len(block) != count * frame_bytes:
                raise ValueError("Truncated PCM data")
            if block.count(0) != len(block):
                offset = next(i for i, value in enumerate(block) if value)
                return position + offset // frame_bytes, (offset // width) % channels
            position += count
        return None
```

Try `first_leak("test.wav", 24, 48, 24)` on a synthetic three-second stereo fixture at 48 kHz. Keep sample frames 48000 through 95999 zero and put a click at 96000. Expect `None`. Add one nonzero sample at 95999 on the right channel. Expect `(95999, 1)`. Repeat on the actual master and each correctly aligned language export using their own approved intervals. Listen across both edges. This check cannot detect missing atmosphere in scenes with dialogue. For those scenes, solo the background and compare against the [correction instructions](../agent.md).

## 7. Clear the exact use

Make a private record for each asset or text revision. Example fields to copy into a private ledger follow.

```csv
item_id,version_digest,locale,source,creator,owner,grant_id,evidence_ref,allowed_use,territory,expiry,commercial,credit,obligations,used_in,reviewer,review_date,decision
line-03-r2,,target,,,,,,translated rehearsal,,,,,,dub-take-02,,,HOLD
```

Try to clear a translated trailer from an agreement limited to a local table read. Find the exact wording that permits translation, recording, promotion and distribution. If a field cannot be supported, keep that use on hold. Check the translator's contributions, voice performance, score and master separately. A grant may cover a whole revision if that scope is documented. A changed word reopens the affected revision for review. Map every included item to the proposed export and check required notices on screen. Keep signed material and personal information private.

Use the [WIPO filmmaking clearance guide](https://www.wipo.int/web-publications/rights-clearance-a-guide-for-independent-filmmakers/en/2-rights-clearance-from-idea-to-distribution.html) to prepare questions for the rights reviewer. Verify jurisdiction, actual agreements and current destination requirements. An agent records evidence and holds gaps open. Only authorized people can resolve disputed rights and approve delivery.

## 8. Finish and check a local review copy

Relink the full-resolution picture in Kdenlive. Check that the final frame, colour, captions, mix and titles survive the relink. Keep an immutable approved cut. Run these read-only commands from the folder containing a trusted local review copy that requires at least one video and one audio stream.

```sh
movie=./review.mp4
ffprobe -v error -show_entries format=duration:stream=index,codec_type,codec_name,width,height,avg_frame_rate,sample_rate,channels:stream_tags=language -of json "$movie"
ffmpeg -nostdin -v error -xerror -i "$movie" -map 0:v:0 -map 0:a:0 -f null -
```

Check each command's exit status. Inspect the JSON against the expected delivery record. Its width and height describe the file. Read the render settings or the source image sequence for the size that was rendered. The second command decodes the first video and first audio stream. It should fail on a missing required track. For a multilingual file repeat with each required audio index, such as `0:a:1` for the second audio stream. Inspect captions separately. These checks do not prove frame completeness, synchronization, intelligibility, rights or visual quality. Verify the frame manifest and screen the entire decoded film. Record the exact file digest and any defects. An upload needs its own authorization.

## References

- [MPFB documentation](https://static.makehumancommunity.org/mpfb/), [Blender motion import](https://docs.blender.org/manual/en/latest/files/import_export/bvh.html), [Blender render passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html), [gas simulation settings](https://docs.blender.org/manual/en/latest/physics/fluid/type/domain/settings.html) and [simulation cache](https://docs.blender.org/manual/en/latest/physics/fluid/type/domain/cache.html)
- [Kdenlive proxies](https://docs.kdenlive.org/en/project_and_asset_management/project_settings/proxy_settings.html), [subtitle editing](https://docs.kdenlive.org/en/effects_and_filters/subtitles.html) and [Ardour features](https://ardour.org/features.html)
- [ffprobe](https://ffmpeg.org/ffprobe.html) and [FFmpeg stream selection](https://ffmpeg.org/ffmpeg.html)
