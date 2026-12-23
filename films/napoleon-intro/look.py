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

def paper_mat(name, c1, c2, stain_scale=9.0):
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
    col = mul(ramp.outputs['Color'], mid, 0.72, 1.12); col = mul(col, fib, 0.80, 1.10)
    l.new(col, b.inputs['Base Color'])
    add = n.new('ShaderNodeMath'); add.operation = 'ADD'; l.new(fib.outputs['Fac'], add.inputs[0]); l.new(grainy.outputs['Fac'], add.inputs[1])
    add2 = n.new('ShaderNodeMath'); add2.operation = 'ADD'; l.new(add.outputs[0], add2.inputs[0]); l.new(mid.outputs['Fac'], add2.inputs[1])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.55; bp.inputs['Distance'].default_value = 0.0004; l.new(add2.outputs[0], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def sheet(name, size, loc, rotz, mat, seed, creases=True, curl=0.004, cuts=160):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=cuts, y_subdivisions=cuts, size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = (size[0], size[1], 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    random.seed(seed); off = Vector((random.random() * 50, random.random() * 50, 0))
    hx, hy = size[0] / 2, size[1] / 2
    for v in o.data.vertices:
        x, y = v.co.x, v.co.y
        z = 0.0025 * noise.noise(Vector((x * 7, y * 7, 0)) + off) + 0.0006 * noise.noise(Vector((x * 40, y * 40, 3)) + off)
        if creases:
            z += 0.0032 * math.exp(-abs(x) / 0.005) - 0.0022 * math.exp(-abs(y) / 0.005) + 0.0016 * math.exp(-abs(y) / 0.02)   # one ridge fold, one valley fold
        e = max(abs(x) / hx, abs(y) / hy); c = (abs(x) / hx) * (abs(y) / hy)
        z += curl * (c ** 3) * 2.2 + 0.0012 * max(0, e - 0.85) / 0.15
        # deckle: pull the outline in and out a little
        if e > 0.97:
            k = 1 + 0.005 * noise.noise(Vector((x * 60, y * 60, 9)) + off)
            v.co.x *= k; v.co.y *= k
        v.co.z = max(z, 0.0) + 0.0004
    o.rotation_euler = (0, 0, rotz)
    for p in o.data.polygons: p.use_smooth = True
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = 0.00035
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
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if mat: me.materials.append(mat)
    return o

def glass_mat(name, tint=(1, 1, 1, 1), rough=0.02):
    m = bpy.data.materials.new(name); n, l = nodes(m)
    for x in list(n): n.remove(x)
    out = n.new('ShaderNodeOutputMaterial'); g = n.new('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value = tint; g.inputs['Roughness'].default_value = rough; g.inputs['IOR'].default_value = 1.5
    t = n.new('ShaderNodeBsdfTransparent'); lp = n.new('ShaderNodeLightPath'); mx = n.new('ShaderNodeMixShader')
    l.new(lp.outputs['Is Shadow Ray'], mx.inputs['Fac']); l.new(g.outputs['BSDF'], mx.inputs[1]); l.new(t.outputs['BSDF'], mx.inputs[2]); l.new(mx.outputs['Shader'], out.inputs['Surface'])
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
        m = bpy.data.materials.new('mag_body'); n, l = nodes(m); b = n['Principled BSDF']
        tc = n.new('ShaderNodeTexCoord'); sep = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sep.inputs['Vector'])
        d = n.new('ShaderNodeMath'); d.operation = 'MULTIPLY_ADD'; d.inputs[1].default_value = sgn; d.inputs[2].default_value = -sgn * c   # distance from lens centre towards the handle
        l.new(sep.outputs[axis], d.inputs[0])
        gt = n.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = R * 1.13 + 0.034; l.new(d.outputs[0], gt.inputs[0])   # 1 = wooden handle
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 28; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = 0.7; l.new(tc.outputs['Object'], nz.inputs['Vector'])
        wv = n.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 30; wv.inputs['Distortion'].default_value = 6; wv.inputs['Detail'].default_value = 3; l.new(tc.outputs['Object'], wv.inputs['Vector'])
        wr = n.new('ShaderNodeValToRGB'); wr.color_ramp.elements[0].color = (0.012, 0.005, 0.002, 1); wr.color_ramp.elements[1].color = (0.05, 0.02, 0.008, 1); l.new(wv.outputs['Fac'], wr.inputs['Fac'])
        br = n.new('ShaderNodeValToRGB'); br.color_ramp.elements[0].color = (0.16, 0.09, 0.03, 1); br.color_ramp.elements[0].position = 0.30; br.color_ramp.elements[1].color = (0.66, 0.46, 0.18, 1); br.color_ramp.elements[1].position = 0.72; l.new(nz.outputs['Fac'], br.inputs['Fac'])
        mix = n.new('ShaderNodeMix'); mix.data_type = 'RGBA'; l.new(gt.outputs[0], mix.inputs['Factor']); l.new(br.outputs['Color'], mix.inputs['A']); l.new(wr.outputs['Color'], mix.inputs['B'])
        l.new(mix.outputs['Result'], b.inputs['Base Color'])
        inv = n.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; l.new(gt.outputs[0], inv.inputs[1]); l.new(inv.outputs[0], b.inputs['Metallic'])
        rr = n.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = 0.52; rr.inputs['To Max'].default_value = 0.24; l.new(nz.outputs['Fac'], rr.inputs['Value']); l.new(rr.outputs['Result'], b.inputs['Roughness'])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.15; bp.inputs['Distance'].default_value = 0.0004; l.new(nz.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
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
    hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value = 0.24; hs.inputs['Saturation'].default_value = 0.85; hs.inputs['Hue'].default_value = 0.505
    l.new(td.outputs['Color'], hs.inputs['Color']); l.new(hs.outputs['Color'], b.inputs['Base Color'])
    mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.30; mr.inputs['To Max'].default_value = 0.62; l.new(tr.outputs['Color'], mr.inputs['Value']); l.new(mr.outputs['Result'], b.inputs['Roughness'])
    nm = n.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 0.9; l.new(tn.outputs['Color'], nm.inputs['Color']); l.new(nm.outputs['Normal'], b.inputs['Normal'])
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
    cream = paper_mat('paper', (0.60, 0.48, 0.24, 1), (0.34, 0.24, 0.10, 1))
    parts['paper'] = sheet('paper', (0.29, 0.29), (0, 0, T + 0.0004), math.radians(8), cream, 3)
    parch = paper_mat('parchment', (0.42, 0.33, 0.20, 1), (0.22, 0.16, 0.08, 1), 14.0)
    parts['parch'] = sheet('parchment', (0.24, 0.32), (0.385, -0.13, T + 0.0004), math.radians(-18), parch, 11, creases=False, curl=0.003)
    parts['hair'] = [hair_lock(T)]
    # ribbon: band round the lock, two bow loops, two tails
    silk, n, l, b = pbsdf('silk', (0.46, 0.35, 0.17, 1), 0.45)
    if 'Sheen Weight' in b.inputs: b.inputs['Sheen Weight'].default_value = 0.15
    add_noise_bump(n, l, b, 1400.0, 0.12)
    b.inputs['Roughness'].default_value = 0.34
    if 'Anisotropic' in b.inputs: b.inputs['Anisotropic'].default_value = 0.5
    if 'Subsurface Weight' in b.inputs: b.inputs['Subsurface Weight'].default_value = 0.35; b.inputs['Subsurface Radius'].default_value = (0.002, 0.0015, 0.001)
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
        o.modifiers.new('s', 'SOLIDIFY').thickness = 0.00028; sub = o.modifiers.new('sub', 'SUBSURF'); sub.levels = 2; sub.render_levels = 2; me.materials.append(silk); return o
    for ang, L, tw in ((124, 0.031, 0.5), (222, 0.026, -0.4)):
        d = Vector((math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0)); w0 = Vector((-d.y, d.x, 0)); cs = []; ws = []
        for i in range(25):
            a = 2 * math.pi * i / 24; along = L / 2 * (1 - math.cos(a)); r = math.sin(a / 2)
            z = T + 0.0098 + 0.0050 * math.sin(a) * (0.5 + 0.5 * r) - 0.0030 * (along / L)
            w = (w0 + Vector((0, 0, tw * math.cos(a) * 0.5))).normalized()
            cs.append((Vector((kx, ky, 0)) + d * along + Vector((0, 0, z)) + w0 * (0.0022 * math.sin(a)), w)); ws.append(0.0072 * (0.25 + 0.75 * r ** 0.7))
        rib.append(ribbon3('rib_loop%d' % ang, cs, ws, 0.0009))
    for ang, L, bend in ((258, 0.066, 0.012), (300, 0.050, -0.009)):
        d = Vector((math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0)); w0 = Vector((-d.y, d.x, 0)); cs = []; ws = []
        for i in range(19):
            t = i / 18; c = Vector((kx, ky, 0)) + d * (L * t) + w0 * (bend * math.sin(t * 2.6))
            c.z = T + 0.0016 + 0.0085 * (1 - t) ** 2.4 + 0.0016 * abs(math.sin(t * 6.5 + ang))
            w = (w0 + d * (0.55 if i == 18 else 0) + Vector((0, 0, 0.25 * math.sin(t * 6.5 + ang)))).normalized()
            cs.append((c, w)); ws.append(0.0040 * (0.6 + 0.4 * min(1, t * 4)))
        rib.append(ribbon3('rib_tail%d' % ang, cs, ws, 0.0005))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(kx, ky - 0.0015, T + 0.0108)); kn = bpy.context.object; kn.scale = (0.0042, 0.0052, 0.0030); kn.rotation_euler = (0, 0, 0.5)
    bpy.ops.object.shade_smooth(); kn.data.materials.append(silk); rib.append(kn)
    parts['ribbon'] = rib
    # vial with cork, lying on its side
    g = glass_mat('vial_glass', rough=0.03)
    prof = [(0.0001, 0.0), (0.0125, 0.0), (0.014, 0.0015), (0.014, 0.05), (0.0125, 0.055), (0.0088, 0.058), (0.0088, 0.066), (0.0098, 0.0675), (0.0098, 0.07),
            (0.0078, 0.07), (0.0078, 0.058), (0.0125, 0.0535), (0.0128, 0.003), (0.0115, 0.0018), (0.0001, 0.0018)]
    rz = math.radians(22)
    vloc = (-0.30, -0.075, T + 0.0212)
    vial = lathe('vial', prof, loc=vloc, rot=(0, math.radians(90), rz), mat=g); vial.scale = (1.5,) * 3
    corkm, n, l, b = pbsdf('cork', (0.25, 0.15, 0.07, 1), 0.9); add_noise_bump(n, l, b, 500.0, 0.6)
    ax = Vector((math.cos(rz), math.sin(rz), 0))
    cork = lathe('cork', [(0.0001, 0.060), (0.0077, 0.060), (0.0081, 0.076), (0.0001, 0.076)], seg=40, loc=vloc, rot=(0, math.radians(90), rz), mat=corkm, wobble=0.03); cork.scale = (1.5,) * 3
    parts['vial'] = [vial, cork]
    # wax seal on the parchment
    wax, n, l, b = pbsdf('wax', (0.10, 0.008, 0.006, 1), 0.36)
    if 'Subsurface Weight' in b.inputs: b.inputs['Subsurface Weight'].default_value = 0.25; b.inputs['Subsurface Radius'].default_value = (0.004, 0.001, 0.001)
    add_noise_bump(n, l, b, 260.0, 0.25, rough_var=0.08, base_rough=0.33)
    sp = [(0.0001, 0.0), (0.0235, 0.0), (0.0245, 0.0022), (0.022, 0.0052), (0.0175, 0.0058), (0.0165, 0.0040), (0.0125, 0.0036), (0.0118, 0.0046), (0.006, 0.0048), (0.0001, 0.0044)]
    parts['seal'] = lathe('seal', [(r * 1.35, h * 1.2) for r, h in sp], seg=96, loc=(0.345, -0.125, T + 0.0045), mat=wax, wobble=0.09, seed=5)
    # dust motes in the lamp light
    random.seed(21); dm = bpy.data.materials.new('dust'); n, l = nodes(dm); b = n['Principled BSDF']; b.inputs['Base Color'].default_value = (1, 0.9, 0.75, 1)
    if 'Emission Color' in b.inputs: b.inputs['Emission Color'].default_value = (1, 0.75, 0.45, 1); b.inputs['Emission Strength'].default_value = 0.6
    dust = []
    for i in range(110):
        p = Vector((random.uniform(-0.42, 0.25), random.uniform(-0.30, 0.25), T + random.uniform(0.05, 0.42)))
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.00025, 0.0006), location=p); d = bpy.context.object; d.data.materials.append(dm)
        dv = Vector((random.uniform(-0.01, 0.01), random.uniform(-0.01, 0.01), random.uniform(-0.012, 0.004)))
        st.key(d, 'location', 1, tuple(p), 'LINEAR'); st.key(d, 'location', 120, tuple(p + dv), 'LINEAR'); dust.append(d)
    parts['dust'] = dust
    # lights: warm lamp key (pool of light from the top left), faint cool fill, dark navy world
    st.world((0.0035, 0.005, 0.011, 1), 1.0)
    bpy.ops.object.light_add(type='SPOT', location=(-0.34, 0.26, T + 0.62)); key = bpy.context.object; key.name = 'lamp_key'
    key.data.energy = 54; key.data.color = (1.0, 0.68, 0.40); key.data.spot_size = math.radians(58); key.data.spot_blend = 1.0; key.data.shadow_soft_size = 0.03
    st.aim(key, (0.0, -0.03, T))
    for o in parts['lamp']:
        try: o.visible_shadow = False
        except Exception: pass
    bpy.ops.object.light_add(type='POINT', location=(-0.37, 0.22, T + 0.30)); glow = bpy.context.object; glow.name = 'lamp_glow'; glow.data.energy = 5; glow.data.color = (1.0, 0.55, 0.25); glow.data.shadow_soft_size = 0.03
    fill = st.area_light((0.7, -0.8, T + 0.7), (0.05, 0, T), energy=0.7, size=1.2, color=(0.45, 0.6, 1.0)); 
    parts['lights'] = [key, glow, fill]
    # camera: shallow depth of field on the lock
    cam = parts['cam']; f = bpy.data.objects.new('focus', None); sc.collection.objects.link(f); f.location = (0.02, 0.0, T + 0.006)
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = f; cam.data.dof.aperture_fstop = 3.2
    return parts

def render_settings(w, h, samples):
    st.engine('CYCLES', w, h, samples, 30)
    sc = bpy.context.scene; c = sc.cycles
    c.device = 'CPU'; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.03; c.use_denoising = True
    c.max_bounces = 8; c.transmission_bounces = 10; c.transparent_max_bounces = 12; c.glossy_bounces = 4; c.diffuse_bounces = 3
    c.sample_clamp_indirect = 4.0; c.caustics_reflective = False; c.caustics_refractive = False
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = 'AgX - Medium High Contrast'
    except Exception as e: print('look not set', e)
    sc.render.image_settings.file_format = 'PNG'
