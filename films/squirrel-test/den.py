"""The hollow: a healed ring of wood round the mouth, an edge gnawed by teeth, a chamber of cracked, crumbling heartwood that widens behind it, and what a squirrel leaves on the floor.
A closed profile swept round the mouth, after geo_hero.cavity of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md); the shape, the cracked blocks, the tooth marks and the floor are ours."""
import bpy, math, numpy as np
import barkart
from mathutils import Vector
from bl import mesh, gridF, Mat, scatter
from world import HOLE, RIM, trunk_R, unit, fbm, ridged, ss, p3
# metres inwards from the bark, then the half width, the height up and the height down in shares of the mouth
PROFILE = np.array([[.024, 2.00, 1.90, 1.86], [.002, 1.66, 1.60, 1.56], [-.013, 1.38, 1.34, 1.31], [-.018, 1.16, 1.15, 1.13], [-.009, 1.01, 1.01, 1.00], [.012, .95, .96, .96], [.034, 1.04, 1.08, 1.01], [.064, 1.38, 1.50, 1.07],
                    [.104, 1.74, 2.05, 1.09], [.160, 1.92, 2.45, 1.09], [.220, 1.80, 2.35, 1.06], [.270, 1.42, 1.85, 1.00], [.300, .80, 1.05, .70], [.310, .001, .001, .001]])
def warp(A, T, Z):
    """How far the mouth leaves a true oval: shared with the bark round it."""
    return 1 + .10 * np.sin(3 * A + .7) + .14 * (fbm(p3(T * 9, Z * 9), 31, 3) - .5)
def mouth(T, Z):
    """Distance from the middle of the mouth, 1 = its edge, for bark at angle T and height Z."""
    R0 = trunk_R(Z); A = np.arctan2((Z - HOLE["z"]) / HOLE["b"], T * R0 / HOLE["a"]); return np.hypot(T * R0 / HOLE["a"], (Z - HOLE["z"]) / HOLE["b"]) * warp(A, T, Z), A

def cells(P, size, seed):
    """Cracked blocks: distance to the nearest crack (metres) and a random number for the block, at points P."""
    from scipy.spatial import cKDTree
    g = np.random.default_rng(seed); lo, n = P.min(0) - size, np.ceil(np.ptp(P, axis=0) / size).astype(int) + 3; I = np.stack(np.meshgrid(*[np.arange(k) for k in n], indexing="ij"), -1).reshape(-1, 3)
    d, i = cKDTree(lo + (I + g.random(I.shape)) * size).query(P, k=2, workers=-1); return d[:, 1] - d[:, 0], g.random(len(I))[i[:, 0]]

