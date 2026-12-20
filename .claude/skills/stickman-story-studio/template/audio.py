# Music + SFX synthesized with numpy (no samples, no licences). Writes work/music.wav and work/sfx.wav.
# PER VIDEO: edit the 4 settings below and the CUE LIST section (one line per PLAN.md SFX cell).
import numpy as np, wave
TOTAL = 1836        # frames in the video (story.js TOTAL)
MUSIC_END = 1480    # frame where the music cuts dead (the twist line)
MUSIC_LIFT = 1087   # frame where the music lifts (octave pizzicato + pad), the "proof" beat
FINAL_STING = None  # frame of the last word's sting; None = frame of the last word in work/words.json
SR = 48000; FPS = 30; DUR = TOTAL / FPS; N = int(DUR * SR)
rng = np.random.default_rng(7)
T = lambda f: f / FPS

def save(p, x):
    x = np.clip(x, -1, 1); w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
def t_(d): return np.arange(int(d * SR)) / SR
def env(d, a=0.005, r=None):
    t = t_(d); r = r or d; e = np.minimum(1, t / a) * np.exp(-t / (r / 5)); return e
def band(x, lo, hi):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X[(fr < lo) | (fr > hi)] = 0; return np.fft.irfft(X, len(x))
def noise(d): return rng.standard_normal(int(d * SR))
def norm(x, peak=1.0): return x / (np.abs(x).max() + 1e-9) * peak
def sine(f, d, ph=0): t = t_(d); return np.sin(2 * np.pi * (f * t if np.isscalar(f) else np.cumsum(f) / SR) + ph)

# ---------- SFX library ----------
def whoosh(d=0.45):
    t = t_(d); x = noise(d); out = np.zeros_like(x)
    for i, (lo, hi) in enumerate([(300, 900), (700, 2000), (1500, 4000), (700, 2000)]):
        seg = band(x, lo, hi); w = np.exp(-((t / d - (i + .5) / 4) ** 2) / 0.02); out += seg * w
    return norm(out * np.sin(np.pi * t / d), .7)
def creak(d=0.5):
    t = t_(d); f = 90 + 40 * np.sin(2 * np.pi * 3 * t) + 10 * rng.standard_normal(len(t)).cumsum() / 300
    ph = np.cumsum(f) / SR; s = 2 * (ph % 1) - 1; s = band(s * (1 + .5 * np.sin(2 * np.pi * 23 * t)), 150, 2500)
    return norm(s * np.sin(np.pi * t / d) ** .5, .5)
def ting(f=2093, d=1.0):
    t = t_(d); x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for a, m, k in [(1, 1, 4), (.4, 2.76, 7), (.2, 5.4, 11)])
    return norm(x * np.minimum(1, t / .002), .45)
def scratch(d=0.5):
    t = t_(d); x = band(noise(d), 2500, 7000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * t))) * np.sin(np.pi * t / d)
    return norm(x, .35)
def thump(f0=70, d=0.4, peak=.9):
    t = t_(d); f = f0 * (1 + 1.5 * np.exp(-t * 30)); return norm(sine(f, d) * np.exp(-t * 9) * np.minimum(1, t / .003), peak)
def bang():
    d = 1.2; t = t_(d); n = noise(d) * np.exp(-t * 6); n = band(n, 80, 9000) + 3 * band(n, 30, 200)
    return norm(n + thump(55, d, .8), 1.0)
def rip(d=0.4):
    t = t_(d); x = band(noise(d), 800, 6000) * (rng.random(len(t)) < .3) * np.sin(np.pi * t / d); return norm(x, .5)
def sting(soft=True):
    d = 1.6; t = t_(d); ch = [523.25, 659.25, 783.99, 1046.5] if soft else [220, 261.6, 311.1, 415.3]
    x = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * f * 2 * t) * .4) for f in ch) * np.exp(-t * 2.2) * np.minimum(1, t / .01)
    return norm(x, .5 if soft else .7)
def pluck(f=196, d=0.6):  # Karplus-Strong
    n = int(SR / f); buf = rng.uniform(-1, 1, n); out = np.zeros(int(d * SR))
    for i in range(len(out)): out[i] = buf[i % n]; buf[i % n] = .5 * (buf[i % n] + buf[(i + 1) % n]) * .996
    return norm(out, .5)
