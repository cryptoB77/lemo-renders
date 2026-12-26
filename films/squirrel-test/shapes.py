"""Step 1: the ground and the big shapes. Home oak with its hollow, the limb, the wood around, roots, a log, rocks."""
import bpy, bmesh, math, numpy as np
from world import *
from bl import mesh, gridF, tube, merge
import mats, den
FOREST = {}                                   # filled here, read by plants.py: twig lines for the leaves

def ground_mesh():
    r = np.concatenate([[0], .015 * 1.045 ** np.arange(212)]); a = np.linspace(0, 2 * np.pi, 300, endpoint=False)
    x = LAND[0] + r[:, None] * np.cos(a); y = LAND[1] + r[:, None] * np.sin(a); V = p3(x, y, ground(x, y)).reshape(-1, 3)
    return mesh("ground", V, gridF(len(r), 300, True), mats.soil())

def home_oak():
    L_ = np.linspace; th = np.concatenate([L_(-np.pi, -.46, 82, endpoint=False), L_(-.46, -.30, 44, endpoint=False), L_(-.30, .30, 420, endpoint=False), L_(.30, .46, 44, endpoint=False), L_(.46, np.pi, 82, endpoint=False)])        # under a millimetre round the mouth, where the lens comes within 5 cm
    z = np.concatenate([L_(-.45, 1.2, 100, endpoint=False), L_(1.2, 1.37, 60, endpoint=False), L_(1.37, 1.67, 360, endpoint=False), L_(1.67, 1.9, 80, endpoint=False), L_(1.9, 13, 230)]); T, Zg = np.meshgrid(th, z, indexing="ij")
    R0 = trunk_R(Zg); c, s = np.cos(T), np.sin(T); lobes = .5 * np.cos(5 * T + 1.1) + .3 * np.cos(3 * T + 2.9) + .25 * np.cos(8 * T + .4)
    R = R0 * (1 + .30 * np.exp(-np.clip(Zg, 0, None) / .42) * lobes * ss(-.2, .2, np.abs(T) - .5)) + .035 * (fbm(p3(c * 1.6, s * 1.6, Zg * .7), 21, 3) - .5)
    e, _ = den.mouth(T, Zg)
    lip = 1 - ss(1.12, 1.75, e + .55 * (fbm(p3(T * 30, Zg * 12), 36, 4) - .5)); R = R + .020 * (1 - .75 * lip) * (ridged(p3(c * R0 * 26, s * R0 * 26, Zg * 3.6), 5, 4) - .45) + .026 * np.exp(-((e - 1.22) / .24) ** 2)      # bark plates as real relief, right up to the healed ring round the mouth
    V = p3(R * c, R * s, Zg).reshape(-1, 3); uv = np.stack([T * .42, Zg], -1).reshape(-1, 2); F = gridF(len(th), len(z)); F = F[e.ravel()[F].min(1) > 1.40]; den.shell()                              # the ring, the edge and the room inside are a surface of their own
    return mesh("home_oak", V, F, mats.bark("bark_home", moss=.35), uv)

def limb():
    s = np.linspace(.22, 3.86, 760); n = 80; P = limb_axis(s); R = limb_r(s); V, F, uv, D = tube(P, R, n); S = np.repeat(s, n); ph = np.tile(np.linspace(0, 2 * np.pi, n, endpoint=False), len(s)); r = np.repeat(R, n)
    a_ = limb_axis(s); T_ = unit(limb_axis(s + .01) - a_); A_ = unit(np.cross(T_, Z)); U_ = np.cross(A_, T_); an = np.arctan2((D * np.repeat(A_, n, 0)).sum(1), (D * np.repeat(U_, n, 0)).sum(1)); d = limb_disp(S, an) - .0034 * ss(1.60, 1.10, np.abs(an)) * ss(.46, .56, S) * (1 - ss(3.3, 3.7, S))          # under the moss the bark lies a little lower than the surface the moss and the paws use, so no ridge ever breaks through
    return mesh("limb", V + D * d[:, None], F, mats.bark("bark_limb", moss=1.15, damp=.88), uv)

