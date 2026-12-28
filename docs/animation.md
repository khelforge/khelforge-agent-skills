# Animation workshop

Start with [model scale and pivots](modeling.md), [body and face controls](characters.md) and [sets and mechanisms](worlds.md). Animate one complete action across the real cut before copying a technique to the rest of the film. Examples use original exercises. Preserve the actual project's timing, frame rate and approved performance.

## Build a shot in passes

| Pass | What to animate | When to move on |
| --- | --- | --- |
| Intent | Write the action as a choice and name the consequence the audience must see. Mark the sound or look that triggers it. | The viewer can point to the change without reading the notes. |
| Layout | Set lens, horizon, floor, entrances, props, supports, eyeline targets and the next angle. | Both directions agree on scale and geography. |
| Blocking | In the Dope Sheet, key the important poses with constant interpolation. Review them in sequence with temporary sound. | Silhouettes read and the poses have enough time to register. |
| Breakdowns | Add the pose that defines the path between each pair of extremes. Choose which part leads and which resists. | Arc, weight shift and direction are visible before smoothing. |
| Curves | Change appropriate channels to Bézier or linear interpolation. Inspect value, slope and unwanted reversals in the Graph Editor. | The motion accelerates and stops for a reason. No contact or ownership changes unexpectedly. |
| Performance | Direct gaze, listening, hands, breathing, dialogue, balance and recovery. | The performance reads at speed from the actual camera. |
| Secondary motion | Add clothing, hair, suspension, cables, loose objects, effects and sound. | Every response follows a cause and settles consistently into the adjoining shot. |
| Finish | Compare unblurred motion, final shutter, lighting, captions and encoded playback. | The action survives the entire edit and every intended language. |

Protect the source action. Keep retargeting, animator changes and simulation caches distinguishable. If using multiple tracks in the Nonlinear Animation editor, inspect strip influence, time scaling, extrapolation and duplicate root movement. A correct key can be overridden by a second track.

