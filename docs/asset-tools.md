# Choosing tools for a moving shot

Start with the most difficult action in the approved shot. Save a local baseline using the current asset, lens, cut length and light. Where a tool below solves a real problem, run one bounded trial in the authorized environment. Compare the same frames in motion. Keep the better result and a way to relink the baseline. A tool that contributes nothing to a shot can be skipped.

| Need | First trial | Evidence before reuse |
| --- | --- | --- |
| An unrigged deforming mesh | UniRig skeleton and weights on a duplicate | Pose tests, weight corrections and a retargeted contact |
| A surveyed room from overlapping views | MapAnything cameras, depth and point maps | Independent distances and a held out camera |
| A rough shape for an original prop | Hunyuan3D shape pass | Cleaned topology, true size and a moving silhouette |
| A plausible reflection or surface | Poly Haven HDRI or material | Matched direction, scale and response through the cut |

Keep a private record of the asset ID, approved use, source URL and revision, license evidence for code, weights and inputs, hashes, hardware limits, seed, settings, peak usage, rejected variations, output and review. Distinguish planned, skipped, tested and used. A successful import proves very little about a performance.

Check installed versions and cached weights first. Use a separate environment for each incompatible runtime. Review code, model loaders and dependencies before an authorized install. Use a local cache and disable network access for private inference. Stop the affected trial if it requires a new upload, a paid service, unapproved terms or a resource overrun. Do not silently send source art to a hosted demo. Keep the film's own worker lock and thermal limits in force.

## UniRig

