#!/usr/bin/env python3
"""motion_check.py: is the camera actually DOING anything, and anything DIFFERENT? Free, no render.

Why this gate exists (Bassem, after watching the v1 picture, 2026-12-25):
  "I feel the video is very boring. The scenes are very empty. And the camera movements and
   techniques are very poor ... the camera only does a slow zoom on characters."

He is right, and the obvious numbers do not catch it. Measured on v1's first 60 seconds:
  still time 0.0%   pushes 27.9/min   framing changes 18.3/min
Every one of those sits INSIDE the camera brief's target band, so a gate built on the brief's three
headline numbers PASSES the footage he called boring. What is wrong is not the amount of motion but
its UNIFORMITY: one move type, 29 shots out of 29, each with an identical -1.5 deg fov ramp, no
azimuth change during any shot and no roll anywhere.

So this gate leads with VARIETY and keeps the headline numbers as secondary checks.

It classifies each shot's move from the EMITTED KEYFRAMES, never from the generator's MOVES table: a
gate that reads the generator's intent is measuring the intent, not the film.

Usage: python3 -I tools/motion_check.py [web/story.js] [--first 0] [--frames 1800] [--list]
Exit 1 if any check fails.
"""
import json, math, re, sys, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# a flag's VALUE must not be mistaken for the story path: "--first 0" put "0" in args and the gate
# tried to open a file called "0".
VALUED = {"--first", "--frames"}
args, flags, skip = [], [], False
for a in sys.argv[1:]:
    if skip:
        skip = False
        continue
    if a.startswith("--"):
        flags.append(a)
        skip = a in VALUED
    else:
        args.append(a)
def flagval(name, default):
    for i, a in enumerate(sys.argv):
        if a == "--" + name and i + 1 < len(sys.argv):
            return int(sys.argv[i + 1])
    return default
SRC = args[0] if args else os.path.join(HERE, "web", "story.js")
FIRST = flagval("first", 0)
NFRAMES = flagval("frames", 1800)
LAST = FIRST + NFRAMES
FPS = 30.0

# The six locked inserts (shots 12, 16, 27, 40, 136, 168) are PLATES: their picture is replaced at
# the splice step by a separately rendered illuminated card, so what the camera does there never
# reaches the screen. Grading their move or their foreground measures a frame nobody sees - and it
# was dragging the foreground score down by three shots that cannot, by construction, have one.
# Verified against the splice working files: p03_ins16_875-948.mp4 is parchment, not the street.
sys.path.insert(0, os.path.join(HERE, "tools"))
from cards import INSERT_SHOTS

src = open(SRC).read()
i = src.index("export const SHOTS = [")
blocks = [(int(n), b) for n, b in
          re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)]

KALL = re.compile(r"K\((\d+), \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], "
                  r"\[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)(?:, ([-\d.]+))?\)")

# ---- the camera brief's bands, at 30 fps -------------------------------------------------------
BANDS = {                       # move type -> (min frames, max frames, min scale, max scale)
    "snap":   (9, 24, 2.50, 5.00),
    "reveal": (28, 40, 1.60, 3.20),
    "arc":    (40, 100, 1.00, 1.45),
    "roll":   (30, 110, 1.00, 1.40),
    "follow": (30, 110, 1.00, 1.45),
    "push":   (30, 120, 1.00, 1.30),
    "still":  (20, 140, 1.00, 1.06),
}
MAX_SHARE = 0.40        # no single move type may be more than this share of the shots
MIN_TYPES = 4           # at least this many distinct move types must appear
MIN_AZ_SHARE = 0.25     # at least this share of shots must change azimuth DURING the shot
AZ_MOVED = 5.0          # deg, what counts as an azimuth change
MAX_SAME_FOV = 0.50     # the identical fov delta may not repeat in more than this share
STILL_MAX = 0.08        # share of running time the camera may be effectively still
# brief said 70% for Shorts; 65% for the long, owner-web-chat decision 2026-12-25;
# lowered again to 60% for this film, owner-web-chat decision 2026-12-25 (round 2), after the
# "extras must not out-size the subject" fix removed the near-lens figures the measure counted.
# The 7-in-10 figure in the camera brief was measured on VERTICAL Shorts, where a foreground object
# frames a tall subject in a tall frame. This is a 16:9 long with many tight close-ups, where a
# foreground object in front of a face covers it. The owner set the bar for this film at 65% after
# seeing the pilot measure 69%. v1 measures 42%, so the check still discriminates.
FG_MIN_SHARE = 0.60     # share of shots that must carry a foreground element
FG_DEPTH = 0.62         # this much nearer the lens than the focus plane counts as foreground

