"""Step 2: the plants. Leaves on every tree, fallen leaves, moss, ferns, grass, seedlings, sticks, mushrooms and acorns.
Everything is placed by seeded random numbers with its own size, turn and colour, so nothing repeats as a pattern."""
import bpy, math, numpy as np
from world import *
from bl import mesh, gridF, tube, merge, scatter, Mat, link
import shapes, mats

def frame_euler(X, Zh):
    """XYZ euler angles (n,3) of frames whose x-axis is X and whose z-axis is close to Zh."""
    X = unit(np.asarray(X, float)); Y = unit(np.cross(np.broadcast_to(Zh, X.shape), X)); Zc = np.cross(X, Y)
    return np.stack([np.arctan2(Y[:, 2], Zc[:, 2]), -np.arcsin(np.clip(X[:, 2], -1, 1)), np.arctan2(X[:, 1], X[:, 0])], 1)
def normal_euler(N, yaw):
    N = unit(np.asarray(N, float)); a = unit(np.cross(N, np.where(np.abs(N[:, 2:]) > .9, [1., 0, 0], [0, 0, 1.]))); b = np.cross(N, a); return frame_euler(a * np.cos(yaw)[:, None] + b * np.sin(yaw)[:, None], N)
def gnormal(x, y, h=.03): return unit(p3(-(ground(x + h, y) - ground(x - h, y)) / (2 * h), -(ground(x, y + h) - ground(x, y - h)) / (2 * h), 1.))
def place(V, M, p):
    """Vertices V turned by the 3x3 frame M (columns) and moved to p."""
    return V @ np.asarray(M, float).T + p
def frame3(x, zh=(0, 0, 1.)): x = unit(np.asarray(x, float)); y = unit(np.cross(zh, x)); return np.stack([x, y, np.cross(x, y)], 1)
def lathe(prof, n=20):
    r, z = np.asarray(prof, float).T; a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = p3(r[:, None] * np.cos(a), r[:, None] * np.sin(a), z[:, None] + 0 * a).reshape(-1, 3)
    return V, gridF(len(r), n, True), np.stack([np.tile(a / 6.283, len(r)), np.repeat(np.linspace(0, 1, len(r)), n)], 1)
def two_mats(o, m2, first2):
    """Second material for the faces from index first2 on."""
    o.data.materials.append(m2); k = np.zeros(len(o.data.polygons), np.int32); k[first2:] = 1; o.data.polygons.foreach_set("material_index", k); return o

# ---------------------------------------------------------------- leaves
def blade(g, lobes=4.4, depth=.5, cup=.25, bend=.0, twist=.0, ripple=.02, nt=28, ns=7):
    """One oak leaf, length 1 along +x, face up. Returns V, F, UV (u along the midrib, v across)."""
    t = np.linspace(0, 1, nt)[:, None]; s = np.linspace(-1, 1, ns)[None]; env = .62 * t ** .85 * (1 - t) ** .55 + .012; ph = g.uniform(0, 1, 2)
    sinus = lambda p: (.5 + .5 * np.cos(2 * np.pi * (lobes * t ** 1.05 + p))) ** 1.6; w = env * (1 - depth * np.where(s >= 0, sinus(ph[0]), sinus(ph[1])) * np.clip(t / .15, 0, 1))
    y = s * w; x = t + .30 * np.abs(y) * (1 - t ** 3) + 0 * s; z = cup * y * y / .3 + bend * (t - .1) ** 2 + twist * (t - .3) * y + ripple * np.sin(t * 19 + s * 3 + ph[0] * 6) * np.abs(s) + 0 * s
    return p3(x, y, z).reshape(-1, 3), gridF(nt, ns), np.stack([t + 0 * s, .5 + .5 * s + 0 * t], -1).reshape(-1, 2)
