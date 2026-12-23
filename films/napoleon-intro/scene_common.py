# Napoleon intro: shared layout for grey box and final. Units: metres. 120 frames at 30 fps.
import bpy, os, math
from mathutils import Vector
import studio as st
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = os.environ.get('MODELS', os.path.join(HERE, '..', 'models'))

def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type == 'MESH' for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi

def imp(name):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODELS, name, name + '.gltf'))
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(name + '_root', None); bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    bpy.context.view_layer.update()
    return root, new

def place(root, objs, xy, z, rot=(0, 0, 0), scale=1.0):
    root.rotation_euler = rot; root.scale = (scale,) * 3; bpy.context.view_layer.update()
    lo, hi = bbox(objs)
    root.location = (xy[0] - (lo.x + hi.x) / 2, xy[1] - (lo.y + hi.y) / 2, z - lo.z)
    bpy.context.view_layer.update()
    return bbox(objs)

def build(grey=True):
    st.reset()
    table, tobj = imp('WoodenTable_01'); lo, hi = place(table, tobj, (0, 0.1), 0, scale=1.7)
    T = hi.z
    print('table', tuple(round(v, 3) for v in (hi - lo)), 'top', round(T, 3))
    lamp, lobj = imp('vintage_oil_lamp'); llo, lhi = place(lamp, lobj, (-0.36, 0.20), T)
    print('lamp', tuple(round(v, 3) for v in (lhi - llo)))
    mag, mobj = imp('magnifying_glass_01')
    lo0, hi0 = bbox(mobj); d = hi0 - lo0; print('magnifier raw', tuple(round(v, 3) for v in d))
    rot = (0, 0, 0)
    if d.z > d.x and d.z > d.y: rot = (math.radians(90), 0, 0)      # standing up: lay it down
    mlo, mhi = place(mag, mobj, (0.105, -0.045), T + 0.004, rot=(rot[0], 0, math.radians(-133) if rot[0] else math.radians(-43)))
    print('magnifier placed', tuple(round(v, 3) for v in (mhi - mlo)))
    parts = {'T': T, 'lamp': lobj, 'mag': mobj, 'table': tobj}
    g = st.material('grey', (0.5, 0.5, 0.5, 1), roughness=0.6) if grey else None
    parts['paper'] = st.box('paper', (0.0, 0.0, T + 0.001), (0.24, 0.24, 0.002), g, rot=(0, 0, math.radians(8)))
    # hair lock: loop on the left, ribbon in the middle, loose strands fanning to the right (stand-in tubes in the grey box)
    hair = []
    for i in range(9):
        a = (i - 4) * 0.012
        c = st.cylinder('strand%d' % i, (0.035, a * 0.9, T + 0.006), 0.0025, 0.13, g, rot=(0, math.radians(90), a * 2.2)); hair.append(c)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.028, minor_radius=0.006, location=(-0.085, 0.0, T + 0.008)); loop = bpy.context.object; loop.scale = (1.5, 0.75, 1)
    if g: st.assign(loop, g)
    hair.append(loop)
    parts['hair'] = hair
    parts['ribbon'] = st.box('ribbon', (-0.035, 0.0, T + 0.009), (0.012, 0.03, 0.012), g)
    parts['vial'] = st.cylinder('vial', (-0.27, -0.06, T + 0.014), 0.014, 0.07, g, rot=(0, math.radians(90), math.radians(25)))
    parts['parch'] = st.box('parchment', (0.36, -0.12, T + 0.0015), (0.22, 0.3, 0.003), g, rot=(0, 0, math.radians(-18)))
    parts['seal'] = st.cylinder('seal', (0.335, -0.115, T + 0.006), 0.021, 0.006, g)
    if grey:
        for o in tobj + lobj + mobj:
            if o.type == 'MESH':
                o.data.materials.clear(); o.data.materials.append(g)
    # camera: slow push-in with a slight arc, looking down about 52 degrees
    tgt = bpy.data.objects.new('tgt', None); bpy.context.scene.collection.objects.link(tgt)
    cam = st.camera((0.02, -0.62, T + 0.80), (0, 0, T), 40)
    for c in list(cam.constraints): cam.constraints.remove(c)
    con = cam.constraints.new('TRACK_TO'); con.target = tgt; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    sc = bpy.context.scene; sc.frame_start = 1; sc.frame_end = 120
    st.key(cam, 'location', 1, (-0.03, -0.62, T + 0.80)); st.key(cam, 'location', 120, (0.045, -0.42, T + 0.55))
    st.key(tgt, 'location', 1, (0.0, -0.01, T)); st.key(tgt, 'location', 120, (0.045, -0.03, T + 0.005))
    parts['cam'] = cam; parts['tgt'] = tgt
    return parts
