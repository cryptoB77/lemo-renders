"""Painted autumn leaves: outline, veins, brown dry edges, spots and eaten holes, painted by code at set-up (about 12 s) and kept in memory, no image files.
Sixteen ages of leaf on one sheet (4 x 4 cells): 0-7 lie on the ground, 8-11 still hang on the trees, 12-15 are the wide ones its hands land on, seen from closest, so they carry three colours each. The outline of the paint and the outline of the mesh are the same function.
Method adapted from tex_leaf.py, leafshape.py, noise.py and meshlib.leaf of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md). Ours differs in: a second kind of leaf (beech),
our autumn colours, eaten holes and bites, dry curled edges, a softer relief, canopy ages on the same sheet."""
import numpy as np, cv2
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from bl import Mat, gridF, tube, merge
CW, CH, COLS, ROWS = 1024, 640, 4, 4
X0, X1, YR = -.14, 1.04, .37                                                                           # part of the leaf plane one cell shows (leaf length = 1, midrib on +x)
BEECH = (7,)
sst = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
C = lambda *c: np.array(c, np.float32)
lerp = lambda a, b, t: a * (1 - np.asarray(t)[..., None]) + b * np.asarray(t)[..., None]

# ---------------------------------------------------------------- outline
def width(t, side, v, kind):
    """Half width at t (0 stalk .. 1 tip) on one side of the midrib; v = one of eight individuals."""
    t = np.clip(t, 0, 1)
    if kind: return np.maximum(.66 * t ** .72 * (1 - t) ** .66 * (1 + .018 * np.cos(2 * np.pi * 8.5 * t + side)), .005)                                         # beech: oval, wavy edge
    k = (4.15 + .11 * (v % 5)) * (t * .96) ** 1.08 + (.16 if side > 0 else -.05) + .05 * np.sin(18.6 * t + v * 2.1 + side); env = .70 * t ** .82 * (1 - t) ** .58; depth = (.50 + .035 * (v % 4)) * np.clip(t / .2, 0, 1) * (1 - .5 * t ** 3)
    return np.maximum(env * (1 - depth * (.5 + .5 * np.cos(2 * np.pi * k)) ** 1.6), .006)              # oak: round lobes that lean forward
def lean(kind): return .10 if kind else .40
def outline(t, s, v, kind):
    w = np.where(s >= 0, width(t, 1, v, kind), width(t, -1, v, kind)); a = np.abs(s); return t + lean(kind) * w * a ** 1.15 * (1 - .75 * t ** 4), s * w
