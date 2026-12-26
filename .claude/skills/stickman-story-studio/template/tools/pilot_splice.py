#!/usr/bin/env python3
"""Splice the three locked inserts into the pilot picture.

THE DEFECT THIS FIXES. The first pilot clip was cut straight off the raw render, so shots 16 and 27
played as bare plates - 4.4 seconds of empty street and empty wall in a 60 second cut. I had told
the owner those shots are "replaced at the splice step", which is true, and then did not run the
splice. The third reviewer caught it from the clip's own frames and was right to.

The insert clips are the SAME ones the v1 splice used; they are not re-rendered and not changed.
Boundaries are shot cuts, which are keyframes, so every copied span is stream-copied: only the
inserts carry their own encoding.

Usage: python3 -I tools/pilot_splice.py <picture.mp4> <out.mp4>
"""
import os, subprocess, sys

PIC, OUT = sys.argv[1], sys.argv[2]
SP = ("/private/tmp/claude-501/-Users-bassemsabry-Downloads-Cadaver-Synod/"
      "7ce2178f-effb-4492-9844-c49eba0e2d48/scratchpad/splice")
WORK = "out/splice"
os.makedirs(WORK, exist_ok=True)
FPS = 30.0

# (shot, first frame, last frame, insert clip) - the locked inserts inside frames 0-1799
# r2e: 16 and 27 are IN-ENGINE shots now (INSERT-PLAN.md), so only the surviving chapter card is
# spliced. Splicing the old cards over the new shots would put the thing we removed back.
INSERTS = [(12, 623, 670, "p01_ins12_623-670.mp4")]
TOTAL = 1800

def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        print("FAILED:", " ".join(c[:6]), r.stderr[-400:]); raise SystemExit(1)

def nframes(f):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                               "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f],
                              capture_output=True, text=True).stdout.strip().rstrip(","))

parts, cur = [], 0
for i, (shot, a, b, clip) in enumerate(INSERTS):
    src = os.path.join(SP, clip)
    if not os.path.exists(src):
        print("MISSING insert clip:", src); raise SystemExit(1)
    if a > cur:                                   # the copied span before this insert
        p = os.path.join(WORK, "c%02d.mp4" % i)
        run(["ffmpeg", "-y", "-v", "error", "-i", PIC, "-ss", "%.6f" % (cur / FPS),
             "-t", "%.6f" % ((a - cur) / FPS), "-c", "copy", "-avoid_negative_ts", "1", p])
        parts.append((p, "copy %d-%d" % (cur, a - 1)))
    # The main render is yuvj420p / FULL range (it comes from JPEGs); the insert clips are
    # yuv420p / LIMITED range, because a different renderer made them. Concatenating the two with
    # -c copy produces a file that stops decoding cleanly after the second insert - frames past
    # 874 came back empty. So each insert is converted to the picture's own pixel format and range
    # first. The copied spans are still stream-copied and stay bit-identical.
    norm = os.path.join(WORK, "n%02d.mp4" % i)
    run(["ffmpeg", "-y", "-v", "error", "-i", src,
         "-vf", "scale=in_range=tv:out_range=pc,format=yuvj420p",
         "-c:v", "libx264", "-crf", "16", "-bf", "0", "-g", "1",
         "-pix_fmt", "yuvj420p", "-color_range", "pc", "-an", norm])
    parts.append((norm, "INSERT shot %d  %d-%d (range-matched)" % (shot, a, b)))
    cur = b + 1
if cur < TOTAL:
    p = os.path.join(WORK, "ctail.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i", PIC, "-ss", "%.6f" % (cur / FPS),
         "-c", "copy", "-avoid_negative_ts", "1", p])
    parts.append((p, "copy %d-%d" % (cur, TOTAL - 1)))

lst = os.path.join(WORK, "list.txt")
with open(lst, "w") as fh:
    for p, _ in parts:
        fh.write("file '%s'\n" % os.path.abspath(p))
for p, what in parts:
    print("  %-26s %4d frames   %s" % (os.path.basename(p), nframes(p), what))

run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", OUT])
n = nframes(OUT)
print("\nspliced: %d frames (expected %d) -> %s" % (n, TOTAL, OUT))
if n != TOTAL:
    print("FRAME COUNT WRONG"); raise SystemExit(1)