def wood():
    m = Mat("den"); ob = m.coord(); at = m.attr; inn, crk, gnw, cel, flat = at("inn"), at("crk"), at("gnaw"), at("cell"), at("flat"); ci, hi, top = barkart.sheets(); st = m.mapping(m.n("ShaderNodeUVMap"), (1 / barkart.SX, 1 / barkart.SY, 1)); inv = lambda q: m.math("SUBTRACT", 1., q)
    fib = m.noise(m.mapping(ob, (210., 210., 15.)), 1., 5, .64); fib = m.step(m.math("ADD", m.math("MULTIPLY", fib, .6), m.math("MULTIPLY", m.noise(m.mapping(ob, (760., 760., 50.)), 1., 3, .6), .4)), .34, .66); fine = m.noise(ob, 260., 5, .68); dust = m.noise(ob, 900., 3, .7); big = m.noise(ob, 19., 5, .65); val = lambda q, f, a, b: m.n("ShaderNodeHueSaturation", {"Color": q, "Value": m.math("ADD", a, m.math("MULTIPLY", f, b - a))})
    out = m.n("ShaderNodeHueSaturation", {"Color": m.n("ShaderNodeTexImage", {0: st}, image=ci), "Value": 1.02, "Saturation": 1.22}); out = m.mix(m.math("MULTIPLY", m.step(big, .50, .62), .75), out, m.mix(fine, (.034, .050, .011, 1), (.140, .170, .045, 1)))                     # the same bark as the trunk, folded into the opening, with a green film
    wob = m.noise(m.mapping(ob, (34., 34., 5.)), 1., 3, .55); r = m.math("ADD", m.n("ShaderNodeVectorMath", {0: m.mapping(ob, (1., 1., 0.))}, "Value", operation="LENGTH"), m.math("MULTIPLY", wob, .0050)); year = m.math("FRACT", m.math("MULTIPLY", r, 360.)); ring = m.math("MULTIPLY", m.step(year, .30, .86), inv(m.step(year, .93, 1.)))          # growth rings of the tree, 3 mm apart: arcs where the edge is cut across, long lines where it is cut along
    raw = val(m.mix(m.step(fib, .15, .85), (.120, .054, .017, 1), (.285, .152, .052, 1)), m.step(big, .30, .70), .74, 1.26); raw = m.mix(m.math("MULTIPLY", ring, .70), raw, (.050, .020, .008, 1)); wall = m.mix(fib, (.130, .073, .034, 1), (.400, .250, .125, 1)); wall = val(wall, cel, .78, 1.32); wall = m.mix(m.math("MULTIPLY", m.step(m.noise(m.mapping(ob, (24., 24., 7.)), 1., 4, .6), .52, .70), .6), wall, m.mix(fib, (.165, .098, .046, 1), (.470, .310, .145, 1)))      # the gnawed edge; red-brown heartwood with paler, drier parts
    dirt = m.mix(dust, (.085, .043, .016, 1), (.320, .188, .074, 1)); dirt = val(dirt, big, .70, 1.25)                                                                         # wood dust on the floor
    k = m.math("ADD", inn, m.math("MULTIPLY", m.math("SUBTRACT", m.noise(ob, 60., 4, .6), .5), .2)); col = m.mix(m.step(k, .02, .20), out, m.mix(flat, wall, dirt)); col = m.mix(m.step(m.math("ADD", gnw, m.math("MULTIPLY", m.math("SUBTRACT", fine, .5), .8)), .40, .75), col, raw); col = m.mix(m.math("MULTIPLY", crk, .80), col, (.018, .011, .007, 1))
    rel = m.math("ADD", m.math("ADD", m.math("MULTIPLY", m.math("MULTIPLY", fib, inv(flat)), .9), m.math("MULTIPLY", m.math("MULTIPLY", ring, gnw), .55)), m.math("ADD", m.math("MULTIPLY", dust, m.math("MULTIPLY", flat, .5)), m.math("MULTIPLY", fine, .35)))
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .84, "Specular IOR Level": .22, "Normal": m.bump(rel, .0022, 1.)}))

