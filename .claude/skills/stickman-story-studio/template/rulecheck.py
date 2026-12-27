#!/usr/bin/env python3
"""rulecheck.py: the master-prompt rules (Kaz) as a machine check. Free, no render.
Usage:  python3 rulecheck.py script  <script.txt> [seconds]
        python3 rulecheck.py plan    <PLAN.md>
        python3 rulecheck.py story   <web/story.js> [TOTAL]
        python3 rulecheck.py all     <script.txt> <PLAN.md> <web/story.js> [seconds]
Prints one line per rule: PASS / WARN / FAIL. Exit 1 on any FAIL. Look rules (head colour, limbs) are NOT checked
here: the channel profile and the approved cast sheet decide those, never the master prompt."""
import re, sys, json

VALID_EXPR = {"neutral","stern","grin","laugh","whistle","nervous","shock","relief","relief_open","dazed","pained","smile","smile_closed","lick"}
res = []
def r(level, rule, msg=""):
    res.append((level, rule, msg)); print(f"{level:4}  {rule}" + (f": {msg}" if msg else ""))

def script(path, seconds=None):
    t = open(path, encoding="utf8").read().strip()
    words = re.findall(r"[A-Za-z0-9'’-]+", t)
    n = len(words)
    r("PASS" if n else "FAIL", "script has words", f"{n} words (about {n/220*60:.0f} s at 220 wpm; the film runs it at the voice's own pace)")
    if seconds:
        want = seconds * 220 / 60
        r("PASS" if abs(n - want) <= want * 0.2 else "WARN", "word count fits the length", f"{n} words vs about {want:.0f} for {seconds}s (+-20%)")
    digits = re.findall(r"\b\d[\d,.]*\b", t)
    r("PASS" if not digits else "FAIL", "numbers and years written as words", "none found" if not digits else f"digits found: {digits[:6]}")
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]
    long_ = [s for s in sents if len(s.split()) > 18]
    r("PASS" if not long_ else "WARN", "sentences 8-15 words (short punch lines allowed)", f"{len(long_)} sentence(s) over 18 words" if long_ else "ok")
    first = len(sents[0].split()) if sents else 0
    r("PASS" if 0 < first <= 14 else "WARN", "hook is one short sentence", f"{first} words")
    stage = re.findall(r"[\[\(][^\]\)]*[\]\)]", t)
    r("PASS" if not stage else "FAIL", "no stage directions in the spoken text", f"found {stage[:3]}" if stage else "none")

def plan(path):
    rows = []
    for line in open(path, encoding="utf8"):
        m = re.match(r"\|\s*(\d+)\s*\|\s*(\d+)\s*-\s*(\d+)\s*\|(.*)", line)
        if m:
            cols = [c.strip() for c in m.group(4).split("|")]
            rows.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), cols))
    r("PASS" if rows else "FAIL", "PLAN.md has shot rows", f"{len(rows)} shots")
    if not rows: return
    bad = [(n, b - a + 1) for n, a, b, _ in rows if b - a + 1 > 90]
    r("PASS" if not bad else "FAIL", "no shot held longer than 90 frames", "ok" if not bad else f"too long: {bad}")
    gaps = [(rows[i][0], rows[i+1][0]) for i in range(len(rows)-1) if rows[i+1][1] != rows[i][2] + 1]
    r("PASS" if not gaps else "FAIL", "frame ranges are continuous", "ok" if not gaps else f"gap or overlap after shots {gaps[:5]}")
    cams = [c[2].lower() if len(c) > 2 else "" for _, _, _, c in rows]
    def kind(s):
        for k in ("bird", "low", "over-the-shoulder", "ots", "two-shot", "insert", "reaction", "wide", "crane", "tracking", "mcu", "cu", "ms"):
            if re.search(r"\b" + re.escape(k) + r"\b", s): return k
        return s.split(",")[0][:20]
    same = [rows[i][0] for i in range(1, len(cams)) if cams[i] and kind(cams[i]) == kind(cams[i-1])]
    r("PASS" if not same else "WARN", "camera angle changes every shot", "ok" if not same else f"same angle as the shot before: shots {same[:8]}")
    still = [n for (n, _, _, c) in rows if len(c) > 2 and not re.search(r"push|pull|crane|track|pan|tilt|orbit|glide|travel|roll|creep|zoom|follow|snap|arc|descend|whip|hold", c[2].lower())]
    r("PASS" if not still else "WARN", "every shot moves or is a declared reaction hold", "ok" if not still else f"no camera move written for shots {still[:8]}")
    empty = [n for (n, _, _, c) in rows if not (c[0] if c else "")]
    r("PASS" if not empty else "WARN", "every shot has narration or a marked beat", "ok" if not empty else f"empty narration: {empty[:8]}")
    txt = open(path, encoding="utf8").read().lower()
    r("PASS" if "flash" in txt else "WARN", "white flash (6 frames) on a time jump", "found" if "flash" in txt else "none written; add one if the story jumps in time")
    tw = rows[-3:] if len(rows) >= 3 else rows
    ok = any(re.search(r"boom|hit|sting|music stop|music cuts", " ".join(c).lower()) for _, _, _, c in tw)
    r("PASS" if ok else "FAIL", "twist line: music stops + low hit + push-in with roll", "found near the end" if ok else "write it into the last shots' FX / SFX cell")

