#!/usr/bin/env python3
"""Join the SHOT-ALIGNED render shards into one 1800-frame picture, then splice the locked inserts.

The shards are rendered as separate workflow runs (one per aligned boundary, `shards: 1`) so that no
shard ever starts mid-shot - see SHARD-PLAN.md. They come back as slice_00.mp4 per run, all encoded
with the same settings (-bf 0, yuv420p from JPEGs), so the join is a stream copy.

  python3 -I tools/join_pilot.py DIR_WITH_SLICES out/pilot2/picture.mp4
"""
import os, subprocess, sys, glob, re

SRC, OUT = sys.argv[1], sys.argv[2]
WORK = os.path.dirname(OUT) or "."
os.makedirs(WORK, exist_ok=True)

def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        print("FAILED:", " ".join(c[:8]), "\n", r.stderr[-500:]); raise SystemExit(1)
    return r.stdout

def nframes(f):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                               "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f],
                              capture_output=True, text=True).stdout.strip().rstrip(","))

# each run folder holds slice_00.json saying which frames it is, so the order is read, never assumed
# A range can appear TWICE when a shard was re-rendered after a fix. Keep the NEWEST file for each
# range and say which one was dropped, rather than silently concatenating both.
import json
best = {}
for j in glob.glob(os.path.join(SRC, "**", "slice_*.json"), recursive=True):
    m = json.load(open(j))
    key = (m["a"], m["b"])
    mt = os.path.getmtime(j)
    if key not in best or mt > best[key][0]:
        if key in best:
            print("   superseded: %s" % os.path.dirname(best[key][1]))
        best[key] = (mt, j.replace(".json", ".mp4"))
    else:
        print("   superseded: %s" % os.path.dirname(j))
parts = sorted((a, b, f) for (a, b), (_, f) in best.items())
print("shards found: %d" % len(parts))
total = 0
for a, b, f in parts:
    n = nframes(f)
    print("   frames %5d-%-5d  %4d frames  %s" % (a, b, n, os.path.basename(os.path.dirname(f))))
    if n != b - a + 1:
        raise SystemExit("ABORT: shard %d-%d holds %d frames" % (a, b, n))
    if a != total:
        raise SystemExit("ABORT: gap or overlap - expected shard to start at %d, got %d" % (total, a))
    total = b + 1
print("contiguous: 0..%d (%d frames)" % (total - 1, total))

lst = os.path.join(WORK, "shards.txt")
with open(lst, "w") as fh:
    for _, _, f in parts:
        fh.write("file '%s'\n" % os.path.abspath(f))
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", OUT])
print("joined -> %s  (%d frames)" % (OUT, nframes(OUT)))
