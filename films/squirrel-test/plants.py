"""Step 2: the plants. Leaves on every tree, fallen leaves, moss, ferns, grass, seedlings, sticks, mushrooms and acorns.
Everything is placed by seeded random numbers with its own size, turn and colour, so nothing repeats as a pattern."""
import bpy, math, numpy as np
from scipy.ndimage import grey_erosion

from world import *
from bl import mesh, gridF, tube, merge, scatter, Mat, link
import shapes, mats, leafart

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
TREE = [8, 9, 10, 8, 11, 9, 10, 8, 2, 10, 9, 11]                                                         # ages of the hanging leaves, one per shoot (see leafart.py)
FLOOR = [1, 4, 7, 2, 6, 5, 0, 4, 4, 1, 2, 6, 5, 7, 0, 3, 4, 2, 1, 6, 7, 5, 2, 4]                        # ages of the fallen ones
def sprays(n=12, seed=20):
    """Leafy shoots: a thin twig with leaves on stalks all round it."""
    g = np.random.default_rng(seed); lm = bpy.data.materials.get("leaf") or leafart.mat("leaf", .42, holes=False); wm = bpy.data.materials["bark_wood"]; out = []
    for k in range(n):
        L = g.uniform(.26, .40); t = np.linspace(0, 1, 9); P = p3(L * t, .03 * np.sin(t * 3 + k), .05 * t * t * g.uniform(-1, 1)); parts = [tube(P, .0035 - .002 * t, 5)[:3]]; hue = [np.zeros(45)]; nl = int(g.integers(11, 17))
        for i in range(nl):
            f = .12 + .88 * (i / nl) ** .8; p = np.array([np.interp(f, t, P[:, j]) for j in range(3)]); az = i * 2.4 + g.uniform(-.4, .4); d = unit(np.array([g.uniform(.2, .9), math.cos(az), math.sin(az) * .6 - .25])); nz = unit(np.array([g.normal(0, .3), g.normal(0, .3), 1.]))
            age = TREE[(k + seed) % 12]; age = age if g.random() < .72 else TREE[(k + seed + int(g.integers(1, 12))) % 12]; V, F, U = leafart.leaf(g, age, 22, 6, g.uniform(.05, .35), g.uniform(-.6, .3), g.uniform(-.1, .4), g.uniform(-.4, .4), .02); parts.append((place(V * g.uniform(.085, .125), frame3(d, nz), p + d * .012), F, U)); hue.append(np.full(len(V), g.random()))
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
    P, X, S = np.concatenate(P), np.concatenate(X), np.concatenate(S); n = len(P); az, el = math.radians(34), math.radians(22); q = (P[:, 2] - 1.42) / math.sin(el); hx, hy = P[:, 0] - q * math.cos(az) * math.cos(el), P[:, 1] - q * math.sin(az) * math.cos(el); k = (hx > .1) & (hx < 3.4) & (np.abs(hy) < .50) & (q > 2.5) & (g.random(n) < .75); mv = np.where(hy > 0, 1., -1.) * g.uniform(.9, 1.7, n) * k; P = P + np.stack([-math.sin(az) * mv, math.cos(az) * mv, 0 * mv], 1)      # three in four shoots that hang in the sun's way to the branch hang a step beside it: light on the paws, some dapple left
    return scatter("canopy", sprays(), P, frame_euler(X, Z + g.normal(0, .35, (n, 3))), S, g.integers(0, 12, n))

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
    ca, sa = math.cos(light_az), math.sin(light_az)
    for i in range(300):                                                                                    # low growth right under the sun. It rises only as far as the sun's line to the landing allows: it shades nothing the squirrel treads on, and the glare gets something to shine through
        d = 6 + 46 * g.random() ** 1.3; w = g.uniform(-.34, .34) * (d + 5); H = min(g.uniform(.45, 1.) * ((d - 1.) * .404 * .93 - .15), 7.)
        if H < .5: continue
        x, y = LAND[0] + d * ca - w * sa, LAND[1] + d * sa + w * ca; H = min(H, (d - 1.) * .404 * .93 - .15 - float(ground(x, y)) + float(ground(*LAND)))
        if H < .5 or any(math.hypot(x - u, y - v) < r_ + .25 for u, v, r_ in shapes.FOREST["spots"] if r_ > 0): continue
        for q in range(int(g.integers(1, 4))):                                                              # one to three stems from one foot
            h_ = H * (1 if q == 0 else g.uniform(.5, .9)); p, rad = shapes.bough(g, (x + g.normal(0, .06), y + g.normal(0, .06), float(ground(x, y)) - .1), (g.normal(0, .22), g.normal(0, .22), 1), h_ * .93, .008 + .005 * h_, .003, .30, .08, .0); parts.append(tube(p, rad, 5, (1, 0, 0))[:3]); m = int(9 + 8 * h_); f = g.uniform(.22, 1., m)
            c = np.stack([np.interp(f * (len(p) - 1), np.arange(len(p)), p[:, j]) for j in range(3)], 1); e = g.normal(0, 1, (m, 3)) * [1, 1, .30]; P.append(c + e * (.20 + .12 * h_) * (1.1 - f)[:, None]); X.append(e + g.normal(0, .4, (m, 3))); S.append(g.uniform(.9, 1.7, m) * (1 + d / 90))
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
    return scatter("limb_leaves", sprays(5, 26), P, frame_euler(X, Z + g.normal(0, .3, (n, 3))), S, g.integers(0, 5, n), sway=(2.4, .62))

