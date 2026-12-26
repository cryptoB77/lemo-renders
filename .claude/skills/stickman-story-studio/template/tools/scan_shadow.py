#!/usr/bin/env python3
"""Find shadow flicker: a dark region that changes a lot between consecutive frames while the
camera barely moves (owner's bug 7: "the shadow on the ground flickers, and a shadow on a building
suddenly appears").

Camera movement changes everything, so it has to be separated out. The test looks only at pixels
that got DARKER or LIGHTER by a large amount while the frame as a whole barely changed.
"""
import os, sys, numpy as np
from PIL import Image

SRC = sys.argv[1] if len(sys.argv) > 1 else "out/scan"
files = sorted(f for f in os.listdir(SRC) if f.endswith(".jpg"))
prev = None
rows = []
for i, fn in enumerate(files):
    a = np.asarray(Image.open(os.path.join(SRC, fn)).convert("L"), dtype=np.int16)
    if prev is not None:
        d = a - prev
        moved = (np.abs(d) > 10).mean()               # how much of the frame changed at all
        dark = (d < -26).mean()                       # pixels that suddenly got much darker
        light = (d > 26).mean()                       # ...and much lighter
        rows.append((i, moved, dark, light))
    prev = a
rows = np.array([(r[0], r[1], r[2], r[3]) for r in rows])
print("frame pairs: %d" % len(rows))
# a shadow pop: a big dark/light swing while the frame as a whole is quiet
# Camera movement darkens and lightens the frame in EQUAL measure - edges shift, some pixels go
# down, as many go up. A first pass without this test flagged 709 of 1799 pairs, nearly all of them
# just the camera moving. A real shadow pop is ASYMMETRIC: a region goes dark with nothing going
# light to match it. Shot cuts are excluded; a cut changes everything by design.
import json as _json
_rows = _json.load(open("plan.json"))
CUTS = set()
for _r in _rows:
    for _k in range(-2, 3):
        CUTS.add(_r["a"] + _k)
def _asym(r):
    tot = r[2] + r[3]
    return 0.0 if tot <= 0 else abs(r[2] - r[3]) / tot
hits = [r for r in rows
        if max(r[2], r[3]) > 0.010 and r[1] < 0.18 and _asym(r) > 0.55 and int(r[0]) not in CUTS]
print("shadow pops (asymmetric swing, quiet frame, not a cut): %d" % len(hits))
runs = []
for h in hits:
    if runs and h[0] - runs[-1][-1][0] <= 2:
        runs[-1].append(h)
    else:
        runs.append([h])
for r in runs[:14]:
    print("   frames %4d-%4d (%5.2f-%5.2f s)  darker %.1f%%  lighter %.1f%%  frame moved %.1f%%"
          % (r[0][0], r[-1][0], r[0][0] / 30.0, r[-1][0] / 30.0,
             100 * max(x[2] for x in r), 100 * max(x[3] for x in r), 100 * max(x[1] for x in r)))