def bough(g, p, d, L, r0, r1, seg, wander, lift):
    n = max(4, int(L / seg)); P = [np.asarray(p, float)]; d = unit(np.asarray(d, float))
    for i in range(n): d = unit(d + g.normal(0, wander, 3) + Z * lift * seg); P.append(P[-1] + d * (L / n))
    return np.array(P), r0 + (r1 - r0) * np.linspace(0, 1, n + 1) ** .8
def side(g, d, ang, az):
    a = unit(np.cross(d, [.31, .2, .93])); b = np.cross(d, a); return unit(d * math.cos(ang) + (a * math.cos(az) + b * math.sin(az)) * math.sin(ang))
def tree(g, x, y, H, r):
    """Trunk, boughs and branches as tubes; twig lines are kept for the leaves."""
    P, R = bough(g, (x, y, float(ground(x, y)) - .35), (g.normal(0, .05), g.normal(0, .05), 1), H, r, r * .18, .45, .022, .04); R = R * (1 + .7 * np.exp(-np.linspace(0, H, len(R)) / .35))
    parts = [tube(P, R, 18, (1, 0, 0))[:3]]; twigs = []; az = g.uniform(0, 6.28); n = len(P)
    for f in np.sort(g.uniform(.30, .97, g.integers(9, 14))):
        i = int(f * (n - 1)); az += 2.4 + g.normal(0, .4); L = g.uniform(2.6, 6.2) * (1.05 - .6 * f)
        p1, r1 = bough(g, P[i], side(g, P[i] - P[i - 1], math.radians(g.uniform(48, 80) - 25 * f), az), L, R[i] * .45 + .01, .012, .28, .11, .30); parts.append(tube(p1, r1, 9)[:3]); az2 = g.uniform(0, 6.28)
        for f2 in np.linspace(.25, 1., g.integers(4, 7)):
            j = max(1, int(f2 * (len(p1) - 1))); az2 += 2.4 + g.normal(0, .4)
            p2, r2 = bough(g, p1[j], side(g, p1[j] - p1[j - 1], math.radians(g.uniform(30, 62)), az2), g.uniform(.9, 2.3) * (1.1 - .4 * f2), r1[j] * .6 + .003, .004, .16, .16, .22); parts.append(tube(p2, r2, 6)[:3]); twigs.append(p2)
    return parts, twigs

def forest(seed=4, n=300, far=520):
    g = np.random.default_rng(seed); spots = []; parts = []; twigs = []; sun = math.radians(34)
    while len(spots) < n:
        r = 2.6 + 68 * g.random() ** 1.45; a = g.uniform(0, 6.28); x, y = 2 + r * math.cos(a), r * math.sin(a); t = np.clip(x / 7.5, 0, 1)
        if math.hypot(x - 7.5 * t, y - .3 * t) < 1.5 or any(math.hypot(x - u, y - v) < 1.7 for u, v, _ in spots): continue
        da = (math.atan2(y - LAND[1], x - LAND[0]) - sun + math.pi) % (2 * math.pi) - math.pi
        if abs(da) < .17 and math.hypot(x - LAND[0], y - LAND[1]) < 45: continue                                   # a lane for the low sun
        spots.append((x, y, g.uniform(.16, .46)))
    for i, (x, y, r) in enumerate(spots):                                                                          # the low sun must reach the hollow and the whole branch: a trunk in its way stands a step further left
        d, w = x * math.cos(sun) + y * math.sin(sun), y * math.cos(sun) - x * math.sin(sun)
        if 3 < d < 12 and -1.6 - r < w < r - .1: w = r + .05 + .4 * (i % 3)
        elif 12 <= d < 30 and -3.4 < w < 1.6: w += 1.7 if w > -.9 else -1.7                                        # farther off it is the crown that shades: boughs reach 6 m, so some leaves still dapple the moss
        else: continue
        spots[i] = (d * math.cos(sun) - w * math.sin(sun), d * math.sin(sun) + w * math.cos(sun), r)
    for x, y, r in spots:
        p, t = tree(g, x, y, 11 + r * 26 + g.uniform(-2, 2), r); parts += p; twigs += t
    for i in range(far):                                                                                           # the far wood: trunks only, their crowns come with the plants
        d = g.uniform(62, 170); a = g.uniform(0, 6.28); x, y = 2 + d * math.cos(a), d * math.sin(a); P, R = bough(g, (x, y, float(ground(x, y)) - .4), (g.normal(0, .05), g.normal(0, .05), 1), g.uniform(14, 24), g.uniform(.15, .45), .06, 2.5, .03, .0); parts.append(tube(P, R, 7, (1, 0, 0))[:3]); spots.append((x, y, -1))
    FOREST.update(spots=spots, twigs=twigs); V, F, U = merge(parts); return mesh("wood", V, F, mats.bark("bark_wood", moss=.25), U)

