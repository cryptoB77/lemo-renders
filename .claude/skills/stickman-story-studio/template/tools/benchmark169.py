#!/usr/bin/env python3
"""Rick's Clips benchmark, adapted to this film's 16:9 frame.

Adapted from cadaver/LOOP/rick-benchmark.py, which the web chat committed. That script was written
for VERTICAL Shorts: it works at 360x640 and masks out a subtitle band at 66-75.5% of the height,
because a Short's burnt-in captions would otherwise count as "picture changing". This film is 16:9
and has no burnt-in captions, so the frame is 640x360 and the mask is removed - every pixel counts.

Nothing else is changed: the same histogram distance for cuts, the same Lucas-Kanade optical flow
for camera movement, the same thresholds and the same targets. "px/frame @360w" keeps its name but
is now measured on a 640-wide frame, so it is NOT comparable to a Short's number - only v1 against
v2 on the same footage is.

Usage: python3 -I tools/benchmark169.py video.mp4 [--words N]
"""

import sys, argparse, numpy as np, cv2
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--words", type=int); ap.add_argument("--voice"); ap.add_argument("--music")
a = ap.parse_args()
W, H = 640, 360
# no subtitle band in a 16:9 long: the whole frame is measured
m = np.ones((H, W), np.uint8) * 255; keep = m > 0
c = cv2.VideoCapture(a.video); fps = c.get(cv2.CAP_PROP_FPS) or 30
prev = None; hist = []; small = []; mag = []; chg = []; sat = []; edge = []; hd = [0]; diff = [0]
while True:
    ok, f = c.read()
    if not ok: break
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1, 2], m, [12, 4, 4], [0, 180, 0, 256, 0, 256]); cv2.normalize(h, h, 1, 0, cv2.NORM_L1)
    sat.append(hsv[..., 1][keep].mean()); edge.append((cv2.Canny(g, 60, 150)[keep] > 0).mean())
    small.append(cv2.resize(g, (80, 45), interpolation=cv2.INTER_AREA).astype(np.int16))
    if prev is not None:
        d = cv2.absdiff(g, prev); chg.append((d[keep] > 18).mean()); diff.append(d[keep].mean())
        hd.append(cv2.compareHist(hist[-1], h, cv2.HISTCMP_BHATTACHARYYA)); mv = 0.0
        p = cv2.goodFeaturesToTrack(prev, 250, 0.01, 7, mask=m)
        if p is not None and len(p) > 8:
            q, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p, None, winSize=(21, 21), maxLevel=3)
            A, B = p[st == 1], q[st == 1]
            if len(A) > 8:
                M, _ = cv2.estimateAffinePartial2D(A, B, ransacReprojThreshold=1.0)
                if M is not None:
                    nx = M[0, 0] * (W / 2) + M[0, 1] * (H / 2) + M[0, 2]; ny = M[1, 0] * (W / 2) + M[1, 1] * (H / 2) + M[1, 2]
                    mv = np.hypot(nx - W / 2, ny - H / 2) + abs(np.hypot(M[0, 0], M[1, 0]) - 1) * (W / 2)
        mag.append(mv)
    hist.append(h); prev = g
n = len(hist); dur = n / fps
wd = [cv2.compareHist(hist[max(0, k - 6)], hist[min(n - 1, k + 6)], cv2.HISTCMP_BHATTACHARYYA) for k in range(n)]
hard = []
for k in range(1, n):
    if hd[k] > 0.30 and diff[k] > 18 and (not hard or k - hard[-1] > 8): hard.append(k)
soft = []; k = 0
while k < n:
    if wd[k] > 0.40:
        j = k
        while j < n and wd[j] > 0.40: j += 1
        pk = k + int(np.argmax(wd[k:j]))
        if not any(abs(pk - h_) <= 12 for h_ in hard): soft.append(pk)
        k = j
    else: k += 1
alike = [np.mean(np.abs(small[k] - small[k - 30]) > 20) for k in range(30, n, 15)]
rows = []
def chk(name, val, ok, target): rows.append(("PASS" if ok else "FAIL", name, val, target))
x = dur / (len(hard) + len(soft) + 1); chk("seconds per scene change", f"{x:.1f}", x <= 2.55, "<= 2.5 (theirs 1.8-2.5)")
x = float(np.median(mag)); chk("camera move px/frame @640w", f"{x:.2f}", x >= 1.8, ">= 1.8 (theirs 1.8-4.5)")
x = 100 * float(np.median(chg)); chk("% picture changing per frame", f"{x:.1f}", x >= 11.5, ">= 12 (theirs 12-16)")
x = 100 * float(np.mean(np.array(alike) < 0.15)); chk("% time nearly same 1 s later", f"{x:.0f}", x <= 3.4, "<= 3 (theirs 0-3)")
x = 100 * float(np.mean(edge)); chk("% edge detail", f"{x:.1f}", x >= 7.9, ">= 8 (theirs 8-10)")
x = float(np.mean(sat)); chk("saturation 0-255", f"{x:.0f}", 82 <= x <= 126, "83-124")
if a.words: x = a.words / dur; chk("words per second", f"{x:.2f}", 3.3 <= x <= 3.75, "3.34-3.74")
if a.voice or a.music:
    import librosa
    db = lambda y: 20 * np.log10(librosa.feature.rms(y=y, frame_length=2204, hop_length=1102)[0] + 1e-9)
    rms = lambda y: 20 * np.log10(max(np.sqrt(np.mean(y ** 2)), 1e-9))
if a.voice:
    v = db(librosa.load(a.voice, sr=22050)[0]); act = np.where(v > -32)[0]
    gaps = np.diff(act) - 1; x = int((gaps * 0.05 > 0.6).sum()); chk("voice pauses over 0.6 s", str(x), x <= 1, "0-1")
if a.music:
    y = librosa.load(a.music, sr=22050)[0]; e = db(y)
    x = 100 * float((e > -45).sum()) / (dur / 0.05); chk("% time music audible", f"{min(x,100):.0f}", x >= 90, ">= 91 (theirs 91-99); give the music track AS MIXED")
    if a.voice:
        x = rms(librosa.load(a.voice, sr=22050)[0]) - rms(y); chk("voice minus music dB", f"{x:.0f}", 13 <= x <= 18, "14-17")
for r in rows: print("%-4s %-32s %-8s target %s" % r)
bad = sum(r[0] == "FAIL" for r in rows)
print("Not measured here (reviewer counts them): places >= 10, snap zooms, pull-back reveals, fly-throughs, follow shot, costumes.")
print(f"RESULT: {'FAIL' if bad else 'PASS'} ({bad} FAIL of {len(rows)})")
sys.exit(1 if bad else 0)
