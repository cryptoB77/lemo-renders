#!/usr/bin/env python3
"""Find a thin dark line that crosses the whole picture (owner's bug 5).

A first version counted "dark pixel with brighter pixels either side" and flagged 1372 of 1800
frames - it was matching the film's own INK OUTLINES, which are exactly that. Every character and
prop in this film is outlined, so thinness and darkness alone prove nothing.

What distinguishes the artefact is that it is STRAIGHT and spans the frame. So: build the thin-dark
mask, then fit lines to it (RANSAC over row/column samples) and only report a frame when one line
collects inliers across most of the height.
"""
import os, sys, numpy as np
from PIL import Image

SRC = sys.argv[1] if len(sys.argv) > 1 else "out/scan"
GAP, DARK, LIFT = 4, 80, 40
SPAN = 0.62        # a line must touch this share of the rows
TOL = 2.0          # px either side of the fitted line
TRIES = 260

rng = np.random.default_rng(7)
# the three locked insert cards carry a decorative vertical margin rule, which IS a full-height
# straight dark line and is not a defect; their spans are skipped.
INSERTS = [(623, 670), (875, 948), (1645, 1703)]
files = sorted(f for f in os.listdir(SRC) if f.endswith(".jpg"))
hits = []
for i, fn in enumerate(files):
    if any(a0 <= i <= b0 for a0, b0 in INSERTS):
        continue
    a = np.asarray(Image.open(os.path.join(SRC, fn)).convert("L"), dtype=np.int16)
    h, w = a.shape
    core, left, right = a[:, GAP:w - GAP], a[:, 0:w - 2 * GAP], a[:, 2 * GAP:w]
    thin = (core <= DARK) & (left - core >= LIFT) & (right - core >= LIFT)
    ys, xs = np.nonzero(thin)
    if len(ys) < h * SPAN:
        continue
    xs = xs + GAP
    best = 0.0; bestline = None
    top = np.nonzero(ys < h * 0.25)[0]
    bot = np.nonzero(ys > h * 0.75)[0]
    if len(top) < 5 or len(bot) < 5:
        continue
    for _ in range(TRIES):
        p = top[rng.integers(len(top))]; q = bot[rng.integers(len(bot))]
        dy = ys[q] - ys[p]
        if dy < h * 0.5:
            continue
        slope = (xs[q] - xs[p]) / float(dy)
        pred = xs[p] + slope * (ys - ys[p])
        inl = np.abs(xs - pred) <= TOL
        cover = len(np.unique(ys[inl])) / float(h)
        if cover > best:
            best, bestline = cover, (float(xs[p]), float(ys[p]), float(slope))
    if best >= SPAN:
        ang = np.degrees(np.arctan(bestline[2]))
        hits.append((i, best, ang))
print("frames scanned: %d   full-height straight dark lines: %d" % (len(files), len(hits)))
runs = []
for hgt in hits:
    if runs and hgt[0] - runs[-1][-1][0] <= 3:
        runs[-1].append(hgt)
    else:
        runs.append([hgt])
for r in runs:
    print("  frames %4d-%4d  (%5.2f-%5.2f s)  covers %.0f%% of height  tilt %.1f deg"
          % (r[0][0], r[-1][0], r[0][0] / 30.0, r[-1][0] / 30.0,
             100 * max(x[1] for x in r), np.mean([x[2] for x in r])))