def leaf_mat(name, ramp, trans, holes=True):
    m = Mat(name); uv = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeUVMap")}); u = uv.node.outputs[0]; v = uv.node.outputs[1]; sv = m.math("ABSOLUTE", m.math("SUBTRACT", m.math("MULTIPLY", v, 2.), 1.)); ob = m.coord()
    rnd = m.math("FRACT", m.math("ADD", m.n("ShaderNodeObjectInfo", None, "Random"), m.attr("hue"))); col = m.ramp(rnd, ramp)
    side = m.ramp(m.math("SINE", m.math("MULTIPLY", m.math("SUBTRACT", m.math("MULTIPLY", u, 8.), m.math("MULTIPLY", sv, 1.7)), 6.2832)), [(.86, (0, 0, 0)), (1., (1, 1, 1))])
    vein = m.math("MAXIMUM", m.ramp(sv, [(.0, (1, 1, 1)), (.07, (0, 0, 0))]), m.math("MULTIPLY", side, .6)); mott = m.noise(ob, 55., 5, .65); blot = m.noise(ob, 14., 3, .5)
    col = m.mix(m.math("MULTIPLY", mott, .55), col, m.n("ShaderNodeHueSaturation", {"Color": col, "Hue": .47, "Saturation": .8, "Value": .45}))
    edge = m.step(m.math("ADD", m.math("ADD", sv, m.math("MULTIPLY", blot, .7)), m.math("MULTIPLY", u, .25)), 1.12, 1.42); col = m.mix(m.math("MULTIPLY", edge, m.math("MULTIPLY", m.math("GREATER_THAN", rnd, .45), .8)), col, (.115, .062, .024, 1))            # brown, dry edges
    dry = m.math("MULTIPLY", m.step(m.noise(ob, 8., 3, .6), .56, .70), m.math("GREATER_THAN", m.math("FRACT", m.math("MULTIPLY", rnd, 5.3)), .5)); col = m.mix(m.math("MULTIPLY", dry, .75), col, (.105, .060, .026, 1))      # dry patches
    spot = m.ramp(m.voro(ob, 95., "F1", Randomness=1.), [(.10, (1, 1, 1)), (.20, (0, 0, 0))]); col = m.mix(m.math("MULTIPLY", spot, m.math("GREATER_THAN", blot, .52)), col, (.022, .013, .008, 1))
    col = m.mix(m.math("MULTIPLY", vein, .55), col, m.n("ShaderNodeHueSaturation", {"Color": col, "Hue": .5, "Saturation": .7, "Value": 1.5})); nor = m.bump(vein, .0008, .6)
    d = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .62, "Specular IOR Level": .22, "Normal": nor}); tr = m.n("ShaderNodeBsdfTranslucent", {"Color": m.n("ShaderNodeHueSaturation", {"Color": col, "Hue": .5, "Saturation": 1.25, "Value": 1.5}), "Normal": nor})
    sh = m.n("ShaderNodeMixShader", {0: trans, 1: d, 2: tr})
    if holes:                                                                                               # some leaves are eaten
        r3 = m.math("FRACT", m.math("MULTIPLY", rnd, 3.17)); hole = m.math("MULTIPLY", m.math("LESS_THAN", m.voro(ob, 38., "F1", Randomness=1.), m.math("ADD", .08, m.math("MULTIPLY", r3, .16))), m.math("GREATER_THAN", m.noise(ob, 6., 2, .5), .56))
        bite = m.math("MULTIPLY", m.math("GREATER_THAN", m.math("ADD", sv, m.math("MULTIPLY", m.noise(ob, 21., 3, .6), .9)), 1.36), m.math("GREATER_THAN", r3, .55)); hole = m.math("MAXIMUM", m.math("MULTIPLY", hole, m.math("GREATER_THAN", r3, .3)), bite); sh = m.n("ShaderNodeMixShader", {0: hole, 1: sh, 2: m.n("ShaderNodeBsdfTransparent")})
    return m.out(sh)
CANOPY = [(0, (.035, .095, .012)), (.22, (.110, .190, .018)), (.42, (.360, .330, .022)), (.60, (.520, .300, .020)), (.76, (.470, .150, .018)), (.90, (.260, .070, .016)), (1, (.110, .055, .025))]
FALLEN = [(0, (.300, .190, .040)), (.18, (.330, .135, .030)), (.36, (.200, .070, .022)), (.55, (.110, .052, .024)), (.72, (.055, .032, .018)), (.86, (.200, .120, .048)), (1, (.230, .100, .028))]

def sprays(n=12, seed=20):
    """Leafy shoots: a thin twig with leaves on stalks all round it."""
    g = np.random.default_rng(seed); lm = leaf_mat("leaf", CANOPY, .42); wm = bpy.data.materials["bark_wood"]; out = []
    for k in range(n):
        L = g.uniform(.26, .40); t = np.linspace(0, 1, 9); P = p3(L * t, .03 * np.sin(t * 3 + k), .05 * t * t * g.uniform(-1, 1)); parts = [tube(P, .0035 - .002 * t, 5)[:3]]; hue = [np.zeros(45)]; nl = int(g.integers(11, 17))
        for i in range(nl):
            f = .12 + .88 * (i / nl) ** .8; p = np.array([np.interp(f, t, P[:, j]) for j in range(3)]); az = i * 2.4 + g.uniform(-.4, .4); d = unit(np.array([g.uniform(.2, .9), math.cos(az), math.sin(az) * .6 - .25])); nz = unit(np.array([g.normal(0, .3), g.normal(0, .3), 1.]))
            V, F, U = blade(g, g.uniform(3.6, 5.2), g.uniform(.35, .6), g.uniform(.05, .4), g.uniform(-.3, .15), g.uniform(-.3, .3)); parts.append((place(V * g.uniform(.085, .125), frame3(d, nz), p + d * .012), F, U)); hue.append(np.full(len(V), g.random() * .35))
        V, F, U = merge(parts); o = mesh("spray", V, np.roll(F, -32, 0), lm, U, dict(hue=np.concatenate(hue))); two_mats(o, wm, len(F) - 32); out.append(o)
    return out

