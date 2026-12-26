#!/usr/bin/env python3
"""Is any on-screen caption clipped by the frame edge?

The reviewer of round 2 found captions cut by the top and right edges (58, 62, 101, 143, 154, 222,
233). This measures it instead of eyeballing: caption pixels are near-white with a dark outline, so
a run of near-white touching the frame border means the words are cut.

  python3 -I tools/text_edge_check.py out/sheet4

Prints every shot with caption pixels on an edge, and the share of that edge they occupy.
"""
import json, os, sys

from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else "out/sheet4"
rows = {r["n"]: r for r in json.load(open(os.path.join(HERE, "plan.json")))}
sys.path.insert(0, os.path.join(HERE, "tools"))
from cards import CARDS, INSERT_SHOTS

SRCD = os.path.join(HERE, SRC)
frames = sorted(int(f[2:7]) for f in os.listdir(SRCD) if f.endswith(".jpg"))

def shot_frame(n):
    r = rows[n]
    c = [f for f in frames if r["a"] <= f <= r["b"]]
    return c[0] if c else None

# The caption fill is #eef2e6 = (238, 242, 230). The first version of this gate required ALL THREE
# channels above 232, so the blue channel (230) could never pass and the test NEVER FIRED: it
# reported "0 clipped captions" on a sheet whose shot 58 is cut by the top AND left edges. Measured
# by luminance instead, with a margin for JPEG ringing.
WHITE = 205          # caption fill is near-white; luminance floor, not a per-channel floor
BAND = 3             # how many pixel rows/cols count as "the edge"
MIN_RUN = 40         # a run this long is lettering, not a highlight

def edge_runs(px, w, h):
    out = {}
    for name, pts in (("top", [(x, y) for y in range(BAND) for x in range(w)]),
                      ("bottom", [(x, h - 1 - y) for y in range(BAND) for x in range(w)]),
                      ("left", [(x, y) for x in range(BAND) for y in range(h)]),
                      ("right", [(w - 1 - x, y) for x in range(BAND) for y in range(h)])):
        n = 0
        for x, y in pts:
            r, g, b = px[x, y]
            # near-white AND near-neutral: excludes a bright warm wall or a lit sky
            if min(r, g, b) > WHITE and (max(r, g, b) - min(r, g, b)) < 26:
                n += 1
        span = w if name in ("top", "bottom") else h
        if n >= MIN_RUN:
            out[name] = round(100.0 * n / (span * BAND), 1)
    return out

bad = []
for n in sorted(rows):
    if n in INSERT_SHOTS:
        continue
    f = shot_frame(n)
    if f is None:
        continue
    p = os.path.join(SRCD, "f_%05d.jpg" % f)
    if not os.path.exists(p):
        continue
    im = Image.open(p).convert("RGB")
    w, h = im.size
    hits = edge_runs(im.load(), w, h)
    if hits:
        bad.append((n, f, hits, bool(CARDS.get(n))))

print("stills checked: %d   (the six locked inserts excluded)" % (len(rows) - len(INSERT_SHOTS)))
# A near-white run on an edge is only a CLIPPED CAPTION when the shot actually carries one. The
# first luminance version flagged a cloud on shot 125 (31% of the top edge) and Formosus's cream
# robe on 50, 51 and 129. Those are scenery, not words: they are listed, but they do not fail.
cards_bad = [b for b in bad if b[3]]
other = [b for b in bad if not b[3]]
print("shots with near-white lettering touching a frame edge: %d" % len(cards_bad))
for n, f, hits, _hc in cards_bad:
    print("   shot %-4d f_%05d  CARD   %s" % (n, f, ", ".join("%s %.1f%%" % (k, v) for k, v in hits.items())))
if other:
    print("   (white SCENERY on an edge, not a caption - no shot here carries a card: %s)"
          % ", ".join(str(n) for n, _f, _h, _c in other))
print("TEXT EDGE: " + ("PASS" if not cards_bad else "FAIL"))
sys.exit(1 if cards_bad else 0)
