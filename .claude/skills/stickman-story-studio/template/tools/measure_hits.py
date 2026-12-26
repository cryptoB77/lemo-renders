#!/usr/bin/env python3
"""Measure where a stem's real hits land, and how far each planned cue hit is from one.

This is the `listen` skill's `hits` + `snap` job done in numpy. The listen skill itself could not
be used on this machine: librosa needs numba, numba needs llvmlite, and llvmlite has no wheel for
the Python 3.14 here and fails to build from source. Spectral-flux onset detection is what librosa's
onset_detect does underneath, so the numbers are comparable; they are measured, not guessed.

  python3 -I tools/measure_hits.py work/music.wav           # list the hits
  python3 -I tools/measure_hits.py work/music.wav --snap    # + distance from every planned cue hit
"""
import json, os, sys, wave

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import audio_cues as AC

FPS = AC.FPS

def read_wav(p):
    w = wave.open(p, "rb")
    sr = w.getframerate()
    n = w.getnframes()
    ch = w.getnchannels()
    raw = w.readframes(n)
    w.close()
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr

def onsets(x, sr, hop=512, win=2048, thresh=1.6, min_gap=0.09):
    """spectral flux onsets: positive change in magnitude spectrum, peak-picked"""
    nfr = 1 + (len(x) - win) // hop
    w = np.hanning(win)
    S = np.empty((nfr, win // 2 + 1))
    for i in range(nfr):
        S[i] = np.abs(np.fft.rfft(x[i * hop:i * hop + win] * w))
    flux = np.sqrt(np.maximum(0, np.diff(S, axis=0)) ** 2).sum(axis=1)
    flux = np.concatenate([[0.0], flux])
    # local mean threshold
    k = 21
    pad = np.pad(flux, (k, k), mode="edge")
    loc = np.array([pad[i:i + 2 * k + 1].mean() for i in range(len(flux))])
    cand = np.where(flux > loc * thresh)[0]
    out, last = [], -1e9
    for i in cand:
        t = i * hop / sr
        if t - last < min_gap:
            continue
        # keep only local maxima
        lo, hi = max(0, i - 3), min(len(flux), i + 4)
        if flux[i] < flux[lo:hi].max():
            continue
        out.append(round(t, 4))
        last = t
    return out, flux, hop

def main():
    p = sys.argv[1] if len(sys.argv) > 1 else "work/music.wav"
    x, sr = read_wav(os.path.join(HERE, p) if not os.path.isabs(p) else p)
    hits, flux, hop = onsets(x, sr)
    print("%s  %.1f s  %d hits detected" % (p, len(x) / sr, len(hits)))
    json.dump({"file": p, "sr": sr, "hits_s": hits},
              open(os.path.join(HERE, "work", "music_hits.json"), "w"), indent=1)

    if "--snap" not in sys.argv:
        for t in hits[:40]:
            print("   %7.3f s  (frame %5d)" % (t, round(t * FPS)))
        if len(hits) > 40:
            print("   ... %d more, full list in work/music_hits.json" % (len(hits) - 40))
        return

    H = np.array(hits)
    planned = [(c["id"], f, k) for c in AC.CUES for f, k in c["hits"]]
    planned += [("TAIL", AC.TAIL["low_hit"], "low"), ("TAIL", AC.TAIL["sting"], "bell")]
    rows, dists = [], []
    for cid, f, k in planned:
        t = f / FPS
        if len(H) == 0:
            continue
        j = int(np.argmin(np.abs(H - t)))
        d = H[j] - t
        rows.append((cid, f, k, round(d * 1000)))
        dists.append(abs(d))
    print("\nplanned hit -> nearest real onset")
    print("cue   frame  kind     distance")
    for cid, f, k, dms in rows:
        flag = "" if abs(dms) <= 50 else ("  <-- over 50 ms" if abs(dms) <= 150 else "  <-- NO HIT NEAR")
        print("%-5s %6d  %-7s %+5d ms%s" % (cid, f, k, dms, flag))
    d = np.array(dists)
    print("\nmedian distance %.0f ms, within 50 ms: %d of %d, within 100 ms: %d"
          % (np.median(d) * 1000, int((d <= 0.050).sum()), len(d), int((d <= 0.100).sum())))

main()
