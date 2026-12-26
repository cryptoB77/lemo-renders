#!/usr/bin/env python3
"""Does a figure sit on top of a text card OR A WORD STAMP, in SCREEN space?

Round 3, 2026-12-24. Giving cards a facing angle so they stop rendering edge-on (shot 154) moved
every FLOATING card, and some landed on a head: shot 101's "EVERY PRIEST" lost the stem of its T
behind a cardinal's cap, and shot 173's "THE DEAD MAN" lay straight across Stephen's face. The
existing stage_audit occlusion test works on a 3-D cone from the lens and passed both, because the
card and the actor are at different depths and never intersect in the world - only on screen.

This projects the card rectangle and each actor's body box onto the frame and measures the overlap
of the two 2-D boxes. A card is "covered" when a figure IN FRONT OF IT overlaps the text area.

Usage: python3 -I tools/card_clear.py [web/story.js]
Exit 1 if any card is covered.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "web", "story.js")).read()
cast = json.load(open(os.path.join(HERE, "web", "cast.json")))
ASPECT = 16 / 9
BODY_W = 0.62          # a toon body is about this wide at scale 1
TEXT_INSET = 0.12      # textCard pads the box; the glyphs live inside this fraction
BITE = 1.5             # per cent of the glyph band a figure must cover before a word is damaged

i = src.index("export const SHOTS = [")
blocks = re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", src[i:], re.S)

def basis(cam, look):
    fx, fy, fz = look[0]-cam[0], look[1]-cam[1], look[2]-cam[2]
    n = math.sqrt(fx*fx+fy*fy+fz*fz) or 1.0
    fx, fy, fz = fx/n, fy/n, fz/n
    rx, rz = -fz, fx
    rn = math.hypot(rx, rz) or 1.0
    rx, rz = rx/rn, rz/rn
    ux, uy, uz = -(rz*fy), (rz*fx-rx*fz), (rx*fy)
    un = math.sqrt(ux*ux+uy*uy+uz*uz) or 1.0
    return (fx,fy,fz), (rx,0.0,rz), (ux/un,uy/un,uz/un)

def proj(cam, f, r, u, fov, p):
    v = (p[0]-cam[0], p[1]-cam[1], p[2]-cam[2])
    depth = v[0]*f[0]+v[1]*f[1]+v[2]*f[2]
    if depth <= 0.05:
        return None
    visH = 2*depth*math.tan(math.radians(fov/2))
    visW = visH*ASPECT
    su = (v[0]*r[0]+v[2]*r[2])/(visW/2)
    sv = (v[0]*u[0]+v[1]*u[1]+v[2]*u[2])/(visH/2)
    return su, sv, depth

bad = []
for n, b in blocks:
    n = int(n)
    k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)\)", b)
    cm = re.search(r'card\("s\d+", \[[^\]]*\], ([-\d.]+), ([-\d.]+), ([-\d.]+), ([\d.]+), ([\d.]+)', b)
    if not (k and cm):
        continue
    cam = tuple(map(float, k.group(1,2,3))); look = tuple(map(float, k.group(4,5,6))); fov = float(k.group(7))
    cx, cy, cz, cw, ch = map(float, cm.group(1,2,3,4,5))
    f, r, u = basis(cam, look)
    c = proj(cam, f, r, u, fov, (cx, cy, cz))
    if not c:
        continue
    cu, cv, cdepth = c
    visH = 2*cdepth*math.tan(math.radians(fov/2)); visW = visH*ASPECT
    # the glyph band, not the whole plate
    hw = (cw*(1-TEXT_INSET))/visW
    hh = (ch*(1-TEXT_INSET))/visH
    cbox = (cu-hw, cu+hw, cv-hh, cv+hh)
    m = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    acts = []
    if m:
        for p in re.finditer(r'P\(f, "(\w+)", ([-\d.]+), ([-\d.]+)', m.group(1)):
            acts.append((p.group(1), float(p.group(2)), float(p.group(3))))
        for w in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                             r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', m.group(1)):
            acts.append((w.group(1), (float(w.group(2))+float(w.group(3)))/2,
                         (float(w.group(4))+float(w.group(5)))/2))
    for w, ax, az in acts:
        sc = cast.get(w, {}).get("scale", 1.0)
        foot = proj(cam, f, r, u, fov, (ax, 0.0, az))
        head = proj(cam, f, r, u, fov, (ax, 1.75*sc, az))
        if not (foot and head):
            continue
        if head[2] > cdepth:          # the actor is BEHIND the card: it cannot cover it
            continue
        avH = 2*head[2]*math.tan(math.radians(fov/2)); avW = avH*ASPECT
        aw = (BODY_W*sc)/avW
        abox = (head[0]-aw, head[0]+aw, min(head[1],foot[1]), max(head[1],foot[1]))
        ox = min(cbox[1], abox[1]) - max(cbox[0], abox[0])
        oy = min(cbox[3], abox[3]) - max(cbox[2], abox[2])
        if ox > 0 and oy > 0:
            area = (ox*oy) / max(1e-6, (cbox[1]-cbox[0])*(cbox[3]-cbox[2]))
            # A letter OUTLINE grazing a body edge is not a defect - the round-3 reviewer looked at
            # shots 105 and 62, where the text crosses a hat, and called them acceptable because
            # every glyph is complete. What breaks a word is a figure taking a real bite out of it:
            # shot 101 measured 11% and lost the stem of its T, shot 173 measured 11% and lay across
            # a face. The threshold sits between the two.
            if 100*area >= BITE:
                bad.append((n, w, round(100*area, 1)))

# ---- the same test for WORD STAMPS -------------------------------------------------------------
# Round 3 final: shot 233 is the LAST image of the film and its red HANGED stamp was half behind the
# clerk, so it read "ANGED". The card test above never looked at stamps, and the title-safe clamp
# that put the plate inside the frame says nothing about what stands in front of it.
stamp_bad = []
for n, b in blocks:
    n = int(n)
    k = re.search(r"cam: \[K\(\d+, \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], \[([-\d.]+), ([-\d.]+), ([-\d.]+)\], ([\d.]+)\)", b)
    sm = re.search(r'anim\("stamp\d+", \d+, \d+, pStampOf\("([^"]*)"\), u\([^)]*\), '
                   r'([-\d.]+), ([-\d.]+), ([-\d.]+), ([\d.]+), ([\d.]+)\)', b)
    if not (k and sm):
        continue
    cam = tuple(map(float, k.group(1,2,3))); look = tuple(map(float, k.group(4,5,6))); fov = float(k.group(7))
    word = sm.group(1)
    sx, sy, sz, sw, sh = map(float, sm.group(2,3,4,5,6))
    f, r, u = basis(cam, look)
    c = proj(cam, f, r, u, fov, (sx, sy, sz))
    if not c:
        continue
    su, sv, sdepth = c
    visH = 2*sdepth*math.tan(math.radians(fov/2)); visW = visH*ASPECT
    # pStampOf paints the red plate across most of its canvas and the word inside it; a figure over
    # ANY of the plate eats a letter, so the whole plate has to be clear.
    hw, hh = (sw*0.80)/visW, (sh*0.36)/visH
    sbox = (su-hw, su+hw, sv-hh, sv+hh)
    m = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    acts = []
    if m:
        for p_ in re.finditer(r'P\(f, "(\w+)", ([-\d.]+), ([-\d.]+)', m.group(1)):
            acts.append((p_.group(1), float(p_.group(2)), float(p_.group(3))))
        for w_ in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                              r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', m.group(1)):
            acts.append((w_.group(1), (float(w_.group(2))+float(w_.group(3)))/2,
                         (float(w_.group(4))+float(w_.group(5)))/2))
    for w_, ax, az in acts:
        sc = cast.get(w_, {}).get("scale", 1.0)
        foot = proj(cam, f, r, u, fov, (ax, 0.0, az))
        head = proj(cam, f, r, u, fov, (ax, 1.75*sc, az))
        if not (foot and head) or head[2] > sdepth:
            continue
        avH = 2*head[2]*math.tan(math.radians(fov/2)); avW = avH*ASPECT
        aw = (BODY_W*sc)/avW
        abox = (head[0]-aw, head[0]+aw, min(head[1],foot[1]), max(head[1],foot[1]))
        ox = min(sbox[1], abox[1]) - max(sbox[0], abox[0])
        oy = min(sbox[3], abox[3]) - max(sbox[2], abox[2])
        if ox > 0 and oy > 0:
            area = (ox*oy) / max(1e-6, (sbox[1]-sbox[0])*(sbox[3]-sbox[2]))
            if 100*area >= BITE:
                stamp_bad.append((n, word, w_, round(100*area, 1)))

print("shots with a text card            : %d" % sum(1 for _n, b in blocks if 'card("s' in b))
print("cards covered by a figure in front: %d   (target 0)" % len(bad))
for n, w, a in bad:
    print("   shot %-4d %-12s covers %4.1f%% of the glyph band" % (n, w, a))
print("shots with a word stamp           : %d" % sum(1 for _n, b in blocks if "pStampOf(" in b))
print("stamps covered by a figure in front: %d   (target 0)" % len(stamp_bad))
for n, word, w_, a in stamp_bad:
    print("   shot %-4d stamp %-10s %-12s covers %4.1f%% of the plate" % (n, word, w_, a))
ok = not bad and not stamp_bad
print("CARD CLEAR: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
