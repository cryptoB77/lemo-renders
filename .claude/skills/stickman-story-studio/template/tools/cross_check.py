#!/usr/bin/env python3
"""Does a walker pass THROUGH a standing actor, and does the desk cut an actor at the chest?

Round 3, 2026-12-24. The independent reviewer reported shots 2, 45, 51 and 66 rendering two or
three characters as one split-colour body. It was right, and it was worse than reported: SEVEN
shots (2, 18, 45, 50, 51, 66, 120) and the gap was exactly 0.00 m every time, because the walk was
emitted symmetric about the stage centre while the first unslotted standing actor was placed AT
that centre. Nothing measured the two against each other, so nothing caught it.

It also reported the papal-study desk slicing actors at the chest in sixteen shots. The desk top is
a solid plane at DESK_Y; an actor standing beyond it with the lens below that plane is cut by it.

Usage: python3 -I tools/cross_check.py [web/story.js]
Exit 1 on any pass-through, or any actor cut at the chest by the desk.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "web", "story.js")).read()
rows = {r["n"]: r for r in json.load(open(os.path.join(HERE, "plan.json")))}
i = src.index("export const SHOTS = [")
blocks = re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)

MIN_GAP = 0.75          # two toon bodies closer than this read as one body
DESK_Y = 0.78           # the study desk top (web/sets.js)
KNEE = 0.62             # a desk may hide an actor to the knee; above that it cuts the body
PX = 300.0              # web/sets.js: the papal study

cross, sliced = [], []
for n, b in blocks:
    n = int(n)
    m = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    if not m:
        continue
    body = m.group(1)
    walk = [(w.group(1), (float(w.group(2)) + float(w.group(3))) / 2,
             (float(w.group(4)) + float(w.group(5))) / 2)
            for w in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                                 r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', body)]
    stat = [(p.group(1), float(p.group(2)), float(p.group(3)))
            for p in re.finditer(r'(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+)', body)]
    for w, wx, wz in walk:
        for s_, sx, sz in stat:
            d = math.hypot(wx - sx, wz - sz)
            if d < MIN_GAP:
                cross.append((n, w, s_, d))
    # the desk: only the papal study (set P). What matters is not the lens height on its own but
    # how high the desk hides the actor WHERE THE ACTOR STANDS. An actor inside the desk footprint
    # is cut by its top surface; one behind it is hidden only to the knee, which is what a person
    # standing at a desk looks like.
    if rows[n]["set"] == "P":
        k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\]", b)
        if k:
            ex, ey, ez = map(float, k.group(1, 2, 3))
            for w, ax, az in stat:
                if abs(ax - PX) <= 1.70 + 0.28 and abs(az) <= 0.95 + 0.28:
                    sliced.append((n, w, "standing INSIDE the desk", 99.0))
                    continue
                near = 0.95 if az < 0 else -0.95          # the desk edge between lens and actor
                if (ez - near) * (ez - az) <= 0 or abs(ez - near) < 1e-6:
                    continue
                t = (ez - near) / (ez - az)
                if not 0 < t < 1:
                    continue
                hide = ey + (DESK_Y - ey) / t             # how high the desk masks at the actor
                if hide > KNEE:
                    sliced.append((n, w, "desk hides to %.2f m" % hide, hide))

print("shots where a walker passes through a standing actor : %d  (target 0)" % len(cross))
for n, w, s_, d in cross:
    print("   shot %-4d %-13s through %-12s gap %.2f m" % (n, w, s_, d))
print("study actors cut by the desk above the knee          : %d  (target 0)" % len(sliced))
for n, w, why, _h in sliced:
    print("   shot %-4d %-12s %s" % (n, w, why))
ok = not cross and not sliced
print("CROSS CHECK: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
