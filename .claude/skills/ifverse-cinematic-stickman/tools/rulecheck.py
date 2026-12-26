#!/usr/bin/env python3
"""Measured checks for one style skill. Run with `python3 -I`. Needs ffmpeg + numpy + Pillow. The checks only MEASURE; they never fix.

  rulecheck.py script FILE SECONDS     word count and words/second against this style's range (tools/style.json)
  rulecheck.py title  "TITLE"          length (about 55 characters), broad-specific question shape, banned wording
  rulecheck.py video  FILE.mp4 [--loop] [--test] size, fps, length, loudness (-14 LUFS, true peak <= -1 dBTP), near-white frames,
                                       frozen stretches, alike-frame test (something new every few seconds), loop end
  rulecheck.py cover  FILE.jpg         size and a text-zone hint for 9:16 covers (text and key subjects inside 8-80 % of height)
Output lines start with PASS, WARN or FAIL. Exit code 1 when any FAIL.
"""
import json
import os
import re
import subprocess
import sys

os.environ["PATH"] = os.path.expanduser("~/.ricks-node/bin") + os.pathsep + os.environ.get("PATH", "")

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "style.json"), encoding="utf-8"))
fails = 0


def out(level, msg):
    global fails
    if level == "FAIL":
        fails += 1
    print(level, msg)


def words(t):
    return len(re.findall(r"[A-Za-z0-9\u0600-\u06FF][A-Za-z0-9\u0600-\u06FF'’-]*", t))


def check_script(path, secs):
    t = open(path, encoding="utf-8").read()
    n = words(t)
    if len(re.findall(r"\bsubscribe\b", t, re.I)) > 1:
        out("WARN", "more than one subscribe ask: the rule is one subscribe+like ask, once, never while a question awaits its answer")
    lo, hi = CFG["words"]
    if hi == 0:
        out("PASS", "this style has no spoken script (beat sheet only): %d words in the file" % n)
        return
    out("PASS" if lo <= n <= hi else "FAIL", "script has %d words; this style expects %d-%d" % (n, lo, hi))
    wps = n / float(secs)
    a, b = CFG["wps"]
    out("PASS" if a <= wps <= b else "WARN", "%.2f words/s for %s s (style range %.2f-%.2f; the voice is the real clock: measure it in C3)" % (wps, secs, a, b))
    if re.search(r"\b(AI voice|as an AI)\b", t, re.I):
        out("FAIL", "never write 'AI voice' in a script or description")


def check_title(t):
    n = len(t)
    out("PASS" if n <= 58 else "WARN", "%d characters (aim under about 55)" % n)
    out("PASS" if t.strip().endswith("?") or re.match(r"(?i)^(why|how|what|who|when|where|can|did|does|is|are)\b", t) else "WARN",
        "broad-specific question title shape (a question is the default; a working non-question shape is allowed)")
    if CFG.get("reference_names"):
        for nm in CFG["reference_names"]:
            if nm.lower() in t.lower():
                out("FAIL", "title contains a third-party channel name: %s" % nm)


def ff(args):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner"] + args, capture_output=True, text=True).stderr


