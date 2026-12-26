# python3 finish.py <out.mp4> [--music-db -6] [--sfx-db -14] [--thumbs 60,440,1810]
# Mix voice.wav + work/music.wav + work/sfx.wav, master to -14 LUFS / true peak <= -1 dB, encode H.264 CRF 17 + AAC 256k
# from out/frames/f_%05d.jpg, write <out>.srt from work/phrases.json, then QA (frame count, black frames, frozen stretches, loudness) and copy thumbnail frames.
# --music-db: music loudness relative to the voice WHILE IT SPEAKS (measured up to the twist, drone excluded).
# In the gaps the music comes up 3 dB (ducking, as in the original engine).
# SFX (master prompt step 13): level = 50% of the voice (-6 dB, --sfx-db), peaks capped at 0.7 x the voice peak. Measured, not guessed.
import subprocess, re, sys, os, shutil, glob, wave
args = sys.argv[1:]; OUT = args[0]
opt = lambda k, d: args[args.index("--" + k) + 1] if "--" + k in args else d
MUSIC_REL, SFX_DB = float(opt("music-db", -6)), float(opt("sfx-db", -6))
THUMBS = [int(x) for x in opt("thumbs", "").split(",") if x]
def thumb_check():   # master prompt step 16: emotional expression, dramatic setting, strong lighting
    import json
    try: per = json.load(open("web/gate.json"))["../story.js"]["perShot"]
    except (FileNotFoundError, KeyError): sys.exit("finish.py: run gate.mjs first")
    for x in THUMBS:
        s = next((s for s in per if s["a"] <= x < s["b"]), None)
        if not s or not set(s["exprs"]) - {"neutral", "smile_closed"} or s["light"] == "day":
            sys.exit(f"finish.py REFUSED thumbnail frame {x}: pick an emotional expression under strong light (golden, night or lamp) in a dramatic set")
if THUMBS: thumb_check()
FR = sorted(glob.glob("out/frames/f_*.jpg")); NF = len(FR); DUR = NF / 30
def run(c): return subprocess.run(c, capture_output=True, text=True).stderr
def lufs(f, t=None):
    s = run(["ffmpeg", "-hide_banner", "-nostats"] + (["-t", str(t)] if t else []) + ["-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"])
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", s)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", s)[-1])
import json, numpy as np
meta = json.load(open("work/audio_meta.json")); m_end = meta["music_end"]   # written by audio.py
v_i, _ = lufs("voice.wav"); m_i, _ = lufs("work/music.wav", m_end)
m_gain = v_i + MUSIC_REL - m_i
def pcm(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
def duck_curve(n, sr=48000, depth=-3.0, pre=.08, post=.12, att=.07, rel=.45):
    """0 dB while the voice speaks, +3 dB in the gaps: keyed from work/words.json, not from the audio."""
    ctl = np.zeros(int(n / sr * 1000) + 2)
    for w in json.load(open("work/words.json")): ctl[max(0, int((w["s"] - pre) * 1000)):int((w["e"] + post) * 1000)] = 1
    ka, kr, e = 1 - np.exp(-1 / (att * 1000)), 1 - np.exp(-1 / (rel * 1000)), 0.0
    for i, t in enumerate(ctl): e += (t - e) * (ka if t > e else kr); ctl[i] = e
    return 10 ** (np.interp(np.arange(n) / sr, np.arange(len(ctl)) / 1000, -depth * (1 - ctl)) / 20)
def level(x, n=2400):   # RMS of the parts that actually sound (50 ms blocks within 30 dB of the loudest)
    p = (x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1); return 10 * np.log10(p[p > p.max() * 1e-3].mean() + 1e-20)
voice, sfx = pcm("voice.wav"), pcm("work/sfx.wav")
v_rms, v_pk = level(voice), np.abs(voice).max(); cap = .7 * v_pk
sfx = sfx * 10 ** ((v_rms + SFX_DB - level(sfx)) / 20)
# peak limiter: smooth gain that never lets a sample pass the cap
need = np.minimum(1, cap / (np.abs(sfx) + 1e-12)); w = 240; k = len(need) // w + 1
blk = np.pad(need, (0, k * w - len(need)), constant_values=1).reshape(k, w).min(1)
blk = np.minimum(np.minimum(blk, np.r_[blk[1:], 1]), np.r_[1, blk[:-1]])
sfx = np.clip(sfx * np.interp(np.arange(len(sfx)), np.arange(k) * w + w / 2, blk), -cap, cap)
wv = wave.open("work/sfx_capped.wav", "wb"); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(48000); wv.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); wv.close()
done = pcm("work/sfx_capped.wav"); sfx_rel, sfx_pk = level(done) - v_rms, np.abs(done).max() / v_pk
sfx_ok = sfx_pk <= .705 and sfx_rel <= SFX_DB + .5 and sfx_rel >= SFX_DB - 3
sfx_line = f"sfx {sfx_rel:+.1f} dB vs voice (target {SFX_DB:+.0f}), peak {sfx_pk:.2f} x voice peak (cap 0.70)"
def write(p, x):
    w_ = wave.open(p, "wb"); w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(48000); w_.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w_.close()