def litter(seed=30):
    """Fallen leaves: three rings, thick where it lands, thinning with distance. Each leaf has its own curl, size, turn and colour."""
    g = np.random.default_rng(seed); lm = leafart.mat("litter", .26, 1.25); protos = []
    for k, age in enumerate(FLOOR):                                                                          # the first eight lie flatter: used where the head passes; the old ones are the most crumpled
        c = (.35 if k < 8 else 1.) * (1. if age >= 4 else .55); V, F, U = leafart.leaf(g, age, 46, 10, g.uniform(.05, .30), c * g.uniform(-1.3, 1.5), c * g.uniform(-.9, 1.25), c * g.uniform(-1.1, 1.1), c * g.uniform(.03, .06)); protos.append(mesh("fallen", V - [.5, 0, 0], F, lm, U, dict(hue=np.zeros(len(V)))))
    X, Y, T = [], [], []
    for n, r0, r1, tilt in ((34000, 0, 2.6, .24), (120000, 2.6, 13, .26), (150000, 13, 60, .22)):
        r = np.sqrt(g.uniform(r0 * r0, r1 * r1, n)); a = g.uniform(0, 6.28, n); X.append(LAND[0] + r * np.cos(a)); Y.append(LAND[1] + r * np.sin(a)); T.append(np.full(n, tilt))
    x, y, tilt = map(np.concatenate, (X, Y, T)); keep = (np.hypot(x, y) > .50) & (fbm(p3(x * .35, y * .35), 91, 3) + .25 * np.exp(-np.hypot(x - LAND[0], y - LAND[1]) / 3) > .40); x, y, tilt = x[keep], y[keep], tilt[keep]; n = len(x)
    m = 1500; ex = g.uniform(LAND[0] - .22, ACORN[0] + .22, m); x = np.append(x, ex); y = np.append(y, .5 * (LAND[1] + ACORN[1]) + g.normal(0, .11, m)); tilt = np.append(tilt, np.full(m, .10)); n = len(x)      # more, smaller leaves where the head goes
    import track; E = np.concatenate([track.eye(np.linspace(track.T_LAND - .08, 8, 160))[:, :2], [ACORN]]); dn = np.full(n, 9.); q = np.hypot(x - LAND[0], y - LAND[1]) < 1.; dn[q] = np.sqrt(((np.stack([x[q], y[q]], 1)[:, None] - E[None]) ** 2).sum(2)).min(1); by = 1 - ss(.10, .20, dn); az = math.radians(34); lane = np.zeros(n)
    for cx, cy in np.concatenate([STEPS, [ACORN]]): u_, w_ = (x - cx) * math.cos(az) + (y - cy) * math.sin(az), (y - cy) * math.cos(az) - (x - cx) * math.sin(az); lane = np.maximum(lane, ss(-.06, .0, u_) * (1 - ss(.22, .40, u_)) * (1 - ss(.035, .07, np.abs(w_))))
    by = np.maximum(by, .92 * lane); tilt = tilt * (1 - .75 * by)      # none stands up in front of the lens
    N = unit(gnormal(x, y) + g.normal(0, 1, (n, 3)) * tilt[:, None] * [1, 1, .3]); sc = g.uniform(.06, .115, n) * np.where(np.hypot(x - LAND[0], y - LAND[1]) > 13, 1.5, 1) * (1 - .48 * by)
    wm = leafart.mat("litter_wet", .06, .64, False, .6); wet = []                                          # the dark, damp layer below
    for k in range(10): V, F, U = leafart.leaf(g, (5, 4, 7, 2, 5)[k % 5], 24, 6, .05, g.uniform(-.15, .3), g.uniform(-.1, .2), g.uniform(-.2, .2), .02); wet.append(mesh("wet", V - [.5, 0, 0], F, wm, U, dict(hue=np.zeros(len(V)))))
    m = 30000; r = np.sqrt(g.uniform(0, 3.2 ** 2, m)); a = g.uniform(0, 6.28, m); wx, wy = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a); WP, WE, WS, WI = p3(wx, wy, ground(wx, wy) + g.uniform(.0, .006, m)), normal_euler(unit(gnormal(wx, wy) + g.normal(0, .10, (m, 3))), g.uniform(0, 6.28, m)), g.uniform(.07, .115, m), g.integers(0, 10, m)
    m = 26; s = np.linspace(.75, 3.3, m) + g.uniform(-.04, .04, m); ph = np.where(np.arange(m) % 2, 1, -1) * g.uniform(.10, .95, m); ax = limb_axis(s); T_ = unit(limb_axis(s + .01) - ax); A_ = unit(np.cross(T_, Z)); side = lambda: np.cross(A_, T_) * np.cos(ph)[:, None] + A_ * np.sin(ph)[:, None]; D = side(); caught = []      # a few leaves caught on the branch
    import paws; feet = np.array([e[2] for sd in (1, -1) for e in paws.events(sd) if e[5] in ("moss", "tip")]); hit = np.sqrt((((ax + D * limb_r(s)[:, None])[:, None] - feet[None]) ** 2).sum(2)).min(1) < .046; ph = np.where(hit, np.sign(ph) * np.maximum(np.abs(ph), .90), ph); D = side()      # where a hand comes down the leaf has slid off to the side
    for age in (1, 10, 0, 11, 4, 9, 5): V, F, U = leafart.leaf(g, age, 40, 8, .15, g.uniform(-.8, -.2), g.uniform(-.5, -.1), g.uniform(-.5, .5), .04); caught.append(mesh("caught", V - [.5, 0, 0], F, lm, U, dict(hue=np.zeros(len(V)))))
    scatter("limb_fallen", caught, ax + D * (limb_r(s) + limb_disp(s, ph) + .0045)[:, None], normal_euler(D + g.normal(0, .12, (m, 3)), g.uniform(0, 6.28, m)), g.uniform(.035, .062, m), g.integers(0, 7, m))
    P = p3(x, y, ground(x, y) + g.uniform(.002, .020, n) * (1 - .5 * by)); eul = normal_euler(N, g.uniform(0, 6.28, n)); ix = np.where(by > .05, g.integers(0, 8, n), g.integers(0, 24, n))
    k = len(STEPS); yaw = np.array([.5, -.7, 2.3, -2.6, 1.1, -1.5]); at = p3(STEPS[:, 0] + .031, STEPS[:, 1] * 1.04 - .04 * np.repeat([LAND[1], LAND[1], ACORN[1]], 2) + [0, 0, 0, 0, .004, -.012], ground(STEPS[:, 0], STEPS[:, 1]) + .050); lie = normal_euler(np.tile([[.05, 0, 1.]], (k, 1)), yaw); size = np.array([.108, .104, .100, .108, .118, .118]); wm2 = leafart.mat("litter_wide", .28, 1.55, "all", 0., .0010, .8); gw = np.random.default_rng(36)
    for j, age in enumerate(WIDE):                                                                          # under every hand that comes down lies a wide leaf of its own: fingers and claws stand out on it. Flat where the palm lands, curled, folded and ribbed everywhere else
        V, F, U = leafart.leaf(gw, age, 84, 24, gw.uniform(.07, .14), gw.uniform(.18, .34), gw.uniform(.16, .32), gw.uniform(-.35, .35), gw.uniform(.028, .042), rib=.0085); protos.append(mesh("fallen", laid(V - [.5, 0, 0], at[j], lie[j], size[j], *STEPS[j]), F, wm2, U, dict(hue=np.full(len(V), gw.random()))))
    P = np.concatenate([P, at]); eul = np.concatenate([eul, lie]); sc = np.append(sc, size); ix = np.append(ix, 24 + np.arange(k))
    nw = len(WP); P = press(np.concatenate([WP, P]), np.concatenate([WE, eul]), np.append(WS, sc), np.append(WI + len(protos), ix), protos + wet, k); scatter("litter_wet", wet, P[:nw], WE, WS, WI)              # both layers are pressed down together
    F = cover(P, np.concatenate([WE, eul]), np.append(WS, sc), np.append(WI + len(protos), ix), protos + wet, k); scatter("litter_fill", [bpy.data.objects.new("fill", q.data) for q in protos[:8]], *F)
    return scatter("litter", protos, P[nw:], eul, sc, ix)