def crown_home(seed=9):
    """The home oak's own boughs, high above the hollow."""
    g = np.random.default_rng(seed); parts = []; twigs = []; az = 1.3
    for zb in np.linspace(3.2, 12, 12):
        az += 2.4 + g.normal(0, .3); d = (math.cos(az), math.sin(az), g.uniform(.25, .7)); r = float(trunk_R(zb)); p1, r1 = bough(g, (r * .5 * d[0], r * .5 * d[1], zb), d, g.uniform(3.5, 6.5), r * .38, .014, .28, .11, .28); parts.append(tube(p1, r1, 10)[:3]); az2 = g.uniform(0, 6.28)
        for f2 in np.linspace(.25, 1., 6):
            j = max(1, int(f2 * (len(p1) - 1))); az2 += 2.4; p2, r2 = bough(g, p1[j], side(g, p1[j] - p1[j - 1], math.radians(g.uniform(30, 60)), az2), g.uniform(1., 2.4), r1[j] * .6 + .003, .004, .16, .16, .2); parts.append(tube(p2, r2, 6)[:3]); twigs.append(p2)
    FOREST["home_twigs"] = twigs; V, F, U = merge(parts); return mesh("home_boughs", V, F, bpy.data.materials["bark_wood"], U)

def roots(seed=6):
    g = np.random.default_rng(seed); parts = []
    for a in (.55, 1.9, 2.9, 4.1, 5.2, -.6):
        L = g.uniform(1.6, 3.2); t = np.linspace(0, 1, 60); a2 = a + .5 * np.sin(t * 3 + a) * t; x = (.45 + L * t) * np.cos(a2); y = (.45 + L * t) * np.sin(a2); r = .11 * (1 - t) ** 1.2 + .012
        parts.append(tube(p3(x, y, ground(x, y) + r * (.55 - 1.5 * t) + .02 * np.sin(t * 9 + a)), r, 14)[:3])
    V, F, U = merge(parts); return mesh("roots", V, F, bpy.data.materials["bark_home"], U)

def log():
    t = np.linspace(0, 1, 160); x = 5.5 + .5 * (t - .5) + .1 * np.sin(t * 5); y = -1.5 + 3.6 * t; r = .15 - .05 * t + .02 * np.exp(-((t - .4) / .03) ** 2); V, F, uv, D = tube(p3(x, y, ground(x, y) + r * .72), r, 40)
    q = p3(np.repeat(t * 12, 40), *(D[:, :2] * 4).T); return mesh("log", V + D * (.012 * (ridged(q, 51, 4) - .45))[:, None], F, mats.bark("bark_log", moss=1.), uv)

def rocks(seed=12):
    g = np.random.default_rng(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1); P = np.array([v.co[:] for v in bm.verts]); F = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); m = mats.rock()
    for i, (x, y, k) in enumerate([(4.9, 1.05, .34), (3.3, -1.1, .22), (6.4, -.5, .5), (2.4, 1.6, .28), (7.5, 2.2, .7), (5.1, -2.3, .4)]):
        Q = P * (1 + .5 * (fbm(P * .9 + 7 * i, 60 + i, 4) - .5))[:, None] * [1.2, 1., .62]
        for nrm in g.normal(0, 1, (5, 3)): nn = unit(nrm); h = Q @ nn - .62; Q = Q - np.outer(np.clip(h, 0, None), nn) * .8           # a few broken faces
        Q = Q * (1 + .06 * (fbm(P * 7, 70 + i, 4) - .5))[:, None]; mesh("rock%d" % i, Q * k + [x, y, float(ground(x, y)) + .12 * k], F, m)

def build():
    ground_mesh(); home_oak(); limb(); forest(); crown_home(); roots(); log(); rocks()
