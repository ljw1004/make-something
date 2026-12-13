"""Offline workshop-manual PNG renderer. Run with Blender; see the adjacent README."""
import argparse
import math
from pathlib import Path
import subprocess
import sys
import tempfile

import bmesh
import bpy
from mathutils import Vector


SUN_RAY = Vector((0.29, 0.21, -1))


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Sculta-Pipe source or an exported scene GLB")
    parser.add_argument("output", type=Path, help="Transparent PNG")
    parser.add_argument("--only", action="append", metavar="MESH", help="Visible mesh name (repeatable)")
    parser.add_argument("--frame", default="visible", metavar="visible|scene|MESH",
                        help="Frame visible parts, lock to the authored scene, or crop to one authored mesh")
    parser.add_argument("--offset", nargs=4, action="append", metavar=("MESH", "X", "Y", "Z"),
                        help="Move a mesh in Blender world millimetres before framing (repeatable)")
    parser.add_argument("--eye", nargs=3, type=float, default=(4, -6, 4), metavar=("X", "Y", "Z"),
                        help="View direction from the subject towards the camera, in Blender axes")
    parser.add_argument("--paper", action="store_true", help="Proof on warm paper with a cast shadow")
    parser.add_argument("--size", type=int, default=512)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if not args.source.is_file() or args.source.suffix.lower() not in {".glb", ".sculta"}:
        parser.error("source must be an existing .sculta or .glb file")
    if args.output.suffix.lower() != ".png" or not 32 <= args.size <= 2048:
        parser.error("use a .png output and a size between 32 and 2048 pixels")
    if not all(math.isfinite(x) for x in args.eye) or Vector(args.eye).length == 0:
        parser.error("--eye must be a finite nonzero direction")
    return args


def import_parts(source):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with tempfile.TemporaryDirectory(prefix="car-manual-") as directory:
        glb = source.resolve()
        if glb.suffix.lower() == ".sculta":
            glb = Path(directory) / "assembly.glb"
            subprocess.run(["npx", "--yes", "--package=sculta-3d@0.4.6", "sculta", "eval",
                            "--strict", "--scene", "--out", str(glb), str(source.resolve())],
                           cwd=source.resolve().parent, check=True)
        bpy.ops.import_scene.gltf(filepath=str(glb))
    return [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]


def join_seams(mesh):
    # GLB can split vertices at a change of normal. Weld those seams before tracing ink.
    bm = bmesh.new()
    bm.from_mesh(mesh)
    width = max(v.co.x for v in bm.verts) - min(v.co.x for v in bm.verts)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=max(width, 1e-6) * 1e-6)
    bm.to_mesh(mesh)
    bm.free()
    for face in mesh.polygons:
        face.use_smooth = True
    mesh.set_sharp_from_angle(angle=math.radians(38))
    mesh.update()


