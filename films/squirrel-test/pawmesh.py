"""One squirrel forelimb as a single skin: bones, a blended shape round them, weights that bend it, hooked claws, and the roots of its fur.
Built in memory at set-up (about 4 seconds), no files. Rest pose: wrist at 0, fingers towards +x, back of the hand up (+z), thumb side +y (left limb).
Adapted from geo_paw.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md). Ours differs in: finger and claw lengths, hair counts and lengths
(more hair on hand and fingers), locks that also reach the hand, a belly value for the cream underside, and no stored files."""
import numpy as np
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
from world import ss, unit
MM = 1e-3
# ---------------------------------------------------------------- skeleton in millimetres. 0 forearm, 1-4 palm bones, 5-16 finger bones (three each), 17 upper arm, 18 this side of the chest
KN = np.array([[11.6, 4.2, .9], [12.9, 1.4, 1.25], [12.6, -1.5, 1.2], [10.8, -4.2, .7]])           # knuckles
SPREAD = np.radians([14, 4, -5, -18]); LEN = np.array([[5.2, 4.0, 2.8], [6.1, 4.7, 3.0], [6.2, 4.8, 3.0], [5.0, 3.8, 2.7]])
CLAW = (8.6, 9.8, 9.9, 8.3)
EL = np.array([-50., 0, 2.6]); BEND = np.radians(130); UD = np.array([np.cos(BEND), 0, np.sin(BEND)]); UN = np.array([UD[2], 0, -UD[0]]); SHO = EL + UD * 40       # elbow, direction and back side of the upper arm, shoulder
CD = np.array([np.cos(np.radians(172)), 0, np.sin(np.radians(172))]); CHE = SHO + CD * 34                  # from the shoulder back along the chest: the arm grows out of a body, never out of nothing

def skeleton():
    B = [(EL, np.zeros(3), 5.0, 2.8)]; par = [-1]
    for k in KN: B.append((np.array([1., k[1] * .3, .1]), k, 2.2, 1.75)); par.append(0)
    for i in range(4):
        p, up = KN[i].copy(), 1 + i
        for j, pitch in enumerate(np.radians([-8, -20, -30])):
            d = np.array([np.cos(SPREAD[i]) * np.cos(pitch), np.sin(SPREAD[i]) * np.cos(pitch), np.sin(pitch)]); q = p + d * LEN[i, j]; r = (1.40, 1.17, 1.00, .88); B.append((p, q, r[j], r[j + 1])); par.append(up); up = len(B) - 1; p = q
    B.append((EL, SHO, 4.9, 6.8)); par.append(0); B.append((SHO, CHE, 7.0, 11.5)); par.append(17)
    return np.array([b[0] for b in B]), np.array([b[1] for b in B]), np.array([b[2] for b in B]), np.array([b[3] for b in B]), np.array(par)
H, T, R0, R1, PAR = skeleton()
def grow(P):
    """A squirrel's hand is long for its arm (print about 4 cm with claws): from the wrist on, a fifth longer, a little wider, hardly thicker."""
    P = np.asarray(P, float); x = P[..., 0]; s = ss(-6, 6, x); return np.stack([x + .20 * np.where(x > 6, x, 6 * s * np.clip(x / 6 * .5 + .5, 0, 1)), P[..., 1] * (1 + .14 * s), P[..., 2] * (1 + .04 * s)], -1)

# ---------------------------------------------------------------- the shape: distance to the bones, melted together
def seg(P, a, b): ab = b - a; t = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(P - a - t[..., None] * ab, axis=-1), t
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def bone(P, b): d, t = seg(P, H[b], T[b]); return d - (R0[b] + (R1[b] - R0[b]) * t), t
def ball(P, c, r): return np.linalg.norm(P - np.asarray(c, float), axis=-1) - r
def arm(P):
    e, t = bone(P, 0); e = e - .75 * np.sin(np.pi * np.clip(t * 1.5, 0, 1)) ** 2                    # forearm muscle
    return smin(smin(smin(e, bone(P, 17)[0], 3.), ball(P, EL + [-1.6, 0, -1.8], 3.9), 2.), bone(P, 18)[0], 4.)
