#!/usr/bin/env python3
"""ANALYTIC CAMERA SPEED from the keyframes - RANKS shots; does NOT certify absolute numbers.

READ THIS BEFORE USING THE NUMBERS. The gate FAILED its calibration requirement and is kept only for
the one job it was shown to do. Calibration target (ANSWERS-r2b section 4): reproduce the benchmark's
measured median 0.81 and 90th percentile 6.16 px/frame on the v2 pilot clip to within 15%.

WHAT IT DOES DO, measured against out/pilot/spliced.mp4 (1,799 frames, the clip benchmark169 scored):
  * per-shot RANKING is good:  Spearman rank r = 0.84, Pearson r = 0.74 on per-shot medians.
  * absolute values run about 2x HIGH across most shots (median 1.47 vs 0.81 measured, p90 7.71 vs
    6.16). So it will tell you reliably WHICH shots are the slow ones; it will not tell you whether a
    shot has reached 1.8 px/frame. Only benchmark169.py on a real render can say that.

WHY IT CANNOT BE FIXED BY TRYING HARDER. benchmark169.py fits estimateAffinePartial2D with
ransacReprojThreshold=1.0 over goodFeaturesToTrack corners. In a 3D scene no single 2D similarity fits
every depth, so RANSAC keeps the largest mutually-consistent set and throws the rest away - i.e. the
answer depends on WHERE THE RENDERED PICTURE'S TRACKABLE TEXTURE HAPPENS TO SIT (characters, props,
extras, set dressing, walls, floor). That is a property of the picture, not of the camera path, so a
camera-only model cannot recover it. Tested directly: over 1,241 frames, the subject plane was the
closer prediction on 52% of frames and the ground plane on 48% (median |error| 0.73 vs 0.66) - neither
surface is what the tracker follows, and the split is essentially a coin toss.

Five formulations were tried and measured, none reaching +/-15% on both statistics:
  1. median point displacement over a depth cloud ......... median +37%, p90 -18%
  2. least-squares (Umeyama) similarity over that cloud ... median 5x over, p90 4x over
  3. as 2, restricted to points on screen in both frames .. median +52%, p90 -20%
  4. single fronto-parallel plane ......................... INVALID - built on a scrambled camera
     basis (basis() returns FORWARD, RIGHT, UP and was unpacked as RIGHT, UP, FORWARD), so its
     apparent near-agreement was an accident and is not evidence of anything.
  5. screen-area surface selection, correct basis ......... median +81%, p90 +25%; r = 0.74 (current)
Formulation 5 is the one in the file: it is the only one that fixed the move-type bias. Before it, a
subject-only plane under-read every ARC by about 3x (shots 8, 14, 19, 25: orbiting barely moves a
plane that always faces the camera, but it sweeps the floor across the frame) and over-read the close
pushes by 4-8x (shots 1, 10, 21, 22).

THE ROUTE THAT IS EXACT, for when an absolute number is needed: the benchmark's mv depends only on
consecutive frame PAIRS, so rendering a sample of pairs per shot and running benchmark169's own code
over them agrees by construction. Cost measured here: 10.2 s/frame, and it does NOT fall with output
resolution (640x360 costs the same as 1920x1080 - the cost is scene setup, not pixels), so 8 pairs
across 29 shots is about 79 minutes locally. Free in dollars; worth doing on Actions instead.

Method: replicate story.js's camPath() exactly - the same EASE curves, the same walk along the key
list in key-index space - then, per frame pair, pick the surface covering most of the frame, project
its points and compute the benchmark's own statistic:

    mv = |(M applied to the frame centre) - centre| + |scale(M) - 1| * (W/2)

Locked insert shots (12, 16, 27) are returned as 0.0: they are static cards spliced OVER the engine
frames, measured at median 0.009 px/frame with 98% of frames under 0.1.

Usage:
  python3 -I tools/cam_speed.py [web/story.js] [--first 0] [--frames 1800] [--list]
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 640, 360
ASPECT = W / H

def clamp01(x): return 0.0 if x < 0 else (1.0 if x > 1 else x)
def glide(u):
    x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10)
EASE = {
    "glide": glide,
    "linear": lambda x: x,
    "inQuad": lambda x: x * x,
    "outQuad": lambda x: 1 - (1 - x) * (1 - x),
    "travel": lambda x: (0.62 * (x / 0.72) ** 2.1) if x < 0.72
                        else 0.62 + 0.38 * (1 - (1 - (x - 0.72) / 0.28) ** 1.7),
    "snap": lambda x: 1 - (1 - x) ** 3.2,
}

def lerp(a, b, u): return a + (b - a) * u
def lerp3(a, b, u): return tuple(lerp(a[i], b[i], u) for i in range(3))

def cam_at(keys, f, ease_name, path):
    """story.js camPath() for a moved shot, camAt() for a plain two-key push."""
    k0, kn = keys[0], keys[-1]
    if f <= k0[0]: return k0[1], k0[2], k0[3]
    if f >= kn[0]: return kn[1], kn[2], kn[3]
    if path:
        e = EASE.get(ease_name, glide)(clamp01((f - k0[0]) / max(1, kn[0] - k0[0])))
        t = e * (len(keys) - 1)
        i = min(len(keys) - 2, int(math.floor(t))); u = t - i
    else:
        # camAt: segment-local glide between the two keys
        i = 0
        while i < len(keys) - 2 and f > keys[i + 1][0]:
            i += 1
        u = glide((f - keys[i][0]) / max(1, keys[i + 1][0] - keys[i][0]))
    A, B = keys[i], keys[i + 1]
    return lerp3(A[1], B[1], u), lerp3(A[2], B[2], u), lerp(A[3], B[3], u)

def basis(cam, look):
    F = [look[i] - cam[i] for i in range(3)]
    n = math.sqrt(sum(c * c for c in F)) or 1.0
    F = [c / n for c in F]
    rx, rz = -F[2], F[0]
    rn = math.hypot(rx, rz) or 1.0
    R = (rx / rn, 0.0, rz / rn)
    ux, uy, uz = -(R[2] * F[1]), (R[2] * F[0] - R[0] * F[2]), (R[0] * F[1])
    un = math.sqrt(ux * ux + uy * uy + uz * uz) or 1.0
    return F, R, (ux / un, uy / un, uz / un)

def project(cam, look, fov, p):
    F, R, U = basis(cam, look)
    v = (p[0] - cam[0], p[1] - cam[1], p[2] - cam[2])
    dep = v[0] * F[0] + v[1] * F[1] + v[2] * F[2]
    if dep <= 0.25: return None
    vh = 2 * dep * math.tan(math.radians(fov / 2)); vw = vh * ASPECT
    return ((v[0] * R[0] + v[2] * R[2]) / (vw / 2) * (W / 2),
            (v[0] * U[0] + v[1] * U[1] + v[2] * U[2]) / (vh / 2) * (H / 2))

def shots(src, first, last):
    s = open(src).read()
    i = s.index("export const SHOTS = [")
    out = []
    for n, hdr, b in re.findall(r"\n  // *(\d+) ([^\n]*)\n(.*?)(?=\n  // *\d+ |\n\];)", s[i:], re.S):
        m = re.search(r"\{ a: (\d+), b: (\d+)", b)
        if not m: continue
        a, bb = int(m.group(1)), int(m.group(2))
        if bb <= first or a >= last: continue
        cs = re.search(r"cam: \[(.*?)\],\n", b, re.S)
        keys = []
        for k in re.finditer(r"K\((\d+), \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], "
                             r"\[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)", cs.group(1) if cs else ""):
            g = k.groups()
            keys.append((int(g[0]), tuple(map(float, g[1:4])), tuple(map(float, g[4:7])), float(g[7])))
        if not keys: continue
        em = re.search(r'ease: "(\w+)"', b)
        out.append(dict(n=int(n), a=a, b=bb, keys=keys, path=("path: 1" in b),
                        ease=em.group(1) if em else "glide",
                        # A locked card shot draws NO people and nothing but a card anim(). Detect it
                        # that way. Two tests that looked right and were not: "insert" in the header is
                        # a shot-TYPE label ("insert close-up") that real rendered shots carry too (it
                        # flagged shot 4, a real close-up); and a far-off x stages whole SETS, not just
                        # cards (B, R and P all sit past x 100).
                        locked=bool(re.search(r"people: \(f\) => \[\s*\]", b)
                                    and re.search(r"\banim\(", b))))
    return out

def fit_similarity(A, B):
    """Least-squares similarity B ~ s*R*A + t (Umeyama). Returns (a, b, tx, ty) with s*R = [[a,-b],[b,a]]."""
    n = len(A)
    max_, may = sum(p[0] for p in A) / n, sum(p[1] for p in A) / n
    mbx, mby = sum(p[0] for p in B) / n, sum(p[1] for p in B) / n
    sxx = sxy = saa = 0.0
    for (ax, ay), (bx, by) in zip(A, B):
        dax, day = ax - max_, ay - may
        dbx, dby = bx - mbx, by - mby
        sxx += dax * dbx + day * dby          # cos part
        sxy += dax * dby - day * dbx          # sin part
        saa += dax * dax + day * day
    if saa <= 1e-9:
        return 1.0, 0.0, 0.0, 0.0
    a, b = sxx / saa, sxy / saa
    tx = mbx - (a * max_ - b * may)
    ty = mby - (b * max_ + a * may)
    return a, b, tx, ty


def speeds(sh):
    """median px/frame for one shot, and the per-frame list."""
    if sh.get("locked"):
        # A locked insert is a static illuminated card spliced OVER the engine frames, so what is on
        # screen does not move however the camera keys read. Measured on out/pilot/spliced.mp4 across
        # the 181 frames of shots 12/16/27: median 0.009 px/frame, 98% of frames under 0.1.
        return [0.0] * (sh["b"] - sh["a"])

    # HOW THE REAL MEASUREMENT PICKS ITS POINTS, and why a single plane cannot stand in for it.
    # benchmark169.py fits estimateAffinePartial2D with ransacReprojThreshold=1.0. In a 3D scene no one
    # 2D similarity fits every depth, so RANSAC keeps the largest mutually-consistent set and discards
    # the rest - that set is whichever SURFACE covers most of the frame, and goodFeaturesToTrack spreads
    # its 250 corners roughly evenly over the picture, so "most inliers" means "most screen area".
    # Measured against the real clip, a subject-only plane is wrong in BOTH directions: it under-read
    # every arc about 3x (shots 8, 14, 19, 25 - orbiting barely moves a plane that always faces the
    # camera, but it sweeps the floor right across the frame) and over-read the close pushes 4-8x
    # (shots 1, 10, 21, 22 - a plane at a very short camera distance exaggerates).
    # So: cast rays through a screen grid, see which surface actually fills the frame, and fit on that.
    GROUND_Y = 0.0
    SUBJ_R = 1.2                      # the subject reads as a slab about this wide at the look point
    per = []
    for f in range(sh["a"], sh["b"]):
        c0 = cam_at(sh["keys"], f, sh["ease"], sh["path"])
        c1 = cam_at(sh["keys"], f + 1, sh["ease"], sh["path"])
        cam, look, fov = c0
        fwd, rt, up = basis(cam, look)   # basis() returns FORWARD, RIGHT, UP in that order
        th = math.tan(math.radians(fov) / 2)
        hits = {"ground": [], "subject": []}
        for iy in range(7):
            for ix in range(12):
                sx = (ix + 0.5) / 12 * 2 - 1
                sy = (iy + 0.5) / 7 * 2 - 1
                d = [fwd[i] + rt[i] * sx * th * (W / H) + up[i] * sy * th for i in range(3)]
                n = math.sqrt(sum(v * v for v in d)) or 1.0
                d = [v / n for v in d]
                best = None
                # the subject slab: fronto-parallel through the look point, clipped to SUBJ_R
                den = sum(d[i] * fwd[i] for i in range(3))
                if abs(den) > 1e-9:
                    t = sum((look[i] - cam[i]) * fwd[i] for i in range(3)) / den
                    if t > 1e-6:
                        q = tuple(cam[i] + d[i] * t for i in range(3))
                        if math.dist(q, look) <= SUBJ_R:
                            best = ("subject", t, q)
                # the ground plane
                if abs(d[1]) > 1e-9:
                    t = (GROUND_Y - cam[1]) / d[1]
                    if t > 1e-6 and (best is None or t < best[1]):
                        best = ("ground", t, tuple(cam[i] + d[i] * t for i in range(3)))
                if best:
                    hits[best[0]].append(best[2])
        # RANSAC keeps the biggest consistent set: take the surface covering the most of the frame.
        surf = max(hits, key=lambda k: len(hits[k]))
        A, B = [], []
        for q in hits[surf]:
            a0 = project(c0[0], c0[1], c0[2], q)
            b0 = project(c1[0], c1[1], c1[2], q)
            if a0 and b0:
                A.append(a0); B.append(b0)
        if len(A) < 9:
            # benchmark169 records a literal 0.0 when it cannot fit (too few features, or RANSAC
            # returns None). Skipping the frame instead would bias the median upward.
            per.append(0.0)
            continue
        a, b, tx, ty = fit_similarity(A, B)
        nx = a * (W / 2) + (-b) * (H / 2) + tx
        ny = b * (W / 2) + a * (H / 2) + ty
        per.append(math.hypot(nx - W / 2, ny - H / 2) + abs(math.hypot(a, b) - 1) * (W / 2))
    return per

def pct(v, q):
    if not v: return 0.0
    v = sorted(v); k = (len(v) - 1) * q / 100.0
    lo, hi = int(math.floor(k)), int(math.ceil(k))
    return v[lo] if lo == hi else v[lo] + (v[hi] - v[lo]) * (k - lo)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    def flag(name, d):
        return int(sys.argv[sys.argv.index("--" + name) + 1]) if "--" + name in sys.argv else d
    SRC = args[0] if args else os.path.join(HERE, "web", "story.js")
    FIRST, N = flag("first", 0), flag("frames", 1800)
    sh = shots(SRC, FIRST, FIRST + N)
    allv, rows = [], []
    for s in sh:
        per = speeds(s)
        allv += per
        rows.append((s["n"], s["b"] - s["a"], pct(per, 50), pct(per, 25), pct(per, 90)))
    if "--list" in sys.argv:
        print("%4s %5s %8s %8s %8s" % ("shot", "len", "median", "p25", "p90"))
        for n, L, med, p25, p90 in rows:
            print("%4d %5d %8.2f %8.2f %8.2f" % (n, L, med, p25, p90))
        print()
    print("analytic camera speed over %d shots, %d frames, px/frame at %d wide" % (len(sh), len(allv), W))
    print("NOT CALIBRATED: these run about 2x high (measured median 1.47 vs 0.81 on the pilot clip).")
    print("Use them to rank shots slowest-first (rank r = 0.84), never to certify a shot hit 1.8.")
    print("   p25 %.2f   MEDIAN %.2f   p75 %.2f   p90 %.2f" %
          (pct(allv, 25), pct(allv, 50), pct(allv, 75), pct(allv, 90)))
    print("   frames at or above 1.8 : %.0f%%" % (100.0 * sum(1 for v in allv if v >= 1.8) / max(1, len(allv))))
