"""Painted oak bark: one tile, 0.8 m round the trunk by 1.6 m along it, painted by code at set-up (a few seconds) and kept in memory, no image files.
Height and colour are made together: long ridges that part and join, broken across into plates, damp dark cracks, worn grey-brown crests, knots the ridges flow round, a green film, lichen.
Method adapted from tex_bark.py and noise.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md). Ours differs in: coarser and older ridges, knots, rain runs, warmer and lighter colours, rosettes of lichen."""
import numpy as np, cv2
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
H, W, SY, SX = 2048, 1024, 1.6, .8                                                                      # pixels and metres; both edges meet, so the tile repeats without a seam
sst = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
C = lambda *c: np.array(c, np.float32)
lerp = lambda a, b, t: a * (1 - np.asarray(t)[..., None]) + b * np.asarray(t)[..., None]
soft = lambda a, s: gaussian_filter(a, s, mode="wrap")
def field(filt, seed):
    """Random field with the given spectrum (cycles per metre), unit variance, endless in both directions."""
    fy, fx = np.fft.fftfreq(H, SY / H)[:, None], np.fft.rfftfreq(W, SX / W)[None]; a = filt(fy, fx); a[0, 0] = 0; o = np.fft.irfft2(np.fft.rfft2(np.random.default_rng(seed).standard_normal((H, W), dtype=np.float32)) * a, s=(H, W)); return ((o - o.mean()) / o.std()).astype(np.float32)
def cloud(scale, seed, beta=1.8, tall=1.): return field(lambda fy, fx: (1. / scale ** 2 + fx ** 2 + (fy * tall) ** 2) ** (-beta / 2), seed)      # tall > 1: drawn out along the trunk
def stripes(gap, spread, run, seed): return field(lambda fy, fx: np.exp(-((fx - 1 / gap) * gap / spread) ** 2 / 2) * np.exp(-(fy * run) ** 2 / 2), seed)
def look(img, y, x): return cv2.remap(np.pad(img, 8, mode="wrap"), (np.mod(x, W) + 8).astype(np.float32), (np.mod(y, H) + 8).astype(np.float32), cv2.INTER_LINEAR)
def cells(cy, cx, seed, y, x):
    """Tiles laid like bricks: (distance to the edge, number, offset from the middle in metres)."""
    g = np.random.default_rng(seed); ny, nx = round(SY / cy), round(SX / cx); cy, cx = SY / ny, SX / nx; j, i = np.mgrid[0:ny, 0:nx]; p = np.stack([((j + .5 + g.uniform(-.42, .42, j.shape)) * cy).ravel(), (((i + .5 + (j % 2) * .5 + g.uniform(-.42, .42, j.shape)) * cx) % SX).ravel()], 1); n = len(p)
    q = np.concatenate([p + [a, b] for a in (-SY, 0, SY) for b in (-SX, 0, SX)]); k = np.tile(np.arange(n), 9); m = (np.abs(q[:, 0] - SY / 2) < SY / 2 + 2 * cy) & (np.abs(q[:, 1] - SX / 2) < SX / 2 + 2 * cx); q, k = q[m], k[m]
    d, i = cKDTree(q / [cy, cx]).query(np.stack([y.ravel() / cy, x.ravel() / cx], 1), k=2, workers=-1); d = d.astype(np.float32).reshape(H, W, 2); i = i[:, 0].reshape(H, W); return d[..., 1] - d[..., 0], k[i], np.stack([y - q[i, 0], x - q[i, 1]], -1).astype(np.float32), n
