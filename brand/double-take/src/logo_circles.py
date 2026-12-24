# smallest circle round each logo head (from its see-through picture) -> logo_circles.json
import sys, json, glob, re, math
from PIL import Image
o = {}
for p in glob.glob(sys.argv[1] + '/Logo/*.png'):
    a = Image.open(p).convert('RGBA').split()[3].point(lambda v: 255 * (v > 40)); w, h = a.size; d = a.load(); pts = []
    for y in range(0, h, 3):
        b = a.crop((0, y, w, y + 1)).getbbox()
        if b: pts += [(b[0], y), (b[2], y)]
    x, y = w / 2, h / 2
    for i in range(1, 6000):   # walk towards the farthest point, ever smaller steps
        q = max(pts, key=lambda t: (t[0] - x) ** 2 + (t[1] - y) ** 2); x += (q[0] - x) / (i + 1); y += (q[1] - y) / (i + 1)
    o[int(re.findall(r'(\d+)\.png', p)[0])] = [round(x, 1), round(y, 1), round(max(math.dist(t, (x, y)) for t in pts), 1)]
json.dump(o, open(sys.argv[1] + '/logo_circles.json', 'w')); print(o)
