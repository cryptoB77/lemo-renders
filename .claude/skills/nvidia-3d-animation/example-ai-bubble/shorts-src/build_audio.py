# Builds per-Short audio: padded voice, SFX stem (on planned events), music bed (cue from plan offset, 2 s fade-out).
import json, os, subprocess, numpy as np, wave
D = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/nvidia-3d-work/StickStory-Pack'
SFX = f'{R}/00-setup/engine/public/sfx'; MUS = '/home/user/StickStory-Pack/02-videos/ai-bubble-nov-2026/music'; SR = 48000
plan = json.load(open(f'{D}/plan.json'))
def load(path, ch=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()
def save(path, a):
    a = np.clip(a, -1, 1); b = (a * 32767).astype('<i2')
    with wave.open(path, 'wb') as w: w.setnchannels(a.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b.tobytes())
CUE = {}
def sfx(name): 
    if name not in CUE: CUE[name] = load(f'{SFX}/{name}.wav')
    return CUE[name]
EV = {
 'a': lambda c, e: [(c[1], 'boom', -4), (0.3, 'swoosh_up', -10), (1.5, 'pop', -8), (c[2], 'whoosh', -10), (e['days'], 'powerup', -10), (c[3], 'whoosh', -12), (e['reversed'], 'thud', -6),
       (c[4], 'whip', -10), (c[5], 'whoosh', -12), (e['usgov'], 'pop', -10), (e['norisk'], 'thud', -6), (c[6], 'whoosh', -10), (e['pct'], 'boom', -6), (c[7], 'whip', -10), (e['c952b'], 'powerup', -8),
       (e['session'], 'pop', -10), (c[8], 'whoosh', -10), (e['lost1'], 'whip', -10), (e['lost2'], 'womp', -10), (e['gotback'], 'sparkle', -10), (c[8] + 0.4, 'thud', -6), (e['sec'], 'boom', -8)],
 'b': lambda c, e: [(c[1], 'boom', -4), (0.4, 'swoosh_up', -10), (e['c2t'], 'pop', -8), (c[2], 'whoosh', -10), (e['ringbill'], 'marker', -10), (c[3], 'whoosh', -10), (e['house'], 'pop', -10), (e['senate'], 'pop', -10),
       (c[4], 'whoosh', -10), (e['power'], 'beam', -12), (e['towns'], 'pop', -12), (e['bills'], 'error', -12), (c[5], 'whip', -10), (e['rules'], 'click', -8), (e['slower'], 'click', -8), (e['fewer'], 'click', -8),
       (e['sell'], 'thud', -6), (c[6], 'whoosh', -10), (e['rout'], 'boom', -6), (e['pct'], 'boom', -6), (c[7], 'whoosh', -10), (e['r1'] + 0.3, 'pop', -10), (e['r2'] + 0.4, 'pop', -10), (e['wiped'], 'thud', -6),
       (c[7], 'whoosh', -12), (e['ceo'], 'click', -4), (e['ceo'] + 0.02, 'womp', -12)],
 'c': lambda c, e: [(c[1], 'boom', -4)] + [(0.32 * k, 'tick', -16) for k in range(1, 14)] + [(2.9, 'pop', -8), (c[2], 'whoosh', -10),
       (e['amazon'], 'pop', -10), (e['alphabet'], 'pop', -10), (e['microsoft'], 'pop', -10), (e['meta'], 'pop', -10), (e['c730b'], 'powerup', -8), (e['year'], 'pop', -12),
       (c[3], 'whoosh', -10), (c[2] + 1.9, 'pop', -8), (e['dayb'], 'powerup', -10), (c[4], 'whoosh', -10), (e['pct'], 'boom', -6), (c[5], 'whip', -10), (e['chips'], 'thud', -6), (e['nvidia'], 'sparkle', -10),
       (c[6], 'whoosh', -10), (e['tag'], 'pop', -10), (e['many'], 'swoosh_up', -10), (c[7] if len(c) > 7 else 999, 'whoosh', -10), (e['bill'], 'marker', -10), (e['profit'], 'marker', -10), (e['crack'], 'boom', -5)],
}
for k, P in plan.items():
    n = int(round(P['dur'] * SR)); out = f'{D}/{k}'
    vo = load(f'{out}/vo_raw.mp3', 1)[:, 0]; v = np.zeros(n, np.float32); v[:min(n, len(vo))] = vo[:n]
    save(f'{out}/vo_pad.wav', np.stack([v, v], 1))
    st = np.zeros((n, 2), np.float32); log = []
    for t, name, db in EV[k](P['cuts'], P['events']):
        if t >= P['dur'] - 0.05: continue
        a = sfx(name) * (10 ** (db / 20)); i = int(t * SR); j = min(n, i + len(a)); st[i:j] += a[:j - i]; log.append((round(t, 3), name, db))
    save(f'{out}/sfx.wav', st)
    mix = np.stack([v, v], 1) + st; save(f'{out}/mix_vs.wav', mix)
    m = load(f'{MUS}/cue_{P["cue"]}.mp3'); o = int(P['offset'] * SR); bed = m[o:o + n].copy()
    if len(bed) < n: bed = np.concatenate([bed, np.zeros((n - len(bed), 2), np.float32)])
    fi = int(0.03 * SR); bed[:fi] *= np.linspace(0, 1, fi)[:, None]   # 30 ms de-click only (hook hit is later)
    fo = int(2.0 * SR); bed[-fo:] *= np.linspace(1, 0, fo)[:, None]
    save(f'{out}/bed.wav', bed)
    json.dump(log, open(f'{out}/sfx_cues.json', 'w'))
    print(k, 'dur', P['dur'], 'sfx', len(log), 'music', P['cue'], 'from', P['offset'])
