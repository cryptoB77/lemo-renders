#!/usr/bin/env python3
"""handback.py: LAST step in Claude Code (Nvidia 3D Animation). Measures the final MP4, runs rulecheck, and writes
99-exports/<slug>-handback/HANDBACK.md: ONE paste prompt for a NEW web chat that carries everything as text and links,
so the owner attaches nothing (rule 2026-12-11). Run push_video_github.sh first and pass its BASE= link.
Usage (from the pack root): python3 -I handback.py --slug <slug> --title "<working title>" --base "<BASE link>" \
   --cost "<$ total: what it was spent on>" --voice "<voice, model>" --style "<Style pick block, one line>" [--notes ".."]
SHORTS MODE (added 2026-12-14): several Shorts in one handback, no thumbnails or chapters:
  python3 -I handback.py --shorts --slug <group-slug> --base "<BASE link>" --long "<long title> | <long URL>" \
     --item "<label>|<final.mp4>|<short.srt>|<vo.wav>" (one per Short) --credits <credits.txt> --cost .. --voice .. --style .. --notes ..
No network, no spend."""
import argparse, glob, json, os, subprocess, sys
ap = argparse.ArgumentParser()
for k in ("slug", "title", "base", "cost", "voice", "style", "notes", "channel", "long", "credits"): ap.add_argument("--" + k, default="")
ap.add_argument("--shorts", action="store_true"); ap.add_argument("--item", action="append", default=[])
a = ap.parse_args(); S = a.slug; V = f"99-exports/{S}.mp4"
sh = lambda c: subprocess.run(c, capture_output=True, text=True)
def measure(V):
    dur = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", V]).stdout.strip() or 0)
    vs = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", V]).stdout.strip().strip(",")
    lufs = peak = "?"
    for l in sh(["ffmpeg", "-nostats", "-i", V, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.splitlines():
        if l.strip().startswith("I:"): lufs = l.split()[1]
        if l.strip().startswith("Peak:"): peak = l.split()[1]
    return dur, vs, lufs, peak
if a.shorts:
    H = f"99-exports/{S}-handback"; os.makedirs(H, exist_ok=True); B = a.base.rstrip("/"); fence = "`" * 3
    rows, links, texts = [], [], []
    for it in a.item:
        lab, mp4, srt, vo = [x.strip() for x in it.split("|")]
        dur, vs, lufs, peak = measure(mp4)
        rc = sh([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rulecheck.py"), "short", mp4, vo, srt]).stdout.strip().splitlines()[-1:] or ["rulecheck not run"]
        rows.append(f"{lab}: {vs} | {dur:.2f} s | {lufs} LUFS, peak {peak} dBFS | rulecheck short: {rc[0]}")
        for f in (mp4, srt): links.append(f"- {lab} {os.path.splitext(f)[1][1:].upper()}: {B}/{os.path.basename(f)}" if B else f"- NOT PUSHED: {f}")
        spoken = " ".join(l.strip() for l in open(srt).read().split("\n") if l.strip() and not l.strip().isdigit() and "-->" not in l)
        texts.append(f"{lab}: {spoken}")
    if a.credits: links.append(f"- Credits: {B}/{os.path.basename(a.credits)}")
    cred_txt = open(a.credits).read().strip() if a.credits and os.path.exists(a.credits) else "(no credits file)"
    lt, _, lu = a.long.partition("|")
    prompt = f"""Use the nvidia-3d-animation skill, AFTER-RENDER part (web chat), for {len(a.item)} Shorts. Channel: {a.channel or 'Drawn to Tech (@DrawnToTech-77)'}.
Group: {S}. Long being promoted: "{lt.strip()}" {lu.strip()}. Nothing is attached: everything is below or behind the links.
REPORT (measured on the final files):
""" + "\n".join(rows) + f"""
Voice: {a.voice or '?'} | Cost: {a.cost or 'not stated'} | Style pick: {a.style or 'MISSING: flag it'} | Open issues: {a.notes or 'none'}
LINKS (GitHub, resumable):
""" + "\n".join(links) + """
SPOKEN TEXT (from the final .srt files):
""" + "\n".join(texts) + f"""
CREDITS AND SOURCES:
{cred_txt}
Do, in order, one step per reply and wait for me: (1) QC: I watch the Shorts and send notes by Short + mm:ss; anything needing a
re-render becomes a numbered fix list plus a short Claude Code prompt; (2) packaging per Short: title + 2-3 fallbacks (main keyword
early), description with sources and disclaimers, 3-5 hashtags, pinned comment, the pointer to the long; rate each 1-10 with its
biggest swipe risk + fix; (3) schedule (day + Cairo time) around the long, plus what to watch in the first 48 h; (4) ledger +
channel profile + lemo register update (send the changed skill files)."""
    rep = f"# HANDBACK: {S} ({len(a.item)} Shorts)\n" + "\n".join(rows) + f"\n\n## PASTE THIS IN A NEW WEB CHAT (attach nothing)\n{fence}\n{prompt}\n{fence}\n"
    open(f"{H}/HANDBACK.md", "w").write(rep); print(rep)
    print(f"Saved {os.path.abspath(H)}/HANDBACK.md. End the reply with: Next: open a NEW web chat and paste the prompt above (attach nothing).")
    sys.exit(0)
if not os.path.exists(V): sys.exit(f"video not found: {V}")
H = f"99-exports/{S}-handback"; os.makedirs(H, exist_ok=True)
dur = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", V]).stdout.strip() or 0)
vs = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", V]).stdout.strip().strip(",")
lufs = peak = "?"
for l in sh(["ffmpeg", "-nostats", "-i", V, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.splitlines():
    if l.strip().startswith("I:"): lufs = l.split()[1]
    if l.strip().startswith("Peak:"): peak = l.split()[1]
blk = sh(["ffmpeg", "-nostats", "-i", V, "-vf", "blackdetect=d=0.4:pix_th=0.06", "-an", "-f", "null", "-"]).stderr.count("black_start")
chap = f"02-videos/{S}/chapters.json"; chapters = json.load(open(chap)) if os.path.exists(chap) else []
fmt = lambda t: f"{int(t//60)}:{int(t%60):02d}"
ch_txt = "\n".join(f"{fmt(c['t'])} {c['title']}" for c in chapters) or "(no chapters.json: build chapters from script.md act headings)"
cred = f"99-exports/{S}-credits.txt"; cred_txt = open(cred).read().strip() if os.path.exists(cred) else "(no credits file)"
thumbs = sorted(os.path.basename(p) for p in glob.glob(f"99-exports/{S}-thumb*.jpg"))
tdesc = f"02-videos/{S}/thumbs.md"; tdesc_txt = open(tdesc).read().strip() if os.path.exists(tdesc) else "(describe each thumbnail: text, idea)"
B = a.base.rstrip("/")
link = lambda f: f"{B}/{f}" if B else f"NOT PUSHED: {f}"
links = "\n".join(f"- {n}: {link(f)}" for n, f in [("Video MP4", f"{S}.mp4")] + [(f"Thumbnail {i+1}", t) for i, t in enumerate(thumbs)]
                  + [("Voiceover MP3", f"{S}-voiceover-trimmed.mp3"), ("Credits", f"{S}-credits.txt")])
rc = sh([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rulecheck.py"), "video", V,
         f"00-setup/engine/public/{S}/vo.wav"]).stdout.strip().splitlines()[-1:] or ["rulecheck not run"]
fence = "`" * 3
prompt = f"""Use the nvidia-3d-animation skill, AFTER-RENDER part (web chat). Channel: {a.channel or 'Drawn to Tech (@DrawnToTech-77)'}.
The video "{a.title}" (slug {S}, {fmt(dur)}) was made in Claude Code. Nothing is attached: everything is below or behind the links.
REPORT: {vs} | {dur:.1f} s | {lufs} LUFS, peak {peak} dBFS | black stretches {blk} | rulecheck: {rc[0]}
Voice: {a.voice or '?'} | Cost: {a.cost or 'not stated'} | Style pick: {a.style or 'MISSING: flag it'} | Open issues: {a.notes or 'none'}
LINKS (GitHub, resumable):
{links}
CHAPTERS (measured):
{ch_txt}
THUMBNAILS:
{tdesc_txt}
CREDITS AND SOURCES:
{cred_txt}
Do, in order, one step per reply and wait for me: (1) QC: I watch the MP4 and send notes by mm:ss; anything needing a re-render
becomes a numbered fix list plus a short Claude Code prompt; (2) Stage 9: open the 3 thumbnail links, pick one, rate all 3
(1-10, biggest click-away risk + fix); (3) Stage 10 revisions if any; (4) the upload pack: SEO file name, title + 3 fallbacks
(main keyword early, must not repeat the thumbnail text), full description as one copy block (chapters above, sources,
disclaimers), tags, hashtags, pinned comment, end-screen plan, category; (5) schedule (day + Cairo time) and Test & Compare plan;
(6) ledger + channel profile + lemo register update (send the changed skill files)."""
rep = f"""# HANDBACK: {a.title} ({S})
{vs} | {fmt(dur)} | {lufs} LUFS | peak {peak} | black {blk} | {rc[0]}

## PASTE THIS IN A NEW WEB CHAT (attach nothing)
{fence}
{prompt}
{fence}
"""
open(f"{H}/HANDBACK.md", "w").write(rep); print(rep)
print(f"Saved {os.path.abspath(H)}/HANDBACK.md. End the reply with: Next: open a NEW web chat and paste the prompt above (attach nothing).")
