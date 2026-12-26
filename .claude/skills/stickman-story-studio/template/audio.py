# Music + SFX synthesized with numpy (no samples, no licences). Writes work/music.wav and work/sfx.wav.
# PER VIDEO: write work/cues.json, edit the 3 settings below and the CUE LIST section (one line per PLAN.md SFX cell).
import numpy as np, wave, json, os, sys, subprocess, hashlib
TOTAL = 1836        # frames in the video (story.js TOTAL)
MUSIC_END = 1480    # frame where the music cuts dead (the twist line)
# Music is NOT set here: work/cues.json describes it, fresh for every video (see the MUSIC section below).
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
def rumble(d=1.6): t = t_(d); return norm(band(noise(d), 25, 140) * np.minimum(1, t / .2) * np.exp(-t * 1.4) + band(noise(d), 300, 2500) * np.exp(-((t - d * .55) / .09) ** 2) * .6, .9)
def clang(d=0.9): t = t_(d); return norm(sum(sine(f, d) * a for f, a in [(523, 1), (1370, .8), (2210, .6), (3467, .4)]) * np.exp(-t * 6) + band(noise(d), 2500, 8000) * np.exp(-t * 30), .8)
def shimmer(d=1.0): t = t_(d); return norm(sum(sine(f, d) * np.minimum(1, t / (.05 * k + .01)) for k, f in enumerate([1568, 2093, 2637, 3136])) * np.exp(-t * 3.5), .6)
def crowd(d=2.0): t = t_(d); return norm(sum(band(noise(d), lo, lo * 1.6) * (1 + .7 * np.sin(2 * np.pi * r * t + lo)) for lo, r in [(180, 2.3), (320, 3.1), (520, 4.2), (800, 5.3)]) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3), .5)
def fire(d=2.0): x = band(noise(d), 80, 900) * .25; pops = (rng.random(len(x)) > .9993).astype(float); return norm(x + band(np.convolve(pops, np.exp(-np.arange(200) / 25), "same"), 800, 7000) * 3, .5)
# which sound each kind of on-screen event needs (master prompt step 13)
NEEDS = {"camera": ["whoosh"], "impact": ["thump", "hit", "bang"], "stamp": ["thump", "hit"], "collapse": ["rumble"], "weapon": ["clang", "grind"], "reveal": ["ting", "shimmer"], "twist": ["sting"]}
AMBIENT = ["wind", "water", "crowd", "fire", "bird", "owl", "gull"]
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
PLAYED = []   # (sound name, frame) of every cue line, checked against what happens on screen
class Snd(np.ndarray): name = ""
def _tag(fn):
    def w(*a, **k):
        x = fn(*a, **k).view(Snd); x.name = fn.__name__; return x
    return w
for _n in "whoosh creak ting scratch thump bang rip sting pluck clink jingle twang squelch tick chalk hit grumble splash quill grind buzzer bubbles fizz applause boom wind water gull bird owl step rumble clang shimmer crowd fire".split():
    globals()[_n] = _tag(globals()[_n])
def A(f, x, g=1.0):
    PLAYED.append((getattr(x, "name", ""), f)); add_at(out, np.asarray(x), T(f), g)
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
A(1505, wind(2.1)); A(1575, bird()); A(1590, bird()); A(1610, bird(), .7)
A(1642, wind(3.6), .8); A(1660, owl()); A(1700, owl(), .7); A(1748, wind(2.0), .6)
A(FINAL_STING if FINAL_STING is not None else max(W), sting(False))
A(MUSIC_END, boom())   # the low hit on the twist line, always
A(MUSIC_END, sting(True))   # and the sting
try:
    EVENTS = json.load(open("web/gate.json"))["../story.js"]["events"]
except (FileNotFoundError, KeyError):
    sys.exit("audio.py REFUSED: run node gate.mjs first (it lists the events that need sounds)")
missing = [f"{e['type']} at frame {e['f']}: add {' or '.join(NEEDS[e['type']])}" for e in EVENTS if e["type"] in NEEDS and not any(n in NEEDS[e["type"]] and abs(f - e["f"]) <= 8 for n, f in PLAYED)]
if not any(n in AMBIENT for n, f in PLAYED): missing.append("no ambience: add wind, water, crowd or fire for the set")
if missing: sys.exit("audio.py REFUSED, sounds missing:\n  " + "\n  ".join(missing))
save("work/sfx.wav", out)

