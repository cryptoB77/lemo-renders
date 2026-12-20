# Rebuild the tightened voice from takeA with a known time map: pauses > 0.1 s are cut to 0.1 s (raised-cosine edges),
# then tempo 1.25 (ffmpeg atempo, linear). Writes voice.wav and work/timemap.json [[t_src, t_out], ...].
import numpy as np, subprocess, json, os, wave
os.makedirs("work", exist_ok=True)
SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice/takeA.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.float32).copy()
hop = 480; n = len(x) // hop
rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
db = 20 * np.log10(rms + 1e-9); quiet = db < -42
KEEP = 0.10; segs = []  # (src_start, src_end) kept
i = 0; cur = 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        dur = (j - i) * hop / SR
        K = 0.22 if dur > 0.45 else KEEP
        if dur > K:
            a = i * hop + int(K / 2 * SR); b = j * hop - int(K / 2 * SR)
            if i == 0: a = 0
            segs.append((cur, a)); cur = b
        i = j
    else: i += 1
segs.append((cur, len(x)))
out = []; tmap = []; t_out = 0.0; fade = 240
for a, b in segs:
    s = x[a:b].copy()
    if len(s) > 2 * fade:
        w = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade)); s[:fade] *= w; s[-fade:] *= w[::-1]
    tmap.append([a / SR, t_out]); out.append(s); t_out += len(s) / SR; tmap.append([b / SR, t_out])
y = np.concatenate(out)
with wave.open("work/tight.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
TEMPO = float(os.environ.get('TEMPO', 1.25))  # Shorts 1.25; longs: TEMPO=1.0 (natural pace, stretching a long voice sounds robotic)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "work/tight.wav", "-af", f"atempo={TEMPO},apad=pad_dur=0.6", "-ar", str(SR), "voice.wav"], check=True)
json.dump({"tempo": TEMPO, "map": tmap}, open("work/timemap.json", "w"))
print("src", len(x) / SR, "tight", t_out, "final", t_out / TEMPO + 0.6)
