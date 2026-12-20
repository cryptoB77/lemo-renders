#!/usr/bin/env python3
"""handback.py: the LAST step in Claude Code. Collects everything the web chat needs for packaging into out/handback/
and writes out/handback/HANDBACK.md with a filled-in paste prompt for the web chat.
Usage: python3 handback.py --video out/<slug>.mp4 --channel "<name>" --story "<title>" --cost "<$ total>" \
         --style "<Style pick block text>" [--qa "<QA line from finish.py>"] [--notes "<anything open>"]
Looks for the .srt next to the video, out/thumbs/*.jpg, any *cover*.jpg in out/, cast.json and the sheet. No network, no spend."""
import argparse, glob, json, os, shutil, subprocess, sys
ap = argparse.ArgumentParser()
for k in ("video", "channel", "story", "cost", "style", "qa", "notes"): ap.add_argument("--" + k, default="")
a = ap.parse_args()
if not os.path.exists(a.video): sys.exit(f"video not found: {a.video}")
H = "out/handback"; os.makedirs(H, exist_ok=True)
def sh(c): return subprocess.run(c, capture_output=True, text=True).stdout.strip()
dur = float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video]) or 0)
vs = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", a.video])
e = subprocess.run(["ffmpeg", "-nostats", "-i", a.video, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = peak = "?"
for l in e.splitlines():
    if l.strip().startswith("I:"): lufs = l.split()[1]
    if l.strip().startswith("Peak:"): peak = l.split()[1]
files = [a.video, os.path.splitext(a.video)[0] + ".srt"] + sorted(glob.glob("out/thumbs/*.jpg")) + sorted(glob.glob("out/*cover*.jpg")) \
        + [f for f in ("web/cast.json", "out/castsheet.jpg", "script.txt", "PLAN.md", "SEO.md") if os.path.exists(f)]
got, miss = [], []
for f in files:
    if os.path.exists(f): shutil.copy(f, H); got.append(os.path.basename(f))
    else: miss.append(f)
rep = f"""# HANDBACK: {a.story} ({a.channel})
Video: {os.path.basename(a.video)} | {dur:.1f} s | {vs} | loudness {lufs} LUFS, true peak {peak} dBFS
QA (finish.py): {a.qa or 'paste the QA line here'}
Cost in dollars: {a.cost or 'not stated'}
Style pick block: {a.style or 'MISSING: a video may not be packaged without it'}
Open issues: {a.notes or 'none'}
Files in this folder: {', '.join(got)}
Missing (not found, say so in the web chat): {', '.join(miss) or 'none'}

## PASTE THIS IN A NEW WEB CHAT (attach every file in this folder first)
Packaging for the stickman video "{a.story}" on {a.channel}. It was rendered in Claude Code; I attached the MP4, the .srt, the 3 thumbnail frames, the cast sheet and the report above.
Do everything after the render in this chat, in order, with the rules you already know: (1) watch the whole video end to end and run video-qc-before-send; fix or flag findings and wait for my OK; (2) pick the cover/thumbnail from my 3 frames and make the 9:16 cover (80% rule, crest, text 8-80%); (3) title plus 2-3 fallbacks, the whole description as one copy-all block (SEO, main keyword first, chapters if long, sources), tags, hashtags, playlist(s) with descriptions; (4) community post text with its square image and the pinned comment; (5) the schedule (day + Cairo time) and the go-live reminders; (6) the lemo-opuscar Style pick register entry and the channel's looks register, then give me the updated skills; (7) add the video to the saved topic list as done. No package until QC is done and I approve the findings.
Report from Claude Code:
{a.story}: {dur:.1f} s, {lufs} LUFS, QA {a.qa or '?'}, cost {a.cost or '?'}. Style pick: {a.style or '?'}. Open issues: {a.notes or 'none'}.
"""
open(f"{H}/HANDBACK.md", "w").write(rep); print(rep)
print(f"\nHANDBACK folder: {os.path.abspath(H)}  ({len(got)} files). Next: open a NEW web chat, attach these files, paste the prompt above.")
