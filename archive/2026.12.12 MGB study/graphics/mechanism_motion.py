"""Operating poses and fluid cutaways for the engine, oil and cooling rewards."""
from math import cos, pi, radians, tau
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import bpy
from mathutils import Matrix, Vector

from bench_scale import PX_PER_MM, inspection_zoom
from layouts import ch1, ch2, ch3, ch4, ch5
from render_manual import camera_for

HERE = Path(__file__).resolve().parent
IDENTITY = Matrix.Identity(4)


def translation(mm):
    return Matrix.Translation(Vector(mm) / 1000)


def about(mm, transform):
    pivot = translation(mm)
    return pivot @ transform @ pivot.inverted()


def centre_mm(ob):
    local = sum((Vector(corner) for corner in ob.bound_box), Vector()) / 8
    return (ob.matrix_world @ local) * 1000


def remove(shop, objects):
    for ob in objects:
        shop.faces.remove(ob)
        bpy.data.objects.remove(ob, do_unlink=True)


def moving_parts(shop, placements):
    shop.items["Reward motion parts"] = placements
    shop.place("Reward motion parts", IDENTITY)


def enamel(tree, coverage):
    surface = tree.nodes.get("Material Output").inputs["Surface"]
    original = surface.links[0].from_socket
    paint = tree.nodes.new("ShaderNodeEmission")
    paint.inputs["Color"].default_value = (0.93, 0.74, 0.32, 1)
    mix = tree.nodes.new("ShaderNodeMixShader")
    for src, dst in zip((coverage, original, paint.outputs[0]), mix.inputs):
        tree.links.new(src, dst)
    tree.links.new(mix.outputs[0], surface)


def valve_lift(crank_degrees, inlet):
    # Measured from firing TDC. A smooth illustrative lift joins the manual's
    # opening and closing angles across the exhaust and intake strokes.
    opening, duration = (344, 252) if inlet else (129, 252)
    travel = (crank_degrees - opening) % 720
    if travel >= duration:
        return 0
    return (1 - cos(tau * travel / duration)) / 2


def head(shop, phase=235, show_lift=True):
    # Cylinder one is at the timing end (+X). Each firing is 180 crank degrees apart.
    firing_order = (144, -48, -144, 48)
    stations = {x: [] for x in ch2.VALVES}
    paints = {}
    for ob in shop.faces:
        if ob["source"] != ch2.GEAR or ob["piece"] in ("rocker_shaft", "stand"):
            continue
        x = min(stations, key=lambda v: abs(v - centre_mm(ob).x))
        name = ob["piece"]
        stations[x].append((ob, name, ob.matrix_world.copy()))
        if show_lift and name in ("rocker", "tappet", "inlet_valve", "exhaust_valve"):
            # The same warm cue appears at both ends of the working linkage.
            # Drive it from actual lift, so a seated valve is always plain metal.
            slot = ob.material_slots[0]
            base = slot.material
            if base not in paints:
                mat = base.copy()
                tree = mat.node_tree
                tint = tree.nodes.new("ShaderNodeSeparateXYZ")
                tree.links.new(tree.nodes.new("ShaderNodeObjectInfo").outputs["Color"], tint.inputs[0])
                enamel(tree, tint.outputs["X"])
                paints[base] = mat
            slot.link = 'OBJECT'
            slot.material = paints[base]

    def pose(t):
        for x, parts in stations.items():
            cylinder = min(firing_order, key=lambda c: abs(c - x))
            lift = valve_lift(phase + t * 720 - 180 * firing_order.index(cylinder), x in ch2.INLET)
            # The assembled still already has the front exhaust fully open.
            delta = lift - int(x == ch2.FRONT_EXHAUST)
            for ob, name, rest in parts:
                if name in ("rocker", "adjuster"):
                    side = -1 if shop.chapter == 4 else 1
                    move = about((0, -34 * side, ch2.CLOSED_ROCKER_Z),
                                 Matrix.Rotation(radians(-13 * side * delta), 4, 'X'))
                elif "spring" in name:
                    height = 32 if name.startswith("inner") else 31.3
                    if x == ch2.FRONT_EXHAUST:
                        height -= ch2.OPEN_DROP
                    move = about((0, 0, 69.7), Matrix.Diagonal((1, 1, 1 - ch2.OPEN_DROP * delta / height, 1)))
                elif name in ("pushrod", "tappet"):
                    move = translation((0, 0, ch2.CAM_LIFT * delta))
                else:  # The valve, its retainer and both cotters travel together.
                    move = translation((0, 0, -ch2.OPEN_DROP * delta))
                ob.matrix_world = move @ rest
                ob.color = (0.84 * lift, 0, 0, 1)
    return pose


