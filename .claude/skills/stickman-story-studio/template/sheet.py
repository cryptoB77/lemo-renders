# python3 sheet.py <dir> <out.jpg> [cols]  -> labelled contact sheet of every jpg in dir
import sys, os
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6
fs = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
tw, th = 270, 480; rows = (len(fs) + cols - 1) // cols
S = Image.new("RGB", (cols * tw, rows * (th + 28)), "#111")
try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
except Exception: font = ImageFont.load_default()
for i, f in enumerate(fs):
    im = Image.open(os.path.join(d, f)).resize((tw, th)); x, y = (i % cols) * tw, (i // cols) * (th + 28)
    S.paste(im, (x, y + 28)); ImageDraw.Draw(S).text((x + 6, y + 3), f.replace("f_", "").replace(".jpg", ""), fill="#fff", font=font)
S.save(out, quality=88); print(out, len(fs))
