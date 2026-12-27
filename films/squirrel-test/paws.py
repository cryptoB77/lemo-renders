"""Step 3: the paws. Two squirrel forelimbs, each one continuous skin with claws and a coat of 180,000 hairs, posed from the eye's path so that a planted paw never slides.
Shapes in pawmesh.py, bending in pawpose.py. Materials, blur and step cycle follow rig.py and film.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md);
colours, footfalls, places, timing and the way the nut is held are ours."""
import bpy, math, numpy as np
from world import *
from bl import mesh, Mat, drive, hair
import track, pawmesh
from pawpose import Paw, PALM, UPPER, FORE, frame, shoulder, elbow, fingers
T3 = ((np.arange(track.NF)[:, None] + np.array([-.25, 0, .25])) / track.FPS).ravel(); F3 = T3 * track.FPS          # three times per frame: the shutter opens, mid, closes
LIMBS = []

# ---------------------------------------------------------------- materials
PALM_COL = [(.125, .066, .046, 1), (.250, .140, .098, 1)]
def skin_mat():
    """Finely wrinkled skin. On the back it is dark, so no pink ever shines through the coat; the bare palm and the undersides of the fingers are a greyish pink, a little lighter on the pads."""
    m = Mat("pawskin"); g = m.n("ShaderNodeAttribute", None, "Vector", attribute_name="rest"); n = m.noise(g, 1400., 4, .6); v = m.voro(g, 1500., "DISTANCE_TO_EDGE")
    col = m.mix(n, (.022, .015, .013, 1), (.056, .037, .031, 1)); palm = m.mix(n, PALM_COL[0], PALM_COL[1]); col = m.mix(m.attr("under"), col, palm); col = m.mix(m.math("MULTIPLY", m.step(v, .10, 0.), .75), col, m.mix(m.attr("under"), (.013, .009, .008, 1), (.060, .034, .028, 1)))
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .62, "Specular IOR Level": .18, "Subsurface Weight": .05, "Subsurface Scale": .0012, "Normal": m.bump(n, .00010, .6, m.bump(m.step(v, 0, .15), .00012, .7))}))
def claw_mat():
    """Horn: near black, a little brown and clear at the tip. Hardly any shine: the bright mist would turn it grey."""
    m = Mat("claw"); col = m.ramp(m.attr("c"), [(0, (.012, .008, .006)), (.6, (.018, .012, .009)), (.9, (.036, .025, .018)), (1, (.080, .056, .040))]); return m.out(m.n("ShaderNodeMixShader", {0: .035, 1: m.n("ShaderNodeBsdfDiffuse", {"Color": col, "Roughness": .5}), 2: m.n("ShaderNodeBsdfGlossy", {"Color": (.55, .45, .36, 1), "Roughness": .35})}))
