#!/usr/bin/env python3
"""LIGHTING POP GATE - a global brightness/saturation step INSIDE a shot.

What it catches, and why it exists. world.js freezes the sun per shot:

    if (!this._sun || this._sunKey !== S.sunKey) { this._sun = this.sunDir(cam, ...); }

sunDir() derives the sun FROM THE CAMERA, and `this._sun` is empty at the start of every render
process. So the sun is frozen from the first frame of whatever SHARD is being rendered, not of the
shot. When a shard boundary lands mid-shot, the sun direction changes there and the whole picture
jumps. The owner saw one of these at 0:34-0:36 of the pilot and reported it as "the shadow on the
ground flickers"; it is not a shadow, it is the entire frame.

Proved by rendering frame 1079 three ways:
    shard starting at 1031 (shot 18's first frame) -> mean 126.25  sat 79.65
    shard starting at 1079 (mid-shot)              -> mean 112.85  sat 68.05
    the value in out/pilot/spliced.mp4             -> mean 126.39  sat 78.13
so the clip's shard boundary is at 1080 and frames 1080-1085 are the wrong ones.

A step at a CUT is normal and ignored - the picture is supposed to change there. Only steps strictly
inside a shot are faults.

  python3 -I tools/light_pop.py VIDEO [--story web/story.js] [--first 0] [--list]

exit 0 = clean, exit 1 = at least one in-shot lighting pop.
"""
import math, os, re, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Thresholds. Measured on the pilot clip: in-shot frame-to-frame steps sit far below these, while the
# shard-boundary pop at 1080 is 13.78 luma / 11.85 saturation. See --list for the real distribution.
STEP_LUMA = 4.0
STEP_SAT  = 4.0
MV_MAX    = 10.0       # px/frame. A lighting pop happens while the CAMERA BARELY MOVED - the light
                       # changed, the framing did not. A fast camera move also steps the mean luma,
                       # and it is not a fault. Measured with benchmark169's own optical-flow
                       # statistic: the real shard pop at frame 1080 moved 3.45 px and the keyhole
                       # step at 836 moved 1.11, while shot 1's snap moved 64.31 and shot 4's 28.08 -
                       # an order of magnitude apart, so the threshold is not delicate.
                       # (A |mean|/std uniformity test was tried first and does NOT separate them:
                       # 0.349 for the real pop against 0.300 for shot 4's move.)
EDGE      = 2          # frames either side of a shot boundary that are exempt (the cut itself)
HOLD      = 5          # a pop must be SUSTAINED: compare the median of HOLD frames either side.
                       # Without this the gate also fires on content jitter - shot 21 around frame
                       # 1255 swings +-2 luma and +-4 saturation frame to frame (a flame and a moving
                       # crowd) without ever changing level. A lighting pop steps and STAYS stepped.


def shot_starts(src, first=0):
    """First frame of every shot, from story.js."""
    s = open(src).read()
    i = s.index("export const SHOTS = [")
    out = []
    for m in re.finditer(r"\{ a: (\d+), b: (\d+)", s[i:]):
        out.append(int(m.group(1)) - first)
    return sorted(set(out))


def scan(video, starts):
    c = cv2.VideoCapture(video)
    if not c.isOpened():
        print("cannot open %s" % video); sys.exit(2)
    L, S, MV = [], [], [0.0]
    prev = None
    while True:
        ok, f = c.read()
        if not ok: break
        f = cv2.resize(f, (640, 360), interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        L.append(float(g.mean()))
        S.append(float(hsv[..., 1].mean()))
        if prev is not None:
            # how far the picture itself moved, by benchmark169's own statistic
            mv = 0.0
            pts = cv2.goodFeaturesToTrack(prev, 250, 0.01, 7)
            if pts is not None and len(pts) > 8:
                q, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, winSize=(21, 21), maxLevel=3)
                A, B = pts[st == 1], q[st == 1]
                if len(A) > 8:
                    M, _ = cv2.estimateAffinePartial2D(A, B, ransacReprojThreshold=1.0)
                    if M is not None:
                        nx = M[0, 0] * 320 + M[0, 1] * 180 + M[0, 2]
                        ny = M[1, 0] * 320 + M[1, 1] * 180 + M[1, 2]
                        mv = float(np.hypot(nx - 320, ny - 180) + abs(np.hypot(M[0, 0], M[1, 0]) - 1) * 320)
            MV.append(mv)
        prev = g
    c.release()
    hits, rows = [], []
    sset = set()
    for a in starts:
        for d in range(-EDGE, EDGE + 1):
            sset.add(a + d)
    for f in range(1, len(L)):
        dl, ds = abs(L[f] - L[f - 1]), abs(S[f] - S[f - 1])
        rows.append((f, dl, ds, f in sset))
        if f in sset:
            continue
        if dl <= STEP_LUMA and ds <= STEP_SAT:
            continue
        a0, a1 = max(0, f - HOLD), f
        b0, b1 = f, min(len(L), f + HOLD)
        if b1 - b0 < 2 or a1 - a0 < 2:
            continue
        bl, al = float(np.median(L[a0:a1])), float(np.median(L[b0:b1]))
        bs, as_ = float(np.median(S[a0:a1])), float(np.median(S[b0:b1]))
        if not (abs(al - bl) > STEP_LUMA or abs(as_ - bs) > STEP_SAT):
            continue
        if MV[f] > MV_MAX:
            continue                       # the picture moved; the light did not
        hits.append((f, bl, al, bs, as_))
    return L, S, hits, rows


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__); sys.exit(2)
    video = args[0]
    def flag(name, d):
        return sys.argv[sys.argv.index("--" + name) + 1] if "--" + name in sys.argv else d
    story = flag("story", os.path.join(HERE, "web", "story.js"))
    first = int(flag("first", 0))
    starts = shot_starts(story, first)
    L, S, hits, rows = scan(video, starts)
    inshot = [r for r in rows if not r[3]]
    print("lighting-pop gate: %d frames, %d shots, %d in-shot frame steps examined"
          % (len(L), len(starts), len(inshot)))
    if inshot:
        dl = sorted(r[1] for r in inshot); ds = sorted(r[2] for r in inshot)
        q = lambda v, p: v[min(len(v) - 1, int(len(v) * p))]
        print("   in-shot luma step   median %.3f  p99 %.3f  max %.2f" % (q(dl,.5), q(dl,.99), dl[-1]))
        print("   in-shot sat  step   median %.3f  p99 %.3f  max %.2f" % (q(ds,.5), q(ds,.99), ds[-1]))
    print("   thresholds: luma %.1f, saturation %.1f, %d frames either side of a cut exempt"
          % (STEP_LUMA, STEP_SAT, EDGE))
    if "--list" in sys.argv:
        for f, dl, ds, cut in rows:
            if dl > 1.0 or ds > 1.0:
                print("   f%-6d luma %+7.2f  sat %+7.2f  %s" % (f, dl, ds, "at a cut" if cut else ""))
    if hits:
        print("\nIN-SHOT LIGHTING POPS: %d" % len(hits))
        for f, l0, l1, s0, s1 in hits:
            print("   frame %-6d luma %6.2f -> %6.2f   saturation %6.2f -> %6.2f  (medians of %d "
                  "frames either side)" % (f, l0, l1, s0, s1, HOLD))
        print("\nLIGHTING POP: FAIL")
        sys.exit(1)
    print("\nLIGHTING POP: PASS")