def timing_stripe(shop, name, centre):
    """A radial paint stripe across the real gear face and the end of its shaft."""
    axis = bpy.data.objects.new(name, None)
    shop.scene.collection.objects.link(axis)
    origin = translation((ch3.FRONT, *centre))
    painted = {}

    def apply(objects, spin):
        axis.matrix_world = spin @ origin
        for ob in objects:
            for slot in ob.material_slots:
                base = slot.material
                if base not in painted:
                    mat = base.copy()
                    tree = mat.node_tree
                    def math_node(operation, a, b=None):
                        node = tree.nodes.new("ShaderNodeMath")
                        node.operation = operation
                        for i, value in enumerate((a, b)):
                            if isinstance(value, (int, float)):
                                node.inputs[i].default_value = value
                            elif value is not None:
                                tree.links.new(value, node.inputs[i])
                        return node.outputs[0]
                    coords = tree.nodes.new("ShaderNodeTexCoord")
                    coords.object = axis
                    xyz = tree.nodes.new("ShaderNodeSeparateXYZ")
                    tree.links.new(coords.outputs["Object"], xyz.inputs[0])
                    x, y, z = xyz.outputs
                    sector = math_node("LESS_THAN", math_node("ABSOLUTE", y),
                                       math_node("MULTIPLY", z, 0.62))
                    face = math_node("MULTIPLY", sector, math_node("GREATER_THAN", x, 0.005))
                    enamel(tree, face)
                    painted[base] = mat
                slot.link = 'OBJECT'
                slot.material = painted[base]
    return apply


# The outer throw starts at y=-0.8r, z=0.6r, approaching top dead centre.
# Choose that next TDC as the change from exhaust to intake for cylinder one.
FRONT_PHASE = 360 - 53.1301023542


