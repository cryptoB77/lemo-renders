#!/usr/bin/env python3
"""Hand-over tool of one style skill. Run with `python3 -I`. Standard library plus ffmpeg.

  handoff.py lint FILE
      Lints the Claude Code paste prompt before it is given to the owner (web chat, end of gate W8).
      PASS means: every block is present, nothing is attached, no <placeholder> is left, the script is inline.

  handoff.py back --slug S --title T --video FILE.mp4 [--srt FILE] [--cover FILE] [--checks LOGFILE]
                  [--cost TEXT] [--voice TEXT] [--style TEXT] [--channel TEXT] [--out HANDBACK.md]
      Last step in Claude Code (gate C13): measures the video and writes HANDBACK.md, which holds the paste prompt
      for a NEW web chat (QC, cover, package, schedule, upload, registers). Nothing is attached to the prompt
      except the files the owner drags in: the video, the .srt and the cover candidates.
"""
import json
import os
import re
import subprocess
import sys

os.environ["PATH"] = os.path.expanduser("~/.ricks-node/bin") + os.pathsep + os.environ.get("PATH", "")

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "style.json"), encoding="utf-8"))
SK = CFG["skill"]

REQUIRED = [
    ("Use the %s skill, CLAUDE CODE part" % SK, "opening line that names the part"),
    ("Nothing is attached", "no-attachment statement"),
    ("INPUTS:", "repo folder of the input files, or none"),
    ("Slug:", "slug"),
    ("Working title:", "working title"),
    ("OWNER GO:", "owner's go line in quotes"),
    ("APPROVED BUDGET", "approved budget with caps"),
    ("STYLE PICK", "lemo-opuscar style pick block"),
    ("ASSET LIST", "asset list with source and licence (Mixamo, Poly Haven, Kie, own)"),
    ("LOCKSTEP", "lockstep block"),
    ("=== SCRIPT", "inline script"),
    ("=== PRODUCTION SHEET", "inline production sheet"),
    ("=== CLAIMS AND SOURCES", "claims and sources"),
    ("Your job is ONLY the video", "scope statement"),
    ("never publish", "no-publish statement"),
]


def lint(path):
    t = open(path, encoding="utf-8").read()
    fails = []
    for key, what in REQUIRED:
        if key.lower() not in t.lower():
            fails.append("missing: %s (%s)" % (what, key))
    ph = re.findall(r"<[A-Za-z][^<>\n]{0,200}>", t)
    if ph:
        fails.append("placeholders left: %s" % ", ".join(sorted(set(ph))[:6]))
    if re.search(r"\bsee (the )?attach|\battached (file|zip|script)\b|\bsee file\b", t, re.I):
        fails.append("refers to an attachment: everything goes inline")
    if re.search(r"STYLE PICK[^:\n]*:\s*(none|n/?a|-+|tbd)\b", t, re.I):
        fails.append("STYLE PICK says None: at least one library style is required")
    m = re.search(r"^=== SCRIPT[^\n]*\n(.*?)(?=^===|\Z)", t, re.S | re.M)
    lo, hi = CFG["words"]
    if m and not m.group(1).strip():
        fails.append("empty SCRIPT block")
    if m and hi:
        n = len(re.findall(r"[A-Za-z0-9\u0600-\u06FF][A-Za-z0-9\u0600-\u06FF'’-]*", m.group(1)))
        if not lo <= n <= hi:
            fails.append("script block holds %d words (%d-%d expected for this style)" % (n, lo, hi))
    if re.search(r"\bsk-[A-Za-z0-9_-]{16,}|AIza[0-9A-Za-z_-]{20,}", t) or re.search(r"api[_-]?key\s*[:=]\s*[A-Za-z0-9_-]{16,}", t, re.I):
        fails.append("looks like a key inside the prompt: never put keys in prompts")
    for nm in CFG.get("reference_names", []):
        if re.search(r"(?i)\bname(d)? (the )?channel[^\n]{0,40}" + re.escape(nm), t):
            fails.append("a channel would be named after a third-party channel: %s" % nm)
    for label in ("APPROVED BUDGET", "STYLE PICK", "ASSET LIST", "Slug", "Working title", "OWNER GO") + (("Voice",) if CFG["words"][1] else ()):
        m2 = re.search(re.escape(label) + r"[^:\n]*:\s*(.*)", t)
        if not m2 and label == "Voice":
            fails.append("missing: voice line (Voice:)")
        elif m2 and (len(m2.group(1).strip()) < 3 or re.fullmatch(r"(?i)\W*(tbd|todo|n/?a|none|\?+)\W*", m2.group(1).strip())):
            fails.append("empty or placeholder value for %s" % label)
    if re.search(r"\[(link|url|todo|tbd)[^\]]*\]|\bTODO\b|\bTBD\b", t, re.I):
        fails.append("TODO / TBD / [link] left in the prompt")
    if CFG["words"][1] and not re.search(r"Voice\s*:", t):
        pass
    go = re.search(r"(?m)^OWNER GO\s*:\s*[\"“](.{3,})[\"”]", t)
    if not go or re.search(r"(?i)same words as|owner's own words", go.group(1)):
        fails.append("OWNER GO line must quote the owner's own words")
    card = re.search(r"^=== STORY CARD[^\n]*\n(.*?)(?=^===|\Z)", t, re.S | re.M)
    lost = [k for k in ("Question", "Ending line", "Hero", "Desire", "Conflict", "Change", "Hook", "Beats", "Tech") if not card or not re.search(r"(?mi)^" + k + r"\s*:\s*\S.{2,}", card.group(1))]
    if lost:
        fails.append("no finished STORY CARD (storytelling skill, gate W3S); missing: %s" % ", ".join(lost))
    for head in ("PRODUCTION SHEET", "CLAIMS AND SOURCES"):
        b = re.search(r"^=== " + head + r"[^\n]*\n(.*?)(?=^===|^Your job|\Z)", t, re.S | re.M)
        if not b or len(b.group(1).strip()) < 10:
            fails.append("empty %s block" % head)
    for f in fails:
        print("FAIL", f)
    if not fails:
        print("PASS handoff prompt (%d characters)" % len(t))
    sys.exit(1 if fails else 0)


