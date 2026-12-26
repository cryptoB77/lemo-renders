"""Step 3: the paws. Two red-squirrel forelimbs: skin, pads, claws and fur, posed from the eye's path so that a planted paw never slides.
Each bone is a rigid piece with its own fur; a piece moves as a whole, which also gives cheap, clean motion blur."""
import bpy, math, numpy as np
from world import *
from bl import mesh, gridF, merge, Mat, drive, hair, link
import track
T3 = ((np.arange(track.NF)[:, None] + np.array([-.25, 0, .25])) / track.FPS).ravel(); F3 = T3 * track.FPS          # three times per frame: the shutter opens, mid, closes
UP, FORE, PALM = .040, .048, .016; PH = [(.0092, .0025, .0021), (.0072, .0021, .0018), (.0050, .0018, .0013)]; KN = np.array([.0066, .0023, -.0022, -.0064])

# ---------------------------------------------------------------- shapes
def capsule(L, r0, r1, wy=1., wz=1., n=14, m=10):
    x = np.concatenate([-r0 * np.cos(np.linspace(0, np.pi / 2, 5))[:-1], np.linspace(0, L, m), L + r1 * np.sin(np.linspace(0, np.pi / 2, 5))[1:]]); r = np.concatenate([r0 * np.sin(np.linspace(0, np.pi / 2, 5))[:-1], np.linspace(r0, r1, m), r1 * np.cos(np.linspace(0, np.pi / 2, 5))[1:]]) + 1e-5
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); return p3(x[:, None] + 0 * a, r[:, None] * np.sin(a) * wy, r[:, None] * np.cos(a) * wz).reshape(-1, 3), gridF(len(x), n, True), np.zeros((len(x) * n, 2))
def claw(L=.0062, r=.00095):
    s = np.linspace(0, 1, 12); ang = np.radians(16 - 125 * s); c = np.concatenate([[[0, 0, 0]], np.cumsum(p3(np.cos(ang), 0 * s, np.sin(ang)) * L / 12, 0)[:-1]]); a = np.linspace(0, 2 * np.pi, 8, endpoint=False); rad = r * (1 - s) ** .7 + 3e-5
    nx = p3(-np.sin(ang), 0 * s, np.cos(ang)); V = c[:, None] + rad[:, None, None] * (.6 * np.sin(a)[None, :, None] * np.array([0, 1., 0]) + np.cos(a)[None, :, None] * nx[:, None]); return V.reshape(-1, 3), gridF(12, 8, True), np.stack([np.repeat(s, 8), np.zeros(96)], 1)
def skin_mat():
    m = Mat("pawskin"); ob = m.coord(); v = m.voro(ob, 2600., "DISTANCE_TO_EDGE"); n = m.noise(ob, 900., 4, .6); col = m.mix(n, (.034, .022, .019, 1), (.088, .056, .046, 1)); col = m.mix(m.ramp(v, [(0, (1, 1, 1)), (.12, (0, 0, 0))]), col, (.02, .012, .010, 1))
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .5, "Subsurface Weight": .25, "Subsurface Scale": .002, "Normal": m.bump(v, .00015, .7)}))
def hand_mat():
    m = Mat("handskin"); ob = m.coord(); v = m.voro(ob, 2200., "DISTANCE_TO_EDGE"); n = m.noise(ob, 700., 4, .6); col = m.mix(n, (.060, .034, .029, 1), (.125, .072, .060, 1)); col = m.mix(m.ramp(v, [(0, (1, 1, 1)), (.10, (0, 0, 0))]), col, (.035, .020, .017, 1))
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .42, "Subsurface Weight": .2, "Subsurface Scale": .0015, "Normal": m.bump(v, .00012, .8)}))
def claw_mat():
    m = Mat("claw"); u = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeUVMap")}); col = m.ramp(u, [(0, (.035, .022, .016)), (.6, (.045, .030, .022)), (1, (.12, .085, .060))]); return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .25, "Specular IOR Level": .6}))
