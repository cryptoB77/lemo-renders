# S2: Prompt 1 on the headless default scene. Lists the scene, adds one mossy rock in soft morning light.
import bpy, math, random, sys, os
import numpy as np
from mathutils import Vector, noise
OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings()          # the scene Blender opens with
s = bpy.context.scene
with open(os.path.join(OUT, "scene-list.txt"), "w") as fh:
    fh.write("Before adding anything:\n")
    for o in s.objects:
        fh.write("- %s (%s) at (%.2f, %.2f, %.2f)\n" % (o.name, o.type, *o.location))
random.seed(4); C = Vector((40, 0, 0))      # away from the default cube, which stays untouched

def mat(name, build):
    m = bpy.data.materials.new(name); m.use_nodes = True
    build(m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes["Principled BSDF"]); return m

def stone(n, l, b):
    t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 5; t.inputs["Detail"].default_value = 12
    r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    e[0].position, e[0].color = .35, (.035, .032, .028, 1); e[1].position, e[1].color = .7, (.23, .21, .18, 1)
    c = n.new("ShaderNodeTexCoord"); l.new(c.outputs["Object"], t.inputs["Vector"])
    l.new(t.outputs["Fac"], r.inputs["Fac"]); l.new(r.outputs["Color"], b.inputs["Base Color"])
    t2 = n.new("ShaderNodeTexNoise"); t2.inputs["Scale"].default_value = 38; t2.inputs["Detail"].default_value = 10
    l.new(c.outputs["Object"], t2.inputs["Vector"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5; bp.inputs["Distance"].default_value = .03
    l.new(t2.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = .85

def moss(n, l, b):
    a = n.new("ShaderNodeObjectInfo"); r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    e[0].color = (.045, .085, .012, 1); e[1].color = (.21, .26, .035, 1)
    l.new(a.outputs["Random"], r.inputs["Fac"]); l.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .7; b.inputs["Transmission Weight"].default_value = 0

def soil(n, l, b):
    t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 9; t.inputs["Detail"].default_value = 12
    r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    e[0].color = (.012, .008, .005, 1); e[1].color = (.09, .06, .035, 1)
    l.new(t.outputs["Fac"], r.inputs["Fac"]); l.new(r.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 1

def add(o, m):
    s.collection.objects.link(o); o.data.materials.append(m); return o

import bmesh
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=7, radius=1)
for v in bm.verts:
    p = v.co.copy(); d = noise.fractal(p * .9 + Vector((3, 1, 7)), 1, 2, 3) * .32
    q = p * (1 + d); q.x *= 1.35; q.z *= .82                     # facets: cut with a few planes
    for nrm, k in (((.7, -.6, .4), .92), ((-.8, -.3, .5), .95), ((.1, -.9, .1), .8), ((.1, .2, 1), .68)):
        nn = Vector(nrm).normalized(); h = q.dot(nn) - k
        if h > 0: q -= nn * h * .85
    v.co = q + p * (noise.fractal(p * 5, 1, 2, 5) * .035 + noise.fractal(p * 16, 1, 2, 4) * .010)
me = bpy.data.meshes.new("Mossy rock"); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True
rock = add(bpy.data.objects.new("Mossy rock", me), mat("stone", stone)); rock.location = C + Vector((0, 0, .32))

def tuft(k):                                                      # one small moss star: thin bent blades
    vs, fs = [], []
    for i in range(26):
        a, t = random.uniform(0, 6.283), random.uniform(.05, 1.15); L = random.uniform(.6, 1.2)
        d = Vector((math.cos(a) * math.sin(t), math.sin(a) * math.sin(t), math.cos(t))); w = Vector((-math.sin(a), math.cos(a), 0)) * .055
        m_ = d * L * .55 + Vector((0, 0, .06)); b = len(vs)
        vs += [w, -w, m_ - w, m_ + w, d * L]; fs += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
    m = bpy.data.meshes.new("tuft%d" % k); m.from_pydata(vs, [], fs); m.materials.append(M); return m
M = mat("moss", moss); tufts = [tuft(k) for k in range(8)]
me.calc_loop_triangles(); tri = me.loop_triangles; area = np.array([t.area for t in tri]); area /= area.sum()
rng = np.random.default_rng(2); n = 0
for i in rng.choice(len(tri), 60000, p=area):
    t = tri[i]; c = sum((me.vertices[j].co for j in t.vertices), Vector()) / 3
    cover = t.normal.z * .9 + noise.fractal(c * 1.7, 1, 2, 4) * .75 - .42
    if cover < random.random() * .35: continue
    o = bpy.data.objects.new("moss", tufts[n % 8]); s.collection.objects.link(o); n += 1
    o.location = rock.location + c; q = t.normal.to_track_quat("Z", "Y"); q.rotate(Vector((0, 0, 1)).rotation_difference(Vector((0, 0, 1))))
    o.rotation_euler = q.to_euler(); o.rotation_euler.rotate_axis("Z", random.uniform(0, 6.28)); o.scale = [random.uniform(.018, .042)] * 3
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=300, y_segments=300, size=9)
for v in bm.verts: v.co.z = noise.fractal(v.co * .6, 1, 2, 4) * .13 + noise.fractal(v.co * 6, 1, 2, 4) * .025
g = bpy.data.meshes.new("Soil"); bm.to_mesh(g); bm.free(); [setattr(p, "use_smooth", True) for p in g.polygons]; add(bpy.data.objects.new("Soil", g), mat("soil", soil)).location = C
sun = bpy.data.lights.new("Morning sun", "SUN"); sun.energy = 6.5; sun.angle = math.radians(6); sun.color = (1, .77, .52)
so = bpy.data.objects.new("Morning sun", sun); s.collection.objects.link(so); so.rotation_euler = (math.radians(66), 0, math.radians(-52))
w = s.world.node_tree.nodes["Background"]; w.inputs[0].default_value = (.62, .62, .6, 1); w.inputs[1].default_value = .8
cam = bpy.data.objects.new("Rock camera", bpy.data.cameras.new("Rock camera")); s.collection.objects.link(cam)
cam.location = C + Vector((.5, -5.4, 1.35)); cam.data.lens = 50
cam.rotation_euler = (C + Vector((0, 0, .38)) - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 4.7; cam.data.dof.aperture_fstop = 1.2
s.camera = cam; s.render.engine = "CYCLES"; s.cycles.samples = 48; s.cycles.use_denoising = True
s.render.resolution_x, s.render.resolution_y = 960, 540; s.render.resolution_percentage = 100
s.view_settings.view_transform = "AgX"; s.render.filepath = os.path.join(OUT, "mossy-rock.png")
bpy.ops.render.render(write_still=True)
open(os.path.join(OUT, "scene-list.txt"), "a").write("\nAdded: Mossy rock (%d moss tufts), Soil under it, Morning sun, Rock camera. The original objects were not changed.\n" % n)