def turned_end(tree, color, axis, strength):
    """Fan-shaped reflection on a machined end face, centred in the mesh bounds."""
    nodes, link = tree.nodes, tree.links.new
    coordinates = nodes.new("ShaderNodeTexCoord")
    center = nodes.new("ShaderNodeVectorMath")
    center.operation = "SUBTRACT"
    link(coordinates.outputs["Generated"], center.inputs[0])
    center.inputs[1].default_value = (0.5, 0.5, 0.5)
    planar = nodes.new("ShaderNodeVectorMath")
    planar.operation = "MULTIPLY"
    link(center.outputs[0], planar.inputs[0])
    planar.inputs[1].default_value = tuple(float(i != axis) for i in range(3))
    radial = nodes.new("ShaderNodeVectorMath")
    radial.operation = "NORMALIZE"
    link(planar.outputs[0], radial.inputs[0])
    sheen = nodes.new("ShaderNodeVectorMath")
    sheen.operation = "DOT_PRODUCT"
    link(radial.outputs[0], sheen.inputs[0])
    tangent = Vector((0.88, 0.38, 0.72))
    tangent[axis] = 0
    sheen.inputs[1].default_value = tangent.normalized()
    wings = nodes.new("ShaderNodeMath")
    wings.operation = "ABSOLUTE"
    link(sheen.outputs["Value"], wings.inputs[0])
    fan = nodes.new("ShaderNodeValToRGB")
    fan.color_ramp.elements[0].position = 0.48
    fan.color_ramp.elements[1].position = 0.97
    fan.color_ramp.elements[1].color = (strength, strength, strength, 1)
    link(wings.outputs[0], fan.inputs[0])

    # Limit the reflection to faces almost square to the turning axis.
    local = nodes.new("ShaderNodeVectorTransform")
    local.vector_type = "NORMAL"
    local.convert_from, local.convert_to = "WORLD", "OBJECT"
    link(nodes.new("ShaderNodeNewGeometry").outputs["Normal"], local.inputs[0])
    component = nodes.new("ShaderNodeSeparateXYZ")
    link(local.outputs[0], component.inputs[0])
    facing = nodes.new("ShaderNodeMath")
    facing.operation = "ABSOLUTE"
    link(component.outputs[axis], facing.inputs[0])
    cap = nodes.new("ShaderNodeMapRange")
    cap.inputs["From Min"].default_value = 0.94
    cap.inputs["From Max"].default_value = 0.99
    link(facing.outputs[0], cap.inputs["Value"])
    mask = nodes.new("ShaderNodeMath")
    mask.operation = "MULTIPLY"
    link(cap.outputs[0], mask.inputs[0])
    link(fan.outputs["Color"], mask.inputs[1])
    finish = nodes.new("ShaderNodeMixRGB")
    link(mask.outputs[0], finish.inputs[0])
    link(color, finish.inputs[1])
    finish.inputs[2].default_value = (0.98, 0.97, 0.90, 1)
    return finish.outputs[0]


def reflected_light(tree, colour, normal, light, base):
    """Use the same display-space soft fill as later/raster.py, before inking."""
    nodes, link = tree.nodes, tree.links.new

    def gamma(value, exponent):
        node = nodes.new("ShaderNodeGamma")
        link(value, node.inputs["Color"])
        node.inputs["Gamma"].default_value = exponent
        return node.outputs[0]

    def smooth(value, low, high, bottom, top):
        node = nodes.new("ShaderNodeMapRange")
        node.interpolation_type = "SMOOTHSTEP"
        link(value, node.inputs["Value"])
        for name, limit in zip(("From Min", "From Max", "To Min", "To Max"), (low, high, bottom, top)):
            node.inputs[name].default_value = limit
        return node.outputs[0]

    def math_node(operation, left, right):
        node = nodes.new("ShaderNodeMath")
        node.operation = operation
        link(left, node.inputs[0])
        if isinstance(right, float):
            node.inputs[1].default_value = right
        else:
            link(right, node.inputs[1])
        return node.outputs[0]

    def vector(operation, left, right):
        node = nodes.new("ShaderNodeVectorMath")
        node.operation = operation
        if isinstance(left, tuple):
            node.inputs[0].default_value = left
        else:
            link(left, node.inputs[0])
        link(right, node.inputs["Scale"] if operation == "SCALE" else node.inputs[1])
        return node.outputs[0]

    # Only dark faces need a lift. Reduce it for already saturated cool paint.
    rgb = gamma(colour, 1 / 2.2)
    channels = nodes.new("ShaderNodeSeparateXYZ")
    link(rgb, channels.inputs[0])
    red, green, blue = channels.outputs
    brightest = math_node("MAXIMUM", red, math_node("MAXIMUM", green, blue))
    cool = min(1, max(0, (2 * (max(base[1:]) - base[0]) - .06) / .16))
    shadow = smooth(brightest, .13, .55, 1 - .73 * cool**2 * (3 - 2 * cool), 0)
    axis = nodes.new("ShaderNodeSeparateXYZ")
    link(normal, axis.inputs[0])
    up = smooth(axis.outputs["Z"], -.75, .95, .46, 1)
    sky = vector("SCALE", (.14, .16, .175), up)
    bounce = math_node("MULTIPLY", math_node("MAXIMUM", light, 0.), .048)
    fill = vector("SCALE", vector("ADD", sky, bounce), shadow)
    return gamma(vector("ADD", rgb, fill), 2.2)


