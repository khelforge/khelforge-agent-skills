# Character construction and deformation

Build the performer around actions from the approved script. A believable neutral face is useful only if it can listen, speak, exert force and recover. Use original designs or authorized references. Keep scans, measurements, identity records and likeness permissions private.

When a story spans several ages, [build an age-specific lineup](cast-continuity.md) before transferring animation. Check major roles, doubles, hands, reflections and recurring background performers.

## Measure the cast together

1. Make one scale stage with a floor line, door, chair, step, railing and a shared prop. Place the complete cast side by side in flat shoes. Compare stature, eye line, sitting height, reach, shoulder width, hand span and stride. Record shoe thickness separately.
2. Establish distinguishing relationships between landmarks. Compare brow to nose, nose to chin, skull depth, shoulder slope, pelvis width and leg length. Use several views with comparable perspective. Avoid scaling one adult mesh uniformly to portray different ages or body types.
3. Block the ribcage and pelvis as separate masses. Connect them with a spine curve. Build the skull, clavicles, shoulder blades, elbows, wrist blocks, knees, ankles and feet around plausible joint centres. Compare a balanced stance in front, side and rear views.
4. Ask the blockout to sit, reach across a table, turn in a doorway and take a heavy object from another character. If the wrist cannot reach without stretching the upper arm, revisit the layout, step or proportions. A different shoe changes standing contact and eye height.

## Sculpt and retopologize the head

| Pass | Build in Blender | Turn the light and check |
| --- | --- | --- |
| Large planes | Start from a low-resolution skull mass. Establish cranium, orbit depth, cheek projection, jaw hinge and neck insertion. | Read the silhouette at profile and three quarters. Verify the back of the head and jaw under the ear. |
| Facial structure | Seat both eyeballs before shaping lids. Wrap the upper and lower margins around the sphere. Form the brow shelf, nose bridge, nostril wings, muzzle, lips and chin pad. | Test a downcast gaze and an upward glance. The lid must track the sphere without slicing it. |
| Mouth interior | Form an inner lip edge, wet line, mouth bag, teeth arcs and tongue. Parent upper teeth to the skull and lower teeth to the jaw. | Open, close and purse. Check the corners, tongue clearance, lip seal and shadows inside the mouth. |
| Retopology | Snap a clean low mesh to the sculpt. Run continuous loops around eyes and mouth, through the cheek and under the jaw. Add support where skin actually folds. | Blink and smile before adding pores. Move poles away from the eyelid edge, lip corner and compressed cheek. |
| Detail | Keep broad asymmetry in form. Put pore-scale changes in a filtered map. Add separate fine hair where the lens resolves it. | Compare a neutral moving light with the delivery lens. Watch for sliding pores, seams, excessive smoothing and sparkle. |

Preserve the original sculpt. Build expressions on a stable vertex order. Test both sides of the face separately. After shape keys or skinning depend on a mesh, a topology change requires an explicit transfer and another deformation test.

### Face rig exercise

