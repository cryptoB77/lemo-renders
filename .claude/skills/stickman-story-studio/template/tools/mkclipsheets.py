#!/usr/bin/env python3
"""Contact sheets of the PILOT CLIP at 1 frame per second, with the shot number on each cell.

The still sheets sample 3 frames per shot, which cannot show whether a move reads in motion. These
are the frames of the clip itself, in order, so a stretch where nothing happens is visible as a run
of near-identical cells.

Usage: python3 -I tools/mkclipsheets.py <clip.mp4> [fps_out]
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = sys.argv[1]
STEP = int(sys.argv[2]) if len(sys.argv) > 2 else 30          # one frame every STEP frames
OUT = os.path.join(HERE, "out", "pilot-sheets")
FRM = os.path.join(HERE, "out", "clip-frames")
os.makedirs(OUT, exist_ok=True); os.makedirs(FRM, exist_ok=True)
rows = json.load(open(os.path.join(HERE, "plan.json")))

def shot_of(f):
    for r in rows:
        if r["a"] <= f <= r["b"]:
            return r["n"]
    return 0

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CLIP, "-vf",
                "select='not(mod(n\\,%d))'" % STEP, "-vsync", "0", "-q:v", "4",
                os.path.join(FRM, "c_%04d.jpg")], check=True)
got = sorted(f for f in os.listdir(FRM) if f.endswith(".jpg"))
print("extracted %d frames, one every %d (%.2f s)" % (len(got), STEP, STEP / 30.0))

def font(sz):
    for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        if os.path.exists(p):
            try: return ImageFont.truetype(p, sz)
            except Exception: pass
    return ImageFont.load_default()

F_BIG, F_SM = font(28), font(20)
COLS, CW, CH, PAD, HDR = 6, 420, 236, 8, 42
per = 30
made = []
for s0 in range(0, len(got), per):
    chunk = got[s0:s0 + per]
    rws = (len(chunk) + COLS - 1) // COLS
    sheet = Image.new("RGB", (PAD + COLS * (CW + PAD), HDR + rws * (CH + 24 + PAD)), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    t0, t1 = s0 * STEP / 30.0, (s0 + len(chunk) - 1) * STEP / 30.0
    d.text((PAD, 8), "PILOT CLIP  %05.1fs - %05.1fs   (1 frame every %.2f s)" % (t0, t1, STEP / 30.0),
           (240, 240, 230), font=F_BIG)
    for i, fn in enumerate(chunk):
        f = (s0 + i) * STEP
        x = PAD + (i % COLS) * (CW + PAD); y = HDR + (i // COLS) * (CH + 24 + PAD)
        sheet.paste(Image.open(os.path.join(FRM, fn)).convert("RGB").resize((CW, CH), Image.LANCZOS), (x, y))
        d.text((x + 4, y + CH + 2), "%05.1fs  f%04d  shot %d" % (f / 30.0, f, shot_of(f)),
               (200, 220, 240), font=F_SM)
    p = os.path.join(OUT, "clip-%02d.jpg" % (s0 // per + 1))
    sheet.save(p, quality=86); made.append(p)
for p in made:
    print("wrote", os.path.relpath(p, HERE))
