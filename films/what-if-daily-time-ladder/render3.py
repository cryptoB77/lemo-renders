#!/usr/bin/env python3
"""What If Daily long: "You Have 1 Year Before the Asteroid Hits" (timeline film, 1920x1080, 24 fps).
The voice is the clock: durations.csv (48 lines) + planned silent beats set every picture time.
Usage: render3.py timeline | render3.py still F1,F2,... | render3.py all A B   (frame range, writes frames/fNNNN.png)
Drawn entirely in code. Own town, own palette, own HUD wording. No narration audio lives in this repo.
"""
import sys, os, math, csv, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1920, 1080, 24
ROOT = os.environ.get('FILM_ROOT', os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'frames')
FP = os.environ.get('FONT_DIR', os.path.join(HERE, 'fonts')) + '/'

LAV = (179, 174, 245); YEL = (255, 210, 63); CORAL = (255, 107, 94)
AMB = (255, 179, 71); OFF = (244, 241, 255); OUTLINE = (30, 20, 48)
BG0 = (27, 20, 51); BG1 = (42, 31, 77); BG2 = (58, 45, 107)

def sm(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def kf(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1: return v0 + (v1 - v0) * sm((t - t0) / max(1e-6, t1 - t0))
    return pts[-1][1]
def lin(t, pts):
    return float(np.interp(t, [a for a, b in pts], [b for a, b in pts]))
def kfc(t, pts):
    return tuple(kf(t, [(a, c[i]) for a, c in pts]) for i in range(3))
def mix(a, b, k):
    return tuple(a[i] * (1 - k) + b[i] * k for i in range(3))
def ic(c): return tuple(int(max(0, min(255, round(v)))) for v in c)
def hr(i, k=0): return (math.sin(i * 127.1 + k * 311.7 + 1.3) * 43758.5453) % 1.0

# =====================================================================
# TIMELINE (voice is the clock)
# =====================================================================
DUR = {}; TEMPO = {}
with open(os.path.join(HERE, 'durations.csv')) as fh:
    for row in csv.DictReader(fh):
        DUR[int(row['line'][1:])] = float(row['seconds']); TEMPO[int(row['line'][1:])] = float(row.get('tempo') or 1.0)
# gap BEFORE each line (silent beats where the picture needs them)
GAP = {i: 0.6 for i in range(1, 49)}
GAP.update({1: 0.5, 2: 0.35, 3: 0.6, 4: 0.45, 5: 0.6, 6: 2.4, 7: 0.6, 8: 0.8, 9: 0.9, 10: 1.6, 11: 0.5, 12: 0.9,
            13: 0.8, 14: 0.6, 15: 0.9, 16: 2.4, 17: 1.8, 18: 0.6, 19: 0.8, 20: 0.9, 21: 2.2, 22: 2.6, 23: 1.2,
            25: 1.2, 26: 0.6, 27: 0.9, 28: 0.8, 29: 0.8, 30: 0.7, 31: 2.2, 32: 0.9, 33: 0.9, 34: 0.8, 35: 0.8,
            36: 2.4, 37: 0.8, 38: 0.7, 39: 2.6, 40: 1.0, 41: 0.9, 42: 1.6, 43: 0.8, 44: 1.4, 45: 0.8, 46: 1.6,
            47: 0.9, 48: 1.2})
T_THREE, T_TWO, T_ONE = 0.0, 1.82, 2.72      # word times inside L23
FLASH_AFTER_ONE = 1.6                         # silence between "One" and the flash
HOLD_AFTER_FLASH = 3.4                        # boom + shockwave before L24
END_HOLD = 6.0
S = {}; E = {}
t = 0.0
ORDER = list(range(1, 40)) + [41, 40] + list(range(42, 49))   # sea life (2-3 yrs) before plants at full speed (4 yrs)
for i in ORDER:
    if i == 24:
        t = S[23] + T_ONE / TEMPO[23] + FLASH_AFTER_ONE + HOLD_AFTER_FLASH
    else:
        t += GAP[i]
    S[i] = round(t, 3); t += DUR[i]; E[i] = round(t, 3)
TOTAL = E[48] + END_HOLD
NF = int(math.ceil(TOTAL * FPS))
FLASH = S[23] + T_ONE / TEMPO[23] + FLASH_AFTER_ONE
# word offsets in this file were measured on the first takes; wordmap.json (optional) maps them onto the
# current takes per line: piecewise-linear knots [old_t, new_t] built from matched word starts.
WMAP = {}
_wm = os.path.join(HERE, 'wordmap.json')
if os.path.exists(_wm):
    import json as _json
    WMAP = {int(k): v for k, v in _json.load(open(_wm)).items()}
def _remap(i, s):
    kn = WMAP.get(i)
    if not kn: return s / TEMPO[i]
    for (a0, b0), (a1, b1) in zip(kn, kn[1:]):
        if s <= a1:
            return b0 + (b1 - b0) * (s - a0) / max(1e-6, a1 - a0)
    return kn[-1][1] + (s - kn[-1][0])
def w(i, s): return S[i] + _remap(i, s)   # word time inside line i

# ---- story clock r (the 31.5 s test film's clock) driven by film time F
STORY = [
    (0.0, 0.0), (E[5], 1.5), (S[9] - 0.2, 1.6), (E[9], 2.2), (S[15] - 0.3, 2.4), (w(16, 0.32), 5.4), (E[16], 6.6),
    (S[20] - 0.3, 7.0), (w(21, 0.24), 9.2), (E[21], 10.0), (w(22, 0.32), 13.8), (E[22], 15.0),
    (w(23, T_THREE), 16.2), (w(23, T_TWO), 17.2), (w(23, T_ONE), 18.2), (FLASH, 19.2), (FLASH + 3.0, 21.0),
    (E[24], 21.6), (S[27], 21.7), (E[29], 22.1), (w(30, 5.28), 22.3), (E[35], 22.6),
    (w(36, 0.64), 22.6), (w(36, 2.6), 0.5), (S[37], 0.5),
    (S[39] - 1.0, 24.3), (E[39], 25.0), (S[40], 25.2), (E[40], 27.0), (S[42] - 1.0, 28.5), (S[44], 30.0), (E[45], 31.5),
    (TOTAL, 31.5)]
def story(F):
    # piecewise linear with an instant jump where keys repeat F (rewind cut)
    return lin(F, STORY)
IMPACT = 12.5; IMPACT_N = 19.2
DIAL = [(0, 0), (9.2, 2.8), (13.8, 6.2), (16.2, 9.5), (17.2, 10.5), (18.2, 11.5), (19.2, 12.5), (20.2, 15.2), (24.5, 21.2), (31.5, 27.0)]
def dial(r): return float(np.interp(r, [a for a, b in DIAL], [b for a, b in DIAL]))

# ---- shots: (start, end, scene)
SHOTS = [
    (0.0, w(5, 3.2), 'town'), (w(5, 3.2), S[6] - 1.4, 'future'), (S[6] - 1.4, S[9] - 0.2, 'scope'), (S[9] - 0.2, S[10] - 0.9, 'town'),
    (S[10] - 0.9, S[15] - 0.3, 'dart'), (S[15] - 0.3, S[17] - 1.0, 'town'), (S[17] - 1.0, S[20] - 0.3, 'chely'),
    (S[20] - 0.3, S[25] - 0.4, 'town'), (S[25] - 0.4, S[27] - 0.3, 'crater'), (S[27] - 0.3, S[28] - 0.3, 'town'),
    (S[28] - 0.3, S[29] - 0.3, 'globe'), (S[29] - 0.3, S[32] - 0.3, 'town'), (S[32] - 0.3, S[33] - 0.3, 'plant'),
    (S[33] - 0.3, S[34] - 0.3, 'town'), (S[34] - 0.3, S[35] - 0.3, 'plant'), (S[35] - 0.3, E[35] + 0.6, 'food'),
    (E[35] + 0.6, S[37] - 0.3, 'town'), (S[37] - 0.3, S[39] - 1.0, 'space'), (S[39] - 1.0, S[41] - 0.3, 'town'),
    (S[41] - 0.3, S[40] - 0.6, 'crater'), (S[40] - 0.6, S[46] + 0.2, 'town'), (S[46] + 0.2, TOTAL + 1, 'zoom')]
def shot_at(F):
    for (a, b, sc) in SHOTS:
        if a - 1e-9 <= F < b: return a, b, sc
    return SHOTS[-1]

CHAPTERS = [(S[6] - 1.2, '01', 'FIRST, A CONFESSION'), (S[10] - 0.7, '02', "WHY CAN'T WE PUSH IT?"),
            (S[17] - 0.8, '03', 'THE ROCK NOBODY SAW'), (S[22] - 2.4, '04', 'THE LAST HOUR'),
            (S[25] - 0.2, '05', 'THE FIRST DAY'), (S[31] - 2.0, '06', 'THE DARK'),
            (S[36] - 2.2, '07', 'REWIND: TEN YEARS'), (S[39] - 0.8, '08', 'AFTER')]

# ---- counter (town + post-impact cutaways). Each entry: (F, label, [texts...], roll_duration)
BEFORE = 'ASTEROID ARRIVES IN'; AFTER = 'SINCE IMPACT'
def days(a, b, n):
    vals = [round(a + (b - a) * k / (n - 1)) for k in range(n)]
    return [f'{v:,} DAYS' for v in vals]
COUNTER = [
    (0.0, BEFORE, ['365 DAYS'], 0),
    (w(16, 0.32) - 2.2, BEFORE, days(365, 100, 12), 2.2),
    (w(21, 0.24) - 2.0, BEFORE, days(100, 30, 10), 2.0),
    (w(22, 0.32) - 2.4, BEFORE, days(30, 1, 8)[:-1] + ['1 DAY', '12 HOURS', '6 HOURS', '3 HOURS', '1 HOUR'], 2.4),
    (w(23, T_THREE), BEFORE, ['3 SECONDS'], 0), (w(23, T_TWO), BEFORE, ['2 SECONDS'], 0),
    (w(23, T_ONE), BEFORE, ['1 SECOND'], 0), (FLASH, AFTER, ['LIVE'], 0),
    (w(25, 0.0), AFTER, ['10 MINUTES'], 0), (S[27], AFTER, ['1 HOUR'], 0), (w(28, 0.0), AFTER, ['A FEW HOURS'], 0),
    (w(29, 0.0), AFTER, ['1 DAY'], 0), (w(32, -0.2), AFTER, ['2 WEEKS'], 0), (w(33, 0.24), AFTER, ['1 YEAR'], 0),
    (w(36, 0.8), AFTER, ['1 YEAR', '6 MONTHS', '1 MONTH', '1 DAY', '1 HOUR'], 1.2),
    (w(36, 2.1), BEFORE, ['1 HOUR', '1 DAY', '30 DAYS', '1 YEAR', '3 YEARS', '6 YEARS', '10 YEARS'], 3.6),
    (S[39] - 0.8, AFTER, ['2 YEARS'], 0), (S[41] - 0.3, AFTER, ['2-3 YEARS'], 0),
    (S[40] - 0.6, AFTER, ['3 YEARS', '4 YEARS'], 0.9),
    (S[42] - 1.4, AFTER, ['3 YEARS', '10 YEARS', '50 YEARS', '100 YEARS', '300 YEARS', '600 YEARS', '1,000 YEARS'], 1.4),
    (S[44] - 1.2, AFTER, ['1,000 YEARS', '3,000 YEARS', '8,000 YEARS', '15,000 YEARS', '22,000 YEARS', '30,000 YEARS'], 1.2),
]
SCALE = [  # (F0, F1, text) sourced comparison line under the counter
    (w(2, 4.16), E[2] + 1.5, 'WIDER THAN EVEREST IS TALL'), (w(16, 2.0), E[16] + 0.5, 'PLANES FULL. ROADS EMPTY.'),
    (S[20], E[21] + 1.0, '500x WIDER THAN THE CHELYABINSK ROCK'), (S[22] - 1.0, E[22], 'EVERYONE WHO CAN IS OUTSIDE'),
    (w(31, 1.7), E[31] + 0.6, 'SULFUR #325'), (S[33], E[33] + 0.3, 'THE SKY IS STILL DARK'),
    (S[39], E[39] + 0.4, 'THE LIGHT COMES BACK'), (S[40] + 0.2, E[40] + 0.4, 'PLANTS GROW AT FULL SPEED'), (S[45], E[45] + 0.3, '3 IN 4 SPECIES GONE. LIFE KEPT GOING.')]

def timeline_json():
    return dict(total=TOTAL, frames=NF, flash=FLASH, lines={f'L{i:02d}': [S[i], E[i]] for i in range(1, 49)},
                shots=[[a, min(b, TOTAL), s] for a, b, s in SHOTS],
                ticks=[w(23, T_THREE), w(23, T_TWO), w(23, T_ONE)],
                rolls=[[c[0], c[3], len(c[2])] for c in COUNTER if c[3] > 0],
                chapters=[[c[0], c[1], c[2]] for c in CHAPTERS])

# =====================================================================
# DRAW HELPERS
# =====================================================================
SSF = 2
class SS:
    def __init__(self, img): self.d = ImageDraw.Draw(img)
    def _c(self, xy):
        if isinstance(xy[0], (tuple, list)): return [(x * SSF, y * SSF) for x, y in xy]
        return [v * SSF for v in xy]
    def polygon(self, xy, fill=None, outline=None): self.d.polygon(self._c(xy), fill=fill, outline=outline)
    def ellipse(self, xy, fill=None, outline=None, width=1): self.d.ellipse(self._c(xy), fill=fill, outline=outline, width=int(width * SSF))
    def rectangle(self, xy, fill=None, outline=None, width=1): self.d.rectangle(self._c(xy), fill=fill, outline=outline, width=int(width * SSF))
    def line(self, xy, fill=None, width=1, joint=None): self.d.line(self._c(xy), fill=fill, width=int(width * SSF), joint=joint)
    def arc(self, xy, start, end, fill=None, width=1): self.d.arc(self._c(xy), start, end, fill=fill, width=int(width * SSF))
    def rounded_rectangle(self, xy, radius=0, fill=None, outline=None, width=1): self.d.rounded_rectangle(self._c(xy), radius=radius * SSF, fill=fill, outline=outline, width=int(width * SSF))
def new2x(col=(0, 0, 0, 0)):
    img = Image.new('RGBA', (W * SSF, H * SSF), col); return img, SS(img)
def down(img2x): return img2x.resize((W, H), Image.LANCZOS)

_F = {}
def font(name, size):
    k = (name, int(size))
    if k not in _F: _F[k] = ImageFont.truetype(FP + name, int(size))
    return _F[k]
def tracked(d, x, y, text, f, fill, tr, shadow=True, stroke=0):
    a = fill[3] if len(fill) > 3 else 255
    for ch in text:
        if shadow: d.text((x + 2, y + 2), ch, font=f, fill=(0, 0, 0, int(150 * a / 255)))
        d.text((x, y), ch, font=f, fill=fill, stroke_width=stroke, stroke_fill=(20, 12, 30, a) if stroke else None)
        x += f.getlength(ch) + tr
    return x
def tracked_len(text, f, tr): return sum(f.getlength(c) + tr for c in text)
def label(d, x, y, text, size=28, col=OFF, a=1.0, tr=4, face='Poppins-Medium.ttf', anchor='l', stroke=0):
    """Text drawn OPAQUE on its own layer, then faded with one scalar alpha and composited (no bitten glyphs)."""
    f = font(face, size); a = max(0.0, min(1.0, a))
    tl = tracked_len(text, f, tr)
    if anchor == 'c': x = x - tl / 2
    elif anchor == 'r': x = x - tl
    if a <= 0.004: return x + tl
    pad = 8 + stroke * 2
    lay = Image.new('RGBA', (int(tl + 2 * pad + 4), int(size * 1.7 + 2 * pad)), (0, 0, 0, 0))
    end = tracked(ImageDraw.Draw(lay), pad, pad, text, f, tuple(col) + (255,), tr, stroke=stroke)
    fade_layer(lay, a)
    d._image.alpha_composite(lay, (int(round(x - pad)), int(round(y - pad))))
    return x + (end - pad)
def fade_layer(lay, a):
    if a < 0.999:
        al = np.asarray(lay.getchannel('A')).astype(np.float32) * a
        lay.putalpha(Image.fromarray(al.astype(np.uint8)))
    return lay
def overlay(img, a, fn):
    """Draw shapes opaque on a full layer, fade with a scalar alpha, composite."""
    if a <= 0.004: return
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(lay)); img.alpha_composite(fade_layer(lay, a))

def gradient_bg(top, bot):
    ramp = np.linspace(0, 1, H, dtype=np.float32)[:, None, None] ** 0.9
    return (np.array(top, np.float32) * (1 - ramp) + np.array(bot, np.float32) * ramp) * np.ones((1, W, 1), np.float32)
SPACE_STARS = [(hr(i, 1) * W, hr(i, 2) * H, hr(i, 3)) for i in range(260)]
def stars_on(d, F, k=1.0, scale=1.0):
    for i, (x, y, s) in enumerate(SPACE_STARS):
        tw = 0.55 + 0.45 * math.sin(F * (1.3 + s * 2) + s * 40)
        v = k * tw * (0.35 + 0.65 * s)
        if v < 0.05: continue
        rr = (0.8 + 1.2 * (s > 0.85)) * scale
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=ic(mix(BG0, OFF, min(1, v))))
VIG = None
def vignette(img, k=0.30):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        VIG = (1 - ((xx - W / 2) / (W / 2)) ** 2 / 2 - ((yy - H / 2) / (H / 2)) ** 2 / 2).astype(np.float32)
    return img * (1 - k * (1 - VIG))[..., None]

