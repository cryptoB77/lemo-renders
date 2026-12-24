"""silly-science-1 · C11 sound effects cue sheet (sound-from-motion, synth engine, $0: everything synthesised, no recordings).
Times come from the animation's own frames (story.ts B and acting7.ts ramps): contact frame / 30, never typed seconds.
Edit EVENTS and re-run when picture timing moves:  python3 -I sound/sfx_cues.py > sound/cues.json
Owner rules: no music (O74); a clear hit on each of Haru's arm raises (O76); nothing that sounds like a voice; effects 6-12 dB under the voice."""
import json
FPS = 30
# (id, kind, contact frame, x px, y px, w px, h px, extra)
EVENTS = [
    ("pour",       "air",    6,    540, 1150, 300, 500, {"dur": 1.4, "gain": -10}),   # row 1: the stream onto the sand
    ("gasp_jolt",  "thud",   96,   540, 1100, 500, 300, {"gain": -8}),                # row 2: the crew jolt back (no voice)
    ("drink",      "air",    150,  540, 1300, 200, 200, {"dur": 0.5, "gain": -14}),   # row 3: the sand drinks it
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
    ("fall1",      "land",   1197, 300, 1300, 500, 300, {"gain": -4}),                # ... and everyone falls flat
    ("fall2",      "land",   1200, 700, 1350, 500, 300, {"gain": -6}),
    ("fall3",      "land",   1204, 500, 1400, 600, 300, {"gain": -5}),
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
cues = []
for id_, kind, f, x, y, w, h, extra in EVENTS:
    c = {"id": id_, "kind": kind, "t": round(f / FPS, 3), "x": x, "y": y, "w": w, "h": h}
    c.update(extra); cues.append(c)
print(json.dumps({"canvas": {"w": 1080, "h": 1920}, "fps": FPS, "duration": 2030 / FPS, "cues": cues}, indent=1))
