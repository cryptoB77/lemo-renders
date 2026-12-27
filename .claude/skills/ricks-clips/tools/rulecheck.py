#!/usr/bin/env python3
"""ricks-clips rule check: the measurable rules as a free PASS / WARN / FAIL report. Run with `python3 -I`.

  rulecheck.py script SCRIPT.txt [SECONDS]     G list of references/script.md on the spoken text
  rulecheck.py title  "TITLE"                  title rules (owner's question-title rule wins over the kit's pattern)
  rulecheck.py voice  VOICE.wav [SCRIPT.txt]   55-70 s, words per second
  rulecheck.py video  FILE.mp4 [--allow-half]  1080x1920, 30 fps, 55-70 s, loudness, black, freeze, near-white, alike frames, loop
  rulecheck.py cover  FILE.jpg                 9:16 cover size

Exit code 1 if any FAIL. WARN means "look at it by hand". It only measures, it never fixes anything.
Needs only the standard library, plus numpy for the picture checks of `video` and ffmpeg for `voice` and `video`.
"""
import json
import re
import statistics
import subprocess
import sys

R = []  # (level, text)


def add(level, text):
    R.append((level, text))


def report():
    fails = 0
    for lv, t in R:
        print("%-4s %s" % (lv, t))
        fails += lv == "FAIL"
    print("RESULT: %s (%d FAIL, %d WARN)" % ("FAIL" if fails else "PASS", fails, sum(1 for l, _ in R if l == "WARN")))
    sys.exit(1 if fails else 0)


# ---------------------------------------------------------------- script
CONNECT = ("so", "but", "then", "and", "yet", "still")
MOCK = ("laugh", "mock", "sneer", "scoff", "snicker", "jeer", "giggle", "chuckle", "joke", "smirk", "rolled", "roll their eyes", "doubt", "fool", "silly")
NUMWORDS = ("one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "twenty", "thirty", "forty", "fifty", "hundred", "thousand", "million", "percent", "half", "dozen")
CTA = ("subscribe", "follow me", "follow us", "like this", "comment below", "link in", "check out my", "hit the bell")
MORAL = ("the moral", "the lesson", "remember kids", "teaches us")


def split_sentences(text):
    t = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?])[\"”']?\s+(?=[\"“'A-Z])", t)
    return [p.strip() for p in parts if p.strip()]


