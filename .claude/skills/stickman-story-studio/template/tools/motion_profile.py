#!/usr/bin/env python3
"""Why the benchmark's camera-move and scene-change numbers barely move between v1 and v2.

The benchmark reports MEDIANS. A median hides a distribution: if most frames are slow, adding a few
fast ones does not move it. This prints the whole distribution, and counts the real cuts against the
ones the histogram test actually detects.
"""
import sys, numpy as np, cv2
W, H = 640, 360
mag, chg, hd = [], [], [0.0]
hist, prev = [], None
c = cv2.VideoCapture(sys.argv[1])
while True:
    ok, f = c.read()
    if not ok: break
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1, 2], None, [12, 4, 4], [0, 180, 0, 256, 0, 256])
    cv2.normalize(h, h, 1, 0, cv2.NORM_L1)
    if prev is not None:
        d = cv2.absdiff(g, prev); chg.append((d > 18).mean())
        hd.append(cv2.compareHist(hist[-1], h, cv2.HISTCMP_BHATTACHARYYA))
        mv = 0.0
        p = cv2.goodFeaturesToTrack(prev, 250, 0.01, 7)
        if p is not None and len(p) > 8:
            q, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p, None, winSize=(21, 21), maxLevel=3)
            A, B = p[st == 1], q[st == 1]
            if len(A) > 8:
                M, _ = cv2.estimateAffinePartial2D(A, B, ransacReprojThreshold=1.0)
                if M is not None:
                    nx = M[0, 0] * (W / 2) + M[0, 1] * (H / 2) + M[0, 2]
                    ny = M[1, 0] * (W / 2) + M[1, 1] * (H / 2) + M[1, 2]
                    mv = np.hypot(nx - W / 2, ny - H / 2) + abs(np.hypot(M[0, 0], M[1, 0]) - 1) * (W / 2)
        mag.append(mv)
    hist.append(h); prev = g
mag = np.array(mag); chg = 100 * np.array(chg); hd = np.array(hd)
print("camera move px/frame   p25 %.2f  MEDIAN %.2f  p75 %.2f  p90 %.2f  max %.2f"
      % tuple(np.percentile(mag, [25, 50, 75, 90]).tolist() + [mag.max()]))
print("                       frames at or above the 1.8 target: %.0f%%" % (100 * (mag >= 1.8).mean()))
print("picture change %%/frame p25 %.1f  MEDIAN %.1f  p75 %.1f  p90 %.1f"
      % tuple(np.percentile(chg, [25, 50, 75, 90])))
print("                       frames at or above the 12%% target: %.0f%%" % (100 * (chg >= 12).mean()))
det = sum(1 for k in range(1, len(hd)) if hd[k] > 0.30)
print("histogram cut detections at the benchmark's 0.30 threshold: %d" % det)
print("histogram distance at a cut   p50 %.3f  p90 %.3f  max %.3f" % tuple(np.percentile(hd[1:], [50, 90, 100])))
