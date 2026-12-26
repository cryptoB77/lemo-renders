"""Step 3: the paws. Two squirrel forelimbs, each one continuous skin with claws and a coat of 150,000 hairs, posed from the eye's path so that a planted paw never slides.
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
def skin_mat():
    """Dark, finely wrinkled skin: seen only on the pads and between hairs, so no pink ever shines through the coat."""
    m = Mat("pawskin"); g = m.n("ShaderNodeAttribute", None, "Vector", attribute_name="rest"); n = m.noise(g, 1400., 4, .6); v = m.voro(g, 1500., "DISTANCE_TO_EDGE"); z = m.n("ShaderNodeSeparateXYZ", {0: g}, 2)
    col = m.mix(n, (.022, .015, .013, 1), (.056, .037, .031, 1)); col = m.mix(m.step(z, -.0005, -.0026), col, (.082, .053, .045, 1)); col = m.mix(m.step(v, .10, 0.), col, (.013, .009, .008, 1))
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .46, "Specular IOR Level": .45, "Subsurface Weight": .10, "Subsurface Scale": .0012, "Normal": m.bump(n, .00010, .6, m.bump(m.step(v, 0, .15), .00012, .7))}))
def claw_mat():
    """Horn: near black at the root, a paler, slightly clear tip."""
    m = Mat("claw"); col = m.ramp(m.attr("c"), [(0, (.020, .012, .009)), (.5, (.030, .019, .013)), (.86, (.085, .056, .036)), (1, (.20, .145, .100))]); return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .24, "Specular IOR Level": .6}))
def fur_mat():
    """Red-squirrel coat. Along a hair: slate root, russet band, on some a pale tip, a few near black. The hand is a deeper rust than the arm, the fingers deeper still, the underside of the arm is cream."""
    m = Mat("fur"); hx, hz, hue = m.attr("hx"), m.attr("hz"), m.attr("hue"); ic = m.n("ShaderNodeHairInfo", None, "Intercept"); h = m.math("MINIMUM", hue, 1.); black = m.math("GREATER_THAN", hue, 1.2); hsv = lambda c, h_, s, v: m.n("ShaderNodeHueSaturation", {"Color": c, "Hue": h_, "Saturation": s, "Value": v})
    arm = m.ramp(h, [(0, (.030, .0095, .0038)), (.45, (.080, .0230, .0066)), (.8, (.130, .044, .0125)), (1, (.180, .078, .028))]); hand = m.ramp(h, [(0, (.022, .0078, .0036)), (.5, (.058, .0180, .0060)), (1, (.128, .049, .0165))]); fin = m.ramp(h, [(0, (.017, .0072, .0040)), (.5, (.042, .0155, .0066)), (1, (.092, .038, .0160))])
    col = m.mix(m.step(hx, -.020, .002), arm, hand); col = m.mix(m.step(hx, .010, .017), col, fin); col = m.mix(m.math("MULTIPLY", m.step(hz, -.25, -.75), m.step(hx, .000, -.006)), col, m.mix(h, (.20, .145, .092, 1), (.40, .31, .215, 1)))
    col = m.mix(m.step(ic, .02, .48), hsv(col, .5, .38, .40), col); pale = m.math("GREATER_THAN", m.math("FRACT", m.math("MULTIPLY", hue, 7.31)), .55); col = m.mix(m.math("MULTIPLY", m.step(ic, .68, .92), pale), col, hsv(col, .512, .82, 1.75)); col = m.mix(m.math("MULTIPLY", black, m.step(ic, .12, .5)), col, (.0095, .0060, .0045, 1))
    p = m.node("ShaderNodeBsdfHairPrincipled", {"Color": col, "Roughness": .34, "Radial Roughness": .48, "IOR": 1.36, "Random Roughness": .3}, model="CHIANG", parametrization="COLOR"); return m.out(p.outputs[0])

class Limb:
    """Skin and claws carry a speed for every point. Blurring each hair by itself would take hours, so the coat is cut at wrist and elbow
    and every piece is blurred as a whole with its bone: right in the middle of the shutter, swept along at its ends."""
    PARTS = (("hand", 1), ("fore", 0), ("upper", 17))
    def __init__(s, sd, shape, q):
        s.p = p = Paw(shape, sd); s.q = q; tag = "L" if sd > 0 else "R"; get = lambda k, f: bpy.data.materials.get(k) or f(); s.skin = mesh("skin_" + tag, p.V, p.F, get("pawskin", skin_mat), None, dict(rest=p.V)); s.claw = mesh("claws_" + tag, p.CV, p.CF, get("claw", claw_mat), None, dict(c=p.CC))
        r = np.where(p.hx > .010, .000032, np.where(p.hx > -.004, .000038, .000044)) * np.where(p.hue > 1.2, 1.35, 1); s.ix = [np.nonzero(m)[0] for m in (p.hx > -.002, (p.hx <= -.002) & (p.hx > -.050), p.hx <= -.050)]
        s.fur = [hair("fur_%s_%s" % (k, tag), np.zeros((len(i), 4, 3)), r[i, None] * np.array([1., .95, .62, .10])[None], get("fur", fur_mat), dict(hx=p.hx[i], hz=p.hz[i], hue=p.hue[i])) for (k, _), i in zip(s.PARTS, s.ix)]
        L = [[] for _ in s.PARTS]; M = [[] for _ in s.PARTS]                                              # the sweep of each piece, relative to the middle of the shutter
        for f in range(track.NF):
            B = [p.rigid(*s.at(3 * f + j)) for j in range(3)]
            for j, (_, b) in enumerate(s.PARTS):
                for rot, mid in B: L[j].append(mid[b]); M[j].append(rot[b] @ B[1][0][b].T)
        for o, l, m in zip(s.fur, L, M): drive(o, F3, np.array(l), np.array(m)); o.cycles.use_deform_motion = False
    def at(s, i): return tuple(s.q[k][i] for k in ("W", "R", "E", "flex", "spread", "S"))
    def set(s, f):
        A, C = s.p.pose(*s.at(3 * f + 1)); P = s.p.coat(A); mid = s.p.rigid(*s.at(3 * f + 1))[1]; A2, C2 = s.p.pose(*s.at(3 * f + 2)); h = .25 / track.FPS
        for o, a, b in ((s.skin, A, A2), (s.claw, C, C2)):
            me = o.data; me.vertices.foreach_set("co", a.astype(np.float32).ravel()); v = me.attributes.get("velocity") or me.attributes.new("velocity", "FLOAT_VECTOR", "POINT"); v.data.foreach_set("vector", ((b - a) / h).astype(np.float32).ravel()); me.update()
        for o, i, (_, b) in zip(s.fur, s.ix, s.PARTS): o.data.attributes["position"].data.foreach_set("vector", (P[i] - mid[b]).astype(np.float32).ravel()); o.data.update_tag(); o.update_tag()

# ---------------------------------------------------------------- the performance
def body(T):
    e = track.eye(T); v = (track.eye(T + .02) - track.eye(T - .02)) / .04; v[:, 2] = 0; w = np.clip(np.linalg.norm(v, axis=1) / .3, 0, 1)[:, None]; f = unit(unit(v) * w + np.array([1., 0, 0]) * (1 - w) + [1e-6, 0, 0]); u = Z + 0 * f; return e, f, u, np.cross(u, f)
def limb_pt(s, lat, h=.0050):
    """A point on the mossy skin of the branch, s metres along it and lat to the left; h = how high the moss carries a paw."""
    a = limb_axis(s); T = unit(limb_axis(s + .01) - a); A = unit(np.cross(T, Z)); up = np.cross(A, T); r = float(limb_r(s)); ph = lat / r; n = up * math.cos(ph) - A * math.sin(ph); return a + n * (r + h + float(limb_disp(s, ph))), unit(n + up), T
def ground_pt(x, y, h=.036): return np.array([x, y, float(ground(x, y)) + h]), np.array([0, 0, 1.]), np.array([1., 0, 0])
RUN = [2.44 + .36 * k for k in range(6)]                                                                   # touch of the right paw in each bound; the left follows .03 s later
def events(sd):
    """Footfalls of one paw: (touch, lift, point, normal, forward)."""
    late = .03 if sd > 0 else 0.; E = [(.78 + 9 * late, 1.74 + 4 * late, np.array([.410, sd * .026, 1.4515]), unit(np.array([.25, 0, .97])), unit(np.array([1., 0, -.15])))]
    E.append((1.96 + 4 * late, 2.30 + 2 * late, *limb_pt(.605, sd * .020)))
    for t in RUN: t = t + late; E.append((t, t + .125, *limb_pt(float(track.eye(np.array([t]))[0, 0]) + .094 + .1 * late, sd * .0185)))
    E.append((4.60 + late, 5.0, *limb_pt(track.S1 + .090, sd * .0175)))            # planted for the whole stop before the leap
    E.append((track.T_LAND + .02 + .5 * late, 5.94 + late, *ground_pt(LAND[0] + .088, LAND[1] + sd * .026))); E.append((6.14 + late, 6.36 + late, *ground_pt(LAND[0] + .150, LAND[1] + sd * .026)))
    E.append((6.53 + late, 6.84 + 2 * late, *ground_pt(ACORN[0] - .040, ACORN[1] + sd * .031))); return E
def acorn_path(T, e, f, u):
    rest = np.array([ACORN[0], ACORN[1], G0 + .024]); hold = e + f * .071 - u * .029; k = ss(7.12, 7.68, T)[:, None]; return rest * (1 - k) + hold * k + Z * (.012 * np.sin(np.pi * k))
NUT = 1.18                                                                                                # size of the hero acorn against a small one; the hands close to fit
def perform(sd):
    """Everything one forelimb does, three times per frame: shoulder, elbow, wrist, palm frame, finger bend and spread."""
    T = T3; e, f, u, l = body(T); E = events(sd); t0, t1 = (np.array([q[k] for q in E]) for k in (0, 1)); P, N, Fw = (np.array([q[k] for q in E]) for k in (2, 3, 4))
    # the step: held still on the ground; then heel up, fingers folded, forward in a low arc, fingers thrown open, down
    k = np.clip(np.searchsorted(t0, T, "right") - 1, 0, len(E) - 1); k2 = np.minimum(k + 1, len(E) - 1); sw = np.clip((T - t1[k]) / np.maximum(t0[k2] - t1[k], 1e-3), 0, 1) * (k2 > k); a = ss(0, .88, sw)[:, None]
    nn = unit(N[k] * (1 - a) + N[k2] * a); ff = unit(Fw[k] * (1 - a) + Fw[k2] * a); far = np.linalg.norm(P[k2] - P[k], axis=1); arc = np.minimum(.028, .22 * far + .004) * np.sin(np.pi * sw ** .8) ** 1.2; W = P[k] * (1 - a) + P[k2] * a + nn * (.0042 + arc)[:, None]
    pre = (T < t0[0])[:, None]; hid = e + f * .012 + l * sd * .02 - u * .075; a0 = ss(t0[0] - .32, t0[0], T)[:, None]; W = np.where(pre, hid * (1 - a0) + (P[0] + N[0] * .0042) * a0, W); sw = np.where(pre[:, 0], 1 - a0[:, 0] * .999, sw)
    pit = np.radians(-38) * np.exp(-((sw - .12) / .13) ** 2) + np.radians(20) * np.exp(-((sw - .74) / .17) ** 2); pit = np.where(sw > 0, pit, 0)[:, None]; X = unit(ff - np.cross(nn, ff) * sd * .10) * np.cos(pit) + nn * np.sin(pit); Zn = nn * np.cos(pit) - ff * np.sin(pit)
    w = dict(press=(sw <= 0) * 1. + ss(.90, 1, sw), tuck=ss(.02, .22, sw) * (1 - ss(.38, .62, sw)), reach=ss(.40, .66, sw) * (1 - ss(.92, 1, sw)), relax=ss(0, .08, sw) * (1 - ss(.1, .25, sw)) + .02, hook=0 * T, grip=0 * T)
    grab = (ss(track.T_TIP, track.T_TIP + .08, T) * (1 - ss(4.96, 5.0, T)) + ss(.8, .95, T) * (1 - ss(1.6, 1.72, T))) * (sw <= 0); w["hook"] = .75 * grab; w["press"] = w["press"] * (1 - .75 * grab)        # fingers dig in at the hollow's rim and at the tip of the branch
    # in the air: arms forward, hands open
    fly = ss(5.0, 5.14, T) * (1 - ss(track.T_LAND - .07, track.T_LAND - .02, T)); r2 = ss(5.05, 5.4, T)[:, None]; Wf = e + f * (.044 + .050 * r2) + l * sd * (.021 + .010 * r2) - u * (.058 - .022 * r2); Xf = unit(f * .95 + u * .20 + l * sd * .10); Zf = unit(u * .95 - f * .18 + l * sd * .16)
    # at the nut: over it from both sides, closed, turned up as it rises; the left hand holds a little higher; one quick turn of the nut near the end
    ac = acorn_path(T, e, f, u); gr = ss(6.88, 7.10, T); up_ = ss(7.12, 7.66, T)[:, None]; turn = np.exp(-((T - (7.80 if sd > 0 else 7.90)) / .055) ** 2); opn = np.clip(1 - ss(6.98, 7.11, T) + .5 * turn, 0, 1)
    Xg = unit(unit(f * .84 - u * .44 - l * sd * .12) * (1 - up_) + unit(f * .52 + u * .74 - l * sd * .20) * up_); Zg = unit(unit(l * sd * .76 + u * .62 + f * .06) * (1 - up_) + unit(l * sd * .91 - f * .34 + u * .16) * up_)
    Wg = ac + l * sd * (.0137 * NUT + .0085 * opn)[:, None] - Xg * (.0085 * NUT - .003 * turn)[:, None] + Zg * .0018 + u * (.014 * np.sin(np.pi * ss(6.84, 7.10, T)) + (.0016 if sd > 0 else -.0024) * up_[:, 0])[:, None]
    for wt, Wt, Xt, Zt in ((fly, Wf, Xf, Zf), (gr, Wg, Xg, Zg)): b = wt[:, None]; W = W * (1 - b) + Wt * b; X = unit(X * (1 - b) + Xt * b); Zn = unit(Zn * (1 - b) + Zt * b)
    for key in w: w[key] = w[key] * (1 - fly) * (1 - gr)
    w["reach"] = w["reach"] + fly + gr * opn * .75; w["relax"] = w["relax"] + gr * opn * .25; w["grip"] = gr * (1.02 - opn); flex, spread = fingers(**w)
    # shoulder, reach limit (a paw never outruns the arm: it waits at full reach), elbow
    held = ss(6.84, 7.05, T); S = e + f * .002 + l * sd * .019 - u * .044; d = W - S; L = np.linalg.norm(d, axis=1); lim = np.where(L > .100, .100 + .008 * (1 - np.exp(-(L - .100) / .008)), L); W = S + d * (lim / L)[:, None]; S = shoulder(S, W, f, u, 1 - held)
    return dict(S=S, E=elbow(S, W, -f * .4 + l * sd * .6 - u * .9), W=W, R=frame(X, Zn), flex=flex, spread=spread), ac

def near():
    """Distance from the eye to what the paws are doing (knuckles of the nearer paw, then the acorn), smoothed: Prompt 5 focuses here."""
    e = track.eye(T3); d = []
    for sd in (1, -1): q, ac = perform(sd); d.append(np.linalg.norm(q["W"] + q["R"][:, :, 0] * (PALM + .003) - e, axis=1))
    d = np.minimum(*d); gr = ss(6.9, 7.1, T3); d = d * (1 - gr) + np.linalg.norm(ac - e, axis=1) * gr; w = ss(.45, .80, T3); d = np.clip(d * w + .12 * (1 - w), .055, .13); k = np.exp(-.5 * (np.arange(-24, 25) / 9.) ** 2); return np.convolve(np.pad(d, 24, "edge"), k / k.sum(), "valid")

def build():
    shape = pawmesh.build(); LIMBS.clear()
    for sd in (1, -1): q, ac = perform(sd); LIMBS.append(Limb(sd, shape, q))
    o = bpy.data.objects["acorn"]; spin = np.radians(105) + np.radians(55) * ss(7.05, 7.62, T3) + np.radians(34) * ss(7.78, 7.92, T3); c, s = np.cos(spin), np.sin(spin); M = np.zeros((len(T3), 3, 3)); M[:, 0, 0] = c; M[:, 0, 1] = -s; M[:, 1, 0] = s; M[:, 1, 1] = c; M[:, 2, 2] = 1
    tilt = np.array([[.92, 0, .39], [0, 1, 0], [-.39, 0, .92]]); drive(o, F3, ac, M @ tilt)
def pose(f):
    """Bring skin, claws and coat to frame f (called by build.frame)."""
    for q in LIMBS: q.set(f)
