#!/usr/bin/env python3
"""Every interior camera must sit INSIDE its own shell. A lens outside the room renders the wall.
Run before any render that uses the sets."""
import re, sys
# set -> (origin axis value, half width in x, half depth in z, ceiling height)
BOUNDS = {"L": (0, 15, 10, 12), "P": (300, 5.5, 4.5, 4.6), "C": (600, 3, 2.5, 3.4), "B": (-600, 6, 4, 4.2)}
ORIG = {"LX": 0, "PX": 300, "RX": -300, "CX": 600, "BX": -600, "GZ": 300, "TZ": -300}
def val(e):
    e = e.strip()
    m = re.fullmatch(r"([A-Z]{2})\s*([+-])\s*([\d.]+)", e)
    if m: return ORIG[m.group(1)] + (1 if m.group(2) == "+" else -1) * float(m.group(3))
    if e in ORIG: return ORIG[e]
    return float(e)
src = re.sub(r"//[^\n]*", "", open(sys.argv[1]).read())   # strip line comments: they break the cam/people match
bad = 0
for blk in re.findall(r'\{\s*a:\s*(\d+).*?set:\s*"(\w)".*?cam:\s*\[(.*?)\]\s*,\s*people', src, re.S):
    a, st, cams = blk
    if st not in BOUNDS: continue
    ox, hx, hz, hy = BOUNDS[st]
    for key in re.findall(r"K\(\s*\d+\s*,\s*\[([^\]]+)\]", cams):
        x, y, z = [val(v) for v in key.split(",")]
        if abs(x - ox) > hx - 0.3 or abs(z) > hz - 0.3 or not (0.3 < y < hy - 0.3):
            print(f"FAIL shot a={a} set {st}: camera ({x:.2f},{y:.2f},{z:.2f}) is outside/too close to the shell"); bad += 1
print("camcheck: " + ("PASS, every interior camera is inside its room" if not bad else f"FAIL, {bad} camera key(s) outside"))
sys.exit(1 if bad else 0)
