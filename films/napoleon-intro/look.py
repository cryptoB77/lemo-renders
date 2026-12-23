# Final look for the Napoleon intro: materials, hand-built props, lights, camera focus, render settings.
import bpy, bmesh, math, random, os
from mathutils import Vector, noise
import studio as st

def nodes(mat):
    mat.use_nodes = True
    return mat.node_tree.nodes, mat.node_tree.links

def pbsdf(name, color, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(name); n, l = nodes(m)
    b = n['Principled BSDF']; b.inputs['Base Color'].default_value = color
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m, n, l, b

def add_noise_bump(n, l, b, scale, strength, detail=8.0, rough_var=0.0, base_rough=0.5):
    tc = n.new('ShaderNodeTexCoord'); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = detail
    l.new(tc.outputs['Object'], nz.inputs['Vector'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength; bp.inputs['Distance'].default_value = 0.0005
    l.new(nz.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    if rough_var:
        mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = base_rough - rough_var; mr.inputs['To Max'].default_value = base_rough + rough_var
        l.new(nz.outputs['Fac'], mr.inputs['Value']); l.new(mr.outputs['Result'], b.inputs['Roughness'])
    return tc, nz

def paper_mat(name, c1, c2, stain_scale=9.0, half=(0.145, 0.145)):
    m, n, l, b = pbsdf(name, c1, 0.82)
    tc = n.new('ShaderNodeTexCoord')
    def noise(scale, detail=8.0, rough=0.6, stretch=None):
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = detail; nz.inputs['Roughness'].default_value = rough
        if stretch:
            mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; l.new(tc.outputs['Object'], mp.inputs['Vector']); l.new(mp.outputs['Vector'], nz.inputs['Vector'])
        else: l.new(tc.outputs['Object'], nz.inputs['Vector'])
        return nz
    big = noise(stain_scale, 10.0, 0.65); mid = noise(140.0, 6.0, 0.7); fib = noise(900.0, 4.0, 0.6, (1.0, 0.12, 1.0)); grainy = noise(2600.0, 2.0)
    ramp = n.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.30; ramp.color_ramp.elements[0].color = c2; ramp.color_ramp.elements[1].position = 0.70; ramp.color_ramp.elements[1].color = c1
    l.new(big.outputs['Fac'], ramp.inputs['Fac'])
    def mul(col, fac_node, lo, hi):
        mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = lo; mr.inputs['To Max'].default_value = hi; l.new(fac_node.outputs['Fac'], mr.inputs['Value'])
        mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0; l.new(col, mx.inputs['A']); l.new(mr.outputs['Result'], mx.inputs['B']); return mx.outputs['Result']
    col = mul(ramp.outputs['Color'], mid, 0.72, 1.12); col = mul(col, fib, 0.92, 1.05)
    blot = noise(26.0, 5.0, 0.55); br = n.new('ShaderNodeValToRGB'); br.color_ramp.elements[0].position = 0.60; br.color_ramp.elements[0].color = (1, 1, 1, 1); br.color_ramp.elements[1].position = 0.74; br.color_ramp.elements[1].color = (0.62, 0.50, 0.36, 1)
    l.new(blot.outputs['Fac'], br.inputs['Fac']); mb = n.new('ShaderNodeMix'); mb.data_type = 'RGBA'; mb.blend_type = 'MULTIPLY'; mb.inputs['Factor'].default_value = 1.0; l.new(col, mb.inputs['A']); l.new(br.outputs['Color'], mb.inputs['B']); col = mb.outputs['Result']
    sep = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sep.inputs['Vector'])
    def edge(sock, h):
        ab = n.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; l.new(sock, ab.inputs[0]); dv = n.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = h; l.new(ab.outputs[0], dv.inputs[0]); return dv
    mxe = n.new('ShaderNodeMath'); mxe.operation = 'MAXIMUM'; l.new(edge(sep.outputs['X'], half[0]).outputs[0], mxe.inputs[0]); l.new(edge(sep.outputs['Y'], half[1]).outputs[0], mxe.inputs[1])
    wob = n.new('ShaderNodeMath'); wob.operation = 'MULTIPLY_ADD'; wob.inputs[1].default_value = 0.10; l.new(mid.outputs['Fac'], wob.inputs[0]); l.new(mxe.outputs[0], wob.inputs[2])
    er = n.new('ShaderNodeValToRGB'); er.color_ramp.elements[0].position = 0.90; er.color_ramp.elements[0].color = (1, 1, 1, 1); er.color_ramp.elements[1].position = 1.06; er.color_ramp.elements[1].color = (0.50, 0.40, 0.27, 1)
    l.new(wob.outputs[0], er.inputs['Fac']); me_ = n.new('ShaderNodeMix'); me_.data_type = 'RGBA'; me_.blend_type = 'MULTIPLY'; me_.inputs['Factor'].default_value = 1.0; l.new(col, me_.inputs['A']); l.new(er.outputs['Color'], me_.inputs['B']); col = me_.outputs['Result']
    l.new(col, b.inputs['Base Color'])
    add = n.new('ShaderNodeMath'); add.operation = 'ADD'; l.new(fib.outputs['Fac'], add.inputs[0]); l.new(grainy.outputs['Fac'], add.inputs[1])
    add2 = n.new('ShaderNodeMath'); add2.operation = 'ADD'; l.new(add.outputs[0], add2.inputs[0]); l.new(mid.outputs['Fac'], add2.inputs[1])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.55; bp.inputs['Distance'].default_value = 0.0004; l.new(add2.outputs[0], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def sheet(name, size, loc, rotz, mat, seed, creases=True, curl=0.0012, cuts=220):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=cuts, y_subdivisions=cuts, size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = (size[0], size[1], 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    random.seed(seed); off = Vector((random.random() * 50, random.random() * 50, 0))
    hx, hy = size[0] / 2, size[1] / 2
    def ridge(p): return 1.0 - abs(noise.noise(p))
    for v in o.data.vertices:
        x, y = v.co.x, v.co.y
        P = Vector((x, y, 0))
        z = 0.0020 * noise.noise(P * 7 + off)
        z += 0.0016 * (ridge(P * 16 + off) - 0.7) + 0.0008 * (ridge(P * 38 + off * 2) - 0.7) + 0.00035 * noise.noise(P * 110 + off)   # crumple
        if creases:
            fx = x - 0.0075 * noise.noise(Vector((y * 7, 1.7, 0)) + off) - 0.012 * y      # folds wander and lean, never ruler-straight
            fy = y - 0.0080 * noise.noise(Vector((x * 6, 4.1, 0)) + off) + 0.016 * x
            z += 0.0030 * math.exp(-abs(fx) / 0.0045) * (0.75 + 0.25 * noise.noise(Vector((y * 30, 0, 0)))) - 0.0020 * math.exp(-abs(fy) / 0.005) + 0.0016 * math.exp(-abs(fy) / 0.02)
            z += 0.0011 * math.exp(-abs(x + y * 0.8 - 0.05) / 0.004)                       # one old diagonal crease
        e = max(abs(x) / hx, abs(y) / hy); c = (abs(x) / hx) * (abs(y) / hy)
        z += curl * (c ** 3) + 0.0006 * max(0, e - 0.9) / 0.1 * (0.5 + noise.noise(P * 25 + off))
        if False:
            k = 1 + 0.004 * noise.noise(P * 60 + off)
            v.co.x *= k; v.co.y *= k
        v.co.z = max(z, 0.0) + 0.0003
    o.rotation_euler = (0, 0, rotz)
    for p in o.data.polygons: p.use_smooth = True
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = 0.00025
    o.data.materials.append(mat)
    return o

def lathe(name, profile, seg=64, loc=(0, 0, 0), rot=(0, 0, 0), mat=None, smooth=True, wobble=0.0, seed=1):
    """profile: list of (radius, height); revolved round Z."""
    bm = bmesh.new(); rings = []
    random.seed(seed)
    for r, h in profile:
        ring = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            rr = r * (1 + wobble * noise.noise(Vector((math.cos(a) * 2.3, math.sin(a) * 2.3, h * 90 + seed)))) if r > 1e-6 else 0
            ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), h)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if mat: me.materials.append(mat)
    return o

def glass_mat(name, tint=(1, 1, 1, 1), rough=0.02, shadow=1.0):
    m = bpy.data.materials.new(name); n, l = nodes(m)
    for x in list(n): n.remove(x)
    out = n.new('ShaderNodeOutputMaterial'); g = n.new('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value = tint; g.inputs['Roughness'].default_value = rough; g.inputs['IOR'].default_value = 1.5
    t = n.new('ShaderNodeBsdfTransparent'); lp = n.new('ShaderNodeLightPath'); mx = n.new('ShaderNodeMixShader')
    sm = n.new('ShaderNodeMath'); sm.operation = 'MULTIPLY'; sm.inputs[1].default_value = shadow; l.new(lp.outputs['Is Shadow Ray'], sm.inputs[0]); l.new(sm.outputs[0], mx.inputs['Fac']); l.new(g.outputs['BSDF'], mx.inputs[1]); l.new(t.outputs['BSDF'], mx.inputs[2]); l.new(mx.outputs['Shader'], out.inputs['Surface'])
    return m

def strip(name, pts, widthvec, mat, thick=0.0003):
    """A ribbon strip along pts; widthvec is half the width as a vector."""
    bm = bmesh.new(); w = Vector(widthvec); prev = None
    for p in pts:
        p = Vector(p); a = bm.verts.new(p - w); b = bm.verts.new(p + w)
        if prev: bm.faces.new((prev[0], prev[1], b, a))
        prev = (a, b)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = thick
    sub = o.modifiers.new('sub', 'SUBSURF'); sub.levels = 2; sub.render_levels = 2
    me.materials.append(mat); return o

def hair_lock(T, knot=(-0.035, 0.0), seed=7):
    random.seed(seed)
    cu = bpy.data.curves.new('hair', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.00007; cu.bevel_resolution = 1; cu.use_fill_caps = False
    kx, ky = knot
    def add(points, mi):
        sp = cu.splines.new('POLY'); sp.points.add(len(points) - 1); sp.material_index = mi
        for p, q in zip(sp.points, points): p.co = (q[0], q[1], q[2], 1)
    # loose end: clumps that fan to the right
    clumps = [(random.gauss(0, 0.36), random.uniform(0.085, 0.14), random.uniform(-1, 1), random.uniform(0, 6.28), random.random()) for _ in range(26)]
    for i in range(3000):
        cu_, cL, cw, cph, clay = random.choice(clumps)
        u = max(-1.1, min(1.1, cu_ + random.gauss(0, 0.07))); lay = min(1, max(0, clay + random.gauss(0, 0.25)))
        L = cL + random.uniform(-0.02, 0.012) - 0.018 * abs(u); wav = cw + random.uniform(-0.4, 0.4); ph = cph + random.uniform(-0.5, 0.5)
        fly = random.random() < 0.06
        pts = []
        for k in range(16):
            t = k / 15.0
            x = kx + 0.004 + t * L
            spread = 0.007 + (0.027 + (0.03 if fly else 0)) * (t ** 0.75)
            y = ky + u * spread + 0.0042 * wav * math.sin(t * 5.4 + ph) * (0.25 + t) + 0.0012 * math.sin(t * 13 + ph * 2) * t - 0.014 * t * t
            hump = 0.0075 * math.exp(-((t - 0.12) / 0.2) ** 2) + 0.0026
            z = T + 0.0011 + lay * hump * (1 - 0.45 * abs(u)) + (0.005 * t * random.random() if fly else 0)
            pts.append((x, y, z))
        add(pts, random.randrange(4))
    # loop end: a teardrop of clumps to the left of the knot
    lcl = [(math.sqrt(random.random()), random.uniform(-1, 1), random.random()) for _ in range(18)]
    for i in range(2400):
        cuu, cj, clay = random.choice(lcl)
        uu = min(1, max(0.05, cuu + random.gauss(0, 0.06))); jit = cj + random.uniform(-0.3, 0.3); lay = min(1, max(0, clay + random.gauss(0, 0.2)))
        Lx = 0.038 + 0.030 * uu + 0.003 * jit; Wy = 0.003 + 0.0165 * uu; skew = 0.002 * jit
        pts = []
        for k in range(48):
            a = math.pi * 2 * k / 47.0
            r = math.sin(a / 2)
            x = kx - 0.004 - Lx * r
            y = ky + Wy * math.sin(a) * (0.5 + 0.5 * r) + skew * r + 0.0006 * math.sin(a * 3 + jit * 5)
            z = T + 0.0011 + lay * (0.006 * (0.45 + 0.55 * (1 - r))) + 0.0012 + 0.0025 * uu * r
            pts.append((x, y, z))
        add(pts, random.randrange(4))
    for i in range(170):
        Lx = random.uniform(0.045, 0.078); Wy = random.uniform(0.008, 0.026); sk = random.uniform(-0.004, 0.004); a0 = random.uniform(0.0, 4.2); span = random.uniform(1.2, 2.2); lift = random.uniform(0.001, 0.006)
        pts = []
        for k in range(20):
            a = a0 + span * k / 19.0; r = math.sin(a / 2)
            pts.append((kx - 0.004 - Lx * r, ky + Wy * math.sin(a) * (0.5 + 0.5 * r) + sk * r, T + 0.0012 + lift * math.sin(math.pi * k / 19.0)))
        add(pts, random.randrange(4))
    o = bpy.data.objects.new('hair', cu); bpy.context.scene.collection.objects.link(o)
    for ci, col in enumerate([(0.020, 0.008, 0.003), (0.013, 0.005, 0.002), (0.030, 0.012, 0.005), (0.009, 0.004, 0.002)]):
        m = bpy.data.materials.new('hair%d' % ci); n, l = nodes(m)
        for x in list(n): n.remove(x)
        out = n.new('ShaderNodeOutputMaterial'); h = n.new('ShaderNodeBsdfHairPrincipled')
        try: h.parametrization = 'COLOR'
        except Exception as e: print('HAIRPARAM fail', e)
        if ci == 0: print('HAIRPARAM', h.parametrization, [i.name for i in h.inputs][:6])
        h.inputs['Color'].default_value = col + (1,); h.inputs['Roughness'].default_value = 0.42; h.inputs['Radial Roughness'].default_value = 0.6
        l.new(h.outputs['BSDF'], out.inputs['Surface'])
        cu.materials.append(m)
    return o

def magnifier(parts):
    for o in parts['mag']:
        if o.type != 'MESH': continue
        me = o.data
        lens_i = [i for i, ms in enumerate(o.material_slots) if 'lens' in ms.material.name.lower()]
        axis = max(range(3), key=lambda a: max(v.co[a] for v in me.vertices) - min(v.co[a] for v in me.vertices))
        lz = [me.vertices[vi].co[axis] for p in me.polygons if p.material_index in lens_i for vi in p.vertices]
        allz = [v.co[axis] for v in me.vertices]
        c = (min(lz) + max(lz)) / 2; R = (max(lz) - min(lz)) / 2
        far = min(allz) if abs(min(allz) - c) > abs(max(allz) - c) else max(allz)   # the handle end
        sgn = 1.0 if far > c else -1.0
        print('MAGGEOM axis', axis, 'lens centre', round(c, 4), 'R', round(R, 4), 'handle end', round(far, 4))
        ext = [max(v.co[a] for v in me.vertices) - min(v.co[a] for v in me.vertices) for a in range(3)]
        thin = min((a for a in range(3) if a != axis), key=lambda a: ext[a]); other = 3 - axis - thin
        mid = [(max(v.co[a] for v in me.vertices) + min(v.co[a] for v in me.vertices)) / 2 for a in range(3)]
        lens_v = {vi for p in me.polygons if p.material_index in lens_i for vi in p.vertices}
        for v in me.vertices:
            dd = sgn * (v.co[axis] - c)
            if v.index in lens_v: v.co[thin] = mid[thin] + (v.co[thin] - mid[thin]) * 1.3
            elif dd < R * 1.13 + 0.004: v.co[thin] = mid[thin] + (v.co[thin] - mid[thin]) * 0.5
            else:
                v.co[thin] = mid[thin] + (v.co[thin] - mid[thin]) * 0.74; v.co[other] = mid[other] + (v.co[other] - mid[other]) * 0.74
        me.update(); bpy.context.view_layer.update()
        root = o
        while root.parent: root = root.parent
        lo = min((o.matrix_world @ v.co).z for v in me.vertices); root.location.z += parts['T'] + 0.0012 - lo; bpy.context.view_layer.update()
        print('MAGFIX thin axis', thin, 'dropped by', round(lo - parts['T'], 4))
        m = bpy.data.materials.new('mag_body'); n, l = nodes(m); b = n['Principled BSDF']
        tc = n.new('ShaderNodeTexCoord'); sep = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sep.inputs['Vector'])
        d = n.new('ShaderNodeMath'); d.operation = 'MULTIPLY_ADD'; d.inputs[1].default_value = sgn; d.inputs[2].default_value = -sgn * c   # distance from lens centre towards the handle
        l.new(sep.outputs[axis], d.inputs[0])
        gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = R * 1.13 + 0.034; l.new(d.outputs[0], gt.inputs[0])   # 1 = wooden handle
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 28; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = 0.7; l.new(tc.outputs['Object'], nz.inputs['Vector'])
        wv = n.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 55; wv.inputs['Distortion'].default_value = 9; wv.inputs['Detail'].default_value = 5; l.new(tc.outputs['Object'], wv.inputs['Vector'])
        wr = n.new('ShaderNodeValToRGB'); wr.color_ramp.elements[0].color = (0.035, 0.014, 0.006, 1); wr.color_ramp.elements[1].color = (0.105, 0.043, 0.016, 1); l.new(wv.outputs['Fac'], wr.inputs['Fac'])
        br = n.new('ShaderNodeValToRGB'); br.color_ramp.elements[0].color = (0.16, 0.09, 0.03, 1); br.color_ramp.elements[0].position = 0.30; br.color_ramp.elements[1].color = (0.66, 0.46, 0.18, 1); br.color_ramp.elements[1].position = 0.72; l.new(nz.outputs['Fac'], br.inputs['Fac'])
        mix = n.new('ShaderNodeMix'); mix.data_type = 'RGBA'; l.new(gt.outputs[0], mix.inputs['Factor']); l.new(br.outputs['Color'], mix.inputs['A']); l.new(wr.outputs['Color'], mix.inputs['B'])
        l.new(mix.outputs['Result'], b.inputs['Base Color'])
        inv = n.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; l.new(gt.outputs[0], inv.inputs[1]); l.new(inv.outputs[0], b.inputs['Metallic'])
        rr = n.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = 0.52; rr.inputs['To Max'].default_value = 0.24; l.new(nz.outputs['Fac'], rr.inputs['Value']); l.new(rr.outputs['Result'], b.inputs['Roughness'])
        # turned rings on the ferrule, scratches everywhere
        fr = n.new('ShaderNodeMath'); fr.operation = 'SINE'; frm = n.new('ShaderNodeMath'); frm.operation = 'MULTIPLY'; frm.inputs[1].default_value = 1250.0; l.new(d.outputs[0], frm.inputs[0]); l.new(frm.outputs[0], fr.inputs[0])
        fmask = n.new('ShaderNodeMath'); fmask.operation = 'GREATER_THAN'; fmask.inputs[1].default_value = R * 1.13 + 0.002; l.new(d.outputs[0], fmask.inputs[0])
        fm2 = n.new('ShaderNodeMath'); fm2.operation = 'MULTIPLY'; l.new(fr.outputs[0], fm2.inputs[0]); l.new(inv.outputs[0], fm2.inputs[1]); fm3 = n.new('ShaderNodeMath'); fm3.operation = 'MULTIPLY'; l.new(fm2.outputs[0], fm3.inputs[0]); l.new(fmask.outputs[0], fm3.inputs[1])
        scr = n.new('ShaderNodeTexNoise'); scr.inputs['Scale'].default_value = 900; mps = n.new('ShaderNodeMapping'); mps.inputs['Scale'].default_value = (1, 1, 0.02); l.new(tc.outputs['Object'], mps.inputs['Vector']); l.new(mps.outputs['Vector'], scr.inputs['Vector'])
        hsum = n.new('ShaderNodeMath'); hsum.operation = 'ADD'; l.new(nz.outputs['Fac'], hsum.inputs[0]); l.new(scr.outputs['Fac'], hsum.inputs[1])
        bp0 = n.new('ShaderNodeBump'); bp0.inputs['Strength'].default_value = 0.22; bp0.inputs['Distance'].default_value = 0.0004; l.new(hsum.outputs[0], bp0.inputs['Height'])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.9; bp.inputs['Distance'].default_value = 0.0006; l.new(fm3.outputs[0], bp.inputs['Height']); l.new(bp0.outputs['Normal'], bp.inputs['Normal']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
        g = glass_mat('lens_glass')
        for i, ms in enumerate(o.material_slots): ms.material = g if i in lens_i else m

def apply(parts):
    T = parts['T']; sc = bpy.context.scene
    for k in ('paper', 'ribbon', 'vial', 'parch', 'seal'):
        bpy.data.objects.remove(parts[k], do_unlink=True)
    for o in parts['hair']: bpy.data.objects.remove(o, do_unlink=True)
    # desk: darken the table's own wood towards walnut
    wd = os.path.join(os.environ.get('MODELS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models')), 'dark_wood')
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.1, T + 0.0002)); desk = bpy.context.object; desk.name = 'desk_top'; desk.scale = (3.2, 2.4, 1)
    dm = bpy.data.materials.new('desk_wood'); n, l = nodes(dm); b = n['Principled BSDF']
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / 1.15, 1 / 1.15, 1); mp.inputs['Rotation'].default_value = (0, 0, math.radians(3)); l.new(tc.outputs['Object'], mp.inputs['Vector'])
    def tex(fn, cs):
        t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(wd, fn)); t.image.colorspace_settings.name = cs; l.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    td = tex('dark_wood_diff_4k.jpg', 'sRGB'); tr = tex('dark_wood_rough_4k.jpg', 'Non-Color'); tn = tex('dark_wood_nor_gl_4k.jpg', 'Non-Color')
    hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value = 0.30; hs.inputs['Saturation'].default_value = 1.0; hs.inputs['Hue'].default_value = 0.505
    l.new(td.outputs['Color'], hs.inputs['Color']); l.new(hs.outputs['Color'], b.inputs['Base Color'])
    mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.26; mr.inputs['To Max'].default_value = 0.55; l.new(tr.outputs['Color'], mr.inputs['Value']); l.new(mr.outputs['Result'], b.inputs['Roughness'])
    nm = n.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 1.6; l.new(tn.outputs['Color'], nm.inputs['Color'])
    def dn(scale, stretch, rot):
        m2 = n.new('ShaderNodeMapping'); m2.inputs['Scale'].default_value = stretch; m2.inputs['Rotation'].default_value = (0, 0, rot); l.new(tc.outputs['Object'], m2.inputs['Vector'])
        z2 = n.new('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value = scale; z2.inputs['Detail'].default_value = 3; l.new(m2.outputs['Vector'], z2.inputs['Vector']); return z2
    pores = dn(1400, (0.06, 1, 1), 0.05); sc1 = dn(420, (1, 0.012, 1), 0.6); sc2 = dn(380, (1, 0.012, 1), -0.35)
    def thr(z2, lo):
        r2 = n.new('ShaderNodeMapRange'); r2.inputs['From Min'].default_value = lo; r2.inputs['From Max'].default_value = lo + 0.05; l.new(z2.outputs['Fac'], r2.inputs['Value']); return r2
    t1 = thr(sc1, 0.70); t2 = thr(sc2, 0.72); sa = n.new('ShaderNodeMath'); sa.operation = 'MAXIMUM'; l.new(t1.outputs['Result'], sa.inputs[0]); l.new(t2.outputs['Result'], sa.inputs[1])
    hsum = n.new('ShaderNodeMath'); hsum.operation = 'SUBTRACT'; l.new(pores.outputs['Fac'], hsum.inputs[0]); l.new(sa.outputs[0], hsum.inputs[1])
    db = n.new('ShaderNodeBump'); db.inputs['Strength'].default_value = 0.35; db.inputs['Distance'].default_value = 0.0003; l.new(hsum.outputs[0], db.inputs['Height']); l.new(nm.outputs['Normal'], db.inputs['Normal']); l.new(db.outputs['Normal'], b.inputs['Normal'])
    ra = n.new('ShaderNodeMath'); ra.operation = 'MULTIPLY_ADD'; ra.inputs[1].default_value = 0.25; l.new(sa.outputs[0], ra.inputs[0]); l.new(mr.outputs['Result'], ra.inputs[2]); l.new(ra.outputs[0], b.inputs['Roughness'])
    gc = n.new('ShaderNodeGamma'); gc.inputs['Gamma'].default_value = 1.2; l.new(hs.outputs['Color'], gc.inputs['Color']); l.new(gc.outputs['Color'], b.inputs['Base Color'])
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = 0.12; b.inputs['Coat Roughness'].default_value = 0.3
    desk.data.materials.append(dm); parts['desk'] = desk
    for o in parts['table']: o.hide_render = True
    for o in []:
        for ms in getattr(o, 'material_slots', []):
            n, l = ms.material.node_tree.nodes, ms.material.node_tree.links
            b = n.get('Principled BSDF')
            if not b or not b.inputs['Base Color'].links: continue
            src = b.inputs['Base Color'].links[0].from_socket
            hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value = 0.20; hs.inputs['Saturation'].default_value = 0.78
            l.new(src, hs.inputs['Color']); l.new(hs.outputs['Color'], b.inputs['Base Color'])
    magnifier(parts)
    cream = paper_mat('paper', (0.72, 0.66, 0.50, 1), (0.50, 0.42, 0.27, 1), 9.0, (0.145, 0.145))
    parts['paper'] = sheet('paper', (0.29, 0.29), (0, 0, T + 0.0004), math.radians(8), cream, 3)
    parch = paper_mat('parchment', (0.56, 0.50, 0.36, 1), (0.36, 0.30, 0.19, 1), 14.0, (0.12, 0.16))
    parts['parch'] = sheet('parchment', (0.24, 0.32), (0.375, -0.19, T + 0.0004), math.radians(-18), parch, 11, creases=False, curl=0.0015)
    parts['hair'] = [hair_lock(T)]
    # ribbon: band round the lock, two bow loops, two tails
    silk, n, l, b = pbsdf('silk', (0.74, 0.68, 0.52, 1), 0.45)
    if 'Sheen Weight' in b.inputs: b.inputs['Sheen Weight'].default_value = 0.15
    b.inputs['Roughness'].default_value = 0.26
    if 'Anisotropic' in b.inputs: b.inputs['Anisotropic'].default_value = 0.75
    if 'Subsurface Weight' in b.inputs: b.inputs['Subsurface Weight'].default_value = 0.12; b.inputs['Subsurface Radius'].default_value = (0.002, 0.0015, 0.001)
    if 'Sheen Weight' in b.inputs: b.inputs['Sheen Weight'].default_value = 0.45
    kx, ky = -0.035, 0.0
    band = [(kx, ky + 0.0085 * math.cos(a), T + 0.0012 + 0.0045 * (1 + math.sin(a))) for a in [i * 2 * math.pi / 20 for i in range(21)]]
    rib = [strip('rib_band', band, (0.003, 0, 0), silk)]
    def ribbon3(name, centres, widths, cup):
        bm = bmesh.new(); prev = None
        for (c, w), hw in zip(centres, widths):
            row = [bm.verts.new(c - w * hw - Vector((0, 0, cup))), bm.verts.new(c + Vector((0, 0, cup * 0.6))), bm.verts.new(c + w * hw - Vector((0, 0, cup)))]
            if prev:
                bm.faces.new((prev[0], prev[1], row[1], row[0])); bm.faces.new((prev[1], prev[2], row[2], row[1]))
            prev = row
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
        for p in me.polygons: p.use_smooth = True
        o.modifiers.new('s', 'SOLIDIFY').thickness = 0.00012; sub = o.modifiers.new('sub', 'SUBSURF'); sub.levels = 3; sub.render_levels = 3
        tx = bpy.data.textures.new(name + '_wr', 'CLOUDS'); tx.noise_scale = 0.016; dp = o.modifiers.new('wr', 'DISPLACE'); dp.texture = tx; dp.strength = 0.0005; dp.mid_level = 0.5; dp.texture_coords = 'GLOBAL'
        me.materials.append(silk); return o
    for ang, L, tw in ((128, 0.036, 0.9), (218, 0.031, -0.8)):
        d = Vector((math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0)); w0 = Vector((-d.y, d.x, 0)); cs = []; ws = []
        for i in range(25):
            a = 2 * math.pi * i / 24; along = L / 2 * (1 - math.cos(a)); r = math.sin(a / 2)
            z = T + 0.0098 + 0.0062 * math.sin(a) * (0.5 + 0.5 * r) - 0.0052 * (along / L) ** 1.5
            w = (w0 + Vector((0, 0, tw * math.cos(a) * 0.5))).normalized()
            cs.append((Vector((kx, ky, 0)) + d * along + Vector((0, 0, z)) + w0 * (0.0022 * math.sin(a)), w)); ws.append(0.0062 * (0.22 + 0.78 * r ** 0.8))
        rib.append(ribbon3('rib_loop%d' % ang, cs, ws, 0.0009))
    for ang, L, bend in ((258, 0.066, 0.012), (300, 0.050, -0.009)):
        d = Vector((math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0)); w0 = Vector((-d.y, d.x, 0)); cs = []; ws = []
        for i in range(19):
            t = i / 18; c = Vector((kx, ky, 0)) + d * (L * t) + w0 * (bend * math.sin(t * 2.6))
            c.z = T + 0.0016 + 0.0085 * (1 - t) ** 2.4 + 0.0016 * abs(math.sin(t * 6.5 + ang))
            w = (w0 + d * (0.55 if i == 18 else 0) + Vector((0, 0, 0.25 * math.sin(t * 6.5 + ang)))).normalized()
            cs.append((c, w)); ws.append(0.0040 * (0.6 + 0.4 * min(1, t * 4)))
        rib.append(ribbon3('rib_tail%d' % ang, cs, ws, 0.0005))
    wrap = [(Vector((kx + 0.0005 + 0.0034 * math.cos(a), ky - 0.001, T + 0.0102 + 0.0026 * math.sin(a))), Vector((0.15, 1, 0)).normalized()) for a in [i * 2 * math.pi / 16 for i in range(17)]]
    rib.append(ribbon3('rib_knot', wrap, [0.0030] * 17, 0.0002))
    parts['ribbon'] = rib
    # vial with cork, lying on its side
    g = glass_mat('vial_glass', rough=0.0, shadow=0.7)
    prof = [(0.0001, 0.0), (0.0125, 0.0), (0.014, 0.0015), (0.014, 0.05), (0.0125, 0.055), (0.0088, 0.058), (0.0088, 0.066), (0.0098, 0.0675), (0.0098, 0.07),
            (0.0078, 0.07), (0.0078, 0.058), (0.0125, 0.0535), (0.0128, 0.003), (0.0115, 0.0018), (0.0001, 0.0018)]
    rz = math.radians(22)
    vloc = (-0.285, -0.10, T + 0.0212)
    vial = lathe('vial', prof, loc=vloc, rot=(0, math.radians(90), rz), mat=g); vial.scale = (1.5,) * 3
    corkm, n, l, b = pbsdf('cork', (0.42, 0.27, 0.13, 1), 0.9); add_noise_bump(n, l, b, 500.0, 0.6)
    ax = Vector((math.cos(rz), math.sin(rz), 0))
    cork = lathe('cork', [(0.0001, 0.060), (0.0077, 0.060), (0.0081, 0.076), (0.0001, 0.076)], seg=40, loc=vloc, rot=(0, math.radians(90), rz), mat=corkm, wobble=0.03); cork.scale = (1.5,) * 3
    parts['vial'] = [vial, cork]
    # wax seal on the parchment
    wax, n, l, b = pbsdf('wax', (0.11, 0.008, 0.006, 1), 0.24)
    if 'Subsurface Weight' in b.inputs: b.inputs['Subsurface Weight'].default_value = 0.25; b.inputs['Subsurface Radius'].default_value = (0.004, 0.001, 0.001)
    wtc = n.new('ShaderNodeTexCoord'); vor = n.new('ShaderNodeTexVoronoi'); vor.feature = 'DISTANCE_TO_EDGE'; vor.inputs['Scale'].default_value = 60; l.new(wtc.outputs['Object'], vor.inputs['Vector'])
    wn = n.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value = 240; l.new(wtc.outputs['Object'], wn.inputs['Vector'])
    vr = n.new('ShaderNodeMapRange'); vr.inputs['From Max'].default_value = 0.12; l.new(vor.outputs['Distance'], vr.inputs['Value'])
    wa = n.new('ShaderNodeMath'); wa.operation = 'MULTIPLY_ADD'; wa.inputs[1].default_value = 0.25; l.new(wn.outputs['Fac'], wa.inputs[0]); l.new(vr.outputs['Result'], wa.inputs[2])
    wb = n.new('ShaderNodeBump'); wb.inputs['Strength'].default_value = 0.22; wb.inputs['Distance'].default_value = 0.0009; l.new(wa.outputs[0], wb.inputs['Height']); l.new(wb.outputs['Normal'], b.inputs['Normal'])
    sp = [(0.0001, 0.0), (0.0235, 0.0), (0.0248, 0.0022), (0.0225, 0.0056), (0.0180, 0.0064), (0.0168, 0.0036), (0.0150, 0.0034), (0.0001, 0.0034)]
    parts['seal'] = lathe('seal', [(r * 1.12, h * 1.1) for r, h in sp], seg=96, loc=(-0.070, -0.098, T + 0.0060), mat=wax, wobble=0.09, seed=5)
    # dust motes in the lamp light
    random.seed(21); dm = bpy.data.materials.new('dust'); n, l = nodes(dm); b = n['Principled BSDF']; b.inputs['Base Color'].default_value = (1, 0.9, 0.75, 1)
    if 'Emission Color' in b.inputs: b.inputs['Emission Color'].default_value = (1, 0.75, 0.45, 1); b.inputs['Emission Strength'].default_value = 0.15
    dust = []
    for i in range(60):
        p = Vector((random.uniform(-0.42, 0.25), random.uniform(-0.30, 0.25), T + random.uniform(0.05, 0.42)))
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.choice((0.00012, 0.00018, 0.00025, 0.0004, 0.0007)), location=p); d = bpy.context.object; d.data.materials.append(dm)
        dv = Vector((random.uniform(-0.01, 0.01), random.uniform(-0.01, 0.01), random.uniform(-0.012, 0.004)))
        st.key(d, 'location', 1, tuple(p), 'LINEAR'); st.key(d, 'location', 120, tuple(p + dv), 'LINEAR'); dust.append(d)
    parts['dust'] = dust
    # lights: warm lamp key (pool of light from the top left), faint cool fill, dark navy world
    st.world((0.0035, 0.005, 0.011, 1), 1.0)
    bpy.ops.object.light_add(type='SPOT', location=(-0.34, 0.26, T + 0.62)); key = bpy.context.object; key.name = 'lamp_key'
    key.data.energy = 54; key.data.color = (1.0, 0.80, 0.58); key.data.spot_size = math.radians(58); key.data.spot_blend = 1.0; key.data.shadow_soft_size = 0.03
    st.aim(key, (0.0, -0.03, T))
    for o in parts['lamp']:
        try: o.visible_shadow = False
        except Exception: pass
    bpy.ops.object.light_add(type='POINT', location=(-0.37, 0.22, T + 0.30)); glow = bpy.context.object; glow.name = 'lamp_glow'; glow.data.energy = 5; glow.data.color = (1.0, 0.55, 0.25); glow.data.shadow_soft_size = 0.03
    fill = st.area_light((0.7, -0.8, T + 0.7), (0.05, 0, T), energy=0.7, size=1.2, color=(0.45, 0.6, 1.0)); 
    parts['lights'] = [key, glow, fill]
    import scene_common as _sc
    lroot = parts['lamp'][0]
    while lroot.parent: lroot = lroot.parent
    lroot.location = (0, 0, 0); bpy.context.view_layer.update(); _sc.place(lroot, parts['lamp'], (-0.275, 0.165), T, scale=0.46)
    bm_, bn, bl, bb = pbsdf('lamp_brass', (0.6, 0.42, 0.16, 1), 0.35, 1.0)
    btc = bn.new('ShaderNodeTexCoord'); bz = bn.new('ShaderNodeTexNoise'); bz.inputs['Scale'].default_value = 9; bz.inputs['Detail'].default_value = 10; bz.inputs['Roughness'].default_value = 0.7; bl.new(btc.outputs['Object'], bz.inputs['Vector'])
    brr = bn.new('ShaderNodeValToRGB'); brr.color_ramp.elements[0].position = 0.32; brr.color_ramp.elements[0].color = (0.13, 0.075, 0.025, 1); brr.color_ramp.elements[1].position = 0.70; brr.color_ramp.elements[1].color = (0.70, 0.50, 0.20, 1)
    bl.new(bz.outputs['Fac'], brr.inputs['Fac']); bl.new(brr.outputs['Color'], bb.inputs['Base Color'])
    bmr = bn.new('ShaderNodeMapRange'); bmr.inputs['To Min'].default_value = 0.5; bmr.inputs['To Max'].default_value = 0.2; bl.new(bz.outputs['Fac'], bmr.inputs['Value']); bl.new(bmr.outputs['Result'], bb.inputs['Roughness'])
    for o in parts['lamp']:
        for ms in getattr(o, 'material_slots', []):
            nm_ = ms.material.name.lower()
            if 'glass' in nm_ or 'flame' in nm_: continue
            ln, ll = ms.material.node_tree.nodes, ms.material.node_tree.links; pb = ln.get('Principled BSDF')
            src = pb.inputs['Base Color'].links[0].from_socket if pb and pb.inputs['Base Color'].links else None
            if not src: ms.material = bm_; continue
            bw = ln.new('ShaderNodeRGBToBW'); ll.new(src, bw.inputs['Color']); cr = ln.new('ShaderNodeValToRGB')
            cr.color_ramp.elements[0].position = 0.15; cr.color_ramp.elements[0].color = (0.10, 0.06, 0.02, 1); cr.color_ramp.elements[1].position = 0.85; cr.color_ramp.elements[1].color = (0.62, 0.45, 0.19, 1)
            ll.new(bw.outputs['Val'], cr.inputs['Fac']); ll.new(cr.outputs['Color'], pb.inputs['Base Color'])
            for lk in list(pb.inputs['Metallic'].links): ll.remove(lk)
            pb.inputs['Metallic'].default_value = 1.0
            for lk in list(pb.inputs['Roughness'].links): ll.remove(lk)
            pb.inputs['Roughness'].default_value = 0.42
    bpy.ops.object.light_add(type='POINT', location=(-0.275, 0.165, T + 0.215)); fl = bpy.context.object; fl.name = 'flame'; fl.data.energy = 8; fl.data.color = (1.0, 0.70, 0.42); fl.data.shadow_soft_size = 0.014
    key.data.energy = 30; glow.location = (-0.22, 0.08, T + 0.16); glow.data.energy = 0.6; glow.visible_glossy = False; key.visible_glossy = False; parts['lights'].append(fl)
    # thin haze so the lamp light has air to sit in
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, T + 0.5)); hz = bpy.context.object; hz.name = 'haze'; hz.scale = (2.4, 2.4, 1.0)
    hm = bpy.data.materials.new('haze'); hn, hl = nodes(hm)
    for x in list(hn): hn.remove(x)
    ho = hn.new('ShaderNodeOutputMaterial'); hv = hn.new('ShaderNodeVolumePrincipled'); hv.inputs['Density'].default_value = float(os.environ.get('HAZE', '0.02')); hv.inputs['Anisotropy'].default_value = 0.45; hv.inputs['Color'].default_value = (1, 0.93, 0.85, 1)
    hl.new(hv.outputs['Volume'], ho.inputs['Volume']); hz.data.materials.append(hm); hz.visible_shadow = False; parts['haze'] = hz
    for ob, prop in ((parts['cam'], (0.01, -0.47, T + 0.655)), (parts['tgt'], (0.01, -0.03, T + 0.004))):
        st.key(ob, 'location', 120, prop)
    # camera: shallow depth of field on the lock
    cam = parts['cam']; f = bpy.data.objects.new('focus', None); sc.collection.objects.link(f); f.location = (0.02, 0.0, T + 0.006)
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = f; cam.data.dof.aperture_fstop = 4.0
    return parts

def render_settings(w, h, samples):
    st.engine('CYCLES', w, h, samples, 30)
    sc = bpy.context.scene; c = sc.cycles
    c.device = 'CPU'; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.02; c.use_denoising = True
    try: c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'
    except Exception as e: print('denoise opts', e)
    c.volume_bounces = 0; c.volume_step_rate = 4.0
    c.max_bounces = 8; c.transmission_bounces = 10; c.transparent_max_bounces = 12; c.glossy_bounces = 4; c.diffuse_bounces = 3
    c.sample_clamp_indirect = 4.0; c.caustics_reflective = False; c.caustics_refractive = False
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = 'AgX - Medium High Contrast'
    except Exception as e: print('look not set', e)
    sc.render.image_settings.file_format = 'PNG'