def fur_mat():
    """Red-squirrel coat. Along a hair: slate root, russet band, on some a pale tip, a few near black. The hand is a deeper rust than the arm, the fingers deeper still, the underside of the arm is cream.
    Deep orange pigment under mostly soft shading: a glossy hair alone turns the low sun into pink."""
    m = Mat("fur"); hx, hz, hue = m.attr("hx"), m.attr("hz"), m.attr("hue"); ic = m.n("ShaderNodeHairInfo", None, "Intercept"); h = m.math("MINIMUM", hue, 1.); black = m.math("GREATER_THAN", hue, 1.2); hsv = lambda c, h_, s, v: m.n("ShaderNodeHueSaturation", {"Color": c, "Hue": h_, "Saturation": s, "Value": v})
    arm = m.ramp(h, [(0, (.044, .0155, .0050)), (.45, (.105, .0385, .0106)), (.8, (.160, .066, .0190)), (1, (.215, .105, .036))]); hand = m.ramp(h, [(0, (.064, .0230, .0074)), (.5, (.178, .0660, .0172)), (1, (.312, .136, .0405))]); fin = m.ramp(h, [(0, (.058, .0212, .0074)), (.5, (.162, .0600, .0162)), (1, (.290, .125, .0385))])
    col = m.mix(m.step(hx, -.020, .002), arm, hand); col = m.mix(m.step(hx, .010, .017), col, fin); col = m.mix(m.math("MULTIPLY", m.step(hz, -.25, -.75), m.step(hx, .000, -.006)), col, m.mix(m.step(hx, -.086, -.094), m.mix(h, (.105, .072, .041, 1), (.200, .148, .092, 1)), m.mix(h, (.235, .165, .098, 1), (.430, .335, .225, 1))))
    col = m.mix(m.step(ic, .02, .48), hsv(col, .5, .55, m.math("ADD", .45, m.math("MULTIPLY", m.step(hx, -.086, -.094), .27))), col); pale = m.math("GREATER_THAN", m.math("FRACT", m.math("MULTIPLY", hue, 7.31)), .55); col = m.mix(m.math("MULTIPLY", m.step(ic, .68, .92), pale), col, hsv(col, .512, .9, 1.6)); col = m.mix(m.math("MULTIPLY", black, m.step(ic, .12, .5)), col, (.010, .0062, .0045, 1))
    p = m.n("ShaderNodeBsdfHairPrincipled", {"Color": hsv(col, .5, 1., .6), "Roughness": .42, "Radial Roughness": .6, "IOR": 1.36, "Random Roughness": .3}, model="CHIANG", parametrization="COLOR"); return m.out(m.n("ShaderNodeMixShader", {0: .07, 1: m.n("ShaderNodeBsdfDiffuse", {"Color": col, "Roughness": .6}), 2: p}))

class Limb:
    """Skin and claws carry a speed for every point. Blurring each hair by itself would take hours, so the coat is cut at wrist, elbow and shoulder
    and every piece is blurred as a whole with its bone: right in the middle of the shutter, swept along at its ends."""
    PARTS = (("hand", 1), ("fore", 0), ("upper", 17), ("chest", 18))
    def __init__(s, sd, shape, q):
        s.p = p = Paw(shape, -sd); s.q = q; tag = "L" if sd > 0 else "R"; get = lambda k, f: bpy.data.materials.get(k) or f(); nv = np.zeros_like(p.V); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); [np.add.at(nv, p.F[:, i], fn) for i in range(3)]
        s.skin = mesh("skin_" + tag, p.V, p.F, get("pawskin", skin_mat), None, dict(rest=p.V, under=ss(.15, -.40, unit(nv)[:, 2]) * ss(-.004, .001, p.V[:, 0]))); s.claw = mesh("claws_" + tag, p.CV, p.CF, get("claw", claw_mat), None, dict(c=p.CC))
        r = np.where(p.hx > .010, .000032, np.where(p.hx > -.004, .000038, .000044)) * np.where(p.hue > 1.2, 1.35, 1); s.ix = [np.nonzero(m)[0] for m in (p.hx > -.002, (p.hx <= -.002) & (p.hx > -.050), (p.hx <= -.050) & (p.hx > -.090), p.hx <= -.090)]
        s.fur = [hair("fur_%s_%s" % (k, tag), np.zeros((len(i), 4, 3)), r[i, None] * np.array([1., .95, .62, .10])[None], get("fur", fur_mat), dict(hx=p.hx[i], hz=p.hz[i], hue=p.hue[i])) for (k, _), i in zip(s.PARTS, s.ix)]
        L = [[] for _ in s.PARTS]; M = [[] for _ in s.PARTS]                                              # the sweep of each piece, relative to the middle of the shutter
        for f in range(track.NF):
            B = [p.rigid(*s.at(3 * f + j)) for j in range(3)]
            for j, (_, b) in enumerate(s.PARTS):
                for rot, mid in B: L[j].append(mid[b]); M[j].append(rot[b] @ B[1][0][b].T)
        for o, l, m in zip(s.fur, L, M): drive(o, F3, np.array(l), np.array(m)); o.cycles.use_deform_motion = False
    def at(s, i): return tuple(s.q[k][i] for k in ("W", "R", "E", "flex", "spread", "S", "C"))
    def set(s, f):
        A, C = s.p.pose(*s.at(3 * f + 1)); P = s.p.coat(A); mid = s.p.rigid(*s.at(3 * f + 1))[1]; A2, C2 = s.p.pose(*s.at(3 * f + 2)); h = .25 / track.FPS
        for o, a, b in ((s.skin, A, A2), (s.claw, C, C2)):
            me = o.data; me.vertices.foreach_set("co", a.astype(np.float32).ravel()); v = me.attributes.get("velocity") or me.attributes.new("velocity", "FLOAT_VECTOR", "POINT"); v.data.foreach_set("vector", ((b - a) / h).astype(np.float32).ravel()); me.update()
        for o, i, (_, b) in zip(s.fur, s.ix, s.PARTS): o.data.attributes["position"].data.foreach_set("vector", (P[i] - mid[b]).astype(np.float32).ravel()); o.data.update_tag(); o.update_tag()

