"""Shared maths and layout of the set. Metres, z up. Pure numpy, so the same numbers drive meshes, camera and paws."""
import numpy as np
Z = np.array([0., 0., 1.])
def ss(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def unit(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)

def _h(ix, iy, iz, seed):
    h = (ix * 374761393 + iy * 668265263 + iz * 1274126177 + seed * 974711) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1103515245) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFF) / 65535.0
def vnoise(p, seed=0):
    """Smooth value noise 0..1 for points (..., 3)."""
    p = np.asarray(p, float); i = np.floor(p).astype(np.int64); f = p - i; f = f * f * (3 - 2 * f); o = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[..., 0] if dx else 1 - f[..., 0]) * (f[..., 1] if dy else 1 - f[..., 1]) * (f[..., 2] if dz else 1 - f[..., 2])
                o = o + w * _h(i[..., 0] + dx, i[..., 1] + dy, i[..., 2] + dz, seed)
    return o
def fbm(p, seed=0, octaves=5, gain=.5):
    p = np.asarray(p, float); o = 0; a = 1; s = 0
    for k in range(octaves): o = o + a * vnoise(p * 2 ** k + 17.3 * k, seed + k); s += a; a *= gain
    return o / s
def ridged(p, seed=0, octaves=4):
    p = np.asarray(p, float); o = 0; a = 1; s = 0
    for k in range(octaves): o = o + a * (1 - np.abs(2 * vnoise(p * 2 ** k + 9.1 * k, seed + k) - 1)) ** 2; s += a; a *= .5
    return o / s
def p3(x, y, z=0.): x, y, z = np.broadcast_arrays(np.asarray(x, float), y, z); return np.stack([x, y, z], -1)

# ---------------------------------------------------------------- layout
HOLE = dict(z=1.52, a=.066, b=.078, depth=.30)          # hollow mouth on the +x side of the home oak (half width, half height)
LAND = np.array([4.02, .10]); ACORN = np.array([4.30, .13])   # where it lands, where the acorn lies
RIM = np.array([(.378, .025), (.372, -.034)])                                                                 # left and right wrist on the lower lip of the hollow
STEPS = np.array([(LAND[0] + .088, LAND[1] + .026), (LAND[0] + .088, LAND[1] - .026), (LAND[0] + .150, LAND[1] + .026), (LAND[0] + .150, LAND[1] - .026), (ACORN[0] - .038, ACORN[1] + .027), (ACORN[0] - .026, ACORN[1] - .041)])      # where the paws come down on the leaves: landing, hop, at the nut; left then right
BED = {}                                                 # height of the leaf bed there, filled by plants.press
def bed(x, y):
    """Top of the fallen leaves at points close to the footfalls; elsewhere a mean height."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if "H" not in BED: return ground(x, y) + .030
    H, i, j = BED["H"], np.floor((x - BED["lo"][0]) / BED["D"]).astype(int), np.floor((y - BED["lo"][1]) / BED["D"]).astype(int); ok = (i >= 0) & (i < H.shape[0]) & (j >= 0) & (j < H.shape[1]); return np.where(ok, H[np.clip(i, 0, H.shape[0] - 1), np.clip(j, 0, H.shape[1] - 1)], ground(x, y) + .02)
def trunk_R(z): return .40 + .24 * np.exp(-np.clip(z, 0, None) / .30) - .004 * np.asarray(z, float)
def limb_axis(s):
    """Centre line of the mossy limb, s = metres from the trunk axis."""
    s = np.asarray(s, float); return p3(s, .11 * np.sin(1.05 * s + .3) * ss(.3, 1.6, s) + .015 * np.sin(4.1 * s), 1.335 - .035 * s + .035 * np.sin(1.4 * s - .4) * ss(.3, 1.2, s))
def limb_r(s): s = np.asarray(s, float); return .086 * np.clip(1 - s / 3.9, .02, 1) ** .7 + .035 * np.exp(-(s / .30) ** 2)
def limb_lump(s, ph):
    """Moss cushions: how far the limb bulges at s metres along and angle ph round it (0 = top). Shared by the branch, its moss and the paws."""
    s = np.asarray(s, float); ph = np.asarray(ph, float); q = p3(s * 15., np.sin(ph) * 1.5, np.cos(ph) * 1.5); return .011 * ss(.34, .74, fbm(q, 45, 3)) * np.clip(np.cos(ph) + .25, 0, 1) * (1 - ss(3.0, 3.6, s))
def limb_disp(s, ph):
    """Everything that lifts the branch off its smooth round form: bark ridges, bends, moss cushions, old twig scars. The moss and the paws sit on this surface, not under it."""
    s = np.asarray(s, float); ph = np.asarray(ph, float); r = limb_r(s); c, w = np.sin(ph), -np.cos(ph); d = .0045 * (ridged(p3(s * 7., c * r * 62, w * r * 62), 41, 4) - .45) * np.clip(r / .05, .25, 1) + .012 * (fbm(p3(s * 2.5, c, w), 43, 3) - .5)
    for k, a in ((.95, .020), (1.72, .016), (2.44, .014), (2.92, .010)): d = d + a * np.exp(-((s - k) / .05) ** 2) * (.5 + .5 * (c * np.cos(k * 5) + w * np.sin(k * 5)))
    return d + limb_lump(s, ph)
def limb_gap(p, h=0.):
    """How far points p (n,3) are above the surface of the branch (raised by h), measured square to its centre line; negative = inside."""
    p = np.atleast_2d(np.asarray(p, float)); s = p[:, 0].copy()
    for _ in range(4): a = limb_axis(s); T = unit(limb_axis(s + .01) - a); s = s + ((p - a) * T).sum(1)
    a = limb_axis(s); T = unit(limb_axis(s + .01) - a); A = unit(np.cross(T, Z)); up = np.cross(A, T); d = p - a; u, v = (d * up).sum(1), -(d * A).sum(1); return np.hypot(u, v) - (limb_r(s) + h + limb_disp(s, np.arctan2(v, u)))
def ground(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); q = p3(x, y)
    z = .9 * (fbm(q * .05, 3, 3) - .5) + .34 * (fbm(q * .33, 7, 4) - .5) + .06 * (fbm(q * 2.1, 11, 4) - .5)
    r = np.hypot(x, y); z = z + .16 * np.exp(-r / .9)                                   # the oak stands on a low mound
    d = np.hypot(x - LAND[0], y - LAND[1]); return z * (1 - .75 * np.exp(-(d / 1.2) ** 2))  # a calmer bed where it lands
G0 = float(ground(*LAND))
