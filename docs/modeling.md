# Model building for moving shots

Use this guide for the asset, [character construction](characters.md) for the performer, [world building](worlds.md) for sets and vehicles, and [animation](animation.md) for the action. Keep production references, measurements and outputs private. The examples use original practice geometry. Reuse an approved asset when it already does the job.

## Begin with the shot

Write down the closest view, longest visible hold, strongest silhouette, most difficult deformation and every point touched by another object. A hero asset is one the camera studies closely. A proxy is a lighter representation used while directing. A background object can become a hero through a reflection or a hand reaching into the frame.

| Stage | Build | Test before adding cost |
| --- | --- | --- |
| Reference | Cleared views from front, side, three quarters and a working position. One reliable scale reference. | Identify perspective distortion and mark unseen surfaces as design choices. |
| Blockout | Primary volumes, support plane, occupied space and moving envelopes. | Place the actor in the actual camera. Can they reach, turn, sit and release? |
| Construction | Separate moving parts, pivots, fasteners, seams and contact areas. | Move every part to both limits and through the interval. Check the reverse angle. |
| Surfaces | Final edge radii, topology, UVs, materials and wear driven by use. | Rotate a broad light. Check grazing reflections, moving textures and silhouette at delivery size. |
| Rig and simulation | Control hierarchy, deformers, collision proxies and attachments. | Use the hardest performance and a simple stress test. Compare close and light versions. |
| Handoff | Versioned source, dependencies, variant map, preview and unresolved issues. | Open in a clean session. Relink the real shot and compare a moving excerpt. |

### Decide which details deserve geometry

Estimate projected size before committing to thousands of parts. If a 250 mm plate spans 500 pixels head-on at one depth, a 2 mm stripe spans about four pixels. Repeat at the far end of camera travel. This estimate changes with angle, distance and perspective.

- Model a detail when it changes the outline, makes a shadow the viewer follows, opens, reflects a nearby object or supports a hand. A flush sticker can use a material mask. A peeling corner needs a surface.
- Use displacement for raised detail that needs depth and has enough tessellation. Use a normal or bump map for smaller lighting variation. Watch the encoded moving shot before preserving a pattern that shimmers.
- Use linked instances for repeated rigid pieces. Break repetition through meaningful scale, construction, state and wear. Reserve unique geometry for damaged, opened or handled copies.
- Make a camera test with only clay material. If the object is unreadable here, correct proportion, plane changes and staging before texture work.

## Build from measured volumes

1. Set the working units and verify them against a reference object. In this exercise one Blender unit represents one metre. Create a 100 mm reference cube and confirm its dimensions are 0.1 m on every axis. Keep unit conversion at one boundary when importing.
2. Use separate collections for references, render surfaces, controls and collisions. Place a root at a meaningful installation point. Put an opening part's origin on the physical hinge, a wheel's on its axle and a removable tool's at a repeatable mounting point.
3. Block the largest volumes first. Keep the floor, seat, eye height, grips and camera in the same file while resolving dimensions. Compare orthographic views with a perspective three-quarter view. Orthographic alignment alone can hide a flat profile.
4. On an unrigged working copy resolve nonuniform scale before setting bevel widths, armatures or simulation distances. Check the result of mirrored geometry, face orientation, parent transforms and negative determinants. Preserve a reversible source.
5. Use Mirror for designed symmetry, Array for a repeated pitch and Boolean for meaningful holes. Inspect the live stack at both motion limits. A bevel before a cut rounds the original body. A bevel after the cut can round the new rim too. Choose deliberately.
6. On rigid planar areas, a stable flat polygon can be sufficient. Across curved or bending surfaces, lay loops in the direction of the change and move high-valence poles away from creases. Inspect the final triangulation where highlights or export format matter.
7. Test open edges, doubled faces, sliver triangles, trapped internal surfaces and coincident overlays. A single fabric sheet and a closed collision shell have different requirements. Keep deliberate construction overlaps documented.

The [Index lighting study](selector-lighting.md) adds a recessed plate, rounded profile, moving grip and controlled reflections. Its frame range and cameras are independent of the following exercise.

## Build a working deck selector

The [Blender example](../scripts/build_selector.py) builds a small rotary control with a painted housing, seal, faceplate, washers, fasteners, index scale, bearing, moving arm and grip. It is a visual training asset. The internal assembly omits machining details and contains intersecting decorative solids. Use the separate closed grip for the contact exercise.

Run from a reviewed checkout with Blender available. Launch a new session. Keep the active movie session and its working files untouched.

```sh
blender --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/build_selector.py
```

The example opens its own scene named **Deck selector study**. It creates no output file. Choose camera view, scrub frames 1–49 and use Save As to a fresh private path if the model is worth keeping. For a background test without rendering, add `--background` immediately after `blender`. Use the project's existing worker and hardware limits.

### Rebuild it by hand

| Assembly | Dimensions in mm | How to verify |
| --- | --- | --- |
| Housing | 268 × 228 × 26, centred at (0, 34, −15) | Bottom sits on the deck at Z = −28. The top reaches −2. |
| Gasket and plate | 2 thick gasket, 250 × 210 × 6 plate | Gasket spans −2 to 0. Plate spans 0 to 6. Check the dividing line in side light. |
| Bearing stack | 42 radius socket, 34 radius ring, 24 radius spindle | Top surfaces at Z = 14, 16 and 18. The pivot sits on the spindle axis. |
| Moving arm | 34 × 112 × 14, centre (0, 43, 7) relative to the pivot | The arm, hub, pointer and grip share the pivot. Index marks remain fixed. |
| Grip | 14 radius, 66 high, centre (0, 82, 53) relative to the pivot | The smooth middle accepts a finger patch. Check the raised end ridges separately. |
| Scale | 119 radius, ticks every 5 degrees | The long ticks repeat every 15 degrees. Distinguish the centre and endpoints. |

