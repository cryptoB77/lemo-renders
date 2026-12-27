import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
N, F = "am_michael", "am_puck"
LINES = [(N,"This stopwatch says nine minutes."), (N,"You have not taken one breath."), (F,"Okay. Not funny. Come up!"), (N,"Most people manage about a minute."),
 (N,"Your best friend just managed fifty seconds."), (None,"TITLE"), (F,"Bet you can't bring me that anchor."), (F,"It's ninety metres down."), (N,"So you dive."),
 (N,"Past the last of the sunlight."), (N,"Past where sport divers turn back."), (N,"And there it is."), (N,"Air is not your problem."), (N,"But the sea is crushing you."),
 (N,"And the anchor weighs more than you do."), (N,"Then something pulls back.")]
sr = 24000; out = [np.zeros(int(.05*sr), np.float32)]; t = .05; times = []
for i, (v, l) in enumerate(LINES):
    if v is None: a = np.zeros(int(1.5*sr), np.float32)
    else:
        a, sr = k.create(l, voice=v, speed=1.12, lang="en-us"); idx = np.where(np.abs(a) > .012)[0]; a = a[max(0, idx[0]-400): idx[-1]+1200].astype(np.float32)
    gap = .12; times.append([round(t, 3), round(t+len(a)/sr, 3), l, v]); out += [a, np.zeros(int(gap*sr), np.float32)]; t += len(a)/sr + gap
x = np.concatenate(out + [np.zeros(int(.9*sr), np.float32)]); sf.write("voice.wav", x, sr); json.dump({"dur": len(x)/sr, "lines": times}, open("timing.json", "w"))
print(round(len(x)/sr, 1), [round(b-a, 1) for a, b, *_ in times])