def fur_mat():
    """Red-squirrel coat. Each hair has its own shade; along the hair: slate root, russet band, some with a pale tip, a few near black.
    Colour values and the banding idea follow rig.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md)."""
    m = Mat("fur"); ic = m.n("ShaderNodeHairInfo", None, "Intercept"); hue = m.attr("hue"); belly = m.attr("belly"); h2 = m.math("FRACT", m.math("MULTIPLY", hue, 7.31))
    red = m.ramp(hue, [(0, (.026, .0085, .0035)), (.35, (.070, .0205, .0060)), (.7, (.118, .040, .0115)), (1, (.165, .072, .026))]); cream = m.ramp(hue, [(0, (.20, .145, .092)), (1, (.40, .31, .215))]); col = m.mix(belly, red, cream)
    col = m.mix(m.step(ic, .02, .38), m.n("ShaderNodeHueSaturation", {"Color": col, "Saturation": .38, "Value": .42}), col)
    col = m.mix(m.math("MULTIPLY", m.math("MULTIPLY", m.step(ic, .70, .80), m.math("SUBTRACT", 1., m.step(ic, .90, .97))), m.math("GREATER_THAN", h2, .45)), col, m.n("ShaderNodeHueSaturation", {"Color": col, "Value": 1.7}))
    col = m.mix(m.math("MULTIPLY", m.math("LESS_THAN", h2, .05), m.math("SUBTRACT", 1., belly)), col, (.0095, .0060, .0045, 1)); col = m.n("ShaderNodeHueSaturation", {"Color": col, "Saturation": 1.0, "Value": 1.0})
    p = m.node("ShaderNodeBsdfHairPrincipled", {"Color": col, "Roughness": .34, "Radial Roughness": .48, "IOR": 1.36, "Random Roughness": .3}, model="CHIANG", parametrization="COLOR"); return m.out(p.outputs[0])