WIDE = (13, 14, 12, 14, 12, 13)                                                                             # which painted leaf lies under which footfall (landing, hop, at the nut; left then right)
def laid(V, at, eul, size, x, y):
    """A wide leaf (unit length, V) pressed flat under the hand that lands at x, y and under the acorn; further out it keeps its curl."""
    W = size * V @ turned(eul).T + at; e = np.hypot((W[:, 0] - x - .0155) / .0245, (W[:, 1] - y) / .0175); z0 = np.median(V[e < 1, 2]); V = V.copy(); V[:, 2] = z0 + (V[:, 2] - z0) * ss(1., 2.3, e) * ss(.012, .032, np.hypot(W[:, 0] - ACORN[0], W[:, 1] - ACORN[1])); return V
def cover(P, eul, sc, ix, protos, top, seed=33, D=.0015):
    """Whole leaves pressed down leave holes: some end up under the soil. Every bare spot around the landing gets leaves of its own, lying on the soil, tucked under the bright ones, never over a hand's place or the acorn's. Then a few small ones that fell later are laid across the wide leaves."""
    from scipy.ndimage import distance_transform_edt
    g = np.random.default_rng(seed); lo, hi = STEPS.min(0) - .22, np.maximum(STEPS.max(0), ACORN) + [.30, .26]; nx, ny = np.ceil((hi - lo) / D).astype(int); X, Y = lo[:, None, None] + (np.indices((nx, ny)) + .5) * D; G = ground(X, Y); H = np.full((nx, ny), -9.); mesh_ = {}; out = []; n = len(P)
    t = (np.arange(4) + .5) / 4; a, b = [q.ravel() for q in np.meshgrid(t, t)]; W = np.stack([(1 - a) * (1 - b), a * (1 - b), a * b, (1 - a) * b], 1)
    def pts(k, e, size, at):
        if k not in mesh_: me = protos[k].data; V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", V); F = np.zeros(len(me.polygons) * 4, np.int32); me.polygons.foreach_get("vertices", F); mesh_[k] = np.einsum("kq,nqd->nkd", W, V.reshape(-1, 3)[F.reshape(-1, 4)]).reshape(-1, 3)
        v = size * mesh_[k] @ turned(e).T + at; i = ((v[:, :2] - lo) / D).astype(int); ok = ((v[:, :2] > lo) & (i < [nx, ny])).all(1); return v[ok], tuple(i[ok].T), ok.all()
    under = np.hypot(X - ACORN[0], Y - ACORN[1]) < .010
    for x, y in STEPS: under |= ((X - x - .0155) / .0245) ** 2 + ((Y - y) / .0175) ** 2 < 1
    hand = np.hypot(X - ACORN[0], Y - ACORN[1]) < .018
    for x, y in STEPS: hand |= ((X - x - .0175) / .0300) ** 2 + ((Y - y) / .0225) ** 2 < 1
    for q in np.nonzero(((P[:, :2] > lo - .09) & (P[:, :2] < hi + .09)).all(1))[0]:
        v, i, _ = pts(int(ix[q]), eul[q], sc[q], P[q]); np.maximum.at(H, i, v[:, 2])
        if q >= n - top: under[i] = True
    skip = np.zeros((nx, ny), bool)
    for _ in range(140):
        bare = (H < G + .0004) & ~skip; d = distance_transform_edt(bare); c = np.unravel_index(d.argmax(), d.shape); best = None
        if d[c] < 1.2: break                                                                                 # nothing wider than about 3 mm is left
        for j in range(70):                                                                                  # a full-size leaf if one fits, else a small one
            if j == 40 and best and best[0]: break
            k, e, size, at = int(g.integers(0, 8)), normal_euler(unit(np.array([[g.normal(0, .09), g.normal(0, .09), 1.]])), g.uniform(0, 6.28, 1))[0], g.uniform(.048, .085) if j < 40 else g.uniform(.020, .045), np.array([X[c] + g.normal(0, .012), Y[c] + g.normal(0, .012), 0.]) if j < 40 else np.array([X[c] + g.normal(0, .005), Y[c] + g.normal(0, .005), 0.]); v, i, inside = pts(k, e, size, at)
            if not inside: continue
            z = float((G[i] + .0012 - v[:, 2]).max())
            if (under[i] & (v[:, 2] + z > np.where(H[i] < G[i] + .0004, G[i] + .008, H[i] - .0006))).any(): continue
            m = np.zeros((nx, ny), bool); m[i] = True; w = int((m & bare).sum())
            if best is None or w > best[0]: best = (w, k, e, size, at + [0, 0, z], i, v[:, 2] + z)
        if best is None or best[0] == 0: skip[np.hypot(X - X[c], Y - Y[c]) < .003] = True; continue
        out.append(best[1:5]); np.maximum.at(H, best[5], best[6]); b = BED; j = ((np.stack([X[best[5]], Y[best[5]]], 1) - b["lo"]) / b["D"]).astype(int); ok = ((j >= 0) & (j < b["H"].shape)).all(1); np.maximum.at(b["H"], tuple(j[ok].T), best[6][ok])
    filled = len(out)
    for q in range(n - top, n):
        vw, iw, _ = pts(int(ix[q]), eul[q], sc[q], P[q]); own = np.zeros((nx, ny), bool); own[iw] = True; done = 0
        for _ in range(400):
            if done == 5: break
            k, size, c = int(g.choice([0, 0, 1, 1, 2, 3, 3, 6, 7])), g.uniform(.022, .046), vw[g.integers(len(vw)), :2]; e = normal_euler(unit(np.array([[g.normal(0, .14), g.normal(0, .14), 1.]])), g.uniform(0, 6.28, 1))[0]; v, i, inside = pts(k, e, size, np.array([*c, 0.]))
            if not inside or hand[i].any(): continue
            m = np.zeros((nx, ny), bool); m[i] = True; z = float((H[i] - v[:, 2]).max()) + .0004
            if (m & own).sum() < .4 * m.sum() or float(np.mean(v[:, 2] + z - H[i])) > .0050: continue                         # mostly on the wide leaf, and lying on it, not standing off
            out.append((k, e, size, np.array([*c, z]))); np.maximum.at(H, i, v[:, 2] + z); b = BED; j = ((np.stack([X[i], Y[i]], 1) - b["lo"]) / b["D"]).astype(int); ok = ((j >= 0) & (j < b["H"].shape)).all(1); np.maximum.at(b["H"], tuple(j[ok].T), (v[:, 2] + z)[ok]); done += 1
    print("litter: %d leaves laid over bare spots, %d small ones across the wide leaves" % (filled, len(out) - filled), flush=True); k, e, size, at = zip(*out); return np.array(at), np.array(e), np.array(size), np.array(k)