# The brief asks for a foreground OBJECT, not a foreground figure, so the standing props count too.
# Coordinates are read off web/sets.js: L's candle-stands, braziers and pillars, R's well and gate
# piers, P's desk, chest and stool, B's table, crate and stool. Measuring figures alone scored the
# richest frames (a nave full of extras behind two candle-stands) as having no foreground at all.
SET_PROPS = {
    "L": [(sx * 2.6, z) for sx in (-1, 1) for z in (-3.4, -0.6, 2.2, 5.0)]
         + [(sx * 3.0, -6.0) for sx in (-1, 1)]
         + [(sx * 8.5, -7.8 + i * 2.6) for sx in (-1, 1) for i in range(7)],
    "R": [(-304.2, 0.5), (-302.9, -13.6), (-297.1, -13.6)],
    "P": [(300.0, 0.0), (303.45, -4.0), (300.0, 1.9)],
    "B": [(-600.0, 2.25), (-596.95, 2.85), (-602.7, 2.5)],
}
CAM_FLOOR = 0.08        # m, the lens may never go below this
SUBJ_CEIL = 1.85        # subject height as a share of FRAME height, at any keyframe.
                        # v1 already ran its close-ups past the frame edge - shot 4 at 184%, shot 1
                        # at 162% - and that IS this film's look, so the ceiling is v1's own biggest
                        # close-up, not 100%. What it stops is a MOVE multiplying an already-tight
                        # shot: the first v2 pass took shot 4 to 376% and shot 21 to 341%, cropping
                        # the head top and bottom. figure_check has a FLOOR and no ceiling, so
                        # nothing in the twelve existing gates measured "too big".
CAST = json.load(open(os.path.join(HERE, "web", "cast.json")))

