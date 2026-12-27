#!/usr/bin/env python3
"""rulecheck.py: the master prompt's mechanical rules as a free PASS/WARN/FAIL check.
  python3 -I rulecheck.py script <script_spoken.txt> <target_minutes>      word count +-5 %, hook, digits spoken, sentence length
  python3 -I rulecheck.py video  <final.mp4> <vo.wav>                       1920x1080, 30 fps, h264+aac, length = voice + 1.0 s, loudness, black frames
  python3 -I rulecheck.py calm   <src/videos/<slug>/>                        calm camera: CalmFilm used, no shake, scene zoom <= 1.35,
                                                                            no bright flash, labels >= 50 px, footnotes >= 28 px
  python3 -I rulecheck.py thumbs <thumb1.jpg> <thumb2.jpg> <thumb3.jpg>     1280x720 JPG, 3 different files
  python3 -I rulecheck.py short  <final.mp4> <vo.wav> [<short.srt>]         1080x1920 (never 4K), 30 fps, h264+aac, 25-47 s,
                                                                            length = voice + 0.4-1.2 s, loudness, black frames,
                                                                            SRT spelling (NVIDIA, Huang, Nasdaq, Kress) and no "link in bio"
  (added 2026-12-14: Shorts mode, after the trailer Shorts of video 1 failed the 1920x1080 check by design)"""
import re, subprocess, sys, json, hashlib
R = []
def r(level, msg): R.append((level, msg)); print(f"{level:4} {msg}")
def sh(c): return subprocess.run(c, capture_output=True, text=True)
mode = sys.argv[1]
if mode == "script":
    t = open(sys.argv[2]).read(); mins = float(sys.argv[3]); w = len(t.split()); tgt = mins * 150
    r("PASS" if abs(w - tgt) <= tgt * 0.05 else "FAIL", f"words {w} vs target {tgt:.0f} (+-5 %, ~150 wpm)")
    first = " ".join(t.split()[:20]); r("PASS" if re.search(r"\b(\w+day|billion|trillion|million|percent|one|two|three|four|five|six|seven|eight|nine|ten|twenty|hundred)\b", first, re.I) else "WARN", f"hook in the first ~8 s has a concrete number/date: '{first[:80]}...'")
    d = re.findall(r"[0-9$%€£]+", t); r("PASS" if not d else "FAIL", f"spoken text has digits/symbols (spell them as spoken): {d[:10]}")
    sents = [s for s in re.split(r"[.!?]+\s", t) if s.strip()]; long = [s for s in sents if len(s.split()) > 25]
    r("PASS" if not long else "WARN", f"sentences over 25 words: {len(long)} of {len(sents)}")