def turned(e): (a, b, c) = e; ca, sa, cb, sb, cc, sc_ = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c); return np.array([[cc * cb, cc * sb * sa - sc_ * ca, cc * sb * ca + sc_ * sa], [sc_ * cb, sc_ * sb * sa + cc * ca, sc_ * sb * ca - cc * sa], [-sb, cb * sa, cb * ca]])
def press(P, eul, sc, ix, protos, top=0, D=.0015):
    """Where a paw will stand, the leaves are pressed down flat under it, the last `top` of them (one per footfall) on top; the acorn lies in its own dent; BED then holds the height of the leaf bed there, so palms and claws can rest on it. After soil.py of the public squirrel film."""
    lo, hi = np.array([STEPS[:, 0].min() - .05, STEPS[:, 1].min() - .05]), np.array([STEPS[:, 0].max() + .07, STEPS[:, 1].max() + .05]); nx, ny = np.ceil((hi - lo) / D).astype(int); near = np.nonzero(((P[:, :2] > lo - .09) & (P[:, :2] < hi + .09)).all(1))[0]; mesh_ = {}
    turn = turned
    t = (np.arange(4) + .5) / 4; a, b = [q.ravel() for q in np.meshgrid(t, t)]; W = np.stack([(1 - a) * (1 - b), a * (1 - b), a * b, (1 - a) * b], 1); pts = []
    for q in near:
        k = int(ix[q])
        if k not in mesh_: me = protos[k].data; V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", V); F = np.zeros(len(me.polygons) * 4, np.int32); me.polygons.foreach_get("vertices", F); mesh_[k] = np.einsum("kq,nqd->nkd", W, V.reshape(-1, 3)[F.reshape(-1, 4)]).reshape(-1, 3)
        pts.append(sc[q] * mesh_[k] @ turn(eul[q]).T + P[q])
    def raster(): H = np.full((nx, ny), -9.); [np.maximum.at(H, tuple(np.clip(((v[:, :2] - lo) / D).astype(int), 0, [nx - 1, ny - 1]).T), v[:, 2]) for v in pts]; return np.where(H < -5, ground(*(lo[:, None] + (np.indices((nx, ny)).reshape(2, -1) + .5) * D)).reshape(nx, ny), H)
    hero = pts[len(pts) - top:]; pts = pts[:len(pts) - top]; H = raster(); P = P.copy(); BED["paw"] = []; last = len(P) - top
    for j, (x, y) in enumerate(STEPS):                                                                                      # one footfall: palm and spread fingers cover about 45 x 31 mm
        f = lambda v: ((v[:, 0] - x - .0155) / .0225) ** 2 + ((v[:, 1] - y) / .0155) ** 2 < 1; c = lo[:, None] + (np.indices((nx, ny)).reshape(2, -1) + .5) * D; h = float(np.clip(np.percentile(H.ravel()[f(c.T)], 45) - ground(x, y), .012, .030)) + float(ground(x, y)); BED["paw"].append(h)
        for q, v in zip(near, pts):
            m = f(v)
            if m.any(): e = float(v[m, 2].max()) - (h - .0024); e = max(e, 0.); v[:, 2] -= e; P[q, 2] -= e
        if top:                                                                                              # the bright leaf: whole on top, everything else slides under it
            v = hero[j]; e = float(v[f(v), 2].max()) - (h - .0005); v[:, 2] -= e; P[last + j, 2] -= e; at = lambda w: tuple(np.clip(((w[:, :2] - lo) / D).astype(int), 0, [nx - 1, ny - 1]).T); own = np.full((nx, ny), 9.); np.minimum.at(own, at(v), v[:, 2]); own = grey_erosion(own, 5)
            for q, w in zip(near, pts): e = max(float((w[:, 2] - own[at(w)]).max()) + .0010, 0.); w[:, 2] -= e; P[q, 2] -= e
    H = raster(); c = lo[:, None] + (np.indices((nx, ny)).reshape(2, -1) + .5) * D; f = lambda x, y, r: np.hypot(x - ACORN[0], y - ACORN[1]) < r; g0 = float(ground(*ACORN)); h = float(np.clip(np.percentile(H.ravel()[f(*c, .013)], 40) - g0, .010, .026)) + g0;                                  # the acorn lies in its own small dent, or on the edge of a bright leaf if one reaches under it
    for q, v in zip(list(near), pts):
        m = f(v[:, 0], v[:, 1], .0135)
        if m.any(): e = max(float(v[m, 2].max()) - h, 0.); v[:, 2] -= e; P[q, 2] -= e
    BED["nut"] = max([h] + [float(v[f(v[:, 0], v[:, 1], .011), 2].max(initial=-9)) for v in hero]) + .0068; pts = pts + hero      # 5 mm deep among them, so their edges cover its underside: balanced on top it looked as if it hovered
    BED.update(H=raster(), lo=lo, D=D); return P

