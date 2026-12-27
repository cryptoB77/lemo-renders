"""What moves in the air: loose leaves sailing down through the light, and the small leaves and crumbs that jump when it lands. One object each, three keys a frame, so they blur like everything else.
After Leaves in scene.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md); ours: own times and places, no leaf ever nearer than 40 cm to the eye, they come to rest on the leaf bed, and a burst at the landing."""
import bpy, math, numpy as np
from world import *
from bl import mesh, drive, Mat, link
import track, leafart
def _turn(yaw, roll, pitch):
    """Frames (n,3,3): turned by yaw, then rocked about both level axes."""
    cy, sy, cr, sr, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(roll), np.sin(roll), np.cos(pitch), np.sin(pitch); o, i = 0 * yaw, 0 * yaw + 1; Rz = np.array([[cy, -sy, o], [sy, cy, o], [o, o, i]]); Rx = np.array([[i, o, o], [o, cr, -sr], [o, sr, cr]]); Ry = np.array([[cp, o, sp], [o, i, o], [-sp, o, cp]]); m = lambda a: np.moveaxis(a, 2, 0); return m(Rz) @ m(Rx) @ m(Ry)
def build(seed=71):
    import camera; g = np.random.default_rng(seed); T, F = camera.T3, camera.F3; lm = bpy.data.materials["litter"]; E = track.eye(T)
    when = np.concatenate([g.uniform(.15, 1.7, 5), g.uniform(2.3, 4.6, 8), g.uniform(4.9, 5.6, 4), g.uniform(6.2, 7.9, 8)]); e, M, _ = camera.pose(when); n = len(when); r = g.uniform(.65, 3.0, n); f, side, up = -M[:, :, 2], M[:, :, 0], M[:, :, 1]
    p = e + f * r[:, None] + side * (g.normal(0, .36, n) * r)[:, None] + up * (g.normal(.10, .24, n) * r)[:, None]; v = np.stack([g.normal(-.06, .14, n), g.normal(-.05, .14, n), -g.uniform(.55, 1.0, n)], 1)
    for j in range(n):
        d = T - when[j]; w = g.uniform(2.4, 5.0); ph = g.uniform(0, 6.28, 3); a = g.uniform(.05, .12); az = g.uniform(0, 6.28); th = w * d + ph[0]; P = p[j] + v[j] * d[:, None] + np.stack([a * np.sin(th) * math.cos(az), a * np.sin(th) * math.sin(az), .35 * a * np.cos(2 * th)], 1); roll, pitch, yaw = .95 * np.sin(th + .6), .5 * np.sin(1.3 * w * d + ph[1]), az + g.normal(0, 2.6) * d
        low = ground(P[:, 0], P[:, 1]) + .030; hit = np.nonzero(P[:, 2] < low)[0]
        if len(hit): k = hit[0]; P[k:] = P[k]; P[k:, 2] = low[k]; roll[k:] *= .1; roll[k:] = roll[k]; pitch[k:] = .1 * pitch[k]; yaw[k:] = yaw[k]                                                # it has landed
        if np.linalg.norm(P - E, axis=1).min() < .40: P = P + side[j] * (.45 * np.sign(((p[j] - e[j]) @ side[j]) or 1.))                                                                       # keep clear of the lens
        V, Fa, U = leafart.leaf(g, int(g.choice([0, 1, 2, 7, 10, 11, 4])), 30, 8, g.uniform(.1, .3), g.uniform(-.7, .9), g.uniform(-.3, .8), g.uniform(-.6, .6), .04); o = mesh("loose", (V - [.45, 0, 0]) * g.uniform(.055, .095), Fa, lm, U, dict(hue=np.full(len(V), g.random()))); drive(o, F, P, _turn(yaw, roll, pitch))
    # the landing: small leaves and crumbs jump away from the hands and settle again
    t0 = track.T_LAND + .015; d = np.clip(T - t0, 0, None); cm = Mat("crumb"); cm = cm.out(cm.n("ShaderNodeBsdfPrincipled", {"Base Color": cm.mix(cm.noise(cm.coord(), 900., 3, .6), (.030, .019, .011, 1), (.125, .078, .042, 1)), "Roughness": .9})); ico = np.array([(0, 0, 1.), (.9, 0, .1), (.2, .85, -.1), (-.8, .5, .1), (-.7, -.6, -.1), (.35, -.8, .1), (.1, .05, -.9)]); fi = np.array([(0, 1, 2, 2), (0, 2, 3, 3), (0, 3, 4, 4), (0, 4, 5, 5), (0, 5, 1, 1), (6, 2, 1, 1), (6, 3, 2, 2), (6, 4, 3, 3), (6, 5, 4, 4), (6, 1, 5, 5)])
    for j in range(34):
        leaf_ = j < 12; sd = 1 if j % 2 else -1; q = np.array([LAND[0] + .100 + g.uniform(-.05, .09), LAND[1] + sd * g.uniform(.046, .115)]); out = unit(np.array([g.uniform(-.2, 1.), sd * g.uniform(.4, 1.2)])); vt = g.uniform(.7, 1.1) if leaf_ else g.uniform(2.5, 4.); v0 = g.uniform(.7, 1.7) if leaf_ else g.uniform(.5, 1.25); vh = g.uniform(.25, .75); tau = vt / 9.81; k = tau * (1 - np.exp(-d / tau)); xy = q + out * (vh * k)[:, None]; z0 = float(bed(*q)) + .003; z = z0 - vt * d + (v0 + vt) * k; low = bed(xy[:, 0], xy[:, 1]) + .003; hit = np.nonzero((d > .03) & (z < low))[0]; yaw = g.uniform(0, 6.28) + g.normal(0, 7.) * k * 4; roll = g.normal(0, 9.) * k * 3; pitch = g.normal(0, 7.) * k * 3
        if len(hit): i = hit[0]; xy[i:] = xy[i]; z[i:] = low[i]; yaw[i:] = yaw[i]; s = np.exp(-(T[i:] - T[i]) / .05); roll[i:] = roll[i] * s; pitch[i:] = pitch[i] * s
        if leaf_: V, Fa, U = leafart.leaf(g, int(g.choice([1, 2, 7, 4, 0])), 22, 6, .12, g.uniform(-.4, .6), g.uniform(-.2, .5), g.uniform(-.4, .4), .04); o = mesh("burst", (V - [.45, 0, 0]) * g.uniform(.032, .058), Fa, lm, U, dict(hue=np.full(len(V), g.random())))
        else: o = mesh("burst", ico * g.uniform(.7, 1.3, (7, 3)) * g.uniform(.0007, .0019), fi, cm)
        drive(o, F, np.concatenate([xy, z[:, None]], 1), _turn(yaw, roll, pitch))
