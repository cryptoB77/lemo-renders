import json, numpy as np, soundfile as sf
T = json.load(open("timing.json")); sr = 24000; N = int(T["dur"]*sr); v, _ = sf.read("voice.wav"); v = v[:N].astype(np.float64); L = [l[0] for l in T["lines"]]
rng = np.random.default_rng(4)
def add(buf, at, x):
    i = max(0, int(at*sr)); j = min(N, i+len(x))
    if i < N: buf[i:j] += x[:j-i]
def lp(x, k):
    c = np.cumsum(np.concatenate([np.zeros(k), x])); return (c[k:]-c[:-k])/k
bed = np.zeros(N)
for a, b, f, pulse in [(0, L[5], (220,277,330), 0), (L[5], L[6], (147,220,294), 0), (L[6], L[8], (247,311,370), 2.0), (L[8], L[11], (175,220,262), 2.4), (L[11], L[15], (110,131,165), 1.6), (L[15], T["dur"], (98,104,147), 3.2)]:
    n = int((b-a)*sr); t = np.arange(n)/sr; env = np.minimum(1, t/.15)*np.minimum(1, (b-a-t)/.15)
    tone = sum(np.sin(2*np.pi*h*t) + .3*np.sin(4*np.pi*h*t) for h in f)/3
    if pulse: tone = tone*(.55 + .45*np.maximum(0, np.sin(2*np.pi*pulse*t))**3)
    add(bed, a, env*tone)
fx = np.zeros(N)
def whoosh(d=.4): n = int(d*sr); return lp(rng.standard_normal(n), 14)*np.sin(np.linspace(0, np.pi, n))**2*1.6
def blip(f, d=.08): t = np.arange(int(d*sr))/sr; return np.sin(2*np.pi*(f+900*t/d)*t)*np.exp(-t*45)
def thud(d=.45, f=55): t = np.arange(int(d*sr))/sr; return np.sin(2*np.pi*f*t)*np.exp(-t*9)
for i in (8, 9): add(fx, L[i]-.2, whoosh(.55))
for i in (5, 13, 15): add(fx, L[i], thud())
add(fx, L[5]+.55, thud(.4, 80)); add(fx, L[11]+.9, thud(.3, 120)*.7); add(fx, L[15]+.4, thud(.6, 45)); add(fx, L[15]+.35, whoosh(.5))
for k in range(34): add(fx, rng.uniform(0, T["dur"]), blip(rng.uniform(300, 700))*.2)
for x in (.2, 1.2): add(fx, x, blip(1500, .05)*.6)
for x in np.arange(L[11], L[15], .82): add(fx, x, thud(.2)*.35); add(fx, x+.22, thud(.2)*.22)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-4]**2))
bed *= rms(v)/rms(bed)*10**(-10/20)          # the channel keeps music and effects 6-12 dB under the voice
fx = np.tanh(fx); fx *= np.abs(v).max()*.5/np.abs(fx).max()
m = v+bed+fx; sf.write("mix_raw.wav", m/np.abs(m).max()*.9, sr)
