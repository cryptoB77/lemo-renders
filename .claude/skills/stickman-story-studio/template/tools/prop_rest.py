#!/usr/bin/env python3
"""Nothing may float. Free, no render.

Owner, 2026-12-25, having watched the clip: "A FLOATING BOOK OR BOX in the air (shot 22 and shot
24). Nothing may float. Every prop is held in a hand, rests on a surface, or hangs from something."

So every PHYSICAL prop must satisfy one of:
  * HELD   - an actor stands within reach and the prop sits at hand height above that actor's feet
  * RESTING - the prop's bottom sits on a known surface of its set (desk, table, chest, bench, dais,
             well rim, slate rail) within a tolerance
  * GROUNDED - it sits on the floor
  * MOUNTED - it is flat against the set's board or wall (the slate cards, the chalk writing)

Atmospheric effects (dust, motes, smoke, flash, a cast shadow) and TEXT PLATES are not physical
props and are skipped by name - a text card is a caption, not an object in the room.

Usage: python3 -I tools/prop_rest.py [web/story.js] [--list]
Exit 1 if any physical prop floats.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(HERE, "web", "story.js")
sys.path.insert(0, os.path.join(HERE, "tools"))
import mkstory                                     # SET_SOLIDS and the set origins live there
CAST = json.load(open(os.path.join(HERE, "web", "cast.json")))

# effects and captions, not objects
SKIP = {"pMotes", "pChalkDust", "pShadow", "pFire", "pSnuff", "pTear", "pRipple", "pStamp",
        "pStampOf", "pBars", "pFlag", "pFlagWhite", "pHand", "pArrow", "pRubble"}
# props that are WRITING or MOUNTED on the set's board rather than held
MOUNTED = {"pChalk", "pEraser", "pPage", "pPig"}
REACH = 1.05          # m, how far a hand can be from the prop's centre, horizontally
HAND_LO, HAND_HI = 0.55, 1.75   # m above the actor's feet
REST_TOL = 0.22       # m, how far a prop's bottom may sit above a surface

src = open(SRC).read()
i = src.index("export const SHOTS = [")
blocks = re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)
# r2e: anim() gained an optional per-effect step count, which made this regex match NOTHING - 0 of
# 236 calls - and the gate reported "0 props float" because it could no longer see a single prop.
# Same class as the 5-argument K() and the dead() blindness earlier in this film. The trailing
# argument is now optional, and the count of what was matched is printed so a silent zero cannot
# look like a pass again.
ANIM = re.compile(r'anim\("(\w+?)\d*", \d+, \d+, (p\w+)[^,]*, u\([^)]*\), '
                  r'([-\d.]+), ([-\d.]+), ([-\d.]+), ([\d.]+), ([\d.]+)(?:, \d+)?\)')
ACT = re.compile(r'(?:P|dead|X)\(f, "(\w+)", ([-\d.]+), ([-\d.]+)')
YEX = re.compile(r'\{[^{}]*\by:\s*([-\d.]+)')

def surfaces(st):
    """(x0,x1,z0,z1,top) for everything a prop could rest on in this set, plus the floor."""
    return list(mkstory.SET_SOLIDS.get(st, ())) + [(-1e4, 1e4, -1e4, 1e4, 0.0)]

bad, checked = [], 0
for n, b in blocks:
    n = int(n)
    sm = re.search(r'set: "(\w+)"', b)
    st = sm.group(1) if sm else ""
    pm = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    acts = []
    if pm:
        for a in ACT.finditer(pm.group(1)):
            tail = pm.group(1)[a.end():a.end() + 90]
            ye = YEX.search(tail)
            acts.append((a.group(1), float(a.group(2)), float(a.group(3)),
                         float(ye.group(1)) if ye else 0.0))
    for m in ANIM.finditer(b):
        key, fn = m.group(1), m.group(2)
        if fn in SKIP or key in ("card", "fg", "lawbook") and fn in SKIP:
            continue
        if fn in SKIP:
            continue
        x, y, z, w, h = map(float, m.group(3, 4, 5, 6, 7))
        checked += 1
        bottom = y - h / 2.0
        why = None
        if fn in MOUNTED:
            why = "mounted"
        if why is None:
            for nm, ax, az, ay in acts:
                sc = CAST.get(nm, {}).get("scale", 1.0)
                if math.hypot(x - ax, z - az) <= REACH and HAND_LO * sc <= (y - ay) <= HAND_HI * sc:
                    why = "held by %s" % nm
                    break
        if why is None:
            for (x0, x1, z0, z1, top) in surfaces(st):
                if x0 - 0.25 <= x <= x1 + 0.25 and z0 - 0.25 <= z <= z1 + 0.25 \
                        and -0.05 <= bottom - top <= REST_TOL:
                    why = "resting on a surface at %.2f" % top
                    break
        if why is None:
            bad.append((n, fn, x, y, z, bottom))
        elif "--list" in sys.argv:
            print("   ok   shot %-4d %-10s %s" % (n, fn, why))

print("physical props checked : %d" % checked)
SRC = open(os.path.join(HERE, "web", "story.js")).read()
print("anim() calls seen       : %d of %d in story.js" % (len(ANIM.findall(SRC)), SRC.count("anim(")))
# a gate that matches nothing must never be able to report a pass
if SRC.count("anim(") and not ANIM.findall(SRC):
    print("\nPROP REST: FAIL - the prop matcher matched NOTHING; it has gone blind"); raise SystemExit(1)
print("props that FLOAT        : %d   (target 0)" % len(bad))
for n, fn, x, y, z, bottom in bad:
    print("   shot %-4d %-10s at (%.2f, %.2f, %.2f); its bottom is %.2f m with nothing under it"
          % (n, fn, x, y, z, bottom))
print("PROP REST: " + ("PASS" if not bad else "FAIL"))
sys.exit(0 if not bad else 1)