def check_video(path, loop):
    import numpy as np
    from PIL import Image
    import tempfile
    info = ff(["-i", path])
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", info)
    dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0
    m = re.search(r"Video:.*?, (\d{3,5})x(\d{3,5})", info)
    w, h = (int(m[1]), int(m[2])) if m else (0, 0)
    m = re.search(r"(\d+(?:\.\d+)?) fps", info)
    fps = float(m[1]) if m else 0
    out("PASS", "%dx%d, %.1f fps, %.1f s" % (w, h, fps, dur))
    ew, eh = CFG["size"]
    if (w, h) != (ew, eh):
        if "--test" in sys.argv and (w, h) == (ew // 2, eh // 2):
            out("PASS", "half-size test render %dx%d" % (w, h))
        else:
            out("FAIL", "size %dx%d; the final master is %dx%d (add --test only for a half-size test render)" % (w, h, ew, eh))
    lo, hi = CFG["seconds"]
    out("PASS" if lo <= dur <= hi else "WARN", "length %.1f s; style range %d-%d s" % (dur, lo, hi))
    s = ff(["-i", path, "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"])
    mi = re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"', s)
    mt = re.search(r'"input_tp"\s*:\s*"(-?[\d.]+)"', s)
    if re.search(r'"input_i"\s*:\s*"-inf"', s):
        out("WARN" if "--silent-ok" in sys.argv else "FAIL", "the audio is silent (-inf LUFS): a final file needs sound; --silent-ok only for a silent test render")
    elif mi and mt:
        li, tp = float(mi[1]), float(mt[1])
        out("PASS" if -15.5 <= li <= -12.5 else "FAIL", "integrated loudness %.1f LUFS (target about -14)" % li)
        out("PASS" if tp <= -0.9 else "FAIL", "true peak %.1f dBTP (limit -1)" % tp)
    else:
        out("WARN" if "--silent-ok" in sys.argv else "FAIL", "no audio stream measured (a final file needs sound; --silent-ok for a silent test render)")
    d = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-vf", "fps=1,scale=160:-1", os.path.join(d, "f%05d.png")])
    fs = sorted(os.listdir(d))
    if not fs:
        out("FAIL", "no frames decoded")
        return
    arr = [np.asarray(Image.open(os.path.join(d, f)).convert("RGB")).astype(np.float32) for f in fs]
    white = [(np.min(a, axis=2) > 235).mean() for a in arr]
    bad = [i for i, x in enumerate(white) if x > 0.35]
    out("PASS" if not bad else "FAIL", "near-white frames (over 35 %% near-white pixels): %s" % (bad or "none"))
    diffs = [np.abs(arr[i + 1] - arr[i]).mean() for i in range(len(arr) - 1)]
    froze = [i for i, x in enumerate(diffs) if x < 0.25]
    runs, cur = [], []
    for i in froze:
        if cur and i == cur[-1] + 1:
            cur.append(i)
        else:
            if cur:
                runs.append(cur)
            cur = [i]
    if cur:
        runs.append(cur)
    long_runs = [r for r in runs if len(r) >= 3]
    out("PASS" if not long_runs else "WARN", "frozen stretches (3 s or more with no change at 1 fps): %s" % (["%ds-%ds" % (r[0], r[-1] + 1) for r in long_runs] or "none"))
    alike = sum(1 for x in diffs if x < 2.0) / max(1, len(diffs))
    out("PASS" if alike < 0.30 else "WARN", "alike-frame test: %.0f %% of 1 s steps look almost the same (keep under 30 %%: something new every few seconds)" % (alike * 100))
    if loop:
        a = np.asarray(Image.open(os.path.join(d, fs[0])).convert("RGB")).astype(np.float32)
        b = arr[-1]
        out("PASS" if np.abs(a - b).mean() < 25 else "WARN", "loop end: first and last frame difference %.1f (low = loops cleanly)" % np.abs(a - b).mean())


def check_cover(path):
    from PIL import Image
    im = Image.open(path)
    w, h = im.size
    out("PASS" if (w, h) in ((1080, 1920), (1280, 720), (1920, 1080), (3840, 2160)) else "WARN", "cover %dx%d" % (w, h))
    if h > w:
        out("PASS", "9:16 cover: keep text and key subjects inside 8-80 %% of the height (y %d-%d px); look at it, this check cannot see text" % (int(h * 0.08), int(h * 0.8)))


def _run():
    a = [x for x in sys.argv[1:] if x not in ("--silent-ok", "--test")]
    if len(a) >= 3 and a[0] == "script":
        check_script(a[1], a[2])
    elif len(a) >= 2 and a[0] == "title":
        check_title(a[1])
    elif len(a) >= 2 and a[0] == "video":
        check_video(a[1], "--loop" in a)
    elif len(a) >= 2 and a[0] == "cover":
        check_cover(a[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        _run()
    except (IndexError, KeyError, ValueError, OSError, ImportError) as e:
        sys.exit("ERROR: %s: %s (needs ffmpeg, numpy and Pillow: pip install numpy pillow)" % (type(e).__name__, e))
    sys.exit(1 if fails else 0)