# ---------------------------------------------------------------- moss
def moss_mat():
    m = Mat("moss"); r = m.math("FRACT", m.math("ADD", m.n("ShaderNodeObjectInfo", None, "Random"), m.attr("own"))); wp = m.n("ShaderNodeNewGeometry", None, "Position"); patchy = m.noise(wp, 22., 3, .6); r = m.math("ADD", m.math("MULTIPLY", r, .45), m.math("MULTIPLY", m.step(patchy, .30, .72), .55))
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
def cushions(T, seed=44, R=.0092):
    """The same tufts, 370 (or 170) at a time, grown together into cushions 18 mm wide: as many stems as single tufts, but a hundredth of the objects, so a frame starts and renders much faster."""
    g = np.random.default_rng(seed); shp = []; mm = T[0].data.materials[0]; out = []
    for o in T: V = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", V); F = np.zeros(len(o.data.polygons) * 4, np.int32); o.data.polygons.foreach_get("vertices", F); q = np.zeros(len(V) // 3, np.float32); o.data.attributes["tip"].data.foreach_get("value", q); shp.append((V.reshape(-1, 3), F.reshape(-1, 4), q))
    A, FF, TT = np.stack([q[0] for q in shp]), shp[0][1], shp[0][2]                                            # every tuft has the same faces
    for k in range(18):
        n = 370 if k < 12 else 170; i = np.arange(n); r = R * (g.random(n) ** .62); a = i * 2.39996 + g.normal(0, .4, n); w = g.integers(0, len(T), n); sc = g.uniform(.0032, .0062, n) * (1.12 - .35 * (r / R) ** 2); y = g.uniform(0, 6.28, n); c, s_ = np.cos(y), np.sin(y); lean = g.normal(0, .22, (n, 2)) + np.stack([np.cos(a), np.sin(a)], 1) * (.35 * r / R)[:, None]
        V = A[w] * sc[:, None, None]; V = np.stack([V[..., 0] * c[:, None] - V[..., 1] * s_[:, None], V[..., 0] * s_[:, None] + V[..., 1] * c[:, None], V[..., 2]], -1); V[..., :2] += lean[:, None] * V[..., 2:]; V += p3(r * np.cos(a), r * np.sin(a), -r * r / .28)[:, None]
        out.append(mesh("cushion", V.reshape(-1, 3), (FF[None] + (i * A.shape[1])[:, None, None]).reshape(-1, 4), mm, None, dict(tip=np.tile(TT, n), own=np.repeat(g.random(n), A.shape[1])), smooth=False))
    return out
def limb_skin(s, ph):
    """Point on the branch (moss cushions, ridges and all) and its true outward normal."""
    def at(s, ph): a = limb_axis(s); T = unit(limb_axis(s + .01) - a); A = unit(np.cross(T, Z)); return a + (np.cross(A, T) * np.cos(ph)[:, None] + A * np.sin(ph)[:, None]) * (limb_r(s) + limb_disp(s, ph))[:, None]
    r = limb_r(s); e = .0055; q = [at(s + e, ph), at(s - e, ph), at(s, ph + e / r), at(s, ph - e / r)]; return (sum(q) + at(s, ph)) / 5, unit(np.cross(q[2] - q[3], q[0] - q[1]))
def moss_fill(Q, D, ph, size, seed=46, R=.0092):
    """Closes every hole on top of the branch: small cushions (places Q, normals D, angle ph, size) are added until no spot is further from a cushion than that cushion is wide. No bare bark where the run goes."""
    from scipy.spatial import cKDTree; g = np.random.default_rng(seed); a, b = [q.ravel() for q in np.meshgrid(np.arange(.44, 3.45, .003), np.linspace(-1.25, 1.25, 54), indexing="ij")]; k = np.abs(b) < 1.25 - .5 * ss(3.1, 3.45, a); a, b = a[k], b[k]; C, N = limb_skin(a, b)
    for _ in range(9):
        d, j = cKDTree(Q).query(C, k=8); i = np.nonzero((d > .74 * R * size[j]).all(1))[0]
        if not len(i): break
        p = g.random(len(i)); nb = cKDTree(C[i]).query_ball_point(C[i], .0055); i = i[[p[q] == p[w].max() for q, w in enumerate(nb)]]                  # of all bare spots close together the one with the highest lot is planted
        Q, D, ph, size = np.concatenate([Q, C[i]]), np.concatenate([D, N[i]]), np.concatenate([ph, b[i]]), np.concatenate([size, g.uniform(.60, .86, len(i))])
    return Q, D, ph, size