def shell(n=460, k=661):
    """The surface itself: rings from under the bark, over the lip and round the chamber to its back wall."""
    from scipy.interpolate import PchipInterpolator
    f = PchipInterpolator(np.linspace(0, 1, len(PROFILE)), PROFILE); u = np.linspace(0, 1, 3000); K = f(u); seg = np.concatenate([[0], np.hypot(np.diff(K[:, 0]), .072 * np.diff(K[:, 1:].mean(1)))]); L = np.cumsum(seg * np.where(K[:, 0] < .06, 2.2, 1.) * np.where(K[:, 0] > .2, .35, 1.)); q = np.interp(np.linspace(0, L[-1], n), L, u)      # finest where the lens passes
    D, QY, QU, QD = f(q).T; along = np.interp(q, u, np.cumsum(seg)); a = np.linspace(.5 * np.pi, 2.5 * np.pi, k); along = np.repeat(along, k); A, D = np.meshgrid(a, D); ca, sa = np.cos(A), np.sin(A); w = .5 + .5 * np.tanh(sa * 3); qy, qz = QY[:, None], QU[:, None] * w + QD[:, None] * (1 - w)
    R0 = float(trunk_R(HOLE["z"])); e = np.minimum(qy, 1.9); wp = warp(np.arctan2(sa, ca), e * ca * HOLE["a"] / R0, HOLE["z"] + e * sa * HOLE["b"]); y = ca * qy * HOLE["a"] / wp; z = HOLE["z"] + sa * qz * HOLE["b"] / wp; b = ss(0, .06, D); x = np.sqrt(np.maximum(R0 ** 2 - y ** 2, 0)) * (1 - b) + R0 * b - D
    V = np.stack([x, y, z], -1); du = np.empty_like(V); du[:, 1:-1] = V[:, 2:] - V[:, :-2]; du[:, 0] = du[:, -1] = V[:, 1] - V[:, -2]; N = unit(np.cross(np.gradient(V, axis=0), du)); N = N * np.where((N * (V - [.24, 0, 1.52])).sum(-1, keepdims=True) * np.where(D > .015, -1, 1)[..., None] < 0, -1, 1)      # outwards on the ring, into the room inside
    P, M = V.reshape(-1, 3), N.reshape(-1, 3); d, ca, sa = D.ravel(), ca.ravel(), sa.ravel(); inn = ss(.006, .030, d); up = ss(.40, .80, M[:, 2]) * inn; uv = np.stack([A.ravel() / (2 * np.pi) * 2 * barkart.SX, along * 3.3], 1); barkart.sheets(); H = barkart.look(barkart._IMG["b"].reshape(barkart.H, barkart.W, 4)[..., 0], uv[:, 1].reshape(n, k) / barkart.SY * barkart.H, uv[:, 0].reshape(n, k) / barkart.SX * barkart.W).ravel()
    old = ss(.52, .66, fbm(P * [17, 17, 8], 51, 3)) * inn * (1 - up) * (1 - ss(.10, .45, np.abs(M[:, 2]))); edge, blk = cells(P * [1, 1, .30], .0075, 5); cut = (1 - ss(.0001, .0014, edge)) * old                                                       # here and there the old wood has cracked into blocks, long with the grain
    roof = ss(.30, .70, -M[:, 2]); ray = ss(.90, .985, ridged(p3(ca * 2.6 + .5 * fbm(P * 45, 60, 2), sa * 2.6, d * 6), 38, 2)) * (1 - ss(.012, .040, d)) * ss(.42, .58, fbm(P * 14, 61, 2)); q = d + .012 * (fbm(P * 40, 39, 3) - .5); gnw = np.exp(-((q - .003) / .0105) ** 2); teeth = ridged(p3(ca * 21 + 1.2 * fbm(P * 60, 62, 2), sa * 21, d * 75), 40, 2)                      # rows of tooth marks across the edge, 3 mm wide
    h = .012 * (fbm(P * 24, 52, 4) - .5) + (1 - inn) * .0068 * (H - .5) + inn * roof * (.0110 * (fbm(P * [34, 34, 20], 58, 4) - .5) + .0040 * (fbm(P * 150, 59, 3) - .5)) + inn * (1 - up) * (1 - roof) * (.0062 * (ridged(P * [75, 75, 8], 54, 3) - .45) + .0016 * (ridged(P * [250, 250, 16], 56, 3) - .45) + old * (blk - .5) * .0020 - .0026 * cut) + up * (.0070 * (fbm(P * 55, 55, 3) - .45) + .0016 * (fbm(P * 260, 57, 3) - .5))
    h = h - .72 * gnw * up * (.0070 * (fbm(P * 55, 55, 3) - .45) + .0016 * (fbm(P * 260, 57, 3) - .5))                                 # freshly cut, not crumbled
    P = P + M * (h - .0044 * ray - .0021 * gnw * teeth)[:, None]
    return mesh("den", P, gridF(n, k)[:, ::-1], wood(), uv, dict(inn=inn, crk=np.maximum(cut, ray), gnaw=gnw, cell=blk, flat=up))

def simple(name, a, b, rough=.85, trans=0.):
    m = Mat(name); col = m.mix(m.math("ADD", m.math("MULTIPLY", m.n("ShaderNodeObjectInfo", None, "Random"), .7), m.math("MULTIPLY", m.noise(m.coord(), 900., 3, .6), .3)), (*a, 1), (*b, 1)); s = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": rough, "Specular IOR Level": .2}); return m.out(m.n("ShaderNodeMixShader", {0: trans, 1: s, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": col})}) if trans else s)