For a change of era, [rehearse the time jump](cast-continuity.md#cut-across-years) and reset motion history at hard cuts. For an independent four-view exercise, [shoot the animated Index](selector-lighting.md).

## Animate the selector

Run the [model exercise](modeling.md#build-a-working-deck-selector). The included mechanism keys the pivot. Add the performer on a private duplicate. At 24 fps the interval from frame 1 to 49 is two seconds. Including both endpoint images gives 49 displayed samples.

| Blender frame | Built control | Suggested acting exercise |
| --- | --- | --- |
| 1 | −45° | The eyes find the handle. The shoulder is still resting. |
| 9 | −45° | Thumb opposes fingers. The wrist aligns and the body starts to brace. |
| 25 | 0° | Pass the centre while maintaining contact. The upper arm and torso accommodate the arc. |
| 41 | +45° | The lever arrives. Show a slight change of load in the palm and forearm. |
| 49 | +45° | Unload the hand, release the fingers and keep the control at the stop. |

1. **Observe the path.** In top view, follow the grip centre. Its 82 mm radius should survive the turn. Check the first and last held sections for curve overshoot. A linear position blend between the two end positions would shorten the radius in the middle.
2. **Define ownership.** For this exercise the mechanism drives the hand while loaded. Add an attachment target in the grip's local space at the desired wrist offset. Fit the elbow pole target to a natural bend. Prevent a circular dependency in which the same hand also drives the mechanism.
3. **Approach.** Before contact, animate the wrist independently. Match the evaluated hand transform to the loaded target before increasing the constraint influence. Compensate for the target's parent space. Check fractional poses either side of the blend.
4. **Carry the load.** Follow the target through the turn. Adjust shoulder reach and weight shift before lengthening limbs. Key the grip shape separately. Check the thumb, fingertips and cuff against the handle with the [contact exercise](film-production-tools.md#inspect-a-moving-grip-in-blender). Review the raised end rings independently.
5. **Release.** Match the free wrist to its evaluated constrained transform. Transfer influence while preserving position and velocity. Let the padded fingers decompress and clear the handle. Keep the lever at its stop unless the design calls for a spring return.
6. **Variation.** Compare a sticky control with a well-maintained one over the same frame range. For resistance, delay the first displacement while increasing effort, then let motion catch up under control. Preserve the endpoints. Compare the arc, hand pressure and stop sound side by side.

The supplied mechanism has no performer. The timing of the hand, torso and sound is an exercise. Use the actual approved take when available.

## Direction, arcs and spacing

- Read a pose as a line of action through the feet, pelvis, chest and head. Vary the angles of chest and pelvis with the effort. Check the negative space between hands, face and torso. A useful pose can disappear in a different lens.
- Display motion paths for the wrist, nose, pelvis, heel and tool tip over the difficult interval. Inspect spacing between successive positions. A sudden dense cluster followed by a long gap suggests an unintended pause or acceleration. Check the motion in world space and relative to the moving support.
- Use linear interpolation for a genuinely constant rate. Use clamped handles where a value must not overshoot a stop. Shape the handles independently when starts and stops have different causes. A held contact can still have a moving parent.
- Inspect rotation channels when a limb flips. Check bone roll, pole direction, parent transforms and rotation representation. On a duplicate, test an Euler discontinuity filter or matched quaternion keys. Verify the intended number and direction of turns. A wheel may require explicit unwrapped rotation.
- Compare the same move with two breakdowns. Lead once with the hand and once with the chest. The first may read as a tentative test, the second as a committed pull. Preserve the interpretation that matches the scene.

## Retarget motion without losing the actor

1. Confirm rights, source skeleton, rest pose, units, handedness, up axis and capture rate. Preserve the untouched take. Map root, pelvis, spine, limbs, hands and gaze explicitly. Keep unmapped controls visible in the handoff.
2. Align source and destination rest poses. Compare local joint axes and shoulder orientation. Scale travel using actual body measurements and the agreed environment. Preserve capture duration when converting frame rates. Resample in time, never by merely renaming frames.
3. Transfer pelvis and trunk first, then limbs. Rebuild planted contacts relative to the correct support. Check both foot soles, hand reach, elbow path and head height. Correct stretch by adjusting steps, pelvis and shoulder path.
4. Mark contact intervals before filtering noise. Smooth only the channels that need it. Compare the original and filtered heel strike, impact, glance and lip closure. Filtering across an event can move the event.
5. Bake a review copy if required by the downstream tool. Compare evaluated poses at the start, every change of support, the hardest turn and the end. Scrub between those samples. Preserve the source, mapping and correction layers for revision.

## Walk, run, climb and sit

| Action | Construct the motion | Common failure and repair |
| --- | --- | --- |
| Walk | Mark contact, loading, passing, push-off and next contact from reference. Set travel from stride and cadence. Transfer pressure from heel toward forefoot where the gait calls for it. | A locked ankle causes a flat stamp. Separate heel and toe pivots and check pelvis travel during the plant. |
| Run | Establish launch, flight where present, catch and compression. Let torso lean respond to acceleration. Coordinate arm swing and braking steps. | A sped-up walk keeps the wrong support pattern. Rebuild the contacts and airborne path. |
| Turn | Identify which foot pivots and which steps. Turn the eyes and head toward the destination, then reorganize the base of support. | Both feet twist through the floor. Free the turning foot or move the pivot to its loaded area. |
| Stairs | Place each sole on its actual tread. Lift the toe past the riser. Move the pelvis over the supporting leg before lifting the other. | Knees snap when the stride exceeds reach. Adjust approach spacing and hip height. |
| Sit | Locate the chair, move the hips back, hinge forward as needed and transfer weight to the seat. Follow with cushion response and cloth settling. | The pelvis floats after compression. Match the loaded seat surface instead of the unloaded cushion. |
| Stand | Bring the base of support under the body, shift forward, unload the seat, extend the legs and settle. | The body rises vertically without leverage. Restore forward transfer and any hand support. |
| Jump or fall | Establish launch velocity, a coherent airborne centre-of-mass path, first contact, absorption and recovery. | An airborne body changes direction without an external force. Adjust the launch or show the force. |

For a moving deck or lift, solve planted contact in the support's local coordinates. Then inspect world-space balance and camera motion. A passenger can keep a planted foot while reacting to a change of acceleration.

## Lift, pass and collide

### Heavy object exercise

Block the same container empty and full. Keep the same exterior dimensions. Compare how far the body moves toward the load, whether the grip is tested first, how much the knees and hips flex and how long the lift takes. The object stays supported until force transfers to the actor. When setting it down, show contact, compression or a small rebound if appropriate, unloading and release. Keep the final position and material response in the reverse.

### Two-person exchange

| Beat | Giving actor | Receiving actor | Prop |
| --- | --- | --- | --- |
| Offer | Supports the weight | Looks toward the handoff | Follows the giver |
| First touch | Keeps support | Finds a stable hold | Follows one continuous path |
| Transfer | Fingers unload | Takes the weight | Switch driver only after matching world pose and velocity |
| Separation | Clears the object's path | Compensates and recovers | Follows the receiver without a second copy |

Use one continuous prop controller when both actors influence the action. Drive both wrist targets from that path during the shared hold. Compare the real prop against both actors' hands. A seamless world path can still slide across one palm.

For simulated impacts, establish geography, visible initiation, contact, reaction, follow-through and the new state. Evaluate the action with shake and effects off. Let mass and support determine the response. Use animation or an authorized professional production setup for dangerous action.

## Animate dialogue and listening

1. Start with the selected local take. Mark the first audible breath, phrase boundary, important word, interruption and moment the listener understands. Decide which of those events the audience needs to see.
2. Animate the listener in a separate pass. Place an actual eye target. Separate eye movement, head follow and torso commitment where motivated. Compare a blink before the decision with a blink after it. Keep the version that supports the thought.
3. Block jaw and lip shapes from the sound. For a visible closed-lip consonant find the seal and release. For a rounded vowel look for anticipation in the preceding shape. Check the teeth, tongue and cheek transitions. Keep shapes connected through the phrase instead of resetting after every phoneme.
4. Check the face through a turn, a breath and the end of the line. Use soft asymmetry and let attention continue into the reaction. Look for repeated eyebrow peaks, metronomic head nods or a jaw driven only by volume.
5. For each language, map the meaning and measured timing to the same dramatic event. Give a different pronunciation its own facial keys. Keep fixed prop impacts and approved picture duration. If the meaning arrives too late, test an authorized pickup or alternate phrasing before retiming shared action.
6. Play once without captions, once with the actual captions and once with no picture. Have a fluent listener check register, accent, intelligibility and the relationship implied by the choice of words. Leave unsupported judgments pending.

## Secondary animation

| Element | Driver and delay | What remains after the action |
| --- | --- | --- |
| Hair and loose clothing | Root or pin moves first. Loose lengths follow inertia, collision, gravity and wind. | Motion damps while roots and seams stay attached. |
| Cables, straps and bags | Endpoints follow their owners. The body of the object lags until slack is taken up. | Weight pulls to rest. No connector drift or unexplained stretch. |
| Mechanical joints | Drive one physical axis. Follow with linkage motion, resistance, stops and a response in the operator. | Locked parts hold position. Spring-loaded parts return if designed to. |
| Vehicle | Root follows road. Steering, wheel travel, body roll, suspension, occupants and cargo respond independently. | Suspension and cargo settle at different rates. Braking marks and damage remain. |
| Crowd | Give each extra a destination, varying pace, personal space and a response to major events. | Preserve routes and identities after passing behind an obstruction. |
| Water, rain and dust | Start from the trigger and velocity. Respect shelter, collision and the direction of air or flow. | Ripples travel, droplets drain, dust hangs or settles and wetness persists. |

Cache approved motion with handles and time before the visible cut. When a pose changes, invalidate dependent cloth, hair, collision, particles, reflections and sound only where the inputs changed. If a simulation depends on its previous state, resume at a valid earlier cache and run through the affected interval.

## Animate the camera

1. Start with the clearest locked angle. Choose a move that changes what a viewer learns. Set the start and end compositions before creating a path. Keep the subject readable at the intermediate positions.
2. A physical dolly changes perspective and parallax. A focal-length change alters framing from the same position. Compare both at the same final framing. Choose for the intended relationship between actor and surroundings.
3. Control travel, aim, roll and focus separately. Track a stable point on the actual subject. A focus pull should arrive when the audience needs the new information. Test the foreground crossing and the recovery after it.
4. Check screen direction, gaze and action phase through the join. If crossing the action axis, show the crossing or establish the new orientation. Compare the last readable outgoing pose and first readable incoming pose.
5. Add motivated operator motion only after the action works. Compare without camera shake, depth of field or blur. Restore each layer independently. Verify actual shutter timing at contact, hair motion, fast wheels, text and effects boundaries.

## Diagnose the moving result

| Symptom | First diagnostic | Retest |
| --- | --- | --- |
| Hand passes through a tool between good keys | Sample fractional frames on evaluated skin. Inspect constraint weights and curve overshoot. | Original camera, reverse, contact probe and speed playback |
| Prop pops after a cut | Compare evaluated world transforms, driver space and time mapping at the cut. | Both sides with handles and the source take |
| Face looks lifeless despite accurate syllables | Cover the speaker's mouth and watch intent in eyes, cheek and listener. | Matched-level language playback with reactions |
| Animation feels weightless | Hide effects and track support, acceleration and follow-through. | World view and camera view at normal speed |
| Flicker appears only in the final copy | Compare viewport, source render, composite and decoded copy at identical times. | Earliest damaged stage, adjacent frames and final encode |
| Motion looks correct in one language only | Check take offsets, localized face action, subtitle placement and mix automation. | Each actual language export from start to finish |

Keep the original, diagnostic and corrected excerpts. Log which intervals were stepped, watched at speed, heard and reviewed by a person. A successful bake, a correct pose or a sample-point measurement cannot certify the whole animation.
