#!/usr/bin/env python3
"""Subject-in-frame test. Free, no render.

The lesson of 2026-12-20: camcheck.py and rulecheck.py both PASSED a story.js in which 167 of 233
shots had no visible person, because neither one can see where a camera is POINTED relative to where
an actor STANDS. This test closes that hole.

For every shot it re-derives the camera frustum from the emitted K(...) numbers and asks: is the
shot's named subject actually inside it? The subject is the shot's actors if the plan puts people in
it, otherwise its prop/card anchor.

Usage: python3 -I tools/visibility_check.py web/story.js
Exit 1 if any shot fails.
"""
import json, math, re, sys, os

ASPECT = 16 / 9
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = re.sub(r"//[^\n]*", "", open(sys.argv[1] if len(sys.argv) > 1 else "web/story.js").read())
meta = {m["n"]: m for m in json.load(open(os.path.join(HERE, "shotmeta.json")))}

SHOT = re.compile(
    r"\{ a: (\d+), b: (\d+).*?cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], "
    r"\[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)[,)].*?people: \(f\) => \[(.*?)\](.*?)(?=\n  \{ a:|\n\];)",
    re.S)

def in_frustum(cam, look, fov, pt):
    px, py, pz = cam
    fx, fy, fz = look[0] - px, look[1] - py, look[2] - pz
    L = math.sqrt(fx * fx + fy * fy + fz * fz) or 1.0
    fx, fy, fz = fx / L, fy / L, fz / L
    vx, vy, vz = pt[0] - px, pt[1] - py, pt[2] - pz
    d = math.sqrt(vx * vx + vy * vy + vz * vz) or 1.0
    dot = (vx * fx + vy * fy + vz * fz) / d
    if dot <= 0:
        return False, 999.0          # behind the lens
    ang = math.degrees(math.acos(max(-1.0, min(1.0, dot))))
    vhalf = fov / 2.0
    hhalf = math.degrees(math.atan(math.tan(math.radians(vhalf)) * ASPECT))
    return ang < hhalf * 0.92, ang    # 0.92 keeps the subject off the very edge

def _yof(extra):
    """the trailing dict may carry roll and noBob beside y (the carried corpse), so read y by name."""
    if not extra:
        return 0.0
    m = re.search(r"y:\s*([-\d.]+)", extra)
    return float(m.group(1)) if m else 0.0


def main():
    shots = SHOT.findall(src)
    if len(shots) != 233:
        print("FAIL: parsed %d shots, expected 233" % len(shots)); sys.exit(1)
    vis_char = vis_prop = fails = 0
    bad = []
    for i, (a, b, px, py, pz, lx, ly, lz, fov, ppl, rest) in enumerate(shots, start=1):
        cam = (float(px), float(py), float(pz)); look = (float(lx), float(ly), float(lz)); fov = float(fov)
        m = meta.get(i, {})
        # walkers are emitted as "x0 + (x1 - x0) * u(f,a,b)": take the MIDPOINT of the travel.
        actors = []
        for mw in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', ppl):
            w, x0, x1, z0, z1 = mw.group(1), *map(float, mw.group(2, 3, 4, 5))
            actors.append((w, (x0 + x1) / 2, (z0 + z1) / 2, 0.0))
        # A P() may carry a y offset ({ y: 0.78 } lifts the corpse onto the dais). Testing every
        # actor at a standing figure's 0.95 m called four corpse close-ups out of frame when the
        # body was simply higher than the test point.
        for mp in re.finditer(r'(?:P|dead)\(f, "(\w+)", ([-\d.]+), ([-\d.]+), \{[^{}]*\}'
                              r'(?:, \{([^{}]*)\})?\)', ppl):
            actors.append((mp.group(1), float(mp.group(2)), float(mp.group(3)),
                           _yof(mp.group(4))))
        ok = False; why = ""
        if actors:
            seen = [w for w, ax, az, ay in actors
                    if any(in_frustum(cam, look, fov, (ax, 0.95 + ay + dy, az))[0]
                           for dy in (-0.45, 0.0, 0.55))]
            if seen:
                ok = True; vis_char += 1
            else:
                why = "all %d actor(s) outside the frustum: %s" % (len(actors), ",".join(w for w, _, _, _ in actors))
        else:
            # no people: the subject is the prop or card anchor
            # the fn may be a factory call, e.g. pStampOf("HANGED"), not just a bare name
            pm = re.search(r'anim\("[a-z]+\d+", \d+, \d+, (?:\w+(?:\("[^"]*"\))?), u\([^)]*\), '
                           r'([-\d.]+), ([-\d.]+), ([-\d.]+)', rest)
            cm = re.search(r'card\("s\d+", \[[^\]]*\], ([-\d.]+), ([-\d.]+), ([-\d.]+)', rest)
            pts = []
            if pm: pts.append(("prop", (float(pm.group(1)), float(pm.group(2)), float(pm.group(3)))))
            if cm: pts.append(("card", (float(cm.group(1)), float(cm.group(2)), float(cm.group(3)))))
            seen = [k for k, p in pts if in_frustum(cam, look, fov, p)[0]]
            if seen:
                ok = True; vis_prop += 1
            else:
                why = "no people, and its %s anchor is outside the frustum" % ("/".join(k for k, _ in pts) or "missing")
        if not ok:
            fails += 1; bad.append((i, why))
    print("shots with a visible character        : %d" % vis_char)
    print("shots with a visible named prop/card  : %d" % vis_prop)
    print("shots that FAIL (subject not in frame): %d" % fails)
    for n, w in bad[:40]:
        print("   shot %-4d %s" % (n, w))
    if len(bad) > 40:
        print("   ... %d more" % (len(bad) - 40))
    print("VISIBILITY: " + ("PASS" if not fails else "FAIL"))
    sys.exit(1 if fails else 0)

main()