def story(path, total=None):
    t = open(path, encoding="utf8").read()
    shots = [(int(a), int(b)) for a, b in re.findall(r"\{\s*a:\s*(\d+)\s*,\s*b:\s*(\d+)", t)]
    r("PASS" if shots else "FAIL", "SHOTS found in story.js", f"{len(shots)} shots")
    if not shots: return
    bad = [(i, b - a) for i, (a, b) in enumerate(shots) if b - a > 90]
    r("PASS" if not bad else "FAIL", "no shot over 90 frames", "ok" if not bad else f"shot index/length: {bad}")
    gaps = [i for i in range(len(shots)-1) if shots[i][1] != shots[i+1][0]]
    r("PASS" if not gaps else "FAIL", "shots are continuous (b of one = a of next)", "ok" if not gaps else f"break after index {gaps[:5]}")
    if total: r("PASS" if shots[-1][1] >= total else "FAIL", "shots cover TOTAL frames", f"last b={shots[-1][1]}, TOTAL={total}")
    ex = set(re.findall(r'expr:\s*"([a-z_]+)"', t)) | set(re.findall(r'"(stern|grin|laugh|whistle|nervous|shock|relief|relief_open|dazed|pained|smile|smile_closed|lick|neutral|happy|frown|smirk|sad|angry)"', t))
    badx = sorted(e for e in ex if e not in VALID_EXPR and e in {"happy","frown","smirk","sad","angry"} or (e not in VALID_EXPR and re.fullmatch(r"[a-z_]+", e) and e not in {"day","lamp","golden","night"}))
    r("PASS" if not badx else "FAIL", "only valid expression names (an unknown one crashes the render)", "ok" if not badx else f"invalid: {badx}")
    cams = re.findall(r"cam:\s*\[(.*?)\]\s*,\s*people", t, re.S)
    one = [i for i, c in enumerate(cams) if len(re.findall(r"\bK\(", c)) < 2]
    r("PASS" if not one else "WARN", "every shot's camera moves (2+ keys)", "ok" if not one else f"single-key cameras at shot index {one[:8]}")
    ppl = re.findall(r"\bP\(f,\s*\"(\w+)\"", t)
    cast = None
    try: cast = json.load(open(path.replace("story.js", "cast.json")))
    except Exception: pass
    if cast:
        miss = sorted(set(ppl) - set(cast))
        r("PASS" if not miss else "FAIL", "every character is in the approved cast.json", "ok" if not miss else f"not in cast sheet: {miss}")
    else:
        r("WARN", "cast.json next to story.js", "not found; the cast sheet check was skipped")
    r("PASS" if "walker(" in t or not re.search(r"mode:\s*\"(march|stroll)\"", t) else "WARN", "walkers use walker() (faces the way it walks, legs active)")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    m = a[0]
    if m == "script": script(a[1], float(a[2]) if len(a) > 2 else None)
    elif m == "plan": plan(a[1])
    elif m == "story": story(a[1], int(a[2]) if len(a) > 2 else None)
    elif m == "all":
        script(a[1], float(a[4]) if len(a) > 4 else None); plan(a[2]); story(a[3])
    else: print(__doc__); sys.exit(2)
    f = sum(1 for x in res if x[0] == "FAIL"); w = sum(1 for x in res if x[0] == "WARN")
    print(f"\nRULECHECK: {'FAIL' if f else 'PASS'}  ({f} fail, {w} warn)")
    sys.exit(1 if f else 0)