# ---------------------------------------------------------------- the performance
def body(T):
    e = track.eye(T); v = (track.eye(T + .02) - track.eye(T - .02)) / .04; v[:, 2] = 0; w = np.clip(np.linalg.norm(v, axis=1) / .3, 0, 1)[:, None]; f = unit(unit(v) * w + np.array([1., 0, 0]) * (1 - w) + [1e-6, 0, 0]); a = track.turn(T); f = np.stack([f[:, 0] * np.cos(a) - f[:, 1] * np.sin(a), f[:, 0] * np.sin(a) + f[:, 1] * np.cos(a), 0 * a], 1); u = Z + 0 * f; return e, f, u, np.cross(u, f)
MOSS = .0052                                                                                              # how high the pressed moss carries a paw above the bark
def limb_pt(s, lat, h=MOSS):
    """A point on the mossy skin of the branch, s metres along it and lat to the left, with its outward normal and the direction of the branch."""
    a = limb_axis(s); T = unit(limb_axis(s + .01) - a); A = unit(np.cross(T, Z)); up = np.cross(A, T); r = float(limb_r(s)); ph = lat / r; n = up * math.cos(ph) - A * math.sin(ph); return a + n * (r + h + float(limb_disp(s, ph))), n, T
def limb_paw(s, lat):
    """Where and how a hand lies on the moss there: along the slope under its whole length, resting on the highest spot, never sunk and never hovering."""
    p, n, T = limb_pt(s, lat); o = 1 if lat > 0 else -1; f = unit(np.mean([limb_pt(s + a, lat + o * b)[0] for a in (.018, .024, .030) for b in (-.006, .002, .010)], 0) - p)
    l = np.mean([limb_pt(s + a, lat + .012)[0] - limb_pt(s + a, lat - .012)[0] for a in (.004, .012, .020)], 0); n = unit(unit(np.cross(f, l)) + .12 * Z); f = unit(f - n * (f @ n))
    return p - n * float(limb_gap(p + np.outer([0, .005, .010, .015], f), MOSS).min()), n, f, "moss"
_HOLD = {}
def foothold(s, lat):
    """An animal picks where it steps: the flattest spot within a centimetre of the planned one, so that the open hand lies on the moss and its fingers do not dive over an edge."""
    k = (round(s, 5), round(lat, 5))
    if k not in _HOLD:
        sd, best = (1 if lat > 0 else -1), None; flex, spread = fingers(press=np.ones(1))
        for a in (0, -.004, .004, -.008, .008, -.011, .011):
            for b in (0, -.002, .002, .004):
                q = limb_paw(s + a, lat + sd * b); g = limb_gap(pawmesh.claw_points(-sd, q[0] + q[1] * .0042, frame(q[2], q[1]), flex[0], spread[0]), MOSS); c = float(np.clip(g, 0, None).mean() + g.max() * .5 + .05 * max(0., -q[2][2] - .05)) + .08 * abs(a) + .15 * abs(b)
                if best is None or c < best[0]: best = (c, q)
        _HOLD[k] = best[1]
    return _HOLD[k]
