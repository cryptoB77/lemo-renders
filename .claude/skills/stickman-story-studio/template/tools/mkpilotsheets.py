#!/usr/bin/env python3
"""BEFORE/AFTER contact sheets for the v2 pilot (frames 0-1799).

BEFORE frames are pulled straight out of the DELIVERED v1 picture (cadaver/out/full/picture.mp4),
not re-rendered: they are the actual frames Bassem watched and called boring, which is stronger
evidence than a fresh v1 render would be.
AFTER frames are rendered from cadaver-v2/web/story.js.

Usage: python3 -I tools/mkpilotsheets.py
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEF = os.path.join(HERE, "out", "pilot-before")
AFT = os.path.join(HERE, "out", "pilot-stills")
OUT = os.path.join(HERE, "out", "pilot-sheets")
os.makedirs(OUT, exist_ok=True)
rows = {r["n"]: r for r in json.load(open(os.path.join(HERE, "plan.json")))}
meta = json.load(open(os.path.join(HERE, "out", "pilot-sheets", "stills.json")))

def font(sz):
    for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/System/Library/Fonts/Helvetica.ttc"):
        if os.path.exists(p):
            try: return ImageFont.truetype(p, sz)
            except Exception: pass
    return ImageFont.load_default()

F_BIG, F_SM = font(30), font(22)
CW, CH = 620, 349          # each cell
PAD, HDR = 10, 46

byshot = {}
for n, k, f in meta:
    byshot.setdefault(n, []).append(f)

made = []
for n in sorted(byshot):
    fr = sorted(byshot[n])
    W = PAD + len(fr) * (CW + PAD)
    H = HDR + 2 * (CH + 26 + PAD) + PAD
    sheet = Image.new("RGB", (W, H), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    r = rows[n]
    d.text((PAD, 10), "shot %d   frames %d-%d   set %s   %s" % (n, r["a"], r["b"], r["set"], r["cam"][:52]),
           (240, 240, 230), font=F_BIG)
    for col, f in enumerate(fr):
        x = PAD + col * (CW + PAD)
        for row, (src, lab, col2) in enumerate(((BEF, "BEFORE  v1", (235, 120, 120)),
                                                (AFT, "AFTER   v2", (120, 230, 150)))):
            y = HDR + row * (CH + 26 + PAD)
            p = os.path.join(src, "f_%05d.jpg" % f)
            if os.path.exists(p):
                im = Image.open(p).convert("RGB").resize((CW, CH), Image.LANCZOS)
                sheet.paste(im, (x, y))
            else:
                d.rectangle([x, y, x + CW, y + CH], fill=(50, 30, 30))
                d.text((x + 8, y + 8), "missing", (255, 120, 120), font=F_SM)
            d.text((x + 4, y + CH + 3), "%s   f%05d" % (lab, f), col2, font=F_SM)
    out = os.path.join(OUT, "shot%03d.jpg" % n)
    sheet.save(out, quality=88)
    made.append(out)

# one overview sheet: the middle AFTER frame of every shot
cols, cw2, ch2 = 6, 420, 236
ns = sorted(byshot)
rws = (len(ns) + cols - 1) // cols
ov = Image.new("RGB", (PAD + cols * (cw2 + PAD), HDR + rws * (ch2 + 24 + PAD)), (18, 18, 22))
d = ImageDraw.Draw(ov)
d.text((PAD, 10), "AFTER (v2) - the 29 pilot shots, middle frame of each", (240, 240, 230), font=F_BIG)
for i, n in enumerate(ns):
    fr = sorted(byshot[n]); f = fr[len(fr) // 2]
    x = PAD + (i % cols) * (cw2 + PAD); y = HDR + (i // cols) * (ch2 + 24 + PAD)
    p = os.path.join(AFT, "f_%05d.jpg" % f)
    if os.path.exists(p):
        ov.paste(Image.open(p).convert("RGB").resize((cw2, ch2), Image.LANCZOS), (x, y))
    d.text((x + 4, y + ch2 + 2), "shot %d  f%05d" % (n, f), (200, 220, 240), font=F_SM)
ov.save(os.path.join(OUT, "overview-after.jpg"), quality=86)

ov2 = Image.new("RGB", (PAD + cols * (cw2 + PAD), HDR + rws * (ch2 + 24 + PAD)), (18, 18, 22))
d = ImageDraw.Draw(ov2)
d.text((PAD, 10), "BEFORE (v1, from the delivered picture.mp4) - the same 29 shots", (240, 240, 230), font=F_BIG)
for i, n in enumerate(ns):
    fr = sorted(byshot[n]); f = fr[len(fr) // 2]
    x = PAD + (i % cols) * (cw2 + PAD); y = HDR + (i // cols) * (ch2 + 24 + PAD)
    p = os.path.join(BEF, "f_%05d.jpg" % f)
    if os.path.exists(p):
        ov2.paste(Image.open(p).convert("RGB").resize((cw2, ch2), Image.LANCZOS), (x, y))
    d.text((x + 4, y + ch2 + 2), "shot %d  f%05d" % (n, f), (200, 220, 240), font=F_SM)
ov2.save(os.path.join(OUT, "overview-before.jpg"), quality=86)
print("wrote %d per-shot sheets + 2 overviews into out/pilot-sheets/" % len(made))