def floor(o, seed=7):
    """Crumbs of wood, shreds of bark, dry leaves carried in, one empty acorn cup. Each piece is dropped on the wood under it; none lies where the hands come down."""
    import leafart, plants
    from mathutils.bvhtree import BVHTree
    g = np.random.default_rng(seed); V = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", V); F = np.zeros(len(o.data.polygons) * 4, np.int32); o.data.polygons.foreach_get("vertices", F); tree = BVHTree.FromPolygons(V.reshape(-1, 3).tolist(), F.reshape(-1, 4).tolist())
    def drop(x, y, lift, top=1.50):
        P, N, ok = [], [], []
        for i, (a, b) in enumerate(zip(x, y)):
            h = tree.ray_cast((a, b, top), (0, 0, -1), .2)
            if h[0] and h[1].z > .45: P.append(h[0] + Vector((0, 0, lift))); N.append(h[1]); ok.append(i)
        return np.array(P), np.array(N), np.array(ok, int)
    free = lambda x, y, r=.021: ~((np.minimum(np.abs(y - RIM[0, 1]), np.abs(y - RIM[1, 1])) < r) & (x > .340))
    C = np.array([[a, b, c] for a in (-.5, .5) for b in (-.5, .5) for c in (-.5, .5)], float); Q = np.array([[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]); cm = simple("crumb", (.055, .027, .012), (.300, .180, .085)); crumbs = [mesh("crumb", C * g.uniform(.4, 1., 3) + g.uniform(-.2, .2, (8, 3)), Q, cm, smooth=False) for _ in range(10)]
    n = 5200; x, y = g.uniform(.12, .378, n), g.normal(0, .045, n); k = free(x, y, .014); P, N, i = drop(x[k], y[k], .0004); scatter("den_crumbs", crumbs, P, g.uniform(0, 6.28, (len(P), 3)), .0007 + .0026 * g.random(len(P)) ** 3, g.integers(0, 10, len(P)))
    sm = simple("shred", (.130, .075, .036), (.460, .320, .180), .85, .2); shreds = []
    for _ in range(16):
        m = 14; t = np.linspace(-.5, .5, m); a = np.cumsum(g.normal(0, .075, m)) + g.uniform(-.5, .5) * t * 1.6; c = np.cumsum(np.stack([np.cos(a), np.sin(a), g.normal(0, .10, m) + g.uniform(-.10, .12)], 1), 0) / m; c -= c.mean(0); c[:, 2] -= c[:, 2].min(); s = unit(np.cross(np.gradient(c, axis=0), [0, 0, 1.])); w = (.0045 + .0075 * g.random() ** 2) * (1 - (2 * np.abs(t)) ** 3)[:, None]; shreds.append(mesh("shred", np.stack([c - s * w, c + s * w + [0, 0, .012]], 1).reshape(-1, 3), gridF(m, 2), sm))
    n = 2200; x, y = g.uniform(.14, .372, n), g.normal(0, .046, n); k = free(x, y); P, N, i = drop(x[k], y[k], .0012); scatter("den_shreds", shreds, P, np.stack([g.normal(0, .16, len(P)), g.normal(0, .16, len(P)), g.uniform(0, 6.28, len(P))], 1), .016 + .046 * g.random(len(P)) ** 1.6, g.integers(0, 16, len(P)))
    lm = leafart.mat("den_leaf", .22, 1.3); leaves = []
    for age in (4, 9, 5, 11, 7): U_ = leafart.leaf(g, age, 40, 9, .22, g.uniform(-1.4, -.5), g.uniform(-.9, -.2), g.uniform(-.7, .7), .05); leaves.append(mesh("den_leaf", U_[0] - [.5, 0, 0], U_[1], lm, U_[2], dict(hue=np.zeros(len(U_[0])))))
    xy = np.array([[.318, .064], [.300, -.060], [.270, .020], [.262, -.028], [.232, .058], [.225, -.070], [.205, .005], [.180, .050], [.180, -.045], [.338, -.074], [.345, .078], [.250, .085]]); P, N, i = drop(xy[:, 0], xy[:, 1], .0045); m = len(P); scatter("den_leaves", leaves, P, np.stack([g.normal(0, .22, m), g.normal(0, .22, m), g.uniform(0, 6.28, m)], 1), g.uniform(.038, .062, m), np.arange(m) % 5)
    cup = plants.acorn_mesh("den_cup", nut=False); P, N, i = drop([.340], [-.050], .0052); cup.data.transform(__import__("mathutils").Matrix.Scale(1.05, 4)); cup.rotation_euler = (2.45, .35, .8); cup.location = P[0]; print('den: leaves', m, 'cup', P[0].round(3))

def build(): floor(shell())
