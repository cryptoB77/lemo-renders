#!/usr/bin/env python3
"""SHOT-ALIGNED RENDER SHARDS - the fix for the mid-shot lighting pop, with NO engine or workflow edit.

THE FAULT. world.js freezes the sun per shot (`if (!this._sun || this._sunKey !== S.sunKey) ...`) and
derives it FROM THE CAMERA. `this._sun` is empty in every fresh render page, so the sun is frozen from
the first frame THAT PAGE sees for the shot - not from the shot's first frame. When a shard boundary
lands mid-shot, the new process freezes a different sun and the whole picture steps. Measured on the
pilot at frame 1080: luma 126.6 -> 112.7, saturation 76.9 -> 64.2, 35% of pixels changed.

WHY ALIGNING SHARDS IS ENOUGH, measured rather than assumed. Inside one shard, render.mjs hands frames
out from a shared queue, so each page's first frame of a shot is at most (workers - 1) frames after the
shot starts, and adjacent cameras give nearly the same sun. Shot 18 (frames 1031-1084) rendered as one
contiguous block on 2 workers: largest in-shot luma step 0.85, against a gate threshold of 4.0. The
residual grows with worker count, so it is worth re-checking if workers ever goes much above 2.

This needs no change to render-stickman.yml and no engine edit: it only chooses the `first`/`count`
numbers the existing workflow inputs already take.

  python3 -I tools/shards.py --size 380                 # aligned shards for the full film
  python3 -I tools/shards.py --size 380 --audit         # which CURRENT 380-frame boundaries split a shot
  python3 -I tools/shards.py --size 380 --first 0 --last 650   # for a test clip
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(plan=None):
    return json.load(open(plan or os.path.join(HERE, "plan.json")))


def aligned(shots, size, first=0, last=None):
    """Shards of about `size` frames that NEVER split a shot."""
    last = last if last is not None else max(s["b"] for s in shots)
    starts = [s["a"] for s in shots if first <= s["a"] < last]
    if not starts or starts[0] != first:
        starts = [first] + starts
    out, cur = [], starts[0]
    for a in starts[1:] + [last]:
        if a - cur >= size:
            out.append((cur, a - cur)); cur = a
    if cur < last:
        out.append((cur, last - cur))
    return out


if __name__ == "__main__":
    def flag(n, d):
        return int(sys.argv[sys.argv.index("--" + n) + 1]) if "--" + n in sys.argv else d
    shots = load()
    size = flag("size", 380)
    first = flag("first", 0)
    total = max(s["b"] for s in shots)
    last = flag("last", total)

    if "--audit" in sys.argv:
        starts = {s["a"] for s in shots}
        spans = {(s["a"], s["b"]) for s in shots}
        bad = []
        for b in range(size, total, size):
            if b not in starts:
                shot = next((s for s in shots if s["a"] < b < s["b"]), None)
                if shot:
                    bad.append((b, shot["n"], shot["a"], shot["b"]))
        print("AUDIT of the CURRENT fixed %d-frame shards over %d frames" % (size, total))
        print("boundaries that fall MID-SHOT (each one is a lighting pop in the finished picture): "
              "%d of %d" % (len(bad), (total - 1) // size))
        for b, n, a, bb in bad:
            print("   frame %-6d splits shot %-4d (%d-%d), %d frames into it" % (b, n, a, bb, b - a))
        sys.exit(0)

    sh = aligned(shots, size, first, last)
    print("shot-aligned shards, target size %d, frames %d-%d: %d shards" % (size, first, last, len(sh)))
    for a, c in sh:
        print("   first=%-6d count=%-5d  (frames %d-%d)" % (a, c, a, a + c - 1))
    print()
    print("every boundary is a shot start, so no page ever freezes the sun mid-shot.")