def canopy(seed=22):
    g = np.random.default_rng(seed); P, X, S = [], [], []
    for tw, m, sc in [(t, 7, (1.0, 1.9)) for t in shapes.FOREST["twigs"]] + [(t, 9, (.9, 1.4)) for t in shapes.FOREST["home_twigs"]]:
        f = g.uniform(.25, 1., m) * (len(tw) - 1); i = np.clip(f.astype(int), 0, len(tw) - 2); p = tw[i] + (tw[i + 1] - tw[i]) * (f - i)[:, None]; d = unit(tw[i + 1] - tw[i]) * .6 + g.normal(0, .55, (m, 3)) - Z * .25
        P.append(p); X.append(d); S.append(g.uniform(*sc, m))
    for x, y, r in shapes.FOREST["spots"]:
        if r > 0: continue
        m = 230; a = g.uniform(0, 6.28, m); e = np.arccos(g.uniform(-.5, 1, m)); rr = g.uniform(2.2, 5.5, m) * g.random(m) ** .25; top = float(ground(x, y)) + g.uniform(13, 21)        # crowns of the far wood
        P.append(p3(x + rr * np.sin(e) * np.cos(a), y + rr * np.sin(e) * np.sin(a), top + 1.2 * rr * np.cos(e))); X.append(g.normal(0, 1, (m, 3)) - Z * .2); S.append(g.uniform(2.6, 4.4, m))
    P, X, S = np.concatenate(P), np.concatenate(X), np.concatenate(S); n = len(P); return scatter("canopy", sprays(), P, frame_euler(X, Z + g.normal(0, .35, (n, 3))), S, g.integers(0, 12, n))

def understory(seed=23, n=1500):
    """Young trees and shrubs between the trunks: thin stems with leaves from knee height to a few metres."""
    import light; light_az = light.SUN_AZ; g = np.random.default_rng(seed); parts = []; P, X, S = [], [], []
    for i in range(n):
        r = 5 + 125 * g.random() ** 1.5; a = g.uniform(0, 6.28); x, y = LAND[0] + r * math.cos(a), LAND[1] + r * math.sin(a); t = np.clip(x / 7.5, 0, 1)
        if math.hypot(x - 7.5 * t, y - .3 * t) < 2.2 or math.hypot(x, y) < 2: continue
        da = (a - light_az + math.pi) % (2 * math.pi) - math.pi
        if abs(da) < .17 and r < 45: continue                                                                          # keep the sun's lane open
        d, w = x * math.cos(light_az) + y * math.sin(light_az), y * math.cos(light_az) - x * math.sin(light_az)
        if 3 < d < 30 and -2.6 < w < .6: w += 3.0 if w > -1. else -3.0; x, y = d * math.cos(light_az) - w * math.sin(light_az), d * math.sin(light_az) + w * math.cos(light_az)      # beside the sun's way to the branch, not in it
        H = g.uniform(1.2, 5.5); p, rad = shapes.bough(g, (x, y, float(ground(x, y)) - .1), (g.normal(0, .15), g.normal(0, .15), 1), H, .012 + .006 * H, .004, .35, .07, .0); parts.append(tube(p, rad, 5, (1, 0, 0))[:3])
        m = int(8 + 7 * H); f = g.uniform(.3, 1., m); c = np.stack([np.interp(f * (len(p) - 1), np.arange(len(p)), p[:, j]) for j in range(3)], 1); d = g.normal(0, 1, (m, 3)) * [1, 1, .35]
        P.append(c + d * (.25 + .16 * H) * (1.1 - f)[:, None]); X.append(d + g.normal(0, .4, (m, 3))); S.append(g.uniform(1.1, 2.0, m) * (1 + r / 90))
    V, F, U = merge(parts); mesh("understory_wood", V, F, bpy.data.materials["bark_wood"], U); P, X, S = map(np.concatenate, (P, X, S)); k = len(P)
    return scatter("understory", sprays(6, 25), P, frame_euler(X, Z + g.normal(0, .35, (k, 3))), S, g.integers(0, 6, k))