def rock_poly(cx, cy, r, rot=0.0, n=14, seed=0):
    pts = []
    for i in range(n):
        ang = 2 * math.pi * i / n + rot
        rr = r * (0.82 + 0.28 * hr(i, 30 + seed))
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    return pts
def draw_rock(d, cx, cy, r, rot=0.0, lit=(-0.7, -0.5), seed=0, base=(92, 78, 100), glow=True):
    pts = rock_poly(cx, cy, r, rot, seed=seed)
    d.polygon(pts, fill=base)
    vx, vy = lit
    l1 = [(cx + (px - cx) * 0.80 + vx * r * 0.16, cy + (py - cy) * 0.80 + vy * r * 0.16) for px, py in pts]
    d.polygon(l1, fill=ic(mix(base, (190, 172, 190), 0.45)))
    l2 = [(cx + (px - cx) * 0.52 + vx * r * 0.32, cy + (py - cy) * 0.52 + vy * r * 0.32) for px, py in pts]
    d.polygon(l2, fill=ic(mix(base, (214, 198, 214), 0.6)))
    if r > 10:
        for (ox, oy, rr_) in ((-0.30, -0.20, 0.13), (0.22, -0.34, 0.08), (-0.05, 0.30, 0.11), (0.38, 0.12, 0.07), (-0.45, 0.20, 0.06)):
            ex, ey, er = cx + ox * r, cy + oy * r, rr_ * r
            d.ellipse([ex - er, ey - er * 0.8, ex + er, ey + er * 0.8], fill=ic(mix(base, (40, 30, 52), 0.45)))
            d.arc([ex - er, ey - er * 0.8, ex + er, ey + er * 0.8], 20, 160, fill=ic(mix(base, (230, 214, 230), 0.55)), width=max(1, er * 0.18))
    if glow:
        rim = [(cx + (px - cx) * 1.0, cy + (py - cy) * 1.0) for px, py in pts]
        d.line(rim[:6] + [rim[6]], fill=(255, 190, 120), width=max(2, r * 0.025))
def check(d, x, y, s, col):
    d.line([(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)], fill=col, width=max(2, s * 0.35))
def cross(d, x, y, s, col, wdt=6):
    d.line([(x - s, y - s), (x + s, y + s)], fill=col, width=wdt); d.line([(x - s, y + s), (x + s, y - s)], fill=col, width=wdt)
def stamp(img, text, cx, cy, size, col, ang=-8, a=1.0, pop=0.0):
    """Rubber-stamp text box (opaque layer + scalar alpha)."""
    f = font('Poppins-Bold.ttf', int(size * (1 + 0.25 * pop)))
    tw = tracked_len(text, f, 6); th = f.size * 1.25
    lay = Image.new('RGBA', (int(tw + 60), int(th + 40)), (0, 0, 0, 0))
    dd = ImageDraw.Draw(lay)
    dd.rounded_rectangle([6, 6, lay.width - 6, lay.height - 6], radius=10, outline=col + (255,), width=6)
    tracked(dd, 30, 14, text, f, col + (255,), 6, shadow=False)
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    al = np.asarray(lay.getchannel('A')).astype(np.float32) * a
    lay.putalpha(Image.fromarray(al.astype(np.uint8)))
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

# =====================================================================
# TOWN WORLD (from the approved test film, now on two clocks: story r and animation F)
# =====================================================================
rng = np.random.RandomState(11)
GROUND = 745; TOWER_X = 1010; IMP_X = 1250
buildings = []
x = 600
while x < 1820:
    bw = int(rng.randint(32, 76)); bh = int(rng.randint(48, 160))
    if abs((x + bw / 2) - TOWER_X) < 60:
        x += 70; continue
    buildings.append(dict(x=x, w=bw, h=bh, zig=rng.rand(10), wins=rng.rand(8, 12), tone=rng.rand())); x += bw + int(rng.randint(3, 14))
stars = [(rng.randint(0, W), rng.randint(0, 560), rng.rand()) for _ in range(150)]
trees = [(rng.randint(560, 1900), rng.rand(), rng.rand()) for _ in range(70)]
def hill_poly(base, amp, f1, f2, ph, x0=0, x1=W, step=24):
    pts = [(x0, H)]
    for xx in range(x0, x1 + step, step):
        pts.append((xx, base - amp * (0.6 * math.sin(xx * f1 + ph) + 0.4 * math.sin(xx * f2 + ph * 1.7))))
    pts.append((x1 + step, H)); return pts