def words_of(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", s)


def check_script(path, seconds=None):
    text = open(path, encoding="utf-8").read()
    sents = split_sentences(text)
    allw = words_of(text)
    n = len(allw)
    if 205 <= n <= 235:
        add("PASS", "G1 words %d (205-235)" % n)
    elif 236 <= n <= 245:
        add("WARN", "G1 words %d: above 235, ceiling 245" % n)
    else:
        add("FAIL", "G1 words %d (need 205-235)" % n)
    if seconds:
        wps = n / float(seconds)
        add("PASS" if 3.4 <= wps <= 4.0 else "FAIL", "words per second %.2f (3.4-4.0) at %s s" % (wps, seconds))
    if not sents:
        add("FAIL", "no sentences found")
        return
    hook = sents[0]
    hw = len(words_of(hook))
    add("PASS" if hw <= 15 else "FAIL", "G3 hook %d words (14-15, max 15): %s" % (hw, hook[:70]))
    if hw < 12:
        add("WARN", "G3 hook is short (%d words); the measured range is 14-15" % hw)
    first = hook.lower()
    if re.match(r"^(he|she|they|if you)\b", first):
        add("PASS", "G2 hook opens with a nameless lead")
    else:
        add("WARN", "G2 hook does not start 'He + past-tense verb' or 'If you': check by hand")
    if re.search(r"\d|\?", hook):
        add("FAIL", "G2 hook holds a digit or a question mark")
    # counts
    sn = len(sents)
    add("PASS" if 14 <= sn <= 21 else "FAIL", "G14 sentences %d (14-21)" % sn)
    lens = [len(words_of(s)) for s in sents]
    add("PASS" if max(lens) <= 31 else "FAIL", "G14 longest sentence %d words (max 31)" % max(lens))
    med = statistics.median(lens)
    add("PASS" if 10 <= med <= 16 else "WARN", "median sentence %.1f words (10-16)" % med)
    short_share = sum(1 for x in lens if x <= 8) / float(sn)
    add("PASS" if short_share >= 0.25 else "WARN", "sentences of 8 words or fewer: %.0f %% (aim for one in four)" % (100 * short_share))
    cn = sum(1 for s in sents if s.split()[0].lower().strip("\"“'") in CONNECT)
    add("PASS" if 4 <= cn <= 9 else "FAIL", "G15 sentences starting So/But/Then/And/Yet/Still: %d (4-9)" % cn)
    # You see
    ys = [m.start() for m in re.finditer(r"\byou see,", text, re.I)]
    if len(ys) == 1:
        pos = len(words_of(text[: ys[0]])) / float(n)
        add("PASS" if pos <= 0.15 else "FAIL", "G6 'You see,' once at %.0f %% (before 15 %%)" % (100 * pos))
    else:
        add("FAIL", "G6 'You see,' found %d times (need exactly once)" % len(ys))
    # first turn
    head = " ".join(words_of(text)[:35]).lower()
    add("PASS" if re.search(r"\b(but|yet|laugh|laughed|until|however)\b", head) else "WARN", "G7 first turn inside the first 35 words")
    # mocker
    cut = " ".join(words_of(text)[: int(n * 0.4)]).lower()
    add("PASS" if any(k in cut for k in MOCK) else "WARN", "G8 a mocker before 40 % (keyword check, confirm by hand)")
    # viewer question
    qs = [s for s in sents if s.endswith("?")]
    good = [s for s in qs if 2 <= len(words_of(s)) <= 9]
    add("PASS" if len(good) == 1 else "FAIL", "G10 viewer's question aloud, 2-9 words: found %d (need 1)" % len(good))
    # mechanism block via 'Well,'
    wi = [i for i, s in enumerate(sents) if s.lower().startswith("well,")]
    if wi:
        before = sum(lens[: wi[0]])
        pct = before / float(n)
        block = sum(lens[wi[0]: wi[0] + 6])
        add("PASS" if 0.58 <= pct <= 0.75 else "WARN", "G11 the answer ('Well,') starts at %.0f %% (58-75 %%)" % (100 * pct))
        add("WARN", "G11 mechanism block is 41-67 words and 2-6 sentences: first 6 sentences after 'Well,' hold %d words, count by hand" % block)
    else:
        add("WARN", "G11 no sentence starting 'Well,' found: place the mechanism block by hand (58-75 %)")
    # character lines
    quotes = re.findall(r"[\"“]([^\"”]{1,200})[\"”]", text)
    ql = [len(words_of(q)) for q in quotes]
    ok = len(quotes) <= 4 and (not ql or max(ql) <= 10)
    add("PASS" if ok else "FAIL", "G13 character lines %d (0-4), longest %d words (max 10)" % (len(quotes), max(ql) if ql else 0))
    # figures and numbers
    digits = re.findall(r"\b\d[\d,.]*\b", text)
    if digits:
        add("WARN", "numbers are written as digits (%s): write them as words, the voice reads them" % ", ".join(digits[:4]))
    low = text.lower()
    add("PASS" if any(re.search(r"\b%s\b" % w, low) for w in NUMWORDS) or digits else "WARN", "G16 at least one concrete figure")
    years = re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b|\b(nineteen|eighteen|seventeen|sixteen|fifteen) (hundred|oh|ten|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)", low)
    caps = set()
    for s in sents:
        ws = s.split()
        for w in ws[1:]:
            w2 = w.strip(".,;:!?\"“”'’()")
            if w2[:1].isupper() and w2 not in ("I",) and len(w2) > 1:
                caps.add(w2)
    add("FAIL" if years else "PASS", "G17 dates: %s" % ("found a year" if years else "none"))
    add("PASS" if len(caps) <= 1 else "WARN", "G17 proper names mid-sentence: %s (max 1 in the whole script)" % (", ".join(sorted(caps)) or "none"))
    # simile
    sim = len(re.findall(r"\blike an? ", low))
    add("PASS" if 1 <= sim <= 2 else "WARN", "G19 similes 'like a...': %d (1-2)" % sim)
    # last sentence
    last = sents[-1]
    lw = len(words_of(last))
    add("PASS" if 6 <= lw <= 20 else "FAIL", "G20 last sentence %d words (6-20)" % lw)
    startpct = sum(lens[:-1]) / float(n)
    add("PASS" if 0.91 <= startpct <= 0.97 else "WARN", "G20 last sentence starts at %.0f %% (91-97 %%)" % (100 * startpct))
    hook_nouns = set(w.lower() for w in words_of(hook) if len(w) > 3)
    add("PASS" if hook_nouns & set(w.lower() for w in words_of(last)) else "WARN", "G20 the last sentence repeats a noun from the hook (loop)")
    # forbidden
    if any(c in low for c in CTA):
        add("FAIL", "call to action found (the kit says none; the owner's trailer-pointer rule is added by the web chat, not in this text)")
    else:
        add("PASS", "no call to action")
    add("WARN" if any(m in low for m in MORAL) else "PASS", "no moral or epilogue")
    # present tense share
    vb = re.findall(r"\b\w+(?:ed|ied)\b", " ".join(" ".join(s.split()) for s in sents[1:]).lower())
    add("PASS" if len(vb) / float(max(1, n)) < 0.10 else "WARN", "narrative present from sentence 2 (past-tense words %d, aim for under 10 %% of the words)" % len(vb))
    # speak-ability
    if re.search(r"[A-Z]{4,}", text):
        add("WARN", "ALL-CAPS word found: spell it for the voice")
    add("WARN", "G4, G5, G9, G12, G18, G21-G24 need a reader: the independent reviewer checks them (gate W5)")


# ---------------------------------------------------------------- title
def check_title(t):
    n = len(t)
    add("PASS" if n <= 55 else ("WARN" if n <= 70 else "FAIL"), "length %d characters (owner: under about 55; hard limit 70)" % n)
    add("PASS" if t.strip().endswith("?") else "WARN", "owner's rule: a broad-specific QUESTION title (the kit's 'The [object] That...' pattern loses to it)")
    if re.search(r"\d|\b(19|20)\d\d\b", t):
        add("WARN", "kit rule: no number or date in the title")
    if re.search(r"[\U0001F300-\U0001FAFF]", t):
        add("WARN", "no emoji in the title")
    if re.search(r"\bai voice\b", t, re.I):
        add("FAIL", "never write 'AI voice'")


# ---------------------------------------------------------------- ffmpeg helpers
def ff(args):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner"] + args, capture_output=True, text=True)


def info(path):
    r = ff(["-i", path]).stderr
    d = {"dur": None, "w": None, "h": None, "fps": None, "audio": "Audio:" in r}
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", r)
    if m:
        d["dur"] = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    m = re.search(r"Video:.*?, (\d{3,5})x(\d{3,5})", r)
    if m:
        d["w"], d["h"] = int(m[1]), int(m[2])
    m = re.search(r"(\d+(?:\.\d+)?) fps", r)
    if m:
        d["fps"] = float(m[1])
    return d


def check_voice(path, script=None):
    d = info(path)
    if not d["dur"]:
        add("FAIL", "cannot read %s" % path)
        return
    ok = 55 <= d["dur"] <= 70
    add("PASS" if ok else "FAIL", "voice length %.1f s (55-70)" % d["dur"])
    if script:
        n = len(words_of(open(script, encoding="utf-8").read()))
        wps = n / d["dur"]
        add("PASS" if 3.4 <= wps <= 4.0 else "FAIL", "words per second %.2f (3.4-4.0), %d words" % (wps, n))
    r = ff(["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    m = re.search(r"I:\s+(-?\d+\.\d+) LUFS", r)
    if m:
        add("PASS", "voice loudness %s LUFS (voice_prep targets -18)" % m[1])


def frames(path, fps, w, h):
    import numpy as np
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-i", path, "-vf", "fps=%s,scale=%d:%d,format=gray" % (fps, w, h), "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, dtype="uint8")
    k = w * h
    return a[: (len(a) // k) * k].reshape(-1, h, w)


def check_video(path, allow_half=False):
    d = info(path)
    if not d["dur"]:
        add("FAIL", "cannot read %s" % path)
        return
    size_ok = (d["w"], d["h"]) == (1080, 1920) or (allow_half and (d["w"], d["h"]) == (540, 960))
    add("PASS" if size_ok else "FAIL", "size %sx%s (1080x1920%s)" % (d["w"], d["h"], " or 540x960 test" if allow_half else ""))
    add("PASS" if d["fps"] and abs(d["fps"] - 30) < 0.1 else "FAIL", "frame rate %s (30)" % d["fps"])
    if allow_half:
        add("WARN", "--allow-half: a test render; 55-70 s length is not enforced")
    else:
        add("PASS" if 55 <= d["dur"] <= 70 else "FAIL", "length %.1f s (55-70)" % d["dur"])
    if not d["audio"]:
        add("WARN" if allow_half else "FAIL", "no audio track")
    else:
        r = ff(["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
        mi = re.findall(r"I:\s+(-?\d+\.\d+) LUFS", r)
        mp = re.findall(r"Peak:\s+(-?\d+\.\d+) dBFS", r)
        if mi:
            v = float(mi[-1])
            add("PASS" if -15 <= v <= -13 else "FAIL", "integrated loudness %.1f LUFS (-14 +-1)" % v)
        if mp:
            v = float(mp[-1])
            add("PASS" if v <= -1.0 else "FAIL", "true peak %.1f dBFS (<= -1.0 after AAC)" % v)
    r = ff(["-i", path, "-vf", "blackdetect=d=0.4:pix_th=0.10", "-an", "-f", "null", "-"]).stderr
    bl = re.findall(r"black_start:(\d+\.?\d*) black_end:(\d+\.?\d*)", r)
    add("FAIL" if bl else "PASS", "black stretches of 0.4 s or more: %s" % (", ".join("%s-%s" % b for b in bl[:4]) if bl else "none"))
    r = ff(["-i", path, "-vf", "freezedetect=n=-60dB:d=1.2", "-an", "-f", "null", "-"]).stderr
    fz = re.findall(r"freeze_start: (\d+\.?\d*)", r)
    add("FAIL" if fz else "PASS", "frozen picture for 1.2 s or more (Rick holds of up to 31 frames are allowed): %s" % (", ".join(fz[:4]) if fz else "none"))
    try:
        import numpy as np
    except ImportError:
        add("WARN", "numpy missing: near-white, alike-frame and loop checks skipped (pip install numpy)")
        return
    f2 = frames(path, 2, 108, 192).astype("float32")
    if len(f2) < 4:
        add("WARN", "clip too short (under 2 s) for the picture checks: not measured")
        return
    # near-white frames (>35 % of the pixels at 235+)
    white = [(i / 2.0, float((f > 235).mean())) for i, f in enumerate(f2) if (f > 235).mean() > 0.35]
    add("FAIL" if white else "PASS", "frames with over 35 %% near-white pixels: %s" % (", ".join("%.1fs=%.0f%%" % (t, 100 * p) for t, p in white[:4]) if white else "none"))
    # alike frames: difference between frames 0.5 s apart, runs of 2.5 s or more
    diffs = [float(np.abs(f2[i + 1] - f2[i]).mean()) for i in range(len(f2) - 1)]
    run, worst, at = 0, 0, 0
    for i, df in enumerate(diffs):
        run = run + 1 if df < 2.0 else 0
        if run > worst:
            worst, at = run, i
    secs = worst * 0.5
    add("PASS" if secs < 2.5 else "FAIL", "longest stretch with nothing new (frame difference under 2.0): %.1f s (new thing at least every 2.5 s)" % secs)
    add("PASS", "median change between frames 0.5 s apart: %.1f (0-255 scale)" % statistics.median(diffs))
    # loop: first vs last frame
    first, last = f2[0], f2[-1]
    ld = float(np.abs(first - last).mean())
    add("PASS" if ld < 25 else "WARN", "loop: last frame differs from the first by %.1f (under 25 = the ending returns to the hook framing; confirm by looking)" % ld)
    # still frame share
    still = sum(1 for df in diffs if df < 0.6) / float(len(diffs))
    add("PASS" if still <= 0.08 else "WARN", "near-still share of the half-second steps: %.0f %% (target 8 %% or less)" % (100 * still))


def check_cover(path):
    r = ff(["-i", path]).stderr
    m = re.search(r"Video:.*?, (\d{3,5})x(\d{3,5})", r)
    if not m:
        add("FAIL", "cannot read the image")
        return
    w, h = int(m[1]), int(m[2])
    add("PASS" if abs(w / float(h) - 9 / 16.0) < 0.01 else "FAIL", "cover %dx%d is 9:16" % (w, h))
    add("PASS" if w >= 1080 else "WARN", "cover width %d (1080 or more)" % w)
    add("WARN", "text and key subjects inside 8-80 %% of the height and the crest top centre: look at it")


def main(a):
    if len(a) < 2:
        sys.exit(__doc__)
    mode = a[0]
    if mode == "script":
        check_script(a[1], a[2] if len(a) > 2 else None)
    elif mode == "title":
        check_title(a[1])
    elif mode == "voice":
        check_voice(a[1], a[2] if len(a) > 2 else None)
    elif mode == "video":
        check_video(a[1], "--allow-half" in a)
    elif mode == "cover":
        check_cover(a[1])
    else:
        sys.exit(__doc__)
    report()


if __name__ == "__main__":
    main(sys.argv[1:])