elif mode == "video":
    v, vo = sys.argv[2], sys.argv[3]
    pr = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v]).stdout)
    vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]; aus = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    r("PASS" if (vs["width"], vs["height"]) == (1920, 1080) else "FAIL", f"size {vs['width']}x{vs['height']}")
    r("PASS" if vs["r_frame_rate"] == "30/1" else "FAIL", f"fps {vs['r_frame_rate']}")
    r("PASS" if vs["codec_name"] == "h264" and aus and aus[0]["codec_name"] == "aac" else "FAIL", "h264 + aac")
    dv = float(pr["format"]["duration"]); dvo = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo]).stdout)
    r("PASS" if abs(dv - (dvo + 1.0)) < 0.25 else "WARN", f"length {dv:.2f} s vs voice {dvo:.2f} + 1.0 s")
    e = sh(["ffmpeg", "-nostats", "-i", v, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    I = [l.split()[1] for l in e.splitlines() if l.strip().startswith("I:")][-1]; P = [l.split()[1] for l in e.splitlines() if l.strip().startswith("Peak:")][-1]
    r("PASS" if abs(float(I) + 14) <= 1 else "FAIL", f"loudness {I} LUFS (owner rule -14; the pack's -16 is superseded)")
    r("PASS" if float(P) <= -1.0 else "FAIL", f"peak {P} dBFS (<= -1)")
    b = sh(["ffmpeg", "-nostats", "-i", v, "-vf", "blackdetect=d=0.4:pix_th=0.06", "-an", "-f", "null", "-"]).stderr.count("black_start")
    r("PASS" if b == 0 else "FAIL", f"black stretches >= 0.4 s: {b}")
elif mode == "short":
    v, vo = sys.argv[2], sys.argv[3]
    pr = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v]).stdout)
    vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]; aus = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    r("PASS" if (vs["width"], vs["height"]) == (1080, 1920) else "FAIL", f"size {vs['width']}x{vs['height']} (Shorts: 1080x1920, never 4K)")
    r("PASS" if vs["r_frame_rate"] == "30/1" else "FAIL", f"fps {vs['r_frame_rate']}")
    r("PASS" if vs["codec_name"] == "h264" and aus and aus[0]["codec_name"] == "aac" else "FAIL", "h264 + aac")
    dv = float(pr["format"]["duration"]); dvo = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo]).stdout)
    r("PASS" if 25 <= dv <= 47 else "FAIL", f"length {dv:.2f} s (25-45 s guideline, hard cap 47 s)")
    da = float(aus[0].get("duration", dv)) if aus else 0
    r("PASS" if abs(da - dv) < 0.1 else "FAIL", f"audio {da:.2f} s = picture {dv:.2f} s")
    r("PASS" if 0.3 <= dv - dvo <= 1.3 else "WARN", f"tail after the voice file: {dv - dvo:.2f} s (end card tail ~0.7 s)")
    e = sh(["ffmpeg", "-nostats", "-i", v, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    I = [l.split()[1] for l in e.splitlines() if l.strip().startswith("I:")][-1]; P = [l.split()[1] for l in e.splitlines() if l.strip().startswith("Peak:")][-1]
    r("PASS" if abs(float(I) + 14) <= 1 else "FAIL", f"loudness {I} LUFS (-14)")
    r("PASS" if float(P) <= -1.0 else "FAIL", f"peak {P} dBFS (<= -1)")
    b = sh(["ffmpeg", "-nostats", "-i", v, "-vf", "blackdetect=d=0.4:pix_th=0.06", "-an", "-f", "null", "-"]).stderr.count("black_start")
    r("PASS" if b == 0 else "FAIL", f"black stretches >= 0.4 s: {b}")
    if len(sys.argv) > 4:
        t = open(sys.argv[4]).read(); bad = re.findall(r"\b(Nvidia|nVidia|Haung|Hwang|NASDAQ|Nasdq|Kres)\b", t)
        r("PASS" if not bad else "FAIL", f"SRT spelling (NVIDIA, Huang, Nasdaq, Kress): {bad[:5]}")
        r("PASS" if not re.search(r"link in (the )?bio", t, re.I) else "FAIL", "no 'link in bio' (means nothing on YouTube Shorts)")
elif mode == "calm":
    import glob, os
    files = {os.path.basename(f): open(f).read() for f in glob.glob(os.path.join(sys.argv[2], "*.tsx"))}
    scenes = {n: t for n, t in files.items() if not n.startswith(("Thumb", "Plate", "Kit", "Locs", "Charts"))}
    r("PASS" if any("<CalmFilm" in t for t in scenes.values()) else "FAIL", "the film is built with <CalmFilm> (styles/stickstory/calm.tsx)")
    def hits(rx, ok=lambda m: False):
        return [f"{n}:{t[:m.start()].count(chr(10)) + 1}" for n, t in scenes.items() for m in re.finditer(rx, t) if not ok(m)]
    def rule(name, h): r("PASS" if not h else "FAIL", f"{name}: {len(h)} {h[:6]}")
    rule("camera shake", hits(r"shake=\{\[\s*\{"))
    rule("scene camera zoom over 1.35", hits(r"\bz:\s*([0-9.]+)", lambda m: float(m.group(1)) <= 1.35))
    rule("flash brighter than 0.15", hits(r"<Flash\b[^>]*?max=\{([0-9.]+)\}", lambda m: float(m.group(1)) <= 0.15) + hits(r"<Flash\b(?![^>]*max=)[^>]*>"))
    rule("name tag under 50 px", hits(r"<Tag\b[^\n]*?/>", lambda m: int((re.search(r"size=\{(\d+)\}", m.group(0)) or [0, 34])[1]) >= 50))
    feet = [int(m) for n, t in files.items() if n.startswith("Kit") for m in re.findall(r"const Foot\b[\s\S]{0,300}?fontSize: (\d+)", t)]
    r("PASS" if all(x >= 28 for x in feet) else "FAIL", f"footnote size in Kit: {feet or 'no Foot'} (>= 28 px)")
elif mode == "thumbs":
    hs = set()
    for f in sys.argv[2:]:
        s = sh(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,codec_name", "-of", "csv=p=0", f]).stdout.strip()
        r("PASS" if s.startswith("mjpeg,1280,720") else "FAIL", f"{f}: {s}"); hs.add(hashlib.md5(open(f, "rb").read()).hexdigest())
    r("PASS" if len(hs) == len(sys.argv[2:]) == 3 else "FAIL", "3 different thumbnails")
fails = sum(1 for l, _ in R if l == "FAIL"); print(f"\n{'FAIL' if fails else 'PASS'}: {fails} fail, {sum(1 for l,_ in R if l=='WARN')} warn")
sys.exit(1 if fails else 0)
