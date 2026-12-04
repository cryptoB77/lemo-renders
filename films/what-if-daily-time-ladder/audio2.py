#!/usr/bin/env python3
"""Placeholder score + effects for the asteroid style test. 100% generated in code (original, no samples).
Every hit is placed on the exact frame of the picture event it belongs to (frame-snapped at 24 fps)."""
import numpy as np, soundfile as sf, json, os
ROOT = os.environ.get('FILM_ROOT', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.signal import butter, sosfilt

SR = 44100; DUR = 31.5; N = int(DUR * SR); FPS = 24
rs = np.random.RandomState(5)
def snap(t): return round(t * FPS) / FPS
def tt(n): return np.arange(n) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def noise(n, seed=None):
    r = rs if seed is None else np.random.RandomState(seed)
    return r.randn(n)
def fade(x, a=0.01, b=0.01):
    n = len(x); y = x.copy()
    na, nb = int(a * SR), int(b * SR)
    if na: y[:na] *= np.linspace(0, 1, na)
    if nb: y[-nb:] *= np.linspace(1, 0, nb)
    return y


# two stems: BED (drones, pads, wind, ambience; ducked under the voice) and HIT (thumps, ticks, boom)
BL = np.zeros(N); BR = np.zeros(N); HL = np.zeros(N); HR = np.zeros(N)
def _put(L_, R_, sig, t0, g=1.0, pan=0.0):
    i = int(t0 * SR); n = min(len(sig), N - i)
    if n <= 0: return
    L_[i:i + n] += sig[:n] * g * (1 - max(0, pan)); R_[i:i + n] += sig[:n] * g * (1 + min(0, pan))
def bed(sig, t0, g=1.0, pan=0.0): _put(BL, BR, sig, t0, g, pan)
def hit(sig, t0, g=1.0, pan=0.0): _put(HL, HR, sig, t0, g, pan)
def bed_st(sl, sr, t0, g=1.0):
    i = int(t0 * SR); n = min(len(sl), N - i)
    BL[i:i + n] += sl[:n] * g; BR[i:i + n] += sr[:n] * g
events = {}
def log(name, t): events.setdefault(name, []).append(snap(t))

IMP = snap(19.2)
# room tone
BL += lp(noise(N, 1), 900) * 0.0045; BR += lp(noise(N, 2), 900) * 0.0045

def drone(t0, t1, freqs, gains, level_pts):
    n = int((t1 - t0) * SR); t = tt(n); s = np.zeros(n)
    for f, g in zip(freqs, gains):
        s += g * (np.sin(2 * np.pi * f * t + rs.rand() * 6.28) + 0.25 * np.sin(2 * np.pi * 2 * f * t + rs.rand() * 6.28))
        s += g * 0.6 * np.sin(2 * np.pi * (f * 1.004) * t + rs.rand() * 6.28)
    lev = np.interp(t, [p[0] for p in level_pts], [p[1] for p in level_pts])
    return lp(s, 600) * lev * (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t))
bed(fade(drone(0, 18.45, [36.7, 73.4, 110.0], [1.0, 0.8, 0.4], [(0, 0.03), (3, 0.07), (18.45, 0.14)]), 0.05, 0.12), 0)
bed(fade(drone(18.4, 19.2, [36.7, 55.0], [1.0, 0.6], [(0, 0.06), (0.8, 0.06)]), 0.1, 0.05), 18.4)
bed(fade(drone(IMP, 29.5, [36.7, 55.0], [1.0, 0.6], [(0, 0.20), (3, 0.14), (8, 0.09), (10.3, 0.04)]), 0.02, 1.0), IMP)

def thump(f0=95, f1=42, dur=0.34, dec=9.0):
    n = int(dur * SR); t = tt(n)
    f = f1 + (f0 - f1) * np.exp(-t * 22)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * dec)
def tick(pitch=1850):
    n = int(0.09 * SR); t = tt(n)
    return bp(noise(n), 2200, 7000) * np.exp(-t * 70) * 0.5 + np.sin(2 * np.pi * pitch * t) * np.exp(-t * 45) * 0.45
def soft_thump(f0=70, dur=0.5, dec=6.0): return thump(f0, 34, dur, dec)

hit(thump(100, 40, 0.5, 6) * 0.9, snap(0.05)); hit(tick(1400) * 0.55, snap(0.05), 1.0, 0.2); log('hook', 0.05)
for t0 in (5.4, 9.2, 13.8):   # 30 DAYS, 1 HOUR
    hit(thump(90, 40, 0.4, 8) * (0.7 if t0 < 10 else 1.1), snap(t0)); hit(tick(1700) * (0.5 if t0 < 10 else 0.9), snap(t0), 1.0, -0.2); log('roll', t0)
for k, t0 in enumerate((16.2, 17.2, 18.2)):   # 3, 2, 1 seconds
    hit(thump(110, 46, 0.3, 11) * (0.6 + 0.12 * k), snap(t0)); hit(tick(1500 + 260 * k) * (0.5 + 0.08 * k), snap(t0)); log('tick', t0)

# riser 16.2 -> 18.2, stops dead before the impact
n = int(2.0 * SR); t = tt(n)
env = (t / 2.0) ** 2.0; nz = noise(n, 8); rz = np.zeros(n); edges = np.linspace(0, n, 9, dtype=int)
for k in range(8):
    lo = 400 * (1.55 ** k); hi = min(lo * 1.8, 16000)
    rz[edges[k]:edges[k + 1]] = bp(nz, lo, hi)[edges[k]:edges[k + 1]]