def moss(seed=42):
    g = np.random.default_rng(seed); P, N = [], []; T = tufts()
    # the branch: a jittered net of cushions, dense on top, thinner down the flanks
    L = []; s = .30
    while s < 3.84: r = float(limb_r(s)); m = max(int(2 * np.pi * r / .0100), 6); L.append(np.stack([s + g.uniform(-.0045, .0045, m), (np.arange(m) + g.uniform(-.45, .45, m)) * 2 * np.pi / m - np.pi], 1)); s += .0100
    s, ph = np.concatenate(L).T; k = (fbm(p3(s * 3.2, ph * 1.6, 0), 71, 4) + .46 * np.cos(ph) > .56 + .45 * ss(3.0, 3.6, s)) & (g.random(len(s)) < 1.9 * np.exp(-.5 * (ph / .95) ** 2)); s, ph = s[k], ph[k]; Q, D = limb_skin(s, ph); size = .52 + 1.36 * fbm(Q * 9., 79, 2) ** 1.5; Q, D, ph, size = moss_fill(Q, D, ph, size); n = len(ph)
    import paws; feet = np.array([e[2] + e[4] * .016 for sd in (1, -1) for e in paws.events(sd) if e[5] == "moss"]); press_ = 1 - .30 * np.exp(-(np.linalg.norm(Q[:, None] - feet[None], axis=2).min(1) / .017) ** 4)          # its daily path: pressed down where the hands always land, never down to the bark
    scatter("moss_limb", cushions(T), Q - D * (.0018 * press_ ** 3)[:, None], normal_euler(D + g.normal(0, .10, (n, 3)), g.uniform(0, 6.28, n)), size * press_, np.where(g.random(n) < 1.7 * np.exp(-.5 * (ph / .95) ** 2) - .35, g.integers(0, 12, n), g.integers(12, 18, n)))
    # the fallen log, the ground, the foot of the home oak: single tufts
    n = 90000; t = g.uniform(0, 1, n); ph = g.normal(0, .8, n); lg = lambda t: p3(5.5 + .5 * (t - .5) + .1 * np.sin(t * 5), -1.5 + 3.6 * t, ground(5.5 + .5 * (t - .5) + .1 * np.sin(t * 5), -1.5 + 3.6 * t) + (.15 - .05 * t) * .72); a = lg(t); T_ = unit(lg(t + .01) - a); A = unit(np.cross(T_, Z)); D = np.cross(A, T_) * np.cos(ph)[:, None] + A * np.sin(ph)[:, None]; k = fbm(p3(t * 3.2, ph * 1.6, 0), 73, 4) + .46 * np.cos(ph) > .50; P.append((a + D * (.148 - .05 * t)[:, None])[k]); N.append(D[k])
    n = 260000; r = np.sqrt(g.uniform(.01, 14 ** 2, n)); a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a); k = fbm(p3(x * .9, y * .9), 75, 4) > .60; P.append(p3(x, y, ground(x, y) - .002)[k]); N.append(gnormal(x, y)[k])
    n = 70000; a = g.uniform(0, 6.28, n); z = g.uniform(0, 1., n) ** 1.6 * 1.3; rr = trunk_R(z); k = fbm(p3(np.cos(a) * 2, np.sin(a) * 2, z * 2), 77, 3) - .25 * z > .42; P.append(p3((rr + .012) * np.cos(a), (rr + .012) * np.sin(a), z + ground(0, 0) - .05)[k]); N.append(unit(p3(np.cos(a), np.sin(a), .5 + 0 * a))[k])
    # round the mouth of the hollow: moss climbs from the branch onto the lower lip, but not where the hands stand
    for nm in ("den", "home_oak"):
        me = bpy.data.objects[nm].data; V = np.zeros(len(me.vertices) * 3, np.float32); D = V.copy(); me.vertices.foreach_get("co", V); me.vertices.foreach_get("normal", D); V, D = V.reshape(-1, 3), D.reshape(-1, 3); used = np.zeros(len(V), bool); F = np.zeros(len(me.polygons) * 4, np.int32); me.polygons.foreach_get("vertices", F); used[F] = True; i = np.nonzero(used & (V[:, 0] > .375) & (np.abs(V[:, 1]) < .20) & (V[:, 2] > 1.34) & (V[:, 2] < 1.60) & (V[:, 0] < .46))[0]; q = V[i]
        k = fbm(q * [30, 30, 24], 73, 4) + .15 * ss(1.50, 1.42, q[:, 2]) + .10 * D[i, 2] - .22 * ss(1.50, 1.58, q[:, 2]) - .5 * (np.minimum(np.abs(q[:, 1] - RIM[0, 1]), np.abs(q[:, 1] - RIM[1, 1])) < .021) * (q[:, 2] > 1.425) > .60; i = i[k & (g.random(len(i)) < (.10 if nm == "den" else np.where(np.abs(np.arctan2(q[:, 1], q[:, 0])) < .30, .18, .45)))]; P.append(V[i]); N.append(D[i])
    big = [np.ones(sum(map(len, P)))]; gt = np.random.default_rng(48); n = 5200; s = gt.uniform(3.16, 3.85, n); ph = gt.uniform(-np.pi, np.pi, n); Q, D = limb_skin(s, ph); k = (np.abs(ph) > 1.0) & (fbm(Q * 26., 74, 3) + .12 * ss(3.3, 3.6, s) > .44); P.append(Q[k] - D[k] * .0012); N.append(D[k]); big.append(np.full(int(k.sum()), 1.15))      # seen from below in the leap: the tip is green all round, no bare grooved bark
    for i in range(6):                                                                                       # the stones: thick on top, thinning down their sides, bigger tufts on the far ones
        me = bpy.data.objects["rock%d" % i].data; V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3); F = np.zeros(len(me.polygons) * 3, np.int32); me.polygons.foreach_get("vertices", F); F = F.reshape(-1, 3); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; Nf = np.cross(b - a, c - a); ar = np.linalg.norm(Nf, axis=1); Nf = Nf / ar[:, None]
        x_, y_ = V[:, 0].mean(), V[:, 1].mean(); w = 1.5 if math.hypot(x_ - LAND[0], y_ - LAND[1]) < 1.6 else 2.4; m = int(ar.sum() / 2 / (6.4e-5 * w * w) * 2.); q = np.searchsorted(np.cumsum(ar), gt.random(m) * ar.sum()); u = gt.random((m, 2)); fl = u.sum(1) > 1; u[fl] = 1 - u[fl]; p = a[q] + (b[q] - a[q]) * u[:, :1] + (c[q] - a[q]) * u[:, 1:]; k = (fbm(p * 4.2, 76 + i, 4) + .42 * Nf[q, 2] > .66) & (p[:, 2] > ground(p[:, 0], p[:, 1])); P.append(p[k]); N.append(Nf[q][k]); big.append(np.full(int(k.sum()), w))
    big = np.concatenate(big); P, N = np.concatenate(P), np.concatenate(N); n = len(P); return scatter("moss", T, P, normal_euler(N + g.normal(0, .25, (n, 3)), g.uniform(0, 6.28, n)), big * g.uniform(.0032, .0062, n) * (.40 + 1.05 * fbm(P * 9., 79, 2) ** 1.5), g.integers(0, 14, n))

