# Minimal sample. The episode replaces this with its own scene; keep setup() and frame().
import bpy, math

def setup(w, h, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = samples
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.fps = 30
    wd = bpy.data.worlds.new("w"); s.world = wd
    wd.use_nodes = True
    wd.node_tree.nodes["Background"].inputs[0].default_value = (0.5, 0.6, 0.7, 1)
    bpy.ops.mesh.primitive_monkey_add()
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    s.collection.objects.link(cam); s.camera = cam
    cam.location = (0, -5, 0); cam.rotation_euler = (math.pi / 2, 0, 0)

def frame(f):
    bpy.context.scene.frame_set(f + 1)
    bpy.context.scene.camera.location.z = 0.03 * math.sin(f / 5)
