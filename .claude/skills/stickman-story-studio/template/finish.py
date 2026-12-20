# python3 finish.py <out.mp4> [--music-db -6] [--sfx-db -14] [--thumbs 60,440,1810]
# Mix voice.wav + work/music.wav + work/sfx.wav, master to -14 LUFS / true peak <= -1 dB, encode H.264 CRF 17 + AAC 256k
# from out/frames/f_%05d.jpg, write <out>.srt from work/phrases.json, then QA (frame count, black frames, frozen stretches, loudness) and copy thumbnail frames.
# --music-db: music loudness relative to the voice (measured over the music's active span). --sfx-db: SFX bus gain.
import subprocess, re, sys, os, shutil, glob, wave
args = sys.argv[1:]; OUT = args[0]
opt = lambda k, d: args[args.index("--" + k) + 1] if "--" + k in args else d
MUSIC_REL, SFX_DB = float(opt("music-db", -6)), float(opt("sfx-db", -14))
THUMBS = [int(x) for x in opt("thumbs", "").split(",") if x]
FR = sorted(glob.glob("out/frames/f_*.jpg")); NF = len(FR); DUR = NF / 30
def run(c): return subprocess.run(c, capture_output=True, text=True).stderr
def lufs(f, t=None):
    s = run(["ffmpeg", "-hide_banner", "-nostats"] + (["-t", str(t)] if t else []) + ["-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"])
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", s)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", s)[-1])
# music active span = until its last non-silent sample
w = wave.open("work/music.wav"); import numpy as np
m = np.frombuffer(w.readframes(w.getnframes()), np.int16); nz = np.nonzero(np.abs(m) > 30)[0]; m_end = (nz[-1] + 1) / w.getframerate()
v_i, _ = lufs("voice.wav"); m_i, _ = lufs("work/music.wav", m_end)
m_gain = v_i + MUSIC_REL - m_i
print(f"frames {NF} ({DUR:.2f}s) | voice {v_i} LUFS | music {m_i} LUFS over {m_end:.1f}s -> gain {m_gain:+.1f} dB | sfx {SFX_DB:+.1f} dB")
run(["ffmpeg", "-y", "-i", "voice.wav", "-i", "work/music.wav", "-i", "work/sfx.wav", "-filter_complex",
     f"[0]apad=whole_dur={DUR}[v];[1]volume={m_gain:.2f}dB[m];[2]volume={SFX_DB}dB[s];[v][m][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:{DUR}",
     "-ar", "48000", "work/premix.wav"])
p_i, _ = lufs("work/premix.wav"); g = -14 - p_i
for _ in range(4):  # gain + brickwall limiter, re-measure and correct
    run(["ffmpeg", "-y", "-i", "work/premix.wav", "-af", f"volume={g:.2f}dB,alimiter=limit=0.8:attack=2:release=60:level=disabled", "-ar", "48000", "work/mix.wav"])
    i, pk = lufs("work/mix.wav")
    if abs(i + 14) <= 0.2: break
    g += -14 - i
print(f"mix {i} LUFS, peak {pk} dBFS")
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
run(["ffmpeg", "-y", "-framerate", "30", "-i", "out/frames/f_%05d.jpg", "-i", "work/mix.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-profile:v", "high",
     "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", OUT])
# ---- captions (.srt beside the MP4; Lemo rule: every video ships one) ----
import json
def ts(fr): ms = round(fr / 30 * 1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
ph = json.load(open("work/phrases.json")); srt = os.path.splitext(OUT)[0] + ".srt"
open(srt, "w").write("\n".join(f"{i+1}\n{ts(p['f0'])} --> {ts(p['f1'])}\n{p['text']}\n" for i, p in enumerate(ph)))
print(f"captions -> {srt} ({len(ph)} lines)")
# ---- QA ----
probe = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames,width,height", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout.strip()
black = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", run(["ffmpeg", "-i", OUT, "-vf", "blackdetect=d=0.1:pix_th=0.08", "-an", "-f", "null", "-"]))
frozen = re.findall(r"freeze_start: ([\d.]+)[\s\S]*?freeze_duration: ([\d.]+)", run(["ffmpeg", "-i", OUT, "-vf", "freezedetect=n=0.0005:d=0.4", "-an", "-f", "null", "-"]))
fi, fpk = lufs(OUT)
ok = probe.endswith(str(NF)) and not black and not frozen and abs(fi + 14) <= 0.5 and fpk <= -1.0
print(f"QA {'PASS' if ok else 'FAIL'} | video {probe} | black {black or 'none'} | frozen>=0.4s {frozen or 'none'} | {fi} LUFS, peak {fpk} dBFS")
if THUMBS:
    os.makedirs("out/thumbs", exist_ok=True)
    for f in THUMBS: shutil.copy(f"out/frames/f_{f:05d}.jpg", f"out/thumbs/thumb_f{f:05d}.jpg")
    print("thumb candidates -> out/thumbs/")