def hand(P):
    palm = bone(P, 1)[0]
    for b in (2, 3, 4): palm = smin(palm, bone(P, b)[0], 1.6)
    s = smin(arm(P), palm, 4.2)                                                                      # long soft wrist, no collar
    for c, r in (((3.0, 3.6, -.7), 1.35), ((5.2, 4.7, -.9), 1.05)): s = smin(s, ball(P, c, r), .8)   # the small thumb
    for c, r in (((3.2, 2.1, -1.9), 1.75), ((3.0, -2.2, -1.9), 1.85), ((10.6, 3.2, -1.25), 1.55), ((11.6, 0, -1.2), 1.7), ((10.2, -3.1, -1.25), 1.55)): s = smin(s, ball(P, c, r), .6)        # five pads
    for i in range(4):
        f = None
        for j in range(3): d, t = bone(P, 5 + 3 * i + j); d = d - .10 * np.cos(t * 2 * np.pi); f = d if f is None else smin(f, d, .45)                                                       # a finger swells at its joints
        s = smin(s, smin(f, ball(P, T[7 + 3 * i] + [-.7, 0, -.60], 1.06), .4), .55)                  # and ends in a pad
    return s
def cubes(fn, ax, h): V, F, _, _ = marching_cubes(fn(np.stack(np.meshgrid(*ax, indexing="ij"), -1).astype(np.float32)), 0, spacing=(h, h, h)); return V + [a[0] for a in ax], F[:, ::-1]
def surface():
    h, k = .30, .75; V1, F1 = cubes(hand, [np.arange(-30, 30, h), np.arange(-10, 10, h), np.arange(-9.5, 9.5, h)], h); V2, F2 = cubes(arm, [np.arange(-124, -28.6, k), np.arange(-13, 13.1, k), np.arange(-10, 52, k)], k)
    F1 = F1[(V1[:, 0] > -29.6)[F1].all(1)]; u = np.unique(F1); r = np.zeros(len(V1), int); r[u] = np.arange(len(u)); V1, F1 = V1[u], r[F1]; V = np.concatenate([V1, V2]); out = []
    for F in (F1, F2 + len(V1)):                                                                     # faces look outwards
        n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); c = V[F].mean(1); on = np.where((c[:, 0] < EL[0])[:, None], EL + UD * ((c - EL) @ UD)[:, None], np.stack([c[:, 0], 0 * c[:, 0], EL[2] * np.clip(c[:, 0] / EL[0], 0, 1)], 1))
        out.append(F if (n * (c - on)).sum(1).mean() > 0 else F[:, ::-1])
    return V, np.concatenate(out)
def weights(V):
    """How much each bone moves each point: soft along a finger, 11 mm round the wrist and the elbow."""
    D = np.stack([seg(V, H[b], T[b])[0] - .5 * (R0[b] + R1[b]) for b in range(19)], 1); W = np.zeros_like(D); own = np.stack([D[:, 5 + 3 * i:8 + 3 * i].min(1) for i in range(4)], 1).argmin(1)
    for i in range(4): m = own == i; al = [1, 2, 3, 4] + [5 + 3 * i + j for j in range(3)]; d = D[np.ix_(m, al)]; w = np.exp(-(d - d.min(1, keepdims=True)) / .42); w[w < .02] = 0; W[np.ix_(m, al)] = w / w.sum(1, keepdims=True)
    k = ss(-6., 5., V[:, 0]); W = W * k[:, None]; W[:, 0] = 1 - k; u = ss(-5.5, 5.5, (V - EL) @ unit(UD - unit(T[0] - EL))) * (V[:, 0] < -30); W = W * (1 - u[:, None]); W[:, 17] = u; c = ss(-6.5, 6.5, (V - SHO) @ unit(CD + UD)) * (V[:, 0] < -56); W = W * (1 - c[:, None]); W[:, 18] = c; return W, own
