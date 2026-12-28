# Direct the same person at different ages

Draw the family and time periods from the authorized story. Keep separate rows for a person, the model at a particular age and the events that change their appearance. An actor can appear in a photograph, a reflection, a dream and the current scene at four different points in their life. Account for doubles, hands and background performers.

## Establish identity

1. Pick a neutral front, profile, three-quarter and full-body view at each age. Record the camera height, gate, focal length and distance. Compare the group once against a common floor and height scale. Then match head size in separate portraits to study facial relationships. Keep measured values, design proposals and missing measurements distinct.
2. Choose a few anchors specific to the character. Examples include the way they look up before answering, the direction of a brow break or an asymmetric smile. Note which landmarks should change with age. Treat relatives as separate people with a limited family resemblance.
3. Place the original and next-age models beside the same object. Mark the crown, eyes, chin, clavicles, elbows, knuckles, hips, knees and soles. Compare the lengths against cleared references for each person. Measure in rest pose with footwear recorded. A crouch, raised heel or wide lens can disguise wrong proportions.
4. Shape each stage separately. Preserve the control vocabulary where useful. Refit sockets, jaw hinge, palms, joint centres, muscle volumes, clothing ease, collision shells and corrective shapes. Bind and animate again when anatomy changes. Check that switching to a lighter asset keeps the same age and reach.
5. Keep a chronological change list for injuries, healed marks, temporary impressions, repairs, worn devices, teeth, hairstyle, garments and voice. Check anatomical left and right before a mirror or reversed camera. A feature acquired later must stay out of earlier appearances.

## Rehearse across life stages

These are starting points for performance design. Use the character's own references, abilities, culture and circumstances. No age implies one body, attitude, disability or speed.

| Stage | Build and fit | Direct and verify in motion |
| --- | --- | --- |
| Newborn or infant | Sculpt the supported head, shorter reach and soft silhouette as a separate body. Fit the wrap, mattress and surrounding hands to it. | Use safe simulated inserts. Animate a tiny shift, the supporting surface and cloth settling together. Check the silhouette against a fixed prop. Never elicit distress. |
| Toddler or young child | Refine head and torso balance, hand breadth, sole size and flexible clothing with suitable references. | Block a turn towards a familiar sound and a supported reach. Check the weight transfer and whether a foot can actually reach its step. |
| School age | Rebuild the jaw, cheeks, teeth, hand pads, shoulder breadth and sleeve lengths. Keep signs of later work or injury out. | Reach across a fixed table. Let the hips, chair or elbow supply missing reach. Preserve hand ownership on a shared prop. Match one listening habit to the older performance. |
| Adolescent | Give the performer their own stage of growth, posture and face. Refit the jaw, throat, gait, clothes and support rig as one design. | Rehearse rising, stopping, carrying and listening. Compare the private pose with the public one. Avoid assigning a generic awkward walk or voice. |
| Young adult | Resolve individual lean mass, facial planes, hairline, garment weight and work habits. | Compare a neutral and exhausted take. Fatigue can change breathing and tempo without changing identity, body dimensions or apparent age. |
| Middle age | Direct changes in volume, skin response, hair distribution, posture and practiced movement from reference. | Watch dynamic folds under moving light while the person inhales, smiles and restrains a reaction. Avoid permanently baking an expression into the face. |
| Older adult | Check lid folds, ear and jaw silhouette, hands, tendons, individual balance, hair density and aid fit in several views. | Try a precise familiar task, a turn, a joke and a recovery. Preserve skill and choice. Add a tremor, stoop or delay only when supported by this performance. |

Record separate voice takes for each age and language where needed. Animate to the actual words, breaths and pauses. Compare the end of one character's thought with the beginning of the other person's reaction. Check whether they could see or hear the event. Retiming an adult take cannot establish a child's performance on its own.

## Cut across years

Make a four-part comparison in the original edit. Work on a private copy and keep the approved duration, deliberate silence and delivery time base.

| Stage | Keep steady | Show change |
| --- | --- | --- |
| Outgoing action | One location anchor, screen direction and the object's position when last released | Let the old action resolve. Carry its weight, sound and shadows to a credible stop. |
| Threshold | Register architectural edges in normalized image coordinates. Match framing before evaluating colour. | End the previous acoustic space. If using a time card, reserve reading time and test the actual translated text on a small screen. |
| Incoming action | Reacquire the same place from a matching view before moving the camera | Introduce a purposeful repair, changed public habit or new technology. Give the new ambience a visible source. Keep dated marks on their own side of the cut. |
| Recognition | Repeat the earlier person's intention or gesture using the same prop | Reblock the reach for the older skeleton, new furniture and lens. Let a choice reveal how the person has changed. |

For a hard edit use independent actions, simulations and camera samples. Do not interpolate the years between adjacent frames. Check for stale particles, temporal denoising history, velocity blur, cached cloth, audio tails and an accidental one-frame blend. If a continuous transformation is intended, plan the intermediate ages and transition separately.

Scrub the last two outgoing and first two incoming frames plus shutter samples. Then play the entire transition muted, sound only, and together in every language. Ask a fresh viewer to identify the place, who returned, how long passed and which detail gave it away. Record the first confusing moment. A date card can establish elapsed time even when recognition still fails.

## Compare the breakdown and the scene inventory

Use [check_cast.py](../scripts/check_cast.py) on two private UTF-8 CSV exports. The first comes from the approved breakdown. Derive the second independently from evaluated scene instances, including linked assets, substitutions and enabled render layers. Use stable, case-sensitive IDs. Give simultaneous versions of the same role separate instance names. Split a shot into ordered intervals when a state changes inside it. Use an explicit value such as `none` for an intentionally absent component.

```csv
shot,role,age,model,rig,wardrobe,state
A10,lead,child,lead.c03,c02,coat.a,dry
B10,lead,adult,lead.a04,a07,coat.b,wet
```

```sh
python3 scripts/check_cast.py private/breakdown.csv private/observed.csv
```

Age is the stable story stage ID. A model ID identifies the complete evaluated age variant, including shape settings if several variations share a base mesh. Rig and wardrobe are revision IDs. State can reference a record covering handedness, device, damage, dirt, wetness and other changes. A duplicate shot and role, empty field or reused model ID for separate ages of a role needs correction before comparison.

Exit 0 means the supplied records match. Exit 1 identifies missing or unexpected appearances and fields that disagree. Exit 2 identifies unusable input. The checker cannot establish whether an export is truthful, a face looks right, a person acts their age, a joint penetrates a prop or the plan covers the whole edit. Inspect the actual pictures. Keep unresolved heights, missing rigs and unreviewed performances open. Retest affected shots and their neighbours after changing a model.
