---
name: graphics-engineering
description: Develop or debug render passes, shaders, GPU resources and graphics APIs such as Vulkan. Use for visual artifacts, synchronization, frame captures, resource lifetime and GPU cost.
license: MIT
---

# Graphics engineering

Record the API, device, driver, shader compiler, enabled features, resolution, color space and presentation path. Choose a reproducible frame with known camera, animation time and seed. Keep a working configuration and capture before changing the renderer.

## Find the first incorrect pass

1. Follow the affected pixel or primitive upstream. Inspect geometry and transforms, depth and visibility, material inputs, lighting, postprocessing, conversion and presentation. Substitute a constant shader or visualize a single intermediate attachment to isolate the earliest divergence.
2. Match compiled shader interfaces to host layouts. Check offsets, array strides, descriptor bindings, formats, sample counts, viewport, handedness and depth convention. Track linear and encoded values through every conversion, including alpha treatment and output transfer.
3. For intermittent faults, record each resource's producer, consumer, access type, subresource, queue, lifetime and reuse point. Separate execution order from memory visibility. Check in-flight frames, resize, ownership changes and completion before recycling. Use the matching API guidance, such as the [Vulkan synchronization guide](https://docs.vulkan.org/guide/latest/synchronization.html).
4. Make the narrowest correction. Keep a forced wait or disabled pass as a diagnostic experiment only. Revisit feature detection and the fallback device path when adding a capability.

## Verify

Use available validation tools and inspect their messages. Test first frame, steady motion, camera cuts, resize, minimization and recovery. Compare reference and candidate images at matched settings. Measure region differences and inspect motion for flicker or ghosting. Record any accepted tolerance and its reason.

Measure CPU submission and GPU execution separately with supported timing tools. Warm pipelines before steady-state comparisons and report compilation stalls separately. Repeat performance runs without capture overhead.

## Deliver

Return affected passes, resource transitions, code or shader changes, matched evidence, timing conditions and unresolved device coverage. Label CPU and software rendering results explicitly. Preserve the fallback path and a way to revert the change.