sweep = np.sin(2 * np.pi * np.cumsum(180 + 1400 * (t / 2.0) ** 2.0) / SR) * 0.3
bed(fade((rz * 0.9 + sweep) * env * 0.35, 0.05, 0.02), snap(16.2))

# impact
n = int(3.2 * SR); t = tt(n)
boom = np.tanh(np.sin(2 * np.pi * np.cumsum(28 + 70 * np.exp(-t * 3.2)) / SR) * np.exp(-t * 1.35) * 2.2)
boom = boom * np.minimum(1, t / 0.012)
big = boom + lp(noise(n, 31), 3500, 3) * np.exp(-t * 4.0) * 0.8 + lp(noise(n, 32), 140, 3) * np.exp(-t * 0.9) * 2.5 * 0.7
hit(big, IMP); log('impact', 19.2)
n = int(1.6 * SR); t = tt(n)
hit(bp(noise(n, 33), 300, 2500) * np.sin(np.pi * np.clip(t / 1.6, 0, 1)) ** 2 * 0.28, snap(19.3), 1.0, 0.3)

# wind / dust bed after impact
n = int(10.0 * SR); t = tt(n)
wl = bp(noise(n, 41), 180, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.17 * t)) * np.interp(t, [0, 1.5, 5, 10], [0.0, 0.09, 0.07, 0.02])
wr = bp(noise(n, 42), 180, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + 1)) * np.interp(t, [0, 1.5, 5, 10], [0.0, 0.09, 0.07, 0.02])
bed_st(wl, wr, IMP, 1.0)

# soft ambience: distant traffic that thins out, crowd murmur that rises then runs
n = int(14.0 * SR); t = tt(n)
traffic = lp(noise(n, 51), 260, 2) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * t)) * np.interp(t, [0, 9, 13.5, 14], [0.020, 0.020, 0.0, 0.0])
bed(traffic, 0, 1.0, 0.0)
n = int(7.0 * SR); t = tt(n)
murmur = bp(noise(n, 52), 280, 1400) * (0.55 + 0.45 * np.sin(2 * np.pi * 3.1 * t) * np.sin(2 * np.pi * 0.7 * t)) * np.interp(t, [0, 2.5, 6.2, 7.0], [0.0, 0.012, 0.030, 0.0])
bed(murmur, snap(9.6), 1.0, 0.3)

# post-impact milestone thumps (muffled) and the green return
for t0_, g in ((20.5, 0.5), (24.5, 0.5)):
    hit(lp(soft_thump(60, 0.8, 4.0), 160) * g * (1.8 if t0_ < 22 else 1.0), snap(t0_)); hit(tick(1100) * (0.8 if t0_ < 22 else 0.0), snap(t0_)); log('roll', t0_)
def pad(t0, t1, notes, level):
    n = int((t1 - t0) * SR); t = tt(n); s = np.zeros(n)
    for f in notes:
        for dt in (0.997, 1.0, 1.003): s += np.sin(2 * np.pi * f * dt * t + rs.rand() * 6.28)
    return lp(s, 1800) * np.interp(t, [0, 3.4, t1 - t0 - 1.5, t1 - t0], [0, 1, 0.8, 0]) * level
bed(pad(24.5, 31.5, [146.8, 185.0, 220.0, 293.7], 0.028), snap(24.5), 1.0, 0.1)
n = int(2.6 * SR); t = tt(n)
hit((np.sin(2 * np.pi * 880 * t) + 0.5 * np.sin(2 * np.pi * 1318.5 * t) + 0.25 * np.sin(2 * np.pi * 2217 * t)) * np.exp(-t * 2.0) * 0.12, snap(24.5)); log('chime', 24.5)

# ---------- voice (Diego, eleven_v4): each line laid at its own picture time, voice is the clock ----------
VO = [('l1', 0.46), ('l2', 2.48), ('l3', 9.72), ('l4', 14.07), ('l5', 20.5), ('l6', 25.07)]
vo = np.zeros(N)
voice_spans = []
for name, t0 in VO:
    y, sr = sf.read(os.path.join(ROOT, 'vo', f'{name}.wav'))
    assert sr == SR
    y = hp(y, 70)
    act = np.abs(y) > 0.02
    rms = np.sqrt(np.mean(y[act] ** 2)); y = y * (0.11 / rms)
    y = np.tanh(y * 1.4) / 1.4
    i = int(round(t0 * SR)); n = min(len(y), N - i); vo[i:i + n] += y[:n]
    idx = np.where(act)[0]; voice_spans.append((t0 + idx[0] / SR, t0 + idx[-1] / SR))
events['voice_spans'] = [(round(a, 2), round(b, 2)) for a, b in voice_spans]

# duck the bed under the voice (attack 0.15 s, release 0.45 s), not the hits
envv = np.zeros(N)
for a, b in voice_spans: envv[int((a - 0.1) * SR):int((b + 0.2) * SR)] = 1.0
from scipy.ndimage import uniform_filter1d
envs = uniform_filter1d(envv, int(0.3 * SR))
duck = 1 - 0.7 * np.clip(envs, 0, 1)
BL *= duck; BR *= duck

mix = np.stack([BL + HL + vo, BR + HR + vo], 1)
mix = np.tanh(mix * 0.9) / np.tanh(0.9)
fo = np.ones(N); nf = int(1.2 * SR); fo[-nf:] = np.linspace(1, 0, nf) ** 1.5
mix *= fo[:, None]
sf.write(os.path.join(ROOT, 'final', 'audio_raw.wav'), mix.astype(np.float32), SR, subtype='FLOAT')
json.dump(events, open(os.path.join(ROOT, 'final', 'audio_events.json'), 'w'), indent=1)
print(events)