def chamber(shop):
    # Open the gasket at this one bore. From the timing bench the full sheet
    # otherwise hides almost all of the gas and the valve discs above it.
    for part in shop.faces:
        if part["source"] != ch3.JOINT:
            continue
        name = part["piece"]
        if name == "gasket" or (name == "fire_ring" and centre_mm(part).x > 100):
            data, _ = shop.templates[ch3.JOINT, "section_" + name]
            part.data = data
    moving_parts(shop, [ch3.mesh("models/cylinder-charge", "charge")])
    ob = shop.faces[-1]
    rest = ob.matrix_world.copy()
    mat = bpy.data.materials.new("Gas in the cutaway cylinder")
    mat.use_nodes = True
    tree = mat.node_tree
    paint = tree.nodes.new("ShaderNodeEmission")
    tree.links.new(paint.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
    ob.material_slots[0].link = 'OBJECT'
    ob.material_slots[0].material = mat

    def pose(t):
        crown = ch1.piston_and_rod(144, -2 * tau * t)[0].at[2] + 64
        ob.matrix_world = (translation((144, 0, crown)) @
                           Matrix.Diagonal((1, 1, (7 - crown) / 100, 1)) @ rest)
        phase = (FRONT_PHASE + 720 * t) % 720
        colour = ((0.98, 0.37, 0.055) if phase < 180 else
                  (0.56, 0.41, 0.34) if phase < 360 else (0.16, 0.62, 0.83))
        paint.inputs["Color"].default_value = (*colour, 1)
    return pose


def timing(shop, complete=False, lubrication=False):
    # Keep the stationary geometry in the actual chapter assembly, including
    # its fitted oil and cooling systems. Replace only solids with a moving pose.
    def mesh_keys(placements):
        for part in placements:
            if part.source is None:
                yield from mesh_keys(shop.items[part.name])
            else:
                yield part.source, part.name

    moving = set(mesh_keys([ch3.ref("Crankshaft"), ch3.ref("Camshaft with sprocket"),
                            ch3.ref("Small crank sprocket"), *ch1.piston_and_rod(144), *ch3.chain()]))
    remove(shop, [ob for ob in shop.faces if (ob["source"], ob["piece"]) in moving])
    if complete:
        valves = head(shop, phase=FRONT_PHASE, show_lift=False)
        fluid = oil_flow(shop) if lubrication else chamber(shop)
    else:
        crank_stripe = timing_stripe(shop, "Crank paint coordinates", ch3.CRANK)
        cam_stripe = timing_stripe(shop, "Cam paint coordinates", ch3.CAM)
    last_pose = []
    def pose(t):
        remove(shop, last_pose)
        first = len(shop.faces)
        angle = -2 * tau * t
        crank = about((0, *ch3.CRANK), Matrix.Rotation(angle, 4, 'X'))
        # Match the open valves to the piston phase in the operating engine.
        # A whole number of tooth pitches keeps the rollers engaged.
        # On the oil bench the timing drive is reflected before fitting.
        drive = -1 if shop.chapter == 4 else 1
        cam_angle = drive * (angle / 2 - (radians(27) if complete else 0))
        cam = about((0, *ch3.CAM), Matrix.Rotation(cam_angle, 4, 'X'))
        shop.place("Crankshaft", crank)
        shop.place("Small crank sprocket", crank if drive == 1 else crank.inverted())
        shop.place("Camshaft with sprocket", cam)
        if complete:
            valves(t)
            fluid(t)
        else:
            crank_stripe([ob for ob in shop.faces[first:] if ob["piece"] in
                          ("crank_sprocket", "crank_nose", "crank_key", "crank_mark")], crank)
            cam_stripe([ob for ob in shop.faces[first:] if ob["piece"] in
                        ("cam_sprocket", "cam_mark", "cam_locknut")], cam)
        moving_parts(shop, [p for x in ch1.CYLINDERS for p in ch1.piston_and_rod(x, angle)]
                     + ch3.chain(advance=-drive * ch3.CAM_TEETH * t))
        last_pose[:] = shop.faces[first:]
    return pose


def flow_bands(shop, pieces, direction, spacing, colours=((0.92, 0.34, 0.022), (1.0, 0.85, 0.27)), *, feed_mm=None):
    # Measure along the installed passage in world space, independently of
    # the local axes used to model each length of pipe or hose.
    mat = bpy.data.materials.new("Flow through " + pieces[0])
    mat.use_nodes = True
    tree = mat.node_tree
    along = tree.nodes.new("ShaderNodeVectorMath")
    along.operation = "DOT_PRODUCT"
    tree.links.new(tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"], along.inputs[0])
    along.inputs[1].default_value = direction
    band = tree.nodes.new("ShaderNodeMath")
    band.operation = "MULTIPLY_ADD"
    distance = along.outputs["Value"]
    if feed_mm is not None:
        # Oil from the filter runs both ways from its entry into the gallery.
        delta = tree.nodes.new("ShaderNodeMath")
        delta.operation = "SUBTRACT"
        tree.links.new(distance, delta.inputs[0])
        delta.inputs[1].default_value = feed_mm / 1000
        away = tree.nodes.new("ShaderNodeMath")
        away.operation = "ABSOLUTE"
        tree.links.new(delta.outputs[0], away.inputs[0])
        distance = away.outputs[0]
    tree.links.new(distance, band.inputs[0])
    band.inputs[1].default_value = 1000 / spacing
    frac = tree.nodes.new("ShaderNodeMath")
    frac.operation = "FRACT"
    tree.links.new(band.outputs[0], frac.inputs[0])
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = 'CONSTANT'
    ramp.color_ramp.elements[0].color = (*colours[0], 1)
    ramp.color_ramp.elements[1].position = 0.57
    ramp.color_ramp.elements[1].color = (*colours[1], 1)
    tree.links.new(frac.outputs[0], ramp.inputs[0])
    paint = tree.nodes.new("ShaderNodeEmission")
    tree.links.new(ramp.outputs[0], paint.inputs[0])
    tree.links.new(paint.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
    for ob in shop.faces:
        if ob["piece"] in pieces:
            ob.material_slots[0].link = 'OBJECT'
            ob.material_slots[0].material = mat
    return band.inputs[2]


def oil_flow(shop):
    pickup = flow_bands(shop, ("pickup_oil",), (0, 0, 1), 35)
    gallery = flow_bands(shop, ("gallery_oil",), (1, 0, 0), 65, feed_mm=108)
    delivery = flow_bands(shop, ("pump_passage",), (0, 0, 1), 35)
    filtered = flow_bands(shop, ("filter_return",), (0, -1 if shop.chapter == 5 else 1, 0), 35)
    branch = flow_bands(shop, ("gallery_branch", "bearing_oil"), (0, 0, 1), 28)
    def pose(t):
        pickup.default_value = delivery.default_value = filtered.default_value = -4 * t
        gallery.default_value = -4 * t
        branch.default_value = 4 * t
    return pose


def oil_pump(shop):
    rotors = [(ob, ob.matrix_world.copy()) for ob in shop.faces
              if ob["piece"] in ("inner_rotor", "outer_rotor", "pump_stud")]
    moving_parts(shop, [ch4.pump("pocket_oil"),
                        ch4.circuit("pickup_oil", at=tuple(-n for n in ch4.PUMP_ORIGIN))])
    pickup_flow = flow_bands(shop, ("pickup_oil",), (0, 0, 1), 32)

    def pose(t):
        pickup_flow.default_value = -3 * t
        for ob, rest in rotors:
            inner = ob["piece"] != "outer_rotor"
            angle = pi * t * (1 if inner else 4/5)
            ob.matrix_world = about((2.9 if inner else 0, 0, 0), Matrix.Rotation(angle, 4, 'Z')) @ rest
    return pose


def coolant_lane(y):
    # Keep the original spacing and speed down the core. sample() includes
    # a hidden return interval between the two headers.
    points = [Vector(p) for p in (
        (372,-105,121), (408,-108,121), (461,-108,121), (478,y,121),
        (478,y,101), (478,y,-254), (473,y,-277),
        (460,-108,-279), (405,-108,-279), (377,-111,-279),
    )]
    lengths = [(b-a).length for a,b in zip(points, points[1:])]
    total = sum(lengths)
    def sample(t):
        distance = (t % 1) * total
        for a,b,length in zip(points, points[1:], lengths):
            if distance <= length:
                return a.lerp(b, distance / length)
            distance -= length
        return points[-1]
    return sample


def radiator(shop, all_motion=True):
    remove(shop, [ob for ob in shop.faces if ob["source"] == "models/cooling-tracers"])
    # The same modelled bore supplies the fluid core and the cut edge of the
    # hose. Rubber, clamps and necks keep their normal depth and hide the fluid.
    for ob in shop.faces:
        if ob["piece"] in ("upper_hose_section", "lower_hose_section"):
            side = ob["piece"].split("_")[0]
            ob.data = shop.templates[ob["source"], side + "_flow_window"][0]
    moving_parts(shop, [ch5.hose("upper_coolant"), ch5.hose("lower_coolant")])
    upper = flow_bands(shop, ("upper_coolant",), (1, -0.55, 0.25), 74,
                       ((0.66, 0.075, 0.047), (0.98, 0.35, 0.21)))
    lower = flow_bands(shop, ("lower_coolant",), (0.55, -0.25, -1), 74,
                       ((0.045, 0.27, 0.50), (0.19, 0.69, 0.90)))
    engine = timing(shop, complete=True, lubrication=True) if all_motion else None
    charge = chamber(shop) if all_motion else None
    fan_parts = {p.name for p in ch5.FAN} | {"impeller", "crank_pulley"}
    drive = [(ob, ob.matrix_world.copy()) for ob in shop.faces if ob["piece"] in fan_parts]
    previous_tracers = []
    lanes = [coolant_lane(y) for y in ch5.SECTION_ROWS]


    def pose(t):
        remove(shop, previous_tracers)
        upper.default_value = -5 * t
        lower.default_value = 5 * t
        if engine:
            engine(t)
            charge(t)
        for ob, rest in drive:
            crank = ob["piece"] == "crank_pulley"
            centre = ch3.CRANK if crank else (20, -48)
            turns = 2 if crank else 8 / 3
            ob.matrix_world = about((0, *centre), Matrix.Rotation(-turns * tau * t, 4, 'X')) @ rest
        first = len(shop.faces)
        tracers = []
        for i, sample in enumerate(lanes):
            for j in range(5):
                pos = sample(t + j/5 + i/24)
                if pos.x < 450:  # Flow in the hoses has its own continuous cutaway.
                    continue
                colour = ("hot" if pos.z > 39 else "warm" if pos.z > -20 else
                          "tepid" if pos.z > -75 else "cool" if pos.z > -160 else "cold")
                tracers.append(ch5.trace(colour, at=tuple(pos)))
        moving_parts(shop, tracers)
        previous_tracers[:] = shop.faces[first:]
        for ob in previous_tracers:
            centre = centre_mm(ob)
            if centre.x > 475 and -262 < centre.z < 108:
                # A long coloured parcel fits the narrow tube and gives the
                # eye an edge that travels several phone pixels down the core.
                ob.matrix_world = about(centre, Matrix.Diagonal((1.25, 0.62, 2.05, 1))) @ ob.matrix_world
    return pose


# Each full cycle ends exactly one regular frame interval before it loops.
REWARDS = {
    "Pushrod-operated valves": (head, 48, 3200),
    "Tensioned timing chain": (timing, 60, 4000),
    "Four-stroke engine": (lambda shop: timing(shop, complete=True), 48, 4000),
    "Oil pump with pickup": (oil_pump, 24, 2000),
    "Engine with circulating oil": (lambda shop: timing(shop, complete=True, lubrication=True), 48, 4000),
    "Engine and radiator": (radiator, 40, 3200),
}


def render(shop, chapter, title, eye, output, detail, cache, cooling_only=False):
    scene = shop.scene
    pixels = 4000 * PX_PER_MM[chapter] * inspection_zoom(chapter, title)
    camera_for(scene, shop.faces, eye, False, pixels_per_metre=pixels)
    if chapter == 2:
        # The followers now travel below and above the assembly pose.
        scene.render.resolution_y += 40
    if chapter == 3:
        # Travel of the outer crank cheeks below their assembly pose.
        scene.render.resolution_y += 96
        # camera_for fits the larger dimension. Keep the physical scale when
        # the extra height makes this a portrait canvas.
        scene.camera.data.ortho_scale = max(scene.render.resolution_x, scene.render.resolution_y) / pixels
    size = scene.render.resolution_x, scene.render.resolution_y
    old_resolution, old_ink = scene.render.resolution_percentage, scene.render.line_thickness
    scene.render.resolution_percentage = 50
    scene.render.line_thickness = old_ink * 0.5
    build, count, duration = REWARDS[title]
    pose = radiator(shop, all_motion=False) if cooling_only else build(shop)
    with TemporaryDirectory(dir=cache) as folder:
        directory = Path(folder)
        treatments = detail if isinstance(detail, tuple) else (detail,) if detail else ()
        variants = {d: directory / Path(d.output).stem for d in treatments if d.output}
        for dest in variants.values():
            dest.mkdir()
        for i in range(count):
            pose(i / count)
            bpy.context.view_layer.update()
            frame = directory / f"frame-{i:02}.png"
            scene.render.filepath = str(frame)
            bpy.ops.render.render(write_still=True)
            for d in treatments:
                mask = directory / "fitted-mask.png"
                shop.detail_mask(d, mask)
                target = variants[d] / frame.name if d.output else frame
                subprocess.run(["uv", "run", "--with", "pillow", "python", str(HERE / "detail_ink.py"),
                                str(frame), str(mask), str(target)], check=True)
        for source, dest in [(directory, output), *((folder, output.parent / d.output)
                                                    for d, folder in variants.items())]:
            subprocess.run(["uv", "run", "--with", "pillow", "python", str(HERE / "encode_motion.py"),
                            str(source), str(dest), str(count), str(duration), *map(str,size)], check=True)
    if title == "Tensioned timing chain":
        for name in ("Crank paint coordinates", "Cam paint coordinates"):
            bpy.data.objects.remove(bpy.data.objects[name], do_unlink=True)
    scene.render.use_freestyle = True
    scene.render.resolution_percentage, scene.render.line_thickness = old_resolution, old_ink
    camera = scene.camera
    data = camera.data
    bpy.data.objects.remove(camera, do_unlink=True)
    bpy.data.cameras.remove(data)
