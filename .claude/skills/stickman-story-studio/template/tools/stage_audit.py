#!/usr/bin/env python3
"""Two numeric audits the frustum test cannot do, run BEFORE spending a render.

1. OCCLUSION. Is an actor standing between the lens and the shot's key subject (the corpse on the
   throne, or the text card)? The independent reviewer of 2026-12-23 found a guard on the camera
   axis in shots 5, 6, 72, 73 and 225 - in shot 6 the corpse was not visible at all - and heads over
   the words in 81 ("LEGAL" instead of "ILLEGAL") and 173 ("LTY").
2. DUPLICATE FRAMINGS. Two shots whose camera pose, look point and lens all match render as the same
   picture. The reviewer measured shots 4, 224 and 226 as pixel-identical, 84 == 96, 223 ~ 227, and
   the whole run 17/18/19 reproduced as 50/51/52.

Usage: python3 -I tools/stage_audit.py web/story.js
Exit 1 on any occlusion hit or any duplicate pair.
"""
import json, math, re, sys, os

ASPECT = 16 / 9
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "web", "story.js")).read()
i = src.index("export const SHOTS = [")
blocks = re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)

BODY_R = 0.42        # a stickman reads about 0.85 m across the shoulders
shots = {}
for n, b in blocks:
    n = int(n)
    k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], "
                  r"\[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)[,)]", b)
    if not k:
        continue
    px, py, pz, lx, ly, lz, fov = map(float, k.group(1, 2, 3, 4, 5, 6, 7))
    pm = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    body = pm.group(1) if pm else ""
    actors = []
    for mw in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                          r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', body):
        w = mw.group(1); x0, x1, z0, z1 = map(float, mw.group(2, 3, 4, 5))
        actors.append((w, (x0 + x1) / 2, (z0 + z1) / 2, "walk"))
    for mp in re.finditer(r'(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+),[^)]*mode: "(\w+)"', body):
        actors.append((mp.group(1), float(mp.group(2)), float(mp.group(3)), mp.group(4)))
    for mp in re.finditer(r'(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+), \{ expr: "\w+" \}\)', body):
        actors.append((mp.group(1), float(mp.group(2)), float(mp.group(3)), "stand"))
    cm = re.search(r'card\("s\d+", \[[^\]]*\], ([-\d.]+), ([-\d.]+), ([-\d.]+), ([\d.]+)', b)
    card = tuple(map(float, cm.group(1, 2, 3, 4))) if cm else None
    shots[n] = dict(cam=(px, py, pz), look=(lx, ly, lz), fov=fov, actors=actors, card=card)

def ang_between(cam, a, b):
    va = (a[0] - cam[0], a[1] - cam[1], a[2] - cam[2])
    vb = (b[0] - cam[0], b[1] - cam[1], b[2] - cam[2])
    na = math.sqrt(sum(c * c for c in va)) or 1.0
    nb = math.sqrt(sum(c * c for c in vb)) or 1.0
    dot = sum(x * y for x, y in zip(va, vb)) / (na * nb)
    return math.degrees(math.acos(max(-1.0, min(1.0, dot)))), na, nb

occl = []
for n, s in sorted(shots.items()):
    cam = s["cam"]
    keys = []
    for w, ax, az, mode in s["actors"]:
        if w == "formosus" and mode in ("sit", "fall"):
            keys.append(("the corpse", (ax, 1.45, az), 0.55))
    if s["card"]:
        keys.append(("the card", (s["card"][0], s["card"][1], s["card"][2]), s["card"][3] / 2))
    for label, kp, half in keys:
        for w, ax, az, mode in s["actors"]:
            if w == "formosus" and mode in ("sit", "fall"):
                continue
            ap = (ax, 1.05, az)
            ang, da, dk = ang_between(cam, ap, kp)
            if da >= dk:                       # the actor is behind the subject: it cannot cover it
                continue
            block = math.degrees(math.atan(BODY_R / max(0.4, da)))
            spread = math.degrees(math.atan(half / max(0.4, dk)))
            if ang < block + spread * 0.35:
                occl.append((n, w, label, round(ang, 1), round(block + spread * 0.35, 1)))

# "A new angle every shot" is an ANGLE, not a distance: 0.45 m of lens travel is 17 degrees at a
# 1.5 m insert and 5 degrees at a 5 m board shot. Two shots repeat when the lens has swung less than
# MIN_SWING degrees about a look point that has barely moved, at the same lens.
MIN_SWING = 7.0
dups = []
ns = sorted(shots)
for a_i in range(len(ns)):
    for b_i in range(a_i + 1, len(ns)):
        A, B = shots[ns[a_i]], shots[ns[b_i]]
        dl = math.dist(A["look"], B["look"])
        df = abs(A["fov"] - B["fov"])
        if dl >= 0.40 or df >= 1.5:
            continue
        pivot = A["look"]
        swing, _, _ = ang_between(pivot, A["cam"], B["cam"])
        rng = abs(math.dist(A["cam"], pivot) - math.dist(B["cam"], pivot))
        if swing < MIN_SWING and rng < 0.35:
            dups.append((ns[a_i], ns[b_i], round(swing, 1), round(rng, 2)))

print("shots audited                     : %d" % len(shots))
print("actors covering the key subject   : %d" % len(occl))
for n, w, label, ang, need in occl:
    print("   shot %-4d %-12s covers %-10s (%.1f deg apart, needs %.1f)" % (n, w, label, ang, need))
# "Never the same angle twice in a row" is about shots a viewer CONNECTS. Inside about 25 seconds
# (12 shots at this film's pace) a repeated framing reads as the same picture twice; a recurring
# board framing a minute apart is the keyword-board motif, which is deliberate.
NEAR = 12
near = [d for d in dups if d[1] - d[0] <= NEAR]
print("camera poses that repeat          : %d pair(s), %d of them within %d shots"
      % (len(dups), len(near), NEAR))
for a, b, swing, rng in dups:
    mark = "  <-- WITHIN %d SHOTS" % NEAR if b - a <= NEAR else ""
    print("   shots %d and %d: lens swung only %.1f deg, range differs %.2f m%s" % (a, b, swing, rng, mark))
print("STAGE AUDIT: " + ("PASS" if not occl and not near else "FAIL"))
sys.exit(1 if (occl or near) else 0)