shots = []
for n, b in blocks:
    m = re.search(r"\{ a: (\d+), b: (\d+)", b)
    if not m:
        continue
    a, bb = int(m.group(1)), int(m.group(2))
    if bb <= FIRST or a >= LAST or n in INSERT_SHOTS:
        continue
    cs = re.search(r"cam: \[(.*?)\],\n", b, re.S)
    ks = []
    for k in KALL.finditer(cs.group(1) if cs else ""):
        g = k.groups()
        ks.append((int(g[0]), tuple(map(float, g[1:4])), tuple(map(float, g[4:7])),
                   float(g[7]), float(g[8] or 0.0)))
    if not ks:
        continue
    azs, dists, fovs, rolls, ys = [], [], [], [], []
    for _f, p, l, fov, roll in ks:
        dx, dy, dz = p[0] - l[0], p[1] - l[1], p[2] - l[2]
        azs.append(math.degrees(math.atan2(dx, dz)))
        dists.append(math.sqrt(dx * dx + dy * dy + dz * dz))
        fovs.append(fov); rolls.append(abs(math.degrees(roll))); ys.append(p[1])
    for j in range(1, len(azs)):                       # unwrap, so a swing past +-180 still reads
        while azs[j] - azs[j - 1] > 180: azs[j] -= 360
        while azs[j] - azs[j - 1] < -180: azs[j] += 360
    swing = max(azs) - min(azs)
    scale = max(dists) / max(1e-6, min(dists))
    pulls = dists[-1] > dists[0]
    dfov = round(fovs[-1] - fovs[0], 1)
    roll = max(rolls)
    lookmove = math.dist(ks[0][2], ks[-1][2])
    # THE MOVE IS NOT THE SHOT. A SNAP_IN is a 9-24 frame hit inside a 58-frame shot, and a
    # PULL_REVEAL is a 30-36 frame pull inside an 82-frame one: the rest is the hold that follows.
    # Measuring the shot's length against the brief's per-move band marked six good shots as
    # out-of-band on the first run. For a scale-driven move the leg is the keyframe interval that
    # carries the biggest distance change; a continuous move (arc, roll, follow) runs the whole shot.
    leg = bb - a
    if len(ks) > 1 and scale > 1.25:
        # The leg is the SHORTEST run of keyframes that carries 80% of the whole distance change.
        # Two earlier tries both mis-measured it: one keyframe interval cut shot 1's 30-frame pull
        # down to its 13-frame tail, and the longest monotonic run stretched shot 4's 20-frame snap
        # to 58 because the 4% settle after the hit is still technically "decreasing".
        lg = [math.log(max(1e-6, d)) for d in dists]
        total = max(lg) - min(lg)
        best = None
        for j0 in range(len(ks)):
            for j1 in range(j0 + 1, len(ks)):
                if abs(lg[j1] - lg[j0]) >= 0.80 * total:
                    span = ks[j1][0] - ks[j0][0]
                    if best is None or span < best:
                        best = span
                    break
        if best:
            leg = max(1, best)
    # ---- classify from the numbers, not from the generator's table ----
    if scale < 1.03 and swing < 3.0 and roll < 1.0:
        kind = "still"
    elif scale >= 2.50 and not pulls:
        kind = "snap"
    elif scale >= 1.60 and pulls:
        kind = "reveal"
    elif swing >= 25.0:
        kind = "arc"
    elif roll >= 4.0:
        kind = "roll"
    elif swing >= 12.0 or (swing >= AZ_MOVED and lookmove > 0.40):
        # A 22 deg lateral swing is a FOLLOW, whatever the look point does. The first version of
        # this rule also required the look point to TRANSLATE more than 0.40 m, so five shots that
        # arc 22 deg around a fixed subject were counted as "a slow push" - the very thing the gate
        # exists to count. v1 still classifies as push throughout: its swing is 0.0 deg everywhere.
        kind = "follow"
    else:
        kind = "push"
    # A FOREGROUND ELEMENT is anything standing between the lens and the subject: a drawn blocker,
    # or - what the pilot actually uses - a crowd figure well in front of the focus plane. Measuring
    # only the drawn blocker would have scored the richest frames as having no foreground at all.
    near = False
    fpts = [(float(m2.group(1)), float(m2.group(2)))
            for m2 in re.finditer(r'(?:^|[^a-zA-Z])(?:P|X)\(f, "\w+", ([-\d.]+), ([-\d.]+)', b)]
    sm = re.search(r'set: "(\w+)"', b)
    fpts += SET_PROPS.get(sm.group(1) if sm else "", [])
    for (_f2, p2, l2, _fov2, _r2) in ks:
        fd = math.dist(p2, l2)
        for (ax, az) in fpts:
            if math.hypot(ax - p2[0], az - p2[2]) <= FG_DEPTH * fd:
                near = True
                break
        if near:
            break
    subj = 0.0
    for (_f3, p3, _l3, fov3, _r3) in ks:
        for m3 in re.finditer(r'(?:^|[^a-zA-Z])(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+)', b):
            sc3 = CAST.get(m3.group(1), {}).get("scale", 1.0)
            d3 = math.dist(p3, (float(m3.group(2)), 0.90, float(m3.group(3))))
            vis3 = 2 * d3 * math.tan(math.radians(fov3 / 2))
            subj = max(subj, 1.75 * sc3 / max(0.1, vis3))
    shots.append(dict(n=n, a=a, b=bb, kind=kind, swing=swing, scale=scale, dfov=dfov, subj=subj,
                      roll=roll, ymin=min(ys), nk=len(ks), leg=leg,
                      fg=near or bool(re.search(r'anim\("fg\d+"', b))))

if not shots:
    print("MOTION CHECK: no shots in the range -- nothing measured"); sys.exit(1)