def cell_uv(x, y, cell): return (cell % COLS + np.clip((x - X0) / (X1 - X0), .002, .998)) / COLS, (cell // COLS + np.clip((y + YR) / (2 * YR), .002, .998)) / ROWS

# ---------------------------------------------------------------- noise on one cell
SX, SY = X1 - X0, 2 * YR
def cloud(scale, seed, beta=1.8, h=CH, w=CW):
    """Random field whose largest spots measure about `scale`; unit variance."""
    fy, fx = np.fft.fftfreq(h, SY / h)[:, None], np.fft.rfftfreq(w, SX / w)[None]; a = (1. / scale ** 2 + fx ** 2 + fy ** 2) ** (-beta / 2); a[0, 0] = 0
    o = np.fft.irfft2(np.fft.rfft2(np.random.default_rng(seed).standard_normal((h, w), dtype=np.float32)) * a, s=(h, w)); return ((o - o.mean()) / o.std()).astype(np.float32)
def cells(size, seed, warp):
    """Irregular net: distance to the nearest and second nearest seed in units of the cell size, and the number of the cell."""
    g = np.random.default_rng(seed); ny, nx = round(SY / size) + 4, round(SX / size) + 4; j, i = np.mgrid[0:ny, 0:nx]; p = np.stack([(i - 1.5 + (j % 2) * .5 + g.uniform(-.45, .45, i.shape)).ravel(), (j - 1.5 + g.uniform(-.45, .45, i.shape)).ravel()], 1)
    y, x = np.mgrid[0:CH, 0:CW].astype(np.float32); d, k = cKDTree(p).query(np.stack([(x * SX / CW + warp[0]).ravel() / size, (y * SY / CH + warp[1]).ravel() / size], 1), k=2, workers=-1); return d[:, 0].reshape(CH, CW), d[:, 1].reshape(CH, CW), k[:, 0].reshape(CH, CW)

# ---------------------------------------------------------------- one leaf
def veins(v, kind):
    k = 2; img = np.zeros((CH * k, CW * k), np.float32); fine = np.zeros_like(img); r = np.random.default_rng(100 + v); P = lambda x, y: (int((x - X0) / SX * CW * k * 16), int((y + YR) / SY * CH * k * 16))
    def line(dst, X, Y, w0, w1):
        for i in range(len(X) - 1): cv2.line(dst, P(X[i], Y[i]), P(X[i + 1], Y[i + 1]), 1., max(1, int(round((w0 + (w1 - w0) * i / (len(X) - 1)) * k))), cv2.LINE_AA, 4)
    x = np.linspace(-.13, 1., 40); line(img, x, 0 * x, 8.5, 1.4); n = 8.5 if kind else 4.15 + .11 * (v % 5)
    for side in (1, -1):
        off = .5 * (side > 0) if kind else (.16 if side > 0 else -.05)
        for j in np.arange(.5, n + .6, 1.):
            t0 = (j - off) / n if kind else (max(j - off, 1e-3) / n) ** (1 / 1.08) / .96
            for q, amp in ((0, 1.),) if kind else ((0, 1.), (.42, .6)):
                te = t0 + q / n
                if not .05 < te < .97: continue
                w = float(width(np.array(te), side, v, kind)); ex, ey = te + lean(kind) * w * (1 if kind else .95), side * w * .97 * (1 if q == 0 else .55); sx = max(.02, te - (.42 if kind else .62) * w - .015); s = np.linspace(0, 1, 16); cx, cy = sx + (ex - sx) * s ** .88, ey * s ** 1.06; line(img, cx, cy, 3.4 * amp, 1.)
                for m in range(3, 14, 2):
                    for d in (1, -1): a = np.arctan2(cy[m] - cy[m - 1], cx[m] - cx[m - 1]) + d * r.uniform(.7, 1.2); l = r.uniform(.03, .07) * amp; z = np.linspace(0, 1, 5); line(fine, cx[m] + np.cos(a - d * .35 * z) * l * z, cy[m] + np.sin(a - d * .35 * z) * l * z, 1.3, .8)
    dn = lambda a: cv2.resize(a, (CW, CH), interpolation=cv2.INTER_AREA); warp = (.006 * cloud(.08, 3 + v), .006 * cloud(.08, 4 + v)); a1, a2, _ = cells(.027, 5 + v, warp); b1, b2, c = cells(.0090, 6 + v, warp); m = np.clip(dn(img), 0, 1)
    return np.maximum(m, .5 * gaussian_filter(m, 1.6)), np.clip(.62 * np.clip(dn(fine), 0, 1) + .5 * (1 - sst(.02, .13, a2 - a1)), 0, 1), 1 - sst(.03, .30, b2 - b1), np.random.default_rng(7).random(c.max() + 1)[c]
#        round the veins     between them         veins                dry edge             its width, spots, spot colour,    holes
AGES = [((.40, .255, .026), (.50, .300, .028), (.47, .360, .115), (.140, .058, .018), .030, .40, (.110, .050, .015), 0.),     # 0 gold
        ((.42, .195, .022), (.37, .118, .018), (.44, .250, .072), (.092, .038, .015), .034, .50, (.080, .034, .013), .5),     # 1 amber
        ((.31, .088, .018), (.21, .050, .014), (.34, .155, .055), (.082, .034, .016), .034, .45, (.060, .026, .013), 0.),     # 2 rust
        ((.16, .170, .022), (.36, .260, .024), (.30, .270, .090), (.170, .080, .020), .030, .35, (.120, .055, .015), 0.),     # 3 still green along the veins
        ((.18, .080, .032), (.125, .052, .023), (.225, .125, .062), (.066, .033, .017), .040, .55, (.045, .023, .013), 1.),   # 4 chestnut
        ((.088, .047, .025), (.056, .031, .018), (.125, .075, .043), (.035, .020, .013), .045, .65, (.024, .014, .010), 1.),  # 5 dark, last month's
        ((.235, .138, .066), (.172, .094, .044), (.26, .168, .094), (.112, .058, .029), .032, .42, (.075, .040, .020), .6),    # 6 pale and dry
        ((.33, .140, .040), (.245, .090, .028), (.35, .195, .086), (.145, .062, .026), .022, .30, (.090, .040, .018), .4),    # 7 beech, copper
        ((.045, .105, .016), (.085, .150, .020), (.170, .220, .070), (.120, .100, .020), .012, .10, (.070, .045, .015), 0.),  # 8 green
        ((.12, .170, .020), (.240, .240, .022), (.280, .270, .085), (.200, .110, .020), .020, .25, (.110, .055, .014), 0.),   # 9 turning
        ((.33, .270, .022), (.500, .310, .026), (.420, .340, .090), (.155, .064, .018), .030, .35, (.130, .060, .015), 0.),   # 10 yellow
        ((.42, .175, .020), (.340, .092, .018), (.420, .240, .070), (.140, .055, .018), .034, .40, (.080, .034, .013), 0.),   # 11 orange
        ((.240, .228, .016), (.54, .330, .024), (.46, .390, .105), (.160, .064, .020), .026, .42, (.120, .052, .016), 1.),   # 12 gold, green along the veins
        ((.58, .280, .022), (.54, .180, .018), (.58, .380, .100), (.135, .052, .017), .030, .45, (.100, .040, .014), 0.),    # 13 orange, gold along the veins
        ((.58, .345, .022), (.57, .275, .020), (.56, .400, .105), (.150, .060, .018), .034, .55, (.110, .048, .015), 1.),    # 14 gold, burnt from the edge
        ((.40, .235, .050), (.30, .150, .042), (.39, .250, .100), (.085, .038, .016), .038, .50, (.065, .030, .013), .6)]    # 15 tan
OLD = {12: ((.46, .185, .024), -.06), 13: ((.290, .072, .016), -.08), 14: ((.330, .130, .022), -.07), 15: ((.140, .062, .025), .00)}      # the third colour of the wide leaves and how far it has got
def paint(cell):
    kind = cell in BEECH; v = cell % 8; c0, c1, vc, ec, ew, sp, sc, ho = AGES[cell]; y, x = np.mgrid[0:CH, 0:CW]; t = np.linspace(0, 1, 400); q = np.concatenate([np.stack(outline(t, 1 + 0 * t, v, kind), 1), np.stack(outline(t[::-1], -1 + 0 * t, v, kind), 1)]); m = np.zeros((CH, CW), np.uint8)
    cv2.fillPoly(m, [np.int32(np.stack([(q[:, 0] - X0) / SX * CW, (q[:, 1] + YR) / SY * CH], 1) * 16)], 255, cv2.LINE_AA, 4); dist = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5) / CW * SX
    main, ter, net, own = veins(v, kind); n1, n2, n3 = cloud(.35, 11 + cell, 2.4), cloud(.07, 32 + cell, 1.9), cloud(.012, 53 + cell, 1.3)
    col = lerp(C(*c0), C(*c1), np.clip(.5 + .33 * n1 + .22 * n2, 0, 1)); col = lerp(col, C(*c0), np.clip(gaussian_filter(np.maximum(main, .5 * ter), 9) * 2.4, 0, .75)); col = col * (1 + .10 * n3 + .13 * (own - .5) - .10 * net)[..., None]        # the old colour lives longest beside the veins
    if cell in OLD: c2, much = OLD[cell]; away = 1 - np.clip(gaussian_filter(np.maximum(main, .6 * ter), 13) * 3.4, 0, 1); k = sst(.52, .98, .46 * away + .42 * sst(.17, .02, dist) + .20 * n1 + .15 * n2 + .05 * n3 + much); col = lerp(col, C(*c2) * (1 + .20 * n3 + .20 * (own - .5))[..., None], .90 * k) * (1 - .18 * np.exp(-((k - .5) / .22) ** 2))[..., None]        # rust eats in from the edge, between the veins, never evenly
    wide = np.clip(ew * (.70 + 1.15 * sst(.07, .24, np.abs(y / CH * SY - YR))) * (1 + .75 * n2 + .55 * n1), .006, None); edge = 1 - dist / wide; line_ = np.exp(-((edge - .10) / .13) ** 2); edge = sst(.02, .34, edge); col = lerp(col, C(*ec) * (1 + .20 * n3)[..., None], .95 * edge); col = col * (1 - .30 * line_ * (dist > 0))[..., None]        # it dries from the tips of the lobes inwards, with a darker line where the dead part ends
    spot = sst(2.15 - sp, 2.35 - sp, cloud(.035, 74 + cell) + .22 * n3); col = lerp(col, C(*sc) * 1.7, .55 * np.clip(gaussian_filter(spot, 5) * 1.3 - spot, 0, 1)); col = lerp(col, C(*sc), .88 * spot); col = lerp(col, C(*vc), np.clip(.72 * main + .26 * ter, 0, .85))
    hole = np.zeros((CH, CW), np.float32)
    if ho: h = cloud(.055, 95 + cell, 2.6); hole = np.where((h > 2.25 - .25 * ho) & (main < .3), 1., 0.).astype(np.float32); rim = np.clip(gaussian_filter(hole, 4) * 2.4, 0, 1); col = lerp(col, C(*ec) * .8, .8 * rim)      # eaten, with a dead rim
    return np.clip(col, .002, .9), np.dstack([np.clip(np.maximum(main, .5 * ter) + .18 * net, 0, 1), hole, edge])
