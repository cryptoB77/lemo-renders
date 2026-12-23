# shift.py SHOTID "i,j" dx dz px pz  -> moves target x/z by dx/dz and camera x/z by px/pz on the listed keys of one shot in camera8.ts
import re, sys
sid, idx, dx, dz, px, pz = sys.argv[1], [int(x) for x in sys.argv[2].split(",")], *map(float, sys.argv[3:7])
p = "../camera8.ts"; s = open(p).read(); i = s.index('{ id: "' + sid); j = s.index("pushes:", i) if "pushes:" in s[i:s.index("\n  { id:", i + 5)] else s.index("\n  { id:", i + 5)
blk = s[i:j]; n = [0]
def f(m):
    k = n[0]; n[0] += 1
    if k not in idx: return m.group(0)
    P = [float(v) for v in m.group(2).split(",")]; T = [float(v) for v in m.group(3).split(",")]
    return f"k({m.group(1)}, [{P[0]+px:.2f}, {P[1]}, {P[2]+pz:.2f}], [{T[0]+dx:.2f}, {T[1]}, {T[2]+dz:.2f}]"
blk = re.sub(r"k\((\d+), \[([^\]]+)\], \[([^\]]+)\]", f, blk); s = s[:i] + blk + s[j:]; open(p, "w").write(s); print(blk)