def limb_twigs(seed=24):
    """Side shoots of the limb, in leaf, close to the run."""
    g = np.random.default_rng(seed); parts = []; P, X, S = [], [], []
    for s0, sd in ((.95, 1), (1.72, -1), (2.44, 1), (2.92, -1), (3.28, 1), (3.66, -1)):
        a = limb_axis(np.array([s0]))[0]; d = unit(np.array([.40, sd * 1., g.uniform(-.12, .22)])); p, r = shapes.bough(g, a + d * float(limb_r(s0)) * .7, d, g.uniform(.5, .9), .009, .003, .06, .16, .5); q = np.linspace(0, len(p) - 1, 90); i0 = np.arange(len(p)); pf = np.stack([np.interp(q, i0, p[:, j]) for j in range(3)], 1); rf = np.interp(q, i0, r); knot = np.exp(-((q * 1.7 + g.uniform(0, 1)) % 1 - .5) ** 2 / .006); pf = pf + g.normal(0, 1, (90, 3)) * rf[:, None] * .10; parts.append(tube(pf, rf * (.85 + .42 * knot + .12 * fbm(pf * 60, 83, 2)), 10)[:3])      # nodes, small kinks, uneven bark
        for b in range(3, 88, 9): bd = unit(g.normal(0, 1, 3) + unit(pf[b + 1] - pf[b])); L = rf[b] * 2.4 + .002; tq = np.linspace(0, 1, 7); parts.append(tube(pf[b] + bd * (tq * L + rf[b] * .5)[:, None], (rf[b] * .55 + .0006) * np.sin(np.pi * np.clip(tq * .8 + .2, 0, 1)) + 1e-5, 6)[:3])      # buds
        k = 6; i = np.linspace(2, len(p) - 1, k).astype(int); P.append(p[i]); X.append(unit(p[i] - p[i - 1]) + g.normal(0, .5, (k, 3))); S.append(g.uniform(.75, 1.05, k))
    V, F, U = merge(parts); mesh("limb_twigs", V, F, bpy.data.materials["bark_wood"], U); P, X, S = map(np.concatenate, (P, X, S))
    import track; E = track.eye(np.linspace(1.6, 5.2, 240)); far = np.sqrt(((P[:, None] - E[None]) ** 2).sum(2)).min(1) > .42; P, X, S = P[far], X[far], S[far]; n = len(P)      # no leaf hangs in front of the lens
    return scatter("limb_leaves", sprays(5, 26), P, frame_euler(X, Z + g.normal(0, .3, (n, 3))), S, g.integers(0, 5, n))

def litter(seed=30):
    """Fallen leaves: three rings, thick where it lands, thinning with distance. Each leaf has its own curl, size, turn and colour."""
    g = np.random.default_rng(seed); lm = leaf_mat("litter", FALLEN, .22); protos = []
    for k in range(24):
        c = .35 if k < 8 else 1.                                                                            # the first eight lie flatter: used where the head passes
        V, F, U = blade(g, g.uniform(3.4, 5.4), g.uniform(.35, .62), c * g.uniform(-.9, 1.5), c * g.uniform(-1.0, 1.0), c * g.uniform(-.9, .9), g.uniform(.03, .09)); protos.append(mesh("fallen", V - [.5, 0, 0], F, lm, U, dict(hue=np.full(len(V), 0.))))
    X, Y, T = [], [], []
    for n, r0, r1, tilt in ((34000, 0, 2.6, .24), (120000, 2.6, 13, .26), (150000, 13, 60, .22)):
        r = np.sqrt(g.uniform(r0 * r0, r1 * r1, n)); a = g.uniform(0, 6.28, n); X.append(LAND[0] + r * np.cos(a)); Y.append(LAND[1] + r * np.sin(a)); T.append(np.full(n, tilt))
    x, y, tilt = map(np.concatenate, (X, Y, T)); keep = (np.hypot(x, y) > .50) & (fbm(p3(x * .35, y * .35), 91, 3) + .25 * np.exp(-np.hypot(x - LAND[0], y - LAND[1]) / 3) > .40); x, y, tilt = x[keep], y[keep], tilt[keep]; n = len(x)
    m = 1500; ex = g.uniform(LAND[0] - .22, ACORN[0] + .22, m); x = np.append(x, ex); y = np.append(y, .5 * (LAND[1] + ACORN[1]) + g.normal(0, .11, m)); tilt = np.append(tilt, np.full(m, .10)); n = len(x)      # more, smaller leaves where the head goes
    import track; E = np.concatenate([track.eye(np.linspace(track.T_LAND - .08, 8, 160))[:, :2], [ACORN]]); dn = np.full(n, 9.); q = np.hypot(x - LAND[0], y - LAND[1]) < 1.; dn[q] = np.sqrt(((np.stack([x[q], y[q]], 1)[:, None] - E[None]) ** 2).sum(2)).min(1); by = 1 - ss(.10, .20, dn); tilt = tilt * (1 - .75 * by)      # none stands up in front of the lens
    N = unit(gnormal(x, y) + g.normal(0, 1, (n, 3)) * tilt[:, None] * [1, 1, .3]); sc = g.uniform(.06, .115, n) * np.where(np.hypot(x - LAND[0], y - LAND[1]) > 13, 1.5, 1) * (1 - .48 * by)
    wm = leaf_mat("litter_wet", [(0, (.040, .024, .013)), (.4, (.060, .034, .016)), (.75, (.028, .018, .011)), (1, (.080, .042, .018))], .06); wet = []      # the dark, damp layer below
    for k in range(10): V, F, U = blade(g, g.uniform(3.4, 5.4), g.uniform(.35, .62), g.uniform(-.1, .3), g.uniform(-.15, .15), g.uniform(-.2, .2), .02); wet.append(mesh("wet", V - [.5, 0, 0], F, wm, U, dict(hue=np.full(len(V), 0.))))
    m = 30000; r = np.sqrt(g.uniform(0, 3.2 ** 2, m)); a = g.uniform(0, 6.28, m); wx, wy = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a); scatter("litter_wet", wet, p3(wx, wy, ground(wx, wy) + g.uniform(.0, .006, m)), normal_euler(unit(gnormal(wx, wy) + g.normal(0, .10, (m, 3))), g.uniform(0, 6.28, m)), g.uniform(.07, .115, m), g.integers(0, 10, m))
    m = 26; s = np.linspace(.75, 3.3, m) + g.uniform(-.04, .04, m); ph = np.where(np.arange(m) % 2, 1, -1) * g.uniform(.10, .95, m); ax = limb_axis(s); T_ = unit(limb_axis(s + .01) - ax); A_ = unit(np.cross(T_, Z)); D = np.cross(A_, T_) * np.cos(ph)[:, None] + A_ * np.sin(ph)[:, None]      # a few leaves caught on the branch
    scatter("limb_fallen", [mesh("caught", *(lambda V, F, U: (V - [.5, 0, 0], F, lm, U, dict(hue=np.full(len(V), 0.))))(*blade(g, g.uniform(3.4, 5.4), .5, -.5, g.uniform(-.4, -.1), g.uniform(-.3, .3), .04))) for _ in range(7)], ax + D * (limb_r(s) + limb_disp(s, ph) + .0045)[:, None], normal_euler(D + g.normal(0, .12, (m, 3)), g.uniform(0, 6.28, m)), g.uniform(.035, .062, m), g.integers(0, 7, m))
    return scatter("litter", protos, p3(x, y, ground(x, y) + g.uniform(.002, .020, n) * (1 - .5 * by)), normal_euler(N, g.uniform(0, 6.28, n)), sc, np.where(by > .05, g.integers(0, 8, n), g.integers(0, 24, n)))