# ---------------------------------------------------------------- undergrowth
def green(name, a, b, c, trans=.35, old=None):
    m = Mat(name); r = m.n("ShaderNodeObjectInfo", None, "Random"); col = m.ramp(r, [(0, a), (.5, b), (.86, c)] + [(.9, old or c), (1, old or c)]); col = m.mix(m.math("MULTIPLY", m.step(m.noise(m.coord(), 5., 3, .6), .58, .74), .7 if old else 0.), col, (*(old or c), 1)); col = m.mix(m.math("MULTIPLY", m.noise(m.coord(), 30., 4, .6), .5), col, m.n("ShaderNodeHueSaturation", {"Color": col, "Value": .5}))
    d = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .68, "Specular IOR Level": .04}); return m.out(m.n("ShaderNodeMixShader", {0: trans, 1: d, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": col})}))
def fern_mat():
    """Green in summer, yellowing from the tips, a few fronds already bronze; the light shines through."""
    m = Mat("fern"); k = m.math("ADD", m.math("MULTIPLY", m.n("ShaderNodeObjectInfo", None, "Random"), .8), m.math("MULTIPLY", m.attr("tint"), .2)); col = m.ramp(k, [(0, (.018, .066, .010)), (.40, (.034, .098, .012)), (.66, (.062, .130, .015)), (.80, (.115, .135, .018)), (.90, (.165, .105, .020)), (1, (.135, .055, .016))])
    col = m.mix(m.math("MULTIPLY", m.step(m.math("ADD", m.attr("tip"), m.math("MULTIPLY", m.noise(m.coord(), 9., 3, .6), .5)), .98, 1.34), .8), col, (.170, .100, .022, 1)); hsv = lambda q, h, s_, v: m.n("ShaderNodeHueSaturation", {"Color": q, "Hue": h, "Saturation": s_, "Value": v}); col = hsv(col, .5, 1., m.math("ADD", .72, m.math("MULTIPLY", m.attr("tint"), .56)))
    p = m.n("ShaderNodeMixShader", {0: .10, 1: m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .6, "Specular IOR Level": 0.}), 2: m.n("ShaderNodeBsdfGlossy", {"Color": hsv(col, .5, .92, 2.6), "Roughness": .5})})      # its shine is green too: a clear varnish turns the fronds white under a sun this low
    return m.out(m.n("ShaderNodeMixShader", {0: .42, 1: p, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": hsv(col, .492, 1.08, 1.60)})}))
def ferns(seed=50):
    """Ferns: fronds that rise in a vase and arch over, twice divided into leaflets, each leaflet folded along its middle.
    Built like geo_floor.fern of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md); ours is a slimmer kind with more, pointed leaflets, autumn colours, some fronds broken over."""
    g = np.random.default_rng(seed); fm = fern_mat(); protos = []
    for q in range(8):
        n = 48; f = np.linspace(0, 1, n); th = np.radians(6 + (74 + 9 * q) * f ** 1.35 + (38 * ss(.52, .60, f) if q == 6 else 0)); d = np.stack([np.sin(th), .12 * np.sin(3 * f + 1.7 * q) * f, np.cos(th)], -1); P = np.cumsum(d, 0) / n; T = unit(np.gradient(P, axis=0)); V0, F0, _, _ = tube(P, np.linspace(.0050, .0007, n), 5, (0, 1, 0)); V, F, tint, tip, o = [V0], [F0], [np.full(len(V0), .8)], [np.zeros(len(V0))], len(V0)
        for fi in np.linspace(.16, .988, 36):
            j = fi * (n - 1); j0 = min(int(j), n - 2); c = P[j0] + (P[j0 + 1] - P[j0]) * (j - j0); t = T[j0]; u = (fi - .16) / .828; Lp = .190 * np.sin(np.pi * (.20 + .80 * u) ** .86) ** .85 * (1 - .15 * u) + .004; nup = unit(np.cross(t, [0, 1., 0])); nup = nup if nup[2] >= 0 or t[2] < 0 else -nup
            for sd in (1, -1):
                if g.random() < .025: continue                                                              # one torn off here and there
                L = Lp * g.uniform(.9, 1.08); ax = unit(np.array([0, sd, 0.]) + t * (.30 + .45 * u) + g.normal(0, .06, 3)); m = max(4, int(20 * L / .19)); s_ = np.linspace(.04, 1, m); lat = unit(np.cross(ax, nup)); C0 = c + ax * (s_ * L)[:, None] - nup * (.26 * L * s_ ** 2)[:, None]; w = L * .200 * (1 - s_ ** 1.7 * .90) + .0009; h = L / m * .46; tn = g.random()
                for k in (1, -1): dr = unit(lat * k + ax * .42); e = C0 + dr * w[:, None] - nup * (.22 * w)[:, None]; mid = C0 + dr * (.58 * w)[:, None] + nup * (.05 * w)[:, None]; V.append(np.stack([C0 - ax * h * .9, mid - ax * h, e + ax * h * .25, C0 + ax * h * .95 + dr * (.30 * w)[:, None]], 1).reshape(-1, 3)); F.append(np.arange(4 * m).reshape(-1, 4) + o); o += 4 * m; tint.append(np.full(4 * m, tn)); tip.append(np.repeat(.55 * u + .45 * s_, 4))
        protos.append(mesh("frond", np.concatenate(V), np.concatenate(F), fm, None, dict(tint=np.concatenate(tint), tip=np.concatenate(tip)), smooth=False))
    P, E, S, I = [], [], [], []; spots = [(4.75, .80, .52), (3.55, -.80, .50), (5.05, -.50, .46), (3.2, .95, .52), (4.4, -1.3, .60), (5.6, .5, .56), (5.35, 1.15, .60), (5.9, -.35, .58), (1.55, -.95, .74), (2.25, -1.30, .82), (2.85, -.85, .66), (1.75, 1.05, .78), (2.70, 1.40, .84), (3.75, -1.15, .70), (1.05, -1.45, .80)]
    while len(spots) < 125:
        r = 1.2 + 22 * g.random() ** 1.5; a = g.uniform(0, 6.28); x, y = LAND[0] + r * math.cos(a), LAND[1] + r * math.sin(a)
        if abs(y - .1) > .7 or x < 0 or x > 6: spots.append((x, y, g.uniform(.30, 1.0)))
    for x, y, k in spots:
        m = int(g.integers(7, 12)); a0 = g.uniform(0, 6.28)
        for j in range(m): a = a0 + j * 2.39996 + g.uniform(-.25, .25); P.append((x + .02 * math.cos(a), y + .02 * math.sin(a), float(ground(x, y)) - .01)); E.append((g.normal(0, .12), g.uniform(-.24, .34), a)); S.append(k * g.uniform(.66, 1.12)); I.append(g.integers(0, 8))
    return scatter("ferns", protos, np.array(P), np.array(E), np.array(S), np.array(I), sway=(1.3, .38))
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
def curve2(K, n):
    """Smooth line through the profile points K [(radius, height)]."""
    from scipy.interpolate import PchipInterpolator
    K = np.array(K, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]); q = np.linspace(0, d[-1], n); return np.stack([PchipInterpolator(d, K[:, i])(q) for i in range(2)], 1)
NUTLINE = lambda R=.0080, L=.0214: curve2([(1e-6, .53 * L), (.05 * R, .525 * L), (.11 * R, .500 * L), (.32 * R, .462 * L), (.70 * R, .365 * L), (.94 * R, .20 * L), (R, .02 * L), (.98 * R, -.14 * L), (.82 * R, -.32 * L), (.4 * R, -.42 * L), (1e-6, -.43 * L)], 110)
CUPLINE = lambda: curve2([(1e-6, -.0101), (.0036, -.0099), (.0074, -.0080), (.0092, -.0048), (.0095, -.0026), (.0089, -.0021), (.0082, -.0027), (.0078, -.0060)], 200)
def acorn_outline():
    """(radius, height) of the whole acorn from the bottom of the cup to the tip, for the hands that close on it."""
    c, n = CUPLINE(), NUTLINE(); q = np.concatenate([c[:np.argmax(c[:, 1])], n[n[:, 1] > -.0020][::-1]]); return np.stack([np.interp(z := np.linspace(q[0, 1], q[-1, 1], 220), q[:, 1], q[:, 0]), z], 1)
def acorn_mesh(name, cup=True, nut=True, R=.0080, L=.0214, scales=150, fine=1.):
    """Acorn about 2 cm long, its axis along +x, tip forward. A round, streaked nut in a cup of pointed scales that overlap like roof tiles in a sunflower spiral, no two alike, a few worn off, and a short stalk.
    Shape and materials after geo_floor.acorn and mats.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md); ours is plumper and has a flatter cup; dark enough to stay brown in full sun."""
    nm, cm = bpy.data.materials.get("nut"), bpy.data.materials.get("cup"); k = R / .0080
    if not nm:
        m = Mat("nut"); v = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeUVMap")}, 1); ob = m.coord(); st = m.noise(m.mapping(ob, (55, 900, 900)), 1., 4, .6); bl = m.noise(ob, 130., 3)
        col = m.ramp(m.math("ADD", m.math("MULTIPLY", st, .7), m.math("MULTIPLY", bl, .3)), [(.30, (.065, .022, .006)), (.50, (.160, .060, .014)), (.70, (.260, .112, .029))]); col = m.mix(m.step(v, .11, .02), col, (.40, .29, .15, 1)); col = m.mix(m.math("MULTIPLY", m.step(v, .46, .62), .6), col, (.25, .145, .050, 1))
        nm = m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": m.math("ADD", .20, m.math("MULTIPLY", bl, .22)), "Specular IOR Level": .28, "Coat Weight": .22, "Coat Roughness": .10, "Normal": m.bump(st, .00010, .5)}))
        m = Mat("cup"); c = m.attr("c"); ob = m.coord(); n = m.noise(ob, 1500., 3, .7); big = m.noise(ob, 260., 3, .6); col = m.ramp(c, [(.04, (.034, .020, .010)), (.30, (.112, .070, .037)), (.70, (.205, .136, .076)), (1., (.320, .232, .142))]); col = m.n("ShaderNodeHueSaturation", {"Color": col, "Saturation": m.math("ADD", .72, m.math("MULTIPLY", big, .5)), "Value": m.math("ADD", .45, m.math("ADD", m.math("MULTIPLY", n, .55), m.math("MULTIPLY", big, .50)))}); cm = m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .88, "Specular IOR Level": .15, "Sheen Weight": .10, "Sheen Roughness": .4, "Normal": m.bump(n, .00022, 1.)}))
    parts, first = [], 0
    if nut:
        pr = NUTLINE(R, L); V, F, U = lathe(pr, 120); a = U[:, 0] * 2 * np.pi; V[:, :2] *= (1 + .006 * (np.sin(2 * a + 1) * .6 + np.sin(3 * a + 4) * .4))[:, None]; parts.append((V, F, U, np.zeros(len(V)))); first = len(F)
    if cup:
        g = np.random.default_rng(61); nt, na = int(200 * fine), int(330 * fine); t, a = np.meshgrid(np.linspace(0, 1, nt), np.linspace(0, 2 * np.pi, na, endpoint=False), indexing="ij"); pr = np.stack([np.interp(np.linspace(0, 199, nt), np.arange(200), q) for q in (CUPLINE() * k).T], 1); r, z = pr[:, :1] + 0 * a, pr[:, 1:] + 0 * a; tq = np.clip(t / .72, 0, 1); rel = np.zeros_like(t)
        for i in range(scales):                                                                          # each scale: low at its root near the stalk, highest just before its pointed tip, where it ends over the root of the next one
            s0, a0, sz, hi = math.sqrt((i + .5) / scales) + g.normal(0, .010), i * 2.39996, g.uniform(.90, 1.14), g.uniform(.74, 1.); worn = g.random() < .05; a0 += g.normal(0, .05) / max(s0, .2)
            ds = (tq - s0) * math.sqrt(scales) * .80 / sz; da = ((a - a0 + np.pi) % (2 * np.pi) - np.pi) * max(s0, .06) * math.sqrt(scales) * .66 / sz; tip = 1.02 if not worn else .30; half = 1.02 * np.clip((tip - ds) / (tip + .75), 0, 1) ** .56; edge = np.clip((half - np.abs(da)) / .22, 0, 1) * np.clip((ds + .75) / .2, 0, 1)
            rel = np.maximum(rel, hi * edge ** .7 * (.34 + .66 * ss(-.7, .75, ds)) * (1 - .22 * np.clip(np.abs(da) / .8, 0, 1) ** 2))
        w = np.clip((.76 - t) / .05, 0, 1); d = rel * (.00085 if scales < 200 else .00072) * k * w; ln = np.hypot(r, z + .001 * k) + 1e-9; r, z = r + d * r / ln, z + d * (z + .001 * k) / ln; parts.append((p3(r * np.cos(a), r * np.sin(a), z).reshape(-1, 3), gridF(nt, na, True), np.stack([a / 6.2832, t], -1).reshape(-1, 2), (rel * w).ravel()))
        q = np.linspace(0, 1, 14); C = p3(.0020 * q ** 2, .0009 * q ** 2, -.0096 - .0062 * q) * k; C = np.concatenate([C, C[-1] + unit(C[-1] - C[-2]) * np.array([.0002, .0003, .00032])[:, None]]); V, F, U, _ = tube(C, np.append(.00125 + .0005 * np.exp(-((1 - q) / .12) ** 2), [.0014, .0007, 1e-5]) * k, 16, (1, 0, 0)); parts.append((V, F, U, np.full(len(V), .5)))
    V, F, U = merge([q[:3] for q in parts]); o = mesh(name, V[:, [2, 0, 1]], F, nm if nut else cm, U, dict(c=np.concatenate([q[3] for q in parts])))
    if nut and cup: two_mats(o, cm, first)
    return o
def acorns(seed=62):
    g = np.random.default_rng(seed); protos = [acorn_mesh("ac_full"), acorn_mesh("ac_cup", nut=False), acorn_mesh("ac_nut", cup=False)]; n = 70; r = np.sqrt(g.uniform(.5 ** 2, 7 ** 2, n)); a = g.uniform(0, 6.28, n); x, y = LAND[0] + r * np.cos(a), LAND[1] + r * np.sin(a)
    scatter("acorns", protos, p3(x, y, ground(x, y) + .016), np.stack([g.uniform(0, 6.28, n), g.normal(0, .5, n), g.uniform(0, 6.28, n)], 1), g.uniform(.85, 1.15, n), g.integers(0, 3, n))
    o = acorn_mesh("acorn", scales=360, fine=1.8); o.data.transform(__import__("mathutils").Matrix.Scale(1.3, 4)); o.location = (ACORN[0], ACORN[1], BED.get("nut", G0 + .024)); o.rotation_euler = (.4, -.22, 1.9); return o                                                             # the one it came for

def build():
    import den; den.floor(bpy.data.objects["den"]); canopy(); understory(); limb_twigs(); litter(); moss(); ferns(); grass(); seedlings(); sticks(); mushrooms(); acorns()
