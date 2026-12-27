import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
LINES = ["This stopwatch says nine minutes.", "And you are still under water.", "Most people manage about one minute.", "Then they have to come up.",
 "What if you never had to?", "Your friends burst up, gasping.", "You just stay down, and wave.", "So you swim deeper.",
 "Past the last of the sunlight.", "Past where sport divers turn back.", "And that is where you find the problem.", "Your lungs are fine.",
 "But the sea is crushing you.", "And nobody can follow you down."]
out, t, times = [], 0.15, []; sr = 24000
out.append(np.zeros(int(t * sr), np.float32))
for i, l in enumerate(LINES):
    a, sr = k.create(l, voice="am_michael", speed=1.08, lang="en-us")
    idx = np.where(np.abs(a) > 0.012)[0]; a = a[max(0, idx[0] - 500): idx[-1] + 1500].astype(np.float32)
    times.append([round(t, 3), round(t + len(a) / sr, 3), l]); gap = 0.62 if i in (3, 9) else 0.26
    out += [a, np.zeros(int(gap * sr), np.float32)]; t += len(a) / sr + gap
x = np.concatenate(out + [np.zeros(int(0.7 * sr), np.float32)])
sf.write("voice.wav", x, sr); json.dump({"dur": len(x) / sr, "lines": times}, open("timing.json", "w"))
print(len(x) / sr, [round(b - a, 1) for a, b, _ in times])