mus = pcm("work/music.wav"); duck = duck_curve(len(mus)); write("work/music_ducked.wav", mus * duck)
print(f"duck: music {20 * np.log10(duck.max() / duck.min()):.1f} dB lower while the voice speaks")
print(f"frames {NF} ({DUR:.2f}s) | voice {v_i} LUFS | music {m_i} LUFS over {m_end:.1f}s -> gain {m_gain:+.1f} dB | {sfx_line}")
run(["ffmpeg", "-y", "-i", "voice.wav", "-i", "work/music_ducked.wav", "-i", "work/sfx_capped.wav", "-filter_complex",
     f"[0]apad=whole_dur={DUR}[v];[1]volume={m_gain:.2f}dB[m];[2]anull[s];[v][m][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:{DUR}",
     "-ar", "48000", "work/premix.wav"])
p_i, _ = lufs("work/premix.wav"); g = -14 - p_i
lim = 0.8
for _ in range(6):  # gain + limiter at 4x sample rate (true peak), re-measure and correct
    run(["ffmpeg", "-y", "-i", "work/premix.wav", "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit={lim:.3f}:attack=2:release=60:level=disabled,aresample=48000", "-ar", "48000", "work/mix.wav"])
    i, pk = lufs("work/mix.wav")
    if abs(i + 14) <= 0.2 and pk <= -1.3: break
    if pk > -1.3: lim *= 10 ** ((-1.5 - pk) / 20)   # leave room for the AAC encode
    g += -14 - i
print(f"mix {i} LUFS, peak {pk} dBFS")
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
run(["ffmpeg", "-y", "-framerate", "30", "-i", "out/frames/f_%05d.jpg", "-i", "work/mix.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-profile:v", "high",
     "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", OUT])
# ---- captions (.srt beside the MP4; Lemo rule: every video ships one) ----
def ts(fr): ms = round(fr / 30 * 1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
ph = json.load(open("work/phrases.json")); srt = os.path.splitext(OUT)[0] + ".srt"
open(srt, "w").write("\n".join(f"{i+1}\n{ts(p['f0'])} --> {ts(p['f1'])}\n{p['text']}\n" for i, p in enumerate(ph)))
print(f"captions -> {srt} ({len(ph)} lines)")
# ---- QA ----
probe = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames,width,height", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout.strip()
black = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", run(["ffmpeg", "-i", OUT, "-vf", "blackdetect=d=0.1:pix_th=0.08", "-an", "-f", "null", "-"]))
frozen = re.findall(r"freeze_start: ([\d.]+)[\s\S]*?freeze_duration: ([\d.]+)", run(["ffmpeg", "-i", OUT, "-vf", "freezedetect=n=0.0005:d=0.4", "-an", "-f", "null", "-"]))
fi, fpk = lufs(OUT)
ok = probe.endswith(str(NF)) and not black and not frozen and abs(fi + 14) <= 0.5 and fpk <= -1.0 and sfx_ok
print(f"QA {'PASS' if ok else 'FAIL'} | video {probe} | black {black or 'none'} | frozen>=0.4s {frozen or 'none'} | {fi} LUFS, peak {fpk} dBFS | {sfx_line}{'' if sfx_ok else ' <- FAIL'}")
if THUMBS:
    os.makedirs("out/thumbs", exist_ok=True)
    for f in THUMBS: shutil.copy(f"out/frames/f_{f:05d}.jpg", f"out/thumbs/thumb_f{f:05d}.jpg")
    print("thumb candidates -> out/thumbs/")
