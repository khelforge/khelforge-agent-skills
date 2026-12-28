"""Inspect one expected contact patch in an open Blender scene without saving it."""

import argparse
import json
import math
import sys


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--source", required=True)
    parser.add_argument("--group", required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument(
        "--stop", type=int, required=True, help="Exclusive Blender frame"
    )
    parser.add_argument("--substeps", type=int, default=1)
    parser.add_argument("--gap-mm", type=float, required=True)
    parser.add_argument("--penetration-mm", type=float, required=True)
    args = parser.parse_args(argv)
    if args.start >= args.stop or args.substeps < 1:
        parser.error("Specify a nonempty interval and positive sample count per frame")
    if args.source == args.target:
        parser.error("Source and target must be different objects")
    for tolerance in (args.gap_mm, args.penetration_mm):
        if not math.isfinite(tolerance) or tolerance < 0:
            parser.error("Tolerances must be finite and nonnegative")
    return args


def surface_tree(target):
    import bmesh
    from mathutils.bvhtree import BVHTree

    if not target.matrix_world.to_3x3().determinant() > 0:
        raise ValueError("Use a target with a positive, nonsingular world transform")
    mesh = bmesh.new()
    try:
        mesh.from_mesh(target.data)
        if not mesh.faces or any(
            not edge.is_manifold or not edge.is_contiguous for edge in mesh.edges
        ):
            raise ValueError("Use a closed, consistently wound target mesh")
        if not mesh.calc_volume(signed=True) > 0:
            raise ValueError("Check target normals and volume")
        mesh.transform(target.matrix_world)
        mesh.normal_update()
        return BVHTree.FromBMesh(mesh)
    finally:
        mesh.free()


def distances_mm(source, group_name, target, mm_per_unit):
    tree = surface_tree(target)
    group = source.vertex_groups[group_name].index
    distances = {}
    for vertex in source.data.vertices:
        if not any(g.group == group and g.weight > 0 for g in vertex.groups):
            continue
        point = source.matrix_world @ vertex.co
        hit, normal, _, distance = tree.find_nearest(point)
        if hit is None or not normal.length or not math.isfinite(distance):
            raise ValueError("Invalid nearest face or distance")
        # The sign is a local estimate at the closest face, especially near seams.
        sign = -1 if (point - hit).dot(normal) < 0 else 1
        distances[vertex.index] = sign * distance * mm_per_unit
    if not distances:
        raise ValueError("No weighted vertices in the evaluated contact group")
    return distances


def classify(distances, gap_mm, penetration_mm):
    # A single inside vertex warrants review. A gap requires the entire patch to lift.
    vertex = min(distances, key=distances.get)
    distance = distances[vertex]
    if distance < -penetration_mm:
        return "possible_penetration", vertex, distance
    if distance > gap_mm:
        return "possible_gap", vertex, distance
    return "within_limits", vertex, distance


def inspect_contact(args):
    import bpy

    context = bpy.context
    scene = context.scene
    source = context.view_layer.objects[args.source]
    target = context.view_layer.objects[args.target]
    if source.type != "MESH" or target.type != "MESH":
        raise ValueError("Use two mesh objects in the active view layer")
    if source.mode != "OBJECT" or target.mode != "OBJECT":
        raise ValueError("Switch to Object Mode before sampling")
    mm_per_unit = 1000 * scene.unit_settings.scale_length
    original = scene.frame_current, scene.frame_subframe
    indices = None
    flagged = 0
    try:
        for tick in range(args.start * args.substeps, args.stop * args.substeps):
            frame, substep = divmod(tick, args.substeps)
            scene.frame_set(frame, subframe=substep / args.substeps)
            if scene.frame_current != frame:
                raise ValueError("Requested frame is outside Blender's supported range")
            graph = context.evaluated_depsgraph_get()
            values = distances_mm(
                source.evaluated_get(graph),
                args.group,
                target.evaluated_get(graph),
                mm_per_unit,
            )
            if indices is None:
                indices = set(values)
            elif indices != values.keys():
                raise ValueError("Evaluated patch membership changed during sampling")
            state, vertex, distance = classify(values, args.gap_mm, args.penetration_mm)
            flagged += state != "within_limits"
            print(
                "CONTACT",
                json.dumps(
                    dict(
                        frame=frame,
                        substep=substep,
                        substeps=args.substeps,
                        vertices=len(values),
                        vertex=vertex,
                        signed_mm=distance,
                        state=state,
                    ),
                    allow_nan=False,
                ),
            )
    finally:
        scene.frame_set(original[0], subframe=original[1])
    print("CONTACT_SUMMARY", json.dumps(dict(flagged=flagged, **vars(args))))
    return flagged


if __name__ == "__main__":
    arguments = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    inspect_contact(parse_args(arguments))