# ---------------------------------------------------------------- moss
def moss_mat():
    m = Mat("moss"); r = m.n("ShaderNodeObjectInfo", None, "Random"); wp = m.n("ShaderNodeNewGeometry", None, "Position"); patchy = m.noise(wp, 22., 3, .6); r = m.math("ADD", m.math("MULTIPLY", r, .45), m.math("MULTIPLY", m.step(patchy, .30, .72), .55))
    col = m.ramp(r, [(0, (.085, .058, .022)), (.035, (.070, .060, .018)), (.07, (.030, .052, .010)), (.3, (.060, .105, .014)), (.6, (.115, .175, .026)), (.85, (.215, .250, .045)), (1, (.300, .285, .070))]); tip = m.attr("tip"); col = m.mix(tip, m.n("ShaderNodeHueSaturation", {"Color": col, "Value": .62}), m.n("ShaderNodeHueSaturation", {"Color": col, "Value": 1.25}))
    d = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .6, "Specular IOR Level": .2}); return m.out(m.n("ShaderNodeMixShader", {0: .42, 1: d, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": col})}))
def tufts(n=14, seed=40):
    g = np.random.default_rng(seed); mm = moss_mat(); out = []
    for k in range(n):
        V, F, tip = [], [], []
        for i in range(70):                                                                                   # many short, thin, curled stems: a cushion, not grass
            a, e = g.uniform(0, 6.28), g.uniform(.15, 1.45) ** .8; L = g.uniform(.3, .85); d = np.array([math.cos(a) * math.sin(e), math.sin(a) * math.sin(e), math.cos(e)]); w = np.array([-math.sin(a), math.cos(a), 0]) * g.uniform(.022, .04); o = np.array([g.normal(0, .3), g.normal(0, .3), 0]); mid = d * L * .5 + [0, 0, .10 * L]; b = len(V)
            V += [o + w, o - w, o + mid - w * .8, o + mid + w * .8, o + d * L * np.array([.8, .8, 1.]) + [0, 0, .02]]; F += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4, b + 4)]; tip += [0, 0, .6, .6, 1]
        out.append(mesh("tuft", np.array(V), np.array(F), mm, None, dict(tip=np.array(tip, float)), smooth=False))
    return out
def moss(seed=42):
    g = np.random.default_rng(seed); P, N = [], []
    def on_tube(axis, rad, s, spread, n, thr, sd, lump=None):                                # tufts on the upper side of a round limb
        ph = g.normal(0, spread, n); a = axis(s); T = unit(axis(s + .01) - a); A = unit(np.cross(T, Z)); up = np.cross(A, T); D = up * np.cos(ph)[:, None] + A * np.sin(ph)[:, None]
        k = fbm(p3(s * 3.2, ph * 1.6, 0), sd, 4) + .46 * np.cos(ph) > thr + (.45 * ss(3.0, 3.6, s) if lump else 0); P.append((a + D * (rad(s) - .002 + (lump(s, ph) if lump else 0))[:, None])[k]); N.append(D[k])
    on_tube(limb_axis, limb_r, g.uniform(.30, 3.84, 2200000), .95, 2200000, .56, 71, limb_disp)
    lg = lambda t: p3(5.5 + .5 * (t - .5) + .1 * np.sin(t * 5), -1.5 + 3.6 * t, ground(5.5 + .5 * (t - .5) + .1 * np.sin(t * 5), -1.5 + 3.6 * t) + (.15 - .05 * t) * .72); on_tube(lg, lambda t: .15 - .05 * t, g.uniform(0, 1, 90000), .8, 90000, .50, 73)
    n = 260000; r = np.sqrt(g.uniform(.01, 14 ** 2, n)); a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a); k = fbm(p3(x * .9, y * .9), 75, 4) > .60; P.append(p3(x, y, ground(x, y) - .002)[k]); N.append(gnormal(x, y)[k])      # cushions on the ground
    n = 70000; a = g.uniform(0, 6.28, n); z = g.uniform(0, 1., n) ** 1.6 * 1.3; rr = trunk_R(z) * (1 + .3 * np.exp(-z / .42) * 0); k = fbm(p3(np.cos(a) * 2, np.sin(a) * 2, z * 2), 77, 3) - .25 * z > .42
    P.append(p3((rr + .012) * np.cos(a), (rr + .012) * np.sin(a), z + ground(0, 0) - .05)[k]); N.append(unit(p3(np.cos(a), np.sin(a), .5 + 0 * a))[k])                                # the foot of the home oak
    P, N = np.concatenate(P), np.concatenate(N); n = len(P); return scatter("moss", tufts(), P, normal_euler(N + g.normal(0, .25, (n, 3)), g.uniform(0, 6.28, n)), g.uniform(.0032, .0062, n) * (.40 + 1.05 * fbm(P * 9., 79, 2) ** 1.5), g.integers(0, 14, n))

