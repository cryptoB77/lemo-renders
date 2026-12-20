# python3 castsheet.py <frames dir> <out.jpg> <cast.json>   -> one labelled row per character, 7 views each (front, walk L, walk R, 4 faces)
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
d, out, cj = sys.argv[1], sys.argv[2], sys.argv[3]
ids = list(json.load(open(cj)).keys()); names = ["front", "walk right", "walk left", "neutral", "stern", "shock", "grin"]
tw = th = 300; S = Image.new("RGB", (7 * tw, len(ids) * (th + 34)), "#111")
try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except Exception: font = ImageFont.load_default()
for r, cid in enumerate(ids):
    for v in range(7):
        p = os.path.join(d, f"f_{r * 10 + v:05d}.jpg")
        if not os.path.exists(p): continue
        S.paste(Image.open(p).resize((tw, th)), (v * tw, r * (th + 34) + 34))
        ImageDraw.Draw(S).text((v * tw + 6, r * (th + 34) + 5), f"{cid}: {names[v]}", fill="#fff", font=font)
S.save(out, quality=90); print(out, len(ids), "characters")
