# Depth push-in on the approved reference plate. 120 frames, 30 fps, 3840x2160. Every frame is a pure function of its number.
import sys, os, math, numpy as np, cv2
OUT = sys.argv[1]; only = [int(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(120)
os.makedirs(OUT, exist_ok=True)
img = cv2.imread('../reference.png'); H, W = img.shape[:2]
dep = cv2.imread('depth.png', 0).astype(np.float32) / 255.0
dep = cv2.GaussianBlur(dep, (0, 0), 6)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cx, cy = 0.475 * W, 0.50 * H; dref = float(dep[int(cy), int(cx)])
lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
warm = cv2.GaussianBlur(lum, (0, 0), 40)[..., None]                      # where the lamp light falls
rng = np.random.default_rng(7)
motes = [(rng.uniform(0.05, 0.8) * W, rng.uniform(0.05, 0.9) * H, rng.uniform(-14, 14), rng.uniform(-22, 6), rng.uniform(2.0, 9.0), rng.uniform(0.25, 1.0), rng.uniform(0, 6.28)) for _ in range(46)]
def ease(u): return u * u * (3 - 2 * u)
for f in only:
    u = f / 119.0; e = 0.25 * u + 0.75 * ease(u)
    zoom = 1.0 + 0.09 * e; par = 30.0 * e; trk = 16.0 * e                 # pixels of parallax at full depth difference
    bx = cx + (xx - cx) / zoom - trk * 0.3 + 0.022 * W * e; by = cy + (yy - cy) / zoom
    d = cv2.remap(dep, bx, by, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for _ in range(2):
        rel = d - dref
        mx = bx - rel * ((xx - cx) / W * 2 * par + trk); my = by - rel * ((yy - cy) / H * 2 * par)
        d = cv2.remap(dep, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fr = cv2.remap(img, mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    wm = cv2.remap(warm[..., 0], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]
    t = f / 30.0
    flick = 1.0 + 0.022 * math.sin(t * 7.3) * math.sin(t * 2.9 + 1.0) + 0.012 * math.sin(t * 17.0 + 0.4)
    frf = fr.astype(np.float32) * (1.0 + (flick - 1.0) * (0.4 + 1.6 * wm))
    layer = np.zeros((H // 2, W // 2), np.float32); soft = np.zeros((H // 2, W // 2), np.float32)
    for (x0, y0, vx, vy, r, a, ph) in motes:
        x = (x0 + vx * t + 10 * math.sin(t * 0.9 + ph) - cx) * (zoom * 1.25) + cx; y = (y0 + vy * t - cy) * (zoom * 1.25) + cy
        cv2.circle(layer if r < 5 else soft, (int(x / 2), int(y / 2)), max(1, int(r * zoom / 2)), a * (0.6 + 0.4 * math.sin(t * 2.2 + ph)) * (1.0 if r < 5 else 0.55), -1, cv2.LINE_AA)
    layer = cv2.GaussianBlur(layer, (0, 0), 4.0) + cv2.GaussianBlur(soft, (0, 0), 11.0) * 1.6; layer = cv2.resize(layer, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    frf += layer * wm * np.array([120.0, 170.0, 215.0], np.float32)       # motes only glow inside the lamp light (BGR)
    g = np.random.default_rng(1000 + f).normal(0, 1.8, (H, W, 1)).astype(np.float32)
    cv2.imwrite(os.path.join(OUT, 'f%04d.png' % f), np.clip(frf + g, 0, 255).astype(np.uint8))
print('done', len(list(only)))
