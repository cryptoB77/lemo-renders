"""Small helper for headless Blender (bpy) scenes. Import it from your own script:
    import sys; sys.path.insert(0, "<skill>/scripts"); import studio as st
Original code (not from upstream). Units are metres. Colours are linear RGBA tuples.
"""
import bpy, math, mathutils

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene

def material(name, color, metallic=0.0, roughness=0.5, emission=None, strength=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    def put(*keys, v):
        for k in keys:
            s = b.inputs.get(k)
            if s is not None: s.default_value = v; return
    put("Base Color", v=color); put("Metallic", v=metallic); put("Roughness", v=roughness)
    if emission: put("Emission Color", "Emission", v=emission); put("Emission Strength", v=strength)
    return m

def assign(obj, mat):
    obj.data.materials.clear(); obj.data.materials.append(mat)

def world(top=(0.02, 0.03, 0.07, 1), strength=1.0):
    w = bpy.data.worlds.new("W"); w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = top; bg.inputs["Strength"].default_value = strength
    bpy.context.scene.world = w

def area_light(loc, target=(0, 0, 0), energy=1500, size=3, color=(1, 1, 1)):
    d = bpy.data.lights.new("L", "AREA"); d.energy = energy; d.size = size; d.color = color
    o = bpy.data.objects.new("L", d); bpy.context.scene.collection.objects.link(o)
    o.location = loc; aim(o, target); return o

def aim(obj, target):
    d = mathutils.Vector(target) - mathutils.Vector(obj.location)
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

def camera(loc, target=(0, 0, 0), lens=50):
    c = bpy.data.cameras.new("C"); c.lens = lens
    o = bpy.data.objects.new("C", c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; aim(o, target); bpy.context.scene.camera = o; return o

def floor(size=30, color=(0.05, 0.06, 0.1, 1), roughness=0.35):
    bpy.ops.mesh.primitive_plane_add(size=size); o = bpy.context.object
    assign(o, material("Floor", color, roughness=roughness)); return o

def engine(name="EEVEE", w=1920, h=1080, samples=64, fps=30):
    """name: EEVEE (fast, raster) or CYCLES (path tracing, CPU here: slow). Handles the 4.2-4.x EEVEE rename."""
    s = bpy.context.scene
    ids = [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    if name.upper() == "CYCLES":
        s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = samples
        try: s.cycles.use_denoising = True
        except Exception: pass
    else:
        s.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in ids else "BLENDER_EEVEE"
        try: s.eevee.taa_render_samples = samples
        except Exception: pass
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    s.render.fps = fps
    return s.render.engine

def spin(obj, frames=120, turns=1.0):
    """Turntable on Z with linear interpolation, loops cleanly."""
    s = bpy.context.scene; s.frame_start, s.frame_end = 1, frames
    obj.rotation_euler = (0, 0, 0); obj.keyframe_insert("rotation_euler", frame=1)
    obj.rotation_euler = (0, 0, turns * 2 * math.pi); obj.keyframe_insert("rotation_euler", frame=frames + 1)
    act = obj.animation_data.action
    try:
        from bpy_extras import anim_utils
        cb = anim_utils.action_get_channelbag_for_slot(act, obj.animation_data.action_slot)
        fcs = cb.fcurves
    except Exception:
        fcs = act.fcurves
    for fc in fcs:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"

def still(path):
    s = bpy.context.scene; s.render.image_settings.file_format = "PNG"; s.render.filepath = path
    bpy.ops.render.render(write_still=True)

def frames(dir_, start=None, end=None):
    """Render a PNG sequence (resumable: skip files that exist). Join later with ffmpeg."""
    import os; s = bpy.context.scene; os.makedirs(dir_, exist_ok=True)
    s.render.image_settings.file_format = "PNG"
    for f in range(start or s.frame_start, (end or s.frame_end) + 1):
        p = os.path.join(dir_, "f%05d.png" % f)
        if os.path.exists(p): continue
        tmp = os.path.join(dir_, "f%05d_tmp" % f)   # Blender appends ".png" itself (fixed 2026-12-11)
        s.frame_set(f); s.render.filepath = tmp
        bpy.ops.render.render(write_still=True); os.replace(tmp + ".png", p)


# ---- helpers added 2026-12-16 after the blind grey-box test (box, cylinder, text, keys, in-frame check, top-down camera) ----
def box(name, loc, size, mat=None, rot=(0, 0, 0)):
    """Unit cube scaled to size (x, y, z metres)."""
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name
    o.scale = size; o.location = loc; o.rotation_euler = rot
    if mat is not None: assign(o, mat)
    return o

def cylinder(name, loc, radius, depth, mat=None, rot=(0, 0, 0), verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, vertices=verts); o = bpy.context.object; o.name = name
    o.location = loc; o.rotation_euler = rot
    if mat is not None: assign(o, mat)
    return o

def text(name, body, loc, size=0.3, mat=None, align="CENTER"):
    """Text facing a front camera (looking along +Y). Text objects lie flat by default, so it is rotated 90 deg about X.
    Only the regular built-in font exists headless: judge bold and handwriting at the hero still, not in the grey box.
    Keep text above the floor (stand it on a plinth), or it renders under it."""
    c = bpy.data.curves.new(name, "FONT"); c.body = body; c.size = size; c.align_x = align
    o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (math.radians(90), 0, 0)
    if mat is not None: o.data.materials.append(mat)
    return o

def key(obj, prop, frame, value, ease="BEZIER"):
    """Set a value and keyframe it. ease: BEZIER (smooth), LINEAR or CONSTANT."""
    setattr(obj, prop, value); obj.keyframe_insert(prop, frame=frame)
    act = obj.animation_data.action
    try:
        from bpy_extras import anim_utils
        fcs = anim_utils.action_get_channelbag_for_slot(act, obj.animation_data.action_slot).fcurves
    except Exception:
        fcs = act.fcurves
    for fc in fcs:
        if fc.data_path == prop:
            for k in fc.keyframe_points:
                if int(k.co[0]) == frame: k.interpolation = ease

def topdown_camera(loc, lens=50):
    """Camera looking straight down. Do NOT use a TRACK_TO constraint for this: it rolls the frame."""
    c = bpy.data.cameras.new("C"); c.lens = lens
    o = bpy.data.objects.new("C", c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, 0); bpy.context.scene.camera = o
    return o

def in_frame(objs, frames=None, margin=0.02):
    """Returns [(object, frame, reason)] for every object that leaves the camera frame (or sits behind it) at the given frames.
    Uses the EVALUATED object (so animation, parents and constraints count), not the raw bound box. Empty list = all inside."""
    from bpy_extras.object_utils import world_to_camera_view
    s = bpy.context.scene; cam = s.camera; bad = []
    cur = s.frame_current
    for f in (frames or [s.frame_start, (s.frame_start + s.frame_end) // 2, s.frame_end]):
        s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for o in objs:
            e = o.evaluated_get(dg)
            for corner in e.bound_box:
                p = world_to_camera_view(s, cam, e.matrix_world @ mathutils.Vector(corner))
                if p.z <= 0: bad.append((o.name, f, "behind camera")); break
                if p.x < -margin or p.x > 1 + margin or p.y < -margin or p.y > 1 + margin: bad.append((o.name, f, "outside frame")); break
    s.frame_set(cur)
    return bad
