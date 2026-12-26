#!/usr/bin/env python3
"""Build the labelled contact sheets + INDEX.md + TRAVEL.txt for a stills folder.

  python3 -I tools/mksheets.py out/sheet3 out/sheets3

Six 16:9 sheets of about 40 shots each, each tile labelled with its shot number, start timestamp,
set/light and the narration line. Plus INDEX.md (one row per shot) and TRAVEL.txt (the walkers).
"""
import json, os, re, sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else "out/sheet3"
DST = sys.argv[2] if len(sys.argv) > 2 else "out/sheets3"
os.makedirs(DST, exist_ok=True)

rows = json.load(open(os.path.join(HERE, "plan.json")))
story = open(os.path.join(HERE, "web", "story.js")).read()
i = story.index("export const SHOTS = [")
blocks = {int(n): b for n, b in
          re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", story[i:], re.S)}
try:
    from cards import INSERT_SHOTS
except Exception:
    sys.path.insert(0, os.path.join(HERE, "tools"))
    from cards import INSERT_SHOTS

files = sorted(f for f in os.listdir(SRC) if f.endswith(".jpg"))
frames = sorted(int(f[2:7]) for f in files)

def ts(f):
    s = f / 30.0
    return "%d:%04.1f" % (int(s // 60), s % 60)

def motion(b):
    bits = []
    if "walker(f," in b:
        bits.append("WALKER")
    n = len(re.findall(r'(?:P|dead)\(f, "', b))
    if n:
        bits.append("%d figure%s" % (n, "s" if n > 1 else ""))
    if 'card("s' in b:
        bits.append("CARD")
    m = re.search(r'anim\("([a-z]+)\d+"', b)
    if m:
        bits.append("motes-only" if m.group(1) == "motes" else "prop:" + m.group(1))
    return ", ".join(bits) or "-"

index, travel, tiles = [], [], []
for r in rows:
    n = r["n"]
    cand = [f for f in frames if r["a"] <= f <= r["b"]]
    fr = cand[0] if cand else frames[0]
    b = blocks.get(n, "")
    mo = motion(b)
    tag = "  [INSERT CLIP REPLACES THIS]" if n in INSERT_SHOTS else ""
    index.append("| %d | f_%05d.jpg | %s | %s/%s | %s | %s | %s%s |"
                 % (n, fr, ts(r["a"]), r["set"], r["light"], r["cam"][:44],
                    r["act"][:76], mo, tag))
    if "walker(f," in b:
        w = re.search(r'walker\(f, "(\w+)"', b).group(1)
        travel.append("shot %d: %s walks; frame f_%05d.jpg" % (n, w, fr))
    tiles.append((n, fr, r, mo))

open(os.path.join(DST, "INDEX.md"), "w").write(
    "# Shot index - Cadaver Synod contact sheet (v3, 2026-12-23 reviewer round)\n\n"
    "Full-size stills are in %s/. frame = that shot's mid-shot frame.\n\n"
    "| shot | frame file | start | set/light | camera (plan) | what the plan says happens | motion built |\n"
    "|---|---|---|---|---|---|---|\n" % SRC + "\n".join(index) + "\n")
open(os.path.join(DST, "TRAVEL.txt"), "w").write("\n".join(travel) + "\n")

TW, TH, LAB = 384, 216, 46
PER = 40
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/DejaVuSans-Bold.ttf", 13)
    small = ImageFont.truetype("/System/Library/Fonts/Supplemental/DejaVuSans.ttf", 12)
except Exception:
    font = small = ImageFont.load_default()

for s in range(0, len(tiles), PER):
    chunk = tiles[s:s + PER]
    cols = 5
    nrows = (len(chunk) + cols - 1) // cols
    S = Image.new("RGB", (cols * TW, nrows * (TH + LAB)), "#101014")
    dr = ImageDraw.Draw(S)
    for k, (n, fr, r, mo) in enumerate(chunk):
        p = os.path.join(SRC, "f_%05d.jpg" % fr)
        x, y = (k % cols) * TW, (k // cols) * (TH + LAB)
        if os.path.exists(p):
            S.paste(Image.open(p).resize((TW, TH)), (x, y + LAB))
        head = "%d  %s  %s/%s" % (n, ts(r["a"]), r["set"], r["light"])
        if n in INSERT_SHOTS:
            head += "  [INSERT]"
        dr.text((x + 5, y + 3), head, fill="#ffd34a", font=font)
        dr.text((x + 5, y + 19), r["nar"][:52], fill="#e8e4da", font=small)
        dr.text((x + 5, y + 32), mo[:52], fill="#8fb3d9", font=small)
    out = os.path.join(DST, "sheet%d.jpg" % (s // PER + 1))
    S.save(out, quality=86)
    print(out, len(chunk), "shots")
print("INDEX.md and TRAVEL.txt written to", DST)