# ---------------------------------------------------------------- undergrowth
def green(name, a, b, c, trans=.35, old=None):
    m = Mat(name); r = m.n("ShaderNodeObjectInfo", None, "Random"); col = m.ramp(r, [(0, a), (.5, b), (.86, c)] + [(.9, old or c), (1, old or c)]); col = m.mix(m.math("MULTIPLY", m.step(m.noise(m.coord(), 5., 3, .6), .58, .74), .7 if old else 0.), col, (*(old or c), 1)); col = m.mix(m.math("MULTIPLY", m.noise(m.coord(), 30., 4, .6), .5), col, m.n("ShaderNodeHueSaturation", {"Color": col, "Value": .5}))
    d = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .68, "Specular IOR Level": .15}); return m.out(m.n("ShaderNodeMixShader", {0: trans, 1: d, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": col})}))
def ferns(seed=50):
    g = np.random.default_rng(seed); fm = green("fern", (.040, .105, .016), (.070, .135, .020), (.100, .110, .022), .30, (.105, .058, .020)); protos = []
    for k in range(9):
        n = 34; t = np.linspace(0, 1, n); R = p3(t, .04 * np.sin(t * 2.5 + k), .42 * np.sin(t * 2.2) - .25 * t * t * g.uniform(.6, 1.4)); parts = [tube(R, .006 * (1 - t) + .001, 5)[:3]]
        for i in range(3, n - 1):
            for sd in (-1, 1):
                L = .30 * math.sin(math.pi * t[i] ** .75) ** .9 * g.uniform(.85, 1.1) + .01; q = np.linspace(0, 1, 9)[:, None]; w = np.linspace(-1, 1, 3)[None]; wid = .020 * (1 - q) ** .6 * (1 + .25 * np.sin(q * 40)) * (.5 + L * 2.5)
                V = p3(q * L + 0 * w, w * wid, -.25 * L * q * q + 0 * w).reshape(-1, 3); d = unit(np.array([.45, sd * 1., g.normal(0, .12)])); parts.append((place(V, frame3(d, (0, 0, 1.)), R[i]), gridF(9, 3), np.zeros((27, 2))))
        V, F, U = merge(parts); protos.append(mesh("frond", V, F, fm, U))
    P, E, S, I = [], [], [], []; spots = [(4.75, .80, .62), (3.55, -.80, .55), (5.0, -.55, .50), (3.2, .95, .6), (4.4, -1.3, .7), (5.6, .5, .66)]
    while len(spots) < 95:
        r = 1.2 + 22 * g.random() ** 1.5; a = g.uniform(0, 6.28); x, y = LAND[0] + r * math.cos(a), LAND[1] + r * math.sin(a)
        if abs(y - .1) > .7 or x < 0 or x > 6: spots.append((x, y, g.uniform(.28, 1.1)))
    for x, y, k in spots:
        m = int(g.integers(7, 12)); a0 = g.uniform(0, 6.28)
        for j in range(m): a = a0 + j * 2.4 + g.uniform(-.3, .3); P.append((x + .03 * math.cos(a), y + .03 * math.sin(a), float(ground(x, y)) - .01)); E.append((g.normal(0, .38), -math.radians(g.uniform(6, 74)), a)); S.append(k * g.uniform(.5, 1.25)); I.append(g.integers(0, 9))
    return scatter("ferns", protos, np.array(P), np.array(E), np.array(S), np.array(I))
def grass(seed=52):
    g = np.random.default_rng(seed); gm = green("grass", (.050, .110, .018), (.150, .190, .035), (.360, .300, .110), .3); protos = []
    for k in range(10):
        parts = []
        for i in range(34):
            a = g.uniform(0, 6.28); L = g.uniform(.10, .26); lean = g.uniform(.05, .7); q = np.linspace(0, 1, 7)[:, None]; w = np.array([-1, 1.])[None] * .0022; d = np.array([math.cos(a), math.sin(a)]); h = lean * q ** 1.8 * L
            parts.append((p3(d[0] * h + -d[1] * w * (1 - q * .85), d[1] * h + d[0] * w * (1 - q * .85), L * q * (1 - .35 * lean * q) + 0 * w).reshape(-1, 3) + [g.normal(0, .012), g.normal(0, .012), 0], gridF(7, 2), np.zeros((14, 2))))
        V, F, U = merge(parts); protos.append(mesh("grasstuft", V, F, gm, U))
    n = 60000; r = np.sqrt(g.uniform(.3 ** 2, 30 ** 2, n)); a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a); k = (fbm(p3(x * .5, y * .5), 95, 3) > .57) & (np.hypot(x, y) > .7) & (np.hypot(x - LAND[0] - .15, y - LAND[1]) > .22); x, y = x[k], y[k]; n = len(x)
    return scatter("grass", protos, p3(x, y, ground(x, y) - .005), np.stack([g.normal(0, .28, n), g.normal(0, .28, n), g.uniform(0, 6.28, n)], 1), g.uniform(.4, 1.7, n), g.integers(0, 10, n))
def seedlings(seed=54):
    g = np.random.default_rng(seed); n = 260; r = 1 + 20 * g.random(n) ** 1.4; a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a); k = np.hypot(x, y) > .8; x, y = x[k], y[k]; n = len(x)
    return scatter("seedlings", sprays(4, 56), p3(x, y, ground(x, y)), np.stack([g.normal(0, .2, n), -g.uniform(.9, 1.5, n), g.uniform(0, 6.28, n)], 1), g.uniform(.5, 1.1, n), g.integers(0, 4, n))
def sticks(seed=58):
    g = np.random.default_rng(seed); protos = []
    for k in range(6): P, R = shapes.bough(g, (0, 0, 0), (1, 0, 0), g.uniform(.25, .7), g.uniform(.004, .011), .002, .03, .10, 0.); P[:, 2] *= .25; V, F, U = tube(P - P.mean(0), R, 6)[:3]; protos.append(mesh("stick", V, F, bpy.data.materials["bark_wood"], U))
    n = 900; r = np.sqrt(g.uniform(.3 ** 2, 20 ** 2, n)); a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a)
    return scatter("sticks", protos, p3(x, y, ground(x, y) + g.uniform(.008, .025, n)), np.stack([g.normal(0, .15, n), g.normal(0, .12, n), g.uniform(0, 6.28, n)], 1), g.uniform(.7, 1.4, n), g.integers(0, 6, n))

