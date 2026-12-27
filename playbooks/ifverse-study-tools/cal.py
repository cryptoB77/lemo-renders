# calibration: real Ifverse frames with a KNOWN camera applied, plus a moving dark figure and a moving light object on top
import cv2, numpy as np, json
from cam import read, measure2 as measure
errs, pan_e, tried, kept = [], [], 0, 0
rng = np.random.default_rng(3)
for n in range(1, 5):
    fr, fps = read(f'v{n}.mp4')
    for k in range(30):
        img = fr[int(rng.integers(0, len(fr)))]
        if img.mean() < 35: continue
        rate = float(rng.choice([0, .01, .02, .03, .04, -.02, -.05])); px = float(rng.choice([0, 0, .01, -.02])); L = 48
        seq = []
        for i in range(L):
            z = (1 + rate) ** (i / fps) * 1.02
            M = np.float32([[z, 0, 320*(1-z) + px*640*i/fps], [0, z, 180*(1-z)]])
            g = cv2.warpAffine(img, M, (640, 360), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            cv2.circle(g, (150 + i*5, 190), 46, 12, -1); cv2.line(g, (150 + i*5, 230), (150 + i*5, 320), 12, 22)
            cv2.circle(g, (500 - i*3, 120 + i), 18, 210, -1)
            g = np.clip(g.astype(np.float32) + rng.normal(0, 1.5, g.shape), 0, 255).astype(np.uint8); seq.append(g)
        tried += 1; m = measure(seq, 0, L-1)
        if not m or not m['good']: continue
        kept += 1; sec = (L-1)/fps
        errs.append(abs((m['s'] ** (1/sec) - 1) - rate) * 100); pan_e.append(abs(m['tx']/sec - px) * 100)
print(f'calibration: {tried} tests, {kept} measurable ({kept/tried:.0%})')
print(f'zoom error %/s: median {np.median(errs):.3f}, 95th {np.percentile(errs,95):.3f}, worst {max(errs):.3f}')
print(f'pan error %width/s: median {np.median(pan_e):.3f}, 95th {np.percentile(pan_e,95):.3f}, worst {max(pan_e):.3f}')