def leaf_paw(k, sd):
    """Palm on the pressed leaves of footfall k (0 landing, 1 hop, 2 at the nut): lowered until it touches the highest leaf under it."""
    i = 2 * k + (0 if sd > 0 else 1); x, y = STEPS[i]; p = np.array([x, y, BED["paw"][i] if "paw" in BED else float(ground(x, y)) + .030]); q = (p + np.array([[a, b, 0] for a in (.002, .007, .012) for b in (-.004, 0, .004)])) if "paw" in BED else None
    if q is not None: p[2] -= max(0., float((q[:, 2] - bed(q[:, 0], q[:, 1])).min()))
    return p, np.array([0, 0, 1.]), np.array([1., 0, 0]), "leaf"
_TREE = {}
def gap(kind, p, n):
    """Height of points above what the paw stands on: moss of the branch, wood of the hollow's rim, fallen leaves."""
    if kind in ("moss", "tip"): return limb_gap(p, MOSS)
    if kind == "rim":
        if "rim" not in _TREE:
            from mathutils.bvhtree import BVHTree; me = bpy.data.objects["den"].data; V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3); q = np.linalg.norm(V - [.41, 0, 1.45], axis=1) < .16; _TREE["rim"] = BVHTree.FromPolygons(V.tolist(), [f.vertices[:] for f in me.polygons if q[f.vertices[0]]])
        out = []                                                                                          # distance to the nearest wood, negative inside it: right over the lip and also past its outer edge, where the claws hook round
        for x in p: c, m, _, d = _TREE["rim"].find_nearest(x.tolist()); out.append(math.copysign(d, (np.array(c) - x) @ -np.array(m)))
        return np.array(out)
    return p[:, 2] - bed(p[:, 0], p[:, 1])
def rim_paw(x, y):
    """A palm on the rounded lip of the hollow: dropped on the wood, tilted with it."""
    n = unit(np.array([.25, 0, .97])); f = unit(np.array([1., 0, -.15])); p = np.array([x, y, 1.4515])
    for _ in range(3): q = p + np.outer([-.002, .006, .013], f); h = gap("rim", q, n); f = unit((q[2] - n * h[2]) - (q[0] - n * h[0])); f = unit(f * [1, .3, 1]); n = unit(np.cross(f, [0, 1., 0])); p = p - n * float(gap("rim", p + np.outer([0, .006, .012], f), n).min())
    return p, n, f, "rim"
_SET = {}
def settle(k, sd, kind, n, W, R, flex, spread):
    """Close or open every finger of a planted paw until its claw touches: extra bend (4,) in radians at the knuckle, half of it again at the next joint."""
    key = (k, sd, round(float(W @ [1, 7, 13]), 6)); rest = -.0015 if kind in ("moss", "tip") else -.0009                                  # claws go deeper into moss
    if key not in _SET:
        a = np.radians(np.arange(-40, 61, 5.)); g = []
        for q in a: f = flex.copy(); f[:, 0] += q; f[:, 1] += .5 * q; g.append(gap(kind, pawmesh.claw_points(-sd, W, R, f, spread), n))
        g = np.array(g); out = np.zeros(4)
        for i in range(4): c = np.nonzero((g[:-1, i] > rest) & (g[1:, i] <= rest))[0]; j = c[np.argmin(np.abs(a[c]))] if len(c) else None; out[i] = a[np.argmin(np.abs(g[:, i] - rest))] if j is None else a[j] + (a[j + 1] - a[j]) * (g[j, i] - rest) / (g[j, i] - g[j + 1, i])
        _SET[key] = np.minimum(out, math.radians(32)) if kind in ("moss", "tip") else out                     # over a dip in the moss a finger stays nearly straight, in view, its claw among the stems
    return _SET[key]
STEP = .066                                                                                                # how far ahead of the eye a hand lands in the run: near enough to look down on its fingers
RUN = [2.44 + .36 * k for k in range(6)]                                                                   # touch of the right paw in each bound; the left follows .03 s later
def events(sd):
    """Footfalls of one paw: (touch, lift, point, normal, forward, what it stands on)."""
    late = .03 if sd > 0 else 0.; E = [(.74 + 5 * late, 1.60 + 2 * late, *rim_paw(*RIM[0 if sd > 0 else 1]))]
    E.append((1.96 + 4 * late, 2.30 + 2 * late, *foothold(.605, sd * .018)))
    for t in RUN: t = t + late; E.append((t, t + .125, *foothold(float(track.eye(np.array([t]))[0, 0]) + STEP + .1 * late, sd * .0130)))
    E.append((4.60 + late, 5.0, *foothold(track.S1 + (.064 if sd > 0 else .072), sd * .0130)[:3], "tip"))            # planted for the whole stop before the leap, on top of the branch: on its side the fingers would wrap down out of sight
    E.append((track.T_LAND + .02 + .5 * late, 5.94 + late, *leaf_paw(0, sd))); E.append((6.14 + late, 6.36 + late, *leaf_paw(1, sd)))
    E.append((6.53 + late, 6.84 + 2 * late, *leaf_paw(2, sd))); return E
