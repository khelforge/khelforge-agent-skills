"""Opt-in contact exercise for a fresh, unsaved background Blender session."""

import contextlib
import io
import json
import math
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.blender_contact import inspect_contact, parse_args  # noqa: E402


def run(scene, args):
    before = scene.frame_current, scene.frame_subframe
    output = io.StringIO()
    try:
        with contextlib.redirect_stdout(output):
            count = inspect_contact(args)
    finally:
        assert (scene.frame_current, scene.frame_subframe) == before
    lines = output.getvalue().splitlines()
    rows = [json.loads(line[8:]) for line in lines if line.startswith("CONTACT ")]
    assert count == sum(r["state"] != "within_limits" for r in rows)
    assert lines[-1].startswith("CONTACT_SUMMARY ")
    return rows


def main():
    if not bpy.app.background or bpy.data.filepath or not __debug__:
        raise RuntimeError("Use a fresh background session with assertions enabled")
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.01
    bpy.ops.mesh.primitive_cube_add(size=2)
    prop = bpy.context.object
    bpy.ops.mesh.primitive_cube_add(size=0.2)
    pad = bpy.context.object
    pad.parent = prop
    pad.location = (0, 0, 1.1)
    group = pad.vertex_groups.new(name="Pad")
    group.add([v.index for v in pad.data.vertices if v.co.z < 0], 1.0, "REPLACE")
    for frame in (1, 2, 3, 4):
        prop.location = (frame, 0.2 * frame, 1)
        prop.rotation_euler = (0, math.radians(frame * 14), math.radians(frame * 8))
        prop.keyframe_insert(data_path="location", frame=frame)
        prop.keyframe_insert(data_path="rotation_euler", frame=frame)

    pad.shape_key_add(name="Basis")
    flex = pad.shape_key_add(name="Flex")
    flex.slider_min = -1
    for vertex in flex.data:
        vertex.co.z += 0.4
    for frame, value in [(1, 0), (1.5, -0.5), (2, 0), (3, 0.75), (4, -1)]:
        flex.value = value
        flex.keyframe_insert(data_path="value", frame=frame)

    scene.frame_set(7, subframe=0.25)
    args = parse_args(
        ["--source", pad.name, "--target", prop.name, "--group", group.name]
        + "--start 1 --stop 4 --gap-mm 1 --penetration-mm 1".split()
    )
    whole = run(scene, args)
    assert [r["state"] for r in whole] == [
        "within_limits",
        "within_limits",
        "possible_gap",
    ]
    args.substeps = 2
    rows = run(scene, args)
    assert len(rows) == 6 and all(r["vertices"] == 4 for r in rows)
    assert rows[1]["state"] == "possible_penetration"
    for i, expected in [(0, 0), (1, -2), (2, 0), (4, 3)]:
        assert math.isclose(rows[i]["signed_mm"], expected, abs_tol=0.001)
    args.group = "Missing"
    try:
        run(scene, args)
    except KeyError:
        pass
    else:
        raise AssertionError("Missing contact group accepted")
    print("PASS moving contact, gap, subframe penetration and time restoration")


if __name__ == "__main__":
    main()