def clink(f=3400): return ting(f, .35) * .8 + ting(f * 1.37, .35) * .5
def jingle(): out = np.zeros(int(.8 * SR)); [add_at(out, clink(rng.uniform(2800, 4500)) * .6, rng.uniform(0, .45)) for _ in range(7)]; return out
def twang(): t = t_(.7); return norm(sine(110 * (1 + .03 * np.sin(2 * np.pi * 7 * t)), .7) * np.exp(-t * 5) + .3 * sine(220, .7) * np.exp(-t * 8), .5)
def squelch(): t = t_(.45); f = 300 - 200 * t / .45 + 60 * np.sin(2 * np.pi * 18 * t); return norm(band(sine(f, .45) + .3 * noise(.45), 80, 1500) * np.sin(np.pi * t / .45), .55)
def tick(): return norm(band(noise(.03), 2000, 8000) * np.exp(-t_(.03) * 200), .4)
def chalk(d=.6): t = t_(d); return norm(band(noise(d), 1500, 6000) * (np.abs(np.sin(2 * np.pi * 6 * t)) ** 3), .35)
def hit(): return norm(thump(60, .6) + band(noise(.6), 100, 3000) * np.exp(-t_(.6) * 18) * .5, .85)
def grumble(): t = t_(.6); return norm(band(sine(95 + 15 * np.sin(2 * np.pi * 11 * t), .6) * (1 + np.sin(2 * np.pi * 13 * t)) , 60, 900) * np.sin(np.pi * t / .6), .55)
def splash(): t = t_(.6); return norm(band(noise(.6), 400, 6000) * np.exp(-t * 7) * np.minimum(1, t / .01), .5)
def quill(d=.8): return scratch(d) * .8
def grind(d=2.0): t = t_(d); return norm(band(noise(d), 60, 600) * (1 + .6 * np.sin(2 * np.pi * 2 * t)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .3), .45)
def buzzer(): t = t_(.5); s = np.sign(np.sin(2 * np.pi * 110 * t)) + np.sign(np.sin(2 * np.pi * 116 * t)); return norm(band(s, 80, 3000) * np.minimum(1, (0.5 - t) / .03), .55)
def bubbles(d=2.5):
    out = np.zeros(int(d * SR))
    for _ in range(int(d * 9)):
        bd = rng.uniform(.04, .09); tt = t_(bd); f = rng.uniform(300, 900) * (1 + 2 * tt / bd)
        add_at(out, sine(f, bd) * np.sin(np.pi * tt / bd) * rng.uniform(.2, .5), rng.uniform(0, d - .1))
    return out
def fizz(d=2.0): t = t_(d); return norm(band(noise(d), 4000, 11000) * (rng.random(len(t)) < .15) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .4), .25)
def applause(d=2.0):
    out = np.zeros(int(d * SR))
    for _ in range(int(d * 60)): add_at(out, band(noise(.02), 800, 5000) * np.exp(-t_(.02) * 250) * rng.uniform(.2, .6), rng.uniform(0, d - .03))
    return out * np.minimum(1, t_(d) / .15) * np.minimum(1, (d - t_(d)) / .6)
def boom(): t = t_(2.0); return norm(sine(40 * (1 + np.exp(-t * 8)), 2.0) * np.exp(-t * 2) * np.minimum(1, t / .005) + band(noise(2.0), 20, 200) * np.exp(-t * 3) * .5, .95)
def wind(d): t = t_(d); x = band(noise(d), 150, 1200) * (0.6 + 0.4 * np.sin(2 * np.pi * .4 * t + 1)); return norm(x * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5), .25)
def water(d): t = t_(d); return norm(band(noise(d), 100, 900) * (0.7 + 0.3 * np.sin(2 * np.pi * .3 * t)) * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .4), .2)
def gull(): t = t_(.35); f = 1400 + 900 * np.sin(np.pi * t / .35) ** 2; return norm(sine(f, .35) * np.sin(np.pi * t / .35) * (1 + .3 * np.sin(2 * np.pi * 40 * t)), .2)
def bird(): t = t_(.12); return norm(sine(3500 + 1500 * t / .12, .12) * np.sin(np.pi * t / .12), .15)
def owl(): t = t_(.5); return norm(sine(380 - 40 * t, .5) * np.sin(np.pi * t / .5) ** 2, .3)
def step(): return norm(band(noise(.08), 80, 1200) * np.exp(-t_(.08) * 50), .35)