def acorn_path(T, e, f, u):
    rest = np.array([ACORN[0], ACORN[1], BED.get("nut", G0 + .024)]); hold = e + f * .066 - u * .0235; k = ss(7.10, track.T_HOLD, T)[:, None]; return rest * (1 - k) + hold * k + Z * (.012 * np.sin(np.pi * k))
HELD = [-.20, .45, -.87]                                                                                 # where the tip of the raised nut points (ahead, left, up): seen from the side, cap up on the right, so that it reads as an acorn and not as a ball
def acorn_turn(T, e, f, u):
    """How the nut lies (columns of M: tip direction, two sides): on its side in the leaves, then raised between the hands with the cap up and to the right; one quick turn about its own length near the end."""
    l = np.cross(u, f); k, k2 = ss(6.96, track.T_HOLD - .04, T)[:, None], ss(7.66, 7.80, T)[:, None]; a = unit(np.array([[-.40, .90, -.13]]) * (1 - k) + unit(f * HELD[0] + l * HELD[1] + u * HELD[2]) * k); y = unit(np.cross(np.where(np.abs(a[:, 2:]) > .97, [1., 0, 0], [0, 0, 1.]), a)); z = np.cross(a, y); r = np.radians(20 + 70 * k[:, 0] + 75 * k2[:, 0]); c, s = np.cos(r)[:, None], np.sin(r)[:, None]
    return np.stack([a, y * c + z * s, z * c - y * s], 2)
_NUT = {}
def nut_gap(p, c, a):
    """Distance of points p (n,3) from the skin of the hero acorn at c with its tip along a; negative = inside."""
    if not _NUT: import plants; q = plants.acorn_outline() * 1.3; _NUT.update(r=q[:, 0], z=q[:, 1])
    d = p - c; z = d @ a; r = np.linalg.norm(d - z[:, None] * a, axis=1); D = np.hypot(r[:, None] - _NUT["r"], z[:, None] - _NUT["z"]); i = D.argmin(1); return D[np.arange(len(p)), i] * np.where(r < np.interp(z, _NUT["z"], _NUT["r"], 0, 0), -1, 1)
def clasp(sd, c, a, W, R, flex, spread, rest=.0001):
    """Extra knuckle bend for each finger so that its pad or its claw, whichever comes first, lies on the nut."""
    q = np.radians(np.arange(-45, 66, 5.)); g = []
    for b in q: F = flex.copy(); F[:, 0] += b; F[:, 1] += .5 * b; g.append(np.minimum(nut_gap(pawmesh.claw_points(-sd, W, R, F, spread, pawmesh.PADS), c, a), nut_gap(pawmesh.claw_points(-sd, W, R, F, spread), c, a) + .0008))
    g = np.array(g); out = np.zeros(4)
    for i in range(4): n = np.nonzero((g[:-1, i] > rest) & (g[1:, i] <= rest))[0]; j = n[np.argmin(np.abs(q[n]))] if len(n) else None; out[i] = q[np.argmin(np.abs(g[:, i] - rest))] if j is None else q[j] + (q[j + 1] - q[j]) * (g[j, i] - rest) / (g[j, i] - g[j + 1, i])
    return out
