import sys, numpy as np
from PIL import Image
for p in sys.argv[1:]:
    c = np.asarray(Image.open(p).convert("RGB")).astype(float) / 255; l = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92); X = l @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(X > .008856, np.cbrt(X), 7.787 * X + 16 / 116)
    L, a, b = 116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2]); C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a)) % 360; m = C > 12; fam = lambda x: 100 * (x & m).sum() / m.sum()
    print(f"{p.split('/')[-1]}: L50 {np.median(L):.0f}, L90-L50 {np.percentile(L,90)-np.median(L):.0f}, C50 {np.median(C):.0f}, C90 {np.percentile(C,90):.0f}, L<5 {100*(L<5).mean():.1f}%, L>95 {100*(L>95).mean():.1f}% | orange-brown {fam((h>=30)&(h<110)):.0f}, green {fam((h>=110)&(h<200)):.0f}, blue-violet {fam((h>=200)&(h<320)):.0f}, pink-red {fam((h>=320)|(h<30)):.0f}")