FAR = hill_poly(690, 55, 0.0035, 0.011, 0.5); MID = hill_poly(722, 34, 0.0052, 0.015, 2.0)
NEAR = [(0, 1080), (0, 905), (140, 868), (360, 858), (560, 878), (780, 925), (1100, 962), (1500, 985), (1920, 1000), (1920, 1080)]
def make_noise(seed, sz=(288, 512)):
    r = np.random.RandomState(seed); n = np.zeros(sz, np.float32)
    for k, s in enumerate([4, 8, 16, 32]):
        a = r.rand(sz[0] // s + 2, sz[1] // s + 2).astype(np.float32)
        n += cv2.resize(a, (sz[1], sz[0]), interpolation=cv2.INTER_CUBIC) / (k + 1)
    return (n - n.min()) / (n.max() - n.min())
NOISE = cv2.GaussianBlur(make_noise(3), (0, 0), 3.2)
NOISE = ((NOISE - NOISE.min()) / (NOISE.max() - NOISE.min())).astype(np.float32)
_w = (np.sin(np.linspace(0, np.pi, NOISE.shape[1])) ** 2).astype(np.float32)[None, :]
NOISE = NOISE * _w + np.roll(NOISE, NOISE.shape[1] // 2, axis=1) * (1 - _w)
NOISE = ((NOISE - NOISE.min()) / (NOISE.max() - NOISE.min())).astype(np.float32)
LS = 4; LH, LW = H // LS, W // LS
GX, GY = np.meshgrid(np.arange(LW, dtype=np.float32) * LS, np.arange(LH, dtype=np.float32) * LS)
YR = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
_yy, _xx = np.mgrid[0:H, 0:W]
HUDSHADE = (1 - 0.62 * np.clip(1 - _xx / 1200.0, 0, 1) * np.clip(1 - _yy / 560.0, 0, 1)).astype(np.float32)
del _yy, _xx

SKY_TOP = [(0, (27, 20, 51)), (7.5, (38, 22, 60)), (12.4, (70, 28, 48)), (13.5, (120, 40, 30)), (15.5, (32, 24, 30)),
           (18, (10, 12, 20)), (21, (18, 22, 44)), (24, (30, 26, 70)), (27, (38, 32, 86))]
SKY_BOT = [(0, (58, 45, 107)), (7.5, (100, 56, 88)), (12.4, (210, 110, 70)), (13.5, (255, 130, 50)), (15.5, (120, 70, 50)),
           (18, (30, 34, 46)), (21, (58, 68, 96)), (24, (130, 120, 190)), (27, (170, 150, 210))]
DUST_COL = [(12.5, (90, 60, 50)), (15.5, (55, 45, 45)), (18, (30, 32, 40)), (21, (70, 78, 98)), (24, (120, 120, 150)), (27, (140, 130, 170))]
DUST_D = [(0, 0), (12.5, 0), (13.3, 0.25), (15.5, 0.75), (18, 0.95), (21, 0.75), (23.5, 0.28), (27, 0.12)]
FIRE = [(12.5, 0), (13.4, 1.0), (15.2, 0.9), (18.5, 0.15), (20, 0)]
VEG = [(0, 0), (20, 0), (23, 0.5), (26, 1.0)]
AST_R = [(0, 24), (2.8, 44), (4.6, 56), (6.2, 72), (7.5, 92), (9.5, 140), (11.5, 260), (12.5, 520)]
def ast_state(tt):
    tt = min(tt, IMPACT - 0.001)
    for (t0, r0), (t1, r1) in zip(AST_R, AST_R[1:]):
        if tt <= t1:
            r = math.exp(math.log(r0) + (math.log(r1) - math.log(r0)) * (tt - t0) / (t1 - t0)); break
    q = (tt / 12.5) ** 2.0
    sx, sy = 1620.0, 150.0; ex, ey = IMP_X, GROUND - 20
    return r, sx + (ex - sx) * q, sy + (ey - sy) * q, (sx, sy)

def draw_hero(d, cx, fy, s, look, squash=1.0, wide=0.0, mood='calm'):
    def P(x, y): return (cx + x * s, fy + y * s * squash)
    k = 2.2 * s
    for sx in (-1, 1):
        d.line([P(sx * 12, -62), P(sx * 14, -4)], fill=(15, 12, 24), width=int(6 * s + 2))
        d.ellipse([P(sx * 14 - 11, -9)[0], P(sx * 14, -9)[1], P(sx * 14 + 11, 0)[0] + 2, P(sx * 14, 3)[1]], fill=(15, 12, 24))
    d.rounded_rectangle([P(-35, -142), P(35, -52)], radius=int(22 * s), fill=YEL, outline=OUTLINE, width=int(k))
    d.ellipse([P(-30, -156)[0], P(0, -156)[1], P(30, -126)[0], P(0, -126)[1]], fill=(236, 184, 40), outline=OUTLINE, width=int(k))
    for sx in (-1, 1):
        d.line([P(sx * 7, -128), P(sx * 8, -98)], fill=OFF, width=max(2, int(3 * s)))
    for sx in (-1, 1):
        d.line([P(sx * 34, -128), P(sx * 52, -84)], fill=YEL, width=int(13 * s), joint='curve')
        d.ellipse([P(sx * 52 - 10, -94)[0], P(0, -94)[1], P(sx * 52 + 10, -74)[0], P(0, -74)[1]], fill=(15, 12, 24))
    d.ellipse([P(-47, -240)[0], P(0, -240)[1], P(47, -146)[0], P(0, -146)[1]], fill=LAV, outline=OUTLINE, width=int(k * 1.3))
    ey = -196
    for sx in (-1, 1):
        r = 15 + 4 * wide; ex = sx * 18
        d.ellipse([P(ex - r, ey - r)[0], P(0, ey - r)[1], P(ex + r, ey + r)[0], P(0, ey + r)[1]], fill=(255, 255, 255), outline=OUTLINE, width=max(2, int(k * 0.7)))
        pr = 6.5 - 2.5 * wide; px, py = ex + look[0] * 7, ey + look[1] * 7
        d.ellipse([P(px - pr, py - pr)[0], P(0, py - pr)[1], P(px + pr, py + pr)[0], P(0, py + pr)[1]], fill=(25, 18, 40))
        by = ey - r - 5 - 3 * wide
        tilt = 1 if mood != 'worried' else 5
        d.line([P(ex - 9, by + tilt * sx * -1), P(ex + 9, by - tilt * sx * -1)], fill=OUTLINE, width=max(2, int(4 * s)))
    if wide > 0.3:
        d.ellipse([P(-7, -170)[0], P(0, -170)[1], P(7, -156)[0], P(0, -156)[1]], fill=(60, 30, 50), outline=OUTLINE, width=max(2, int(k * 0.6)))
    elif mood == 'curious':
        d.arc([P(-12, -178)[0], P(0, -178)[1], P(12, -162)[0], P(0, -162)[1]], 15, 165, fill=OUTLINE, width=max(2, int(k * 0.8)))
    elif mood == 'calm':
        d.line([P(-9, -164), P(9, -164)], fill=OUTLINE, width=max(2, int(k * 0.8)))
    else:
        d.arc([P(-11, -170)[0], P(0, -170)[1], P(11, -156)[0], P(0, -156)[1]], 195, 345, fill=OUTLINE, width=max(2, int(k * 0.8)))

NCARS = 24
CARCOL = [(110, 70, 120), (70, 110, 120), (150, 110, 90), (90, 90, 140), (120, 60, 70), (80, 120, 100)]
def detail_town(d, F, r, tt, ta, veg, dust, fire, haze, bshade, ground_c, cars):
    R = ta * 1250.0 if ta >= 0 else -1
    pre_ = r < IMPACT_N
    rc = mix(mix(ground_c, (10, 8, 22), 0.55), (40, 70, 52), veg * 0.7)
    d.rectangle([0, 770, W, 806], fill=ic(rc))
    dash = ic(mix(rc, (200, 190, 150), 0.30 * (1 - veg) * (1 - dust)))
    for dx_ in range(0, W, 70): d.rectangle([dx_, 787, dx_ + 34, 789], fill=dash)
    for li in range(18):
        px = 40 + li * 110
        broken = ta > 0.3 and hr(li, 7) < 0.7
        tilt = (6 + 10 * hr(li, 8)) if broken else 0
        d.line([(px, 770), (px + tilt, 730 + (8 if broken else 0))], fill=ic(mix(bshade, (6, 5, 14), 0.5)), width=3)
        if pre_: d.ellipse([px - 5, 727, px + 5, 735], fill=(255, 214, 140))
    if pre_:
        for i in range(NCARS):
            if hr(i, 12) > cars: continue
            dirn = 1 if i % 2 == 0 else -1
            v = dirn * (46 + 30 * hr(i, 1))
            x_ = (hr(i, 3) * 2000 + v * F) % 2000 - 40
            y_ = 775 if i % 2 == 0 else 793; sg = dirn
            col = ic(mix(mix(CARCOL[i % 6], (14, 10, 30), 0.45), haze, 0.1))
            d.rounded_rectangle([x_ - 14, y_ - 9, x_ + 14, y_ + 1], radius=3, fill=col)
            d.rounded_rectangle([x_ - 8, y_ - 14, x_ + 8, y_ - 8], radius=3, fill=col)
            d.ellipse([min(x_ + sg * 12, x_ + sg * 16), y_ - 6, max(x_ + sg * 12, x_ + sg * 16), y_ - 2], fill=(255, 230, 160))
            d.ellipse([min(x_ - sg * 16, x_ - sg * 12), y_ - 6, max(x_ - sg * 16, x_ - sg * 12), y_ - 2], fill=(220, 70, 70))
    for bi, b in enumerate(buildings):
        cx = b['x'] + b['w'] / 2
        c = 0.0 if R < 0 else sm((R - abs(cx - IMP_X) * 1.05) / 200.0)
        top_y = GROUND - b['h'] * (1 - 0.86 * c)
        if pre_ and b['h'] > 120 and math.sin(F * 3 + bi) > 0.15:
            d.ellipse([cx - 3, top_y - 9, cx + 3, top_y - 3], fill=CORAL)
        if fire > 0.12 and c > 0.5:
            fh = (10 + 22 * fire) * (0.55 + 0.45 * math.sin(F * 14 + bi * 2.1))
            d.polygon([(cx - 7, top_y + 2), (cx, top_y - fh), (cx + 7, top_y + 2)], fill=(255, 120, 40))
            d.polygon([(cx - 4, top_y + 2), (cx, top_y - fh * 0.6), (cx + 4, top_y + 2)], fill=(255, 220, 120))

def detail_deer(d, F, r, F0):
    if r < 29.5: return
    xs = [p[0] for p in NEAR[2:-2]]; ys = [p[1] for p in NEAR[2:-2]]
    for i in range(3):
        amt = sm((r - 29.5 - i * 0.25) / 0.8)
        if amt <= 0.02: continue
        x0 = 1380 + 210 * i - 24 * (F - F0)
        fy = float(np.interp(x0, xs, ys)) - 2
        sc = 2.1 - 0.15 * i
        col = ic(mix((150, 176, 170), (40, 52, 70), 0.25))
        d.ellipse([x0 - 22 * sc, fy - 34 * sc, x0 + 22 * sc, fy - 14 * sc], fill=col)
        for (lx, ph) in ((-14, 0), (-8, 2), (9, 1), (15, 3)):
            sw2 = math.sin(F * 4.0 + ph + i)
            d.line([(x0 + lx * sc, fy - 18 * sc), (x0 + (lx + 5 * sw2) * sc, fy)], fill=col, width=3)
        d.polygon([(x0 - 14 * sc, fy - 32 * sc), (x0 - 26 * sc, fy - 46 * sc), (x0 - 20 * sc, fy - 24 * sc)], fill=col)
        d.ellipse([x0 - 42 * sc, fy - 52 * sc, x0 - 22 * sc, fy - 42 * sc], fill=col)
        d.polygon([(x0 - 30 * sc, fy - 50 * sc), (x0 - 26 * sc, fy - 58 * sc), (x0 - 24 * sc, fy - 49 * sc)], fill=col)
        d.polygon([(x0 + 20 * sc, fy - 30 * sc), (x0 + 28 * sc, fy - 34 * sc), (x0 + 22 * sc, fy - 24 * sc)], fill=col)
        if i == 0:
            for sgn in (-1, 1):
                d.line([(x0 - 34 * sc, fy - 52 * sc), (x0 - (34 + 8 * sgn) * sc, fy - 68 * sc)], fill=col, width=3)
                d.line([(x0 - (34 + 5 * sgn) * sc, fy - 62 * sc), (x0 - (34 + 11 * sgn) * sc, fy - 64 * sc)], fill=col, width=2)

def detail_fx(d, F, r, tt, ta, dust, fire, birds_on):
    pre_ = r < IMPACT_N
    on = sm((r - 9.0) / 1.5) * (1 - sm((r - 17.8) / 0.8)) if pre_ else 0
    if on > 0.01:   # searchlights kept below the HUD corner
        for (px, py, a0, ph) in ((760, GROUND - 130, 0.05, 0.0), (1560, GROUND - 120, 0.10, 1.3)):
            ang = a0 + 0.22 * math.sin(F * 0.7 + ph)
            for wdt, al in ((0.045, 22), (0.02, 34)):
                L = 1300
                p1 = (px + L * math.sin(ang - wdt), py - L * math.cos(ang - wdt))
                p2 = (px + L * math.sin(ang + wdt), py - L * math.cos(ang + wdt))
                d.polygon([(px, py), p1, p2], fill=(255, 240, 200, int(al * on)))
    if pre_ and r > 9.4:
        for i in range(30):
            xt = 1240 + hr(i, 0) * 600; yb = 812 + hr(i, 1) * 34
            t_in = 9.6 + hr(i, 2) * 3.4
            prog = sm((r - t_in) / 1.8)
            if prog <= 0.01: continue
            x_ = xt + (1 - prog) * 420
            run = 0.0
            if r > 16.2:
                run = max(0.0, r - 16.2 - hr(i, 9) * 0.3)
                x_ -= run * 300 * (0.7 + 0.6 * hr(i, 3))   # they run toward the hills, away from the rock
            if x_ < -30: continue
            sc = 0.85 + (yb - 812) / 34 * 0.6
            moving = prog < 0.98 or run > 0
            col = (150, 158, 204, 255)
            sw = math.sin(F * (14 if run > 0 else 7) + i) if moving else 0.0
            up = (hr(i, 11) < 0.45) and not moving
            d.line([(x_, yb - 38 * sc), (x_, yb - 18 * sc)], fill=col, width=int(4 * sc) + 1)
            d.ellipse([x_ - 6.5 * sc, yb - 52 * sc, x_ + 6.5 * sc, yb - 39 * sc], fill=col)
            d.line([(x_, yb - 18 * sc), (x_ - 6 * sc * sw - 3 * sc, yb)], fill=col, width=int(3 * sc) + 1)
            d.line([(x_, yb - 18 * sc), (x_ + 6 * sc * sw + 3 * sc, yb)], fill=col, width=int(3 * sc) + 1)
            if up:
                for sgn in (-1, 1): d.line([(x_, yb - 34 * sc), (x_ + sgn * 9 * sc, yb - 48 * sc)], fill=col, width=int(3 * sc) + 1)
            else:
                for sgn in (-1, 1): d.line([(x_, yb - 34 * sc), (x_ + sgn * 7 * sc, yb - 22 * sc)], fill=col, width=int(3 * sc) + 1)
    amt = min(1.0, dust * 1.2) * (1.0 if tt < 21 else max(0.0, 1 - (tt - 21) / 2.0))
    if amt > 0.02:
        for i in range(90):
            if hr(i, 4) > amt: continue
            sp = 25 + 40 * hr(i, 1)
            y_ = (hr(i, 2) * H + sp * F) % H
            x_ = hr(i, 0) * W + 30 * math.sin(F * 0.8 + i)
            r_ = 1.5 + 2 * hr(i, 5)
            col = (255, 150, 70, 255) if fire > 0.3 else (160, 150, 160, 255)
            d.ellipse([x_ - r_, y_ - r_, x_ + r_, y_ + r_], fill=col)
    ff = sm((tt - 22.0) / 2.5)
    if ff > 0.02:
        for i in range(40):
            x_ = hr(i, 0) * W + 20 * math.sin(F * 0.7 + i); y_ = 560 + hr(i, 1) * 360 + 14 * math.sin(F * 0.9 + i * 2)
            if x_ < 1250 and y_ < 600: continue
            bl = 0.5 + 0.5 * math.sin(F * 2.1 + i * 3)
            d.ellipse([x_ - 6, y_ - 6, x_ + 6, y_ + 6], fill=(220, 255, 150, int(60 * ff * bl)))
            d.ellipse([x_ - 2, y_ - 2, x_ + 2, y_ + 2], fill=(235, 255, 170, int(255 * ff * bl)))

def town(F, r, cam, hero, birds=None, F0=0.0, cars=1.0, all_lit=False, planes=False):
    """Returns float32 HxWx3 image of the town at story time r, animation time F."""
    tt = dial(r); ta = r - IMPACT_N
    r_a, ax, ay, astart = ast_state(tt)
    pre = tt < IMPACT
    top = kfc(tt, SKY_TOP); bot = kfc(tt, SKY_BOT)
    dust = kf(tt, DUST_D); fire = kf(tt, FIRE); veg = kf(tt, VEG)
    flash = 0.0
    if not pre:
        flash = 1.0 if ta < 0.08 else (max(0.0, 1 - (ta - 0.08) / 0.85)) ** 2
    ramp = np.clip(YR / 0.78, 0, 1) ** 0.85
    sky = (np.array(top, np.float32) * (1 - ramp) + np.array(bot, np.float32) * ramp) * np.ones((1, W, 1), np.float32)
    lf = np.zeros((LH, LW, 3), np.float32)
    def light(cx, cy, rad, col, k):
        d2 = ((GX - cx) ** 2 + (GY - cy) ** 2) / (rad * rad)
        lf[:] += np.exp(-d2 * 1.6)[..., None] * (np.array(col, np.float32) * k)[None, None, :]
    if pre:
        glow = min(1.0, r_a / 70.0) ** 0.8
        light(ax, ay, 40 + r_a * 3.2, (255, 225, 190), 0.30 * glow + 0.06)
        light(ax, ay, 40 + r_a * 7.0, (255, 170, 110), 0.20 * glow + 0.03)
        dx, dy = astart[0] - ax, astart[1] - ay; L = math.hypot(dx, dy) or 1
        dx, dy = (dx / L, dy / L) if L > 1 else (0.75, -0.66)
        for kk in range(1, 9):     # trail always on (picture fix)
            dist = r_a * 0.9 * kk * (1.0 + min(1, tt / 12))
            light(ax + dx * dist, ay + dy * dist, max(12, r_a * (1.4 - kk * 0.12)), (255, 190, 120), 0.16 * (1 - kk / 10) * min(1, r_a / 22))
        if tt > 8.5:
            light(960, 740, 1500, (255, 120, 70), 0.18 * sm((tt - 8.5) / 3.5))
        for li in range(18):
            light(40 + li * 110, 735, 62, (255, 190, 100), 0.10 * (1 - dust))
    if fire > 0:
        fl = 0.92 + 0.08 * math.sin(F * 31) * math.sin(F * 17.3)
        light(IMP_X, 735, 620, (255, 120, 50), 0.95 * fire * fl)
        light(960, 760, 1500, (255, 90, 50), 0.35 * fire)
    if not pre:
        R = ta * 1250.0
        if R < 2300:
            dd = np.sqrt((GX - IMP_X) ** 2 + ((GY - 735) / 0.30) ** 2)
            band = np.exp(-((dd - R) / (18 + 0.025 * R)) ** 2) * (1 - R / 2300.0) * 1.1
            lf[:] += band[..., None] * np.array((255, 205, 130), np.float32)[None, None, :]
    sky2 = cv2.resize(np.clip(sky, 0, 255).astype(np.uint8), (W * SSF, H * SSF), interpolation=cv2.INTER_LINEAR)
    skyimg = Image.fromarray(sky2); d = SS(skyimg)
    sa = (1 - dust) * (1 - min(1, fire * 1.3)) * ((1 - min(1, r_a / 120.0) * 0.8) if pre else 1)
    for (sx, sy, sr) in stars:
        tw = 0.55 + 0.45 * math.sin(F * (1.5 + sr * 2) + sr * 40)
        v = sa * tw * (0.4 + 0.6 * sr)
        if v > 0.04:
            c = ic(mix(top, OFF, min(1, v))); rr = 1 + (sr > 0.85)
            d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=c)
    if pre:
        rr_ = r_a; vx, vy = IMP_X - ax, GROUND - ay; vl = math.hypot(vx, vy) or 1
        heat = sm((tt - 6.0) / 5.0)
        pts = rock_poly(ax, ay, rr_ * 1.06, F * 0.15)
        d.polygon(pts, fill=ic(mix((255, 170, 100), CORAL, heat)))       # heat rim on the leading edge
        draw_rock(d, ax - vx / vl * rr_ * 0.06, ay - vy / vl * rr_ * 0.06, rr_, F * 0.15, lit=(-vx / vl * 0.5 - 0.3, -vy / vl * 0.5 - 0.3), glow=False, base=ic(mix((96, 82, 104), (150, 90, 80), heat * 0.5)))
    if planes:
        for pi_ in range(5):
            px_ = (1900 - 70 * (F - S[16]) * (0.8 + 0.4 * hr(pi_, 120)) - 330 * pi_) % 2400 - 200
            py_ = 330 + 70 * hr(pi_, 121)
            if px_ < 700: continue
            d.line([(px_ - 34, py_), (px_ + 34, py_)], fill=ic(mix(top, (14, 10, 30), 0.6)), width=6)
            d.polygon([(px_ - 6, py_), (px_ + 14, py_ - 22), (px_ + 20, py_ - 22), (px_ + 10, py_)], fill=ic(mix(top, (14, 10, 30), 0.6)))
            d.polygon([(px_ + 24, py_), (px_ + 32, py_ - 12), (px_ + 36, py_ - 12), (px_ + 34, py_)], fill=ic(mix(top, (14, 10, 30), 0.6)))
            bl_ = 1.0 if (F * 1.5 + pi_ * 0.3) % 1.0 < 0.2 else 0.25
            d.ellipse([px_ - 3, py_ - 3, px_ + 3, py_ + 3], fill=ic(mix(top, (255, 90, 80), bl_)))
            d.ellipse([px_ + 14, py_ - 2, px_ + 18, py_ + 2], fill=ic(mix(top, OFF, bl_)))
    if birds is not None:     # birds cross high on the right, never over the HUD
        u = F - birds
        bcol = ic(mix(top, (10, 8, 22), 0.7))
        for bi in range(9):
            bx = 2050 - 120 * u + bi * 26 + 40 * hr(bi, 5)
            by = 300 + 60 * hr(bi, 6) + 14 * math.sin(F * 1.1 + bi)
            if bx < 1180 or bx > W + 30: continue
            fl_ = 0.5 + 0.5 * math.sin(F * 9 + bi * 1.7)
            d.line([(bx - 10, by - 7 * fl_), (bx, by), (bx + 10, by - 7 * fl_)], fill=bcol, width=2)
    haze = mix(bot, top, 0.15)
    far_c = mix(mix(haze, (34, 26, 66), 0.55), (46, 84, 78), veg * 0.55); mid_c = mix(mix(haze, (24, 18, 46), 0.74), (38, 72, 62), veg * 0.6)
    d.polygon(FAR, fill=ic(far_c)); d.polygon(MID, fill=ic(mid_c))
    ground_c = mix(mix(haze, (24, 17, 44), 0.8), (40, 70, 56), veg * 0.5)
    d.rectangle([0, GROUND, W, H], fill=ic(ground_c))
    if veg > 0.05:
        for (tx, tr_, tr2) in trees:
            yb = 735 + 14 * tr_; rad = (10 + 22 * tr2) * veg
            d.ellipse([tx - rad, yb - rad * 1.6, tx + rad, yb + rad * 0.4], fill=ic(mix((40, 84, 64), (92, 170, 120), tr2 * 0.6)))
    R = max(0.0, ta) * 1250.0 if not pre else -1
    lit_base = 0.95 if all_lit else kf(tt, [(0, 0.5), (6.0, 0.5), (7.0, 0.92)])
    bshade = mix(mix((24, 18, 46), (8, 7, 18), dust), haze, 0.18)
    for bi, b in enumerate(buildings):
        cx = b['x'] + b['w'] / 2
        c = 0.0 if R < 0 else sm((R - abs(cx - IMP_X) * 1.05) / 200.0)
        hh = b['h'] * (1 - 0.86 * c); x0, x1 = b['x'], b['x'] + b['w']
        col = ic(mix(mix(bshade, (14, 10, 30), b['tone'] * 0.5), (46, 86, 66), veg * (0.35 + 0.4 * c)))
        top_y = GROUND - hh
        poly = [(x0, GROUND), (x0, top_y)] + [(x0 + (x1 - x0) * k / 6, top_y - c * 16 * b['zig'][k % 10]) for k in range(1, 6)] + [(x1, top_y), (x1, GROUND)]
        d.polygon(poly, fill=col)
        if c < 0.05 and pre:
            cols = max(1, b['w'] // 15); rows = max(1, int(b['h'] // 20))
            for rr2 in range(rows):
                for cc in range(cols):
                    wv = b['wins'][rr2 % 8, cc % 12]
                    if wv < lit_base:
                        wx = x0 + 6 + cc * ((b['w'] - 8) / cols); wy = GROUND - b['h'] + 8 + rr2 * 20
                        flick = 1.0 if wv < lit_base * 0.9 else (0.6 + 0.4 * math.sin(F * 9 + wv * 50))
                        d.rectangle([wx, wy, wx + 6, wy + 9], fill=ic(mix(col, (255, 190, 90), 0.85 * flick)))
        if veg > 0.2 and c > 0.4:
            rad = 9 + 14 * b['tone']
            d.ellipse([cx - rad, top_y - rad * 0.9, cx + rad, top_y + rad * 0.5], fill=ic(mix((40, 84, 64), (98, 176, 126), b['tone'])))
    lean = 0.0
    if not pre:
        lean = 16 * math.exp(-(ta - 0.55) ** 2 * 3.0) * math.exp(-(max(0, ta - 1.4)) * 1.2)
    tcol = ic(mix(mix((18, 13, 36), (8, 7, 18), dust), (60, 110, 84), veg * 0.5))
    ty = GROUND - 345; bx0, bx1 = TOWER_X - 28, TOWER_X + 28; tx0, tx1 = TOWER_X - 5 + lean, TOWER_X + 5 + lean
    d.line([(bx0, GROUND), (tx0, ty)], fill=tcol, width=6); d.line([(bx1, GROUND), (tx1, ty)], fill=tcol, width=6)
    for k in range(9):
        f0, f1 = k / 9, (k + 1) / 9
        ax0 = bx0 + (tx0 - bx0) * f0; ax1 = bx1 + (tx1 - bx1) * f0
        b0 = bx0 + (tx0 - bx0) * f1; b1 = bx1 + (tx1 - bx1) * f1
        y0 = GROUND + (ty - GROUND) * f0; y1 = GROUND + (ty - GROUND) * f1
        d.line([(ax0, y0), (b1, y1)], fill=tcol, width=3); d.line([(ax1, y0), (b0, y1)], fill=tcol, width=3)
        d.line([(ax0, y0), (ax1, y0)], fill=tcol, width=3)
    d.rectangle([tx0 - 12, ty - 8, tx1 + 12, ty + 4], fill=tcol)
    if pre:
        blink = 0.5 + 0.5 * math.sin(F * 2 * math.pi)
        d.ellipse([tx0 - 5, ty - 18, tx1 + 5, ty - 6], fill=ic(mix(tcol, (255, 120, 90), 0.4 + 0.6 * blink)))
    elif veg > 0.7:
        d.ellipse([tx0 - 4, ty - 15, tx1 + 4, ty - 5], fill=ic(mix(tcol, (255, 200, 120), (veg - 0.7) * 2.5)))
    detail_town(d, F, r, tt, ta, veg, dust, fire, haze, bshade, ground_c, cars)
    d.polygon(NEAR, fill=ic(mix(mix(haze, (18, 13, 36), 0.9), (50, 96, 70), veg * 0.65)))
    if veg > 0.05:
        for gx in range(0, 1100, 38):
            gy = np.interp(gx, [p[0] for p in NEAR[2:-2]], [p[1] for p in NEAR[2:-2]])
            h_ = 14 * veg * (0.6 + 0.4 * math.sin(gx))
            d.line([(gx, gy), (gx - 4, gy - h_)], fill=(92, 170, 118), width=3)
    imgf = cv2.resize(np.asarray(skyimg), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    cn = np.roll(NOISE, int(F * 0.8) % 512, axis=1)
    cl = np.clip((cv2.resize(cn, (W, 560), interpolation=cv2.INTER_CUBIC) - 0.52) * 2.4, 0, 1)
    cfade = np.clip(1 - np.abs((np.arange(560) - 260) / 260.0), 0, 1)[:, None]
    ca = (cl * cfade * 0.30 * (1 - dust) * (1 - min(1, fire * 1.5)))[..., None]
    imgf[:560] = imgf[:560] * (1 - ca) + np.array(mix(top, (96, 74, 150), 0.45), np.float32) * ca
    if dust > 0.01:
        sh_x = int((F * 3) % 512)
        dens = np.clip(0.5 * np.roll(NOISE, sh_x, axis=1) + 0.5 * np.roll(NOISE[::-1], -sh_x // 2, axis=1), 0, 1)
        dens = cv2.resize(np.clip((dens - 0.25) * 1.5 + 0.3, 0, 1), (W, H), interpolation=cv2.INTER_CUBIC)
        vert = (0.45 + 0.55 * np.clip((np.arange(H, dtype=np.float32) - 200) / 700.0, 0, 1))[:, None]
        a = np.clip(dens * vert * dust + dust * 0.30, 0, 0.95)
        colx = np.exp(-((np.arange(W, dtype=np.float32) - TOWER_X) / 190.0) ** 2)[None, :]
        rowm = (np.arange(H, dtype=np.float32) < GROUND + 20)[:, None]
        a = (a * (1 - 0.62 * colx * rowm))[..., None]
        imgf = imgf * (1 - a) + np.array(kfc(tt, DUST_COL), np.float32)[None, None, :] * a
    base = Image.fromarray(np.clip(imgf, 0, 255).astype(np.uint8)).convert('RGBA')
    hx, hy, hs = 300, 862, 0.78
    hero2, sd = new2x()
    if hero > 0.01:
        sd.ellipse([hx - 62, hy - 9, hx + 62, hy + 11], fill=(0, 0, 0, int(120 * min(1, hero * 2.5))))
        sec = sm((tt - 4.6) / 1.4) * (1 if pre else max(0, 1 - ta * 1.2))
        if sec > 0: sd.ellipse([hx - 150, hy - 8, hx - 20, hy + 12], fill=(0, 0, 0, int(95 * sec * hero)))
    detail_fx(sd, F, r, tt, ta, dust, fire, birds)
    detail_deer(sd, F, r, F0)
    if hero > 0.01:
        hl, hd = new2x()
        if pre: lx, ly = ax - hx, ay - (hy - 180)
        elif tt < 21.2: lx, ly = 1.0, 0.1
        else: lx, ly = TOWER_X - hx, 520 - (hy - 180)
        ln = math.hypot(lx, ly) or 1
        sq = 1.0; wide = 0.0
        if not pre:
            wide = max(0.0, 1 - ta / 1.2); sq = 1 - 0.07 * math.exp(-ta * 5) * (math.sin(ta * 22) * 0.5 + 0.5)
        elif tt > 11.0: wide = sm((tt - 11.0) / 1.4)
        mood = 'curious' if tt < 1.2 else ('calm' if tt < 4.6 else 'worried')
        draw_hero(hd, hx, hy, hs, (lx / ln, ly / ln), sq, wide, mood)
        if hero < 0.999:
            al = np.asarray(hl.getchannel('A')).astype(np.float32) * hero
            hl.putalpha(Image.fromarray(al.astype(np.uint8)))
        hero2.alpha_composite(hl)
    base.alpha_composite(down(hero2))
    img = np.asarray(base.convert('RGB')).astype(np.float32)
    img = img + cv2.resize(lf, (W, H), interpolation=cv2.INTER_LINEAR)
    if flash > 0: img = img * (1 - flash) + np.array([255, 244, 225], np.float32) * flash
    img = vignette(img)
    zc, cxc, cyc = cam
    cxc = min(max(cxc, W / (2 * zc)), W - W / (2 * zc)); cyc = min(max(cyc, H / (2 * zc)), H - H / (2 * zc))
    if abs(zc - 1.0) > 1e-3:
        Mc = np.float32([[zc, 0, W / 2 - zc * cxc], [0, zc, H / 2 - zc * cyc]])
        img = cv2.warpAffine(img, Mc, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    img = img * HUDSHADE[..., None]
    if flash > 0.02: img = img * (1 - 0.45 * flash * ((1 - HUDSHADE) / 0.62))[..., None]
    if not pre:
        amp = 24 * math.exp(-ta * 2.6)
        if amp > 0.5:
            M = np.float32([[1, 0, amp * math.sin(ta * 58)], [0, 1, amp * 0.6 * math.cos(ta * 47)]])
            img = cv2.warpAffine(np.clip(img, 0, 255), M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    return np.clip(img, 0, 255), (zc, cxc, cyc)

# =====================================================================
# CUTAWAY SCENES (each returns RGBA PIL image, full HUD-free picture + own labels)
# =====================================================================
def space_canvas(F, top=BG0, bot=BG1, star_k=1.0):
    bg = gradient_bg(top, bot)
    img = Image.fromarray(bg.astype(np.uint8)).convert('RGBA').resize((W * SSF, H * SSF), Image.BILINEAR)
    d = SS(img); stars_on(d, F, star_k); return img, d
def finish(img2x, extra=None):
    img = down(img2x)
    arr = vignette(np.asarray(img.convert('RGB')).astype(np.float32))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')

SCOPE_DOTS = [(hr(i, 40), hr(i, 41), hr(i, 42)) for i in range(150)]
def scene_scope(F):
    img, d = space_canvas(F, (14, 10, 30), (22, 16, 44), 0.0)
    cx, cy, R = 1180, 540, 430
    d.ellipse([cx - R - 26, cy - R - 26, cx + R + 26, cy + R + 26], fill=(10, 7, 22))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(30, 24, 62), outline=LAV + (255,), width=4)
    for k in (-2, -1, 0, 1, 2):
        d.line([(cx + k * R / 3, cy - math.sqrt(max(0, R * R - (k * R / 3) ** 2))), (cx + k * R / 3, cy + math.sqrt(max(0, R * R - (k * R / 3) ** 2)))], fill=(70, 62, 130), width=1)
        d.line([(cx - math.sqrt(max(0, R * R - (k * R / 3) ** 2)), cy + k * R / 3), (cx + math.sqrt(max(0, R * R - (k * R / 3) ** 2)), cy + k * R / 3)], fill=(70, 62, 130), width=1)
    for i, (sx, sy, s) in enumerate(SPACE_STARS[:120]):
        px, py = cx + (sx / W - 0.5) * 2 * R, cy + (sy / H - 0.5) * 2 * R
        if (px - cx) ** 2 + (py - cy) ** 2 < (R - 6) ** 2:
            rr = 0.8 + s; d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=ic(mix((30, 24, 62), OFF, 0.3 + 0.5 * s)))
    lay, ld = new2x()
    # L06: our rock is MADE UP
    rk = sm((F - S[6] - 0.6) / 0.4) * (1 - sm((F - S[7] - 0.2) / 0.5))
    if rk > 0.01:
        draw_rock(ld, cx, cy, 70 * (0.6 + 0.4 * rk), F * 0.2)
    # L07: known big rocks get found and ticked
    shown = sm((F - S[7] - 0.3) / 3.5)
    n = int(len(SCOPE_DOTS) * shown)
    for i, (u, v, s) in enumerate(SCOPE_DOTS[:n]):
        ang, rad = u * 2 * math.pi, math.sqrt(v) * (R - 40)
        px, py = cx + rad * math.cos(ang + F * 0.02), cy + rad * math.sin(ang + F * 0.02)
        if i % 20 == 19: continue   # the ~5% still unfound
        ld.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(200, 196, 255, 255))
        check(ld, px + 9, py - 6, 5, (124, 230, 160, 255))
    # L08: a comet appears from the edge
    cm = (F - w(8, 0.8))
    if cm > 0:
        p = sm(cm / 2.6)
        hx, hy = cx + R * 0.95 - p * R * 1.0, cy - R * 0.55 + p * R * 0.45
        for k in range(30):
            q = k / 30
            ld.ellipse([hx + q * 260 - 10 * (1 - q), hy - q * 110 - 10 * (1 - q), hx + q * 260 + 10 * (1 - q), hy - q * 110 + 10 * (1 - q)], fill=(190, 230, 255, int(130 * (1 - q))))
        ld.ellipse([hx - 9, hy - 9, hx + 9, hy + 9], fill=(240, 250, 255, 255))
    img.alpha_composite(lay)
    out = finish(img)
    dd = ImageDraw.Draw(out)
    label(dd, 96, 92, 'SKY SURVEY', 30, LAV, 1, 7)
    a7 = sm((F - S[7] - 0.6) / 0.5)
    label(dd, 96, 150, f'{int(round(95 * shown))}%', 120, AMB, a7, 2, 'Poppins-Light.ttf')
    label(dd, 96, 300, 'OF ROCKS OVER 1 KM FOUND', 30, OFF, a7, 4)
    label(dd, 96, 350, 'NONE ON COURSE FOR 100 YEARS', 30, OFF, sm((F - w(7, 4.6)) / 0.5), 4)
    a8 = sm((F - w(8, 1.2)) / 0.5)
    label(dd, 96, 470, 'A COMET FROM FAR OUT:', 30, (190, 230, 255), a8, 4)
    label(dd, 96, 520, 'SEEN ONLY MONTHS AHEAD', 30, (190, 230, 255), a8, 4)
    if rk > 0.05:
        stamp(out, 'MADE UP', cx, cy + 130, 54, AMB, -8, rk, max(0, 1 - (F - S[6] - 1.4) / 0.25) if F > S[6] + 1.4 else 0)
    return out

def spacecraft(d, x, y, s, a=255):
    d.rectangle([x - 12 * s, y - 9 * s, x + 12 * s, y + 9 * s], fill=(210, 205, 230, a), outline=OUTLINE + (a,), width=2)
    for sg in (-1, 1):
        d.rectangle([x - 6 * s, y + min(sg * 12, sg * 48) * s, x + 6 * s, y + max(sg * 12, sg * 48) * s], fill=(90, 110, 190, a), outline=OUTLINE + (a,), width=2)
def scene_dart(F):
    img, d = space_canvas(F)
    lay, ld = new2x()
    hitT = w(11, 6.80)
    if F < S[13] - 0.2:
        cx, cy = 820, 560
        draw_rock(ld, cx, cy, 120, 0.3 + F * 0.03, seed=3, glow=False)
        a0, b0 = 330, 130
        shift = sm((F - hitT - 0.4) / 2.5)
        ld.ellipse([cx - a0, cy - b0, cx + a0, cy + b0], outline=(120, 112, 190, 255), width=2)
        if shift > 0:
            a1, b1 = a0 - 26 * shift, b0 - 10 * shift
            for k in range(0, 360, 8):
                ld.arc([cx - a1, cy - b1, cx + a1, cy + b1], k, k + 4, fill=AMB + (255,), width=3)
        ang = math.radians(-20) + (F - S[10]) * 0.35
        mx, my = cx + a0 * math.cos(ang), cy + b0 * math.sin(ang)
        if F >= hitT: mx, my = cx + (a0 - 26 * shift) * math.cos(ang), cy + (b0 - 10 * shift) * math.sin(ang)
        draw_rock(ld, mx, my, 20, F * 0.4, seed=5, glow=False, base=(120, 106, 124))
        if F < hitT:
            p = sm((F - w(11, 2.0)) / max(0.1, hitT - w(11, 2.0)))
            x0, y0 = 1880, 120
            sx, sy = x0 + (mx - x0) * p, y0 + (my - y0) * p
            spacecraft(ld, sx, sy, 1.0)
            for k in range(1, 12): ld.ellipse([sx + k * 14 - 2, sy - k * 5 - 2, sx + k * 14 + 2, sy - k * 5 + 2], fill=(255, 240, 200, int(160 * (1 - k / 12))))
        else:
            fl = max(0.0, 1 - (F - hitT) / 0.6)
            if fl > 0:
                rr = 20 + 140 * (1 - fl)
                ld.ellipse([mx - rr, my - rr, mx + rr, my + rr], fill=(255, 244, 225, int(255 * fl)))
            for k in range(26):      # ejecta
                q = (F - hitT) * (60 + 80 * hr(k, 3)); ang2 = hr(k, 4) * 6.28
                ex, ey = mx + q * math.cos(ang2), my + q * math.sin(ang2)
                if q < 260: ld.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=(220, 200, 190, int(255 * (1 - q / 260))))
    else:
        # L13-L14: size comparison and speed
        cx, cy = 1180, 560; big = 240 * sm((F - S[13] + 0.2) / 0.6)
        if F > S[14] - 0.1:
            p = sm((F - S[14]) / 1.2)
            for k in range(9):
                yy = cy - 200 + k * 50; L = 260 + 220 * hr(k, 77)
                x0_ = cx + big * 0.6 + 40 * hr(k, 78) + 80 * ((F * 3 + hr(k, 79)) % 1.0)
                ld.line([(x0_, yy), (x0_ + L * p, yy)], fill=(255, 190, 120, int(150 * p)), width=5)
        draw_rock(ld, cx, cy, max(4, big), 0.2 + F * 0.03, seed=7)
        dx = 520; ld.ellipse([dx - 4, cy - 4, dx + 4, cy + 4], fill=(220, 210, 230, 255))
        ld.ellipse([dx - 18, cy - 18, dx + 18, cy + 18], outline=LAV + (255,), width=2)
    img.alpha_composite(lay)
    out = finish(img); dd = ImageDraw.Draw(out)
    if F < S[13] - 0.2:
        label(dd, 96, 92, 'NASA DART  /  2022', 30, LAV, 1, 7)
        label(dd, 96, 150, '570 KG', 64, AMB, sm((F - w(11, 4.6)) / 0.4), 3, 'Poppins-Light.ttf')
        label(dd, 96, 240, '22,000 KM/H', 64, AMB, sm((F - w(11, 8.6)) / 0.4), 3, 'Poppins-Light.ttf')
        a12 = sm((F - S[12] - 0.2) / 0.5)
        label(dd, 96, 380, 'ORBIT CHANGED BY', 30, OFF, a12, 4)
        label(dd, 96, 420, '~33 MINUTES', 64, AMB, a12, 3, 'Poppins-Light.ttf')
        label(dd, W - 96, 1000, 'Diagram, not to scale', 24, LAV, 0.8, 2, 'Poppins-LightItalic.ttf', anchor='r')
    else:
        label(dd, 520, 600, '160 M', 30, OFF, 1, 4, anchor='c')
        label(dd, 520, 640, 'THE ROCK WE HIT', 22, LAV, 1, 3, anchor='c')
        a = sm((F - w(13, 5.0)) / 0.5)
        label(dd, 1180, 840, '10 KM  /  ABOUT 60x WIDER', 30, AMB, a, 4, anchor='c')
        label(dd, 96, 92, 'SAME SCALE', 30, LAV, 1, 7)
        if F > S[14] - 0.1: label(dd, 96, 150, '20 KM EVERY SECOND', 44, AMB, sm((F - S[14]) / 0.4), 4)
    return out

CHELY_B = [(int(80 + i * 118), int(80 + 140 * hr(i, 50)), int(70 + 40 * hr(i, 51))) for i in range(16)]
def scene_chely(F):
    tl = F - S[17]
    bg = gradient_bg((34, 40, 78), (160, 156, 192))
    img = Image.fromarray(bg.astype(np.uint8)).convert('RGBA').resize((W * SSF, H * SSF), Image.BILINEAR)
    d = SS(img)
    lay, ld = new2x()
    boom = 3.2
    # meteor streak
    p = min(1.0, max(0.0, (tl + 0.8) / (boom + 0.8)))
    x0, y0, x1, y1 = 1880, 60, 760, 420
    hx, hy = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    trail_a = 1.0 if tl < boom else max(0.35, 1 - (tl - boom) / 6.0)
    for k in range(140):
        q = k / 140
        tx, ty = hx + (x0 - hx) * q, hy + (y0 - hy) * q
        rw = 6 + 26 * q
        ld.ellipse([tx - rw, ty - rw, tx + rw, ty + rw], fill=(236, 232, 240, int(70 * trail_a * (1 - q * 0.6))))
    if tl < boom:
        ld.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=(255, 250, 235, 255))
    fl = 0.0 if tl < boom else max(0.0, 1 - (tl - boom) / 1.4)
    if fl > 0:
        rr = 60 + 500 * (1 - fl)
        ld.ellipse([hx - rr, hy - rr, hx + rr, hy + rr], fill=(255, 248, 230, int(200 * fl)))
    img.alpha_composite(lay)
    d = SS(img)
    # snowy city
    d.rectangle([0, 820, W, H], fill=(214, 216, 236))
    for (bx, bh, bw) in CHELY_B:
        d.rectangle([bx, 820 - bh, bx + bw, 820], fill=(86, 92, 130))
        for rr2 in range(int(bh // 26)):
            for cc in range(int(bw // 22)):
                wx, wy = bx + 8 + cc * 22, 820 - bh + 10 + rr2 * 26
                broken = tl > boom + 1.6 + hr(rr2 * 10 + cc, bx) * 1.2
                col = (232, 236, 250) if not broken else (40, 44, 70)
                d.rectangle([wx, wy, wx + 11, wy + 14], fill=col)
    # glass shards falling after the shockwave reaches the ground
    if tl > boom + 1.6:
        for i in range(140):
            t0 = boom + 1.6 + hr(i, 61) * 1.6
            u = tl - t0
            if u < 0: continue
            sx = 80 + hr(i, 62) * 1800; sy = 600 + hr(i, 63) * 160 + 300 * u * u
            if sy > 860: continue
            a_ = int(255 * (0.6 + 0.4 * math.sin(F * 20 + i)))
            d.polygon([(sx, sy), (sx + 6, sy + 3), (sx + 2, sy + 9)], fill=(240, 248, 255, a_))
    out = finish(img); dd = ImageDraw.Draw(out)
    arr = np.asarray(out).copy()
    if fl > 0.0:
        arr[..., :3] = np.clip(arr[..., :3].astype(np.float32) + 60 * fl, 0, 255).astype(np.uint8)
        out = Image.fromarray(arr); dd = ImageDraw.Draw(out)
    label(dd, 96, 92, 'FLASHBACK  /  2013', 30, OFF, 1, 7)
    label(dd, 96, 140, 'CHELYABINSK, RUSSIA', 30, OFF, 1, 5)
    label(dd, 96, 188, 'A ROCK ABOUT 20 M WIDE', 30, OFF, sm((tl - 1.0) / 0.5), 4)
    a18 = sm((F - w(18, 1.6)) / 0.5)
    label(dd, 96, 268, '~30 HIROSHIMA BOMBS', 44, AMB, a18, 4, stroke=2)
    label(dd, 96, 330, '~1,500 PEOPLE HURT', 44, AMB, sm((F - w(18, 4.2)) / 0.5), 4, stroke=2)
    label(dd, 96, 392, 'MOSTLY BY BROKEN GLASS', 30, OFF, sm((F - w(18, 6.9)) / 0.5), 4, stroke=2)
    if F > S[19] - 0.3:   # size comparison overlay
        a = sm((F - S[19] + 0.3) / 0.4)
        o = Image.new('RGBA', (W, H), (16, 12, 34, int(225 * a)))
        out.alpha_composite(o)
        l2, l2d = new2x()
        draw_rock(l2d, 1180, 540, 250 * sm((F - S[19]) / 0.5) + 2, F * 0.03, seed=9)
        l2d.ellipse([518, 538, 522, 542], fill=OFF + (255,)); l2d.ellipse([500, 520, 540, 560], outline=LAV + (255,), width=2)
        al = np.asarray(l2.getchannel('A')).astype(np.float32) * a; l2.putalpha(Image.fromarray(al.astype(np.uint8)))
        out.alpha_composite(down(l2)); dd = ImageDraw.Draw(out)
        label(dd, 520, 590, 'CHELYABINSK: 20 M', 26, OFF, a, 3, anchor='c')
        label(dd, 1180, 830, 'OURS: 10 KM  /  500x WIDER', 30, AMB, sm((F - w(19, 1.2)) / 0.4), 4, anchor='c')
    return out

STRATA = [(0.0, (90, 70, 110)), (0.18, (110, 84, 120)), (0.36, (80, 64, 104)), (0.55, (66, 52, 92)), (0.75, (52, 40, 80))]
def scene_crater(F):
    life = F > S[39]
    img, d = space_canvas(F, (40, 30, 70) if life else (30, 18, 30), (70, 56, 110) if life else (90, 40, 40), 0.3)
    base_y = 520
    # time inside the cutaway (impact mode)
    u = F - S[25]
    flow = sm(u / 2.5)
    peak = 0.0 if life else kf(F - S[26], [(0, 0), (1.6, 0.0), (3.6, 1.0), (5.6, 1.0), (7.0, 0.25)])
    for li, (fy, col) in enumerate(STRATA):
        pts = [(0, H)]
        for xx in range(0, W + 40, 40):
            dx = (xx - 960) / 620.0
            bowl = max(0.0, 1 - dx * dx) * 230
            wave = 0 if life else 18 * flow * math.sin(xx * 0.018 - F * 6 + li) * math.exp(-abs(dx) * 0.8) * (1 - sm((F - S[26]) / 2))
            pk = peak * 300 * math.exp(-(dx / 0.14) ** 2)
            yy = base_y + fy * 520 + bowl * (1 - fy * 0.6) - pk * (1 - fy * 0.7) + wave
            pts.append((xx, yy))
        pts.append((W + 40, H))
        cc = mix(col, (40, 84, 70), 0.35) if life else col
        d.polygon(pts, fill=ic(cc))
    if life:
        # water fills the bowl; tiny sea life glows
        wy = base_y + 70
        gnd = lambda xx: base_y + max(0.0, 1 - ((xx - 960) / 620.0) ** 2) * 230 + 4
        xs_ = [xx for xx in range(340, 1600, 10) if gnd(xx) > wy]
        pts = [(xx, wy) for xx in xs_] + [(xx, gnd(xx)) for xx in reversed(xs_)]
        d.polygon(pts, fill=(60, 110, 160, 220))
        for i in range(70):
            px = 520 + hr(i, 70) * 880; py = wy + 20 + hr(i, 71) * 150 * max(0.0, 1 - ((px - 960) / 620.0) ** 2)
            bl = 0.5 + 0.5 * math.sin(F * 2 + i)
            if py > wy + 6:
                d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(150, 255, 210, int(200 * bl * sm((F - S[41] - 0.5) / 1.0))))
    else:
        # seismic rings
        for k in range(3):
            q = ((u * 0.7 + k / 3) % 1.0)
            if u > 3.5 and u < 8:
                rr = 80 + q * 900
                d.ellipse([960 - rr, base_y + 40 - rr * 0.3, 960 + rr, base_y + 40 + rr * 0.3], outline=(255, 200, 140, int(120 * (1 - q))), width=3)
        if peak > 0.05:
            ev = base_y + 230 - 300 * peak - 30
            for xx in range(780, 1140, 24): d.line([(xx, ev + 30), (xx + 12, ev + 30)], fill=AMB + (220,), width=3)
    out = finish(img); dd = ImageDraw.Draw(out)
    if life:
        label(dd, W - 96, 92, 'INSIDE THE CRATER', 30, LAV, 1, 7, anchor='r')
        label(dd, W - 96, 150, 'FIRST SEA LIFE', 44, (150, 255, 210), sm((F - w(41, 1.4)) / 0.5), 4, anchor='r')
    else:
        label(dd, W - 96, 92, 'CUTAWAY  /  UNDER THE IMPACT', 30, LAV, 1, 7, anchor='r')
        label(dd, W - 96, 150, 'ROCK FLOWS LIKE WATER', 30, OFF, sm((F - w(25, 2.8)) / 0.5) * (1 - sm((F - S[26]) / 0.4)), 4, anchor='r')
        label(dd, W - 96, 200, 'SEISMIC WAVES CIRCLE THE PLANET', 30, OFF, sm((F - w(25, 4.6)) / 0.5) * (1 - sm((F - S[26]) / 0.4)), 4, anchor='r')
        if peak > 0.2: label(dd, 1160, int(520 + 230 - 300 * peak - 30 - 10), 'AS TALL AS EVEREST', 30, AMB, min(1, peak * 1.5), 4)
    return out

LAND = [(hr(i, 80) * 6.28, hr(i, 81) * 1.4 - 0.7, 0.18 + 0.3 * hr(i, 82)) for i in range(16)]
def earth(d, cx, cy, R, F, rot=0.0, dust=0.0, dark=0.0, impact=None, home=False):
    ocean = mix((52, 96, 150), (20, 22, 36), dark); landc = mix((86, 150, 110), (28, 30, 40), dark)
    for k_ in range(10):
        sc_ = 1.10 - k_ * 0.01; al_ = int(14 + 12 * k_)
        d.ellipse([cx - R * sc_, cy - R * sc_, cx + R * sc_, cy + R * sc_], fill=ic(mix(BG0, (120, 170, 255), al_ / 255)) + (255,))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=ic(ocean))
    for li_, (lon, lat, sz) in enumerate(LAND):
        a = lon + rot
        if math.cos(a) < 0.05: continue
        for part in range(4):
            la2 = lat + (hr(li_, 140 + part) - 0.5) * sz * 0.9; lo2 = a + (hr(li_, 150 + part) - 0.5) * sz * 0.9
            if math.cos(lo2) < 0.05: continue
            px = cx + R * math.sin(lo2) * math.cos(la2); py = cy + R * math.sin(la2)
            q = 0.55 + 0.45 * hr(li_, 160 + part)
            rx = R * sz * q * math.cos(lo2) * 0.5; ry = R * sz * q * 0.36
            d.ellipse([px - rx, py - ry, px + rx, py + ry], fill=ic(landc))
    for ci_ in range(18):
        a = hr(ci_, 170) * 6.28 + rot * 1.3; la = (hr(ci_, 171) - 0.5) * 2.4
        if math.cos(a) < 0.1: continue
        px = cx + R * math.sin(a) * math.cos(la); py = cy + R * math.sin(la)
        rx = R * (0.10 + 0.12 * hr(ci_, 172)) * math.cos(a); ry = R * 0.03
        d.ellipse([px - rx, py - ry, px + rx, py + ry], fill=ic(mix(ocean, (240, 244, 255), 0.45)) + (255,))
    if home:
        d.ellipse([cx - R * 0.12, cy - R * 1.0 - R * 0.004, cx + R * 0.12, cy - R * 1.0 + R * 0.05], fill=ic(landc))
    if dust > 0:
        n = 140
        for k in range(int(n * dust)):
            ang = math.pi + (k / n) * 2 * math.pi
            if math.sin(ang) < -0.15: continue          # back half hidden behind the planet
            px = cx + R * 0.96 * math.cos(ang); py = cy - R * 0.28 + R * 0.30 * math.sin(ang) + R * 0.06 * math.sin(k * 0.9)
            rr = R * (0.10 + 0.06 * hr(k, 88))
            d.ellipse([px - rr * 1.4, py - rr * 0.7, px + rr * 1.4, py + rr * 0.7], fill=ic(mix(ocean, (176, 150, 132), 0.55)) + (255,))
    if impact is not None:
        ix, iy, k = impact
        d.ellipse([ix - 18 * k, iy - 18 * k, ix + 18 * k, iy + 18 * k], fill=(255, 150, 80, int(220 * k)))
    # night-side shade (sphere read)
    if R < 900: d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=OUTLINE + (255,), width=3)

def scene_globe(F):
    img, d = space_canvas(F)
    lay, ld = new2x()
    p = sm((F - S[28] - 0.6) / 3.0)
    earth(ld, 1060, 640, 320, F, rot=0.4 + F * 0.02, dust=p, impact=(1060 - 110, 560, 1.0))
    img.alpha_composite(lay)
    out = finish(img); dd = ImageDraw.Draw(out)
    label(dd, 1540, 520, 'DUST CIRCLES', 30, OFF, sm((F - S[28] - 1.4) / 0.5), 4)
    label(dd, 1540, 565, 'THE WHOLE EARTH', 30, OFF, sm((F - S[28] - 1.4) / 0.5), 4)
    return out

def leaf(d, cx, cy, s, col, vein):
    pts = [(cx + s * math.sin(a) * (1 - abs(math.cos(a)) * 0.2) * 0.62, cy - s * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 40)]
    d.polygon(pts, fill=col); d.line([(cx, cy + s * 1.2), (cx, cy - s * 0.9)], fill=vein, width=5)
    for k in range(-3, 4):
        if k == 0: continue
        yy = cy + k * s * 0.22
        d.line([(cx, yy), (cx + (1 if k > 0 else -1) * s * 0.42, yy - s * 0.25)], fill=vein, width=3)
def scene_plant(F):
    second = F > S[34] - 0.4
    img, d = space_canvas(F, (24, 18, 40), (40, 34, 60), 0.0)
    lay, ld = new2x()
    if not second:
        p = sm((F - S[32] - 0.2) / 1.6)
        col = mix((92, 176, 120), (78, 70, 70), p)
        leaf(ld, 1000, 640, 240, ic(col) + (255,), ic(mix((60, 120, 84), (50, 44, 48), p)) + (255,))
        sx, sy = 420, 640
        sunk = 1 - 0.85 * p
        ld.ellipse([sx - 80, sy - 80, sx + 80, sy + 80], fill=ic(mix((40, 34, 60), YEL, sunk)) + (255,))
        for k in range(12):
            a = k * math.pi / 6
            ld.line([(sx + 100 * math.cos(a), sy + 100 * math.sin(a)), (sx + 140 * math.cos(a), sy + 140 * math.sin(a))], fill=ic(mix((40, 34, 60), YEL, sunk)) + (255,), width=8)
        for i in range(26):
            cx_ = 240 + hr(i, 90) * 380 + 30 * math.sin(F * 0.6 + i); cy_ = 560 + hr(i, 91) * 170
            rr = 50 + 40 * hr(i, 92)
            ld.ellipse([cx_ - rr, cy_ - rr * 0.6, cx_ + rr, cy_ + rr * 0.6], fill=(58, 50, 60, int(200 * p)))
    else:
        leaf(ld, 1500, 640, 170, (78, 70, 70, 255), (50, 44, 48, 255))
    img.alpha_composite(lay)
    out = finish(img); dd = ImageDraw.Draw(out)
    if not second:
        label(dd, W - 96, 380, 'WORLDWIDE', 30, LAV, 1, 7, anchor='r')
        label(dd, W - 96, 430, 'PLANTS STOP', 64, OFF, sm((F - S[32] - 0.1) / 0.3), 3, 'Poppins-Light.ttf', anchor='r')
        label(dd, W - 96, 516, 'MAKING FOOD', 64, OFF, sm((F - S[32] - 0.3) / 0.3), 3, 'Poppins-Light.ttf', anchor='r')
    else:
        label(dd, 96, 92, 'NEWEST MODEL', 30, LAV, 1, 7)
        p = 0.1 + 0.9 * sm((F - S[34] - 0.3) / (w(34, 4.9) - S[34] - 0.3))
        label(dd, 96, 150, f'{int(round(620 * p))} DAYS', 120, AMB, sm((F - S[34] - 0.2) / 0.4), 2, 'Poppins-Light.ttf')
        label(dd, 96, 300, 'WITHOUT PHOTOSYNTHESIS', 30, OFF, sm((F - S[34] - 0.6) / 0.4), 4)
        dd.rectangle([96, 380, 96 + 900, 404], fill=(60, 52, 90, 255))
        dd.rectangle([96, 380, 96 + int(900 * p), 404], fill=AMB + (255,))
        label(dd, 96, 430, 'ALMOST TWO YEARS OF NIGHT', 30, OFF, sm((F - w(34, 6.0)) / 0.4), 4)
    return out

def icon_plant(d, x, y, s, col):
    d.line([(x, y), (x, y - 130 * s)], fill=col, width=int(8 * s))
    for k, sg in ((0.3, -1), (0.55, 1), (0.8, -1)):
        yy = y - 130 * s * k
        pts = [(x + sg * (4 + 44 * u) * s, yy - (math.sin(u * math.pi) * 14 + u * 10) * s) for u in np.linspace(0, 1, 12)]
        pts += [(x + sg * (4 + 44 * u) * s, yy - (-math.sin(u * math.pi) * 10 + u * 10) * s) for u in np.linspace(1, 0, 12)]
        d.polygon(pts, fill=col)
    d.ellipse([x - 16 * s, y - 150 * s, x + 16 * s, y - 118 * s], fill=col)
def icon_deer(d, x, y, s, col):
    d.ellipse([x - 50 * s, y - 90 * s, x + 50 * s, y - 40 * s], fill=col)
    for lx in (-38, -20, 22, 40): d.line([(x + lx * s, y - 50 * s), (x + lx * s, y)], fill=col, width=int(8 * s))
    d.line([(x - 40 * s, y - 80 * s), (x - 62 * s, y - 128 * s)], fill=col, width=int(14 * s))
    d.ellipse([x - 82 * s, y - 146 * s, x - 48 * s, y - 120 * s], fill=col)
    for sg in (-1, 1): d.line([(x - 66 * s, y - 144 * s), (x - (66 + 12 * sg) * s, y - 176 * s)], fill=col, width=int(5 * s))
def icon_wolf(d, x, y, s, col):
    d.ellipse([x - 55 * s, y - 84 * s, x + 50 * s, y - 44 * s], fill=col)                       # body
    for lx in (-40, -22, 24, 40): d.line([(x + lx * s, y - 50 * s), (x + lx * s, y)], fill=col, width=int(8 * s))
    d.polygon([(x - 40 * s, y - 80 * s), (x - 62 * s, y - 104 * s), (x - 50 * s, y - 70 * s)], fill=col)   # neck
    d.ellipse([x - 86 * s, y - 116 * s, x - 50 * s, y - 88 * s], fill=col)                     # head
    d.polygon([(x - 82 * s, y - 108 * s), (x - 104 * s, y - 98 * s), (x - 82 * s, y - 90 * s)], fill=col)  # long snout
    for ex in (-76, -62): d.polygon([(x + (ex - 6) * s, y - 110 * s), (x + ex * s, y - 132 * s), (x + (ex + 6) * s, y - 110 * s)], fill=col)  # two ears
    d.polygon([(x + 46 * s, y - 74 * s), (x + 100 * s, y - 56 * s), (x + 92 * s, y - 44 * s), (x + 44 * s, y - 60 * s)], fill=col)  # bushy tail
def scene_food(F):
    img, d = space_canvas(F, (24, 18, 40), (40, 34, 60), 0.0)
    lay, ld = new2x()
    xs = (520, 960, 1400); y = 640
    hits = (w(35, 0.48), w(35, 2.40), w(35, 4.24))
    cols = [(110, 190, 130, 255), (196, 168, 140, 255), (176, 176, 206, 255)]
    for k, (x, ht) in enumerate(zip(xs, hits)):
        dead = sm((F - ht) / 0.3)
        col = ic(mix(cols[k][:3], (120, 112, 140), dead)) + (255,)
        [icon_plant, icon_deer, icon_wolf][k](ld, x if k == 0 else x + 20, y, 1.4, col)
        if k < 2:
            ld.line([(x + 140, y - 80), (x + 300, y - 80)], fill=LAV + (200,), width=4)
            ld.polygon([(x + 300, y - 94), (x + 324, y - 80), (x + 300, y - 66)], fill=LAV + (200,))
        if dead > 0.01:
            s_ = 70 * (1 + 0.3 * max(0, 1 - (F - ht) / 0.2))
            cross(ld, x + (20 if k else 0), y - 90, s_, CORAL + (int(255 * dead),), 16)
    img.alpha_composite(lay)
    out = finish(img); dd = ImageDraw.Draw(out)
    for k, (x, ht, t_) in enumerate(zip(xs, hits, ('PLANTS', 'PLANT-EATERS', 'HUNTERS'))):
        label(dd, x, 700, t_, 30, OFF, sm((F - ht + 0.3) / 0.3), 4, anchor='c')
    label(dd, 96, 92, 'THE FOOD CHAIN', 30, LAV, 1, 7)
    return out

def scene_space(F):
    img, d = space_canvas(F)
    lay, ld = new2x()
    ex, ey = 1520, 560
    earth(ld, ex, ey, 150, F, rot=F * 0.03)
    # rock starts far left, path aims at Earth; a tiny nudge 10 years out bends it into a miss
    p = (F - S[37] + 0.3) / (E[38] - S[37] + 0.3)
    p = min(1.0, max(0.0, p))
    nud = sm((F - w(37, 1.2)) / 0.8)
    path = []
    for k in range(60):
        q = k / 59
        x_ = 200 + (ex - 200) * q * 1.25
        yhit = 600 + (ey - 600) * q
        y_ = yhit - nud * 420 * q ** 2
        path.append((x_, y_))
    for k in range(0, 59, 2):
        ld.line([path[k], path[k + 1]], fill=(CORAL if nud < 0.5 else (124, 230, 160)) + (200,), width=3)
    qi = int(p * 59)
    rx, ry = path[qi]
    draw_rock(ld, rx, ry, 26, F * 0.3)
    if nud > 0 and nud < 1:
        spacecraft(ld, 230, 560, 0.8)
        ld.line([(230, 560), (230, 520)], fill=AMB + (255,), width=4)
    img.alpha_composite(lay)
    out = finish(img); dd = ImageDraw.Draw(out)
    label(dd, 96, 92, 'SAME ROCK  /  TEN YEARS OF WARNING', 30, LAV, 1, 7)
    label(dd, 96, 150, 'A SMALL NUDGE, EARLY', 44, AMB, nud, 4)
    label(dd, 96, 214, '= A MISS', 44, (124, 230, 160), sm((F - w(37, 3.0)) / 0.5), 4)
    a38 = sm((F - w(38, 3.36)) / 0.4)
    if a38 > 0:
        label(dd, 960, 860, 'THE DEFENSE IS TIME', 64, OFF, a38, 6, 'Poppins-Medium.ttf', anchor='c', stroke=2)
    label(dd, W - 96, 1000, 'Diagram, not to scale', 24, LAV, 0.8, 2, 'Poppins-LightItalic.ttf', anchor='r')
    return out

UNKNOWN = [(hr(i, 100) * W, hr(i, 101) * H, hr(i, 102)) for i in range(70)]
def scene_zoom(F, town_img):
    """Scale Zoom pull-back: tower -> Earth -> the unknown rocks."""
    u = (F - (S[46] + 0.2)) / 5.6
    u = min(1.0, max(0.0, u)); us = u * u * (3 - 2 * u)
    Rg = 380 * math.exp(math.log(60) * (1 - us))
    px, py = 960, 540 - 380 * us
    cy = py + Rg
    img, d = space_canvas(F, star_k=us)
    lay, ld = new2x()
    earth(ld, 960, cy, Rg, F, rot=0.6, home=True)
    img.alpha_composite(lay)
    out = finish(img)
    # town patch on the globe, shrinking
    tw = W * Rg / (380 * 60)
    if tw > 6:
        th = tw * H / W
        tp = town_img.resize((max(2, int(tw)), max(2, int(th))), Image.LANCZOS).convert('RGBA')
        yy, xx = np.mgrid[0:tp.height, 0:tp.width]
        k = sm(us / 0.35); pe = 14 - 12 * k; fe = 0.02 + 0.38 * k
        rr = (np.abs((xx - tp.width / 2) / (tp.width / 2)) ** pe + np.abs((yy - tp.height / 2) / (tp.height / 2)) ** pe) ** (1 / pe)
        m = np.clip((1.0 - rr) / fe, 0, 1)
        tp.putalpha(Image.fromarray((m * 255).astype(np.uint8)))
        out.alpha_composite(tp, (int(px - tw / 2), int(py - th / 2)))
    dd = ImageDraw.Draw(out)
    # phase B: pull further back, unknown rocks appear
    ph2 = sm((F - w(46, 5.6)) / 2.0)
    if ph2 > 0:
        lay2, l2 = new2x()
        for i, (x, y, s) in enumerate(UNKNOWN):
            if (abs(x - 960) < 420 and abs(y - 540) < 420) or (x < 1080 and y < 260) or x > W - 60 or y > H - 40: continue
            known = i % 3 != 0
            al = int(255 * ph2 * sm((F - w(46, 5.6) - s * 1.2) / 0.5))
            if al < 4: continue
            if known:
                l2.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(200, 196, 255, al)); check(l2, x + 10, y - 6, 5, (124, 230, 160, al))
            else:
                l2.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(150, 140, 160, al))
        out.alpha_composite(down(lay2)); dd = ImageDraw.Draw(out)
        for i, (x, y, s) in enumerate(UNKNOWN):
            if i % 3 == 0 and not ((abs(x - 960) < 420 and abs(y - 540) < 420) or (x < 1080 and y < 260) or x > W - 60 or y > H - 40):
                label(dd, x + 10, y - 22, '?', 30, CORAL, ph2 * sm((F - w(46, 5.6) - s * 1.2) / 0.5), 0, 'Poppins-Bold.ttf')
    a_e = sm((u - 0.85) / 0.15) * (1 - sm((F - S[47] + 0.3) / 0.4))
    label(dd, 960, int(540 + 400), 'EARTH', 30, OFF, a_e, 8, anchor='c')
    a_k = sm((F - w(46, 2.0)) / 0.5) * (1 - sm((F - S[47] + 0.3) / 0.4))
    label(dd, 96, 92, 'KNOWN BIG ROCKS: NONE ON COURSE', 30, (124, 230, 160), a_k, 4)
    label(dd, 96, 140, 'FOR ABOUT 1,000 YEARS', 30, (124, 230, 160), a_k, 4)
    label(dd, 96, 200, 'THE ONES WE HAVEN\'T FOUND?', 30, CORAL, sm((F - w(46, 6.4)) / 0.5) * (1 - sm((F - S[47] + 0.3) / 0.4)), 4)
    if F > S[47] - 0.3:
        a = sm((F - S[47] + 0.3) / 0.4)
        sh = Image.new('RGBA', (W, H), (14, 10, 28, int(170 * a))); out.alpha_composite(sh); dd = ImageDraw.Draw(out)
        label(dd, 960, 400, 'A YEAR OF WARNING', 72, OFF, a, 6, 'Poppins-Medium.ttf', anchor='c', stroke=2)
        label(dd, 960, 500, 'OR NONE AT ALL?', 72, AMB, sm((F - w(47, 1.4)) / 0.4), 6, 'Poppins-Medium.ttf', anchor='c', stroke=2)
        label(dd, 960, 640, 'TELL US BELOW', 34, LAV, sm((F - w(47, 3.6)) / 0.4), 8, anchor='c')
    return out

# =====================================================================
# HUD (town + post-impact cutaways) and overlays
# =====================================================================
def counter_state(F):
    cur = None
    for c in COUNTER:
        if F >= c[0] - 1e-9: cur = c
    t0, lab, texts, rd = cur
    dt = F - t0
    if texts == ['LIVE']:
        s = int(max(0, dt))
        return lab, (f'{s} SECONDS' if s != 1 else '1 SECOND'), None, dt, 0.0
    if rd > 0 and len(texts) > 1:
        q = min(0.999, max(0.0, dt / rd)); q = 1 - (1 - q) ** 1.6
        k = min(len(texts) - 1, int(q * len(texts))) if dt < rd else len(texts) - 1
        kt = (q * len(texts)) - k
        return lab, texts[k], (texts[k - 1] if k > 0 else None), dt, (min(1.0, kt * 3) if dt < rd else 1.0)
    return lab, texts[0], None, dt, 1.0

def draw_hud(img, F, scene, cam):
    d = ImageDraw.Draw(img)
    show_counter = scene in ('town', 'crater', 'globe') or (scene == 'plant' and F < S[33])
    if scene == 'zoom' and F < w(46, 1.5): show_counter = True
    if show_counter:
        lab, txt, prev, dt, roll = counter_state(F)
        if scene == 'zoom': a_all = 1 - sm((F - S[46] - 0.2) / 0.35)
        else: a_all = 1.0
        coral = txt.endswith('SECONDS') and lab == BEFORE or txt == '1 SECOND'
        label(d, 96, 66, lab, 28, LAV, a_all, 7)
        size = 136
        tick = lab == BEFORE and (txt in ('3 SECONDS', '2 SECONDS', '1 SECOND'))
        if tick: size = int(size * (1 + 0.10 * math.exp(-dt * 8)))
        col = CORAL if coral else AMB
        f = font('Poppins-Light.ttf', size)
        if prev is not None and roll < 1.0:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            p = sm(roll)
            for (tx, yy, al) in ((prev, 98 - p * 34, max(0.0, 1 - 2 * p)), (txt, 98 + (1 - p) * 34, max(0.0, 2 * p - 1))):
                if al <= 0.001: continue
                tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(tl).text((96, yy), tx, font=f, fill=col + (255,), stroke_width=3, stroke_fill=(20, 12, 30, 255))
                aa = np.asarray(tl.getchannel('A')).astype(np.float32) * al * a_all
                aa[:96] = 0; aa[268:] = 0
                tl.putalpha(Image.fromarray(aa.astype(np.uint8))); lay.alpha_composite(tl)
            img.alpha_composite(lay); d = ImageDraw.Draw(img)
        else:
            tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(tl).text((96, 98), txt, font=f, fill=col + (255,), stroke_width=3, stroke_fill=(20, 12, 30, 255))
            if a_all < 0.999:
                aa = np.asarray(tl.getchannel('A')).astype(np.float32) * a_all; tl.putalpha(Image.fromarray(aa.astype(np.uint8)))
            img.alpha_composite(tl); d = ImageDraw.Draw(img)
        ulw = max(560, int(font('Poppins-Light.ttf', 136).getlength(txt)) + 10)
        overlay(img, 0.67 * a_all, lambda q: q.rectangle([96, 268, 96 + ulw, 271], fill=OFF + (255,)))
        for (a0, a1, txt2) in SCALE:
            if a0 <= F <= a1:
                al = min(sm((F - a0) / 0.4), sm((a1 - F) / 0.4)) * a_all
                if txt2 == 'SULFUR #325':
                    p = 0.15 + 0.85 * sm((F - w(31, 1.8)) / 2.4)
                    txt2 = f'{int(round(325 * p))} BILLION TONNES OF SULFUR'
                label(d, 96, 288, txt2, 30, OFF, al, 4)
    # L04: NASA says several years of warning are needed; you have one
    if scene == 'town' and S[4] + 2.6 <= F <= E[4] + 0.8:
        al = min(sm((F - S[4] - 2.6) / 0.4), sm((E[4] + 0.8 - F) / 0.4))
        g1 = sm((F - w(4, 3.0)) / 1.4); g2 = sm((F - w(4, 8.45)) / 0.5)
        def _bars(q, g1=g1, g2=g2):
            q.rounded_rectangle([1160, 430, 1840, 600], radius=16, fill=(20, 14, 40, 255))
            q.rectangle([1190, 492, 1190 + int(560 * g1), 512], fill=AMB + (255,))
            if g1 > 0.95: q.polygon([(1750, 484), (1790, 502), (1750, 520)], fill=AMB + (255,))
            q.rectangle([1190, 562, 1190 + int(90 * g2), 582], fill=CORAL + (255,))
        overlay(img, al * 0.95, _bars); d = ImageDraw.Draw(img)
        label(d, 1190, 448, 'NASA: WARNING NEEDED', 24, OFF, al, 4)
        label(d, 1810, 448, 'SEVERAL YEARS+', 24, AMB, al * g1, 3, anchor='r')
        label(d, 1190, 524, 'YOU HAVE', 24, OFF, al * g2, 4)
        label(d, 1300, 556, '1 YEAR', 24, CORAL, al * g2, 3)
    # WHAT IF tag (start and at the tower)
    for (a0, a1) in ((0.3, S[6] - 1.4), (S[42] - 0.6, S[44] + 0.5)):
        if a0 <= F <= a1 and scene in ('town',):
            al = min(sm((F - a0) / 0.4), sm((a1 - F) / 0.4))
            f = font('Poppins-Bold.ttf', 26); tw = tracked_len('WHAT IF', f, 6)
            x1 = W - 96; x0 = x1 - tw - 40; y0 = 66 if F > S[20] else 950
            def _pill(q, x0=x0, x1=x1, y0=y0, f=f):
                q.rounded_rectangle([x0, y0, x1, y0 + 50], radius=25, fill=(40, 30, 76, 255), outline=LAV + (255,), width=3)
                tracked(q, x0 + 20, y0 + 9, 'WHAT IF', f, LAV + (255,), 6, shadow=False)
            overlay(img, al, _pill)
    # survivor bracket on the tower
    zc, cxc, cyc = cam
    def scr(x_, y_): return (zc * (x_ - cxc) + W / 2, zc * (y_ - cyc) + H / 2)
    if scene == 'town':
        for (m0, m1, txt3) in ((w(5, 4.2), S[6] - 1.4, 'THE SURVIVOR'), (S[42] + 1.0, S[43] - 0.2, 'THE SURVIVOR'), (S[43] - 0.2, E[43] + 0.6, 'THE SURVIVOR  (MADE UP)')):
            if m0 <= F <= m1:
                al = min(sm((F - m0) / 0.4), sm((m1 - F) / 0.4)) if txt3 != 'THE SURVIVOR  (MADE UP)' else sm((m1 - F) / 0.4)
                pul = 0.7 + 0.3 * math.sin(F * 5.0)
                (cx0, cy0), (cx1, cy1) = scr(TOWER_X - 78, GROUND - 392), scr(TOWER_X + 78, GROUND + 6)
                L = 34
                def _br(q, cx0=cx0, cy0=cy0, cx1=cx1, cy1=cy1, L=L):
                    for (px, py, dx, dy) in ((cx0, cy0, 1, 1), (cx1, cy0, -1, 1), (cx0, cy1, 1, -1), (cx1, cy1, -1, -1)):
                        q.line([(px, py + dy * L), (px, py), (px + dx * L, py)], fill=YEL + (255,), width=5)
                overlay(img, al * pul, _br)
                label(d, (cx0 + cx1) / 2, (cy0 - 46) if F < S[20] else (cy1 + 16), txt3, 28, YEL, al, 5, anchor='c', stroke=2)
    # chapter tag
    for (c0, num, name) in CHAPTERS:
        if c0 <= F <= c0 + 4.0:
            al = min(sm((F - c0) / 0.3), sm((c0 + 4.0 - F) / 0.4))
            f1 = font('Poppins-Bold.ttf', 26)
            x = 96; y = 980
            wname = tracked_len(name, font('Poppins-Medium.ttf', 30), 4) + 120
            overlay(img, al * 0.85, lambda q: q.rounded_rectangle([82, y - 16, 82 + wname, y + 50], radius=12, fill=(20, 14, 40, 255)))
            overlay(img, al, lambda q: q.rectangle([96, y - 4, 101, y + 40], fill=AMB + (255,)))
            x = label(d, x + 20, y, num, 30, AMB, al, 4, 'Poppins-Bold.ttf')
            label(d, x + 18, y, name, 30, OFF, al, 4)
    return img

def town_cam(F, a, b):
    """Slow push-in per town shot; impact keeps the wide frame."""
    u = (F - a) / max(0.5, b - a)
    if F < w(5, 3.2):
        keys = [(0, 1.0, 960, 560), (w(2, 6.5), 1.03, 980, 540), (w(2, 7.4), 2.4, 1610, 160), (E[2] + 0.5, 2.5, 1610, 160),
                (S[3] + 0.6, 1.03, 970, 560), (w(5, 3.2), 1.08, 1000, 580)]
        return (kf(F, [(k[0], k[1]) for k in keys]), kf(F, [(k[0], k[2]) for k in keys]), kf(F, [(k[0], k[3]) for k in keys]))
    if FLASH - 1.5 <= F <= FLASH + 4.0: return (1.0, W / 2, H / 2)
    if S[40] - 0.6 <= F and S[42] - 1.0 > F: return (1.0 + 0.04 * sm((F - S[40] + 0.6) / 6), 960, 560)
    if S[42] - 1.0 <= F: return (kf(F, [(S[42] - 1.0, 1.0), (S[44], 1.10), (S[46] + 0.2, 1.10)]), kf(F, [(S[42] - 1.0, 960), (S[44], 1000)]), kf(F, [(S[42] - 1.0, 560), (S[44], 600)]))
    z = 1.0 + 0.06 * sm(u)
    return (z, 960 + 20 * sm(u), 560 + 30 * sm(u))

def render(F):
    a, b, scene = shot_at(F)
    r = story(F)
    cam = (1.0, W / 2, H / 2)
    if scene in ('town', 'zoom', 'future'):
        hd = w(30, 5.28)
        hero = 1.0 - sm((F - hd) / 1.2) if F < S[36] else 0.0
        if w(36, 0.64) <= F < S[37]: hero = 1.0
        rewind = w(36, 0.64) <= F < S[37]
        birds = 0.0 if F < S[6] else (S[42] - 1.0 if F > S[42] - 1.0 else None)
        cars = 1.0 if F < w(16, 3.52) else 0.15
        if scene == 'future':
            img, cam = town(F, 31.5, (1.04 + 0.03 * sm((F - a) / (b - a)), 1000, 600), 0.0, None, F0=a - 6)
        elif scene == 'zoom':
            cam = (1.10, 1000, 600)
            img, cam = town(F, 31.5, cam, 0.0, S[42] - 1.0, F0=S[42] - 1.0)
        else:
            cam = town_cam(F, a, b)
            img, cam = town(F, r, cam, hero, birds, F0=S[42] - 1.0, cars=cars, all_lit=(S[21] - 0.5 < F < FLASH),
                            planes=(w(16, 1.6) <= F <= E[16] + 0.5))
            tz = w(5, 2.16)
            if tz <= F < tz + 0.35:
                k_ = 0.95 if F - tz < 0.1 else 0.95 * (1 - (F - tz - 0.1) / 0.25) ** 2
                img = img * (1 - k_) + np.array([255, 244, 225], np.float32) * k_
        if rewind:
            k = sm((F - w(36, 0.64)) / 0.3) * (1 - sm((F - (S[37] - 0.6)) / 0.3))
            img = rewind_fx(img, F, k)
        out = Image.fromarray(img.astype(np.uint8)).convert('RGBA')
        if rewind:
            dd = ImageDraw.Draw(out)
            label(dd, W - 96, 980, 'REWIND', 44, OFF, 0.75 + 0.25 * math.sin(F * 8), 8, 'Poppins-Bold.ttf', anchor='r')
            dd.polygon([(W - 96 - 300, 990), (W - 96 - 330, 1008), (W - 96 - 300, 1026)], fill=OFF + (255,))
            dd.polygon([(W - 96 - 330, 990), (W - 96 - 360, 1008), (W - 96 - 330, 1026)], fill=OFF + (255,))
        if scene == 'zoom':
            out = scene_zoom(F, out.convert('RGB'))
        if scene == 'future':
            dd = ImageDraw.Draw(out)
            label(dd, 96, 66, 'FLASH FORWARD', 28, LAV, 1, 7)
            label(dd, 96, 104, '1,000 YEARS LATER', 64, AMB, sm((F - a) / 0.3), 3, 'Poppins-Light.ttf', stroke=2)
    else:
        out = {'scope': scene_scope, 'dart': scene_dart, 'chely': scene_chely, 'crater': scene_crater, 'globe': scene_globe,
               'plant': scene_plant, 'food': scene_food, 'space': scene_space}[scene](F)
    out = draw_hud(out, F, scene, cam)
    # cut punch (6 frames) for energy on every hard cut, except the flash
    if F - a < 0.25 and a > 0.01 and scene != 'zoom':
        z = 1 + 0.035 * (1 - (F - a) / 0.25)
        arr = np.asarray(out.convert('RGB')).astype(np.float32)
        Mc = np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]])
        out = Image.fromarray(cv2.warpAffine(arr, Mc, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.uint8))
    if F > TOTAL - 0.5:
        arr = np.asarray(out.convert('RGB')).astype(np.float32) * max(0.0, (TOTAL - F) / 0.5)
        out = Image.fromarray(arr.astype(np.uint8))
    return out.convert('RGB')