# how the raised nut is held, left hand and right hand: finger direction (up, ahead, outwards), back of the hand (outwards, ahead, up), how far the palm sits below the middle of the nut, and how far it is shifted towards the thumb.
# The palms lie on the nut and their backs are turned a little towards the eye, so that three fingers of each hand are seen lying along its sides, with cap and nut free between them. Palm on the nut: as in film.py of the public squirrel film.
HOLD = {1: [.809, .563, .168, .854, -.493, .166, .0075, -.003], -1: [.757, .633, .163, .808, -.526, .265, .0055, .001]}
def perform(sd):
    """Everything one forelimb does, three times per frame: shoulder, elbow, wrist, palm frame, finger bend and spread."""
    T = T3; e, f, u, l = body(T); E = events(sd); t0, t1 = (np.array([q[k] for q in E]) for k in (0, 1)); P, N, Fw = (np.array([q[k] for q in E]) for k in (2, 3, 4))
    # the step: held still on the ground; then heel up, fingers folded for a moment under the chest, forward in a low arc with the fingers already open (a folded hand in view reads as a fist), down
    k = np.clip(np.searchsorted(t0, T, "right") - 1, 0, len(E) - 1); k2 = np.minimum(k + 1, len(E) - 1); sw = np.clip((T - t1[k]) / np.maximum(t0[k2] - t1[k], 1e-3), 0, 1) * (k2 > k); a = ss(0, .88, sw)[:, None]
    nn = unit(N[k] * (1 - a) + N[k2] * a); ff = unit(Fw[k] * (1 - a) + Fw[k2] * a); far = np.linalg.norm(P[k2] - P[k], axis=1); arc = np.minimum(.028, .22 * far + .004) * np.sin(np.pi * sw ** .8) ** 1.2; W = P[k] * (1 - a) + P[k2] * a + nn * (.0042 + arc)[:, None]
    pre = (T < t0[0])[:, None]; hid = e + f * .012 + l * sd * .02 - u * .075; a0 = ss(t0[0] - .32, t0[0], T)[:, None]; W = np.where(pre, hid * (1 - a0) + (P[0] + N[0] * .0042) * a0, W); sw = np.where(pre[:, 0], 1 - a0[:, 0] * .999, sw)
    pit = np.radians(-38) * np.exp(-((sw - .12) / .13) ** 2) + np.radians(20) * np.exp(-((sw - .74) / .17) ** 2); pit = np.where(sw > 0, pit, 0)[:, None]; toe = np.array([dict(leaf=.42, moss=.30, tip=.16, rim=.16)[q[5]] for q in E]); X = unit(ff + np.cross(nn, ff) * sd * (toe[k][:, None] * (1 - a) + toe[k2][:, None] * a)) * np.cos(pit) + nn * np.sin(pit); Zn = nn * np.cos(pit) - ff * np.sin(pit)
    w = dict(press=(sw <= 0) * 1. + ss(.90, 1, sw), tuck=ss(.02, .15, sw) * (1 - ss(.20, .42, sw)), reach=ss(.22, .46, sw) * (1 - ss(.92, 1, sw)), relax=ss(0, .08, sw) * (1 - ss(.1, .25, sw)) + .02, hook=0 * T, grip=0 * T); loose = ss(track.T_LAND - .08, track.T_LAND, T); w["splay"] = w["press"] * loose; w["press"] = w["press"] * (1 - loose)              # on loose leaves the toes are thrown wide
    grab = (ss(track.T_TIP, track.T_TIP + .08, T) * (1 - ss(4.96, 5.0, T)) + ss(.8, .95, T) * (1 - ss(1.6, 1.72, T))) * (sw <= 0); dig = grab * np.where(T < 2, .30, .15); w["hook"] = dig; w["press"] = w["press"] * (1 - dig)        # fingers dig in at the hollow's rim and at the tip of the branch
    # in the air: arms forward, hands open
    fly = ss(5.0, 5.14, T) * (1 - ss(track.T_LAND - .07, track.T_LAND - .02, T)); r2 = ss(5.05, 5.4, T)[:, None]; Wf = e + f * (.042 + .040 * r2) + l * sd * (.023 + .011 * r2) - u * (.058 - .018 * r2); Xf = unit(f * .95 + u * .20 + l * sd * .10); Zf = unit(u * .95 - f * .18 + l * sd * .16)
    # at the nut: over it from both sides, closed, turned up as it rises; the left hand holds a little higher; one quick turn of the nut near the end
    ac = acorn_path(T, e, f, u); gr = ss(6.88, 7.10, T); up_ = ss(7.10, track.T_HOLD, T)[:, None]; turn = np.exp(-((T - (7.68 if sd > 0 else 7.78)) / .055) ** 2); opn = np.clip(1 - ss(6.98, 7.11, T) + .5 * turn, 0, 1)
    H = HOLD[sd]; Xg = unit(unit(f * .84 - u * .44 - l * sd * .12) * (1 - up_) + unit(u * H[0] + f * H[1] + l * sd * H[2]) * up_); Zg = unit(unit(l * sd * .76 + u * .62 + f * .06) * (1 - up_) + unit(l * sd * H[3] + f * H[4] + u * H[5]) * up_)
    A = acorn_turn(T, e, f, u)[:, :, 0]; i = np.nonzero(gr > 0)[0]; Rg = frame(Xg, Zg); mid = ac - Rg[:, :, 1] * (sd * H[7]) * up_; q = np.linspace(.004, .026, 45); rn = np.full(len(T), .0125); rn[i] = [q[np.argmin(np.abs(nut_gap(mid[j] + np.outer(q, Rg[j, :, 2]), ac[j], A[j])))] for j in i]; rn = np.convolve(np.pad(rn, 4, "edge"), np.ones(9) / 9, "valid")      # how thick the nut is where the palm lies on it
    Wg = mid + Rg[:, :, 2] * (rn + .0030 + .0085 * opn)[:, None] - Xg * (.0125 + H[6] * up_[:, 0] - .003 * turn)[:, None] + u * (.014 * np.sin(np.pi * ss(6.84, 7.10, T)) + (.0014 if sd > 0 else -.0018) * up_[:, 0])[:, None]
    for wt, Wt, Xt, Zt in ((fly, Wf, Xf, Zf), (gr, Wg, Xg, Zg)): b = wt[:, None]; W = W * (1 - b) + Wt * b; X = unit(X * (1 - b) + Xt * b); Zn = unit(Zn * (1 - b) + Zt * b)
    for key in w: w[key] = w[key] * (1 - fly) * (1 - gr)
    w["reach"] = w["reach"] + fly + gr * opn * .75; w["relax"] = w["relax"] + gr * opn * .25; w["grip"] = gr * (1.02 - opn); down = (w["press"] + w["splay"] + w["hook"]) / (sum(w.values()) + 1e-9); flex, spread = fingers(**w)
    # shoulder, reach limit (a paw never outruns the arm: it waits at full reach), elbow
    held = ss(6.84, 7.05, T); S = e + f * .002 + l * sd * .019 - u * .044; h = np.clip(.013 - under(T, S[:, None] + f[:, None] * np.array([0, .012])[None, :, None]).min(1), 0, .024); h = np.convolve(np.pad(h, 9, "edge"), KERN, "valid"); S = S + u * h[:, None]; d = W - S; L = np.linalg.norm(d, axis=1); lim = np.where(L > .100, .100 + .008 * (1 - np.exp(-(L - .100) / .008)), L); W = S + d * (lim / L)[:, None]; S = shoulder(S, W, f, u, 1 - held)
    Rw = frame(X, Zn)                                                                                          # planted: every claw is brought down on the moss, the wood or the leaves under it
    for j in range(len(E)):
        i = int(np.argmin(np.abs(T - (t0[j] + min(t1[j], t0[j] + .5)) / 2))); q = settle(j, sd, E[j][5], N[j], W[i], Rw[i], flex[i], spread[i]); m = down * (k == j) + down * (k2 == j) * (k != j) * (sw > .5); flex[:, :, 0] += m[:, None] * q; flex[:, :, 1] += m[:, None] * q * .5
    hold = gr * np.clip(1.05 - opn, 0, 1); i = np.nonzero(hold > .02)[0]; q = np.zeros((len(T), 4))                                                         # holding the nut: every finger pad on its skin
    for j in i[::3]: q[j] = clasp(sd, ac[j], A[j], W[j], Rw[j], flex[j], spread[j])
    if len(i): q[i] = np.stack([np.interp(i, i[::3], q[i[::3], n]) for n in range(4)], 1); q *= np.where(q < 0, gr[:, None], hold[:, None]); flex[:, :, 0] += q; flex[:, :, 1] += q * .5        # a finger that must open to stay out of the nut opens all the way
    return dict(S=S, C=e - f * .021 + l * sd * .0065 - u * .052, E=elbow_out(T, S, W, -f * .4 + l * sd * .6 - u * .9, sd), W=W, R=Rw, flex=flex, spread=spread), ac

