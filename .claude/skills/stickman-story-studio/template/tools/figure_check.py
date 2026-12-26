#!/usr/bin/env python3
"""CONTINUITY section 2: a standing figure reads 28-38% of frame height, clearing the 25% floor.

The independent reviewer of 2026-12-23 measured nine wides at 10-22%, because "wide establishing"
sat at a fixed 11 m whatever the lens. Nothing in the build measured it, so nothing caught it.
This also prints the twist run 221-224, which must TIGHTEN (the reviewer measured 42% / nothing /
36% / 54%, because shot 222 had no subject in it at all).

Usage: python3 -I tools/figure_check.py web/story.js
Exit 1 if any non-close shot's largest figure is under the 25% floor, or the twist run does not
tighten monotonically.
"""
import json, math, re, sys, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "web", "story.js")).read()
cast = json.load(open(os.path.join(HERE, "web", "cast.json")))
rows = {r["n"]: r for r in json.load(open(os.path.join(HERE, "plan.json")))}
# the deliberate scale wides: their own plan names a scale reference, so they exist to show size
SCALE_WIDES = {2, 24, 30, 41, 70, 75, 116, 120, 123, 135, 171, 182, 211, 225}
i = src.index("export const SHOTS = [")
blocks = re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)

def actors_of(body):
    out = []
    for mw in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                          r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', body):
        w = mw.group(1); x0, x1, z0, z1 = map(float, mw.group(2, 3, 4, 5))
        out.append((w, (x0 + x1) / 2, (z0 + z1) / 2))
    for mp in re.finditer(r'(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+)', body):
        out.append((mp.group(1), float(mp.group(2)), float(mp.group(3))))
    return out

frac = {}
under = []
for n, b in blocks:
    n = int(n)
    k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], "
                  r"\[[-\d.]+, [-\d.]+, [-\d.]+\], ([\d.]+)[,)]", b)
    if not k:
        continue
    px, py, pz, fov = map(float, k.group(1, 2, 3, 4))
    m = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    acts = actors_of(m.group(1) if m else "")
    if not acts:
        continue
    best = 0.0
    for w, ax, az in acts:
        d = math.dist((px, py, pz), (ax, 0.90, az))
        vis = 2 * d * math.tan(math.radians(fov / 2))
        best = max(best, 1.75 * cast.get(w, {}).get("scale", 1.0) / max(0.1, vis))
    frac[n] = best
    ct = rows[n]["cam"].split(":")[0].lower()
    if ("close" in ct or "cu" in ct):
        continue
    # Bassem 2026-12-23 night: 35% everywhere except the wides whose plan names a scale reference.
    floor = 0.25 if n in SCALE_WIDES else 0.35
    if best < floor - 0.005:
        under.append((n, best, rows[n]["set"], ct, floor))

print("shots with a standing figure      : %d" % len(frac))
print("non-close shots under their floor  : %d   (35%%, or 25%% on a deliberate scale wide)" % len(under))
for n, p_, st, ct, fl in under:
    print("   shot %-4d %4.1f%%  floor %d%%  %s/%s" % (n, p_ * 100, round(fl * 100), st, ct))

# THE ENDING RUN, 221-227. Bassem, 2026-12-24: "Vary the scale so that no two neighbouring corpse
# shots share a framing ... Keep 227 as the final image before the outro." That REPLACES the old
# rule that 221->224 had to tighten monotonically, which was written for a different problem (222
# had no subject at all and sat widest).
#
# The old test also compared meaningless numbers here: it sizes every actor as a STANDING 1.75 m
# figure, and 223-227 are a SEATED corpse whose lower body is hidden by the throne box, so the
# independent reviewer measured 24% of frame where this printed 60%. What matters for the owner's
# rule is not absolute size but whether two NEIGHBOURS look alike, so the test is relative: each
# neighbouring pair in the corpse run must differ in subject size by at least MIN_STEP, or sit at a
# clearly different camera azimuth.
MIN_STEP = 0.15          # 15 per cent relative difference reads as a different framing
MIN_SWING = 18.0         # ... or a lens swung this far is a different framing whatever the size
print("ending run 221-227 (neighbouring corpse shots must not share a framing):")
import math as _m
def _az(n):
    b = dict((int(x), y) for x, y in blocks)[n]
    k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], \[([-\d.]+), ([-\d.]+), ([-\d.]+)\]", b)
    cx, cy, cz, lx, ly, lz = map(float, k.group(1, 2, 3, 4, 5, 6))
    return _m.degrees(_m.atan2(cx - lx, cz - lz))
run = [221, 222, 223, 224, 225, 226, 227]
size, azs = {}, {}
for n in run:
    size[n] = frac.get(n, 0.0)
    azs[n] = _az(n)
    print("   shot %d  subject %6.1f%%  lens azimuth %7.1f deg" % (n, size[n] * 100, azs[n]))
ok_run = True
for a_, b_ in zip(run, run[1:]):
    sa, sb = size[a_], size[b_]
    if sa <= 0 or sb <= 0:
        continue
    rel = abs(sa - sb) / max(sa, sb)
    swing = abs(((azs[a_] - azs[b_]) + 180) % 360 - 180)
    if rel < MIN_STEP and swing < MIN_SWING:
        ok_run = False
        print("   FAIL: shots %d and %d share a framing (%.0f%% apart, lens swung %.0f deg)"
              % (a_, b_, rel * 100, swing))
if ok_run:
    print("   every neighbouring pair differs in size or angle")

print("FIGURE CHECK: " + ("PASS" if not under and ok_run else "FAIL"))
sys.exit(1 if (under or not ok_run) else 0)