Use [UniRig](https://github.com/VAST-AI-Research/UniRig) on a clean, neutral mesh when an initial deforming skeleton would save work. Keep a working production rig intact. For a hinge, piston or wheel, use a rigid parent and a measured pivot. For a mixed body, separate the articulated hardware before skinning. Parent it to attachment sockets and test clearance under load.

1. On a copy, record units, axes and height. Resolve duplicate shells and accidental transforms. Separate loose accessories. Leave space between limbs and between fingers. Export a GLB and reload it to check dimensions.
2. From a reviewed checkout with the required models cached, run each stage separately. Here `trial` is a fresh private folder inside a disposable checkout. Inspect the joint hierarchy before running the second command.

```bash
bash launch/inference/generate_skeleton.sh --input trial/body.glb --output trial/rest.fbx --seed 42
bash launch/inference/generate_skin.sh --input trial/rest.fbx --output trial/skin.fbx
bash launch/inference/merge.sh --source trial/skin.fbx --target trial/body.glb --output trial/rigged.glb
```

3. Check the root, left and right bone mapping, joint centres, roll, pole directions, missing digits and rest transforms. Check for unweighted vertices and weights leaking through clothing to adjacent limbs. Reimport into a clean scene and compare bind geometry, scale and materials.
4. Add animation controls, twist distribution, corrective shapes, eye targets, lids and speech controls as required. Retarget a crouch, a cross body reach, a finger curl and a loaded hand release. Check for elbow collapse, wrist flips and sliding feet at intervening frames. Use the [contact exercise](film-production-tools.md#inspect-a-moving-grip-in-blender) for selected pairs. Check the full silhouette separately.
5. For a younger or older variant, fit bones to the actual new landmarks, solve reach and stride again and keep a control mapping. Verify identity and age with the [cast comparison](cast-continuity.md). If a generated joint changes the character's gait, restore the approved skeleton or build a manual rig.

## MapAnything

Use [MapAnything](https://github.com/facebookresearch/map-anything) for camera and layout estimates from authorized overlapping views. The code and weights have separate terms. For commercial work explicitly select the reviewed [facebook/map-anything-apache](https://huggingface.co/facebook/map-anything-apache) checkpoint. The default `facebook/map-anything` weights carry noncommercial terms. Record the exact checkpoint revision and fail the trial if the loader silently substitutes a default.

1. Lock the camera settings where possible. Capture adjacent angles with visible textured surfaces and sideward movement. Hold back one camera. Record a known length for scale and a different length for verification. Preserve focal length, sensor crop, orientation, lens correction and source resolution.
2. Feed the remaining images to the pinned local inference example. Supply calibrated intrinsics or poses when known. Keep camera transforms, point maps, confidence, depth definition and masks together. Exclude people, reflections, moving foliage and textureless guesses from the structural solve.
3. Convert the documented pose convention once. Invert a world to camera transform when a camera to world matrix is needed. For OpenCV camera coordinates, flip local Y and Z for a Blender camera. Confirm the convention with a projected corner before applying a conversion. Scale all translations and points together by measured length divided by reconstructed length.
4. Rebuild walls, contact surfaces and collision proxies using stable features. Test a doorway, floor plane and occlusion edge against the reserved view. Record the independent length error and the worst screen error at delivery size against the shot's own tolerances. If the scale drifts, keep measured geometry and solve the camera manually. A single illustration provides no independent scale test.

## Hunyuan3D

Use [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) for a disposable shape study from cleared artwork. Review the [community license](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/blob/main/LICENSE) before use. Its territory excludes the EU, UK and South Korea. Record where the materials will be used and review the intended distribution and any separate components. Do not infer an unrestricted grant for the pipeline from an example render.

The upstream estimates are 10 GB VRAM for shape, 21 GB for texture and 29 GB for both. Check available memory after reserving system headroom. Skip a stage that cannot fit. These figures concern this release only.

1. Use an isolated, original object with a clear contour. Fix its real dimensions and list which surfaces are unknown. Keep any lettering, controls and hands separate.
2. Run shape first with the pinned local pipeline and saved seed. Review front, back, underside and a moving grazing light. Check for holes, fused gaps, floating pieces, false symmetry, reversed normals and invented markings. Rebuild mechanical joints, grips and mating faces to measured dimensions.
3. Retopologize, set origins and unwrap. Transfer detail to the clean mesh. Check texel density, bake seams and material response before considering the optional paint stage. Keep color maps separate from roughness and normals.
4. Test at the closest camera distance and in the reverse angle. Replace the proxy with modeled geometry if cleaning takes longer than building it. Keep character likeness, aging, face topology and performance under direct art control.

## Poly Haven

Use [Poly Haven assets](https://polyhaven.com/license) for cleared HDRIs, textures or set dressing. Save the asset page, creator, resolution, file digest and terms. Distinguish CC0 asset files from website previews, text and branding. For authorized automation follow the [API terms](https://polyhaven.com/our-api), identify the client as required and cache downloads.

- Load a small HDRI as a floating point environment texture. Rotate it against a neutral grey ball, chrome sphere and a grounded reference object. Match key direction, shadow length and reflection position. Check the reverse angle before increasing resolution.
- Keep an independently visible background aligned to the environment. When replacing the sky, inspect transparent edges and reflections. Pack or explicitly relink dependencies, then open the copy in a clean scene.
- Set texture scale from a known surface measurement. Use the appropriate color transform for base color and non-color data for normal, roughness and displacement. Check normal orientation under a moving light. Avoid displacement that breaks contact or changes a doorway's clearance.
- Compare the moving shot at actual viewing size. If highlights crawl, inspect map resolution, texture filtering, sampling and denoising separately. Restore the previous light if the new reflection hides a story detail.

## Check the delivered file

Run [check_export.py](../scripts/check_export.py) on each trusted local review copy. It expects one picture stream and one audio stream starting at zero, constant picture rate, and declared track durations. Use FFmpeg and ffprobe on the local path. The example checks a ten second test with a brief silent interval. Substitute the approved dimensions, rate, frame count and ranges.

```bash
python scripts/check_export.py ./review.mp4 --size 1280x720 --fps 24 --frames 240 \
  --audible 0:96 --silence 96:120 --audible 120:240
```

Ranges are zero based with exclusive ends. Each silent sample must decode to zero. In an audible range, each channel must peak above minus 80 dBFS in every frame. Use this only for a known continuous bed. Leave deliberate fades or sparse cues out of those ranges. The checker verifies picture timestamps and decoded count, declared stream timing and audio coverage. It tolerates up to 1024 trailing decoded sample frames for encoder padding. Use a fraction such as `24000/1001` for fractional rates.

A passing mix can still hide a missing effect, repeated image or bad translation. Check the [isolated sound](sound-review.md), screen both languages with captions and compare the actual cut at normal speed. Keep measured results separate from what a person has watched or heard.
