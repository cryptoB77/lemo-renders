# Finish pass on rendered frames: soft bloom, grade, vignette, light grain. uint8, OpenCV.
import sys, os, glob, numpy as np, cv2
def finish(img, seed):
    h, w = img.shape[:2]
    lut = np.arange(256, dtype=np.float32) / 255.0
    lut = np.clip(0.5 + (lut - 0.5) * 1.11 - 0.03, 0, 1) ** 1.06            # more contrast, deeper blacks
    img = cv2.LUT(img, (lut * 255).astype(np.uint8))
    small = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    hi = cv2.subtract(small, np.full_like(small, 150)); hi = cv2.GaussianBlur(hi, (0, 0), w / 4 / 55.0)
    img = cv2.add(img, cv2.resize(cv2.convertScaleAbs(hi, alpha=0.32), (w, h), interpolation=cv2.INTER_LINEAR))
    yy, xx = np.mgrid[0:h // 8, 0:w // 8].astype(np.float32)
    r = np.sqrt(((xx / (w / 8) - 0.47) / 0.62) ** 2 + ((yy / (h / 8) - 0.50) / 0.62) ** 2)
    v = np.clip(1.0 - 0.50 * np.clip(r - 0.45, 0, None) ** 1.6, 0.30, 1.0)
    v = cv2.resize(v, (w, h), interpolation=cv2.INTER_CUBIC)
    tint = np.dstack([v ** 0.86, v ** 0.97, v ** 1.04])                               # BGR: shadows lean slightly navy
    img = (img.astype(np.float32) * tint).clip(0, 255).astype(np.uint8)
    rng = np.random.default_rng(seed); g = rng.normal(0, 2.2, (h, w)).astype(np.float32)
    img = cv2.add(img.astype(np.int16), np.dstack([g, g, g]).astype(np.int16), dtype=cv2.CV_8U) if False else np.clip(img.astype(np.int16) + g[..., None].astype(np.int16), 0, 255).astype(np.uint8)
    return img
if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    files = sorted(glob.glob(os.path.join(src, '*.png'))) if os.path.isdir(src) else [src]
    for i, f in enumerate(files):
        cv2.imwrite(os.path.join(dst, os.path.basename(f)), finish(cv2.imread(f, cv2.IMREAD_COLOR), 1000 + i))
    print('finished', len(files))
