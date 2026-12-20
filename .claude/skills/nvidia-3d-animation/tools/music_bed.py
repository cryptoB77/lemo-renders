#!/usr/bin/env python3
"""music_bed.py: build one music bed from several Suno cues, placed on the story's cuts (voice is the clock).
Usage: python3 -I music_bed.py plan.json out/music_bed.wav
plan.json:
{"total": 484.722, "music_dir": "music",
 "cues": [
   {"file": "cue_A1.mp3", "start": 0.05,   "anchor": 0.726, "end": 129.41,  "loop": [4.0, 55.5]},
   {"file": "cue_B0.mp3", "start": 129.41, "anchor": 0.168, "end": 312.771, "loop": [8.5, 74.5]},
   {"file": "cue_C0.mp3", "start": 312.771,"anchor": 0.296, "end": 355.97},
   {"file": "cue_D0.mp3", "start": 355.97, "anchor": 42.98, "end": 484.722}]}
- start  = video time (s) where the cue's anchor hit must land (a cut, a crack title boom, the twist whip).
- anchor = time (s) of a real hit IN THE CUE FILE (from `listen.py hits FILE --band low`); playback starts on it.
- end    = video time where the cue stops (0.25 s fade, overlapping the next cue; the last cue gets a 2 s fade-out).
- loop   = optional body window [a, z] (s) in the cue file; used only if the cue is shorter than end-start.
           Jumps happen between bar-aligned beats (8-beat multiples) with the closest chroma+MFCC match, 40 ms crossfade.
Writes <out>.wav (48 kHz stereo) and <out>_build.json (offsets, loop points and their similarity)."""
import sys, json, numpy as np, librosa, soundfile as sf

plan = json.load(open(sys.argv[1])); OUT = sys.argv[2]
SR = 48000; TOTAL = float(plan["total"]); MD = plan.get("music_dir", ".")

def load(f):
    y, _ = librosa.load(f"{MD}/{f}", sr=SR, mono=False)
    return y if y.ndim == 2 else np.vstack([y, y])

def grid(y):
    m = librosa.to_mono(y)
    _, b = librosa.beat.beat_track(y=m, sr=SR, hop_length=512, units="time")
    per = float(np.median(np.diff(b)))  # Suno tracks are steady (0.93-0.99): extend the measured beat over the whole file
    b = np.arange(b[0] % per, len(m) / SR, per)
    ch = librosa.feature.chroma_cqt(y=m, sr=SR, hop_length=512)
    mf = librosa.feature.mfcc(y=m, sr=SR, hop_length=512, n_mfcc=13)
    feat = np.vstack([ch / (np.linalg.norm(ch, axis=0) + 1e-9), mf / (np.linalg.norm(mf, axis=0) + 1e-9)])
    return b, feat

def fe(feat, t, n=40):
    i = int(t * SR / 512); return feat[:, i:i + n].flatten()

def loop_points(b, feat, a, z):
    best = None
    for i in [i for i, t in enumerate(b) if abs(t - a) < 3.0]:
        for j in [j for j, t in enumerate(b) if abs(t - z) < 12.0]:
            if j <= i or (j - i) % 8: continue
            u, v = fe(feat, b[i]), fe(feat, b[j]); k = min(len(u), len(v))
            s = float(np.dot(u[:k], v[:k]) / (np.linalg.norm(u[:k]) * np.linalg.norm(v[:k]) + 1e-9))
            if best is None or s > best[0]: best = (s, float(b[i]), float(b[j]))
    if best is None: sys.exit(f"no bar-aligned loop found in window {a}-{z}: widen the window")
    return best

def xfade(a, b, n):
    w = np.linspace(0, 1, n); return np.hstack([a[:, :-n], a[:, -n:] * np.cos(w * np.pi / 2) + b[:, :n] * np.sin(w * np.pi / 2), b[:, n:]])

bed = np.zeros((2, int(TOTAL * SR) + SR)); log = []
for c in plan["cues"]:
    y = load(c["file"]); need = c["end"] - c["start"]; off = float(c["anchor"])
    seg = y[:, int(off * SR):]; info = {"file": c["file"], "video_start": c["start"], "file_offset": off, "video_end": c["end"]}
    if c.get("loop") and seg.shape[1] / SR < need:
        b, feat = grid(y); s, la, lz = loop_points(b, feat, *c["loop"])
        info["loop"] = [round(la, 3), round(lz, 3), round(s, 3)]
        out = y[:, int(off * SR):int(lz * SR)]; piece = y[:, int(la * SR):int(lz * SR)]
        while out.shape[1] / SR < need + 1: out = xfade(out, piece, int(0.04 * SR))
        seg = out
    elif seg.shape[1] / SR < need:
        info["warning"] = f"cue is {seg.shape[1]/SR:.1f}s but needs {need:.1f}s and has no loop window: silence after it"
    last = c["end"] >= TOTAL - 0.01
    seg = seg[:, :int(need * SR) + (0 if last else int(0.25 * SR))].copy()
    k = int((2.0 if last else 0.25) * SR); k = min(k, seg.shape[1]); seg[:, -k:] *= np.linspace(1, 0, k)
    if c["start"] > 0.1: k = int(0.02 * SR); seg[:, :k] *= np.linspace(0, 1, k)
    p = int(c["start"] * SR); n = min(seg.shape[1], bed.shape[1] - p); bed[:, p:p + n] += seg[:, :n]
    log.append(info)
sf.write(OUT, bed[:, :int(TOTAL * SR)].T, SR)
json.dump(log, open(OUT.rsplit(".", 1)[0] + "_build.json", "w"), indent=1); print(json.dumps(log, indent=1))