def claws():
    """Hooks, flat at the sides, set on the last finger bone. c runs from 0 (root) to 1 (tip)."""
    V, F, B, C, o, m, k = [], [], [], [], 0, 28, 14
    for i in range(4):
        b = 7 + 3 * i; d = unit(T[b] - H[b]); sd = unit(np.cross([0, 0, 1.], d)); up = np.cross(d, sd); s = np.linspace(0, 1, m); a = np.radians(18 - 74 * s ** 1.15); t = np.cos(a)[:, None] * d + np.sin(a)[:, None] * up; n = -np.sin(a)[:, None] * d + np.cos(a)[:, None] * up
        c = T[b] + up * .36 + np.concatenate([np.zeros((1, 3)), np.cumsum(t * CLAW[i] / m, 0)[:-1]]) - t * .9; r = (1 - s) ** .72 + .02; th = np.linspace(0, 2 * np.pi, k, endpoint=False)
        P = c[:, None] + (sd * np.cos(th)[:, None])[None] * (.62 * r)[:, None, None] + n[:, None] * (np.sin(th)[None, :, None] * (1.12 * r)[:, None, None]); q = np.arange(m * k).reshape(m, k); q2 = np.roll(q, -1, 1); V.append(P.reshape(-1, 3)); F.append(np.stack([q[:-1], q2[:-1], q2[1:], q[1:]], -1).reshape(-1, 4) + o); o += m * k; B += [b] * (m * k); C.append(np.repeat(s, k))
    return np.concatenate(V), np.concatenate(F), np.array(B), np.concatenate(C)

# ---------------------------------------------------------------- fur
def fur(V, F, W, own, n=182000, locks=7600, seed=5):
    """Hair roots spread over the skin, four points each, combed towards the hand; tips drawn together in locks, 7 in 100 are long guard hairs.
    The palm and the finger pads stay bare. Offsets are kept in the frame of the root's triangle, so the coat follows every bend."""
    g = np.random.default_rng(seed); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; N = np.cross(b - a, c - a); A = np.linalg.norm(N, axis=1) / 2; N = unit(N); cc = (a + b + c) / 3; wf, wc = W[F, 17].mean(1), W[F, 18].mean(1)
    lx = cc[:, 0] * (1 - wf - wc) + (EL[0] - np.clip((cc - EL) @ UD, 0, None)) * wf + (EL[0] - 40 - np.clip((cc - SHO) @ CD, 0, None)) * wc                       # millimetres along the limb, wrist = 0
    back = ss(-.55, .10, N[:, 2]); tip = np.array([GT[7 + 3 * k][0] for k in range(4)])[own[F[:, 0]]]; dens = np.where(cc[:, 0] < 0, 1., back * (2.6 + .9 * ss(11.5, 14.5, cc[:, 0]))) * (1 - .92 * ss(-.9, .7, cc[:, 0] - tip + 1. - 1.5 * ss(-.2, .3, N[:, 2]))) * np.where(lx < -62, .6, 1) * np.where(lx < -92, .8, 1)
    cs = np.cumsum(A * dens); ti = np.searchsorted(cs, g.random(n) * cs[-1]); u = g.random((n, 2)); fl = u.sum(1) > 1; u[fl] = 1 - u[fl]; ba = np.stack([1 - u.sum(1), u[:, 0], u[:, 1]], 1); root = (V[F[ti]] * ba[..., None]).sum(1); nr = N[ti]; w, w3 = wf[ti], wc[ti]; x = lx[ti]; guard = g.random(n) < .07
    ln = .74 + 1.73 * (1 - ss(6, 15, x)) + 1.9 * (1 - ss(-13, 1, x)) + 2.7 * (1 - ss(-42, -12, x)) + .7 * (1 - ss(-60, -36, x)) + 1.6 * (1 - ss(-106, -84, x)); ln = ln * g.uniform(.62, 1.15, n) * np.where(guard & (x > -84), 1.42, 1); lift = (.12 + .06 * (1 - ss(8, 14, x)) + .28 * (1 - ss(-22, 3, x))) * np.where(guard, 1.3, 1) * g.uniform(.7, 1.3, n)
    ax = np.array([1., 0, 0])[None] * (1 - w - w3)[:, None] - UD[None] * w[:, None] - CD[None] * w3[:, None]; di = unit(ax - nr * (nr * ax).sum(1, keepdims=True)); di = unit(di + g.normal(0, .13, (n, 3))); di = unit(di - nr * (di * nr).sum(1, keepdims=True))
    ci = g.choice(n, locks, False); cl = cKDTree(root[ci]).query(root)[1]; jit = g.normal(0, 1, (locks, 3))[cl] * .24 + g.normal(0, .10, (n, 3)); pull = root[ci][cl] - root; pull -= nr * (pull * nr).sum(1, keepdims=True); pull = np.where(guard[:, None], 0, pull) * (.72 - .30 * ss(4, 14, x))[:, None]; pull *= np.minimum(1, 2.6 / (np.linalg.norm(pull, axis=1, keepdims=True) + 1e-9))
    s = np.array([0, .3, .65, 1.])[None, :, None]; off = (di[:, None] * s + nr[:, None] * (lift[:, None, None] * s * (1.55 - .75 * s)) + jit[:, None] * s ** 2 * .55) * ln[:, None, None] + pull[:, None] * s ** 1.3
    e1 = unit(b - a); tri = np.stack([e1, np.cross(N, e1), N], 1)[ti]; loc = np.einsum("nij,nkj->nki", tri, off)
    up = nr[:, 2] * (1 - w - w3) + (nr @ UN) * w + (.9 - 1.9 * ss(-.25, .55, nr[:, 1])) * w3; hue = np.clip(.58 * g.random(n) + .42 * g.random(locks)[cl], 0, 1); hue = np.where(guard & (g.random(n) < .55), 1.5, hue)                         # 1.5 marks the near-black guard hairs
    return dict(ti=ti, ba=ba, loc=loc * MM, hx=x * MM, hz=up, hue=hue)