_IMG = {}
def sheets():
    """The two pictures: colour, and (veins, holes, dry edge)."""
    import bpy
    if "leaf_col" in bpy.data.images: return bpy.data.images["leaf_col"], bpy.data.images["leaf_data"]
    if not _IMG:
        A, B = (np.ones((CH * ROWS, CW * COLS, 4), np.float32) for _ in range(2))
        for c in range(COLS * ROWS): j, i = c // COLS * CH, c % COLS * CW; A[j:j + CH, i:i + CW, :3], B[j:j + CH, i:i + CW, :3] = paint(c)
        _IMG.update(a=np.where(A <= .0031308, 12.92 * A, 1.055 * np.maximum(A, 1e-6) ** (1 / 2.4) - .055), b=B)
    out = []
    for n, k, cs in (("leaf_col", "a", "sRGB"), ("leaf_data", "b", "Non-Color")): im = bpy.data.images.new(n, CW * COLS, CH * ROWS, alpha=False); im.colorspace_settings.name = cs; im.pixels.foreach_set(_IMG[k].astype(np.float32).ravel()); im.update(); im.pack(); out.append(im)
    return out

# ---------------------------------------------------------------- one leaf in space
def leaf(g, cell, rows=16, cols=6, fold=.2, curl=.4, roll=.3, twist=.2, wave=.03, stalk=True, rib=0.):
    """Oak or beech leaf, length 1 along +x, face up: folded at the midrib, rolled across, curled along, twisted, wavy at the edge; rib: thickness of a raised midrib. Returns V, F, UV."""
    kind = cell in BEECH; v = cell % 8; t, s = np.meshgrid(np.linspace(0, 1, rows + 1), np.linspace(-1, 1, cols + 1), indexing="ij"); x, y = outline(t, s, v, kind); uv = np.stack(cell_uv(x, y, cell), -1); p = g.uniform(0, 6.28, 2)
    z = fold * np.abs(y) + wave * np.sin(9 * x + p[0]) * np.abs(s) ** 1.5 * np.sign(s) + wave * .8 * np.cos(13 * x + p[1]) * s ** 2; k = roll * 4 if abs(roll) > 1e-3 else 4e-3; th = y * k; y2 = np.sin(th) / k - z * np.sin(th); z2 = (1 - np.cos(th)) / k + z * np.cos(th)
    a = twist * (x - .3); y3, z3 = y2 * np.cos(a) - z2 * np.sin(a), y2 * np.sin(a) + z2 * np.cos(a); k = curl if abs(curl) > 1e-3 else 1e-3; ph = x * k; P = [(np.stack([np.sin(ph) / k - z3 * np.sin(ph), y3, (1 - np.cos(ph)) / k + z3 * np.cos(ph)], -1).reshape(-1, 3), gridF(rows + 1, cols + 1), uv.reshape(-1, 2))]
    if rib: Q = P[0][0].reshape(rows + 1, cols + 1, 3)[:, cols // 2]; r = rib * (1 - .82 * np.linspace(0, 1, rows + 1)); V, F, _, _ = tube(Q[:-1] + [0, 0, .15 * rib], r[:-1], 6); P.append((V, F, np.repeat(np.stack(cell_uv(Q[:-1, 0] * 0 + np.linspace(0, 1, rows + 1)[:-1], 0 * r[:-1], cell), -1), 6, 0)))
    if stalk: q = np.linspace(-.13, .02, 5); V, F, _, _ = tube(np.stack([q, 0 * q, -.25 * q * q - .004], -1), np.linspace(.010, .0065, 5), 4); P.append((V, F, np.tile(np.array(cell_uv(np.array(.05), np.array(0.), cell)), (len(V), 1))))
    return merge(P)
def mat(name="leaf", trans=.30, dark=1., holes=True, wet=0., relief=.00035, deep=.55):
    """The painted sheet on both sides: paler underneath, light shining through between the veins. Every leaf gets its own shift of colour and brightness. holes="all": no leaf hides its holes. relief, deep: how far the veins stand out."""
    m = Mat(name); col, dat = sheets(); uv = m.n("ShaderNodeUVMap"); tex = lambda im: m.n("ShaderNodeTexImage", {0: uv}, image=im, interpolation="Linear"); rnd = m.math("FRACT", m.math("ADD", m.n("ShaderNodeObjectInfo", None, "Random"), m.attr("hue"))); r2 = m.math("FRACT", m.math("MULTIPLY", rnd, 7.31)); rng = lambda x, a, b: m.math("ADD", a, m.math("MULTIPLY", x, b - a))
    hsv = lambda c, h, s, v: m.n("ShaderNodeHueSaturation", {"Color": c, "Hue": h, "Saturation": s, "Value": v}); d = m.n("ShaderNodeSeparateColor", {0: tex(dat)}); ve, ho = d, d.node.outputs[1]; c = hsv(tex(col), rng(r2, .494, .526), rng(rnd, .92, 1.10), rng(m.math("FRACT", m.math("MULTIPLY", rnd, 3.7)), .74 * dark, 1.22 * dark))
    fine = relief > .0005
    if fine: iso = m.mapping(uv, (COLS * SX, ROWS * 2 * YR, 1)); iso = m.n("ShaderNodeVectorMath", {0: iso, 1: m.n("ShaderNodeVectorMath", {0: m.noise(iso, 9., 2, .5, 1), "Scale": .022}, operation="SCALE")}, operation="ADD"); net = m.step(m.voro(iso, 52., "DISTANCE_TO_EDGE"), .0, .12); c = m.mix(net, hsv(c, .497, 1.05, .82), hsv(c, .5, 1., 1.04))      # the net of the smallest veins, 2 mm wide: what makes a leaf seen from 10 cm a leaf and not a piece of paper
    back = m.n("ShaderNodeNewGeometry", None, "Backfacing"); face = m.mix(m.math("MULTIPLY", back, .30), c, hsv(c, .5, .70, 1.12)); puck = m.math("ADD", m.math("ADD", ve, m.math("MULTIPLY", net, .13)), m.math("MULTIPLY", m.noise(uv, 40., 2, .5), .12)) if fine else ve; nor = m.bump(m.math("MULTIPLY", puck, rng(back, 1., -1.)), relief, deep)
    p = m.n("ShaderNodeBsdfPrincipled", {"Base Color": face, "Roughness": .8, "Specular IOR Level": 0., "Normal": nor}); p = m.n("ShaderNodeMixShader", {0: .05 + .08 * wet, 1: p, 2: m.n("ShaderNodeBsdfAnisotropic", {"Color": hsv(c, .5, .88, 1.9), "Roughness": .55 - .22 * wet, "Normal": nor})})      # the shine carries the leaf's own colour: a clear varnish turns white under a sun this low
    lit = m.mix(m.math("MULTIPLY", ve, .55), hsv(c, .494, 1.12, 1.7), hsv(c, .5, .9, .75)); sh = m.n("ShaderNodeMixShader", {0: trans, 1: p, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": lit, "Normal": nor})})
    if holes: sh = m.n("ShaderNodeMixShader", {0: m.math("MULTIPLY", m.math("GREATER_THAN", ho, .5), 1. if holes == "all" else m.math("GREATER_THAN", m.math("FRACT", m.math("MULTIPLY", rnd, 5.3)), .45)), 1: sh, 2: m.n("ShaderNodeBsdfTransparent")})
    return m.out(sh)
if __name__ == "__main__":
    import sys, time; t = time.time(); A = np.ones((CH * ROWS, CW * COLS, 3), np.float32) * .5
    for c in range(COLS * ROWS):
        a, b = paint(c); q = np.linspace(0, 1, 400); k = c in BEECH; o = np.concatenate([np.stack(outline(q, 1 + 0 * q, c % 8, k), 1), np.stack(outline(q[::-1], -1 + 0 * q, c % 8, k), 1)]); m = np.zeros((CH, CW), np.uint8); cv2.fillPoly(m, [np.int32(np.stack([(o[:, 0] - X0) / SX * CW, (o[:, 1] + YR) / SY * CH], 1) * 16)], 255, cv2.LINE_AA, 4)
        m = (m / 255. * (1 - b[..., 1]))[..., None]; j, i = c // COLS * CH, c % COLS * CW; A[j:j + CH, i:i + CW] = A[j:j + CH, i:i + CW] * (1 - m) + np.clip(a, 0, 1) ** (1 / 2.2) * m
    print("%.1f s" % (time.time() - t)); cv2.imwrite(sys.argv[1], cv2.resize((A[..., ::-1] * 255).astype(np.uint8), (1536, 240 * ROWS), interpolation=cv2.INTER_AREA))
