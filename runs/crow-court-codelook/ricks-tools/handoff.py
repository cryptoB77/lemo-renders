#!/usr/bin/env python3
"""Hand-over tool of the ricks-clips skill. Run with `python3 -I`. Standard library plus ffmpeg.

  handoff.py lint FILE
      Lints the Claude Code paste prompt before it is given to the owner (web chat, end of gate W8).
      PASS means: every block is present, nothing is attached, no <placeholder> is left, the script is inline.

  handoff.py back --slug S --title T --video FILE.mp4 [--srt FILE] [--cover FILE] [--checks LOGFILE]
                  [--cost TEXT] [--voice TEXT] [--style TEXT] [--channel TEXT] [--out HANDBACK.md]
      Last step in Claude Code (gate C13): measures the video and writes HANDBACK.md, which holds the paste prompt
      for a NEW web chat (QC, cover, package, schedule, upload, registers). Nothing is attached to the prompt
      except the files the owner drags in: the video, the .srt and the cover candidates.
"""
import os
import re
import subprocess
import sys

REQUIRED = [
    ("Use the ricks-clips skill, CLAUDE CODE part", "opening line that names the part"),
    ("Nothing is attached", "no-attachment statement"),
    ("Slug:", "slug"),
    ("Working title:", "working title"),
    ("Voice:", "voice line"),
    ("APPROVED BUDGET", "approved budget with caps"),
    ("OWNER GO", "owner's own words approving the build"),
    ("INPUTS:", "repo folder of the input files, or none"),
    ("STYLE PICK", "lemo-opuscar style pick block"),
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
    ph = re.findall(r"<[A-Za-z][A-Za-z0-9 ,|/:_.'-]{1,60}>", t)
    if ph:
        fails.append("placeholders left: %s" % ", ".join(sorted(set(ph))[:6]))
    if re.search(r"\bsee (the )?attach|\battached (file|zip|script)\b|\bsee file\b", t, re.I):
        fails.append("refers to an attachment: everything goes inline")
    m = re.search(r"STYLE PICK[^:\n]*:\s*(none|n/?a|-+|tbd)\b", t, re.I)
    if m:
        fails.append("STYLE PICK says None: at least one library style is required")
    m = re.search(r"^=== SCRIPT[^\n]*\n(.*?)(?=^===|\Z)", t, re.S | re.M)
    if m:
        n = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", m.group(1)))
        if not 205 <= n <= 245:
            fails.append("script block holds %d words (205-245 expected)" % n)
    if "sk-" in t or re.search(r"api[_-]?key\s*[:=]\s*\S{12,}", t, re.I):
        fails.append("looks like a key inside the prompt: never put keys in prompts")
    if not re.search(r"(?m)^OWNER GO\s*:\s*[\"“][^<>\n]{3,}[\"”]\s*$", t):
        fails.append("OWNER GO line needs the owner's own words in quotes")
    if not re.search(r"(?m)^APPROVED BUDGET[^:\n]*:[^\n]*\d", t):
        fails.append("APPROVED BUDGET has no amount")
    for head in ("SCRIPT", "PRODUCTION SHEET", "CLAIMS AND SOURCES"):
        b = re.search(r"^=== %s[^\n]*\n(.*?)(?=^===|^LOCKSTEP block|\Z)" % head, t, re.S | re.M)
        if not b or not b.group(1).strip():
            fails.append("=== %s block is missing or empty" % head)
    if re.search(r"<[A-Za-z][^<>\n]{60,}>", t):
        fails.append("long placeholder left")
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
    branch = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip() or "the work branch"
    body = f"""# HANDBACK: {title}

Made in Claude Code with the ricks-clips skill. Nothing was published or uploaded.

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

## Push this file to the repo, then paste this into a NEW web chat and drag in the video, the .srt and the cover candidates
```
Use the ricks-clips skill, WEB CHAT part (after the render). First fetch this video's HANDBACK.md from cryptoB77/lemo-renders (path: {os.path.abspath(out).split('lemo-renders/')[-1]}, on branch {branch}), then run `python3 -I tools/lockstep.py init {slug}` and `python3 -I tools/lockstep.py carry {slug} C13 <that HANDBACK.md>`. Then run the gates A1-A7 in order, one per reply, with the lockstep table after each.
Slug: {slug}. Working title: "{title}". Channel: {opt('--channel', 'not set yet')}. Format: vertical Short, {mmss(d['dur'])}.
I attach: the video ({os.path.basename(video)}){', the .srt' if srt else ''}{', the cover candidates' if cover else ''}. Nothing else is needed.
First action: load ricks-clips, lockstep, lemo-opuscar, video-qc-before-send, youtube-video-package, youtube-studio-upload, shorts-retention. Say which were loaded. Then run preflight and show the open gates.
A1 QC: watch the whole video end to end first (frames every 3 s plus the loop strip), then I send my notes by mm:ss.
A2 cover, A3 package (main title + 2-3 fallbacks, whole description as one copy block, hashtags, tags, .srt, series, playlist, pinned comment, community post), A4 schedule at the middle hour of the vidIQ window (Cairo time), A5 upload with my go, A6 registers, A7 upgrade review.
Style pick used: {opt('--style', 'not given')}. Voice: {opt('--voice', 'not given')}.
Rules: never publish before my go; never send a file before the independent reviewer has finished; price every spend in dollars first.
```
"""
    with open(out, "w", encoding="utf-8") as f:
        f.write(body)
    print("wrote", out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "lint":
        lint(a[1])
    elif a and a[0] == "back":
        back(a)
    else:
        sys.exit(__doc__)
