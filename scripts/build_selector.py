"""Build an original rotary control in a separate Blender scene. No files are saved."""

from math import cos, radians, sin

import bpy
from mathutils import Vector


def mm(*xyz):
    return Vector(xyz) * 0.001


def material(name, color, metallic, roughness):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Roughness"].default_value = roughness
    mat.diffuse_color = (*color, 1)
    return mat


def part(name, xyz, mat, bevel=0, parent=None, angle=0):
    obj = bpy.context.object
    obj.name = name
    obj.parent = parent
    obj.location = mm(*xyz)
    obj.rotation_euler.z = radians(angle)
    obj.data.materials.append(mat)
    if bevel:
        edge = obj.modifiers.new("Edge radius", "BEVEL")
        edge.width = bevel * 0.001
        edge.segments = 4
        edge.harden_normals = True
        obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
    return obj


def box(name, xyz, size, mat, bevel=0, parent=None, angle=0):
    bpy.ops.mesh.primitive_cube_add(size=1)
    bpy.context.object.dimensions = mm(*size)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return part(name, xyz, mat, bevel, parent, angle)


def disk(name, xyz, radius, height, mat, bevel=0, parent=None, sides=64):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=sides, radius=radius * 0.001, depth=height * 0.001
    )
    return part(name, xyz, mat, bevel, parent)


def aim(obj, point):
    obj.rotation_euler = (point - obj.location).to_track_quat("-Z", "Y").to_euler()


def light(name, xyz, width, length, color, energy):
    bpy.ops.object.light_add(type="AREA", location=mm(*xyz))
    lamp = bpy.context.object
    lamp.name = name
    lamp.data.shape = "RECTANGLE"
    lamp.data.size = width * 0.001
    lamp.data.size_y = length * 0.001
    lamp.data.color = color
    lamp.data.energy = energy
    aim(lamp, mm(0, 35, 30))


def build():
    if bpy.data.filepath or bpy.context.mode != "OBJECT":
        raise RuntimeError("Use a fresh Blender session in Object Mode")
    scene = bpy.data.scenes.new("Deck selector study")
    bpy.context.window.scene = scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start, scene.frame_end = 1, 49
    scene.world = bpy.data.worlds.new("Studio")
    scene.world.color = (0.07, 0.09, 0.13)

    body = material("Enamel", (0.025, 0.085, 0.11), 0.08, 0.29)
    rubber = material("Rubber", (0.012, 0.016, 0.021), 0, 0.56)
    alloy = material("Machined alloy", (0.46, 0.51, 0.56), 0.95, 0.24)
    carbon = material("Dark steel", (0.055, 0.068, 0.085), 0.8, 0.32)
    pigment = material("Safety orange", (0.95, 0.145, 0.012), 0.05, 0.25)
    ivory = material("Index paint", (0.83, 0.83, 0.7), 0, 0.45)
    deck = material("Backdrop", (0.025, 0.032, 0.044), 0, 0.75)

    box("Deck", (0, 0, -33), (3000, 3000, 10), deck)
    box("Housing", (0, 34, -15), (268, 228, 26), body, 9)
    box("Seal", (0, 34, -1), (254, 214, 2), rubber, 0.7)
    box("Faceplate", (0, 34, 3), (250, 210, 6), carbon, 2)
    for x in (-109, 109):
        for y in (-55, 123):
            disk("Washer", (x, y, 6.6), 8, 1.2, alloy, 0.35)
            disk("Hex fastener", (x, y, 9.2), 6, 4, carbon, 0.45, sides=6)
            disk("Witness mark", (x, y, 11.25), 2, 0.1, alloy)

    for angle in range(-60, 61, 5):
        radius = 119
        pos = (-radius * sin(radians(angle)), radius * cos(radians(angle)), 6.1)
        major = angle % 15 == 0
        ink = pigment if angle in (-45, 0, 45) else ivory
        box(
            "Scale",
            pos,
            (2.4 if major else 1, 12 if major else 5, 0.2),
            ink,
            angle=angle,
        )

    disk("Socket", (0, 0, 10), 42, 8, body, 2)
    disk("Bearing", (0, 0, 15), 34, 2, alloy, 0.45)
    disk("Spindle", (0, 0, 17), 24, 2, rubber, 0.4)
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=mm(0, 0, 18))
    pivot = bpy.context.object
    pivot.name = "Selector pivot"
    pivot.empty_display_size = 0.025
    box("Arm", (0, 43, 7), (34, 112, 14), pigment, 4, pivot)
    disk("Hub", (0, 0, 9), 26, 16, pigment, 2, pivot)
    disk("Axle cap", (0, 0, 19), 19, 4, alloy, 1, pivot)
    disk("Lock nut", (0, 0, 24), 11, 6, carbon, 0.6, pivot, sides=6)
    box("Pointer", (0, 104, 5), (4, 10, 4), ivory, 0.6, pivot)
    disk("Collar", (0, 82, 17), 14, 6, alloy, 1, pivot)
    grip = disk("Grip", (0, 82, 53), 14, 66, rubber, 1.5, pivot)
    for z in (22, 26, 80, 84):
        disk("End ridge", (0, 82, z), 14.8, 1.8, rubber, 0.6, pivot)
    disk("Grip cap", (0, 82, 87.5), 13, 3, pigment, 1, pivot)
    disk("Cap insert", (0, 82, 89.2), 8, 0.4, carbon, 0.15, pivot)

    for frame, angle in [(1, -45), (9, -45), (25, 0), (41, 45), (49, 45)]:
        pivot.rotation_euler.z = radians(angle)
        pivot.keyframe_insert(data_path="rotation_euler", index=2, frame=frame)
    for frame in range(1, 50):
        scene.frame_set(frame)
        offset = grip.matrix_world.translation - pivot.matrix_world.translation
        if abs(offset.xy.length - 0.082) > 1e-6 or abs(offset.z - 0.053) > 1e-6:
            raise ValueError(f"Grip left its intended arc at frame {frame}")
    scene.frame_set(13)
    light("Softbox", (-300, -200, 500), 450, 290, (1, 0.89, 0.75), 7)
    light("Rim", (50, 420, 220), 420, 60, (0.5, 0.73, 1), 8)
    light("Strip", (390, -40, 150), 75, 300, (1, 0.59, 0.32), 4)
    bpy.ops.object.camera_add(location=mm(245, -390, 460))
    scene.camera = bpy.context.object
    scene.camera.data.lens = 52
    scene.camera.data.clip_start = 0.005
    aim(scene.camera, mm(0, 31, 5))
    print("PASS selector radius and height at 49 frames")


if __name__ == "__main__":
    build()