KNOTS = [(.42, .22, .050), (1.21, .61, .038)]                                                            # (along, round, radius) in metres
def paint():
    """Height in metres (H, W) and colour (H, W, 3)."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); y *= SY / H; x *= SX / W; wx = .017 * cloud(.30, 1, 2.6) + .0034 * cloud(.06, 2, 2.4); wy = .021 * cloud(.25, 3, 2.4); knot = np.zeros((H, W), np.float32); ring = knot.copy()
    for ky, kx, kr in KNOTS:                                                                                # the ridges part before a knot and close behind it
        dy, dx = (y - ky + SY / 2) % SY - SY / 2, (x - kx + SX / 2) % SX - SX / 2; d = np.hypot(dy * .72, dx); wx -= .75 * dx * np.exp(-(d / kr) ** 2) * 1.0; knot = np.maximum(knot, 1 - sst(.35, 1.0, d / kr)); ring = np.where(d < kr * 1.5, np.sin(d / kr * 17 + 1.5 * np.arctan2(dy, dx)), ring)
    px = SX / W; r = stripes(.052, .40, .30, 4); r = look(r, (y + wy) / px, (x + wx) / px) + .30 * cloud(.05, 5, 2.2); ridge = sst(-1.15, .15, r) * (1 - .9 * knot)
    e, k, off, n = cells(.105, .050, 6, y + 1.2 * wy, x + 1.3 * wx + .002 * cloud(.02, 7)); g = np.random.default_rng(9); rough = .05 * cloud(.012, 8); cut = (1 - sst(0, .12, e + rough)) * sst(-.7, .4, cloud(.10, 41, 2.)); seam = 1 - sst(.01, .17, e + rough); plate = g.normal(0, .0017, n)[k] + off[..., 0] * g.normal(0, .055, n)[k] + 2.2 * off[..., 1] * g.normal(0, .055, n)[k]
    e2, k2, off2, n2 = cells(.026, .015, 10, y + .6 * wy, x + .9 * wx + .0025 * cloud(.015, 11)); flake = g.normal(0, .0006, n2)[k2] + (off2 * g.normal(0, .06, (n2, 2))[k2]).sum(-1) - .0008 * (1 - sst(0, .14, e2))
    fib, gra = cloud(.006, 12, 1.7, 9.), cloud(.003, 13, 1.3); h = ridge * .0135 + (plate - .0036 * seam - .0056 * cut) * (.25 + .75 * ridge) + flake * ridge + knot * (.006 + .0011 * ring) + .00042 * fib * (.5 + .5 * ridge) + .0002 * gra + .0006 * np.abs(cloud(.020, 14, 1.9, 2.5)) * ridge; h = h - h.min()
    # the colour follows the form
    cav, cav2 = h - soft(h, 7), h - soft(h, 22); t = np.clip(.8 * sst(.004, .0175, h) + 40 * cav2 + .1, 0, 1); tone, spot = cloud(.25, 15, 2.2), cloud(.04, 16)
    col = lerp(lerp(C(.052, .034, .022), C(.140, .100, .070), sst(0, .5, t)), C(.245, .200, .155), sst(.42, 1., t)); col = lerp(col, col.mean(-1, keepdims=True) * C(1.07, 1., .91), np.clip(.38 + .30 * tone, 0, .85)); col = lerp(col, C(.150, .092, .052) * (1 + .22 * ring)[..., None], .7 * knot)
    col = col * (1 + .15 * spot + .10 * gra + .13 * fib + .26 * (g.random(n)[k] - .5) + np.clip(300 * cav, -.38, .40))[..., None]; col = lerp(col, col * C(1.34, .96, .72), .5 * sst(.8, 1.9, cloud(.05, 17)) * ridge)                                  # fresh rust where a flake came off
    col = lerp(col, col * C(.50, .44, .40), .60 * sst(.7, 1.7, look(cloud(.030, 24, 1.8, 14.), (y + wy) / px, (x + wx) / px)))                                                                                                                      # rain runs
    col = lerp(col, col * C(.74, 1.10, .42) + C(.005, .016, 0.), .60 * sst(.1, 1.6, cloud(.35, 18, 2.4) + .5 * spot) * (.35 + .65 * ridge))                                                                                                        # green film
    f = cloud(.048, 19, 2.1) + .55 * cloud(.20, 20, 2.) + .16 * cloud(.004, 21, 1.2); li = sst(1.40, 1.55, f) * sst(.25, .65, ridge); rim = sst(1.40, 1.52, f) * (1 - sst(1.62, 1.95, f)); col = lerp(col, (C(.285, .315, .235) * (1 + .16 * gra)[..., None]) * (1 + .22 * rim)[..., None], .86 * li); h = h + li * (.0006 + .0004 * np.clip(gra, -1, 2) + .0004 * rim)      # lichen: rosettes with a raised pale rim
    return h - h.min(), np.clip(col, .004, .8)
_IMG = {}
def sheets():
    """The two pictures: colour, and height (1 = top of the highest ridge); and that height in metres."""
    import bpy
    if not _IMG: h, c = paint(); top = float(h.max()); a, b = np.ones((H, W, 4), np.float32), np.ones((H, W, 4), np.float32); a[..., :3] = np.where(c <= .0031308, 12.92 * c, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055); b[..., :3] = (h / top)[..., None]; _IMG.update(a=a, b=b, top=top)
    out = []
    for n, k, cs in (("bark_col", "a", "sRGB"), ("bark_hgt", "b", "Non-Color")):
        im = bpy.data.images.get(n)
        if not im: im = bpy.data.images.new(n, W, H, alpha=False, float_buffer=k == "b"); im.colorspace_settings.name = cs; im.pixels.foreach_set(_IMG[k].ravel()); im.update(); im.pack()
        out.append(im)
    return (*out, _IMG["top"])
if __name__ == "__main__":
    import sys, time; t = time.time(); h, c = paint(); print("%.1f s, relief %.1f mm, mean colour" % (time.time() - t, h.max() * 1e3), c.mean((0, 1)).round(3)); gy, gx = np.gradient(h, SY / H); nz = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); L = np.array([-.6, -.35, .72]); L /= np.linalg.norm(L); s = np.clip((-gx * L[0] - gy * L[1] + L[2]) * nz, 0, 1); p = np.clip(c * (s * 2.8 + .3)[..., None], 0, 1) ** (1 / 2.2) * 255
    p = np.hstack([p, c ** (1 / 2.2) * 255, np.repeat((h / h.max())[..., None] * 255, 3, 2)])[..., ::-1].astype(np.uint8); cv2.imwrite(sys.argv[1], cv2.resize(p, (1200, 800), interpolation=cv2.INTER_AREA))