N = len(shots)
from collections import Counter
kinds = Counter(s["kind"] for s in shots)
fovs = Counter(s["dfov"] for s in shots)
az_moved = sum(1 for s in shots if s["swing"] >= AZ_MOVED)
fg = sum(1 for s in shots if s["fg"])
still_frames = sum(s["b"] - s["a"] for s in shots if s["kind"] == "still")
span = max(s["b"] for s in shots) - min(s["a"] for s in shots)
cuts = N / max(1e-6, span / FPS / 60.0)
offband = [(s["n"], s["kind"], s["leg"], round(s["scale"], 2)) for s in shots
           if s["kind"] in BANDS and not (BANDS[s["kind"]][0] <= s["leg"] <= BANDS[s["kind"]][1]
                                          and BANDS[s["kind"]][2] - 0.005 <= s["scale"] <= BANDS[s["kind"]][3])]
low = [(s["n"], round(s["ymin"], 2)) for s in shots if s["ymin"] < CAM_FLOOR]
over = [(s["n"], round(100 * s["subj"])) for s in shots if s["subj"] > SUBJ_CEIL + 0.005]

top_kind, top_n = kinds.most_common(1)[0]
top_fov, top_fov_n = fovs.most_common(1)[0]

checks = [
    ("1 move-type variety: no type over %d%%" % (MAX_SHARE * 100),
     top_n <= MAX_SHARE * N, "%s is %d of %d (%.0f%%)" % (top_kind, top_n, N, 100.0 * top_n / N)),
    ("1 move-type variety: at least %d types" % MIN_TYPES,
     len(kinds) >= MIN_TYPES, "%d distinct: %s" % (len(kinds), ", ".join("%s %d" % kv for kv in kinds.most_common()))),
    ("2 per-move conformance to the brief's bands",
     not offband, "all %d inside" % N if not offband else "%d outside: %s" % (len(offband), offband[:6])),
    ("3 intra-shot azimuth in at least %d%% of shots" % (MIN_AZ_SHARE * 100),
     az_moved >= MIN_AZ_SHARE * N, "%d of %d (%.0f%%) swing at least %.0f deg" % (az_moved, N, 100.0 * az_moved / N, AZ_MOVED)),
    ("4 fov-ramp uniqueness: same delta under %d%%" % (MAX_SAME_FOV * 100),
     top_fov_n <= MAX_SAME_FOV * N, "%+.1f deg repeats %d of %d (%.0f%%)" % (top_fov, top_fov_n, N, 100.0 * top_fov_n / N)),
    ("5 still time at most %d%%" % (STILL_MAX * 100),
     still_frames <= STILL_MAX * span, "%.1f%% of %d frames" % (100.0 * still_frames / max(1, span), span)),
    ("5 framing changes 17-30 a minute",
     17.0 <= cuts <= 30.0, "%.1f a minute" % cuts),
    ("5 foreground element in at least %d%% of shots" % (FG_MIN_SHARE * 100),
     fg >= FG_MIN_SHARE * N, "%d of %d (%.0f%%)" % (fg, N, 100.0 * fg / N)),
    ("6 subject never over %d%% of frame height" % (SUBJ_CEIL * 100),
     not over, "biggest %.0f%%" % (100 * max((s["subj"] for s in shots), default=0)) if not over else "%s" % over[:6]),
    ("5 lens never below %.0f cm" % (CAM_FLOOR * 100),
     not low, "lowest %.2f m" % min(s["ymin"] for s in shots) if not low else "%s" % low[:6]),
]

if "--list" in flags:
    print("%4s %6s %5s %5s %-7s %8s %6s %6s %5s %3s %3s" %
          ("shot", "a", "len", "leg", "kind", "swingdeg", "scale", "dfov", "roll", "K", "fg"))
    for s in shots:
        print("%4d %6d %5d %5d %-7s %8.1f %6.2f %+6.1f %5.1f %3d %3s" %
              (s["n"], s["a"], s["b"] - s["a"], s["leg"], s["kind"], s["swing"], s["scale"],
               s["dfov"], s["roll"], s["nk"], "y" if s["fg"] else "-"))
    print()

print("motion_check on %s, frames %d-%d: %d shots" % (os.path.basename(SRC), FIRST, LAST - 1, N))
bad = 0
for name, ok, detail in checks:
    print("  %-4s %-52s %s" % ("PASS" if ok else "FAIL", name, detail))
    bad += 0 if ok else 1
print("MOTION CHECK: " + ("PASS" if not bad else "FAIL (%d checks)" % bad))
sys.exit(0 if not bad else 1)