def fur(g, name, L, r0, r1, wy, wz, n, length, cover, lift, mat, belly=.0, rad=.00004, x0=0., taper=0., caps=False):
    """Hairs on a capsule: combed towards the hand (+x), lifted off the skin, with a slight curl; cover = half angle from the back of the limb."""
    x = g.uniform(x0 - (.95 * r0 if caps else 0), L + (.9 * r1 if caps else 0), n); ph = g.uniform(-cover, cover, n); r = (r0 + (r1 - r0) * np.clip(x, 0, L) / L) * np.sqrt(np.clip(1 - (np.minimum(x, 0) / r0) ** 2 - (np.maximum(x - L, 0) / r1) ** 2, .04, 1)); root = p3(x, r * np.sin(ph) * wy, r * np.cos(ph) * wz); nr = p3(0 * x, np.sin(ph), np.cos(ph)); ln = length * g.uniform(.6, 1.2, n) * (1 + .5 * (np.abs(ph) > 1.6)) * (1 - taper * np.clip(x / L, 0, 1)) * np.where(g.random(n) < .07, 1.42, 1.)
    d = unit(p3(1 + 0 * x, 0, 0) * 1. + nr * (lift * g.uniform(.6, 1.4, n))[:, None] + g.normal(0, .16, (n, 3))); s = np.array([0, .33, .67, 1.])[None, :, None]; jit = g.normal(0, .10, (n, 1, 3))
    nc = max(n // 26, 1); ci = g.choice(n, nc, False); cl = np.concatenate([np.argmin(((root[i:i + 4000, None] - root[ci][None]) ** 2).sum(2), 1) for i in range(0, n, 4000)])      # locks: tips lean to the nearest clump centre
    pull = root[ci][cl] - root; pull -= nr * (pull * nr).sum(1, keepdims=True); guard = g.random(n) < .07; pull = np.where(guard[:, None], 0, pull) * .70; jit = jit + (g.normal(0, .22, (nc, 3))[cl])[:, None]
    P = root[:, None] + (d[:, None] * s + nr[:, None] * (.25 * s * (1 - s)) + jit * s * s) * ln[:, None, None] + pull[:, None] * s ** 1.3; rr = rad * np.array([1., .9, .6, .12])[None] * g.uniform(.8, 1.2, (n, 1))
    return hair(name, P, rr, mat, dict(hue=g.random(n), belly=np.clip((np.abs(ph) - 2.15 + g.normal(0, .22, n)) * 1.5, 0, 1) * belly * .75))

class Limb:
    def __init__(s, sd, g):
        s.sd = sd; sk, cl, fm, hs = (bpy.data.materials.get(k) or f() for k, f in (("pawskin", skin_mat), ("claw", claw_mat), ("fur", fur_mat), ("handskin", hand_mat))); tag = "L" if sd > 0 else "R"; s.o = {}
        def piece(key, V, F, U, mat, hairs):
            o = mesh("%s_%s" % (key, tag), V, F, mat, U); s.o[key] = o
            if hairs: h = fur(g, "fur_%s_%s" % (key, tag), *hairs); h.parent = o
            return o
        piece("upper", *capsule(UP, .0080, .0062), sk, (UP, .0082, .0064, 1, 1, 34000, .0066, math.pi, .30, fm, 1., .000043, 0., 0., True))
        piece("fore", *capsule(FORE, .0060, .0037), sk, (FORE, .0062, .0039, 1, 1, 56000, .0050, math.pi, .22, fm, 1., .000043, 0., .62, True))
        V, F, U = capsule(PALM, .0050, .0060, 1.15, .60); pads = [capsule(.0001, .0017, .0017, 1.1, .8)]
        for (x, y) in ((.005, .0028), (.005, -.0028), (.0134, .0043), (.0143, 0), (.0134, -.0043)): v, f, u = capsule(.0002, .0024, .0024, 1.1, .7); pads.append((v + [x, y * sd, -.0031], f, u))
        V, F, U = merge([(V, F, U)] + pads[1:]); piece("palm", V, F, U, hs, (PALM, .0050, .0062, 1.15, .60, 15000, .0023, 1.9, .16, fm, 0., .000036, 0., .35, True))
        for i in range(4):
            for j, (L, r0, r1) in enumerate(PH):
                k = (1., .92, .98, .86)[i]; V, F, U = capsule(L * k, r0, r1, 1., .9)
                if j == 2:
                    pv, pf, pu = capsule(.0002, .0016, .0016, 1., .7); cv, cf, cu = claw(.0088 * k, .00105); V, F, U = merge([(V, F, U), (pv + [L * k * .7, 0, -.0008], pf, pu)]); nf = len(F); o = piece("f%d%d" % (i, j), V, F, U, hs, (L * k, r0, r1, 1, .9, 420, .0013, 1.3, .12, fm, 0., .00003))
                    c = mesh("claw%d_%s" % (i, tag), cv + [L * k + .0002, 0, .0004], cf, cl, cu); c.parent = o
                else: piece("f%d%d" % (i, j), V, F, U, hs, (L * k, r0, r1, 1, .9, 1700 - 600 * j, .0020 - .0004 * j, 1.5, .13, fm, 0., .000032))
    def bake(s, q):
        """q: dict of arrays over T3: S, E, W (n,3), R palm frames (n,3,3), flex (n,4,3), splay (n,4)."""
        n = len(T3); x = lambda a, b: unit(b - a); fr = lambda X, Zh: np.stack([X, (Y := unit(np.cross(Zh, X))), np.cross(X, Y)], 2); R = q["R"]; zh = R[:, :, 2]
        Lu = np.linalg.norm(q["E"] - q["S"], axis=1); Lf = np.linalg.norm(q["W"] - q["E"], axis=1); one = np.ones(n)
        drive(s.o["upper"], F3, q["S"], fr(x(q["S"], q["E"]), zh), np.stack([Lu / UP, one, one], 1)); drive(s.o["fore"], F3, q["E"], fr(x(q["E"], q["W"]), zh), np.stack([Lf / FORE, one, one], 1)); drive(s.o["palm"], F3, q["W"], R)
        def ry(a): c, sn = np.cos(a), np.sin(a); M = np.zeros((n, 3, 3)); M[:, 0, 0] = c; M[:, 0, 2] = sn; M[:, 1, 1] = 1; M[:, 2, 0] = -sn; M[:, 2, 2] = c; return M
        def rz(a): c, sn = np.cos(a), np.sin(a); M = np.zeros((n, 3, 3)); M[:, 0, 0] = c; M[:, 0, 1] = -sn; M[:, 1, 0] = sn; M[:, 1, 1] = c; M[:, 2, 2] = 1; return M
        for i in range(4):
            k = (1., .92, .98, .86)[i]; A = R @ rz(q["splay"][:, i] * s.sd); p = q["W"] + np.einsum("nij,j->ni", R, [PALM, KN[i] * s.sd, 0])
            for j in range(3): A = A @ ry(q["flex"][:, i, j]); drive(s.o["f%d%d" % (i, j)], F3, p, A); p = p + A[:, :, 0] * PH[j][0] * k

# ---------------------------------------------------------------- the performance
FLEX = dict(press=(-10, 22, 20), reach=(-14, 6, 6), tuck=(32, 46, 30), grip=(6, 24, 26)); SPLAY = dict(press=(23, 8, -8, -23), reach=(22, 7, -7, -22), tuck=(-3, -1, 1, 3), grip=(13, 4, -4, -13))
def body(T):
    e = track.eye(T); v = (track.eye(T + .02) - track.eye(T - .02)) / .04; v[:, 2] = 0; w = np.clip(np.linalg.norm(v, axis=1) / .3, 0, 1)[:, None]; f = unit(unit(v) * w + np.array([1., 0, 0]) * (1 - w) + [1e-6, 0, 0]); u = Z + 0 * f; return e, f, u, np.cross(u, f)
def limb_pt(s, lat):
    a = limb_axis(s); T = unit(limb_axis(s + .01) - a); A = unit(np.cross(T, Z)); up = np.cross(A, T); r = float(limb_r(s)); ph = lat / r; n = up * math.cos(ph) - A * math.sin(ph); return a + n * (r + .0072 + float(limb_disp(s, ph))), unit(n + up), T
def ground_pt(x, y, h=.038): return np.array([x, y, float(ground(x, y)) + h]), np.array([0, 0, 1.]), np.array([1., 0, 0])
def events(sd):
    """Footfalls of one paw: (touch, lift, point, normal, forward)."""
    late = .03 if sd > 0 else 0.; E = [(.78 + 9 * late, 1.74 + 4 * late, np.array([.419, sd * .027, 1.456]), unit(np.array([.35, 0, .94])), unit(np.array([1., 0, -.15])))]
    E.append((1.96 + 4 * late, 2.30 + 2 * late, *limb_pt(.605, sd * .019)))
    for k in range(6):
        t = 2.44 + .36 * k + late; s = float(track.eye(np.array([t]))[0, 0]) + .072 + .2 * late; E.append((t, t + .125, *limb_pt(s, sd * .0145)))
    E.append((4.60 + late, 5.0, *limb_pt(track.S1 + .072, sd * .0155)))             # planted for the whole stop before the leap
    E.append((track.T_LAND + .02 + .5 * late, 5.94 + late, *ground_pt(LAND[0] + .078, LAND[1] + sd * .024))); E.append((6.14 + late, 6.36 + late, *ground_pt(LAND[0] + .138, LAND[1] + sd * .024)))
    E.append((6.53 + late, 6.84 + 2 * late, *ground_pt(ACORN[0] - .046, ACORN[1] + sd * .030))); return E
def acorn_path(T, e, f, u):
    rest = np.array([ACORN[0], ACORN[1], G0 + .024]); hold = e + f * .074 - u * .030; k = ss(7.12, 7.68, T)[:, None]; return rest * (1 - k) + hold * k + Z * (.012 * np.sin(np.pi * k))
def perform(sd):
    T = T3; n = len(T); e, f, u, l = body(T); E = events(sd); t0 = np.array([q[0] for q in E]); t1 = np.array([q[1] for q in E]); P = np.array([q[2] for q in E]); N = np.array([q[3] for q in E]); Fw = np.array([q[4] for q in E])
    k = np.clip(np.searchsorted(t0, T, "right") - 1, 0, len(E) - 1); k2 = np.minimum(k + 1, len(E) - 1); sw = np.clip((T - t1[k]) / np.maximum(t0[k2] - t1[k], 1e-3), 0, 1) * (k2 > k); a = ss(0, .9, sw)[:, None]
    nn = unit(N[k] * (1 - a) + N[k2] * a); ff = unit(Fw[k] * (1 - a) + Fw[k2] * a); dist = np.linalg.norm(P[k2] - P[k], axis=1); arc = np.minimum(.030, .25 * dist + .004) * np.sin(np.pi * sw ** .8) ** 1.2
    W = P[k] * (1 - a) + P[k2] * a + nn * (.0045 + arc)[:, None] - ff * .004; pre = (T < t0[0])[:, None]; hid = e + f * .012 + l * sd * .02 - u * .075; a0 = ss(t0[0] - .32, t0[0], T)[:, None]; W = np.where(pre, hid * (1 - a0) + (P[0] + N[0] * .0045) * a0, W); sw = np.where(pre[:, 0], 1 - a0[:, 0] * .999, sw)
    pit = np.radians(-40) * np.exp(-((sw - .15) / .14) ** 2) + np.radians(22) * np.exp(-((sw - .75) / .17) ** 2); pit = np.where(sw > 0, pit, 0)[:, None]; X = unit(ff - np.cross(nn, ff) * sd * .10) * np.cos(pit) + nn * np.sin(pit); Zn = nn * np.cos(pit) - ff * np.sin(pit)
    w = dict(press=(sw <= 0) * 1. + ss(.9, 1, sw), tuck=ss(.02, .22, sw) * (1 - ss(.4, .62, sw)), reach=ss(.42, .66, sw) * (1 - ss(.92, 1, sw)) + .02, grip=0 * T)
    fly = ss(5.0, 5.14, T) * (1 - ss(track.T_LAND - .07, track.T_LAND - .02, T)); r2 = ss(5.05, 5.4, T)[:, None]; Wf = e + f * (.050 + .044 * r2) + l * sd * (.021 + .008 * r2) - u * (.058 - .020 * r2); Xf = unit(f * .95 + u * .22 + l * sd * .08); Zf = unit(u * .95 - f * .2 + l * sd * .15)
    ac = acorn_path(T, e, f, u); gr = ss(6.88, 7.12, T); Xg = unit(f * .10 + u * .90 - l * sd * .22); Zg = unit(l * sd * .86 + u * .10 - f * .50); Wg = ac + l * sd * (.0205 + .012 * (1 - ss(6.96, 7.10, T)))[:, None] - Xg * .0200 - u * (.001 if sd > 0 else .0075) - f * .0050        # one hand holds lower: two level claws on the nut looked like closed eyes
    for wt, Wt, Xt, Zt in ((fly, Wf, Xf, Zf), (gr, Wg, Xg, Zg)): b = wt[:, None]; W = W * (1 - b) + Wt * b; X = unit(X * (1 - b) + Xt * b); Zn = unit(Zn * (1 - b) + Zt * b)
    for key in w: w[key] = w[key] * (1 - fly) * (1 - gr)
    w["reach"] = w["reach"] + fly; w["grip"] = gr * ss(7.0, 7.12, T); w["reach"] = w["reach"] + gr * (1 - ss(7.0, 7.12, T)); tot = sum(w.values()) + 1e-9
    flex = sum(np.radians(np.array(FLEX[key], float))[None, None, :] * (w[key] / tot)[:, None, None] for key in w) * np.ones((1, 4, 1)); splay = sum(np.radians(np.array(SPLAY[key], float))[None] * (w[key] / tot)[:, None] for key in w)
    if sd < 0: flex = flex - np.radians(np.array([[0, 0, 0], [0, 0, 0], [0, 4, 6], [8, 22, 22]], float))[None] * w["grip"][:, None, None]
    Y = unit(np.cross(Zn, X)); R = np.stack([X, Y, np.cross(X, Y)], 2); Sh = e - u * .046 - f * .010 + l * sd * .024; d = W - Sh; d = d * np.minimum(1., 1.02 * (UP + FORE) / np.linalg.norm(d, axis=1, keepdims=True)); W = Sh + d; L = np.linalg.norm(d, axis=1, keepdims=True);         # an arm never stretches
    kk = np.maximum(1., L / (.97 * (UP + FORE))); U_, F_ = UP * kk, FORE * kk
    aa = (U_ ** 2 - F_ ** 2 + L ** 2) / (2 * L); h = np.sqrt(np.clip(U_ ** 2 - aa ** 2, 0, None)); ud = d / L; pole = -u * .45 - f * .35 + l * sd * .85; pole = unit(pole - ud * (pole * ud).sum(1, keepdims=True)); El = Sh + ud * aa + pole * h
    return dict(S=Sh, E=El, W=W, R=R, flex=flex, splay=splay), ac

def near():
    """Distance from the eye to what the paws are doing (knuckles of the nearer paw, then the acorn), smoothed: Prompt 5 focuses here."""
    e = track.eye(T3); d = []
    for sd in (1, -1): q, ac = perform(sd); d.append(np.linalg.norm(q["W"] + q["R"][:, :, 0] * (PALM + .008) - e, axis=1))
    d = np.minimum(*d); gr = ss(6.9, 7.1, T3); d = d * (1 - gr) + np.linalg.norm(ac - e, axis=1) * gr; w = ss(.45, .80, T3); d = np.clip(d * w + .12 * (1 - w), .055, .12); k = np.exp(-.5 * (np.arange(-24, 25) / 9.) ** 2); return np.convolve(np.pad(d, 24, "edge"), k / k.sum(), "valid")

def build():
    g = np.random.default_rng(80)
    for sd in (1, -1): q, ac = perform(sd); Limb(sd, g).bake(q)
    o = bpy.data.objects["acorn"]; e, f, u, l = body(T3); spin = ss(7.05, 7.9, T3); c, s = np.cos(1.9 + 1.4 * spin), np.sin(1.9 + 1.4 * spin); M = np.zeros((len(T3), 3, 3)); M[:, 0, 0] = c; M[:, 0, 1] = -s; M[:, 1, 0] = s; M[:, 1, 1] = c; M[:, 2, 2] = 1
    tilt = np.array([[.92, 0, .39], [0, 1, 0], [-.39, 0, .92]]); drive(o, F3, ac, M @ tilt)
