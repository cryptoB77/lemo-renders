#!/usr/bin/env python3
"""Generate web/story.js (233 shots) from plan.json + anchors.py + cards.py + staging.py.

REWRITE 2026-12-20 (v2). v1 aimed every camera at a fixed SET ANCHOR (throne, desk, slate) while
placing actors on fixed ROLE MARKS, with nothing connecting the two. Measured result: in 76 of 142
peopled shots every actor fell outside the frustum, and 25 more placed nobody because the plan says
"the corpse" without the word Formosus. Only 66 of 233 shots had a visible person.

v2 is SUBJECT-DRIVEN:
  1. work out the shot's subject (its people, else its named prop or card)
  2. stand the subject on a stage centre inside the set
  3. choose azimuth and distance so the subject is framed BY CONSTRUCTION
  4. place actors from the camera's own right-vector, so screen direction is exact
     (Stephen camera-left, the corpse and the deacon camera-right, through the trial)
Cameras are still emitted as literal K(...) calls so camcheck.py, rulecheck.py and
visibility_check.py all verify the real file rather than trusting runtime code.
"""
import json, math, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anchors import A, SHELL, STATION, CAM, LX, PX, RX, GZ, TZ, CX, BX
from cards import CARDS, INSERT_SHOTS, STAMP_WORD, PORTRAIT_SHOTS, BIG_CARDS, SLATE
from staging import (TRAVEL, TRAVEL_DIR, TRAVEL_EYE_L, CONVERT, KEEP_PURE, PROP_FN_OVERRIDE,
                     prop_for)

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(HERE, "plan.json")))
CAST = json.load(open(os.path.join(HERE, "web", "cast.json")))
def head_y(w):
    # the CENTRE of the head, not the top of it. 1.62 put the look point above the skull, so a
    # close-up tilted up and dropped the body out of frame (shots 71, 80, 173).
    return 1.42 * CAST.get(w, {}).get("scale", 1.0)
LIGHT = {"night-blue": "night", "lamp": "lamp", "day": "day", "golden": "golden"}
ASPECT = 16 / 9

# ---------------------------------------------------------------- who is in the shot
# The plan names people three ways: by name ("Stephen"), by role ("the deacon"), and by object
# ("the corpse"). v1 only caught the first.
ALIAS = [
    ("formosus", r"\bformosus|\bcorpse\b|\bthe body\b|the dead man|his body|\bbundle\b"),
    ("stephen", r"\bstephen\b"),
    ("deacon", r"\bdeacon\b"),
    ("guard", r"\bguard|builders|soldiers"),
    ("cardinal", r"cardinal|bishop|councillor|priest|council|clerk"),
    ("arnulf", r"arnulf"),
    ("spoletoDuke", r"spoleto duke|the duke"),
    ("spoletoKid", r"young son|the boy|child emperor"),
    ("sergius", r"sergius"),
    ("theodore", r"theodore"),
    ("john", r"john the ninth"),
    ("monk", r"\bmonk|pilgrim|citizens|\bcrowd\b|scholar"),
    ("fisherman", r"fisherman"),
    ("kingBulgaria", r"bulgarian king"),
    ("oldPope", r"old pope|new pope|a different pope"),
    ("boniface", r"boniface"),
    ("philip", r"philip|king of france"),
    ("lawyer", r"lawyer"),
]
CORPSE_WORDS = re.compile(r"\bcorpse\b|\bthe body\b|the dead man|his body|\bbundle\b", re.I)

# The action column names a person with a pronoun or an unnamed role, so no ALIAS pattern fires and
# the generator placed nobody. The reviewer listed these as "the plan names a person and the still
# contains none". Resolved from the narration around each shot.
WHO_FORCE = {
     39: ["formosus"],    # "his grin freezes" - Formosus, carried over from shot 38
    146: ["sergius"],     # "a crowned figure ... settles onto the throne" (the restoration, golden)
    112: ["monk", "fisherman", "deacon"],   # "the Roman crowd gasps"
    177: ["monk"],        # "a stickman scholar scratches his head"
    193: ["spoletoDuke", "stephen"],   # the plan puts the angry duke IN FRONT of Stephen
}
# "portrait of X" is a chalk drawing, not the person: strip those mentions before matching.
PORTRAIT_RE = re.compile(r"chalk drawing of [^;]*"
                         r"|(chalk )?portraits? of [a-z ]+?(and [a-z]+)?\b"
                         r"|\b[a-z]+'s (chalk )?portrait"
                         r"|\b(the )?[a-z]+ portraits?\b", re.I)

def who_in(r):
    if r["n"] in TRIAL_CORPSE:
        return list(dict.fromkeys(_who_raw(r) + ["formosus"]))
    if r["n"] in CONVERT:
        return list(CONVERT[r["n"]])          # cast-density conversion, Bassem 2026-12-23
    if r["n"] in WHO_FORCE:
        return list(WHO_FORCE[r["n"]])
    t = r["act"].lower()
    if r["n"] in PORTRAIT_SHOTS:
        t = PORTRAIT_RE.sub(" ", t)
    hits = [(m.start(), k) for k, p in ALIAS for m in [re.search(p, t)] if m]
    return [k for _, k in sorted(hits)]          # order of first mention in the action column

def _who_raw(r):
    t = r["act"].lower()
    if r["n"] in PORTRAIT_SHOTS:
        t = PORTRAIT_RE.sub(" ", t)
    hits = [(m.start(), k) for k, p in ALIAS for m in [re.search(p, t)] if m]
    return [k for _, k in sorted(hits)]

# The corpse stays on the throne for the WHOLE trial, not only in the shots that name it: the
# throne was empty in 74, 87, 91 and 94, one shot after 73 lowered the body onto it.
TRIAL_CORPSE = {74, 87, 91, 94}
# how far toward the lens the walk line sits, clear of the standing cast's mark
WALK_LEAD = 1.15
# the carried body: a quarter turn is flat on the bearers' hands; the grave shots lay it lower and
# the river shots tip it as it swings. 228's plan says "the body is gone", so it is NOT in that one.
CORPSE_BODY = {4}        # corpse shots framed to show the WHOLE seated body, not the face
CORPSE_LIE = {110: 1.72, 130: 1.52, 134: 1.56, 228: 0.0}
CORPSE_Y = {110: 1.02, 130: 0.34, 133: 0.52, 134: 0.30, 228: 0.0}
# "an open empty tomb ... the body is gone" - the corpse must not be in frame (reviewer item 12)
CORPSE_ABSENT = {228}

def corpse_shot(r):
    """Formosus as the corpse: seated, dazed, never gory (CONTINUITY section 6)."""
    if r["n"] in TRIAL_CORPSE:
        return True
    return bool(CORPSE_WORDS.search(r["act"])) and "formosus" in who_in(r)

def corpse_absent(r):
    """the plan says the body is GONE: it must not be in frame."""
    return r["n"] in CORPSE_ABSENT

# ---------------------------------------------------------------- stage centres
TRIAL = re.compile(r"throne|corpse|benches|charge|deacon|prosecut|verdict|guilty|bishops", re.I)
STAGE = {
    # THE STUDY CENTRE WAS INSIDE THE DESK. web/sets.js puts the desk at x PX+-1.7, z -0.95..0.95
    # with its top at 0.86, and this stood the cast at z 0.40 - inside that box. That is why the
    # round-3 reviewer found the desk slicing actors at the chest in fourteen study shots and shot
    # 182 rendering a monk as two disconnected pieces with the desk through his collar. The cast
    # now stands BEHIND the desk, where the desk front hides nothing above the knee.
    "L": (LX + 0.0, -1.6), "P": (PX + 0.2, -1.95), "R": (RX + 0.0, 1.2),
    "G": (0.0, GZ + 4.2), "T": (0.0, TZ + 5.0), "C": (CX + 0.2, -0.2), "B": (BX + 0.0, -0.6),
}
THRONE = (A["L.throne"][0], A["L.throne"][2])

def stage_for(r, close=False):
    s = r["set"]
    if s == "B" and r["n"] in CONVERT:
        # a figure CHALKING AT THE SLATE stands at the board, not 3 m out in the room. Standing it
        # on the generic board-room mark put the slate 6.1 m from the lens, and shot 220's two
        # lines fell to 7.6% of frame height.
        return (BX + 0.0, -2.45)
    if s == "L" and corpse_shot(r) and close:
        return THRONE            # the corpse IS the subject: look at the throne itself
    if s == "L" and (corpse_shot(r) or TRIAL.search(r["act"])):
        # in FRONT of the dais: the dais block runs z -8.6..-5.2 and stands 0.78 m proud, so a
        # figure placed on it is buried to the chest (shot 7's deacon was a floating head).
        return (THRONE[0], -4.6)
    return STAGE[s]

def ctype(cam, n=None):
    head = cam.split(":")[0].lower()
    t = None
    for k in CAM:
        if k in head:
            t = k; break
    if t is None:
        if "wide" in head: t = "wide establishing"
        elif "cu" in head or "close" in head: t = "insert close-up"
        else: t = "two-shot"
    # A converted shot must HOLD a figure at the 25% floor as well as its board or prop. An insert
    # close-up sits 1.5 m from its object and drops its people by design, so the camera column of a
    # converted shot opens out (Bassem unlocked the Camera and Cast cells for these shots only).
    if n in CONVERT and t == "insert close-up":
        t = "two-shot"
    return t

def clamp_inside(s, x, y, z, m=1.6):
    if s not in SHELL:
        return x, y, z
    ox, oz, hx, hz, hy = SHELL[s]
    return (max(ox - hx + m, min(ox + hx - m, x)),
            max(0.85, min(hy - 0.9, y)),
            max(oz - hz + m, min(oz + hz - m, z)))

def cam_basis(px, pz, cxp, czp):
    """forward and screen-right on the ground plane; three.js: right = (-f.z, 0, f.x)."""
    fx, fz = cxp - px, czp - pz
    n = math.hypot(fx, fz) or 1.0
    fx, fz = fx / n, fz / n
    return (fx, fz), (-fz, fx)

# ROUND 3 (Bassem, web chat): shots that READ SPARSE on sheets6 - a lone figure at 35-42 per
# cent of frame height in a big empty room. A SIZE_BIAS does nothing for these: their distance
# is already pinned at d_cap, which is derived from the 35 per cent floor, so the bias is
# absorbed. Raising the shot's own figure TARGET lowers d_cap and actually pulls the lens in.
# The 1.75 m figure constant was MEASURED this round on 11 clean samples (median 1.754 m) and
# found CORRECT, so this is a framing decision, not a gate correction.
FIG_TARGET = {17: 0.47, 19: 0.47, 26: 0.47, 78: 0.47, 81: 0.44, 83: 0.47, 85: 0.50, 88: 0.47, 89: 0.47, 99: 0.47, 102: 0.40, 112: 0.47, 131: 0.47, 138: 0.41, 139: 0.47, 141: 0.47, 142: 0.47, 147: 0.47, 152: 0.47, 159: 0.47, 161: 0.47, 165: 0.47, 198: 0.47, 201: 0.47, 203: 0.47, 213: 0.47}

SIZE_BIAS = {
          45: -0.22, 47: -0.30, 91: -0.25, 93: -0.25,
             129: -0.30, 132: -0.28, 134: +0.40, 164: -0.32, 166: -0.22,
             # the twist run must TIGHTEN, 221 -> 224. The reviewer measured 42% / nothing / 36% / 54%,
             # because 222 had no subject and sat widest. Monotonic now.
             # the ending block: head centre is near 1.60 on a seated body and the gold cap tops out
             # around 2.0, so the lens needs about 2.0-2.3 m to leave headroom above it and let
             # the robe fill the lower frame instead of a void
             # ROUND 3 (Bassem, web chat): 223, 224, 226 and 227 were the SAME giant corpse face four
           # times in nine seconds (124%, 135%, 126%, 145% of frame height). The run is re-laddered
           # so no two neighbours share a framing, and it still tightens into the twist:
           #   223 medium on the throne -> 224 over-the-shoulder -> 226 tight -> 227 tightest MCU.
           221: -0.10, 222: -0.22, 223: +0.12, 224: +1.15, 226: +0.78, 227: -0.09,
             # the trial corpse closes were pixel-identical (4 == 224 == 226, 84 == 96, 223 == 227)
             4: +0.40, 84: +0.22, 96: -0.26,
             # pairs the stage audit still found within 20 shots of each other, same set and same
             # camera type, so a viewer would connect them
             35: +0.26, 55: +0.30, 97: +0.28, 197: -0.22, 193: +0.24,
             # wides whose figure still measured under the 25% floor
             2: -0.22, 56: -0.52, 229: +0.34,
             # shots whose measured figure still sat under the 35% floor: the corpse is on the
             # dais 3 m behind the stage centre, so the whole frame has to come in
             83: -0.16, 85: -0.20, 93: -0.42, 94: -0.34, 134: +0.26, 184: -0.19}

# In a small room (the study is 11 x 9 m) the distance clamps swallow a size bias, so pairs that
# still framed the same staging a dozen seconds apart are separated by swinging the lens instead.
AZ_BIAS = {35: +24.0, 55: +28.0, 97: +26.0, 193: -22.0,
           # converted shots that collapsed onto a neighbour's two-shot geometry once their camera
           # column opened out from an insert close-up (stage audit, within 12 shots)
           32: +41.0, 57: +25.0, 78: -26.0, 90: +29.0, 114: +20.0, 119: -24.0, 85: +23.0, 97: +40.0,
           154: +28.0, 158: +31.0, 164: -40.0, 87: +26.0,
           # moved-set shots that landed on a neighbour's geometry (stage audit, within 12)
           20: +34.0, 60: +44.0, 66: -34.0, 67: +24.0, 85: +28.0, 215: -32.0, 201: -26.0, 233: +26.0,
           # round 3: the study cast moved out of the desk box, which swung 190 onto 193's geometry
           190: +30.0,
           # 224 is the over-the-shoulder of the ending ladder: it must not share 223's angle
           224: +34.0,
           # 226 must not be another frontal centred head like 227: swing it off the axis
           226: +21.0,
           # round 3: 122 became a real cell shot and landed on 121's geometry
           122: +32.0}

