#!/usr/bin/env python3
"""What If Daily - asteroid 'time ladder' style test (26.5-27 s, 1920x1080, 24 fps).
One fixed vantage, one time dial. Everything drawn in code. Own palette, own town, own HUD wording.
Usage: render.py still T1,T2,...   |   render.py all [start_frame end_frame]
"""
import sys, os, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool

W, H, FPS = 1920, 1080, 24
DUR = 31.5
NF = int(DUR * FPS)
IMPACT = 12.5   # impact on the old 'dial' clock
IMPACT_N = 19.2  # impact on the real clock
ROOT = os.environ.get('FILM_ROOT', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'frames')
FP = os.environ.get('FONT_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')) + '/'

# palette (channel look)
LAV = (179, 174, 245); YEL = (255, 210, 63); CORAL = (255, 107, 94)
AMB = (255, 179, 71); OFF = (244, 241, 255); OUTLINE = (30, 20, 48)

def sm(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def kf(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1: return v0 + (v1 - v0) * sm((t - t0) / (t1 - t0))
    return pts[-1][1]
def kfc(t, pts):
    return tuple(kf(t, [(a, c[i]) for a, c in pts]) for i in range(3))
def mix(a, b, k):
    return tuple(a[i] * (1 - k) + b[i] * k for i in range(3))
def ic(c): return tuple(int(max(0, min(255, round(v)))) for v in c)


S = 2
class SS:
    """Draws at 2x resolution (anti-aliased after downscale)."""
    def __init__(self, img): self.d = ImageDraw.Draw(img)
    def _c(self, xy):
        if isinstance(xy[0], (tuple, list)): return [(x * S, y * S) for x, y in xy]
        return [v * S for v in xy]
    def polygon(self, xy, fill=None, outline=None): self.d.polygon(self._c(xy), fill=fill, outline=outline)
    def ellipse(self, xy, fill=None, outline=None, width=1): self.d.ellipse(self._c(xy), fill=fill, outline=outline, width=int(width * S))
    def rectangle(self, xy, fill=None, outline=None, width=1): self.d.rectangle(self._c(xy), fill=fill, outline=outline, width=int(width * S))
    def line(self, xy, fill=None, width=1, joint=None): self.d.line(self._c(xy), fill=fill, width=int(width * S), joint=joint)
    def arc(self, xy, start, end, fill=None, width=1): self.d.arc(self._c(xy), start, end, fill=fill, width=int(width * S))
    def rounded_rectangle(self, xy, radius=0, fill=None, outline=None, width=1): self.d.rounded_rectangle(self._c(xy), radius=radius * S, fill=fill, outline=outline, width=int(width * S))

# ---------- world (deterministic) ----------
rng = np.random.RandomState(11)
GROUND = 745
TOWER_X = 1010
IMP_X = 1250
buildings = []
x = 600
while x < 1820:
    w = int(rng.randint(32, 76)); h = int(rng.randint(48, 160))
    if abs((x + w / 2) - TOWER_X) < 60:
        x += 70; continue
    b = dict(x=x, w=w, h=h, zig=rng.rand(10), wins=rng.rand(8, 12), tone=rng.rand())
    buildings.append(b); x += w + int(rng.randint(3, 14))
stars = [(rng.randint(0, W), rng.randint(0, 560), rng.rand()) for _ in range(150)]
trees = [(rng.randint(560, 1900), rng.rand(), rng.rand()) for _ in range(70)]
# hills
def hill_poly(base, amp, f1, f2, ph, x0=0, x1=W, step=24):
    pts = [(x0, H)]
    for xx in range(x0, x1 + step, step):
        yy = base - amp * (0.6 * math.sin(xx * f1 + ph) + 0.4 * math.sin(xx * f2 + ph * 1.7))
        pts.append((xx, yy))
    pts.append((x1 + step, H)); return pts
FAR = hill_poly(690, 55, 0.0035, 0.011, 0.5)
MID = hill_poly(722, 34, 0.0052, 0.015, 2.0)
NEAR = [(0, 1080), (0, 905), (140, 868), (360, 858), (560, 878), (780, 925), (1100, 962), (1500, 985), (1920, 1000), (1920, 1080)]
# noise for dust
def make_noise(seed, sz=(288, 512)):
    r = np.random.RandomState(seed)
    n = np.zeros(sz, np.float32)
    for k, s in enumerate([4, 8, 16, 32]):
        a = r.rand(sz[0] // s + 2, sz[1] // s + 2).astype(np.float32)
        a = cv2.resize(a, (sz[1], sz[0]), interpolation=cv2.INTER_CUBIC)
        n += a / (k + 1)
    n = (n - n.min()) / (n.max() - n.min()); return n
NOISE = make_noise(3)
NOISE = cv2.GaussianBlur(NOISE, (0, 0), 3.2)
NOISE = ((NOISE - NOISE.min()) / (NOISE.max() - NOISE.min())).astype(np.float32)
_w = (np.sin(np.linspace(0, np.pi, NOISE.shape[1])) ** 2).astype(np.float32)[None, :]
NOISE = NOISE * _w + np.roll(NOISE, NOISE.shape[1] // 2, axis=1) * (1 - _w)
NOISE = ((NOISE - NOISE.min()) / (NOISE.max() - NOISE.min())).astype(np.float32)
# low-res coordinate grid for light fields
LS = 4
LH, LW = H // LS, W // LS
GX, GY = np.meshgrid(np.arange(LW, dtype=np.float32) * LS, np.arange(LH, dtype=np.float32) * LS)
YR = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
VIG = np.ones((H, W), np.float32)
yy_, xx_ = np.mgrid[0:H, 0:W]
VIG = (1 - 0.30 * (((xx_ - W / 2) / (W / 2)) ** 2 + ((yy_ - H / 2) / (H / 2)) ** 2) / 2).astype(np.float32)
HUDSHADE = np.ones((H, W), np.float32)
HUDSHADE = (1 - 0.62 * np.clip(1 - xx_ / 1200.0, 0, 1) * np.clip(1 - yy_ / 560.0, 0, 1)).astype(np.float32)
del yy_, xx_

# ---------- dials ----------
SKY_TOP = [(0, (27, 20, 51)), (7.5, (38, 22, 60)), (12.4, (70, 28, 48)), (13.5, (120, 40, 30)), (15.5, (32, 24, 30)),
           (18, (10, 12, 20)), (21, (18, 22, 44)), (24, (30, 26, 70)), (27, (38, 32, 86))]
SKY_BOT = [(0, (58, 45, 107)), (7.5, (100, 56, 88)), (12.4, (210, 110, 70)), (13.5, (255, 130, 50)), (15.5, (120, 70, 50)),
           (18, (30, 34, 46)), (21, (58, 68, 96)), (24, (130, 120, 190)), (27, (170, 150, 210))]
DUST_COL = [(12.5, (90, 60, 50)), (15.5, (55, 45, 45)), (18, (30, 32, 40)), (21, (70, 78, 98)), (24, (120, 120, 150)), (27, (140, 130, 170))]
DUST_D = [(0, 0), (12.5, 0), (13.3, 0.25), (15.5, 0.75), (18, 0.95), (21, 0.75), (23.5, 0.28), (27, 0.12)]
FIRE = [(12.5, 0), (13.4, 1.0), (15.2, 0.9), (18.5, 0.15), (20, 0)]
VEG = [(0, 0), (20, 0), (23, 0.5), (26, 1.0)]

AST_R = [(0, 24), (2.8, 44), (4.6, 56), (6.2, 72), (7.5, 92), (9.5, 140), (11.5, 260), (12.5, 520)]
def ast_state(t):
    tt = min(t, IMPACT - 0.001)
    for (t0, r0), (t1, r1) in zip(AST_R, AST_R[1:]):
        if tt <= t1:
            r = math.exp(math.log(r0) + (math.log(r1) - math.log(r0)) * (tt - t0) / (t1 - t0)); break
    q = (tt / 12.5) ** 2.0
    sx, sy = 1620.0, 150.0
    ex, ey = IMP_X, GROUND - 20
    return r, sx + (ex - sx) * q, sy + (ey - sy) * q, (sx, sy)


# ---------- time dial: real clock -> old dial clock (reuses the sky/dust/fire/veg keyframes) ----------
DIAL = [(0, 0), (9.2, 2.8), (13.8, 6.2), (16.2, 9.5), (17.2, 10.5), (18.2, 11.5), (19.2, 12.5), (20.2, 15.2), (24.5, 21.2), (31.5, 27.0)]
def dial(t): return float(np.interp(t, [a for a, b in DIAL], [b for a, b in DIAL]))
def hr(i, k=0): return (math.sin(i * 127.1 + k * 311.7 + 1.3) * 43758.5453) % 1.0

# ---------- fonts / hud ----------
_F = {}
def font(name, size):
    k = (name, int(size))
    if k not in _F: _F[k] = ImageFont.truetype(FP + name, int(size))
    return _F[k]
def tracked(d, x, y, text, f, fill, tr, shadow=True):
    for ch in text:
        if shadow: d.text((x + 2, y + 2), ch, font=f, fill=(0, 0, 0, 150))
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch) + tr
    return x
def tracked_len(text, f, tr): return sum(f.getlength(c) + tr for c in text)

# (time, counter text, label, scale line, next-prefix, next-tail, tick?)
def wp(t, text, label, scale, nxt, tick=False, tailcol='off'):
    return dict(t=t, text=text, label=label, scale=scale, nxt=nxt, tick=tick, tailcol=tailcol)
BEFORE = 'ASTEROID ARRIVES IN'; AFTER = 'SINCE IMPACT'
WPS = [
    wp(0.0, '365 DAYS', BEFORE, 'WIDER THAN EVEREST IS TALL', 'A SECOND SHADOW in 335 days'),
    wp(5.4, '100 DAYS', BEFORE, 'TRAVELLING 20 KM EVERY SECOND', 'A SECOND SHADOW in 70 days'),
    wp(9.2, '30 DAYS', BEFORE, 'WIDER THAN EVEREST IS TALL', 'THE SKY TURNS ORANGE in 29 days'),
    wp(13.8, '1 HOUR', BEFORE, '', 'THE SKY TURNS ORANGE in 50 minutes'),
    wp(16.2, '3 SECONDS', BEFORE, '', 'THE SKY TURNS WHITE in 3 seconds', True, 'coral'),
    wp(17.2, '2 SECONDS', BEFORE, '', 'THE SKY TURNS WHITE in 2 seconds', True, 'coral'),
    wp(18.2, '1 SECOND', BEFORE, '', 'THE SKY TURNS WHITE in 1 second', True, 'coral'),
    wp(19.2, '0 SECONDS', AFTER, '', 'THE DUST CLOUD in 4 minutes'),
    wp(20.5, '1 YEAR', AFTER, '', 'THE SKY CLEARS in 9 years'),
    wp(24.5, '1,000 YEARS', AFTER, '', 'THE OCEANS RECOVER in 9,000 years'),
]
CAPS = []
CAM = (1.0, W / 2, H / 2)
TR = 0.30

def draw_hud(base, t):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    i = max(k for k, w in enumerate(WPS) if t >= w['t'] - 1e-9)
    cur = WPS[i]; dt = t - cur['t']
    prev = WPS[i - 1] if i > 0 else None
    trdur = 0.2 if cur['tick'] else TR
    if abs(cur['t'] - 19.2) < 1e-6: trdur = 0.0
    x0 = 96
    lab = cur['label']
    tracked(d, x0, 66, lab, font('Poppins-Medium.ttf', 27), LAV + (255,), 7)
    # counter with odometer roll
    size = 136
    if cur['tick']: size = size * (1 + 0.10 * math.exp(-dt * 8))
    f = font('Poppins-Light.ttf', size)
    amb = AMB + (255,)
    if prev and dt < trdur:
        p = sm(dt / trdur)
        win = (np.asarray(Image.new('L', (W, H), 0).copy()) * 0).astype(np.float32)
        win[96:264, :] = 1.0
        for (txt, fnt, yy, al) in ((prev['text'], font('Poppins-Light.ttf', 136), 98 - p * 34, max(0.0, 1 - 2 * p)),
                                   (cur['text'], f, 98 + (1 - p) * 34, max(0.0, 2 * p - 1))):
            if al <= 0.001: continue
            tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(tl).text((x0, yy), txt, font=fnt, fill=AMB + (255,), stroke_width=3, stroke_fill=(20, 12, 30, 255))
            aa = np.asarray(tl.getchannel('A')).astype(np.float32) * al * win
            tl.putalpha(Image.fromarray(aa.astype(np.uint8)))
            layer.alpha_composite(tl)
    else:
        d.text((x0, 98), cur['text'], font=f, fill=amb, stroke_width=3, stroke_fill=(20, 12, 30, 200))
    d.rectangle([x0, 268, x0 + 560, 270], fill=OFF + (150,))
    if cur['scale']:
        a = int(255 * sm((dt - 0.15) / 0.4))
        tracked(d, x0, 286, cur['scale'], font('Poppins-Medium.ttf', 24), OFF + (min(a, 225),), 4)
    # NEXT
    fN = font('Poppins-Medium.ttf', 26)
    ny = 330
    a = int(255 * sm(dt / 0.35)) if dt < 0.35 and prev else 255
    nx = tracked(d, x0, ny, 'NEXT:', fN, AMB + (a,), 3)
    tail = cur['nxt'].upper() if False else cur['nxt']
    # milestone in caps, time lower-case 'in ...'
    parts = tail.split(' in ')
    colr = (CORAL if cur['tailcol'] == 'coral' else OFF) + (a,)
    nx = tracked(d, nx + 14, ny, parts[0].upper(), fN, colr, 3)
    if len(parts) > 1:
        tracked(d, nx + 14, ny, 'IN ' + parts[1].upper(), fN, colr, 3)
    # caption
    for (a0, a1, txt) in CAPS:
        if a0 - 1e-9 <= t <= a1:
            al = min(sm((t - a0) / 0.3), sm((a1 - t) / 0.3))
            f = font('Poppins-LightItalic.ttf', 42)
            w = f.getlength(txt)
            xx = (W - w) / 2
            d.text((xx + 2, 976 + 2), txt, font=f, fill=(0, 0, 0, int(170 * al)))
            d.text((xx, 976), txt, font=f, fill=OFF + (int(255 * al),))
    zc, cxc, cyc = CAM
    def scr(x_, y_): return (zc * (x_ - cxc) + W / 2, zc * (y_ - cyc) + H / 2)
    for (m0, m1) in ((1.2, 8.8), (25.0, 31.0)):
        if m0 <= t <= m1:
            al = min(sm((t - m0) / 0.5), sm((m1 - t) / 0.5))
            pul = 0.65 + 0.35 * math.sin(t * 5.0)
            col = YEL + (int(255 * al * pul),)
            (cx0, cy0), (cx1, cy1) = scr(TOWER_X - 78, GROUND - 392), scr(TOWER_X + 78, GROUND + 6)
            L = 34
            for (px, py, dx, dy) in ((cx0, cy0, 1, 1), (cx1, cy0, -1, 1), (cx0, cy1, 1, -1), (cx1, cy1, -1, -1)):
                d.line([(px, py + dy * L), (px, py), (px + dx * L, py)], fill=col, width=5)
            ft = font('Poppins-Medium.ttf', 24)
            tw = tracked_len('THE SURVIVOR', ft, 5)
            tracked(d, (cx0 + cx1) / 2 - tw / 2, cy0 - 40, 'THE SURVIVOR', ft, YEL + (int(255 * al),), 5)
    base = base.convert('RGBA'); base.alpha_composite(layer)
    return base.convert('RGB')

# ---------- hero ----------
def draw_hero(d, cx, fy, s, look, squash=1.0, wide=0.0, t=0):
    def P(x, y): return (cx + x * s, fy + y * s * squash)
    k = 2.2 * s
    # shadows handled outside; legs
    for sx in (-1, 1):
        d.line([P(sx * 12, -62), P(sx * 14, -4)], fill=(15, 12, 24), width=int(6 * s + 2))
        d.ellipse([P(sx * 14 - 11, -9)[0], P(sx * 14, -9)[1], P(sx * 14 + 11, 0)[0] + 2, P(sx * 14, 3)[1]], fill=(15, 12, 24))
    # body hoodie
    d.rounded_rectangle([P(-35, -142), P(35, -52)], radius=int(22 * s), fill=YEL, outline=OUTLINE, width=int(k))
    d.ellipse([P(-30, -156)[0], P(0, -156)[1], P(30, -126)[0], P(0, -126)[1]], fill=(236, 184, 40), outline=OUTLINE, width=int(k))
    # drawstrings
    for sx in (-1, 1):
        d.line([P(sx * 7, -128), P(sx * 8, -98)], fill=OFF, width=max(2, int(3 * s)))
    # arms + mitten hands
    for sx in (-1, 1):
        d.line([P(sx * 34, -128), P(sx * 52, -84)], fill=YEL, width=int(13 * s), joint='curve')
        d.ellipse([P(sx * 52 - 10, -94)[0], P(0, -94)[1], P(sx * 52 + 10, -74)[0], P(0, -74)[1]], fill=(15, 12, 24))
    # head
    d.ellipse([P(-47, -240)[0], P(0, -240)[1], P(47, -146)[0], P(0, -146)[1]], fill=LAV, outline=OUTLINE, width=int(k * 1.3))
    ey = -196
    for sx in (-1, 1):
        r = 15 + 4 * wide
        ex = sx * 18
        d.ellipse([P(ex - r, ey - r)[0], P(0, ey - r)[1], P(ex + r, ey + r)[0], P(0, ey + r)[1]], fill=(255, 255, 255), outline=OUTLINE, width=max(2, int(k * 0.7)))
        pr = 6.5 - 2.5 * wide
        px, py = ex + look[0] * 7, ey + look[1] * 7
        d.ellipse([P(px - pr, py - pr)[0], P(0, py - pr)[1], P(px + pr, py + pr)[0], P(0, py + pr)[1]], fill=(25, 18, 40))
        by = ey - r - 5 - 3 * wide
        d.line([P(ex - 9, by + 2 * sx * -1), P(ex + 9, by - 2 * sx * -1)], fill=OUTLINE, width=max(2, int(4 * s)))
    if wide > 0.3:
        d.ellipse([P(-7, -170)[0], P(0, -170)[1], P(7, -156)[0], P(0, -156)[1]], fill=(60, 30, 50), outline=OUTLINE, width=max(2, int(k * 0.6)))
    elif t < 4.6 or t >= 23.0:
        d.arc([P(-12, -178)[0], P(0, -178)[1], P(12, -162)[0], P(0, -162)[1]], 15, 165, fill=OUTLINE, width=max(2, int(k * 0.8)))
    elif t < 12.5 or t >= 21.2:
        d.line([P(-9, -164), P(9, -164)], fill=OUTLINE, width=max(2, int(k * 0.8)))
    else:
        d.arc([P(-11, -170)[0], P(0, -170)[1], P(11, -156)[0], P(0, -156)[1]], 195, 345, fill=OUTLINE, width=max(2, int(k * 0.8)))


# ---------- detail layers (traffic, crowd, lights, ash, fireflies, deer) ----------
NCARS = 24
CARCOL = [(110, 70, 120), (70, 110, 120), (150, 110, 90), (90, 90, 140), (120, 60, 70), (80, 120, 100)]
def _car_tracks():
    out = []
    for i in range(NCARS):
        dirn = 1 if i % 2 == 0 else -1
        base = dirn * (42 + 28 * hr(i, 1)); flee = -(110 + 60 * hr(i, 2))
        x = hr(i, 3) * 2000; tr = []
        for f in range(NF + 1):
            t = f / FPS
            s_ = sm((t - 9.2) / 1.5); stop = 1 - sm((t - 14.0) / 1.2)
            v = (base * (1 - s_) + flee * s_) * stop
            x += v / FPS; tr.append(((x % 2000) - 40, v))
        out.append(tr)
    return out
CARS = _car_tracks()

def detail_town(d, treal, tt, ta, veg, dust, fire, haze, bshade, ground_c):
    R = ta * 1250.0 if ta >= 0 else -1
    pre_ = treal < IMPACT_N
    # road
    rc = mix(mix(ground_c, (10, 8, 22), 0.55), (40, 70, 52), veg * 0.7)
    d.rectangle([0, 770, W, 806], fill=ic(rc))
    dash = ic(mix(rc, (200, 190, 150), 0.30 * (1 - veg) * (1 - dust)))
    for dx_ in range(0, W, 70):
        d.rectangle([dx_, 787, dx_ + 34, 789], fill=dash)
    # street lamps
    for li in range(18):
        px = 40 + li * 110
        broken = ta > 0.3 and hr(li, 7) < 0.7
        tilt = (6 + 10 * hr(li, 8)) if broken else 0
        top_ = (px + tilt, 730 + (8 if broken else 0))
        d.line([(px, 770), top_], fill=ic(mix(bshade, (6, 5, 14), 0.5)), width=3)
        if pre_:
            d.ellipse([px - 5, 727, px + 5, 735], fill=(255, 214, 140))
    # cars
    if pre_:
        fi = max(0, min(NF, int(round(treal * FPS))))
        for i, tr in enumerate(CARS):
            x_, v = tr[fi]
            y_ = 775 if i % 2 == 0 else 793
            sg = 1 if v >= 0 else -1
            if abs(v) < 1: sg = 1 if i % 2 == 0 else -1
            col = ic(mix(mix(CARCOL[i % 6], (14, 10, 30), 0.45), haze, 0.1))
            d.rounded_rectangle([x_ - 14, y_ - 9, x_ + 14, y_ + 1], radius=3, fill=col)
            d.rounded_rectangle([x_ - 8, y_ - 14, x_ + 8, y_ - 8], radius=3, fill=col)
            d.ellipse([min(x_ + sg * 12, x_ + sg * 16), y_ - 6, max(x_ + sg * 12, x_ + sg * 16), y_ - 2], fill=(255, 230, 160))
            d.ellipse([min(x_ - sg * 16, x_ - sg * 12), y_ - 6, max(x_ - sg * 16, x_ - sg * 12), y_ - 2], fill=(220, 70, 70))
    # blinkers on tall buildings, flames on ruins
    for bi, b in enumerate(buildings):
        cx = b['x'] + b['w'] / 2
        c = 0.0 if R < 0 else sm((R - abs(cx - IMP_X) * 1.05) / 200.0)
        top_y = GROUND - b['h'] * (1 - 0.86 * c)
        if pre_ and b['h'] > 120 and math.sin(treal * 3 + bi) > 0.15:
            d.ellipse([cx - 3, top_y - 9, cx + 3, top_y - 3], fill=CORAL)
        if fire > 0.12 and c > 0.5:
            fh = (10 + 22 * fire) * (0.55 + 0.45 * math.sin(treal * 14 + bi * 2.1))
            d.polygon([(cx - 7, top_y + 2), (cx, top_y - fh), (cx + 7, top_y + 2)], fill=(255, 120, 40))
            d.polygon([(cx - 4, top_y + 2), (cx, top_y - fh * 0.6), (cx + 4, top_y + 2)], fill=(255, 220, 120))

def detail_deer(d, treal, tt, veg):
    if treal < 26.0: return
    xs = [p[0] for p in NEAR[2:-2]]; ys = [p[1] for p in NEAR[2:-2]]
    for i in range(3):
        x0 = 1180 + 150 * i - 30 * (treal - 26.0)
        fy = float(np.interp(x0, xs, ys)) - 2
        amt = sm((treal - 26.0 - i * 0.5) / 1.5)
        if amt <= 0.02: continue
        sc = 1.15 - 0.1 * i
        col = ic(mix((60, 90, 90), (24, 32, 44), 0.7))
        sw = math.sin(treal * 4.0 + i * 1.7)
        d.ellipse([x0 - 22 * sc, fy - 34 * sc, x0 + 22 * sc, fy - 14 * sc], fill=col)
        for (lx, ph) in ((-14, 0), (-8, 2), (9, 1), (15, 3)):
            sw2 = math.sin(treal * 4.0 + ph + i)
            d.line([(x0 + lx * sc, fy - 18 * sc), (x0 + (lx + 5 * sw2) * sc, fy)], fill=col, width=3)
        d.line([(x0 + 18 * sc, fy - 28 * sc), (x0 + 30 * sc, fy - 46 * sc)], fill=col, width=6)
        d.ellipse([x0 + 26 * sc, fy - 52 * sc, x0 + 40 * sc, fy - 42 * sc], fill=col)
        if i == 0:
            for sgn in (-1, 1):
                d.line([(x0 + 34 * sc, fy - 52 * sc), (x0 + (34 + 8 * sgn) * sc, fy - 66 * sc)], fill=col, width=2)

def detail_fx(d, treal, tt, ta, dust, fire):
    pre_ = treal < IMPACT_N
    # searchlights
    on = sm((treal - 9.0) / 1.5) * (1 - sm((treal - 17.8) / 0.8)) if pre_ else 0
    if on > 0.01:
        for (px, py, a0, a1, ph) in ((700, GROUND - 130, -0.40, 0.18, 0.0), (1560, GROUND - 120, 0.10, -0.25, 1.3)):
            ang = a0 + 0.28 * math.sin(treal * 0.9 + ph)
            for wdt, al in ((0.045, 26), (0.02, 40)):
                L = 1500
                p1 = (px + L * math.sin(ang - wdt), py - L * math.cos(ang - wdt))
                p2 = (px + L * math.sin(ang + wdt), py - L * math.cos(ang + wdt))
                d.polygon([(px, py), p1, p2], fill=(255, 240, 200, int(al * on)))
    # crowd
    if pre_ and treal > 9.4:
        for i in range(30):
            xt = 1280 + hr(i, 0) * 560; yb = 812 + hr(i, 1) * 34
            t_in = 9.6 + hr(i, 2) * 3.4
            prog = sm((treal - t_in) / 1.8)
            if prog <= 0.01: continue
            x_ = xt + (1 - prog) * 420
            run = 0.0
            if treal > 16.2:
                run = max(0.0, treal - 16.2 - hr(i, 9) * 0.3)
                x_ -= run * 260 * (0.7 + 0.6 * hr(i, 3))
            if x_ < -30: continue
            sc = 0.8 + (yb - 812) / 34 * 0.6
            moving = prog < 0.98 or run > 0
            col = (128, 138, 184, 255)
            sw = math.sin(treal * (14 if run > 0 else 7) + i) if moving else 0.0
            up = (hr(i, 11) < 0.35) and not moving
            d.line([(x_, yb - 38 * sc), (x_, yb - 18 * sc)], fill=col, width=int(4 * sc) + 1)
            d.ellipse([x_ - 6.5 * sc, yb - 52 * sc, x_ + 6.5 * sc, yb - 39 * sc], fill=col)
            d.line([(x_, yb - 18 * sc), (x_ - 6 * sc * sw - 3 * sc, yb)], fill=col, width=int(3 * sc) + 1)
            d.line([(x_, yb - 18 * sc), (x_ + 6 * sc * sw + 3 * sc, yb)], fill=col, width=int(3 * sc) + 1)
            if up:
                d.line([(x_, yb - 34 * sc), (x_ - 9 * sc, yb - 48 * sc)], fill=col, width=int(3 * sc) + 1)
                d.line([(x_, yb - 34 * sc), (x_ + 9 * sc, yb - 48 * sc)], fill=col, width=int(3 * sc) + 1)
            else:
                d.line([(x_, yb - 34 * sc), (x_ - 7 * sc, yb - 22 * sc)], fill=col, width=int(3 * sc) + 1)
                d.line([(x_, yb - 34 * sc), (x_ + 7 * sc, yb - 22 * sc)], fill=col, width=int(3 * sc) + 1)
    # ash and embers
    amt = min(1.0, dust * 1.2) * (1.0 if tt < 21 else max(0.0, 1 - (tt - 21) / 2.0))
    if amt > 0.02:
        for i in range(80):
            if hr(i, 4) > amt: continue
            sp = 25 + 40 * hr(i, 1)
            y_ = (hr(i, 2) * H + sp * treal) % H
            x_ = hr(i, 0) * W + 30 * math.sin(treal * 0.8 + i)
            r_ = 1.5 + 2 * hr(i, 5)
            col = (255, 150, 70, 255) if fire > 0.3 else (160, 150, 160, 255)
            d.ellipse([x_ - r_, y_ - r_, x_ + r_, y_ + r_], fill=col)
    # fireflies
    ff = sm((tt - 20.5) / 2.0)
    if ff > 0.02:
        for i in range(36):
            x_ = hr(i, 0) * W + 20 * math.sin(treal * 0.7 + i); y_ = 520 + hr(i, 1) * 380 + 14 * math.sin(treal * 0.9 + i * 2)
            bl = 0.5 + 0.5 * math.sin(treal * 2.1 + i * 3)
            d.ellipse([x_ - 6, y_ - 6, x_ + 6, y_ + 6], fill=(220, 255, 150, int(60 * ff * bl)))
            d.ellipse([x_ - 2, y_ - 2, x_ + 2, y_ + 2], fill=(235, 255, 170, int(255 * ff * bl)))

# ---------- frame ----------
def render(t):
    treal = t; tt = dial(t); ta = t - IMPACT_N
    r_a, ax, ay, astart = ast_state(tt)
    pre = tt < IMPACT
    top = kfc(tt, SKY_TOP); bot = kfc(tt, SKY_BOT)
    dust = kf(tt, DUST_D); fire = kf(tt, FIRE); veg = kf(tt, VEG)
    flash = 0.0
    if tt >= IMPACT:
        dt = ta
        flash = 1.0 if dt < 0.08 else (max(0.0, 1 - (dt - 0.08) / 0.85)) ** 2
    # --- sky
    ramp = np.clip(YR / 0.78, 0, 1) ** 0.85
    sky = (np.array(top, np.float32) * (1 - ramp) + np.array(bot, np.float32) * ramp) * np.ones((1, W, 1), np.float32)
    # lights (low-res)
    lf = np.zeros((LH, LW, 3), np.float32)
    def light(cx, cy, rad, col, k):
        d2 = ((GX - cx) ** 2 + (GY - cy) ** 2) / (rad * rad)
        lf[:] += np.exp(-d2 * 1.6)[..., None] * (np.array(col, np.float32) * k)[None, None, :]
    if pre:
        glow = min(1.0, r_a / 70.0) ** 0.8
        light(ax, ay, 40 + r_a * 3.2, (255, 225, 190), 0.30 * glow + 0.04)
        light(ax, ay, 40 + r_a * 7.0, (255, 170, 110), 0.20 * glow)
        dx, dy = astart[0] - ax, astart[1] - ay; L = math.hypot(dx, dy) or 1
        dx, dy = dx / L, dy / L
        if tt > 3.5:
            for kk in range(1, 9):
                dist = r_a * 0.9 * kk * (1.0 + min(1, tt / 12))
                light(ax + dx * dist, ay + dy * dist, max(12, r_a * (1.4 - kk * 0.12)), (255, 190, 120), 0.16 * (1 - kk / 10) * min(1, r_a / 25))
        if tt > 8.5:
            warm = sm((tt - 8.5) / 3.5)
            light(960, 740, 1500, (255, 120, 70), 0.18 * warm)
    if treal < IMPACT_N:
        for li in range(18):
            light(40 + li * 110, 735, 62, (255, 190, 100), 0.10 * (1 - dust))
    if fire > 0:
        fl = 0.92 + 0.08 * math.sin(tt * 31) * math.sin(tt * 17.3)
        light(IMP_X, 735, 620, (255, 120, 50), 0.95 * fire * fl)
        light(960, 760, 1500, (255, 90, 50), 0.35 * fire)
    if tt >= IMPACT:
        R = ta * 1250.0
        if R < 2300:
            dd = np.sqrt((GX - IMP_X) ** 2 + ((GY - 735) / 0.30) ** 2)
            band = np.exp(-((dd - R) / (18 + 0.025 * R)) ** 2) * (1 - R / 2300.0) * 1.1
            lf[:] += band[..., None] * np.array((255, 205, 130), np.float32)[None, None, :]
    # ----- build PIL stage
    sky2 = cv2.resize(np.clip(sky, 0, 255).astype(np.uint8), (W * S, H * S), interpolation=cv2.INTER_LINEAR)
    skyimg = Image.fromarray(sky2)
    d = SS(skyimg)
    # stars
    sa = (1 - dust) * (1 - min(1, fire * 1.3)) * (1 - min(1, r_a / 120.0) * 0.8 if pre else 1)
    if tt > IMPACT + 18: sa *= 0.9
    for (sx, sy, sr) in stars:
        tw = 0.55 + 0.45 * math.sin(tt * (1.5 + sr * 2) + sr * 40)
        v = sa * tw * (0.4 + 0.6 * sr)
        if v > 0.04:
            c = ic(mix(top, (244, 241, 255), min(1, v))); rr = 1 + (sr > 0.85)
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=c)
    # asteroid body
    if pre:
        r = r_a
        pts = []
        n = 14
        for i in range(n):
            ang = 2 * math.pi * i / n + tt * 0.25
            rr = r * (0.82 + 0.28 * ((i * 37 % 11) / 11.0))
            pts.append((ax + rr * math.cos(ang), ay + rr * math.sin(ang)))
        vx, vy = IMP_X - ax, GROUND - ay; vl = math.hypot(vx, vy) or 1
        vx, vy = vx / vl, vy / vl
        d.polygon(pts, fill=(120, 84, 84), outline=(255, 170, 100))
        lit = [(ax + (px - ax) * 0.88 + vx * r * 0.14, ay + (py - ay) * 0.88 + vy * r * 0.14) for px, py in pts]
        d.polygon(lit, fill=(255, 205, 150))
        hot = [(ax + (px - ax) * 0.62 + vx * r * 0.26, ay + (py - ay) * 0.62 + vy * r * 0.26) for px, py in pts]
        d.polygon(hot, fill=(255, 244, 224))
        if r > 14:
            for (ox, oy, rr_) in ((-0.38, -0.25, 0.16), (0.2, -0.38, 0.11), (-0.1, 0.3, 0.13), (0.4, 0.1, 0.09)):
                d.ellipse([ax + ox * r - rr_ * r, ay + oy * r - rr_ * r, ax + ox * r + rr_ * r, ay + oy * r + rr_ * r], fill=(150, 104, 96))
        if tt < 3.4:
            pulse = 0.5 + 0.5 * math.sin(tt * 2 * math.pi / 1.2)
            mr = 30 + 6 * pulse
            fade = 1.0 if tt < 2.6 else max(0.0, 1 - (tt - 2.6) / 0.8)
            d.ellipse([ax - mr, ay - mr, ax + mr, ay + mr], outline=ic(mix(bot, AMB, fade)), width=3)
    # birds (behind the hills)
    bcol = ic(mix(top, (10, 8, 22), 0.7))
    for (b0, b1, dirn, ny) in ((0.0, 9.0, -1, 0), (24.5, 31.5, 1, 1)):
        if b0 <= treal <= b1:
            for bi in range(9):
                u = treal - b0
                bx = (2050 - 150 * u) if dirn < 0 else (-120 + 130 * u)
                bx += 46 * (hr(bi, 5) - 0.5) * 6 + bi * 22 * (-dirn)
                by = 190 + 90 * ny + 60 * hr(bi, 6) + 14 * math.sin(treal * 1.1 + bi)
                fl_ = 0.5 + 0.5 * math.sin(treal * 9 + bi * 1.7)
                d.line([(bx - 10, by - 7 * fl_), (bx, by), (bx + 10, by - 7 * fl_)], fill=bcol, width=2)
    # --- hills / ground
    haze = mix(bot, top, 0.15)
    far_c = mix(haze, (34, 26, 66), 0.55); mid_c = mix(haze, (24, 18, 46), 0.74)
    green_far = (46, 84, 78); green_mid = (38, 72, 62)
    far_c = mix(far_c, green_far, veg * 0.55); mid_c = mix(mid_c, green_mid, veg * 0.6)
    d.polygon(FAR, fill=ic(far_c)); d.polygon(MID, fill=ic(mid_c))
    ground_c = mix(mix(haze, (24, 17, 44), 0.8), (40, 70, 56), veg * 0.5)
    d.rectangle([0, GROUND, W, H], fill=ic(ground_c))
    if veg > 0.05:
        for (tx, tr_, tr2) in trees:
            yb = 735 + 14 * tr_ - 30 * math.sin(tx * 0.0052 + 2.0) * 0.0
            rad = (10 + 22 * tr2) * veg
            col = ic(mix((40, 84, 64), (92, 170, 120), tr2 * 0.6))
            d.ellipse([tx - rad, yb - rad * 1.6, tx + rad, yb + rad * 0.4], fill=col)
    # --- town
    R = max(0.0, ta) * 1250.0 if tt >= IMPACT else -1
    lit_base = kf(tt, [(0, 0.5), (6.0, 0.5), (7.0, 0.92)])
    bshade = mix(mix((24, 18, 46), (8, 7, 18), dust), haze, 0.18)
    for bi, b in enumerate(buildings):
        cx = b['x'] + b['w'] / 2
        dist = abs(cx - IMP_X)
        c = 0.0 if R < 0 else sm((R - dist * 1.05) / 200.0)
        hh = b['h'] * (1 - 0.86 * c)
        x0, x1 = b['x'], b['x'] + b['w']
        col = ic(mix(mix(bshade, (14, 10, 30), b['tone'] * 0.5), (46, 86, 66), veg * (0.35 + 0.4 * c)))
        top_y = GROUND - hh
        poly = [(x0, GROUND), (x0, top_y)]
        nz = 6
        for k in range(1, nz):
            zz = b['zig'][k % 10]
            poly.append((x0 + (x1 - x0) * k / nz, top_y - c * 16 * zz + (1 - c) * 0))
        poly += [(x1, top_y), (x1, GROUND)]
        d.polygon(poly, fill=col)
        # windows
        if c < 0.05 and tt < IMPACT + 0.1:
            cols = max(1, b['w'] // 15); rows = max(1, int(b['h'] // 20))
            for rr_ in range(rows):
                for cc in range(cols):
                    wv = b['wins'][rr_ % 8, cc % 12]
                    if wv < lit_base:
                        wx = x0 + 6 + cc * ((b['w'] - 8) / cols); wy = GROUND - b['h'] + 8 + rr_ * 20
                        flick = 1.0 if wv < lit_base * 0.9 else (0.6 + 0.4 * math.sin(tt * 9 + wv * 50))
                        d.rectangle([wx, wy, wx + 6, wy + 9], fill=ic(mix(col, (255, 190, 90), 0.85 * flick)))
        if veg > 0.2 and c > 0.4:
            rad = 9 + 14 * (b['tone'])
            d.ellipse([cx - rad, top_y - rad * 0.9, cx + rad, top_y + rad * 0.5], fill=ic(mix((40, 84, 64), (98, 176, 126), b['tone'])))
    # tower
    lean = 0.0
    if tt > IMPACT:
        lean = 16 * math.exp(-(ta - 0.55) ** 2 * 3.0) * 1.0 - 0
        lean *= math.exp(-(max(0, ta - 1.4)) * 1.2)
    tcol = ic(mix(mix((18, 13, 36), (8, 7, 18), dust), (60, 110, 84), veg * 0.5))
    ty = GROUND - 345
    bx0, bx1 = TOWER_X - 28, TOWER_X + 28
    tx0, tx1 = TOWER_X - 5 + lean, TOWER_X + 5 + lean
    d.line([(bx0, GROUND), (tx0, ty)], fill=tcol, width=6); d.line([(bx1, GROUND), (tx1, ty)], fill=tcol, width=6)
    nb = 9
    for k in range(nb):
        f0, f1 = k / nb, (k + 1) / nb
        ax0 = bx0 + (tx0 - bx0) * f0; ax1 = bx1 + (tx1 - bx1) * f0
        bx_0 = bx0 + (tx0 - bx0) * f1; bx_1 = bx1 + (tx1 - bx1) * f1
        y0 = GROUND + (ty - GROUND) * f0; y1 = GROUND + (ty - GROUND) * f1
        d.line([(ax0, y0), (bx_1, y1)], fill=tcol, width=3); d.line([(ax1, y0), (bx_0, y1)], fill=tcol, width=3)
        d.line([(ax0, y0), (ax1, y0)], fill=tcol, width=3)
    d.rectangle([tx0 - 12, ty - 8, tx1 + 12, ty + 4], fill=tcol)
    if pre:
        blink = 0.5 + 0.5 * math.sin(tt * 2 * math.pi / 1.0)
        d.ellipse([tx0 - 5, ty - 18, tx1 + 5, ty - 6], fill=ic(mix(tcol, (255, 120, 90), 0.4 + 0.6 * blink)))
    elif veg > 0.7:
        d.ellipse([tx0 - 4, ty - 15, tx1 + 4, ty - 5], fill=ic(mix(tcol, (255, 200, 120), (veg - 0.7) * 2.5)))
    detail_town(d, treal, tt, ta, veg, dust, fire, haze, bshade, ground_c)
    # mid-ground road and near hill
    d.polygon(NEAR, fill=ic(mix(mix(haze, (18, 13, 36), 0.9), (50, 96, 70), veg * 0.65)))
    if veg > 0.05:
        for gx in range(0, 1100, 38):
            gy = np.interp(gx, [p[0] for p in NEAR[2:-2]], [p[1] for p in NEAR[2:-2]])
            h_ = 14 * veg * (0.6 + 0.4 * math.sin(gx))
            d.line([(gx, gy), (gx - 4, gy - h_)], fill=ic((92, 170, 118)), width=3)
    detail_deer(d, treal, tt, veg)
    # --- dust fog (before the hero so the hero stays readable)
    imgf = cv2.resize(np.asarray(skyimg), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    cn = np.roll(NOISE, int(treal * 2.2) % 512, axis=1)
    cl = cv2.resize(cn, (W, 560), interpolation=cv2.INTER_CUBIC)
    cl = np.clip((cl - 0.52) * 2.4, 0, 1)
    cfade = np.clip(1 - np.abs((np.arange(560) - 260) / 260.0), 0, 1)[:, None]
    ca = (cl * cfade * 0.30 * (1 - dust) * (1 - min(1, fire * 1.5)))[..., None]
    ccol = np.array(mix(top, (96, 74, 150), 0.45), np.float32)
    imgf[:560] = imgf[:560] * (1 - ca) + ccol * ca
    if dust > 0.01:
        sh_x = int((tt * 9) % 512)
        n = np.roll(NOISE, sh_x, axis=1)
        n2 = np.roll(NOISE[::-1], -sh_x // 2, axis=1)
        dens = np.clip(0.5 * n + 0.5 * n2, 0, 1)
        dens = np.clip((dens - 0.25) * 1.5 + 0.3, 0, 1)
        dens = cv2.resize(dens, (W, H), interpolation=cv2.INTER_CUBIC)
        vert = (0.45 + 0.55 * np.clip((np.arange(H, dtype=np.float32) - 200) / 700.0, 0, 1))[:, None]
        a = np.clip(dens * vert * dust * 1.0 + dust * 0.30, 0, 0.95)
        colx = np.exp(-((np.arange(W, dtype=np.float32) - TOWER_X) / 190.0) ** 2)[None, :]
        rowm = (np.arange(H, dtype=np.float32) < GROUND + 20)[:, None]
        a = (a * (1 - 0.62 * colx * rowm))[..., None]
        dc = np.array(kfc(tt, DUST_COL), np.float32)
        imgf = imgf * (1 - a) + dc[None, None, :] * a
    skyimg = Image.fromarray(np.clip(imgf, 0, 255).astype(np.uint8))
    # --- hero + shadows
    hx, hy, hs = 300, 862, 0.78
    hero2 = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); sd = SS(hero2)
    sd.ellipse([hx - 62, hy - 9, hx + 62, hy + 11], fill=(0, 0, 0, 120))
    sec = sm((tt - 4.6) / 1.4) * (1 if pre else max(0, 1 - ta * 1.2))
    if sec > 0:
        sd.ellipse([hx - 150, hy - 8, hx - 20, hy + 12], fill=(0, 0, 0, int(95 * sec)))
    base = skyimg.convert('RGBA')
    d = SS(hero2)
    detail_fx(d, treal, tt, ta, dust, fire)
    if pre:
        lx, ly = ax - hx, ay - (hy - 180)
    elif tt < 21.2:
        lx, ly = 1.0, 0.1
    else:
        lx, ly = TOWER_X - hx, 520 - (hy - 180)
    ln = math.hypot(lx, ly) or 1
    look = (lx / ln, ly / ln)
    sq = 1.0; wide = 0.0
    if tt >= IMPACT:
        dt2 = ta
        wide = max(0.0, 1 - dt2 / 1.2); sq = 1 - 0.07 * math.exp(-dt2 * 5) * (math.sin(dt2 * 22) * 0.5 + 0.5)
    elif tt > 11.0:
        wide = sm((tt - 11.0) / 1.4)
    draw_hero(d, hx, hy, hs, look, sq, wide, tt)
    base.alpha_composite(hero2.resize((W, H), Image.LANCZOS))
    img = np.asarray(base.convert('RGB')).astype(np.float32)
    # --- light field
    lfu = cv2.resize(lf, (W, H), interpolation=cv2.INTER_LINEAR)
    img = img + lfu
    # --- flash
    if flash > 0:
        img = img * (1 - flash) + np.array([255, 244, 225], np.float32) * flash
    img = img * VIG[..., None]
    global CAM
    zc = kf(treal, [(0, 1.0), (3.0, 1.035), (6.0, 1.07), (9.2, 1.10), (16.2, 1.12), (19.0, 1.11), (20.3, 1.03), (24.5, 1.0), (31.5, 1.09)])
    cxc = kf(treal, [(0, 960), (9.2, 985), (16.2, 940), (19.0, 940), (24.5, 960), (31.5, 1010)])
    cyc = kf(treal, [(0, 560), (9.2, 590), (16.2, 610), (19.0, 610), (24.5, 560), (31.5, 640)])
    cxc = min(max(cxc, W / (2 * zc)), W - W / (2 * zc)); cyc = min(max(cyc, H / (2 * zc)), H - H / (2 * zc))
    CAM = (zc, cxc, cyc)
    if abs(zc - 1.0) > 1e-3:
        Mc = np.float32([[zc, 0, W / 2 - zc * cxc], [0, zc, H / 2 - zc * cyc]])
        img = cv2.warpAffine(img, Mc, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    img = img * HUDSHADE[..., None]
    if flash > 0.02:
        hm = (1 - HUDSHADE) / 0.62
        img = img * (1 - 0.45 * flash * hm)[..., None]
    img = np.clip(img, 0, 255)
    # --- shake
    if tt >= IMPACT:
        dt3 = ta
        amp = 24 * math.exp(-dt3 * 2.6)
        if amp > 0.5:
            M = np.float32([[1, 0, amp * math.sin(dt3 * 58)], [0, 1, amp * 0.6 * math.cos(dt3 * 47)]])
            img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    out = Image.fromarray(img.astype(np.uint8))
    return draw_hud(out, treal)

def job(i):
    fn = f'{OUT}/f{i:04d}.png'
    if os.path.exists(fn): return i
    render(i / FPS).save(fn, compress_level=1)
    return i

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        os.makedirs(os.path.join(ROOT, 'stills'), exist_ok=True)
        for s in sys.argv[2].split(','):
            tt = float(s)
            render(tt).save(os.path.join(ROOT, 'stills', f't{tt:06.2f}.png'))
            print('saved', tt)
    else:
        a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        b = int(sys.argv[3]) if len(sys.argv) > 3 else NF
        with Pool(2) as p:
            for k, _ in enumerate(p.imap_unordered(job, range(a, b), chunksize=4)):
                if k % 60 == 0: print(k, flush=True)
