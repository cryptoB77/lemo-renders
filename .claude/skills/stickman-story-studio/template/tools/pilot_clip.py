#!/usr/bin/env python3
"""Cut the 60-second pilot clip: the rendered 1800-frame picture + the EXISTING voice, music and sfx.

No audio is regenerated. The gains are computed exactly as cadaver/finish.py computes them for the
whole film (music at voice_LUFS - 6 dB measured over the music's active span, sfx at -14 dB, master
to -14 LUFS with the same brickwall limiter), so the clip's balance is the balance the finished
film will have - otherwise the owner would be judging pace and sound against a mix that is not the
real one.

Usage: python3 -I tools/pilot_clip.py <picture.mp4> <out.mp4> [seconds]
"""
import subprocess, re, sys, os, wave
import numpy as np

PIC, OUT = sys.argv[1], sys.argv[2]
DUR = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
V1 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "..", "cadaver")
VOICE = os.path.join(V1, "work", "voice.wav")   # 507.200 s, the locked voice length
MUSIC = os.path.join(V1, "work", "music.wav")
SFX = os.path.join(V1, "work", "sfx.wav")
MUSIC_REL, SFX_DB = -6.0, -14.0
WORK = "out/clip"
os.makedirs(WORK, exist_ok=True)

def run(c):
    return subprocess.run(c, capture_output=True, text=True).stderr

def lufs(f, t=None):
    s = run(["ffmpeg", "-hide_banner", "-nostats"] + (["-t", str(t)] if t else []) +
            ["-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"])
    return (float(re.findall(r"I:\s+(-?[\d.]+) LUFS", s)[-1]),
            float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", s)[-1]))

w = wave.open(MUSIC)
m = np.frombuffer(w.readframes(w.getnframes()), np.int16)
nz = np.nonzero(np.abs(m) > 30)[0]
m_end = (nz[-1] + 1) / w.getframerate()
v_i, _ = lufs(VOICE)
m_i, _ = lufs(MUSIC, m_end)
m_gain = v_i + MUSIC_REL - m_i
print("voice %.1f LUFS | music %.1f LUFS over %.1fs -> %+.1f dB | sfx %+.1f dB | clip %.2fs"
      % (v_i, m_i, m_end, m_gain, SFX_DB, DUR))

pre = os.path.join(WORK, "premix.wav")
run(["ffmpeg", "-y", "-i", VOICE, "-i", MUSIC, "-i", SFX, "-filter_complex",
     "[0]atrim=0:%f[v];[1]atrim=0:%f,volume=%.2fdB[m];[2]atrim=0:%f,volume=%.1fdB[s];"
     "[v][m][s]amix=inputs=3:normalize=0:duration=longest" % (DUR, DUR, m_gain, DUR, SFX_DB),
     "-ar", "48000", pre])
p_i, _ = lufs(pre)
g = -14 - p_i
mix = os.path.join(WORK, "mix.wav")
for _ in range(4):
    run(["ffmpeg", "-y", "-i", pre, "-af",
         # finish.py uses limit=0.8 (-1.94 dBFS SAMPLE peak), but the rule is -1 dB TRUE peak, and
         # a sample limiter does not bound inter-sample peaks: the first pass measured -0.8 dBTP,
         # 0.2 dB over. 0.72 (-2.85 dBFS) leaves room for the overshoot.
         "volume=%.2fdB,alimiter=limit=0.72:attack=2:release=60:level=disabled" % g,
         "-ar", "48000", mix])
    i, pk = lufs(mix)
    if abs(i + 14) <= 0.2:
        break
    g += -14 - i
print("mix %.1f LUFS, peak %.1f dBFS" % (i, pk))

run(["ffmpeg", "-y", "-i", PIC, "-i", mix, "-map", "0:v:0", "-map", "1:a:0",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT])
probe = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                        "-show_entries", "stream=nb_read_packets,width,height,r_frame_rate",
                        "-show_entries", "format=duration", "-of", "csv=p=0", OUT],
                       capture_output=True, text=True).stdout.strip()
has_a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                        "stream=codec_name,channels,sample_rate", "-of", "csv=p=0", OUT],
                       capture_output=True, text=True).stdout.strip()
print("clip: %s | audio: %s | %s" % (probe.replace("\n", " "), has_a, OUT))
