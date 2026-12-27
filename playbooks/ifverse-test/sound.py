import json, numpy as np, soundfile as sf
T = json.load(open("timing.json")); sr = 24000; N = int(T["dur"] * sr); t = np.arange(N) / sr
v, _ = sf.read("voice.wav"); v = v[:N].astype(np.float64); L = [l[0] for l in T["lines"]]
rng = np.random.default_rng(4)
def add(buf, at, x):
    i = int(at * sr); j = min(N, i + len(x))
    if i < N: buf[i:j] += x[:j - i]
def lp(x, k):
    c = np.cumsum(np.concatenate([np.zeros(k), x])); return (c[k:] - c[:-k]) / k
# placeholder bed: soft chords that darken as he dives
bed = np.zeros(N)
for a, b, f in [(0, L[5], (220, 277, 330)), (L[5], L[7], (247, 311, 370)), (L[7], L[10], (175, 220, 262)), (L[10], T["dur"], (110, 131, 165))]:
    n = int((b - a) * sr); tt = np.arange(n) / sr
    env = np.minimum(1, tt / .4) * np.minimum(1, (b - a - tt) / .4)
    add(bed, a, env * sum(np.sin(2 * np.pi * h * tt) + .3 * np.sin(4 * np.pi * h * tt) for h in f) * (1 + .15 * np.sin(2 * np.pi * .5 * tt)) / 3)
fx = np.zeros(N)
def whoosh(d=.45): n = int(d * sr); x = lp(rng.standard_normal(n), 14); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * 1.6
def blip(f, d=.08): tt = np.arange(int(d * sr)) / sr; return np.sin(2 * np.pi * (f + 900 * tt / d) * tt) * np.exp(-tt * 45)
def thud(d=.35): tt = np.arange(int(d * sr)) / sr; return np.sin(2 * np.pi * 58 * tt) * np.exp(-tt * 11)
for i in (1, 2, 4, 5, 6, 7, 10, 11, 13): add(fx, L[i] - .2, whoosh() * .5)
for i in (3, 8, 9, 12): add(fx, L[i] - .1, whoosh(.3) * .8)
for k in range(46): add(fx, rng.uniform(0, T["dur"]), blip(rng.uniform(300, 700)) * .22)
for x in (.2, 1.2): add(fx, x, blip(1500, .05) * .6)
for x in (L[3], L[9], L[12]): add(fx, x, thud() * .9)
for x in np.arange(L[10], L[13], .82): add(fx, x, thud(.2) * .45); add(fx, x + .22, thud(.2) * .3)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-4] ** 2))
bed *= rms(v) / rms(bed) * 10 ** (-16 / 20)
fx = np.tanh(fx) ; fx *= np.abs(v).max() * .45 / np.abs(fx).max()
mix = v + bed + fx
sf.write("mix_raw.wav", mix / np.abs(mix).max() * .9, sr)