KERN = np.exp(-.5 * (np.arange(-9, 10) / 3.2) ** 2); KERN = KERN / KERN.sum()                             # evens out one frame either way
def under(T, P):
    """Height of points P (n,k,3) at times T above what lies under the arm then: wood of the hollow, moss of the branch, leaves. Nothing in the air: a metre."""
    n, k = P.shape[:2]; r = np.full((n, k), 1.); a = (T > .55) & (T < 1.62); b = (T >= 1.62) & (T < 5.03); c = T > track.T_LAND - .04
    if a.any(): r[a] = gap("rim", P[a].reshape(-1, 3), Z).reshape(-1, k)
    if b.any(): r[b] = np.where(P[b][..., 0] > .46, limb_gap(P[b].reshape(-1, 3), MOSS).reshape(-1, k), 1.)
    if c.any(): r[c] = P[c][..., 2] - bed(P[c][..., 0].ravel(), P[c][..., 1].ravel()).reshape(-1, k)
    return r
def elbow_out(T, S, W, pole, sd):
    """The elbow hangs down while there is room under it and swings outwards, no further than needed and never above the shoulder, where moss or leaves are in the way: a forearm may brush through soft moss, it never dives into it."""
    d = unit(W - S); b1 = unit(pole - d * (pole * d).sum(-1, keepdims=True)); b2 = sd * np.cross(d, b1); th = np.radians(np.arange(0, 86, 5.)); a = np.array([0, .15, .3, .45, .6, .75, .88]); need = .0060 - .0020 * a; c = np.array([.45, .7]); G = []
    for q in th: E = elbow(S, W, b1 * np.cos(q) + b2 * np.sin(q)); G.append(np.minimum((under(T, E[:, None] + (W - E)[:, None] * a[None, :, None]) - need).min(1), (under(T, S[:, None] + (E - S)[:, None] * c[None, :, None]) - .004).min(1)))
    G = np.array(G); ok = G >= 0; i = np.where(ok.any(0), ok.argmax(0), G.argmax(0)); q = th[i]; q = np.array([q[max(0, j - 2):j + 3].max() for j in range(len(q))]); q = np.convolve(np.pad(q, 9, "edge"), KERN, "valid")
    return elbow(S, W, b1 * np.cos(q)[:, None] + b2 * np.sin(q)[:, None])
def near():
    """Distance from the eye to what the paws are doing (knuckles of the nearer paw, then the acorn), smoothed: Prompt 5 focuses here."""
    e = track.eye(T3); d = []
    for sd in (1, -1): q, ac = perform(sd); d.append(np.linalg.norm(q["W"] + q["R"][:, :, 0] * (PALM + .003) - e, axis=1))
    d = np.minimum(*d); gr = ss(6.9, 7.1, T3); d = d * (1 - gr) + np.linalg.norm(ac - e, axis=1) * gr; w = ss(.45, .80, T3); d = np.clip(d * w + .12 * (1 - w), .055, .13); k = np.exp(-.5 * (np.arange(-24, 25) / 9.) ** 2); return np.convolve(np.pad(d, 24, "edge"), k / k.sum(), "valid")

def build():
    shape = pawmesh.build(); LIMBS.clear()
    for sd in (1, -1): q, ac = perform(sd); LIMBS.append(Limb(sd, shape, q))
    e, f, u, _ = body(T3); drive(bpy.data.objects["acorn"], F3, ac, acorn_turn(T3, e, f, u))
def pose(f):
    """Bring skin, claws and coat to frame f (called by build.frame)."""
    for q in LIMBS: q.set(f)