def shade(material, span, *, cutaway=False):
    material.cycles.emission_sampling = "NONE"
    tree = material.node_tree
    original = next((n for n in tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    base = tuple(original.inputs["Base Color"].default_value[:3]) if original else (0.36, 0.39, 0.42)
    burgundy = cutaway and material.name.startswith("engine_burgundy")
    if burgundy:
        # Keep the red in the shadows. The inside wall, end face and bearing
        # saddles need different tones even when the main light misses them.
        base = (0.245, 0.047, 0.038)
    metal = original.inputs["Metallic"].default_value if original else 0
    roughness = original.inputs["Roughness"].default_value if original else 0.6
    nodes, link = tree.nodes, tree.links.new
    nodes.clear()
    normal = nodes.new("ShaderNodeNewGeometry").outputs["Normal"]
    # Fixed light on the upper left of the drawing. A ramp leaves broad zones on curved castings.
    light = nodes.new("ShaderNodeVectorMath")
    light.operation = "DOT_PRODUCT"
    link(normal, light.inputs[0])
    light.inputs[1].default_value = Vector((-0.6, -0.48, 0.84)).normalized()
    tone = nodes.new("ShaderNodeValToRGB")
    ramp = tone.color_ramp
    ramp.interpolation = "EASE"
    ramp.elements.remove(ramp.elements[1])
    stops = [(0, 0.42), (0.17, 0.50), (0.20, 0.79), (0.52, 0.87), (0.55, 1.12), (0.91, 1.27)]
    if cutaway:
        # A cutaway is lit from both sides. Keep unlit, parallel faces distinct
        # from the bottoms of the bores by preserving the signed normal range.
        signed = nodes.new("ShaderNodeMath")
        signed.operation = "MULTIPLY_ADD"
        signed.inputs[1].default_value = .5
        signed.inputs[2].default_value = .5
        link(light.outputs["Value"], signed.inputs[0])
        stops = [(0, .18), (.31, .37), (.43, .54), (.58, .62),
                 (.61, .96), (.76, 1.06), (.80, 1.52), (1, 1.75)]
    if burgundy:
        stops = [(0, .16), (.29, .23), (.34, .46), (.49, .54),
                 (.53, 1.18), (.65, 1.25), (.70, 1.64), (1, 1.75)]
    lift_rgb = (0.004, 0.006, 0.008) if cutaway else (0.016, 0.020, 0.022)
    for i, (position, brightness) in enumerate(stops):
        el = ramp.elements.new(position) if i else ramp.elements[0]
        el.color = (*[min(1, value * brightness + lift)
                      for value, lift in zip(base, lift_rgb)], 1)
    link(signed.outputs[0] if cutaway else light.outputs["Value"], tone.inputs["Fac"])
    color = tone.outputs["Color"]

    if metal > 0.15:
        # Broad reflected studio strip. Its width in normal space is independent of object scale.
        direction = nodes.new("ShaderNodeVectorMath")
        direction.operation = "DOT_PRODUCT"
        link(normal, direction.inputs[0])
        direction.inputs[1].default_value = Vector((-0.03, -0.99, 0.06)).normalized()
        gloss = nodes.new("ShaderNodeValToRGB")
        gloss.color_ramp.interpolation = "EASE"
        gloss.color_ramp.elements[0].position = 0.89
        gloss.color_ramp.elements[1].position = 0.96
        strength = metal * (1 - roughness) * 1.12
        gloss.color_ramp.elements[1].color = (strength, strength, strength, 1)
        link(direction.outputs["Value"], gloss.inputs["Fac"])
        reflection = nodes.new("ShaderNodeMixRGB")
        link(gloss.outputs["Color"], reflection.inputs[0])
        link(color, reflection.inputs[1])
        reflection.inputs[2].default_value = (0.94, 0.92, 0.83, 1)
        color = reflection.outputs[0]

    fields = material.name.lower().split("_")
    if len(fields) >= 3 and fields[0] == "turned" and fields[1] in ("x", "y", "z"):
        color = turned_end(tree, color, "xyz".index(fields[1]), metal * 0.73)

    if cutaway:
        # Light from the pulley end catches the cheeks and the stepped faces
        # of the main bearings, while the deeper chamber remains in shadow.
        side = nodes.new("ShaderNodeVectorMath")
        side.operation = "DOT_PRODUCT"
        link(normal, side.inputs[0])
        side.inputs[1].default_value = Vector((1, 0.18, -0.12)).normalized()
        rim = nodes.new("ShaderNodeValToRGB")
        rim.color_ramp.elements[0].position = .53
        rim.color_ramp.elements[1].position = .93
        link(side.outputs["Value"], rim.inputs[0])
        reflection = nodes.new("ShaderNodeMixRGB")
        reflection.blend_type = "ADD"
        link(rim.outputs[0], reflection.inputs[0])
        link(color, reflection.inputs[1])
        reflection.inputs[2].default_value = (*[v * .8 + .016 for v in base], 1.)
        if burgundy:
            reflection.inputs[2].default_value = (.115, .021, .019, 1.)
        color = reflection.outputs[0]

    recess = nodes.new("ShaderNodeAmbientOcclusion")
    recess.samples = 12
    recess.inputs["Distance"].default_value = span * 0.12
    wash = nodes.new("ShaderNodeMixRGB")
    wash.blend_type = "MULTIPLY"
    wash.inputs[0].default_value = 0.65 if cutaway else 0.42
    link(color, wash.inputs[1])
    link(recess.outputs["Color"], wash.inputs[2])
    paint = nodes.new("ShaderNodeEmission")
    lit = wash.outputs[0] if cutaway else reflected_light(tree, wash.outputs[0], normal, light.outputs["Value"], base)
    link(lit, paint.inputs["Color"])
    link(paint.outputs[0], nodes.new("ShaderNodeOutputMaterial").inputs["Surface"])


def camera_for(scene, meshes, direction, with_paper, pixels_per_metre=None):
    eye = Vector(direction).normalized()
    rotation = (-eye).to_track_quat("-Z", "Y")
    basis = [rotation @ Vector(axis) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    low, high = [math.inf] * 3, [-math.inf] * 3
    points = [obj.matrix_world @ vertex.co for obj in meshes for vertex in obj.data.vertices]
    if with_paper:
        ground_z = min(p.z for p in points)
        points += [p + SUN_RAY * (p.z - ground_z) for p in points]
    for p in points:
        for i, axis in enumerate(basis):
            distance = p.dot(axis)
            low[i], high[i] = min(low[i], distance), max(high[i], distance)
    center = sum((axis * ((a + b) / 2) for axis, a, b in zip(basis, low, high)), Vector())
    span = max(b - a for a, b in zip(low[:2], high[:2]))
    depth = high[2] - low[2]
    if span <= 0:
        raise ValueError("Camera has no visible extent")
    camera = bpy.data.cameras.new("Workshop orthographic")
    obj = bpy.data.objects.new(camera.name, camera)
    scene.collection.objects.link(obj)
    scene.camera = obj
    obj.rotation_euler = rotation.to_euler()
    obj.location = center + eye * (2 * span + depth)
    camera.type = "ORTHO"
    if pixels_per_metre is None:
        camera.ortho_scale = span * 1.12
    else:
        # The game displays PNGs at one quarter of their intrinsic size.
        # Keep the requested physical scale; vary the canvas, not the magnification.
        # A 176-pixel canvas gives a 44-pixel pickup target on the reference phone.
        width, height = [max(176, math.ceil((high[i] - low[i]) * pixels_per_metre) + 16)
                         for i in range(2)]
        scene.render.resolution_x, scene.render.resolution_y = width, height
        camera.ortho_scale = max(width, height) / pixels_per_metre
    camera.clip_start, camera.clip_end = span * 0.001, 5 * span + 2 * depth
    return span


def paper(scene, meshes, span):
    # A real receiving plane keeps shadows attached to the geometry when the view changes.
    scene.camera.data.ortho_scale *= 1.08
    points = [obj.matrix_world @ v.co for obj in meshes for v in obj.data.vertices]
    center = sum(points, Vector()) / len(points)
    bpy.ops.mesh.primitive_plane_add(size=span * 20,
                                     location=(center.x, center.y, min(p.z for p in points) - span * 0.001))
    ground = bpy.context.object
    mat = bpy.data.materials.new("Ivory proof paper")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.89, 0.85, 0.74, 1)
    bsdf.inputs["Roughness"].default_value = 1
    bsdf.inputs["Specular IOR Level"].default_value = 0
    ground.data.materials.append(mat)
    world = bpy.data.worlds.new("Broad fill")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes.get("Background").inputs["Color"].default_value = (1, 1, 1, 1)
    world.node_tree.nodes.get("Background").inputs["Strength"].default_value = 0.73
    light = bpy.data.lights.new("Softbox", "SUN")
    light.energy = 1.1
    light.angle = math.radians(6)
    sun = bpy.data.objects.new(light.name, light)
    scene.collection.objects.link(sun)
    sun.rotation_euler = SUN_RAY.to_track_quat("-Z", "Y").to_euler()
    scene.render.film_transparent = False
    scene.cycles.max_bounces = 1
    scene.cycles.samples = 24


def ink(scene, size, *, cutaway=False):
    scene.render.use_freestyle = True
    fs = bpy.context.view_layer.freestyle_settings
    fs.crease_angle = math.radians(132)
    types = ("silhouette", "border", "crease", "contour", "external_contour", "material_boundary")
    for index, (name, edges, width, color) in enumerate((
        ("Interior ink", {"crease", "material_boundary", "silhouette"}, 1.20, (0.030, 0.048, 0.056)),
        ("Outer ink", {"external_contour", "border"}, 2.05, (0.020, 0.033, 0.040)),
    )):
        lines = fs.linesets[0] if index == 0 and len(fs.linesets) else fs.linesets.new(name)
        lines.name = name
        for edge in types:
            setattr(lines, "select_" + edge, edge in edges)
        lines.linestyle = bpy.data.linestyles.new(name)
        style = lines.linestyle
        style.color = tuple(v * .28 for v in color) if cutaway else color
        style.thickness = max(0.75, width * size / 512) * (1.38 if cutaway else 1)
        style.caps = "ROUND"


def main():
    args = arguments()
    meshes = import_parts(args.source)
    visible = [obj for obj in meshes if not args.only or obj.name in args.only]
    missing = set(args.only or []) - {obj.name for obj in visible}
    if missing or not visible:
        raise ValueError(f"Check mesh selection {sorted(missing)}. Available: {[o.name for o in meshes]}")
    scene = bpy.context.scene
    by_name = {obj.name: obj for obj in meshes}
    if args.frame != "visible":
        if args.frame == "scene":
            framing = meshes
        elif args.frame in by_name:
            framing = [by_name[args.frame]]
        else:
            raise ValueError(f"Unknown frame: {args.frame}. Available meshes: {list(by_name)}")
        span = camera_for(scene, framing, args.eye, args.paper)
    for name, x, y, z in args.offset or []:
        if name not in by_name:
            raise ValueError(f"Unknown mesh for offset: {name}. Available: {list(by_name)}")
        obj = by_name[name]
        world = obj.matrix_world.copy()
        world.translation += Vector(tuple(float(v) * 0.001 for v in (x, y, z)))
        obj.matrix_world = world
    bpy.context.view_layer.update()
    if args.frame == "visible":
        span = camera_for(scene, visible, args.eye, args.paper)
    for obj in meshes:
        obj.hide_render = obj not in visible
    for mesh in {o.data for o in visible}:
        join_seams(mesh)
    for mat in {mat for obj in visible for mat in obj.data.materials if mat}:
        mat.use_nodes = True
        shade(mat, span)
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 8
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x = scene.render.resolution_y = args.size
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    if args.paper:
        paper(scene, visible, span)
    ink(scene, args.size)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(args.output.resolve())
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