def flesh(name, col, rough=.4, sss=.2): m = Mat(name); c = m.mix(m.noise(m.coord(), 12., 4, .6), col, tuple(.55 * v for v in col[:3]) + (1,)); return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": c, "Roughness": rough, "Subsurface Weight": sss, "Subsurface Scale": .01, "Specular IOR Level": .4}))
def mushrooms(seed=60):
    g = np.random.default_rng(seed); cap = flesh("cap", (.33, .17, .07, 1), .3); stem = flesh("stem", (.62, .55, .42, 1), .6)
    for i, (x, y) in enumerate([(4.55, -.42), (4.62, -.36), (4.50, -.33), (5.25, .35), (5.32, .28), (3.4, .6), (3.46, .66), (5.05, 1.25), (4.1, -.9), (4.16, -.96), (4.05, -1.0)]):
        k = g.uniform(.6, 1.3); h = .055 * k; rc = .030 * k; a = np.linspace(0, 1, 12); prof = [(.006 * k * (1.2 - .3 * q), h * q) for q in np.linspace(0, .9, 6)] + [(rc * .25, h * .86), (rc * .95, h * .80)] + [(rc * math.cos(q * 1.5), h * .82 + rc * .55 * math.sin(q * 1.5)) for q in np.linspace(.05, 1, 9)]
        V, F, U = lathe(prof, 22); V = V * [1, 1, 1] + V[:, 2:] * [g.normal(0, .15), g.normal(0, .15), 0]; o = mesh("shroom%d" % i, V + [x, y, float(ground(x, y)) - .004], np.roll(F, -22 * 5, 0), cap, U); two_mats(o, stem, len(F) - 22 * 5)