def rewind_fx(img, F, k):
    if k <= 0.01: return img
    out = img.copy()
    sh = int(10 * k)
    out[..., 0] = np.roll(img[..., 0], sh, axis=1); out[..., 2] = np.roll(img[..., 2], -sh, axis=1)
    lines = (0.88 + 0.12 * np.sin(np.arange(H, dtype=np.float32) * 1.6 + F * 40))[:, None, None]
    out = out * (1 - k + k * lines)
    band = int((F * 900) % (H + 200)) - 100
    out[max(0, band):max(0, band + 40)] *= (1 + 0.25 * k)
    return np.clip(out, 0, 255)

def job(i):
    fn = f'{OUT}/f{i:04d}.png'
    if os.path.exists(fn): return i
    render(i / FPS).save(fn, compress_level=1)
    return i

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'timeline':
        print(json.dumps(timeline_json(), indent=1))
    elif mode == 'still':
        os.makedirs(os.path.join(ROOT, 'stills'), exist_ok=True)
        for s in sys.argv[2].split(','):
            F = float(s)
            render(F).save(os.path.join(ROOT, 'stills', f'F{F:07.2f}.png'))
            print('saved', F, flush=True)
    else:
        os.makedirs(OUT, exist_ok=True)
        a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        b = min(NF, int(sys.argv[3])) if len(sys.argv) > 3 else NF
        with Pool(os.cpu_count() or 2) as p:
            for k, _ in enumerate(p.imap_unordered(job, range(a, b), chunksize=4)):
                if k % 60 == 0: print(k, flush=True)