1. Build the stationary stack and fasten it at four corners. Keep enough edge margin for the washers. Check that changing the plate thickness moves the fasteners and the moving assembly together.
2. Create an Empty at (0, 0, 18) mm. Parent only the rotating parts to it. When entering the local coordinates above, account for any inverse transform introduced during parenting. Compare the actual world position against the drawing.
3. Look down the pivot axis. Turn it from −45° to +45°. The grip centre should trace a circle of radius 82 mm at Z = 71 mm. The path along a quarter circle is about 128.8 mm. A straight line between the end points cuts through the intended arc.
4. Watch under a large soft source, then a narrow rim. The broad source reveals waves in flat metal. The rim reveals whether the edge is a highlight, a razor line or a bevel too large for the scale.
5. Use the [animation exercise](animation.md#animate-the-selector) for timing. On an authorized copy, place a fingertip against the smooth centre and use the [contact probe](film-production-tools.md#inspect-a-moving-grip-in-blender) with target `Grip`. Do not confuse the cylinder with the decorative caps.
6. **Break and repair.** On a duplicate move the grip 5 mm farther from the axis. Record the new radius, test the wrist reach and restore the offset. Rotate the plate with the lever by mistake. Notice how the indicator stops conveying travel. Restore the scale to the stationary hierarchy.

The script checks radius and height on all 49 integer frames. It does not assess the acting, finger pressure, fractional frames, material quality or mechanical clearance.

## UV layout and baking

1. Apply a numbered checker at the intended texture resolution. Set one density for surfaces viewed together, then adjust only where the camera demands more. Turn the model and stretch the rig. Straight lines should follow construction seams without sudden scale changes.
2. Put UV cuts at panel splits, garment seams or the hidden side of a cylinder. Keep the visible grip and face continuous where practical. Reserve unique islands for readable lettering, one-sided scars and baked directional effects. Mirrored labels will read backward.
3. For a high-to-low bake, keep both meshes aligned in a named pair. Start with the low mesh's cage and expand just enough to enclose the source. Separate neighboring parts if a projection ray hits the wrong surface. Test the eye socket, knuckle web and recessed screw before the whole asset.
4. Preserve the triangulation and tangent convention between baking and rendering. Feed a tangent normal map through a Normal Map node. Load normal, displacement, roughness and mask textures as data. Use the intended input color space for painted color.
5. Inspect downsampled textures and seams at the far camera distance. Allow padding for filtering. If a colored halo appears only at distance, check UV padding and adjacent islands before repainting.
6. For large tiled assets, split by useful resolution or update boundaries. Load only required tiles. Verify missing files, tile edges and the heaviest camera before multiplying the layout across a crowd.

## Material construction

| Surface | Build the response | Deliberate failure to test |
| --- | --- | --- |
| Painted metal | Dielectric paint above conductive exposed metal. Use the same chip mask to expose the substrate and change roughness. | A single metallic value over paint makes the whole panel reflect like alloy. |
| Rubber | Broad subdued reflection, fine directional grain, polished contact patches and slight compression. | Uniform black hides the edge against dark clothing. Turn the key light to recover shape. |
| Glass | Model thickness, a credible edge, correct face direction and surrounding reflection sources. | Look through a second window. Check doubled panes, wrong depth, opaque shadows and missing occupants. |
| Timber | Align grain to each board, expose end grain and darken actual moisture paths. | Follow a joint around a corner. A continuous pattern across separate boards betrays the mapping. |
| Stone and plaster | Break form at structural joints, add broad moisture variation and local surface breakup. | Check scale against a hand and a door. Large random cracks cannot substitute for construction. |
| Fabric | Align weave with cut panels. Use sheen and roughness before fine bump. | Move the lens slowly. If threads shimmer, filter the pattern or reduce detail at that distance. |
| Screens and lamps | Separate housing, diffuser, emitting surface, reflected spill and display content. | Change the content and power state. The face, nearby metal and glass should respond consistently. |

Build wear from a history of handling, weather, cleaning and repairs. Keep direction and scale consistent across color, roughness and height. Compare a neutral-light turntable with the hardest story lighting. A dramatic grade can hide a broken material.

## Exchange and acceptance

- Record the unit conversion, orientation, rest frame, root path, material slots, rig version, reference rights and missing dependencies. Keep technical notes beside the private asset.
- Preserve identical control names, pivot coordinates, contact anchors and timing in the proxy. Swap variants in a moving shot. Compare soles, eye lines, lips, sleeves, seats, controls and shadows. Repeat after a mesh or rig revision.
- Test the actual exchange format in a clean file. Check a known length, handedness, normals, UVs, alpha, animation range, root motion, missing fonts and texture paths. Preserve the native source and label the interchange copy.
- Keep a turntable, a neutral front and profile, a wireframe at the hard bend, a contact close-up and a moving shot under final light. Label each result with asset revision, camera and observed limitations. A still image cannot certify deformation.
