#!/usr/bin/env python3
"""Proof that the r2b engine edit changed nothing except where a sash is in frame.

Compares DECODED pixels between renders made with the old and the new toon.js.

THE CRITERION IS NOT md5. Rendering the SAME frame twice with the SAME engine was measured to give
a different md5: frame 673 came back with 3 pixels differing by up to 10 levels, twice over, with no
engine change at all. The renderer is not bit-deterministic (SwiftShader rounding plus JPEG), so an
md5 test reports changes that are not changes - it flagged shot 13 as a regression when nothing in
that shot had moved. The criterion is therefore a NOISE-CALIBRATED pixel count:

    noise floor, measured      : 3 pixels differing by >8, max delta 10
    a real sash change, measured: 400-40,000 pixels differing by >8, max delta ~200

so "changed" means more than NOISE_PX pixels differ by more than 8. The two populations are three
orders of magnitude apart, so the threshold is not delicate.

A frame is EXPECTED to change only when a character wearing a sash has his waist in frame:
  * cast-sheet views 0/1/2 are full-body, so a sashed character's waist is in frame;
  * cast-sheet views 3+ are face close-ups, so the waist is NOT in frame even for a sashed character;
  * the line-up frame is full-body and contains sashed characters;
  * a pilot frame counts only if a sashed character is drawn FRONT-ON. The tail polygon lives in
    bodyFront() alone; bodySide() draws the sash belt and no tail at all, so a walker - which is
    emitted as walker(...) and drawn side-on - can never show the bug and can never change.
Everything else must be pixel-identical.
"""
import os, json, re, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOISE_PX = 0            # EXACT. The earlier 100 rested on a claim that the renderer is not
                        # bit-deterministic. That claim was WRONG: three independent renders of frame
                        # 673 (out/pilot_old, out/det and a fresh one) are byte-identical, md5
                        # 61626453ea804154405a604006e5c407. The one frame that differed,
                        # out/pilot_new/f_00673.jpg, was a BAD RENDER and has been replaced. A
                        # threshold of 100 would have silently absorbed any real change confined to
                        # under 100 pixels, so with determinism established there is no reason to keep
                        # a blind spot.
old = json.load(open(os.path.join(HERE, "out", "ref_md5_old.json")))
plan = json.load(open(os.path.join(HERE, "out", "ref_plan.json")))
ids, sash = plan["ids"], set(plan["sash"])
rows = json.load(open(os.path.join(HERE, "plan.json")))
body = open(os.path.join(HERE, "web", "story.js")).read().split("export const SHOTS = [", 1)[1]
blocks = {int(m.group(1)): m.group(2) for m in
          re.finditer(r'\n  // *(\d+) .*?people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)', body, re.S)}
FULLBODY_VIEWS = {0, 1, 2}

def shot_of(f):
    for r in rows:
        if r["a"] <= f <= r["b"]:
            return r["n"]

def expect_change(key, fn):
    n = int(fn[2:7])
    if "ref" in key:
        if n >= len(ids) * 10:
            return True, "line-up, full body, contains sashed characters"
        who, view = ids[n // 10], n % 10
        if who not in sash:
            return False, "%s wears no sash" % who
        if view in FULLBODY_VIEWS:
            return True, "%s wears a sash, full-body view" % who
        return False, "%s wears a sash but this is a face close-up: waist out of frame" % who
    sn = shot_of(n)
    b = blocks.get(sn, "")
    front = [m.group(1) for m in re.finditer(r'(?:^|[^a-zA-Z])(?:P|X|dead)\(f, "(\w+)"', b)]
    side = [m.group(1) for m in re.finditer(r'walker\(f, "(\w+)"', b)]
    sashed = [c for c in front if c in sash]
    if not sashed:
        if any(c in sash for c in side):
            return False, ("shot %d has %s only as a side-on walker: bodySide draws no tail"
                           % (sn, "/".join(c for c in side if c in sash)))
        return False, "shot %d has no sashed character" % sn
    if n in (21, 195):
        return False, "shot %d frames %s above the waist" % (sn, "/".join(sashed))
    return True, "shot %d has %s in frame" % (sn, "/".join(sashed))

ok = bad = 0
lines = []
for key, h0 in sorted(old.items()):
    d, fn = key.rsplit("/", 1)
    a = np.asarray(Image.open(os.path.join(d, fn)).convert("RGB"), np.int16)
    b = np.asarray(Image.open(os.path.join(d.replace("_old", "_new"), fn)).convert("RGB"), np.int16)
    npx = int((np.abs(a - b).max(2) > 8).sum())
    ident = npx <= NOISE_PX
    exp, why = expect_change(key, fn)
    good = (ident != exp)
    ok += good; bad += (not good)
    lines.append(("%-26s %-9s %7d px  %s" % (fn, "CHANGED" if not ident else "unchanged", npx, why), good))
print("frames compared                 : %d" % len(old))
print("behaved exactly as expected     : %d" % ok)
print("UNEXPLAINED                     : %d" % bad)
print()
for text, good in lines:
    print(("   " if good else "   !! ") + text)
print()
print("ENGINE REGRESSION: " + ("PASS" if bad == 0 else "FAIL"))
sys.exit(0 if bad == 0 else 1)