# CONTINUITY section 2: "a standing figure reads 28-38% of frame height, clearing the 25% floor".
# The reviewer measured 10-22% in nine wides, because "wide establishing" sat at a fixed 11 m.
# A figure of 1.75 m * scale reads FIG_FLOOR of the frame when d = fig / (2 * FIG_FLOOR * tan(vfov)).
# Bassem 2026-12-23 night: a lone tiny figure in a big hall reads as empty. 35% everywhere except
# the wides whose own plan names a scale reference - those exist to show the size of the room.
FIG_FLOOR = 0.35
SCALE_WIDES = {2, 24, 30, 41, 70, 75, 116, 120, 123, 135, 171, 182, 211, 225}
FIG_FLOOR_WIDE = 0.262   # a hair over the gate's 0.25 so rounding never lands under it
# shot -> card centre height, where the general clamp cannot clear the frame top
CARD_Y = {101: 1.72}
# shot -> metres to pull the prop back toward the lens, so it reads as a foreground element
# Beside the words ON THE BOARD, not under them: the slate is 5.4 m wide but only 1.8 m tall, so
# stacking the pig under the text drove the caption to 5.8% of frame, under the locked 8% floor.
PROP_UNDER = set()
# shot -> world x for its card, and shot -> screen-right offset from the stage centre for its prop.
# Shot 232's slate must carry "A PIG ON TRIAL" AND a pig big enough to read at TV size. The default
# "prop sits beside the words" solver measures from the stage centre and assumes the card is centred
# there, so with a bigger pig it gave up and dropped it below the board. Placing both by hand is the
# honest fix for a single shot.
CARD_X = {232: -601.95}   # keeps the card's left edge on the slate (board starts at -603.70)
# world x for the prop, when it must share a board with a card. An offset from the stage
# centre is ambiguous here (the B stage centre is not the slate centre), so this is explicit.
PROP_X = {232: -599.09}
# shot -> (character, screen-right offset in metres). Overrides the kmax guard; clamped to the frame.
ACTOR_K = {231: ("monk", 2.40)}   # clear of the words, and fully inside the frame
SMALL_CARDS = set()
FOREGROUND_PROP = {229: 1.05,
                   # "through the bars": the bars belong between the lens and Stephen, like 229
                   122: 1.15}
MIN_FIG_DIST = {"C": 4.5}          # CONTINUITY section 2; every other set is 6.0 m

def card_at(r):
    """(x, y, z, w_cap, K) of this shot's text card, or None. K is how many cap-heights wide the box
    must be for the longest line to read; see fx_js. Inserts draw their own card over the frame."""
    c = CARDS.get(r["n"])
    if not c or r["n"] in INSERT_SHOTS:
        return None
    lines, place = c
    K = max(1.076 * max(len(l) for l in lines), 4.236 * len(lines), 6.614)
    if place == "float":
        # a FLOATING card: the word hangs in the real scene above the action, not on a wall slate.
        # Bassem 2026-12-23: a slate with a small figure beside it still reads as a board.
        fx0, fz0 = stage_for(r)
        return (fx0, 2.35, fz0, 4.4, K)
    if place == "slate":
        # SLIDE ALONG THE BOARD. Every slate card used to sit on the board's midpoint, so all 39
        # board inserts framed the identical patch of slate and read as one repeated picture.
        # The slate is 7.4 m wide, the card inset 5.4 m, so there is room to shift either way.
        off = (((r["n"] * 2654435761) % 2147483647) % 5 - 2) * 0.62
        return (SLATE[0] + off, SLATE[1], SLATE[2], SLATE[3] - abs(off) * 0.5, K)
    return (place[0], place[1], place[2], 6.0, K)

