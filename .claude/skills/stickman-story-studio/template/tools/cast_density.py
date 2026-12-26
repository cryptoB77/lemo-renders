
def _yof(extra):
    """the trailing dict may carry roll and noBob beside y (the carried corpse), so read y by name."""
    if not extra:
        return 0.0
    m = re.search(r"y:\s*([-\d.]+)", extra)
    return float(m.group(1)) if m else 0.0

#!/usr/bin/env python3
"""Bassem's rule, 2026-12-23: the film must not lean on boards, cards and prop inserts.

  at most 45 of 233 shots (19%) with NO character in frame, the six locked inserts included
  never more than 2 such shots in a row
  no shot may rely on dust motes alone

A shot "has a character in frame" when story.js places at least one P() or walker() AND that actor
is inside the frustum (the same frustum test visibility_check.py uses, with the P() y offset).

Usage: python3 -I tools/cast_density.py web/story.js [--list]
Exit 1 if any of the three targets is missed.
"""
import json, math, re, sys, os

ASPECT = 16 / 9
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "web", "story.js")).read()
rows = {r["n"]: r for r in json.load(open(os.path.join(HERE, "plan.json")))}
sys.path.insert(0, os.path.join(HERE, "tools"))
from cards import INSERT_SHOTS

i = src.index("export const SHOTS = [")
blocks = [(int(n), b) for n, b in
          re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)]

def in_frustum(cam, look, fov, pt):
    fx, fy, fz = look[0] - cam[0], look[1] - cam[1], look[2] - cam[2]
    L = math.sqrt(fx * fx + fy * fy + fz * fz) or 1.0
    fx, fy, fz = fx / L, fy / L, fz / L
    vx, vy, vz = pt[0] - cam[0], pt[1] - cam[1], pt[2] - cam[2]
    d = math.sqrt(vx * vx + vy * vy + vz * vz) or 1.0
    dot = (vx * fx + vy * fy + vz * fz) / d
    if dot <= 0:
        return False
    ang = math.degrees(math.acos(max(-1.0, min(1.0, dot))))
    hhalf = math.degrees(math.atan(math.tan(math.radians(fov / 2)) * ASPECT))
    return ang < hhalf * 0.92

empty, motes_only, rowsout = [], [], []
for n, b in blocks:
    k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], "
                  r"\[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)[,)]", b)
    cam = tuple(map(float, k.group(1, 2, 3)))
    look = tuple(map(float, k.group(4, 5, 6)))
    fov = float(k.group(7))
    m = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    ppl = m.group(1) if m else ""
    actors = []
    for mw in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                          r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', ppl):
        x0, x1, z0, z1 = map(float, mw.group(2, 3, 4, 5))
        actors.append(((x0 + x1) / 2, 0.95, (z0 + z1) / 2))
    for mp in re.finditer(r'(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+), \{[^{}]*\}'
                          r'(?:, \{([^{}]*)\})?\)', ppl):
        actors.append((float(mp.group(2)), 0.95 + _yof(mp.group(4)), float(mp.group(3))))
    seen = any(in_frustum(cam, look, fov, (p[0], p[1] + dy, p[2]))
               for p in actors for dy in (-0.45, 0.0, 0.55))
    prop = re.search(r'anim\("([a-z]+)\d+"', b)
    has_card = 'card("s' in b
    only_motes = (not seen) and (not has_card) and bool(prop) and prop.group(1) == "motes"
    if not seen:
        empty.append(n)
    if only_motes:
        motes_only.append(n)
    rowsout.append((n, seen, has_card, prop.group(1) if prop else "-"))

run = best = 0
best_at = []
cur = []
for n, seen, _, _ in rowsout:
    if not seen:
        cur.append(n)
        if len(cur) > best:
            best, best_at = len(cur), list(cur)
    else:
        cur = []

print("shots total                        : %d" % len(rowsout))
print("shots with NO character in frame   : %d   (target 45 or fewer)" % len(empty))
print("   of those, the six locked inserts: %d" % len(set(empty) & INSERT_SHOTS))
print("longest run of such shots          : %d   (target 2 or fewer)  %s" % (best, best_at or ""))
# The six locked inserts are replaced frame-for-frame by their own clips, so nothing the engine
# draws under them reaches the screen. They are reported but do not count against the target.
motes_live = [n for n in motes_only if n not in INSERT_SHOTS]
print("shots on dust motes alone          : %d   (target 0)  %s" % (len(motes_live), motes_live or ""))
print("   (under the locked inserts, never seen: %s)" % (sorted(set(motes_only) & INSERT_SHOTS) or "none"))
if "--list" in sys.argv:
    print("\nfigure-free shots:")
    for n in empty:
        r = rows[n]
        tag = "INSERT" if n in INSERT_SHOTS else ("card" if dict((a, c) for a, _, c, _ in rowsout)[n] else "prop")
        print("   %3d %-6s %s/%-10s %-22s %s" % (n, tag, r["set"], r["light"],
                                                 r["cam"].split(":")[0][:22], r["act"][:62]))
runs = []
cur = []
for n, seen, _, _ in rowsout:
    if not seen:
        cur.append(n)
    else:
        if len(cur) >= 3:
            runs.append(list(cur))
        cur = []
if len(cur) >= 3:
    runs.append(list(cur))
if runs:
    print("\nruns of 3 or more figure-free shots: %d" % len(runs))
    for r_ in runs:
        print("   %s" % r_)
ok = len(empty) <= 45 and best <= 2 and not motes_live
print("\nCAST DENSITY: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
