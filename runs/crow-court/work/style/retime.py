# The approved linocut clip (and its shadow version), rebuilt for the film: same drawing, captions off, every change moved onto its word of
# words_en.json. Usage: retime.py lino|shadow OUTDIR FROM TO   (film frames 1506..1662; jpg per frame). FONTS = folder with the npm fonts.
import sys, base64, pathlib
from playwright.sync_api import sync_playwright
look, out, a, b = sys.argv[1], pathlib.Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); here = pathlib.Path(__file__).resolve().parent; F = here.parent / "fonts"
# film frame of the word -> second of the same word in the approved clip
MAP = [(1506, 0), (1510, .27), (1519, .6), (1525, .85), (1532, 1.05), (1550, 1.6), (1555, 1.8), (1560, 1.98), (1572, 2.4), (1578, 2.62), (1585, 2.95), (1591, 3.12), (1594, 3.32), (1598, 3.46), (1606, 3.84), (1625, 4.25), (1629, 4.45), (1634, 4.7), (1640, 4.95), (1646, 5.2), (1652, 5.5), (1658, 5.68), (1663, 6.2)]
def clip_time(f):
    for (f0, t0), (f1, t1) in zip(MAP, MAP[1:]):
        if f <= f1: return t0 + (t1 - t0) * (f - f0) / (f1 - f0)
    return 6.17
def font(n, d): return "@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s)}" % (n, base64.b64encode((F / f"{d}-latin-400-normal.woff2").read_bytes()).decode())
if __name__ == "__main__":
    src = (here / "render.py").read_text(); i = src.index('html=f"') + 7; line = src[src.index("html=f"):src.index("\nwith sync")]
    css = font('Archivo Black', 'archivo-black') + font('Lilita One', 'lilita-one') + font('IM Fell English SC', 'im-fell-english-sc'); js = '\n'.join((here / n).read_text() for n in ['harness.js', 'art.js', f'{look}-kit.js', f'{look}.js'])
    ns = {"css": css, "js": js}; exec(line, ns); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pg = br.new_page(); pg.on('pageerror', lambda e: print('ERR', e)); pg.set_content(ns["html"]); pg.evaluate('window.ready')
        for f in range(a, b + 1): (out / f"{f}.jpg").write_bytes(base64.b64decode(pg.evaluate('t=>go(t)', clip_time(f)).split(',')[1]))
        br.close()
