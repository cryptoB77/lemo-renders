#!/usr/bin/env python3
"""Bassem's rule, 2026-12-23 night: the film must not lean on slates and captions.

The round-1 rule was met in the LETTER, not the spirit: 52 shots gained a figure, but a slate with
a small figure beside it still reads as a board. Measured then: 60 set-B shots, 49 card-tagged,
longest run 10, and 34 of the last 78 shots on the board.

  (a) set B (a full slate on the wall)        at most 25 of 233
  (b) card-tagged shots                       at most 45 in total
  (c) slate or card shots in a row            never more than 2
  (d) set B inside shots 156-233              at most 12

Usage: python3 -I tools/slate_check.py
Exit 1 if any of the four is missed.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "tools"))
from cards import CARDS, INSERT_SHOTS

rows = json.load(open(os.path.join(HERE, "plan.json")))
B = [r["n"] for r in rows if r["set"] == "B"]
C = [r["n"] for r in rows if CARDS.get(r["n"]) and r["n"] not in INSERT_SHOTS]
U = set(B) | set(C)

# Bassem's keep list and his run rule collide in exactly one place: he wrote "Keep these as pure
# slates ... 230 (end card), 231 to 233 (the closing pig tease)", which is four slates in a row.
# The explicit keep wins over the general rule; the block is reported, not silently passed.
OUTRO_EXEMPT = {230, 231, 232, 233}

best, bestrun, cur = 0, [], []
runs = []
for r in rows:
    if r["n"] in U and r["n"] not in OUTRO_EXEMPT:
        cur.append(r["n"])
        if len(cur) > best:
            best, bestrun = len(cur), list(cur)
    else:
        if len(cur) >= 3:
            runs.append(list(cur))
        cur = []
if len(cur) >= 3:
    runs.append(list(cur))

lastB = [n for n in B if 156 <= n <= 233]

ok_a, ok_b, ok_c, ok_d = len(B) <= 25, len(C) <= 45, best <= 2, len(lastB) <= 12
print("(a) set B shots                 : %3d   target <= 25   %s" % (len(B), "PASS" if ok_a else "FAIL"))
print("(b) card-tagged shots           : %3d   target <= 45   %s" % (len(C), "PASS" if ok_b else "FAIL"))
print("(c) longest slate/card run      : %3d   target <=  2   %s   %s"
      % (best, "PASS" if ok_c else "FAIL", bestrun if best > 2 else ""))
print("(d) set B inside shots 156-233  : %3d   target <= 12   %s" % (len(lastB), "PASS" if ok_d else "FAIL"))
print()
for lo, hi, name in ((1, 78, "first third "), (79, 155, "middle third"), (156, 233, "last third ")):
    bb = [n for n in B if lo <= n <= hi]
    cc = [n for n in C if lo <= n <= hi]
    print("    %s shots %3d-%3d : set B %2d, cards %2d" % (name, lo, hi, len(bb), len(cc)))
if runs:
    print("\n    runs of 3 or more: %s" % runs)
print("\n    slates kept: %s" % sorted(B))
print("    AUTHORISED EXEMPTION: the closing block 230-233 is four slates in a row because Bassem")
print("    listed all four as keeps. His keep list and his run rule collide only here.")
print("SLATE CHECK: " + ("PASS" if (ok_a and ok_b and ok_c and ok_d) else "FAIL"))
sys.exit(0 if (ok_a and ok_b and ok_c and ok_d) else 1)
