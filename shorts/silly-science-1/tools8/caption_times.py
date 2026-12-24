"""silly-science-1 C12 fix (final review M1): caption display times measured from the voice itself.
words_en.json stays as it is (the animation anchors). For a word that follows a pause (gap >= 0.12 s), the start is moved back to the
measured voice onset (10 ms RMS above -38 dBFS, searched back up to 0.45 s, never before the previous word's end). Every word then
shows for at least 5 frames (a short word pushes the next one's start, never the other way).  Writes caption_times.json:
[{"t": word, "f0": first frame, "f1": end frame (exclusive)}].   python3 -I tools8/caption_times.py"""
import json, numpy as np
FPS, MIN_F, THR = 30, 6, 10 ** (-38 / 20)
W = json.load(open("words_en.json"))
import subprocess
sr, ch = 48000, 1
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "voice_en.wav", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
x = x.reshape(-1, ch).mean(axis=1); hop = sr // 100; rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same"))[::hop]   # 10 ms steps
starts = []
for i, wd in enumerate(W):
    a = wd["a"]; prev_b = W[i - 1]["b"] if i else 0.0
    if i == 0 or a - prev_b >= 0.12:
        lo = max(prev_b + 0.02, a - 0.45)
        near = [k for k in range(int(a * 100) - 5, int(a * 100) + 6) if rms[k] > THR]   # a loud 10 ms step within 50 ms of 'a'
        if near:
            k = near[0]
            while k - 1 >= int(lo * 100) and rms[k - 1] > THR / 2.2: k -= 1                  # back along the SAME continuous sound to its onset
            a = min(a, k / 100)
    starts.append(a)
out = []; f_prev_end = 0
for i, wd in enumerate(W):
    f0 = max(round(starts[i] * FPS), f_prev_end)
    nxt = round(starts[i + 1] * FPS) if i + 1 < len(W) else None
    f1 = nxt if nxt is not None and starts[i + 1] - wd["b"] < 0.35 else round(wd["b"] * FPS) + 8
    f1 = max(f1, f0 + MIN_F)
    out.append({"t": wd["w"].replace('"', "").replace("“", "").replace("”", ""), "f0": f0, "f1": f1}); f_prev_end = f1 if nxt is not None and starts[i + 1] - wd["b"] < 0.35 else f0 + MIN_F
json.dump(out, open("caption_times.json", "w"), indent=0)
short = [o for o in out if o["f1"] - o["f0"] < MIN_F]; print(len(out), "words; shorter than 5 f:", len(short))
for name in ["Two", "Bek", "Tamu", "Dry", "Wet", "Boss", "Soon", "Water", "scientists", "You", "the"]:
    for i, wd in enumerate(W):
        if wd["w"].strip('"“”.,!?') == name and (i == 0 or wd["a"] - W[i - 1]["b"] >= 0.12): print(f"{name:10s} json {wd['a']:.2f} -> caption {out[i]['f0'] / FPS:.2f} s (f{out[i]['f0']}-{out[i]['f1']})")