def claw_points(side, W, R, flex, spread, pts=None):
    """Tips of the four claws (4,3) of a hand at W, turned by R, fingers bent by flex (4,3) and spread (4): plain bone arithmetic, for setting a paw down. pts = PADS: the finger pads, for holding the nut."""
    pts = TIPS if pts is None else pts
    out = []; m = np.array([1., side, 1.])
    for i in range(4):
        A, t = R, W
        for j in range(3):
            b = 5 + 3 * i + j; h, d = GH[b] * m, (GT[b] - GH[b]) * m; ax = unit(np.cross([0, 0, 1.], d)); L = _turn(ax, flex[i, j]); L = _turn(np.array([0, 0, 1.]), spread[i] * side) @ L if j == 0 else L; A2 = A @ L; t = A @ h * MM + t - A2 @ h * MM; A = A2
        out.append(A @ (pts[i] * m) * MM + t)
    return np.array(out)
def _turn(a, w): c, s = np.cos(w), np.sin(w); x, y, z = a; K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + s * K + (1 - c) * K @ K
TIPS = grow(claws()[0].reshape(4, -1, 3)[:, -1]); PADS = grow(np.array([T[7 + 3 * i] + [-.7, 0, -1.6] for i in range(4)])); GH, GT = grow(H), grow(T)

def build():
    """Everything in metres."""
    V, F = surface(); W, own = weights(V); V = grow(V); CV, CF, CB, CC = claws(); return dict(V=V * MM, F=F, W=W, H=GH * MM, T=GT * MM, PAR=PAR, CV=grow(CV) * MM, CF=CF, CB=CB, CC=CC, **fur(V, F, W, own))
if __name__ == "__main__":
    import time; t = time.time(); d = build(); x = d["hx"] * 1000; print("%.1f s" % (time.time() - t), "skin", d["V"].shape, "weights", bool(np.allclose(d["W"].sum(1), 1)), "hairs on fingers %d, hand %d, forearm %d, upper arm %d" % ((x > 13).sum(), ((x > 0) & (x <= 13)).sum(), ((x > -50) & (x <= 0)).sum(), ((x > -90) & (x <= -50)).sum()), "length mm %.2f to %.2f" % tuple(np.linalg.norm(d["loc"][:, 3], axis=1)[[np.argmin(np.linalg.norm(d["loc"][:, 3], axis=1)), np.argmax(np.linalg.norm(d["loc"][:, 3], axis=1))]] * 1000))