# ---------- MUSIC: a fresh set of mood cues for every video, then a low drone after the twist ----------
# work/cues.json: {"slug": "<video>", "cues": [ {"from": 0, "mood": "uneasy market morning", "root": 50, "scale": "dorian",
#    "bpm": 92, "prog": [0,3,4,0], "lead": "flute", "rhythm": "drum"}, ... ]}
# from = first frame of the cue (match the story beats); root = MIDI note 45-64; lead = pizz|bells|flute|marimba|strings|organ;
# rhythm = tick|drum|shaker|none. A cue may instead be {"from": n, "mood": "...", "file": "music/x.mp3"} (a Suno track).
# Run: python3 audio.py --ledger <path to stickman-music-ledger.json>   (refuses a cue already used by an earlier video)
def die(m): sys.exit("audio.py REFUSED: " + m)
argv = sys.argv[1:]
LEDGER = argv[argv.index("--ledger") + 1] if "--ledger" in argv else os.environ.get("STICKMAN_LEDGER")
if not LEDGER: die("give --ledger <stickman-music-ledger.json> (root of cryptoB77/lemo-renders); it stops the same music coming back")
if not os.path.exists("work/cues.json"): die("no work/cues.json: design this video's music cues first (there is no default loop)")
CJ = json.load(open("work/cues.json")); CUES = CJ.get("cues", []); SLUG = CJ.get("slug", "")
if any(not c.get("mood") or not c.get("era") for c in CUES): die("every cue needs a mood and an era (the music follows them)")
need = max(1, min(3, MUSIC_END // 300))
if not SLUG: die('cues.json needs "slug"')
if len(CUES) < need: die(f"{len(CUES)} cue(s); this video needs at least {need} (one per story beat, never one long bed)")
if CUES[0]["from"] != 0 or any(y["from"] <= x["from"] for x, y in zip(CUES, CUES[1:])) or CUES[-1]["from"] >= MUSIC_END: die("cue 'from' frames must start at 0, rise, and stay before MUSIC_END (the twist)")
def sig(c):
    if "file" in c: return "file:" + hashlib.sha256(open(c["file"], "rb").read()).hexdigest()[:16]
    return f"{c['lead']}|{c['bpm']}|{c['root']}|{c['scale']}|{c['prog']}"
def tune(c): return None if "file" in c else f"{c['scale']}|{c['prog']}|{c['lead']}"
sigs = [sig(c) for c in CUES]; tunes = [tune(c) for c in CUES]
if len(set(sigs)) != len(sigs) and len(CUES) <= 3: die("two cues of this video are identical")
led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else []
for old in [v for v in led if v["slug"] != SLUG]:
    if set(sigs) & set(old["sigs"]): die(f"a cue repeats the music of '{old['slug']}'")
for old in [v for v in led if v["slug"] != SLUG][-10:]:
    if set(filter(None, tunes)) & set(filter(None, old.get("tunes", []))): die(f"a cue has the same scale+chords+instrument as one in '{old['slug']}'")
try:
    g = json.load(open("web/gate.json"))["../story.js"]["twist"]
    if g and not (g[0][0] <= MUSIC_END < g[0][1]): die(f"MUSIC_END={MUSIC_END} is outside the twist shot {g[0]}")
except (FileNotFoundError, KeyError): pass

hz = lambda m: 440 * 2 ** ((m - 69) / 12)
SCALES = {"major": [0,2,4,5,7,9,11], "minor": [0,2,3,5,7,8,10], "dorian": [0,2,3,5,7,9,10], "phrygian": [0,1,3,5,7,8,10], "harmonic": [0,2,3,5,7,8,11], "pentatonic": [0,2,4,7,9,12,14]}
def voice_(kind, f, d):
    t = t_(d); atk = lambda a: np.minimum(1, t / a); rel = np.minimum(1, np.maximum(0, d - t) / .08)
    if kind == "pizz": return pluck(f, d)
    if kind == "bells": return sum(a * sine(f * m, d) for m, a in [(2, 1), (5.4, .35), (8.9, .15)]) * np.exp(-t * 4) * atk(.003) * .6
    if kind == "flute": return (sine(f * (1 + .004 * np.sin(2 * np.pi * 5 * t)), d) + .12 * sine(f * 2, d) + .03 * band(noise(d), f, f * 4)) * atk(.06) * rel * .55
    if kind == "marimba": return (sine(f, d) + .3 * sine(f * 3.9, d) * np.exp(-t * 14)) * np.exp(-t * 7) * atk(.004)
    if kind == "strings": return sum(sine(f * m, d) / k for k in range(1, 6) for m in (k * .997, k * 1.003)) * atk(.18) * rel * .18
    if kind == "organ": return (sine(f, d) + .5 * sine(f * 2, d) + .25 * sine(f * 3, d)) * atk(.03) * rel * .4
    die("unknown lead " + kind)
def synth(c, dur):
    out_ = np.zeros(int(dur * SR) + SR); beat = 60 / c["bpm"]; sc = SCALES[c["scale"]]; cache = {}
    def nt(k, m, d):
        key = (k, m, round(d, 3))
        if key not in cache: cache[key] = voice_(k, hz(m), d)
        return cache[key]
    deg = lambda n: c["root"] + sc[n % len(sc)] + 12 * (n // len(sc))
    pat = [[0,1,2,1,0,2,1,2], [0,2,1,2], [2,1,0,1,2,2,1,0], [0,0,2,1]][int(hashlib.sha256(sig(c).encode()).hexdigest(), 16) % 4]
    step = 1 if c["lead"] in ("strings", "organ", "flute") else .5
    bar, t0 = 0, 0.0
    while t0 < dur:
        ch = [deg(c["prog"][bar % len(c["prog"])] + i) for i in (0, 2, 4)]
        for k in (0, 2): add_at(out_, nt("marimba" if c["lead"] == "bells" else "organ" if c["lead"] == "strings" else "pizz", ch[0] - 12, beat * 1.8), t0 + k * beat, .5)
        for i in range(int(4 / step)):
            if (i + bar) % 7 != 6: add_at(out_, nt(c["lead"], ch[pat[(i + bar) % len(pat)]] + 12, beat * step * 1.6), t0 + i * step * beat, .45)
        r = c.get("rhythm", "none")
        for i in range(4):
            if r == "tick": add_at(out_, tick() * .25, t0 + i * beat + beat / 2)
            if r == "drum": add_at(out_, thump(70 if i % 2 == 0 else 110, .25) * (.45 if i % 2 == 0 else .2), t0 + i * beat)
            if r == "shaker": add_at(out_, band(noise(.09), 4000, 9000) * np.exp(-t_(.09) * 45) * .25, t0 + i * beat + beat / 2)
        bar += 1; t0 += 4 * beat
    return out_[:int(dur * SR)]
def load(path, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float); return np.resize(x, int(dur * SR))
mus = np.zeros(N); MEND = T(MUSIC_END); XF = .25
for i, c in enumerate(CUES):
    start = T(c["from"]); end = T(CUES[i + 1]["from"]) + XF if i + 1 < len(CUES) else MEND
    x = load(c["file"], end - start) if "file" in c else synth(c, end - start)
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .12
    n = min(int(XF * SR), len(x) // 2); x[-n:] *= np.linspace(1, 0, n)
    if i: x[:n] *= np.linspace(0, 1, n)
    j = int(start * SR); m = min(len(x), N - j); mus[j:j + m] += x[:m]
i = int(MEND * SR); fade = int(.04 * SR); mus[i:] = 0; mus[max(0, i - fade):i] *= np.linspace(1, 0, min(fade, i))
# the drone: starts as the music cuts, runs to the last frame, about 8 dB under the cues
if N > i:
    root = next((c["root"] for c in reversed(CUES) if "root" in c), 50) - 24; d = (N - i) / SR; t = t_(d)
    dr = (sine(hz(root), d) + .7 * sine(hz(root) * 1.006, d) + .4 * sine(hz(root + 7), d) + .25 * sine(hz(root + 12) * .997, d))
    dr *= np.minimum(1, t / .5) * (1 + .15 * np.sin(2 * np.pi * .35 * t))
    dr = dr / (np.sqrt(np.mean(dr ** 2)) + 1e-9) * .12 * 10 ** (-8 / 20)
    mus[i:i + len(dr)] += dr[:N - i]
save("work/music.wav", mus * min(1, .95 / (np.abs(mus).max() + 1e-9)))
json.dump({"music_end": MEND, "slug": SLUG}, open("work/audio_meta.json", "w"))
json.dump([v for v in led if v["slug"] != SLUG] + [{"slug": SLUG, "sigs": sigs, "tunes": tunes, "moods": [c.get("mood", "") for c in CUES]}], open(LEDGER, "w"), indent=1)
print(f"ok: {len(CUES)} cues, drone {max(0, DUR - MEND):.1f} s after the twist")