1. Place the jaw pivot near the hinge. Check an opening path with rotation and the translation needed for the performance. Add mouth controls in the local jaw and skull spaces. Avoid applying the jaw movement twice to the lower lip.
2. Create separate controls for lid closure, lid tightening, cheek lift, brow movement, mouth corners, lip press, rounding, funnel, lower lip and jaw. Keep gaze controls distinct from eyelid follow. Let both eyes converge on the same object at the actual distance.
3. Pose the extremes individually, then in pairs. Test a smile while speaking, a hard blink with a raised cheek, a frown while turning and a sealed consonant after an open vowel. Sculpt a combination corrective only where the combined shapes collapse.
4. Check the eyelash roots during a blink. Check that a wet rim follows the lid and does not become a glowing line. Use stable catchlights from actual sources. Verify a dark iris remains readable without treating the eyes as lamps.
5. Record a short performance with a breath, a visible lip seal and a pause. Follow the [speech exercise](animation.md#animate-dialogue-and-listening) in each language. Check the face without sound and then with the listener visible.

## Build hands that carry weight

1. Model the palm as a shallow arch. Mark the thumb base, heel of the palm, knuckle arc and webbing. Give the thumb an opposed axis. Separate the long finger segments and taper toward the pads. Preserve knuckle landmarks in a fist.
2. Test an open palm, a relaxed curve, fingertip pinch, power grip, flat press and release. Place loops around the joints, with enough geometry inside the bend to fold and across the outside to stretch. Check webbing at maximum spread.
3. Rig finger curl, spread and individual overrides. Let the palm cup and the thumb rotate across it. Put twist through the forearm. A single wrist rotation cannot produce the complete change from palm down to palm up convincingly.
4. Give the thumb, index pad and heel of the hand separate contact groups. Fit them to the same measured handle. Check each pad from the side. Where soft tissue compresses, preserve the neighboring volume. The rigid object should retain its shape.
5. Use a support-relative marker to check sliding. Run the [closed-surface test](film-production-tools.md#inspect-a-moving-grip-in-blender) against the central grip if the geometry permits. Inspect separate caps, jewelry, nails, cuffs and the opposite hand visually.
6. Repeat with the glove or sleeve enabled. Preserve the outside contact surface. An animation fitted to bare skin can place the glove through the handle. Recheck the arm path near the torso and the thumb on the camera side.

## Build the body rig

- Establish a world placement control, travel root, pelvis, spine, chest, neck and head. Keep the deformation skeleton distinct from animator controls. Name the left and right sides consistently. Verify bone roll and mirrored axes before weights.
- Create forward kinematics for free swings and inverse kinematics for planted hands and feet. Position elbow and knee pole targets away from a straight chain. Match the evaluated pose before switching modes. Confirm the switch at fractional frames.
- Lay deformation loops around the shoulder cap, elbow, wrist, groin, knee, ankle and toes. Move the shoulder blade and clavicle with overhead reach. Spread axial rotation over twist bones. Compare silhouettes before and after smoothing or corrective modifiers.
- Transfer or paint weights on a copy. Normalize intended influences, inspect the opposite side and test for unassigned points. Use a diagnostic material with a grid. Look for collapsing armpits, volume loss, implausible joint lengths and rotation that twists the sleeve into a spiral.
- Give the foot controls for heel plant, toe pivot, ball roll and lateral tilt. Align the actual sole to the support. A high heel, thick boot or orthosis needs its own floor offset and motion range.

### Mechanical limbs and worn devices

Design socket, load path, alignment, joint centres, travel limits, stops and clearances. Parent rigid plates to the appropriate joint. Let pistons change length along their axis, cables flex within their slack and protective boots fold. Test the longest stride, deep seat, stairs, turn and uneven ground. Avoid treating every assistive device as a reason for the same gait. Follow the character's demonstrated mobility and approved design.

Mount worn devices to stable anatomical landmarks or firm straps. Route hoses and wires through guides. Test a shoulder turn and seated bend. Check that a connector stays aligned, the strap compresses the cloth, controls remain reachable and state changes persist through the cut.

## Make skin, hair and clothes respond

### Skin and eyes

Use the verified scene scale before tuning subsurface scattering. Separate broad color variation, fine surface detail, oil distribution and moisture. A cheek, knuckle, scar and lip respond differently to a moving light. Compare a neutral broad source, a grazing source and the intended key. If a nose glows through, isolate scattering scale before editing albedo. If the face looks waxy, inspect roughness, specular response and lost plane changes independently.

Build an eyeball with an oriented iris, a clear outer surface where needed and lid contact shadow. Check iris depth in profile, corneal highlight travel, gaze target, pupil consistency and interaction with glasses. Inspect reflections through both lenses when the head turns.

### Groom

1. Make a scalp surface that follows the deforming skull. Paint masks for roots, hairline, part, brows, lashes, facial hair and fine flyaways where the camera sees them.
2. Place a few guide curves for silhouette, then the flow from crown to tips. Group by length, direction and stiffness. Check a backlit profile before adding children. Increasing strand count cannot repair the wrong parting.
3. Add secondary clumps and restrained variation. Anchor roots, keep tips free and fit collision surfaces to the scalp, shoulders and collar. For braids, establish the main woven path and mass before loose fibers.
4. Spin the head and stop. The roots should stay attached while loose lengths follow with a delay. Check clipping at the ear, neck and collar. Preserve a matching proxy silhouette and compare shadow density after the swap.

### Garments

1. Design actual layers and closures. Block the underlying body, inner garment, outer panels, cuffs, seams, fasteners, pockets and carried items. Leave ease for the hardest pose. Record which layers can slide.
2. In a simulation copy, choose a regular mesh spacing appropriate to the smallest important fold. Model large drapes in the rest shape. Place pins at actual attachments. Check object scale, starting intersections and collision thickness before increasing solver steps.
3. Use a lightweight collision body, include moving props and add layers progressively. Simulate the inner layer before resolving the outer one when the outside depends on it. Give the cloth time to settle before the cut. Cache inputs and preroll with the shot.
4. Add final thickness and seams where appropriate after the motion is stable. Preserve UVs and check the underside of lapels and hems. A belt, wet coat and light scarf need different mass, stiffness and damping.
5. Test sitting, crossing arms, grabbing a sleeve, putting a hand in a pocket and standing quickly. If cloth explodes on one pose, isolate the first intersecting frame, pin or fast collider. Fix it before rebaking.

## Cast acceptance

| Test | Look for | Repair before reuse |
| --- | --- | --- |
| Neutral turn and speech | Identity, eyelid contact, inner mouth and neck volume | Sculpt or weight fault visible across takes |
| Walk, stop and reverse | Sole support, weight shift, balance and clothing lag | Foot offsets, leg length or retargeting scale |
| Sit and stand | Pelvis contact, cushion response, bent knee and layered cloth | Floating body, crushed volume or tangled cache |
| Carry and hand over | Load path, grip pressure, thumb position, recipient support | Prop jumps, mesh penetration or duplicate ownership |
| Low light and close lens | Eye readability, hairline, skin and garment separation | Lost landmarks, crawling texture or flickering hair |

Keep the movement, active rig version, view, material pass and language beside the findings. A proxy pass leaves detailed skin, groom and cloth review open.