def shot_geometry(r, i):
    s = r["set"]
    ct = ctype(r["cam"], r["n"])
    c = dict(CAM[ct])
    c["d"] *= (1.0 + SIZE_BIAS.get(r["n"], 0.0))
    # per-shot distance jitter, applied before every clamp so the clamps still win. The twist run is
    # exempt: its four shots must tighten in a fixed ladder, and 1-2% of noise broke the order.
    if r["n"] not in (221, 222, 223, 224):
        c["d"] *= 1.0 + (((r["n"] * 40503 + 17) % 9973) % 23 - 11) * 0.0135
    people = who_in(r)
    close = ct in ("insert close-up", "reaction cu", "mcu")
    # who the shot is actually ABOUT, decided before the stage is chosen
    if ct == "insert close-up":
        subj = people[0] if (people and re.search(r"'s |hand|sleeve|face|lap|arm\b|cap\b|robe", r["act"], re.I)) else None
    else:
        subj = people[0] if people else None
    corpse_is_subject = (subj == "formosus" and corpse_shot(r) and s == "L")
    cx0, cz0 = stage_for(r, close and corpse_is_subject)
    # A shot that carries TEXT is about the text. v2 aimed at the generic stage centre and dropped
    # the card metres behind the look point, so the words came out tiny or hidden behind the prop
    # (shots 59, 127, 143, 154, 217, 219, 221, 231, 233). If nobody is in the shot, frame the card.
    if ct == "insert close-up":
        n_people = 1 if re.search(r"'s |hand|sleeve|face|lap|arm\b|cap\b|robe", r["act"], re.I) else 0
    else:
        n_people = min(1 if ct in ("reaction cu", "mcu") else 3, len(people))

    cd = card_at(r)
    card_y = None
    if cd is not None:
        card_y = cd[1]
        # Frame the card when no actor will ACTUALLY be placed. Testing who_in() instead of the
        # placed count left shot 222 in between: an insert close-up drops its named people, so the
        # shot had no actors and no card framing either, and the words clipped off the frame top.
        if n_people == 0:
            cx0, cz0 = cd[0], cd[2]
    if close:
        width = 0.75                       # a head, or the object: let the lens get properly close
    else:
        width = 1.0 + 1.35 * max(0, n_people - 1)
        if corpse_shot(r) and s == "L":
            width = max(width, 3.4)        # throne plus whoever stands beside it

    # Azimuth jitter. v2 used (i * 37) % 11, and 37 * 33 is a multiple of 11, so shots 33 apart got
    # the IDENTICAL angle: that is why 17/18/19 and 50/51/52 rendered as the same three pictures.
    # A per-shot hash has no such period.
    jit = (r["n"] * 2654435761) % 2147483647
    jit2 = (r["n"] * 40503 + 17) % 9973
    base_az, _ = STATION[s]
    az = base_az + ((jit % 17) - 8) * 5.1
    if "over-the-shoulder" in ct: az += 15.0
    if "tracking" in ct:          az -= 11.0
    if s == "L" and (corpse_shot(r) or TRIAL.search(r["act"])):
        # still from the nave side so screen direction holds, but across a 52 degree arc and with a
        # per-shot sideways offset, so successive trial shots are not the same picture twice
        az = ((jit % 25) - 12) * 2.2
    if s == "B":
        az = ((jit % 17) - 8) * 2.6        # near-square to the slate, but never twice the same
    # Eye jitter. Azimuth alone was not enough: every shot of a type looked at the same stage point
    # from the same fixed distance, so 162 pairs of cameras sat within 0.45 m of each other with an
    # identical look point. The reviewer measured whole runs rendering as one picture.
    eye_jit = ((jit2 // 23) % 19 - 9) * 0.028
    az += AZ_BIAS.get(r["n"], 0.0)

    vfov = math.radians(c["fov"] / 2)
    hfov = math.atan(math.tan(vfov) * ASPECT)
    d_fit = (width * 0.62) / max(0.2, math.tan(hfov))
    d = max(c["d"], d_fit)

    # 25% FIGURE FLOOR. Pull the lens in until a standing figure clears it, but never closer than
    # CONTINUITY's minimum stand-off, and never so close that the people no longer fit across.
    if (not close) and n_people > 0:
        fig = 1.75 * max(CAST.get(w, {}).get("scale", 1.0) for w in people[:max(1, n_people)])
        floor_frac = FIG_TARGET.get(r["n"], FIG_FLOOR_WIDE if r["n"] in SCALE_WIDES else FIG_FLOOR)
        # the cap is measured to the STAGE CENTRE, but an actor stands up to 2.3 m off the axis
        # and the lens sits a metre above him, so the true lens-to-actor distance is longer.
        # 0.86 is the measured margin that brings the worst case up to its floor.
        d_cap = 0.86 * fig / (2 * floor_frac * math.tan(vfov))
        d_cap_keep = d_cap
        # CONTINUITY section 2's 6 m stand-off is written for WIDES. Holding a board shot or a
        # two-shot out at 6 m as well pushed shot 220's card under the 8% floor for no gain.
        d_floor = MIN_FIG_DIST.get(s, 6.0 if ("wide" in ct or "high-angle" in ct) else 3.8)
        d = max(d_floor, d_fit, min(d, d_cap))
    if ct == "high-angle 35 deg ms":
        # CONTINUITY section 2: 35 deg maximum, and at 4-6 m of height figures go 8 m out or more.
        # The reviewer read 104 and 169 as steeper than the cap, so the pitch comes down to 24 deg.
        # The stand-off cannot come in, so the LENS gets longer to clear the 35% figure floor.
        d = max(d, 8.2)
        if (not close) and n_people > 0 and d > d_cap_keep:
            c["fov"] = max(26.0, c["fov"] * d_cap_keep / d)
            vfov = math.radians(c["fov"] / 2)
            hfov = math.atan(math.tan(vfov) * ASPECT)
    if close and subj:
        # HAT CLEARANCE. A shako or a top hat stands about 0.55 m above the head centre, so an MCU
        # at 2.2 m cropped the Bulgarian king's hat at the frame top (shot 20, Bassem 2026-12-23).
        hat = CAST.get(subj, {}).get("outfit", {}).get("hat")
        if hat in ("tophat", "shako"):
            d = max(d, 0.84 / max(0.05, math.tan(vfov)))
    if cd is not None and n_people == 0:
        # LEGIBLE TEXT DISTANCE. The slate inset is 5.4 m wide and fixed, so past a certain distance
        # no type on it can clear the 8% floor however the box is sized: shot 211 was a wide
        # establishing at 11 m and its two lines measured under 7% of frame height.
        d_text = cd[3] / max(0.05, 0.18 * math.tan(vfov) * cd[4])
        # ...and a MINIMUM stand-off. An insert close-up sat 1.17 m off a 7.4 m slate, so shot 233 -
        # the last frame of the film - came out as one word on a flat blue field with no board, no
        # chalk tray and no room. The board needs about 4.8 m before its frame, tray and mug read;
        # cards in the smaller sets need less.
        d_min = 4.80 if s == "B" else 2.45
        # The prop has to FIT BESIDE the words. The card scales with distance but the prop does not,
        # so there is a distance below which a 0.95 m stamp cannot clear the card and lands on the
        # text: shot 217's CLOSED stamp sat over "THE" in "THE CASE". Solve
        #   vis_w/2 >= card_half + pw + 0.34   with card_half = 0.045 * K * vis_h, vis_w = 1.778 vis_h.
        _, _, _, _, pw_, _ = prop_for(r)
        k = 0.889 - 0.045 * cd[4]
        d_prop = ((pw_ + 0.34) / k) / (2 * math.tan(vfov)) if k > 0.04 else d_min
        # legibility always wins: the prop may crowd the words, but the words may never shrink
        # under the 8% floor to make room for it.
        d = max(d_min, min(max(d, d_min, d_prop), d_text))
    elif cd is not None:
        # A CONVERTED card shot has a figure in it, so the camera is framing the figure, not the
        # card - but the words still have to be legible. Hold the legible distance as a ceiling,
        # floored at the figure's own minimum stand-off.
        d_text = cd[3] / max(0.05, 0.18 * math.tan(vfov) * cd[4])
        floor = MIN_FIG_DIST.get(s, 6.0 if ("wide" in ct or "high-angle" in ct) else 3.8)
        d = max(floor if n_people else 2.45, min(d, d_text))

    rad = math.radians(az)
    px_ = cx0 + math.sin(rad) * d
    pz_ = cz0 + math.cos(rad) * d
    eye = {"insert close-up": 1.25, "reaction cu": 1.55, "mcu": 1.55}.get(ct, 1.95)
    if c["ped"]:
        eye = 0.75
    if ct == "high-angle 35 deg ms":
        # The pitch was already inside CONTINUITY's 35 deg cap at 24 deg, so the reviewer's reading
        # of "over 35 deg" at 109, 134 and 228 was measuring something else: the lens is narrowed to
        # as little as 26 deg fov to hold the figure floor, and a 24 deg pitch under a 13 deg half-
        # angle puts the HORIZON above the top of frame, so the picture is nothing but ground. Keep
        # the pitch under the half-angle and the horizon stays in shot.
        pitch = min(24.0, max(11.0, c["fov"] / 2 - 2.5))
        eye = d * math.tan(math.radians(pitch)) + 1.1
    if s == "P" and not close:
        # the papal study desk top is at 0.95 m and sits between lens and actor, so a 1.95 m eye
        # cut the body at the chest and several shots read as a head on a table
        eye = max(eye, 2.18)
    if s == "L" and r["n"] in TRAVEL and not close:
        eye = TRAVEL_EYE_L            # look OVER the bench rows so the walker's legs read
    eye = max(0.70, eye + eye_jit)
    # The Lateran bench rows run across z = 3.0. A lens that lands in that band either shoots
    # through a bench or presses against one (shots 2, 75, 91, 139, 141). Step it clear.
    # THE LATERAN NAVE IS NOT OPEN FLOOR. Read off web/sets.js: five bench rows a side at z = 1.2,
    # 2.9, 4.6, 6.3 and 8.0, each 6 m wide centred on x = +-4.3 (so they occupy |x| 1.3 to 7.3 and
    # z 0.94 to 8.32, backs 1.42 m high), plus candle-stands 2.5 m tall at x = +-2.6. Only the
    # central aisle, |x| < 1.3, is clear. A lens at x 2.25 - which a 22 degree azimuth at 6 m gives -
    # sits inside a bench block: shot 37 came out as 85% purple bench with both actors behind it.
    if s == "L" and 0.6 < pz_ < 8.7 and abs(px_ - LX) > 1.2:
        # Pin into the aisle, but NOT all onto the same line: a flat +-1.2 m collapsed every wide
        # azimuth into two columns, and the stage audit then found 78, 81 and 90 framing the same
        # picture within 12 shots of each other.
        px_ = LX + math.copysign(0.55 + (jit % 7) * 0.095, px_ - LX)
        d = math.hypot(px_ - cx0, pz_ - cz0) or d
    # ...and the throne's own back panel stands 3.5 m high at z = -8.2, so a lens that creeps past
    # the seat is inside it. Shot 4 rendered as an empty blue field for exactly this reason.
    if s == "L" and pz_ < -6.9:
        pz_ = -6.9
        d = math.hypot(px_ - cx0, pz_ - cz0) or d
    # The aisle, bench and throne guards above move the lens and so RE-OPEN the distance. Pull it
    # back in along the view axis so the figure still clears its floor; the guards keep their x.
    if (not close) and n_people > 0 and 'd_cap_keep' in dir():
        dd = math.hypot(px_ - cx0, pz_ - cz0)
        if dd > d_cap_keep > 0.5:
            k3 = d_cap_keep / dd
            px_ = cx0 + (px_ - cx0) * k3
            pz_ = cz0 + (pz_ - cz0) * k3
            d = d_cap_keep
    px_, py_, pz_ = clamp_inside(s, px_, eye, pz_)

    look_y = 1.15
    if cd is not None and n_people == 0:
        look_y = card_y                        # the text IS the subject: put it on the look axis
    elif subj is None:
        look_y = 1.5 if s == "B" else (1.35 if s == "P" else 1.0)
    elif corpse_is_subject:
        # The plan's corpse inserts are about the HAND, the sleeve, the throne arm - not the face.
        # Aiming at the head (1.52) both missed the named object and pushed the seated body out of
        # the frustum (shots 4, 224). The lap and throne arm sit at about 1.12 m.
        if close:
            # THE SEATED CORPSE'S HEAD sits near 1.62 in world terms, not 2.27: sitting drops it a
            # long way. Looking at 1.70 leaves headroom above the gold cap instead of cropping it.
            # The plan's lap and throne-arm framings (223, 224, 226) CANNOT be achieved: the dais
            # front is 0.78 m proud and hides the lap from every angle low enough to see it, so
            # these use the nearest plan-true framing, the body on the throne.
            # Raised by the 0.52 m the corpse moved when he was lifted OUT of the throne seat box
            # and sat on top of it (see the dead() note). Head now near 2.14, feet on the seat at
            # 1.30, so a face close-up looks at 2.05 and anything wider looks at 1.75 - mid-body,
            # which is what shows "the whole seated body" the owner asked for instead of a head.
            look_y = 2.05
            if r["n"] in CORPSE_BODY:
                # r2b section 6: the owner asked to SEE the whole seated body on the throne in one
                # of the first two shots and to keep the other tight. Shot 1 stays the tight MCU
                # (his earlier word: "a tight MCU is right for the film's first frame"), so shot 4
                # is the one that opens out. Feet on the seat at 1.30, head top near 2.25, so the
                # aim drops to mid-body and the move ends far enough back to hold the whole figure.
                look_y = 1.72
        else:
            look_y = 1.75
    elif close:
        look_y = head_y(subj)                  # the deacon is a kid build: his head is lower
    else:
        look_y = 1.15

    if close:
        # a lap insert must look DOWN over the dais front, which is 0.78 m proud and otherwise
        # fills the lower frame; every other close-up stays level with its subject
        py_ = look_y + 0.06
        px_, py_, pz_ = clamp_inside(s, px_, py_, pz_)
    k = c["push"] / max(1.0, d)
    ex = px_ + (cx0 - px_) * k
    ez = pz_ + (cz0 - pz_) * k
    ey = py_ + (0.05 if c["push"] > 0 else -0.05)
    ex, ey, ez = clamp_inside(s, ex, ey, ez)
    ly1 = look_y + (0.3 if c["ped"] else 0.0)
    fov0 = c["fov"]; fov1 = fov0 - (1.5 if c["push"] > 0 else -1.5)
    _, right = cam_basis(px_, pz_, cx0, cz0)
    return ((px_, py_, pz_), (cx0, look_y, cz0), fov0,
            (ex, ey, ez), (cx0, ly1, cz0), fov1, (cx0, cz0), right, d, c["fov"])

def pick_expr(r, w):
    t = (r["act"] + " " + r["nar"]).lower()
    if w == "formosus" and CORPSE_WORDS.search(r["act"]): return "dazed"
    for pat, e in [(r"shout|points|angry|fume|stern|glare|frown|cold|strict", "stern"),
                   (r"grin|beam|smirk|smug|proud", "grin"),
                   (r"nervous|trembl|swallow|sweat|shake|scared|cower|hovers", "nervous"),
                   (r"shock|gasp|horrified|freeze|clutch", "shock"),
                   (r"laugh|comic", "laugh"),
                   (r"sad|drops|worried|clench|slump", "pained"),
                   (r"smile|warm|forgave|pat|bows", "smile")]:
        if re.search(pat, t): return e
    return "neutral"

def actors_js(r, i, centre, right, d, fov, ct):
    s, n = r["set"], r["n"]
    cx0, cz0 = centre
    rx, rz = right
    out, placed, walk_line, placed_at = [], set(), None, []
    if n in TRAVEL:
        w, _x0, _z0, _x1, _z1, expr = TRAVEL[n]
        # the walk crosses in FRONT of the lens. Direction comes from CONTINUITY section 4, not from
        # a hard-coded left-to-right: the exile and the fall travel right -> left.
        dirn = TRAVEL_DIR.get(n, 1)
        # THE WALK LINE IS NOT THE STANDING LINE. The walk was emitted symmetric about the stage
        # centre and the first unslotted standing actor was placed AT that centre, so the walker
        # passed through them with a gap of exactly 0.00 m at the mid-frame - the frame the contact
        # sheet shows. That is what rendered two characters as one split-colour body in shots 2, 18,
        # 45, 50, 51, 66 and 120. The plan says the walk crosses in FRONT of the lens, so the path
        # moves toward the camera and the standing cast keeps its validated mark.
        fwx, fwz = rz, -rx                      # cam_basis: right = (-fz, fx) => forward = (rz, -rx)
        # Lead the walk only when there is standing cast on the centre line to clear. A lone walker
        # has nothing to pass through, and pulling it 1.15 m nearer the lens made it big enough to
        # cover its own title card (shot 13, which the round-3 reviewer named the best boundary in
        # the film). Do not move a shot that is already right.
        others = [w for w in who_in(r) if w != TRAVEL[n][0]]
        lead = WALK_LEAD if others else 0.0
        wx0, wz0 = cx0 - fwx * lead, cz0 - fwz * lead
        walk_line = (wx0, wz0, dirn)
        sx, sz = wx0 - rx * 1.9 * dirn, wz0 - rz * 1.9 * dirn
        exx, ezz = wx0 + rx * 1.9 * dirn, wz0 + rz * 1.9 * dirn
        dist = math.hypot(exx - sx, ezz - sz)
        out.append('walker(f, "%s", %.2f + (%.2f - %.2f) * u(f, %d, %d), %.2f + (%.2f - %.2f) * u(f, %d, %d), %.2f * u(f, %d, %d), { expr: "%s" })'
                   % (w, sx, exx, sx, r["a"], r["b"] + 1, sz, ezz, sz, r["a"], r["b"] + 1,
                      dist, r["a"], r["b"] + 1, expr))
        placed.add(w)
        placed_at.append((w, (sx + exx) / 2.0, (sz + ezz) / 2.0))
    people = [w for w in who_in(r) if w not in placed]
    # An INSERT CLOSE-UP is about the object the plan names, not the person holding it. Carrying a
    # figure into a 1.5 m lens gave a giant cropped body with the prop floating beside it (shot 80).
    if ct == "insert close-up":
        # keep the character when the plan's insert is about THEIR hand, sleeve, face or possession
        people = people[:1] if re.search(r"'s |hand|sleeve|face|lap|arm\b|cap\b|robe", r["act"], re.I) else []
    elif ct in ("reaction cu", "mcu"):
        # A close-up has one subject - but if the THRONE is in the frame during the trial, the body
        # on it is not optional. Shot 7 held the deacon's reaction with the throne filling the left
        # 45% of frame and nothing on it, inside the 3-8 block where the corpse must be seated.
        keep = people[:1]
        if corpse_shot(r) and s == "L" and "formosus" in people and "formosus" not in keep:
            keep = keep + ["formosus"]
        people = keep
    else:
        people = people[:3]
    # the widest a figure may sit off the axis and still be comfortably inside the frame
    hhalf = math.atan(math.tan(math.radians(fov / 2)) * ASPECT)
    kmax = max(0.0, d * math.tan(hhalf * 0.55))
    slot = {"stephen": -1.35, "deacon": +1.35, "lawyer": -1.35}   # screen-left / -right in the trial
    # THE CAMERA AXIS IS RESERVED when the shot has a corpse on the throne or a text card: v2 gave
    # the first unslotted actor k = 0.0, which stood a guard dead in front of the throne (shots 5, 6,
    # 72, 73, 225 - in 6 the corpse was not visible at all) and a head over the words (81 read
    # "LEGAL" instead of "ILLEGAL", 173 read "LTY").
    axis_busy = (corpse_shot(r) and s == "L") or (CARDS.get(n) and n not in INSERT_SHOTS)
    # Clear of the axis, but still BESIDE the throne: 1.75 m read as a guard standing on his own at
    # the far side of the dais rather than propping the body the plan says he is propping.
    used_k = []
    if axis_busy:
        free = [1.25, -1.25, 2.30, -2.30]
    elif n in CONVERT:
        # a converted shot is a figure DOING the prop's action: stand just off the axis so the prop,
        # which fx_js offsets the other way, sits at hand distance instead of inside the body
        free = [-0.58, 1.55, -1.85, 2.60]
    else:
        free = [0.0, 1.4, -1.4, 2.6]
    fi = 0
    for w in people:
        if w == "formosus" and corpse_absent(r):
            continue
        if w == "formosus" and corpse_shot(r):
            if s == "L":
                placed_at.append(("formosus", THRONE[0], THRONE[1]))
                # dead() instead of P(): grey-green skin, eyes shut (expr "neutral" + blink 1, so
                # eyeKind() returns the closed "dash" - the old "dazed" spiral could never close and
                # read as cartoon-dizzy, i.e. alive), and no breathing bob. All additive.
                # ...and sit him ON the seat, not inside it. The throne's seat block fills
                # y 0.78-1.30 at this x,z, and the figure's feet were at 0.78 - so the whole lower
                # body was buried in the seat and only the head and chest cleared it. That is the
                # "head and a torso behind the throne box" the owner saw. Feet on the seat surface,
                # nudged forward off the back rest, and the seated body reads whole.
                # ...and a slump. world.js already honours `roll` on a person record (it is what
                # tips the carried body horizontal), so a small tilt costs no engine change and
                # stops him sitting to attention like a living man.
                out.append('dead(f, "formosus", %.2f, %.2f, {}, { y: 1.30, roll: 0.13 })'
                           % (THRONE[0], THRONE[1] + 0.30))
            else:
                # CONTINUITY section 6: the corpse is drawn in sit/fall mode, NEVER standing.
                # Round 3: "sit" at y 0.42 was NOT standing, but it read as a man sitting upright on
                # an invisible chair in the open air - so the reviewer's conclusion (nothing is being
                # carried, dragged, lowered or lifted anywhere in 72-134) was right even though its
                # stated reason was wrong. A body being carried is HORIZONTAL. world.js already
                # honours `roll` on a person record (line 146), so this needs no engine change:
                # roll the compact seated body a quarter turn and lift it to the bearers' hands.
                lie = CORPSE_LIE.get(r["n"], 1.45)
                hy = CORPSE_Y.get(r["n"], 0.86)
                if walk_line:
                    # a body being carried rides the BEARER'S line, a pace ahead of him, so the two
                    # read as one action instead of two figures standing in the same spot. 1.45 m
                    # ahead also clears the angular-overlap test in stage_audit.
                    wx0, wz0, dn = walk_line
                    bx = wx0 + rx * 1.45 * dn
                    bz = wz0 + rz * 1.45 * dn
                else:
                    bx, bz = cx0 + rx * 1.05, cz0 + rz * 1.05
                placed_at.append(("formosus", bx, bz))
                out.append('dead(f, "formosus", %.2f, %.2f, {}, '
                           '{ y: %.2f, roll: %.2f })'
                           % (bx, bz, hy, lie))
            continue
        if ct in ("insert close-up", "reaction cu", "mcu") and not axis_busy:
            k = 0.0                              # a close-up centres its subject
        elif w in slot and s == "L":
            k = slot[w]
        else:
            k = free[fi % len(free)]; fi += 1
        k = math.copysign(min(abs(k), kmax), k) if k else 0.0
        # ROUND 3: a 5.4 m card leaves only a narrow clear band, and the kmax guard (0.55 of the
        # half-angle) cannot reach it, so shot 231's monk stood ON the words and the card read
        # "ANOTHER TR". An explicit offset may use the whole frame, checked against the frame edge
        # rather than the guard.
        if r["n"] in ACTOR_K and w == ACTOR_K[r["n"]][0]:
            kk2 = ACTOR_K[r["n"]][1]
            edge = d * math.tan(hhalf) - 0.42
            k = math.copysign(min(abs(kk2), edge), kk2)
        # NEVER let two actors land on the same spot: shots 2, 45, 51 and 66 rendered two (at 45
        # three) characters inside one another as a single split-colour body.
        for kk in used_k:
            if abs(k - kk) < 0.95:
                k = kk + math.copysign(0.95, k - kk if k != kk else 1.0)
        used_k.append(k)
        placed_at.append((w, cx0 + rx * k, cz0 + rz * k))
        out.append('P(f, "%s", %.2f, %.2f, { expr: "%s" })'
                   % (w, cx0 + rx * k, cz0 + rz * k, pick_expr(r, w)))
    return "[" + ", ".join(out) + "]", bool(out), placed_at


def _basis(cam, look):
    """forward / screen-right / screen-up unit vectors for a lens at `cam` aimed at `look`."""
    fx_, fy_, fz_ = look[0] - cam[0], look[1] - cam[1], look[2] - cam[2]
    n = math.sqrt(fx_ * fx_ + fy_ * fy_ + fz_ * fz_) or 1.0
    fx_, fy_, fz_ = fx_ / n, fy_ / n, fz_ / n
    rx_, rz_ = -fz_, fx_
    rn = math.hypot(rx_, rz_) or 1.0
    rx_, rz_ = rx_ / rn, rz_ / rn
    ux_, uy_, uz_ = -(rz_ * fy_), (rz_ * fx_ - rx_ * fz_), (rx_ * fy_)
    un = math.sqrt(ux_ * ux_ + uy_ * uy_ + uz_ * uz_) or 1.0
    return (fx_, fy_, fz_), (rx_, 0.0, rz_), (ux_ / un, uy_ / un, uz_ / un)


def shrink_to_fit(cams, x, y, z, w, h, margin=0.90):
    """Scale a plate down until it fits inside the title-safe box at EVERY camera of the move.

    fit_billboard can only MOVE a plate. On a SNAP_IN the lens ends 3.6x closer than it started, so
    a card sized for the opening frame is far too big for the closing one and no position saves it:
    shot 10's "A TRIAL / A DEAD JUDGE" rendered as "TRIAL / EAD JUDGE", cut by the left edge. That
    is the same defect class round 3 fixed for the static cameras, re-opened by the moving ones.
    """
    k = 1.0
    for (cam, look, fov) in cams:
        F, _R, _U = _basis(cam, look)
        dep = (x - cam[0]) * F[0] + (y - cam[1]) * F[1] + (z - cam[2]) * F[2]
        if dep <= 0.1:
            continue
        visH = 2 * dep * math.tan(math.radians(fov / 2))
        visW = visH * ASPECT
        if w > margin * visW:
            k = min(k, margin * visW / w)
        if h > margin * visH:
            k = min(k, margin * visH / h)
    return max(0.28, k)


def fit_billboard(cams, x, y, z, w, h, margin=0.90):
    """Keep a camera-facing plate wholly inside a title-safe box at EVERY camera in `cams`.

    Cards and stamps are billboards (world.js copies the camera quaternion), so their screen size is
    just size/visible-extent and their screen CENTRE is the projection of (x, y, z). Round 3: shot 58
    lost the top of "BONIFACE VI" to the frame edge and shot 233 - the LAST frame of the film - showed
    "HA" because the stamp sat nearer the lens than the card at the same world x, so perspective
    pushed it off the right edge.

    v2: `cams` is a LIST of (cam, look, fov), one per camera keyframe. v1 had one camera per shot, so
    one was enough. A v2 move travels, so a plate fitted at the first keyframe can leave the frame by
    the last; each pass corrects against whichever keyframe is worst.
    """
    for _ in range(48):
        worst = None
        for (cam, look, fov) in cams:
            F, R, U = _basis(cam, look)
            vx, vy, vz = x - cam[0], y - cam[1], z - cam[2]
            depth = vx * F[0] + vy * F[1] + vz * F[2]
            if depth <= 0.1:
                continue
            visH = 2 * depth * math.tan(math.radians(fov / 2))
            visW = visH * ASPECT
            su = (vx * R[0] + vz * R[2]) / (visW / 2)
            sv = (vx * U[0] + vy * U[1] + vz * U[2]) / (visH / 2)
            hw, hh_ = w / visW, h / visH
            du = dv = 0.0
            if su + hw > margin:  du = margin - (su + hw)
            if su - hw < -margin: du = -margin - (su - hw)
            if sv + hh_ > margin: dv = margin - (sv + hh_)
            if sv - hh_ < -margin: dv = -margin - (sv - hh_)
            mag = abs(du) + abs(dv)
            if mag > 1e-4 and (worst is None or mag > worst[0]):
                worst = (mag, du, dv, R, U, visW, visH)
        if worst is None:
            return x, y, z
        _, du, dv, R, U, visW, visH = worst
        mu, mv = du * visW / 2, dv * visH / 2
        x += R[0] * mu + U[0] * mv
        y += U[1] * mv
        z += R[2] * mu + U[2] * mv
    return x, y, z


def clear_of_actors(cams, x, y, z, w, h, actors, margin=0.90, inset=0.12):
    """Move a text card off the figures, measured ON SCREEN, at EVERY camera in `cams`.

    Round 3: giving cards a facing angle (so they stop rendering edge-on, shot 154) moved every
    floating card, and some landed on a head. Shot 101's "EVERY PRIEST" lost the stem of its T where
    a cardinal's cap met it, and shot 173's "THE DEAD MAN" lay straight across Stephen's face.
    stage_audit's occlusion test works on a 3-D cone from the lens and passed both, because card and
    actor never intersect in the WORLD - only on the screen. So test the screen.

    v2: with a moving camera the figure crosses the card mid-shot, so the overlap is the WORST over
    every keyframe, not the overlap at frame a.
    """
    if not actors:
        return x, y, z
    INSET = inset         # textCard pads its box; a stamp plate has no such padding
    bases = [(cam, look, fov) + _basis(cam, look) for (cam, look, fov) in cams]

    def pr(cam, fov, F, R, U, p):
        v = (p[0] - cam[0], p[1] - cam[1], p[2] - cam[2])
        dep = v[0] * F[0] + v[1] * F[1] + v[2] * F[2]
        if dep <= 0.05:
            return None
        vh = 2 * dep * math.tan(math.radians(fov / 2)); vw = vh * ASPECT
        return ((v[0] * R[0] + v[2] * R[2]) / (vw / 2), (v[0] * U[0] + v[1] * U[1] + v[2] * U[2]) / (vh / 2), dep, vh, vw)

    def overlaps(xx, yy, zz):
        worst = 0.0
        for (cam, look, fov, F, R, U) in bases:
            c = pr(cam, fov, F, R, U, (xx, yy, zz))
            if not c:
                continue
            cu, cv, _dep, vh, vw = c
            hw, hh_ = (w * (1 - INSET)) / vw, (h * (1 - INSET)) / vh
            for nm, ax, az in actors:
                sc = CAST.get(nm, {}).get("scale", 1.0)
                hd = pr(cam, fov, F, R, U, (ax, 1.75 * sc, az)); ft = pr(cam, fov, F, R, U, (ax, 0.0, az))
                if not (hd and ft):
                    continue
                aw = (0.62 * sc) / hd[4]
                ox = min(cu + hw, hd[0] + aw) - max(cu - hw, hd[0] - aw)
                oy = min(cv + hh_, max(hd[1], ft[1])) - max(cv - hh_, min(hd[1], ft[1]))
                if ox > 0 and oy > 0:
                    worst = max(worst, (ox * oy) / max(1e-6, 4 * hw * hh_))
        return worst

    if overlaps(x, y, z) <= 0.01:
        return x, y, z
    _F, R, _U = _basis(cams[0][0], cams[0][1])
    best = (overlaps(x, y, z), x, y, z)
    # try lifting the card above the heads first, then dropping it, then sliding it sideways
    # search up, down and sideways, and the diagonals: a card lifted clear of one head can still
    # graze a second, and a pure sideways move can run it into the frame edge.
    DY = [k * 0.07 for k in range(1, 40)] + [-k * 0.07 for k in range(1, 22)]
    DS = [0.0] + [k * 0.11 for k in range(1, 32)] + [-k * 0.11 for k in range(1, 32)]
    for ds in DS:
        for dy in [0.0] + DY:
            nx, ny, nz = fit_billboard(cams, x + R[0] * ds, y + dy, z + R[2] * ds, w, h, margin)
            o = overlaps(nx, ny, nz)
            if o < best[0]:
                best = (o, nx, ny, nz)
            if o <= 0.002:
                return nx, ny, nz
    return best[1], best[2], best[3]

def fx_js(r, centre, d, fov, has_people, cam, right, look_y=1.15, look=None, actors=None, cams=None, named=None):
    cx0, cz0 = centre
    rx, rz = right
    bits = []
    card_half = 0.0
    card_y = card_h = None
    card_x = card_z = None
    c = CARDS.get(r["n"])
    if c and r["n"] not in INSERT_SHOTS:
        lines, place = c
        if place in ("slate", "float"):
            cdp = card_at(r)
            x, y, z, w_cap = cdp[0], cdp[1], cdp[2], cdp[3]
            if place == "float":
                x, z = cx0, cz0          # it floats with the action, wherever the scene is staged
            elif has_people:
                # the board-slide only makes sense when the lens is aimed at the card. With an actor
                # in the shot the lens is on the actor, so a slid card fell off the frame edge:
                # shot 13's "THREE FACTS" read "HREE FACTS".
                x, w_cap = cx0, SLATE[3]
        else:
            y, w_cap = place[1], 6.0
            # Put the card at the SUBJECT'S DEPTH. A fixed world point left shot 147's name 10.6 m
            # from a lens framing a subject at 6 m, so the words shrank behind the actor and a
            # candle-stand ate the regnal number.
            x, z = (cx0 - rx * 1.05, cz0 - rz * 1.05) if has_people else (cx0, cz0)
        if has_people:
            # keep the words ABOVE the heads: a 1.8 m figure standing on the axis covered them
            y = max(y, 2.35)
        if r["n"] in TRAVEL:
            # a walker crosses the whole centre line, so there is no clear side to put the card on:
            # it goes higher instead. The walk now rides 1.15 m nearer the lens, which makes the
            # figure big enough to cover a card at 2.35 (shot 13's "THREE FACTS").
            y = max(y, 2.95)
        # SIZE FROM THE FRAME, NOT FROM THE STAGE. textCard shrinks the type to fit its box, so the
        # box has to earn its share of the frame or the cap height drops under the 8% floor (the
        # reviewer measured 3.1-4.2% on shots 105, 173, 219, 221, 231).
        dc = math.sqrt((cam[0] - x) ** 2 + (cam[1] - y) ** 2 + (cam[2] - z) ** 2) or d
        vis_h = 2 * dc * math.tan(math.radians(fov / 2))
        vis_w = vis_h * ASPECT
        # Size the BOX from the TEXT, not from a fixed share of the frame. textCard shrinks the type
        # until the LONGEST LINE fits the box width, so a long line in a box picked for its height
        # still came out tiny (shot 219's five dates measured 3.5% of frame height).
        # cap height C, DejaVu Bold: font size = C / 0.72, mean advance = 0.62 * font size.
        # card() always paints on a 1024x512 canvas, so h = w / 2 keeps the glyphs undistorted.
        # 232 shares its board with a chalk drawing, so its words give up some height to make room
        C = vis_h * (0.16 if r["n"] in BIG_CARDS else 0.058 if r["n"] in SMALL_CARDS else 0.090)
        m = max(len(l) for l in lines)
        need = C * max(1.076 * m, 4.236 * len(lines), 6.614)
        w = min(w_cap, vis_w * 0.86, need)
        h = w / 2.0
        # KEEP THE CARD INSIDE THE FRAME. Lifting it to 2.35 to clear the heads pushed its top out
        # of a 2.3 m-tall frame, so shots 101 and 105 lost their first line off the top edge.
        # KEEP THE CARD INSIDE THE FRAME. Lifting it to 2.35 to clear the heads pushed its top out
        # of a 2.3 m-tall frame, so shots 101 and 105 lost their first line off the top edge.
        v_half = dc * math.tan(math.radians(fov / 2))
        if h > 2 * v_half - 0.16:
            k2 = (2 * v_half - 0.16) / h
            w, h = w * k2, h * k2
        y = min(y, look_y + v_half - h / 2 - 0.08)
        y = max(y, look_y - v_half + h / 2 + 0.08)
        y = CARD_Y.get(r["n"], y)
        x = CARD_X.get(r["n"], x)
        # The clamp above treats look_y as the vertical centre of the frame. It is not: the lens is
        # pitched (shot 58 sits at 2.03 looking at 1.15), so the true centre at the card's depth is
        # well below look_y and "BONIFACE VI" went off the TOP edge while this said it was inside.
        # fit_billboard projects properly and clamps both axes.
        _cams = cams or [(cam, (cx0, look_y, cz0), fov)]
        for _ in range(4):                 # shrink and refit: the shrink changes the fitted depth
            k3 = shrink_to_fit(_cams, x, y, z, w, h, 0.90)
            if k3 >= 0.999:
                break
            w, h = w * k3, h * k3
            x, y, z = fit_billboard(_cams, x, y, z, w, h, 0.90)
        x, y, z = fit_billboard(_cams, x, y, z, w, h, 0.90)
        x, y, z = clear_of_actors(cams or [(cam, look or (cx0, look_y, cz0), fov)], x, y, z, w, h, actors, 0.90)
        card_half = w / 2.0
        card_y, card_h = y, h
        card_x, card_z = x, z
        cap_pc = 100.0 * C * (w / need) / vis_h
        if cap_pc < 8.0:
            sys.stderr.write("CARD TOO SMALL shot %d %.1f%% of frame: shorten the lines\n"
                             % (r["n"], cap_pc))
        js = ", ".join('"%s"' % l for l in lines)
        # A SLATE card is painted on the wall, so it keeps the wall's facing. Every other card hangs
        # in the scene and must TURN TO THE LENS, or an oblique camera renders it edge-on (154).
        yaw = 0.0
        if place != "slate":
            yaw = math.atan2(cam[0] - x, cam[2] - z)
        bits.append('card("s%d", [%s], %.2f, %.2f, %.2f, %.2f, %.2f, %.4f)'
                    % (r["n"], js, x, y, z, w, h, yaw))
    key, fn, cw, ch, pw, ph = prop_for(r)
    # THE PROP MOVES OFF THE TEXT. v2 put both at the same point, so the red stamp block sat on the
    # words: shot 59 read "Y 16", 143 read "O TRIAL / R DEATH", 154 read "ANCELLED".
    py_ = 1.15 if has_people else (1.5 if r["set"] == "B" else 1.0)
    off = 0.0
    if r["n"] in CONVERT and not card_half:
        # the figure stands at -0.58 along screen-right, so put the prop the other way at hand
        # height: the shot reads as the character working the thing, not standing inside it
        off, py_ = 0.62, 1.18
    if card_half:
        vh = 2 * d * math.tan(math.radians(fov / 2))
        room = vh * ASPECT / 2.0 - pw / 2.0 - 0.14      # how far off-axis the prop may sit
        want = card_half + pw / 2.0 + 0.20
        # A CHALK DRAWING belongs on the board, under its own words - not shouldered off to the
        # frame edge beside them. Shot 232's pig landed half off the slate and over a wall lamp.
        if r["n"] in PROP_UNDER:
            want = room + 99.0
        if want <= room:
            off = want                                   # beside the words
            py_ = card_y if card_y is not None else py_
        else:
            # no room beside a card this wide: drop the prop UNDER it instead of half off-frame,
            # which is where shot 233's stamp ended up
            cy = card_y if card_y is not None else 1.5
            below = cy - (card_h / 2.0 + ph / 2.0 + 0.12)
            floor_ = (look_y - vh / 2.0) + ph / 2.0 + 0.10
            if below >= floor_:
                off, py_ = 0.0, below           # under the words, still inside the frame
            else:
                # no room beside and none below: push it to the frame edge rather than let it land
                # on the text, which is what covered "NOT A PRIEST" on shot 105
                off = max(0.0, room)
                py_ = max(floor_, cy - card_h / 2.0 - ph / 2.0 - 0.02)

    px_ = cx0 + rx * off
    pz_ = cz0 + rz * off
    if r["n"] in PROP_X:
        # sit ON the board beside the words: explicit x, the card's own depth and height
        px_ = PROP_X[r["n"]]
        if card_y is not None:
            py_ = card_y
        if card_z is not None:
            # NOT coplanar with the card and the slate behind it. Sitting the pig exactly on the
            # board plane (z -3.70) made the renderer drop fragments through z-fighting: the body
            # arc and tail survived, the head, snout and ears vanished. Stand it just proud.
            fx2, fz2 = card_x - cam[0], card_z - cam[2]
            n2 = math.hypot(fx2, fz2) or 1.0
            px_ -= (fx2 / n2) * 0.12
            pz_ = card_z - (fz2 / n2) * 0.12
    if r["n"] in PROP_UNDER and card_x is not None:
        # sit ON THE BOARD, directly under its own words - not on the stage centre line, and not
        # hanging off the bottom rail onto the wall, which is where the pig landed first.
        px_, pz_ = card_x, card_z
        slate_bot = SLATE[1] - SLATE[4] / 2.0
        under = (card_y - card_h / 2.0) - ph / 2.0 - 0.06
        py_ = max(slate_bot + ph / 2.0 + 0.06, under)
    if r["n"] in FOREGROUND_PROP:
        # this prop belongs BETWEEN the lens and the figure, not on the figure's own mark. The cell
        # bars of shot 229 were drawn at the stage centre, so they landed on Stephen instead of in
        # front of him.
        fx_, fz_ = cx0 - cam[0], cz0 - cam[2]
        nrm = math.hypot(fx_, fz_) or 1.0
        px_ -= (fx_ / nrm) * FOREGROUND_PROP[r["n"]]
        pz_ -= (fz_ / nrm) * FOREGROUND_PROP[r["n"]]
    fn = PROP_FN_OVERRIDE.get(r["n"], fn)
    word = STAMP_WORD.get(r["n"])
    if word and fn == "pStamp":
        fn = 'pStampOf("%s")' % word          # the stamp carries its word, not a blank red block
    if r["n"] in STAMP_WORD:
        # the word on a stamp is the beat; it may not hang off the frame (shot 233 read "HA")
        # 0.86 kept the stamp inside the FRAME but outside a 10/90 title-safe box - the round-3
        # reviewer measured shot 233's HANGED panel reaching 93.8% of frame width. 0.78 puts the
        # whole plate, not just its centre, inside title-safe.
        px_, py_, pz_ = fit_billboard(cams or [(cam, (cx0, look_y, cz0), fov)], px_, py_, pz_, pw, ph, 0.78)
        # ... and clear of anyone STANDING IN FRONT OF IT. Shot 233 is the last image of the film and
        # its HANGED stamp sat 0.55 m from the clerk, who is nearer the lens, so 31% of the plate was
        # behind his body and the word read "ANGED". The title-safe clamp says nothing about that.
        # ...and only a REAL stamp gets moved off the figures. Shots 22, 80, 190 and 210 are in
        # STAMP_WORD but resolve to a book or chalk; they keep the title-safe clamp above and
        # nothing else, so this change touches no shot that does not carry a stamp.
        if fn.startswith("pStampOf"):
            px_, py_, pz_ = clear_of_actors(cams or [(cam, look or (cx0, look_y, cz0), fov)],
                                            px_, py_, pz_, pw * 0.80, ph * 0.36, actors, 0.78, 0.0)
    # r2e: shot 24 already carries a big foreground law book through FG_PROP, and this generic prop
    # put a SECOND book at the focus point with nothing under it - prop_rest's only floating prop
    # inside the pilot minute, and a duplicate of the beat besides.
    # (skip only this prop - an early `return ""` here aborted the whole of fx_js and took shot 24's
    #  foreground law book and its actors with it.)
    if not (r["n"] in FG_PROP and fn == "pBook"):
        bits.append('anim("%s%d", %d, %d, %s, u(f, %d, %d), %.2f, %.2f, %.2f, %.2f, %.2f, %d)'
                    % (key, r["n"], cw, ch, fn, r["a"], r["b"] + 1, px_, py_, pz_, pw, ph, r["b"] + 1 - r["a"]))
    plate = (card_x, card_y, card_z, card_half * 2.0, card_h) if card_half and card_x is not None else None
    fg = fg_js(r, cams, named if named is not None else actors, plate) if cams else ""
    amb = ambience_js(r) if r["n"] in EXTRA_SHOTS else ""
    prop = fg_prop_js(r, cams, named if named is not None else actors, plate) if cams else ""
    return ",\n    fx: (f) => [" + ", ".join(bits) + fg + prop + amb + "]"

# ---------------------------------------------------------------- v2 MOVE LIBRARY (pilot, shots 1-29)
# cadaver/LOOP/CAMERA-BRIEF.md. v1 used ONE move in all 29 pilot shots: a slow push with an identical
# -1.5 deg fov ramp, no azimuth change and no roll anywhere. Measured, not guessed. These give each
# shot a move chosen for its narration line. Lengths and scales are the brief's bands.
#   kind:  snap | reveal | follow | arc | roll_low | push | hold | travel | still | descend
# Fields are per-kind; see emit_move().
MOVES = {
    # MF-13: the plan's own slug for shot 1 is "MCU: face fills frame; END TIGHTER on the gold cap".
    # A PULL_REVEAL does the opposite and ended on a head 6% of frame height in an empty hall - the
    # opening frame of the film, emptier than v1's. A snap keeps the plan's direction AND gives
    # frame 0 a verb, which is what the camera brief wanted the reveal for.
     1: dict(kind="snap", drift=7, driftr=-0.20, dfov=6.4, zoom=2.7),
     2: dict(kind="follow", drift=9, dfov=-3.4),
     3: dict(kind="roll_low", drift=16, dfov=2.2, roll=-9.0, scale=1.12),
    # eased from 3.6x: the hit used to land on the face. It now lands on the whole seated body.
    # ceil 1.06: ends with the SEATED corpse at about half the frame height, so the whole body
    # reads - slumped, arms down, feet on the seat - instead of a face filling the frame.
     4: dict(kind="snap", drift=9, driftr=-0.22, dfov=-2.5, zoom=2.6, ceil=1.06, then="follow"),
     5: dict(kind="follow", drift=2, driftr=-0.25, dfov=2.8),
     6: dict(kind="roll_low", drift=8, dfov=-3.6, roll=11.0, scale=1.14),
    # MF-4: the deacon is a child-scale figure (cast scale 0.82) who ALREADY filled 95% of the frame
    # height in v1. A 3.58x hit cropped the reacting face off the right edge; aimed at him it cropped
    # it off the bottom instead; at 2.55x he still came to 152% of frame height. A reaction shot has
    # to show the whole FACE, so this one keeps the plan's 18-frame stillness and then moves gently.
    # v1's composition here was clean and the reviewer said so - the move is what had to give.
     7: dict(kind="hold", drift=6, driftr=-0.16, dfov=-2.2, hold=18, zoom=1.06, aim=(0.66, 1.18, -4.31)),
     8: dict(kind="arc", dfov=-4.2, deg=44.0, split=True),
    # MF-6: a 3.8x hit ended 1.7 m from a 7.4 m board, so the slate's frame, chalk rail, wall and
    # lamp all left the picture and the title floated on a flat field - the environment deleted, in
    # a pass briefed on richer environments. The plan's own slug is "straight-on, slow push to the
    # slate". A push with a hard fov punch keeps the room and still lands the word.
     9: dict(kind="push", drift=9, dfov=-6.0, scale=1.02),
    10: dict(kind="snap", drift=9, driftr=-0.22, dfov=-3.9, zoom=2.6),   # M2: 3.5x ended on an empty wall, worse than v1
    # r2d: the taller headgear changed where this push starts, and at the old 1.14 it measured 1.49 -
    # outside the push band. 1.34 brings the MEASURED scale back inside (the gate reads the pixels,
    # not the declared number).
    11: dict(kind="push", drift=7, dfov=-5.0, scale=1.34),
    13: dict(kind="follow", drift=2, driftr=-0.25, dfov=3.6),
    14: dict(kind="arc", dfov=2.4, deg=35.0, scale=1.18, split=True),
    15: dict(kind="roll_low", drift=14, dfov=4.4, roll=-13.0, scale=1.10),
    # r2e: shot 16 was a card reading "HE ROSE FAST" over the narrator saying it. It is now the
    # slate itself: a macro on the chalk as the first fact is struck through, with the dust lifting.
    16: dict(kind="push", drift=12, dfov=-5.2, scale=1.30),
    17: dict(kind="reveal", drift=25, dfov=8.6, wide=2.1, tilt=0.14, split=True),
    18: dict(kind="follow", drift=2, driftr=-0.25, dfov=-4.6),
    19: dict(kind="arc", dfov=-5.4, deg=52.0, split=True),
    20: dict(kind="push", drift=18, dfov=-6.2, scale=1.10, split=True),
    21: dict(kind="hold", drift=11, driftr=-0.20, dfov=-3.1, hold=22, zoom=3.6),
    # MF-12: a 4.0x hit cropped the pope's hat at the top-left and blew the book up into a
    # detail-less brown slab. Backed off to a medium hit, aimed a little high for hat room.
    22: dict(kind="snap", drift=11, driftr=-0.22, dfov=-4.8, zoom=2.7, shake=True, split=True, aim=(-300.56, 1.45, 1.36)),
    23: dict(kind="roll_low", drift=9, dfov=-2.9, roll=14.0, scale=1.16),
    24: dict(kind="still", drift=7, driftr=-0.18, dfov=-0.1),
    # r2d, the weakest stretch: 25 and 26 were BOTH arcs, back to back on the same two figures in the
    # same room - the "same slow drift twice" the owner called out. They measure fine (3.08 and 2.96)
    # so the fault was never speed, it was that they are the same shot twice. 25 becomes the reverse
    # of the pair: a SNAP_IN on what the whisperers are looking at, from the other side of the axis.
    # zoom 2.3 measured as a 2.39x scale, which the classifier reads as a PUSH with a 22-frame
    # leg - outside the push band. A snap has to actually be a snap: 2.8 lands it at 2.5+.
    # A SNAP does not fit here: set P is a small study, and wide_start backs the lens out through
    # the shell (camcheck) and drops the subject to 31% against figure_check's 35% floor, whichever
    # ceil it is given. The pair only has to STOP BEING TWO ARCS, so 25 presses in over the shoulder
    # with a roll instead - a different move, inside the push band, and the lens stays in the room.
    25: dict(kind="push", drift=11, dfov=-4.4, scale=1.22, roll=7.0),
    # 26 stays the arc, but LOW and rolled, so the pair reads as reverse-then-sweep instead of twice
    # the same swing.
    26: dict(kind="arc", dfov=-3.3, deg=52.0, scale=1.14, roll=-9.0, split=True),
    # Third round: the second reviewer saw 82 frames of near-identical framing here and could see
    # neither the push nor the roll the plan assigns ("SLOW_PUSH + ROLL_LOW ... split: yes"). The
    # measured roll WAS 6 deg, which is evidently too little to read. Promoted to a roll_low, which
    # also drops the lens, with a stronger roll and a real scale change.
    # ...but NOT a low one. roll_low drops the lens to look_y - 0.55, and in the study that puts the
    # DESK between the lens and both principals: cross_check measured it hiding them to 1.09 m and
    # 1.19 m, well above the 0.62 m knee line. The roll is what the reviewer could not see, not the
    # height, so it is a push carrying a 12 deg roll instead of a 6 deg one.
    # r2e: shot 27 was the second fact card. It is now a low arc behind the clerks as the document
    # is set down - the same beat, acted instead of typed.
    27: dict(kind="arc", drift=6, dfov=3.0, deg=30.0, scale=1.06),
    28: dict(kind="push", drift=20, dfov=2.0, scale=1.26, roll=-12.0, split=True),
    29: dict(kind="follow", drift=2, driftr=-0.25, dfov=-7.0, travel=True, split=True),
}
# the three locked inserts in range keep v1 geometry untouched
MOVE_SKIP = {12}        # r2e: only the surviving locked card in this minute keeps v1 geometry

# ---------------------------------------------------------------------------------------------
# NAMED ROWS (r2d). The plan for shot 8 says "every cardinal on the benches points at the corpse at
# once on 'guilty'", and the owner asked for a row of at least six, their arms rippling one after
# another. The crowd system places people by station and cannot express a line that ACTS, so this
# puts an explicit row in. `wave` is the engine's own raised-arm option (bodyFront opts), driven off
# the shot's own progress so the point ripples down the line instead of six arms snapping together.
# x, z, scale, seed per figure; the ripple lag is the index.
ROWS = {
    8: dict(id="cardinal", bench=[(-3.55, -5.45, 0.95), (-2.15, -5.15, 0.99), (-0.72, -4.98, 0.93),
                                  (0.72, -4.98, 0.97), (2.15, -5.15, 0.92), (3.55, -5.45, 0.96)],
            lead=0.52, speed=4.6),
}


def row_js(r):
    """A row of figures that raise a pointing arm one after another."""
    m = ROWS.get(r["n"])
    if not m:
        return ""
    a, b = r["a"], r["b"] + 1
    bits = []
    for i, bench in enumerate(m["bench"]):
        x, z, sc = bench[0], bench[1], bench[2]
        who = bench[3] if len(bench) > 3 else m["id"]
        w = ("Math.max(0, Math.min(1, u(f, %d, %d) * %.2f - %.2f))" % (a, b, m["speed"], m["lead"] * i))
        if m.get("wave", True):
            bits.append('X(f, "%s", %.2f, %.2f, { expr: "stern", wave: %s }, { seed: %d, scale: %.2f })'
                        % (who, x, z, w, 150 + i * 3, sc))
        else:
            bits.append('X(f, "%s", %.2f, %.2f, { expr: "stern" }, { seed: %d, scale: %.2f })'
                        % (who, x, z, 150 + i * 3, sc))
    return ", ".join(bits)

# ===================================================================================================
# CROWD EXTRAS  (v2, step B)
# ---------------------------------------------------------------------------------------------
# Bassem, after watching the v1 picture: "the scenes are very empty". Measured: shot 8's line is
# "every cardinal points" and the shot contained ONE cardinal; shot 17 is a PULL_REVEAL of a 30 m
# square containing three people. The sets themselves are dressed - the benches, stalls, well and
# hills are all built - but almost nobody is standing in them.
#
# An extra is ANOTHER INSTANCE OF AN EXISTING CAST ENTRY, never a new character: cast.json is locked
# and no new named role is added. Each station names which entry it reuses and overrides `seed` (so
# no two extras breathe or blink together) and `scale` (so no two are the same height).
#
# Extras are emitted as X(), not P(). Every gate finds the shot's NAMED cast with `P(f, "`, and
# figure_check takes the LARGEST figure in the list as the subject size - so emitting extras as P()
# would let one extra near the lens satisfy the 35% floor on a shot whose real subject is tiny.
#
# They are STANDING only. The sit pose is drawn in canvas space (toon.js: torsoBot = sole - 0.2*HH)
# and I cannot verify a seated figure's height against a bench without looking at a render, so no
# extra is seated until step D has stills. Standing uses the same code path as every existing actor.
# The pilot is frames 0-1799: shots 1-29. Extras are confined to it, exactly like MOVES. The first
# run let them into all 233 shots and card_clear immediately failed shot 173 (frame 11k) - a shot
# nobody has reviewed in v2 and that is not in this pilot's scope.
EXTRA_SHOTS = set(range(1, 30))
EXTRA_GAP = 0.95        # m, minimum from any named actor (cross_check's own walker rule is 0.75)
EXTRA_CAM_GAP = 1.70    # m, minimum from every camera keyframe, so no extra ends up on the lens
EXTRA_MAX = 12          # per shot
# The independent reviewer found ONE fault in 22 of the 29 shots: a crowd figure sliced by the frame
# edge - and in nine of them an extra stood in front of, or dwarfed, the character the shot is about.
# The cause was this rule. It accepted any station whose CENTRE was within 1.04 NDC, so a body
# straddling the edge, or a head poking up over the bottom edge with its chest below frame (shot 28
# read as a severed head on the desk), both passed. The rule is now: a crowd extra is either wholly
# in the picture or not in it at all.
EXTRA_EDGE = 0.90       # NDC: the whole BODY BOX, not the centre, must sit inside this
EXTRA_TOP = 0.94        # NDC: the head may not be cut by the top edge
EXTRA_CHEST = -0.94     # NDC: the chest may not fall below the bottom edge (no severed heads)
HAT_TOP = 2.02          # m: the top of a HAT, not of a head. The second review found the top-edge
                        # test passing shot 22 and still cutting the hats flat in shots 6 and 21 -
                        # the hats are tall and are what gets clipped, so they set the headroom.
EXTRA_OVERSIZE = 1.60   # an extra this much taller on screen than the subject is competing with it
                        # instead of dressing the scene. The limit used to apply only in the centre
                        # third, which let the third reviewer find seven shots (3, 5, 13, 18, 21,
                        # 23, 24) where a big anonymous extra at the EDGE owned the frame while the
                        # character the shot is about sat small behind it - "a fault v1 did not
                        # have, because v1 had no extras". The limit now applies anywhere in frame.
                        # 1.25 was too tight: it also removed the legitimate near-lens figures that
                        # build the depth layer, and the foreground measure fell from 18/26 to
                        # 15/26. The complaint was a guard at FOUR times the subject, so the bar is
                        # set where a figure stops framing the shot and starts competing with it.

# (x, z, cast entry reused, seed, height scale). Positions are read off web/sets.js geometry:
# L benches sit at z = 1.2 + r*1.7 with their backs at z+0.32, so z = row + 0.9 stands an extra in
# the ~1.1 m gap behind a bench back; the dais flanks clear the braziers at x +-3.0, z -6.0; the R
# ring clears the well at (-304.2, 0.5) and the gate archway at z = -11.6; P and B are small rooms,
# so they take one or two figures at the frame edge only.
# (x, z, cast entry reused, seed, height scale). Positions are read off web/sets.js geometry AND
# off the shots' own lenses, printed before they were chosen: every L camera sits at z -5.9 to +2.9
# looking at the throne (-z), so the bench AISLES are behind the lens - the first version of this
# table put 12 extras there and 97 of 120 station-shot pairs came back "behind-lens". The crowd
# belongs in the NAVE, between the principals and the benches, which is the same 60% of bare floor
# the round-1 candle-stand fix was about.
#   L: clears the runner (x +-1.6), the candle-stands (x +-2.6 at z -3.4/-0.6/2.2/5.0, r 0.26), the
#      braziers (x +-3.0, z -6.0, r 0.46), the dais (x +-3.4, z -8.6..-5.2) and the bench blocks
#      (x 1.3..7.3 either side, from z 0.94 back).
#   R: every R camera sits at z +1.8..+7.6 looking at z +1.2, so stations run z +2.9 down to -7.0;
#      they stay inside the facade ring (side rows fill x < -308 and x > -292, the -z row fills
#      z -14..-8) and clear the well at (-304.2, 0.5), r 1.45.
#   P and B are small rooms whose camera stands inside them, so they take four figures each at the
#      frame edge, all clear of the desk, shelf, chest, table, crate, stool and leaning plank.
# A station may carry a 6th value: the height of the surface it stands on. Shots 1 and 4 are MCUs
# aimed at the throne, so every nave station is literally BEHIND the lens and no crowd can exist in
# them - the hall emptied and refilled across the first two cuts (second review, 3b). The only
# figures that can be in those frames are ones flanking the throne itself, which means standing on
# the dais (top y 0.78), not sunk into it.
# r2d: EIGHT distinct costumed types in the crowd, not four. With the costume pass live, each id now
# carries its own silhouette and palette, so a bench of extras no longer reads as one brown-and-purple
# row - which is what was costing the film its detectable scene changes between neighbouring shots.
EXTRA_STATIONS = {
    "L": [(-1.95, -2.60, "monk", 31, 0.91), (1.95, -2.60, "cardinal", 32, 0.99),
          (-3.60, -3.60, "guard", 33, 0.93), (3.60, -3.60, "fisherman", 34, 0.97),
          (-3.60, -1.40, "deacon", 35, 1.00), (3.60, -1.40, "boniface", 36, 1.12),
          (-1.90, 0.10, "spoletoKid", 37, 0.96), (1.90, 0.10, "spoletoDuke", 38, 0.89),
          (-3.60, 0.40, "monk", 39, 0.95), (3.60, 0.40, "cardinal", 40, 1.01),
          (-4.80, -5.40, "guard", 41, 1.17), (4.80, -5.40, "fisherman", 42, 1.13),
          (-5.90, -2.20, "deacon", 43, 0.88), (5.90, -2.20, "boniface", 44, 1.02),
          # NEAR layer: in front of the principals, between them and the usual L lens at z +1..+3
          (-2.30, 1.30, "spoletoKid", 65, 1.04), (2.30, 1.30, "spoletoDuke", 66, 0.92),
          (-1.15, 2.40, "monk", 67, 0.90), (1.15, 2.40, "cardinal", 68, 1.18),
          # on the dais, flanking the throne: the only dressing a throne MCU can hold
          (-2.15, -7.15, "guard", 77, 1.16, 0.78), (2.15, -7.15, "guard", 78, 1.12, 0.78),
          (-2.95, -6.30, "guard", 79, 0.97, 0.78), (2.95, -6.30, "fisherman", 80, 0.93, 0.78)],
    "R": [(-295.60, 2.40, "deacon", 45, 0.98), (-305.60, 2.20, "boniface", 46, 1.00),
          (-293.60, -1.20, "spoletoKid", 47, 0.92), (-306.60, -0.40, "spoletoDuke", 48, 0.95),
          (-297.60, -4.20, "monk", 49, 1.14), (-302.60, -4.80, "cardinal", 50, 0.90),
          (-306.20, -3.60, "guard", 51, 1.02), (-293.40, -3.40, "fisherman", 52, 1.16),
          (-300.40, -7.00, "deacon", 53, 0.97), (-295.20, -6.60, "boniface", 54, 0.93),
          (-304.40, -6.80, "spoletoKid", 55, 1.01), (-298.30, 2.90, "spoletoDuke", 56, 0.99),
          # NEAR layer: between the square's action at z +1.2 and the usual R lens at z +3..+7
          (-302.90, 3.60, "monk", 69, 1.03), (-297.30, 3.90, "cardinal", 70, 0.89),
          (-301.10, 5.10, "guard", 71, 1.19), (-298.90, 5.40, "fisherman", 72, 0.94)],
    "P": [(297.20, -2.60, "deacon", 57, 0.96), (303.10, -1.80, "boniface", 58, 0.91),
          (297.30, 0.60, "spoletoKid", 59, 1.13), (303.30, 1.20, "spoletoDuke", 60, 1.00),
          # NEAR layer: between the desk at z -1.95 and the usual P lens at z +2.3..+3.1
          (298.40, 1.35, "monk", 73, 0.90), (302.10, 1.45, "cardinal", 74, 1.04)],
    # The board shots frame the slate tightly, so the wide B stations all fall outside. These two
    # sit near the lens axis and close to the board: in frame at the wide start of shot 9, and
    # cleanly past the lens by the end of the push. That is the "one clerk at the frame edge".
    "B": [(-602.30, -2.10, "guard", 61, 0.98), (-598.00, -2.30, "fisherman", 62, 1.02),
          (-603.60, -1.20, "deacon", 63, 0.96), (-596.90, -1.60, "boniface", 64, 1.15),
          (-603.90, 1.30, "spoletoKid", 75, 0.91), (-596.80, 0.80, "spoletoDuke", 76, 1.03)],
}


def _seg_dist(px_, pz_, ax, az, bx_, bz_):
    """distance from a point to the segment a-b on the ground plane."""
    vx, vz = bx_ - ax, bz_ - az
    L2 = vx * vx + vz * vz
    t = 0.0 if L2 <= 1e-9 else max(0.0, min(1.0, ((px_ - ax) * vx + (pz_ - az) * vz) / L2))
    return math.hypot(px_ - (ax + vx * t), pz_ - (az + vz * t))


def _extra_ok(sx, sz, sc, cams, named, segs, chosen, base=0.0):
    """Is this exact spot a good place for a crowd figure? Measured at EVERY keyframe of the move.

    THE BUG THE SECOND REVIEW FOUND. The first version answered "is the figure wholly inside at SOME
    keyframe?" and simply SKIPPED the keyframes where it straddled an edge. So a figure clean at the
    cut could be sliced in half by the end of the move, and 15 of 29 shots still had one - the
    reviewer spotted the pattern from the frames alone ("clean at f00519, sliced at f00547 and
    f00575 ... which points at the test being done once per shot rather than per frame").

    A figure may be wholly IN frame, or wholly OUT of it. What it may never do is sit astride the
    edge. The one exception is a figure the camera travels PAST: it may cross the edge if, once it
    starts leaving, it only ever gets further out and ends fully outside. That is a figure exiting
    frame, which is ordinary cinema, not a figure parked half-visible.
    """
    if any(math.hypot(sx - ax, sz - az) < EXTRA_GAP for _nm, ax, az in named):
        return False
    if any(_seg_dist(sx, sz, a0, b0, a1, b1) < EXTRA_GAP for a0, b0, a1, b1 in segs):
        return False
    if any(math.hypot(sx - ex, sz - ez) < EXTRA_GAP for ex, ez, *_ in chosen):
        return False
    seen = False
    margins = []          # EXTRA_EDGE - (|su| + half-width); positive = wholly inside
    outside = []          # True when the figure is wholly off frame at that keyframe
    for (cam, look, fov) in cams:
        if math.dist((cam[0], cam[2]), (sx, sz)) < EXTRA_CAM_GAP:
            return False
        F, R, U = _basis(cam, look)
        def pr(yy):
            vv = (sx - cam[0], yy - cam[1], sz - cam[2])
            dd = vv[0] * F[0] + vv[1] * F[1] + vv[2] * F[2]
            if dd <= 0.4:
                return None
            h2 = 2 * dd * math.tan(math.radians(fov / 2)); w2 = h2 * ASPECT
            return ((vv[0] * R[0] + vv[2] * R[2]) / (w2 / 2),
                    (vv[0] * U[0] + vv[1] * U[1] + vv[2] * U[2]) / (h2 / 2), dd, w2)
        mid, hd, ch = pr(base + 0.95), pr(base + HAT_TOP * sc), pr(base + 1.15 * sc)
        if not (mid and hd and ch):
            margins.append(None); outside.append(True)
            continue
        su, _sv, dep, vw = mid
        ew = (0.62 * sc) / vw
        margins.append(EXTRA_EDGE - (abs(su) + ew))
        outside.append(abs(su) - ew >= 1.0)
        if margins[-1] < 0:
            continue                                   # judged below, as a run
        # wholly inside the side edges here: now the top and bottom must hold too
        if hd[1] > EXTRA_TOP or ch[1] < EXTRA_CHEST:
            return False                               # head or hat cut at the top, or only a head
        seen = True
        for _nm, ax, az in named:
            av = (ax - cam[0], 1.60 - cam[1], az - cam[2])
            adep = av[0] * F[0] + av[1] * F[1] + av[2] * F[2]
            if adep <= dep + 0.05:
                continue                               # the extra is BEHIND the actor
            avh = 2 * adep * math.tan(math.radians(fov / 2)); avw = avh * ASPECT
            au = (av[0] * R[0] + av[2] * R[2]) / (avw / 2)
            av2 = (av[0] * U[0] + av[1] * U[1] + av[2] * U[2]) / (avh / 2)
            aw = (0.62 * 1.05) / avw
            if abs(su - au) < (ew + aw) * 1.15 and abs(hd[1] - av2) < 0.55:
                return False                           # it would cover a named head
            # THE CROWD MUST NOT OUT-SIZE THE SUBJECT. New in the second review: "extras placed so
            # close to the lens that they dominate or occlude the character the shot is about" -
            # shot 18's guard stood four times Formosus's apparent size in front of him.
            a_h = (1.75 * 1.05) / avh                  # the named subject's screen height
            e_h = (1.75 * sc) / (2 * dep * math.tan(math.radians(fov / 2)))
            if e_h > a_h * EXTRA_OVERSIZE:
                return False                           # bigger than the subject, anywhere in frame
    if not seen:
        return False
    # a straddle is allowed only as a clean exit: once it starts, it must keep leaving and end out
    first_bad = next((i for i, m in enumerate(margins) if m is not None and m < 0), None)
    if first_bad is not None:
        run = [m for m in margins[first_bad:] if m is not None]
        if any(run[i] > run[i - 1] + 1e-6 for i in range(1, len(run))):
            return False                               # it comes back: it was parked on the edge
        if not outside[-1]:
            return False                               # it never finishes leaving
        if any(m is not None and m < 0 for m in margins[:first_bad]):
            return False
    return True


def extras_js(r, ppl_js, cams, placed_at):
    """Return (js, extra_list) of crowd extras for this shot.

    A station that would be sliced by the frame edge is NUDGED INWARD rather than dropped - the
    reviewer's own prescription, "move every edge-straddler about 30 cm in or 60 cm out". Dropping
    them instead cost shots 3, 8 and 11 their whole crowd, and shot 8's line is "every cardinal
    points". The nudge runs along screen-right at the first keyframe and is then re-validated at
    every keyframe, so a figure moved into frame for the cut cannot slide back out during the move.
    """
    stations = EXTRA_STATIONS.get(r["set"])
    if r["n"] not in EXTRA_SHOTS:
        return "", []
    # A shot with no NAMED cast may still take a crowd figure: shots 9 and 15 are board shots with
    # nobody in them, and the owner asked for a clerk at the frame edge in exactly those.
    if not stations or not cams or r["n"] in INSERT_SHOTS:
        return "", []
    segs = []
    for w in re.finditer(r'walker\(f, "(\w+)", ([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\([^)]*\), '
                         r'([-\d.]+) \+ \(([-\d.]+) - [-\d.]+\) \* u\(', ppl_js):
        segs.append((float(w.group(2)), float(w.group(4)), float(w.group(3)), float(w.group(5))))
    walkers = {w.group(1) for w in re.finditer(r'walker\(f, "(\w+)"', ppl_js)}
    named = [(nm, ax, az) for nm, ax, az in placed_at if nm not in walkers]

    _F0, R0, _U0 = _basis(cams[0][0], cams[0][1])
    NUDGE = [0.0, 0.30, -0.30, 0.60, -0.60, 0.90, -0.90, 1.20, -1.20]
    chosen = []
    for st in stations:
        sx0, sz0, who, seed, sc = st[:5]
        base = st[5] if len(st) > 5 else 0.0
        for d in NUDGE:
            sx, sz = sx0 + R0[0] * d, sz0 + R0[2] * d
            if _extra_ok(sx, sz, sc, cams, named, segs, chosen, base):
                chosen.append((round(sx, 2), round(sz, 2), who, seed, sc, base))
                break
        if len(chosen) >= EXTRA_MAX:
            break
    if not chosen:
        return "", []
    js = ", ".join('X(f, "%s", %.2f, %.2f, { expr: "%s" }, { seed: %d, scale: %.2f%s })'
                   % (who, sx, sz, EXTRA_EXPR.get(r["set"], "neutral"), seed, sc,
                      (", y: %.2f" % base) if base else "")
                   for (sx, sz, who, seed, sc, base) in chosen)
    return js, [(who, sx, sz) for (sx, sz, who, _sd, _sc, _b) in chosen]


# the crowd's expression per set: a trial hall is grim, the street is not
EXTRA_EXPR = {"L": "stern", "B": "neutral", "R": "neutral", "P": "stern"}


# ===================================================================================================
# FOREGROUND BLOCKERS  (v2, step B)
# ---------------------------------------------------------------------------------------------
# The pilot plan gives every shot a foreground object. The piece is placed in WORLD space from the
# shot's own first keyframe, at FG_DIST from the lens and at a fixed screen offset to one side, so
# the camera move parallaxes it across the frame. Sides alternate so two neighbouring shots never
# carry the blocker on the same edge.
#
# Three rules it must obey, all measured at EVERY keyframe of the move:
#   1. it stays out of frame centre  (pBars, round 3: a dark mass across the middle made the shot
#      read as "a figure behind a black slab")
#   2. it never covers a named actor's head
#   3. it never covers the shot's text card or word stamp
# If a side fails, the other side is tried; if both fail the shot gets no blocker rather than a bad one.
# OFF by default, 2026-12-25, on the evidence of out/pilot-sheets/fg-evidence/: the mechanism works
# (shot 24 measured PSNR 22.3 dB against the same frame with the piece stripped, shot 1 31.9 dB) but
# the ARTWORK does not. A billboard drawn as a dark polygon renders with a hard straight edge and a
# crisp corner in frame, so it reads as a black box pasted on the picture rather than an out-of-focus
# object - the same failure pBars' round-3 note records ("the shot read as a figure behind a black
# slab"). The engine's `soft` flag is only a material swap, not a blur, and the engine is locked, so
# softening it properly is not a change I can make here.
#
# The depth layer is NOT lost: the crowd extras put real figures 1.7-3 m from the lens in most shots,
# correctly lit and ink-outlined, and that is what is actually creating the foreground in the stills.
# motion_check measures THAT (a figure nearer the lens than the subject), not this flag.
# Set FG_ON = True to emit the billboards again; the table and placement search are kept intact.
FG_ON = False
FG_DISTS = (1.22, 0.92, 1.60)   # m from the lens, tried in order; all well inside the focus plane,
                                # so the existing lensblur pass defocuses the piece for free
FG_SUS = (0.80, 0.98, 1.16, 1.34)   # screen-x of its centre, tried outward: hard against one edge
FG_INNER = 0.18         # NDC the inner edge must keep clear of frame centre
FG_EXIT = 0.55          # NDC the inner edge must have reached before the piece may leave frame
FG_SV = -0.20           # a little below centre, where a near object naturally sits
FG_W = 0.56             # width as a fraction of the visible extent at that depth
FG_H = 1.05             # height as a fraction - taller than the frame, so it bleeds top and bottom
FG_CLEAR = 0.06         # NDC margin required between the blocker's edge and a head or a glyph band

# shot -> (drawer, side).  The drawer is the pilot plan's foreground column; the side alternates.
FG = {
     1: ("pFgPost", -1),    2: ("pFgRail",  1),    3: ("pFgPost", -1),    4: ("pFgRail",  1),
     5: ("pFgRail", -1),    6: ("pFgPost",  1),    7: ("pFgRail", -1),    8: ("pFgRail",  1),
     9: ("pFgRail", -1),   10: ("pFgRail",  1),   11: ("pFgRail", -1),
    13: ("pFgPost",  1),   14: ("pFgArch", -1),   15: ("pFgPost",  1),
    17: ("pFgPost", -1),   18: ("pFgPost",  1),   19: ("pFgDrape", -1),  20: ("pFgPost",  1),
    21: ("pFgPost", -1),   22: ("pFgRail",  1),   23: ("pFgRail", -1),   24: ("pFgRail",  1),
    25: ("pFgPost", -1),   26: ("pFgRail",  1),   28: ("pFgPost", -1),   29: ("pFgPost",  1),
}


# ---------------------------------------------------------------------------------------------
# SET AMBIENCE (v2). Owner, 2026-12-25: "Set B (shots 9, 12, 15) has no dressing: add the promised
# lamp flicker, chalk dust and one clerk at the frame edge."
# The lamp flicker is in web/sets.js + the frame loop (dyn.bFlames). This is the chalk dust: a small
# drifting plate hung in front of the slate, so the board room has something alive in the air.
# Additive - it is appended to whatever fx the shot already has, and never replaces one.
SET_AMBIENCE = {
    "B": ("chalkdust", "pChalkDust", (-600.40, 1.70, -3.10), (2.60, 2.20)),
}


def ambience_js(r):
    amb = SET_AMBIENCE.get(r["set"])
    if not amb or r["n"] in INSERT_SHOTS:
        return ""
    key, fn, (x, y, z), (w, h) = amb
    return (', anim("%s%d", 384, 384, %s, u(f, %d, %d), %.2f, %.2f, %.2f, %.2f, %.2f, %d)'
            % (key, r["n"], fn, r["a"], r["b"] + 1, x, y, z, w, h, r["b"] + 1 - r["a"]))


# The plan gives shot 24 a "law book, huge in foreground" and it was never built. This is that one
# prop, placed through the same clearance test the abandoned plates used (never across frame centre,
# never over a named head, never over the glyph band), so it cannot eat the subject or the words.
# shot -> (drawer, side, distance, screen-x, width share, height share)
FG_PROP = {24: ("pLawBook", -1, 1.05, (1.04, 1.18, 1.32), 0.78, 0.86)}


def fg_prop_js(r, cams, actors, card):
    spec = FG_PROP.get(r["n"])
    if not spec or r["n"] in INSERT_SHOTS or not cams:
        return ""
    drawer, side, dist, sus, wshare, hshare = spec
    for sd in (side, -side):
      for su0 in sus:
        cam, look, fov = cams[0]
        F, R, U = _basis(cam, look)
        vh = 2 * dist * math.tan(math.radians(fov / 2)); vw = vh * ASPECT
        ox, oy = su0 * sd * vw / 2, -0.30 * vh / 2
        g = (cam[0] + F[0] * dist + R[0] * ox + U[0] * oy,
             cam[1] + F[1] * dist + R[1] * ox + U[1] * oy,
             cam[2] + F[2] * dist + R[2] * ox + U[2] * oy)
        gw, gh = wshare * vw, hshare * vh
        if _fg_ok(cams, g, gw, gh, actors, card):
            return (', anim("lawbook%d", 512, 512, %s, u(f, %d, %d), %.2f, %.2f, %.2f, %.2f, %.2f, %d)'
                    % (r["n"], drawer, r["a"], r["b"] + 1, g[0], g[1], g[2], gw, gh, r["b"] + 1 - r["a"]))
    return ""


def fg_js(r, cams, actors, card):
    """Return the fx entry for this shot's foreground blocker, or ''.

    `actors` is the shot's NAMED cast only, never the crowd extras: a foreground piece is SUPPOSED
    to mask part of the background, and an extra standing at that edge being partly covered is what
    a near layer looks like. What it must never cover is the subject the shot is about.

    `card` is (x, y, z, w, h) of the shot's text plate, or None.

    One placement does not fit every move, so this searches. A PULL_REVEAL drags anything near the
    lens toward frame centre as the camera recedes (shot 1: a piece parked at screen-x 0.80 had
    drifted to 0.34 by the last keyframe), and a SNAP_IN drives the lens straight through a piece at
    1.2 m. So each side is tried at three distances and four offsets, nearest and widest first, and
    the first combination that satisfies all three rules at every keyframe wins.
    """
    spec = FG.get(r["n"])
    if not FG_ON or not spec or r["n"] in INSERT_SHOTS or not cams:
        return ""
    drawer, side0 = spec
    for side in (side0, -side0):
        for dist in FG_DISTS:
            for su0 in FG_SUS:
                cam, look, fov = cams[0]
                F, R, U = _basis(cam, look)
                vh = 2 * dist * math.tan(math.radians(fov / 2))
                vw = vh * ASPECT
                ox, oy = su0 * side * vw / 2, FG_SV * vh / 2
                g = (cam[0] + F[0] * dist + R[0] * ox + U[0] * oy,
                     cam[1] + F[1] * dist + R[1] * ox + U[1] * oy,
                     cam[2] + F[2] * dist + R[2] * ox + U[2] * oy)
                gw, gh = FG_W * vw, FG_H * vh
                if _fg_ok(cams, g, gw, gh, actors, card):
                    return (', anim("fg%d", 512, 512, %s, u(f, %d, %d), %.2f, %.2f, %.2f, %.2f, %.2f, %d)'
                            % (r["n"], drawer, r["a"], r["b"] + 1, g[0], g[1], g[2], gw, gh, r["b"] + 1 - r["a"]))
    return ""


def _fg_ok(cams, g, gw, gh, actors, card):
    """The blocker must clear frame centre, every NAMED head and the glyph band, at every keyframe.

    A piece is allowed to LEAVE: on a push-in the lens travels past it, and world.js frustum-culls
    it once it is outside. That only looks right if it was already at the edge when it went, so a
    keyframe where it has passed the lens is accepted only when the last keyframe that still saw it
    had it well outside (inner edge beyond FG_EXIT). A piece that vanishes from mid-frame pops.
    """
    last_inner = None
    for (cam, look, fov) in cams:
        F, R, U = _basis(cam, look)
        v = (g[0] - cam[0], g[1] - cam[1], g[2] - cam[2])
        dep = v[0] * F[0] + v[1] * F[1] + v[2] * F[2]
        if dep <= 0.25:
            if last_inner is None or last_inner < FG_EXIT:
                return False                   # it would pop out of the middle of the frame
            continue                           # already off the edge: letting it go is correct
        vh = 2 * dep * math.tan(math.radians(fov / 2)); vw = vh * ASPECT
        gu = (v[0] * R[0] + v[2] * R[2]) / (vw / 2)
        gv = (v[0] * U[0] + v[1] * U[1] + v[2] * U[2]) / (vh / 2)
        hw, hh_ = gw / vw, gh / vh
        last_inner = abs(gu) - hw              # how far its INNER edge stays from frame centre
        if last_inner < FG_INNER:
            return False                       # rule 1: never across the middle
        for nm, ax, az in actors or []:
            sc = CAST.get(nm, {}).get("scale", 1.0)
            av = (ax - cam[0], 1.60 * sc - cam[1], az - cam[2])
            adep = av[0] * F[0] + av[1] * F[1] + av[2] * F[2]
            if adep <= dep:
                continue                       # the actor is NEARER than the blocker
            avh = 2 * adep * math.tan(math.radians(fov / 2)); avw = avh * ASPECT
            au = (av[0] * R[0] + av[2] * R[2]) / (avw / 2)
            av2 = (av[0] * U[0] + av[1] * U[1] + av[2] * U[2]) / (avh / 2)
            aw = (0.62 * sc) / avw
            if abs(gu - au) < hw + aw + FG_CLEAR and abs(gv - av2) < hh_ + 0.26:
                return False                   # rule 2: it would cover a named head
        if card:
            cv_ = (card[0] - cam[0], card[1] - cam[1], card[2] - cam[2])
            cdep = cv_[0] * F[0] + cv_[1] * F[1] + cv_[2] * F[2]
            if cdep > dep:
                cvh = 2 * cdep * math.tan(math.radians(fov / 2)); cvw = cvh * ASPECT
                cu = (cv_[0] * R[0] + cv_[2] * R[2]) / (cvw / 2)
                cvv = (cv_[0] * U[0] + cv_[1] * U[1] + cv_[2] * U[2]) / (cvh / 2)
                chw, chh = (card[3] * 0.88) / cvw, (card[4] * 0.88) / cvh
                if abs(gu - cu) < hw + chw + FG_CLEAR and abs(gv - cvv) < hh_ + chh:
                    return False               # rule 3: it would eat a letter
    return True


# ---------------------------------------------------------------------------------------------
# LENS CLEARANCE OVER SET FURNITURE
# The reviewer found shot 15 frame 820 unreadable: a flat pale slab filling the right half of the
# picture with the silhouette's head clipped in two. Measured: the lens sat at (-600.22, 0.95, 2.41)
# - inside the B-room TABLE's footprint (x -601.5..-598.5, z 1.6..2.9) and 13 cm above its top. The
# low-roll move drops the camera to look_y - 0.55 without asking what is underneath it, and
# camcheck only tests that the lens is inside the ROOM, not that it is clear of the furniture in it.
# Boxes are read off web/sets.js; cylinders are given as their bounding box.
SET_SOLIDS = {
    # Only things the LENS CAN STAND ON. A first version added the throne as a 3.78 m box, which
    # catapulted shot 1's opening keyframe from y 1.66 to y 4.13 and wrecked the shot: the throne
    # back is a thin panel, not a plinth, and a lens near it is fine. Benches are their SEAT height
    # (0.68) for the same reason - the backrest is a 12 cm board.
    "L": [(-7.3, 1.3, 0.94, 8.26, 0.68), (1.3, 7.3, 0.94, 8.26, 0.68),       # the two bench blocks
          (-3.4, 3.4, -8.6, -5.2, 0.78)]                                     # the dais
         + [(sx * 2.6 - 0.3, sx * 2.6 + 0.3, z - 0.3, z + 0.3, 2.5)
            for sx in (-1, 1) for z in (-3.4, -0.6, 2.2, 5.0)]               # candle-stands
         + [(sx * 3.0 - 0.46, sx * 3.0 + 0.46, -6.46, -5.54, 1.9) for sx in (-1, 1)],  # braziers
    "B": [(-601.5, -598.5, 1.6, 2.9, 0.82), (-597.4, -596.5, 2.4, 3.3, 0.83),  # table, crate
          (-603.06, -602.34, 2.14, 2.86, 0.50),                                # stool
          (-600.22, -599.98, 2.08, 2.32, 1.24)],                               # the table CANDLE
    "P": [(298.3, 301.7, -0.95, 0.95, 0.86), (302.6, 304.3, -4.3, -3.4, 0.98),  # desk, chest
          (299.58, 300.42, 1.5, 2.3, 0.56),                                     # stool
          (298.73, 298.97, -0.62, -0.38, 1.42), (301.08, 301.32, 0.23, 0.47, 1.42)],  # desk candles
    "R": [(-305.65, -302.75, -0.95, 1.95, 1.0)],                                # the well
}
LENS_OVER = 0.35        # m the lens must clear anything it stands over
# ...and it must clear it HORIZONTALLY too. The first version only asked "is the lens inside this
# footprint?", which put shot 15's lens 0.21 m from the board room's table candle: in the rendered
# clip at 28.0 s a bright flame fills the middle of the frame. A prop just OUTSIDE the footprint is
# still in your face, so the footprint is grown by this margin before the height clamp is applied.
LENS_CLEAR = 0.45


def solid_top(st, x, z, margin=None):
    """Height of the tallest set solid under or beside (x, z) in set `st`, or 0."""
    m = LENS_CLEAR if margin is None else margin
    top = 0.0
    for (x0, x1, z0, z1, h) in SET_SOLIDS.get(st, ()):
        if x0 - m <= x <= x1 + m and z0 - m <= z <= z1 + m:
            top = max(top, h)
    return top


# How tall a character reaches INCLUDING headgear. The body is 1.75 m, but a top hat adds a quarter
# of a metre and it is the hat that gets cut: the third reviewer found shot 21 cutting the pope's hat
# flat across the top edge for the whole held part of the shot, and shot 20 cutting the king's deeper
# than v1 did. Heights are read off the cast sheet's hat types.
# r2d: the NEW headgear is taller than anything the table was built for, and it is keyed by
# CHARACTER, so the new hats were invisible to it - shot 4 cut the tiara off the title character's
# head at the top of frame. These are the world heights the new hats actually reach.
#   tiara  base crown+0.16*HH, 0.62*HH tall, orb and cross above it
#   mitre  1.05*HH tall
#   galero wide brim, low dome
HAT_REACH = {"kingBulgaria": 2.02, "oldPope": 1.90, "boniface": 1.92, "spoletoDuke": 1.86,
             "guard": 1.95, "philip": 1.84, "monk": 1.84,
             "formosus": 2.16, "stephen": 2.16,          # tiara
             "theodore": 2.24, "john": 2.24,             # mitre
             "cardinal": 1.94,                           # galero
             "lawyer": 1.98}                             # flat cap
HAT_NDC = 0.95          # the top of the subject must stay this far inside the frame


def hats_fit(cams, actors):
    """True when every NAMED actor's head-and-hat stays inside the top of frame at every keyframe."""
    for (cam, look, fov) in cams or ():
        F, _R, U = _basis(cam, look)
        for nm, ax, az in actors or ():
            sc = CAST.get(nm, {}).get("scale", 1.0)
            top = HAT_REACH.get(nm, 1.80) * sc
            v = (ax - cam[0], top - cam[1], az - cam[2])
            dep = v[0] * F[0] + v[1] * F[1] + v[2] * F[2]
            if dep <= 0.2:
                continue
            vh = 2 * dep * math.tan(math.radians(fov / 2))
            if (v[0] * U[0] + v[1] * U[1] + v[2] * U[2]) / (vh / 2) > HAT_NDC:
                return False
    return True


def emit_move(r, p0, l0, f0, p1, l1, f1, a, b, pull=1.0):
    """Return (cam_js, extra_fields, cams) for a v2 move, or (None, '', None) for the v1 two-key push.

    `cams` is the list of (pos, look, fov) the move actually passes through. The card and stamp
    layout needs it: v1 placed text against the shot's single camera, so on a moved shot the words
    were fitted to a lens position the film no longer uses at that frame (card_clear caught shot 13,
    where the FOLLOW swing put Formosus across 8% of the glyph band).
    """
    n = r["n"]
    m = MOVES.get(n)
    if not m or n in MOVE_SKIP:
        return None, "", None
    kind = m["kind"]
    import math as _m
    # `aim` overrides the look point for the move. A shot's focus point is where the SET is staged,
    # which is not always what the shot is ABOUT: shot 7 is a reaction close-up on the deacon, who
    # stands 0.72 m off the focus axis, so a strong push on the focus point drove his face off the
    # right edge (the reviewer: "the reacting face is cut in half by the frame edge").
    if m.get("aim"):
        l0 = tuple(m["aim"]); l1 = tuple(m["aim"])
    cams = []                     # (pos, look, fov) per keyframe, for the card/stamp layout
    _set = r["set"]
    # DRIFT (r2c round): a continuous slow orbit laid UNDER the whole shot, so the camera is never
    # locked between spikes. Measured on the pilot, the snap and hold shots have the slowest medians
    # in the film (shot 4: 0.38 px/frame) AND the fastest 90th percentiles (36.13) - a 9-24 frame
    # spike inside a shot that is otherwise dead. The spike was never the problem; the other 80% was.
    # Sizing comes from the arcs, which are the only shots that already pass: 0.47-0.62 deg/frame
    # measures 2.96-4.44 px/frame, so roughly 0.2 deg/frame buys about 1.2 px/frame.
    # It is applied HERE, to the keys the move already produces, so no key is added and the move's
    # timing is untouched - which matters, because camPath() walks KEY-INDEX space (t = e * (n-1)),
    # so inserting a key would silently re-time every other key in the shot.
    _drift = m.get("drift", 0.0)
    _driftr = m.get("driftr", 0.0)
    def K(f, p, l, fov, roll=0.0):
        if _drift or _driftr:
            t = (f - a) / max(1, (b - a)) - 0.5
            dx, dz = p[0] - l[0], p[2] - l[2]
            ang = _m.radians(_drift * t)
            ca, sa = _m.cos(ang), _m.sin(ang)
            k = 1.0 + _driftr * t
            # azimuth here is atan2(dx, dz), so this form ADDS `ang` to it. The mirror image
            # (dx*ca - dz*sa, dx*sa + dz*ca) subtracts it, which made every drift fight the
            # move's own swing instead of extending it: shot 29 fell from 0.294 to 0.064 deg
            # per frame, shot 5 from 0.419 to 0.177.
            p = (l[0] + (dx * ca + dz * sa) * k, p[1], l[2] + (dz * ca - dx * sa) * k)
        p = (p[0], max(p[1], solid_top(_set, p[0], p[2]) + LENS_OVER), p[2])
        cams.append(((round(p[0], 2), round(p[1], 2), round(p[2], 2)),
                     (round(l[0], 2), round(l[1], 2), round(l[2], 2)), fov))
        return 'K(%d, [%.2f, %.2f, %.2f], [%.2f, %.2f, %.2f], %.1f, %.4f)' % (
            f, p[0], p[1], p[2], l[0], l[1], l[2], fov, _m.radians(roll))
    d0 = _m.dist(p0, l0) * pull          # `pull` backs the whole move off; see hats_fit() below
    az0 = _m.degrees(_m.atan2(p0[0] - l0[0], p0[2] - l0[2]))
    def at(az, r_, y, look=None):
        lk = look or l0
        return [lk[0] + _m.sin(_m.radians(az)) * r_, y, lk[2] + _m.cos(_m.radians(az)) * r_]
    # Each move declares its OWN fov ramp. v1 used -1.5 deg in all 29 pilot shots; a gate that only
    # counts motion passes that, so the ramp is part of the move, varied per shot and clamped to the
    # lens band (28-48 deg vertical = 50-80 deg horizontal on 16:9).
    dfov = m.get("dfov", f1 - f0)
    def fv(x):
        return max(28.0, min(48.0, x))
    fA = fv(f0)
    fB = fv(f0 + dfov)

    # A SNAP_IN multiplies whatever the shot already had. v1's close-ups already ran past the frame
    # (shot 4 at 184% of frame height, shot 21 at 110%) and that IS the film's look - but a 3.6x hit
    # on top of one took shot 4 to 376% and shot 21 to 341%, cropping the head top AND bottom. The
    # answer is not a weaker hit, which would lose the beat; it is a WIDER START, which is what a
    # snap-in is supposed to have. So the start is pushed out until the LANDING frame sits at or
    # under v1's own biggest close-up, and the hit keeps its full strength.
    # subject height as a share of frame height at the end of the hit. A shot may override it:
    # the END framing of a snap is set by THIS, not by the zoom (the zoom scales the start and the
    # end together, which is why sweeping it moved nothing), so a shot that must end WIDE lowers it.
    SNAP_CEIL = m.get("ceil", 1.85)
    # r2d: this was a FIXED 2.02 - "a top hat reaches here". The new headgear is taller (the tiara
    # 2.16, the mitre 2.24 before scale), so a snap sized against 2.02 ends too close and crops it:
    # shot 4 cut the tiara off the title character. Take the tallest hat actually in the shot.
    HAT_H = max([HAT_REACH.get(w, 1.80) * CAST.get(w, {}).get("scale", 1.0)
                 for w in (r.get("who") or [])] + [2.02])
    _HAT_H_OLD = 2.02       # a top hat reaches here, not 1.75. The third reviewer found shot 21
                            # cutting the pope's hat flat across the top edge for the whole held
                            # part of the shot, and shot 20 cutting the king's deeper than v1 did.
    def wide_start(d_now, z, fov_end):
        # `pull` has to scale this too. d_now already carries it, but max() picked the unpulled
        # `need` instead, so backing the move off had no effect at all on shot 21 - its hat stayed
        # cut through every one of the six pull steps.
        need = HAT_H * z / (2.0 * SNAP_CEIL * math.tan(math.radians(fov_end / 2))) * pull
        return max(d_now, need)

    def toward(y_from, r_from, r_to):
        """Camera height that keeps the 3-D distance shrinking by the same factor as the radius,
        so a SNAP_IN's measured scale equals its declared zoom instead of being diluted by y."""
        return l0[1] + (y_from - l0[1]) * (r_to / r_from if r_from else 1.0)

    keys = []; ease = "glide"
    if kind == "arc":
        deg = m["deg"]; sc = m.get("scale", 1.0)
        keys = [K(int(a + (b - a) * i / 11.0),
                  at(az0 - deg / 2 + deg * i / 11.0, d0 / (1.0 + (sc - 1.0) * i / 11.0), p0[1]), l0,
                  fA + (fB - fA) * i / 11.0) for i in range(12)]
        ease = "glide"
    elif kind == "reveal":
        wide = m["wide"]; tilt = m.get("tilt", 0.1)
        # the brief's PULL_REVEAL leg is 30-36 frames; never longer than the shot minus a 4-frame tail
        leg = max(9, min(36, max(30, int((b - a) * 0.55)), (b - a) - 4))
        # the pull finishes AT the leg and the rest of the shot settles on the revealed frame.
        # Letting it pull all the way to b spread shot 1's reveal over 43 frames, outside the
        # brief's 30-36 band, and a reveal that never lands has no moment of arrival.
        end = at(az0, d0 * wide, p0[1] + tilt * d0 * 1.6)
        keys = [K(a, p0, l0, fv(f0 - dfov * 0.75)),
                K(a + leg, end, l0, fv(f0 + dfov * 0.25)),
                K(b, at(az0 + 1.6, d0 * wide * 1.008, p0[1] + tilt * d0 * 1.62), l0, fv(f0 + dfov * 0.34))]
        ease = "outQuad"
    elif kind == "snap":
        z = m["zoom"]; hit = int(a + max(9, min(24, (b - a) * 0.35)))
        d0 = wide_start(d0, z, fB)
        p0 = at(az0, d0, l0[1] + (p0[1] - l0[1]))
        keys = [K(a, p0, l0, fA),
                K(hit, at(az0, d0 / z, toward(p0[1], d0, d0 / z)), l0, fv(f0 + dfov * 0.80)),
                K(b, at(az0, d0 / (z * 1.04), toward(p0[1], d0, d0 / (z * 1.04))), l0, fB)]
        ease = "snap"
    elif kind == "hold":
        h = m["hold"]; z = m.get("zoom", 3.5)
        d0 = wide_start(d0, z, fB)
        p0 = at(az0, d0, l0[1] + (p0[1] - l0[1]))
        # the hit is 9-24 frames at the END of the stillness, then the shot settles. Running the
        # snap from a+h all the way to b made shot 21's "SNAP_IN" a 49-frame creep.
        hit = max(9, min(24, (b - a - h) - 6))
        near = at(az0, d0 / z, toward(p0[1], d0, d0 / z))
        keys = [K(a, p0, l0, fA), K(a + h, p0, l0, fA),
                K(min(b, a + h + hit), near, l0, fv(f0 + dfov * 0.88)),
                K(b, at(az0, d0 / (z * 1.015), toward(p0[1], d0, d0 / (z * 1.015))), l0, fB)]
        ease = "snap"
    elif kind == "roll_low":
        rl = m["roll"]; sc = m.get("scale", 1.12)
        y0 = max(0.38, l0[1] - 0.55)
        keys = [K(a, at(az0, d0, y0), l0, fA, 0.0),
                K(b, at(az0 + 7.0, d0 / sc, y0 + 0.06), l0, fB, rl)]
        ease = "glide"
    elif kind == "follow":
        keys = [K(a, at(az0 - 11.0, d0 * 1.04, p0[1]), l0, fA),
                K(int(a + (b - a) * 0.5), p0, l0, fv(f0 + dfov * 0.5)),
                K(b, at(az0 + 11.0, d0 * 0.96, p1[1]), l1, fB)]
        ease = "travel" if m.get("travel") else "linear"
    elif kind == "push":
        sc = m.get("scale", 1.10); rl = m.get("roll", 0.0)
        keys = [K(a, p0, l0, fA, 0.0), K(b, at(az0 + 4.0, d0 / sc, p1[1]), l1, fB, rl)]
        ease = "glide"
    elif kind == "still":
        keys = [K(a, p0, l0, fA), K(b, at(az0 + 1.2, d0 * 0.995, p0[1]), l0, fB)]
        ease = "linear"
    else:
        return None, "", None
    extra = ", path: 1, ease: \"%s\"" % ease
    if m.get("shake"):
        extra += ", shakeAt: %d" % (a + 6)
    return "[" + ", ".join(keys) + "]", extra, cams


def main():
    out, meta = [], []
    for i, r in enumerate(rows):
        p0, l0, f0, p1, l1, f1, centre, right, d, fov = shot_geometry(r, i)
        a, b = r["a"], r["b"] + 1
        ppl_js, has_people, placed_at = actors_js(r, i, centre, right, d, fov, ctype(r["cam"], r["n"]))
        light = LIGHT.get(r["light"], "day")
        name = r["nar"][:58].replace('"', "'")
        flash = ", flashAt: %d" % (a + 2) if re.search(r"flash", r["fx"], re.I) else ""
        shake = ", shakeAt: %d" % (a + 3) if re.search(r"shake", r["fx"], re.I) else ""
        # back the move off until nobody's hat is cut by the top of frame. Three shots needed it
        # (10, 20, 21) and hand-tuning three zooms would not have stopped the fourth.
        # Shot 10 is a MACRO ON THE CHALK - its subject is the card, not the man standing behind
        # it. Backing off to keep his cap whole brought him in FRONT of the words instead, and
        # card_clear measured him over 7.8% of the glyph band. A clipped cap on a non-subject is the
        # lesser fault, so the hat rule does not apply here.
        _HAT_EXEMPT = {10}
        _mv = _mvx = _mvcams = None
        for _pull in ((1.0,) if r["n"] in _HAT_EXEMPT else (1.0, 1.10, 1.22, 1.36, 1.52, 1.70)):
            _mv, _mvx, _mvcams = emit_move(r, p0, l0, f0, p1, l1, f1, a, b, _pull)
            if _mv is None or hats_fit(_mvcams, placed_at):
                break
        # crowd extras go in AFTER the named cast (so every subject test still reads the real
        # subject) and BEFORE the card layout (so the words dodge the extras too).
        _row = row_js(r)
        if _row:
            _inner = ppl_js[1:-1].strip() if ppl_js.startswith("[") and ppl_js.endswith("]") else ""
            ppl_js = "[" + (_inner + ", " + _row if _inner else _row) + "]"
        _xjs, _xat = extras_js(r, ppl_js, _mvcams or [(tuple(p0), tuple(l0), f0)], placed_at)
        if _xjs:
            # "[]" + ", X(...)" would emit "[, X(...)]" - a SPARSE ARRAY whose first element is a
            # hole, and world.js reads `P.scale` off every entry. Shots 9 and 15 have no named cast,
            # so this fired the moment crowd was allowed into people-free shots.
            inner = ppl_js[1:-1].strip() if ppl_js.startswith("[") and ppl_js.endswith("]") else ""
            ppl_js = "[" + (inner + ", " + _xjs if inner else _xjs) + "]"
        out.append(
            '  // %3d %d-%d  %s/%s  %s\n' % (r["n"], r["a"], r["b"], r["set"], r["light"], ctype(r["cam"], r["n"])) +
            '  { a: %d, b: %d, light: "%s", set: "%s", sunAz: %d, sunEl: %d, dof: DOF, focus: [%.2f, %.2f, %.2f], name: "%s"%s%s'
            % (a, b, light, r["set"], 120 if light in ("day", "golden") else 60,
               40 if light == "day" else 30, l0[0], l0[1], l0[2], name,
               (flash if not _mv else ""), (shake if not _mv else "")) + _mvx + ",\n" +
            (('    cam: %s,\n' % _mv) if _mv else
             ('    cam: [K(%d, [%.2f, %.2f, %.2f], [%.2f, %.2f, %.2f], %s), K(%d, [%.2f, %.2f, %.2f], [%.2f, %.2f, %.2f], %s)],\n'
              % (a, p0[0], p0[1], p0[2], l0[0], l0[1], l0[2], f0, b, p1[0], p1[1], p1[2], l1[0], l1[1], l1[2], f1))) +
            '    people: (f) => %s%s },' % (ppl_js, fx_js(r, centre, d, fov, has_people, p0, right, l0[1], l0, placed_at + _xat, _mvcams, placed_at)))
        meta.append({"n": r["n"], "centre": list(centre), "people": who_in(r), "corpse": corpse_shot(r),
                     "card": r["n"] in CARDS, "insert": r["n"] in INSERT_SHOTS})
    json.dump(meta, open(os.path.join(HERE, "shotmeta.json"), "w"))
    print("\n".join(out))

if __name__ == "__main__":
    main()