def probe(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    d = {}
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", r)
    d["dur"] = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0
    m = re.search(r"Video:.*?, (\d{3,5})x(\d{3,5})", r)
    d["size"] = "%sx%s" % (m[1], m[2]) if m else "?"
    m = re.search(r"(\d+(?:\.\d+)?) fps", r)
    d["fps"] = m[1] if m else "?"
    return d


def mmss(s):
    s = int(round(s))
    return "%d:%02d" % (s // 60, s % 60)


def back(a):
    def opt(k, default=""):
        return a[a.index(k) + 1] if k in a else default

    slug, title, video = opt("--slug"), opt("--title"), opt("--video")
    if not (slug and title and video):
        sys.exit("need --slug, --title and --video")
    d = probe(video)
    mb = os.path.getsize(video) / 1e6
    srt, cover, checks = opt("--srt"), opt("--cover"), opt("--checks")
    chk = ""
    if checks and os.path.isfile(checks):
        chk = open(checks, encoding="utf-8").read().strip()[-900:]
    out = opt("--out", "HANDBACK.md")
    fmt = "vertical Short" if CFG["kind"] == "short" else "long (%s)" % CFG["ratio"]
    body = f"""# HANDBACK: {title}

Made in Claude Code with the {SK} skill ({CFG['display']}). Nothing was published or uploaded.

| Item | Value |
|---|---|
| Slug | {slug} |
| Channel | {opt('--channel', 'not set yet')} |
| Video | {os.path.basename(video)}, {d['size']}, {d['fps']} fps, {mmss(d['dur'])} ({d['dur']:.1f} s), {mb:.1f} MB |
| Captions | {os.path.basename(srt) if srt else 'none'} |
| Cover candidates | {os.path.basename(cover) if cover else 'none'} |
| Voice | {opt('--voice', 'not given')} |
| Style pick | {opt('--style', 'not given')} |
| Cost | {opt('--cost', 'not given')} |

## Last checks (tail of the check log)
```
{chk or 'no log given'}
```

## Paste this into a NEW web chat, then drag in HANDBACK.md, the video, the .srt and the cover candidates
```
Use the {SK} skill, WEB CHAT part (after the render). First save the attached HANDBACK.md beside the skill and run `python3 -I tools/lockstep.py init RUN` then `python3 -I tools/lockstep.py carry RUN C13 HANDBACK.md`. Then run the gates A1-A7 in order, one per reply, with the lockstep table after each.
Slug: {slug}. Working title: "{title}". Channel: {opt('--channel', 'not set yet')}. Format: {fmt}, {mmss(d['dur'])}.
I attach: HANDBACK.md, the video ({os.path.basename(video)}){', the .srt' if srt else ''}{', the cover candidates' if cover else ''}. Nothing else is needed.
First action: load {SK}, lockstep, lemo-opuscar, video-qc-before-send, youtube-video-package, youtube-studio-upload, shorts-retention, broad-specific-titles. Say which were loaded. Then run preflight and show the open gates.
A1 QC: watch the whole video end to end first (frames every 3 s plus the last 12 frames), then I send my notes by mm:ss.
A2 cover or thumbnail, A3 package (main title + 2-3 fallbacks scored on vidIQ, whole description as one copy block, hashtags, tags, .srt, series, playlist, pinned comment, community post), A4 schedule at the middle hour of the vidIQ window (Cairo time), A5 upload with my go, A6 registers, A7 upgrade review.
Style pick used: {opt('--style', 'not given')}. Voice: {opt('--voice', 'not given')}.
Rules: never publish before my go; never send a file before the independent reviewer has finished; price every spend in dollars first.
```
"""
    with open(out, "w", encoding="utf-8") as f:
        f.write(body)
    print("wrote", out)


def _run():
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "lint":
        lint(a[1])
    elif a and a[0] == "back":
        back(a)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        _run()
    except (IndexError, KeyError, ValueError, OSError) as e:
        sys.exit("ERROR: bad arguments or unreadable file (%s: %s). Run with no arguments for usage." % (type(e).__name__, e))
