"""Build a separate KhelForge product-lighting exercise in a fresh Blender session."""

import sys
from math import cos, pi, radians, sin
from pathlib import Path

import bpy


sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_selector import aim, box, disk, material, mm, part  # noqa: E402


def ring(name, radius, width, z, height, mat, parent=None, y=0, bevel=0.18):
    vertices, faces = [], []
    for i in range(192):
        a = i * 2 * pi / 192
        for r, top in [
            (radius - width, 0),
            (radius, 0),
            (radius, height),
            (radius - width, height),
        ]:
            vertices.append(mm(r * cos(a), r * sin(a), top))
        for j in range(4):
            k = (j + 1) % 4
            faces.append(
                (i * 4 + j, (i + 1) % 192 * 4 + j, (i + 1) % 192 * 4 + k, i * 4 + k)
            )
    return mesh_part(name, vertices, faces, (0, y, z), mat, bevel, parent)


def mesh_part(name, vertices, faces, xyz, mat, bevel, parent=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    return part(name, xyz, mat, bevel, parent)


def slab(name, width, depth, radius, z, height, mat, bevel, parent=None, y=0):
    vertices = []
    for angle, x, y_sign in [(0, 1, 1), (90, -1, 1), (180, -1, -1), (270, 1, -1)]:
        for step in range(13):
            a = radians(angle + step * 7.5)
            vertices.append(
                mm(
                    (width / 2 - radius) * x + radius * cos(a),
                    (depth / 2 - radius) * y_sign + radius * sin(a),
                    0,
                )
            )
    n = len(vertices)
    vertices += [v + mm(0, 0, height) for v in vertices]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    faces += [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    return mesh_part(name, vertices, faces, (0, y, z), mat, bevel, parent)


def polar(deg, r, z):
    a = radians(deg)
    return (-r * sin(a), r * cos(a), z)


def type_on_plate(text, loc, size, mat, angle=0, tracking=1.13):
    curve = bpy.data.curves.new(text, "FONT")
    curve.body = text
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.space_character = tracking
    curve.size = size * 0.001
    curve.resolution_u = 6
    curve.extrude = 0.00004
    obj = bpy.data.objects.new(text, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = mm(*loc)
    obj.rotation_euler.z = radians(angle)
    curve.materials.append(mat)
    return obj


def mill(body, cut):
    modifier = body.modifiers.new("Engrave", "BOOLEAN")
    modifier.operation = "DIFFERENCE"
    modifier.object = cut
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cut, do_unlink=True)


def strip(name, xyz, size, color, power):
    bpy.ops.object.light_add(type="AREA", location=mm(*xyz))
    obj = bpy.context.object
    obj.name = name
    obj.data.shape = "RECTANGLE"
    obj.data.size = size[0] * 0.001
    obj.data.size_y = size[1] * 0.001
    obj.data.color = color
    obj.data.energy = power
    aim(obj, mm(0, 0, 32))
    return obj


def build_camera(scene):
    bpy.ops.object.camera_add()
    camera = bpy.context.object
    scene.camera = camera
    camera.name = "Studio camera"
    camera.data.clip_start = 0.002
    camera.data.dof.use_dof = True
    camera.data.dof.aperture_blades = 9
    # One camera with adjacent end and start keys at each cut. No motion blur across edits.
    shots = [
        (1, (-112, -275, 194), (0, -63, 31), 92, 18),
        (24, (-44, -275, 218), (0, -63, 31), 91, 18),
        (25, (149, -39, 155), (47, 39, 85), 61, 32),
        (48, (158, 25, 179), (46, 39, 84), 64, 32),
        (49, (6, -90, 540), (0, 10, 39), 40, 32),
        (90, (-14, -150, 555), (0, 8, 39), 38, 32),
        (91, (-295, -485, 460), (0, 0, 15), 40, 42),
        (120, (-191, -505, 498), (0, 0, 15), 41, 42),
    ]
    for f, xyz, focus, lens, aperture in shots:
        camera.location = mm(*xyz)
        aim(camera, mm(*focus))
        camera.data.lens = lens
        camera.data.dof.focus_distance = (mm(*focus) - camera.location).length
        camera.data.dof.aperture_fstop = aperture
        for prop in ("location", "rotation_euler"):
            camera.keyframe_insert(data_path=prop, frame=f)
        for prop in ("lens", "dof.focus_distance", "dof.aperture_fstop"):
            camera.data.keyframe_insert(data_path=prop, frame=f)
    # Prevent Bézier handles at a cut from bending the adjacent camera move.
    for animated in (camera, camera.data):
        action = animated.animation_data.action
        if hasattr(action, "fcurves"):
            curves = action.fcurves
        else:
            slot = animated.animation_data.action_slot
            curves = action.layers[0].strips[0].channelbag(slot).fcurves
        for curve in curves:
            for key in curve.keyframe_points:
                key.interpolation = "LINEAR"
    for frame, tag in [(1, "Name"), (25, "Grip"), (49, "Transfer"), (91, "Wide")]:
        scene.timeline_markers.new(tag, frame=frame)


def build():
    if bpy.data.filepath or bpy.context.mode != "OBJECT":
        raise RuntimeError("Start a fresh Blender session")
    scene = bpy.data.scenes.new("KhelForge | Index")
    bpy.context.window.scene = scene
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 3
    scene.cycles.use_animated_seed = False
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 864
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start, scene.frame_end = 1, 120
    scene.world = bpy.data.worlds.new("Midnight studio")
    scene.world.color = (0.036, 0.047, 0.061)
    scene.view_settings.look = "AgX - Medium High Contrast"

    graphite = material("Graphite", (0.038, 0.048, 0.061), 0.79, 0.34)
    ink = material("Ink black", (0.007, 0.009, 0.013), 0.12, 0.46)
    steel = material("Satin steel", (0.33, 0.38, 0.43), 0.95, 0.255)
    brass = material("Champagne", (0.69, 0.39, 0.15), 0.94, 0.23)
    case = material("Petrol enamel", (0.012, 0.041, 0.055), 0.46, 0.27)
    white = material("Ceramic print", (0.88, 0.83, 0.67), 0.18, 0.36)
    amber = material("Copper anodizing", (0.91, 0.16, 0.024), 0.72, 0.24)
    rubber = material("Vulcanized grip", (0.018, 0.021, 0.026), 0.04, 0.5)
    glow = material("Amber lamp", (1, 0.23, 0.012), 0.1, 0.26)
    shader = glow.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Emission Color"].default_value = (1, 0.19, 0.012, 1)
    power = shader.inputs["Emission Strength"]
    for frame, strength in [
        (1, 0.35),
        (20, 2.5),
        (50, 2.5),
        (70, 4),
        (89, 5),
        (120, 3),
    ]:
        power.default_value = strength
        power.keyframe_insert(data_path="default_value", frame=frame)

    box("Bench", (0, 0, -6), (3000, 3000, 10), ink)
    slab("Foot", 228, 228, 22, -1, 4, rubber, 0.9)
    slab("Body", 246, 246, 25, 3, 20, case, 2.4)
    slab("Body line", 245, 245, 25, 12, 1.4, brass, 0.3)
    slab("Isolator", 241, 241, 24, 23, 2, ink, 0.45)
    slab("Top", 244, 244, 24, 25, 6, graphite, 1.6)
    for x in (-102, 102):
        for y in (-102, 102):
            disk("Recess", (x, y, 31.15), 8.8, 0.32, ink, 0.08)
            disk("Torx seat", (x, y, 31.55), 6.9, 0.8, steel, 0.28)
            disk("Socket", (x, y, 32), 3.5, 0.12, ink, sides=6)
            disk("Socket floor", (x, y, 32.1), 2.6, 0.1, graphite, sides=6)
    ring("Bezel", 110, 10, 31, 4, steel, bevel=0.8)
    ring("Gold hairline", 108, 1, 35, 0.35, brass, bevel=0.07)
    ring("Gasket", 105, 5, 35, 0.65, ink)
    ring("Inner edge", 101, 1.5, 35, 1, brass)
    disk("Dial", (0, 0, 33), 100, 4, ink, 0.4, sides=192)
    face = disk("Index plate", (0, 0, 35.6), 99, 1.2, graphite, sides=192)
    # Cut a single name recess into the metal. The lettering sits below the surface.
    mill(face, box("Name cutter", (0, -60, 36.24), (91, 16, 0.76), ink))
    box("Recess floor", (0, -60, 35.9), (90.9, 15.9, 0.06), ink)
    type_on_plate("KHELFORGE", (0, -60, 36.02), 11.2, white, tracking=1.31)
    type_on_plate("I N D E X    /    0 9", (0, -76, 36.32), 4.4, brass)
    for side in (-1, 1):
        box("Rule", (34 * side, -76, 36.31), (17, 0.5, 0.12), brass)
    for index in (-1, 0, 1):
        box("Insignia", (index * 4, -43, 36.32), (2.25, 6, 0.22), amber, 0.1, angle=-28)
    for a in range(-80, 81, 2):
        major = a % 10 == 0
        special = a in (-50, 0, 50)
        length = 11 if special else (8 if major else 3.8)
        box(
            "Graduation",
            polar(a, 96 - length / 2, 36.36),
            (1.6 if major else 0.63, length, 0.26),
            glow if special else white,
            angle=a,
        )
    for angle, label in [(50, "01"), (0, "02"), (-50, "03")]:
        type_on_plate(label, polar(angle, 77, 36.34), 7, white, angle)
    for side in (-1, 1):
        for i in range(9):
            box(
                "Side register",
                (side * 83, -5 - i * 4, 36.35),
                (9 - i * 0.5, 1.4, 0.28),
                ink,
                0.1,
            )
    ring("Bearing lip", 36, 4, 36.2, 2.8, brass)
    ring("Bearing race", 32, 4, 36.2, 3, ink)
    disk("Fixed bearing", (0, 0, 38), 28, 4, steel, 0.75)
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=mm(0, 0, 40))
    pivot = bpy.context.object
    pivot.name = "Selector pivot"
    pivot.empty_display_size = 0.02
    slab("Lever", 29, 91, 13, 0, 11, amber, 1.7, pivot, 31)
    slab("Spine", 17, 41, 7, 11, 0.8, graphite, 0.32, pivot, 39)
    box("Inlay", (0, 36, 11.95), (2, 20, 0.3), brass, 0.1, pivot)
    disk("Knuckle", (0, 0, 7.2), 24, 13, graphite, 1.2, pivot)
    ring("Gold trim", 21.5, 1.65, 13.7, 0.8, brass, pivot)
    disk("Crown", (0, 0, 14.6), 18.5, 2.2, steel, 0.6, pivot)
    disk("Insert", (0, 0, 16), 14.5, 1.1, ink, 0.4, pivot)
    for i in (-1, 0, 1):
        box("Crown mark", (i * 4, 0, 16.75), (2.5, 10, 0.4), glow, 0.12, pivot, -28)
    disk("Grip socket", (0, 60, 13.5), 15.3, 5, brass, 0.8, pivot)
    disk("Grip", (0, 60, 36), 13.8, 40, rubber, 0.7, pivot, sides=96)
    for i in range(64):
        a = i * 2 * pi / 64
        box(
            "Flute",
            (13.86 * cos(a), 60 + 13.86 * sin(a), 36),
            (0.85, 0.66, 31),
            graphite,
            0.22,
            pivot,
            i * 360 / 64,
        )
    for z in (17, 54):
        ring("Grip trim", 14.7, 1.8, z, 1.3, brass, pivot, 60)
    disk("Button", (0, 60, 56.5), 13, 2, amber, 0.65, pivot)
    disk("Button cap", (0, 60, 57.7), 10.8, 0.7, graphite, 0.27, pivot)
    ring("Illuminated index", 8, 1.15, 58.05, 0.25, glow, pivot, 60, 0.08)
    box("Needle", (0, 81.5, 6), (2.8, 12, 2.2), glow, 0.45, pivot)
    for f, a in [(1, -50), (52, -50), (65, 0), (72, 0), (85, 50), (120, 50)]:
        pivot.rotation_euler.z = radians(a)
        pivot.keyframe_insert(data_path="rotation_euler", index=2, frame=f)

    strip("Cool edge", (-340, 250, 185), (385, 66), (0.43, 0.72, 1), 4)
    strip("Key", (-265, -155, 415), (295, 230), (0.96, 0.94, 0.93), 2.8)
    strip("Amber edge", (395, 120, 117), (315, 45), (1, 0.48, 0.19), 2.4)
    strip("Reflection", (30, 295, 405), (330, 62), (0.83, 0.89, 1), 1.65)
    build_camera(scene)
    scene.frame_set(1)
    return scene


def verify(scene):
    """Check the practice rig before saving a copy or dispatching a render."""
    if (scene.frame_start, scene.frame_end, scene.render.fps) != (1, 120, 24):
        raise ValueError("Incorrect timeline")
    markers = sorted(m.frame for m in scene.timeline_markers)
    if markers != [1, 25, 49, 91] or scene.camera is None:
        raise ValueError("Expected four views")
    objects = scene.objects
    pivot = objects["Selector pivot"]
    grip = objects["Grip"]
    fixed = objects["Index plate"].matrix_world.copy()
    if objects["KHELFORGE"].data.body != "KHELFORGE":
        raise ValueError("Plate lettering changed")
    try:
        for f, a in [(1, -50), (52, -50), (65, 0), (72, 0), (85, 50), (120, 50)]:
            scene.frame_set(f)
            target = mm(*polar(a, 60, 76))
            if (grip.matrix_world.translation - target).length > 1e-6:
                raise ValueError(f"Grip misses its stop on frame {f}")
            if grip.parent != pivot or objects["Index plate"].matrix_world != fixed:
                raise ValueError(f"Incorrect parent space on frame {f}")
    finally:
        scene.frame_set(1)
    print("Verified plate, grip stops, markers and timeline")


if __name__ == "__main__":
    verify(build())
