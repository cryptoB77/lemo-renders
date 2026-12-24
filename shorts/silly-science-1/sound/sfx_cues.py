"""silly-science-1 · C11 sound effects cue sheet (sound-from-motion, synth engine, $0: everything synthesised, no recordings).
Times come from the animation's own frames (story.ts B and acting7.ts ramps): contact frame / 30, never typed seconds.
Edit EVENTS and re-run when picture timing moves:  python3 -I sound/sfx_cues.py > sound/cues.json
Owner rules: no music (O74); a clear hit on each of Haru's arm raises (O76); nothing that sounds like a voice; effects 6-12 dB under the voice."""
import json, sys
FPS = 30
# fix round 2026-12-24 F4: the film 1.12x faster; every cue time (and length) is divided by the speed. python3 -I sound/sfx_cues.py 1.12
SPEED = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
# (id, kind, contact frame, x px, y px, w px, h px, extra)
EVENTS = [
    ("pour",       "air",    6,    540, 1150, 300, 500, {"dur": 1.4, "gain": 2}),    # row 1: the stream onto the sand
    ("gasp_jolt",  "thud",   96,   540, 1100, 500, 300, {"gain": -8}),                # row 2: the crew jolt back (no voice)
    ("drink",      "air",    150,  540, 1300, 200, 200, {"dur": 0.5, "gain": -2}),    # row 3: the sand drinks it
    ("lick_tick",  "tick",   205,  480, 700,  80, 80,   {"gain": -6}),                # row 4: tongue on the empty jug
    ("sunset_air", "air",    300,  540, 500, 900, 400,  {"dur": 1.2, "gain": -16}),   # row 5: low sun, a soft swell
    ("stir1",      "tick",   452,  600, 1500, 80, 80,   {"gain": -8}),                # row 7: reed in the sand
    ("stir2",      "tick",   466,  600, 1500, 80, 80,   {"gain": -9}),
    ("men_1",      "thud",   630,  640, 400,  300, 300, {"gain": -2}),                # O76: one finger up on "men"
    ("men_2",      "thud",   663,  540, 450,  700, 400, {"gain": 0}),                 # O76: both arms up and out
    ("flex",       "impact", 755,  540, 600,  900, 900, {"gain": -2}),                # O76: the flex (the strongest accent of the first half)
    ("collar",     "whoosh", 806,  700, 700,  300, 200, {"dur": 0.3, "gain": -6}),    # the collar flies ...
    ("collar_hit", "pop",    815,  540, 800,  200, 200, {"gain": -4}),                # ... and hits the donkey
    ("grab",       "thud",   872,  540, 1300, 600, 300, {"gain": -8}),                # row 15: the crew grab the rope
    ("dig1",       "thud",   905,  540, 1500, 900, 400, {"gain": -6}),                # the sledge digs in, three heaves
    ("dig2",       "thud",   935,  540, 1500, 900, 400, {"gain": -7}),
    ("dig3",       "thud",   962,  540, 1500, 900, 400, {"gain": -6}),
    ("mound",      "air",    965,  540, 1200, 900, 700, {"dur": 1.6, "gain": -12}),   # the sand mountain grows
    ("flag",       "tick",   1076, 540, 600,  80, 80,   {"gain": -4}),                # the donkey plants the flag on top
    ("snap",       "zip",    1140, 540, 900,  900, 200, {"gain": -2}),                # the rope snaps ...
    ("snap_hit",   "impact", 1142, 540, 900,  900, 600, {"gain": -4}),
    ("fall1",      "land",   1197, 300, 1300, 500, 300, {"gain": -10}),                # ... and everyone falls flat
    ("fall2",      "land",   1200, 700, 1350, 500, 300, {"gain": -12}),
    ("fall3",      "land",   1204, 500, 1400, 600, 300, {"gain": -11}),
    ("wet",        "air",    1285, 540, 1300, 300, 400, {"dur": 0.8, "gain": -12}),   # row 21: water on the sand ahead
    ("glide",      "whoosh", 1400, 540, 1100, 900, 400, {"dur": 1.4, "gain": -8}),    # row 23: the statue glides
    ("wave",       "air",    1480, 540, 1300, 800, 500, {"dur": 1.6, "gain": -10}),   # row 24: dry sand piles up like a wave
    ("insert_in",  "pop",    1537, 540, 960,  300, 300, {"gain": -10}),               # the insert: a soft pop on the hard cut
    ("drops",      "ding",   1540, 400, 900,  200, 200, {"n": 3, "gain": -12}),       # water drops into the sand
    ("insert_go",  "whoosh", 1560, 540, 900,  700, 200, {"dur": 0.6, "gain": -10}),   # the runner glides over the wet bed
    ("pat1",       "thud",   1586, 300, 1450, 200, 200, {"gain": -10}),               # row 25: Bek pats the castle
    ("pat2",       "thud",   1598, 300, 1450, 200, 200, {"gain": -11}),
    ("stop",       "thud",   1727, 540, 1300, 800, 300, {"gain": -6}),                # row 26: the sledge stops on "pull"
    ("soup",       "pop",    1812, 540, 1200, 300, 300, {"n": 3, "gain": -10}),       # row 27: bubbles in the soup
    ("bowl",       "tick",   1842, 540, 1000, 100, 100, {"gain": -8}),                # row 28: the bowl
    ("step1",      "tick",   1920, 700, 1500, 80, 80,   {"gain": -14}),               # row 30: Haru walks in
    ("step2",      "tick",   1932, 700, 1500, 80, 80,   {"gain": -14}),
    ("jug",        "tick",   1945, 540, 900,  100, 100, {"gain": -8}),                # row 30: the jug
]
# C12 fix (final review M2, 2026-12-24): phone speakers barely play below about 200 Hz. Every thud gets its body moved up
# (pitch 300 Hz), and every thud, impact and pop also gets a short mid "land" layer (about 1 kHz) plus a click (the noise
# burst), so the hit is heard in the 300 Hz-4 kHz band; the 60 Hz part is cut 6 dB at the mix (lowshelf in the mix command).
# The O76 hits (men_1, men_2, flex) get the strongest layers. Pour and drink raised 12 dB, the falls lowered 6 dB.
O76 = {"men_1": 0, "men_2": 0, "flex": 0}
# measured trims (tools8/band_check.py): the three O76 hits 6-10 dB under the voice in 300 Hz-4 kHz, other thuds 10-14 dB under
TRIM = {"men_1": -10, "men_2": -9, "flex": -9, "gasp_jolt": -2, "dig1": -8, "dig2": -8, "dig3": -8, "snap": -10, "snap_hit": -10,
        "stop": -9, "grab": -4, "fall1": -4, "fall2": -4, "fall3": -4, "pour": 2, "drink": 9}
cues = []
for id_, kind, f, x, y, w, h, extra in EVENTS:
    c = {"id": id_, "kind": kind, "t": round(f / FPS / SPEED, 3), "x": x, "y": y, "w": w, "h": h}
    c.update(extra)
    if "dur" in c: c["dur"] = round(c["dur"] / SPEED, 3)
    if kind == "thud": c.setdefault("pitch", 300)
    cues.append(c)
    if id_ in TRIM: c["gain"] = c.get("gain", 0) + TRIM[id_]
    if kind in ("thud", "impact", "pop"):
        g = c.get("gain", 0); lift = 4 if id_ in O76 else 0
        cues.append({"id": id_ + "_mid", "kind": "land", "t": c["t"], "x": x, "y": y, "w": min(w, 400), "h": min(h, 300), "gain": g - 4 + lift})
        cues.append({"id": id_ + "_burst", "kind": "click", "t": c["t"], "x": x, "y": y, "w": 200, "h": 200, "gain": g + 6 + lift})
print(json.dumps({"canvas": {"w": 1080, "h": 1920}, "fps": FPS, "duration": round(-(-2030 // SPEED)) / FPS if SPEED != 1 else 2030 / FPS, "cues": cues}, indent=1))
