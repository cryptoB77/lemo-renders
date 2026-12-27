#!/usr/bin/env python3
"""Same frames, 1 worker vs N workers, must come out the same. Catches state a render page keeps from
"the first frame it saw" (the 2026-12-27 shadow flicker). Render the SAME moving, daylight stretch twice:
  node render.mjs out/w1 "A-B" --workers 1      node render.mjs out/w2 "A-B" --workers 2
  python3 -I tools/worker_same.py out/w1 out/w2
"""
import os, sys
import numpy as np
from PIL import Image

one, many = sys.argv[1], sys.argv[2]
names = sorted(n for n in os.listdir(one) if n.startswith("f_") and n.endswith(".jpg"))
missing = [n for n in names if not os.path.exists(os.path.join(many, n))]
if len(names) < 12 or missing:
    print("WORKER SAME: FAIL - need at least 12 frames present in both folders (got %d, %d missing)" % (len(names), len(missing)))
    sys.exit(2)
bad = []
for n in names:
    a, b = (np.asarray(Image.open(os.path.join(d, n)).convert("L"), dtype=np.int16) for d in (one, many))
    share = float((np.abs(a - b) > 15).mean())
    if share > 0.0005:
        bad.append((n, share))
print("WORKER SAME: %d frames compared, %d differ" % (len(names), len(bad)))
if bad:
    print("FAIL: " + ", ".join("%s %.2f%%" % (n, s * 100) for n, s in bad[:8]))
    sys.exit(1)
print("PASS")