out = np.zeros(N)
def add_at(buf, x, t, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x));
    if i < len(buf): buf[i:j] += x[:j - i] * g
A = lambda f, x, g=1.0: add_at(out, x, T(f), g)
W = {w["f"]: w for w in __import__("json").load(open("work/words.json"))}

# ---------- CUE LIST (example: The Man With a Window in His Stomach). Replace per video. A(frame, sound, gain) ----------
A(0, whoosh(.5)); A(50, creak(.5)); A(84, ting(2349)); A(103, scratch(.6)); A(120, ting(3136, .6), .5)
A(126, water(1.45)); A(132, gull()); A(150, gull(), .7)
for k in range(8): A(175 + k * 7, step())
A(262, bang()); A(270, thump(80, .4))
A(296, rip(.45)); A(352, sting(True), .7); A(384, thump(55, .5, .7))
A(430, creak(.45)); A(452, ting(2637))
A(484, pluck(196)); A(490, pluck(247, .5), .8)
A(535, clink()); A(585, twang()); A(612, twang(), .7)
A(670, squelch()); A(700, squelch(), .6)
for k in range(9): A(733 + k * 7.5, tick())
A(800, chalk(.8)); A(818, hit()); A(852, grumble())
A(884, splash()); A(900, splash(), .6); A(930, jingle()); A(983, whoosh(.45))
A(1040, quill(1.2)); A(1150, grind(2.0)); A(1212, buzzer()); A(1230, bubbles(2.6))
A(1320, fizz(2.5)); A(1400, ting(2793), .8); A(1420, applause(1.9)); A(1440, ting(2093), .6)
A(1480, boom()); A(1505, wind(2.1)); A(1575, bird()); A(1590, bird()); A(1610, bird(), .7)
A(1642, wind(3.6), .8); A(1660, owl()); A(1700, owl(), .7); A(1748, wind(2.0), .6)
A(FINAL_STING if FINAL_STING is not None else max(W), sting(False))
save("work/sfx.wav", out)

# ---------- music: playful-suspicious minor pizzicato + bass, 100 BPM, stops at frame 1480 ----------
BPM = 100; beat = 60 / BPM; MEND = T(MUSIC_END); mus = np.zeros(N)
def note(f, d, kind="pizz"):
    t = t_(d)
    if kind == "pizz": return pluck(f, d)
    if kind == "bass": return sine(f, d) * np.exp(-t * 3) * np.minimum(1, t / .01) * .8
    if kind == "pad": return (sine(f, d) + .5 * sine(f * 2.001, d)) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3) * .12
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
prog = [(57, [69, 72, 76]), (53, [69, 72, 77]), (55, [67, 71, 74]), (52, [68, 71, 76])]  # Am F G E
mel = [0, 2, 1, 2, 0, 1, 2, 1]
cache = {}
def cnote(m, d, k):
    key = (m, round(d, 3), k)
    if key not in cache: cache[key] = note(hz(m), d, k)
    return cache[key]
bar = 0; t0 = 0.0
while t0 < MEND:
    root, ch = prog[bar % 4]; lift = t0 >= T(MUSIC_LIFT)
    add_at(mus, cnote(root - 12, beat * 1.8, "bass"), t0); add_at(mus, cnote(root - 12, beat * 1.8, "bass"), t0 + 2 * beat, .8)
    for i in range(8):
        if lift or i % 4 != 3: add_at(mus, cnote(ch[mel[(i + bar) % 8]] + (12 if lift and i % 2 else 0), .5, "pizz"), t0 + i * beat / 2, .5)
    if lift: add_at(mus, cnote(ch[0], beat * 4, "pad"), t0); add_at(mus, cnote(ch[2], beat * 4, "pad"), t0)
    for i in range(4): add_at(mus, tick() * .25, t0 + i * beat + beat / 2)
    bar += 1; t0 += 4 * beat
i = int(MEND * SR); mus[i:] = 0; fade = int(.04 * SR); mus[i - fade:i] *= np.linspace(1, 0, fade)
save("work/music.wav", norm(mus, .8))
print("ok")
