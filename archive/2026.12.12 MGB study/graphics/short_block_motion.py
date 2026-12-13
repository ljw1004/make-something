"""Chapter one's crank-and-piston reward. Bake with render_chapters.py."""
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

FRAME_COUNT = 32
TURN_MS = 2000


def render(shop, output, cache):
    import bpy
    from mathutils import Matrix

    from bench_scale import EYES, PX_PER_MM
    from layouts import ch1
    from render_manual import camera_for

    scene = shop.scene
    camera_for(scene, shop.faces, EYES[1], False, pixels_per_metre=4000 * PX_PER_MM[1])
    # The counterweight reaches 54.2 source pixels below its resting outline.
    # Equal margins preserve the existing tile centre as well as its magnification.
    scene.render.resolution_y += 2 * 56
    shop.clear()
    shop.items["Stationary block"] = ch1.stationary_block()
    shop.place("Stationary block", Matrix.Identity(4))
    count_fixed = len(shop.faces)
    shop.place("Crankshaft", Matrix.Identity(4))
    crank = [(ob, ob.matrix_world.copy()) for ob in shop.faces[count_fixed:]]
    pivot = Matrix.Translation((0, 0, ch1.CRANK_Z / 1000))
    count_permanent = len(shop.faces)

    with TemporaryDirectory(dir=cache) as temporary:
        for frame in range(FRAME_COUNT):
            turn = -math.tau * frame / FRAME_COUNT
            spin = pivot @ Matrix.Rotation(turn, 4, 'X') @ pivot.inverted()
            for ob, rest in crank:
                ob.matrix_world = spin @ rest
            shop.items["Four piston assemblies"] = [
                part for x in ch1.CYLINDERS for part in ch1.piston_and_rod(x, turn)
            ]
            shop.place("Four piston assemblies", Matrix.Identity(4))
            bpy.context.view_layer.update()
            scene.render.filepath = str(Path(temporary) / f"frame-{frame:02}.png")
            bpy.ops.render.render(write_still=True)
            for ob in shop.faces[count_permanent:]:
                bpy.data.objects.remove(ob, do_unlink=True)
            del shop.faces[count_permanent:]
        subprocess.run(["uv", "run", "--with", "pillow", "python", str(Path(__file__).with_name("encode_motion.py")),
                        temporary, str(output), str(FRAME_COUNT), str(TURN_MS),
                        str(scene.render.resolution_x), str(scene.render.resolution_y)],
                       check=True)
    camera = scene.camera
    data = camera.data
    bpy.data.objects.remove(camera, do_unlink=True)
    bpy.data.cameras.remove(data)