def acorn_mesh(name, cup=True, nut=True):
    """Acorn 2 cm long, its axis along +x, centre at the origin. Nut and scaly cup are separate materials."""
    q = np.linspace(0, 1, 26); nutp = [(.0078 * math.sin(math.pi * min(t * 1.02, 1) ** .62) ** .8 + (.0006 if t > .97 else 0), -.010 + .0205 * t) for t in q] + [(.0001, .0112)]
    cupp = [(.0001, -.0118)] + [(.0092 * math.sin(.5 * math.pi * t) ** .7 + .0003, -.0118 + .0085 * t ** 1.3) for t in np.linspace(.08, 1, 12)] + [(.0080, -.0030)]
    nm = bpy.data.materials.get("nut"); cm = bpy.data.materials.get("cup")
    if not nm:
        m = Mat("nut"); u = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeUVMap")}); st = m.noise(m.mapping(m.n("ShaderNodeUVMap"), (40, 1.5, 1)), 6., 3, .6); col = m.ramp(u.node.outputs[1], [(.0, (.62, .46, .24)), (.30, (.52, .31, .11)), (.8, (.40, .20, .060)), (1., (.16, .08, .030))]); col = m.mix(m.math("MULTIPLY", st, .45), col, (.22, .10, .030, 1))
        nm = m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .22, "Coat Weight": .35, "Coat Roughness": .15, "Specular IOR Level": .5}))
        m = Mat("cup"); ob = m.coord(); sc = m.voro(ob, 900., "F1"); col = m.mix(sc, (.045, .030, .018, 1), (.230, .170, .100, 1)); cm = m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .8, "Normal": m.bump(sc, .0006, 1.)}))
    V1, F1, U1 = lathe(nutp, 28); cq = np.array(cupp); ci = np.linspace(0, len(cq) - 1, 54); cz = np.stack([np.interp(ci, np.arange(len(cq)), cq[:, j]) for j in range(2)], 1); V2, F2, U2 = lathe(cz, 84)
    row = U2[:, 1] * 8.; th = U2[:, 0] * 14. + .5 * np.floor(row); sc2 = .0007 * (1 - row % 1.) * np.clip(np.sin(np.pi * (th % 1.)), 0, 1) ** .5; V2 = V2 + unit(V2 * [1, 1, .4]) * sc2[:, None] * np.clip(4 * U2[:, 1:] * (1.08 - U2[:, 1:]), 0, 1)        # overlapping scales on the cap
    parts = ([(V1, F1, U1)] if nut else []) + ([(V2, F2, U2)] if cup else []); V, F, U = merge(parts); V = V[:, [2, 0, 1]]
    o = mesh(name, V, F, nm if nut else cm, U)
    if nut and cup: two_mats(o, cm, len(F1))
    return o
def acorns(seed=62):
    g = np.random.default_rng(seed); protos = [acorn_mesh("ac_full"), acorn_mesh("ac_cup", nut=False), acorn_mesh("ac_nut", cup=False)]; n = 70; r = np.sqrt(g.uniform(.5 ** 2, 7 ** 2, n)); a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a)
    scatter("acorns", protos, p3(x, y, ground(x, y) + .016), np.stack([g.uniform(0, 6.28, n), g.normal(0, .5, n), g.uniform(0, 6.28, n)], 1), g.uniform(.85, 1.15, n), g.integers(0, 3, n))
    o = acorn_mesh("acorn"); o.data.transform(__import__("mathutils").Matrix.Scale(1.3, 4)); o.location = (ACORN[0], ACORN[1], G0 + .024); o.rotation_euler = (.4, -.22, 1.9); return o                                                             # the one it came for

def build():
    canopy(); understory(); limb_twigs(); litter(); moss(); ferns(); grass(); seedlings(); sticks(); mushrooms(); acorns()
