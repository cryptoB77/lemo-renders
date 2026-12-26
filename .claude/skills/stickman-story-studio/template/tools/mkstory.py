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
            look_y = 1.60
        else:
            look_y = 1.45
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
                out.append('P(f, "formosus", %.2f, %.2f, { expr: "dazed", mode: "sit" }, { y: 0.78 })'
                           % (THRONE[0], THRONE[1]))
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
                out.append('P(f, "formosus", %.2f, %.2f, { expr: "dazed", mode: "sit" }, '
                           '{ y: %.2f, roll: %.2f, noBob: true })'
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


def fit_billboard(cam, look, fov, x, y, z, w, h, margin=0.90):
    """Keep a camera-facing plate wholly inside a title-safe box.

    Cards and stamps are billboards (world.js copies the camera quaternion), so their screen size is
    just size/visible-extent and their screen CENTRE is the projection of (x, y, z). Round 3: shot 58
    lost the top of "BONIFACE VI" to the frame edge and shot 233 - the LAST frame of the film - showed
    "HA" because the stamp sat nearer the lens than the card at the same world x, so perspective
    pushed it off the right edge. Nothing measured it: text_edge_check required all three channels
    above 232 and the caption fill #eef2e6 has a blue channel of 230, so that gate never fired.
    """
    cx, cy, cz = cam
    fx, fy, fz = look[0] - cx, look[1] - cy, look[2] - cz
    n = math.sqrt(fx * fx + fy * fy + fz * fz) or 1.0
    fx, fy, fz = fx / n, fy / n, fz / n
    rx_, rz_ = -fz, fx                                   # screen-right on the ground plane
    rn = math.hypot(rx_, rz_) or 1.0
    rx_, rz_ = rx_ / rn, rz_ / rn
    ux, uy, uz = (fy * rz_ - fz * 0.0), 0.0, (fx * 0.0 - fy * rx_)   # up = f x right
    ux, uy, uz = -(rz_ * fy), (rz_ * fx - rx_ * fz), (rx_ * fy)
    un = math.sqrt(ux * ux + uy * uy + uz * uz) or 1.0
    ux, uy, uz = ux / un, uy / un, uz / un
    for _ in range(24):
        vx, vy, vz = x - cx, y - cy, z - cz
        depth = vx * fx + vy * fy + vz * fz
        if depth <= 0.1:
            return x, y, z
        visH = 2 * depth * math.tan(math.radians(fov / 2))
        visW = visH * ASPECT
        su = (vx * rx_ + vz * rz_) / (visW / 2)          # NDC x of the centre
        sv = (vx * ux + vy * uy + vz * uz) / (visH / 2)  # NDC y of the centre
        hw, hh_ = w / visW, h / visH                     # half-size in NDC
        du = dv = 0.0
        if su + hw > margin:  du = margin - (su + hw)
        if su - hw < -margin: du = -margin - (su - hw)
        if sv + hh_ > margin: dv = margin - (sv + hh_)
        if sv - hh_ < -margin: dv = -margin - (sv - hh_)
        if abs(du) < 1e-4 and abs(dv) < 1e-4:
            return x, y, z
        mu, mv = du * visW / 2, dv * visH / 2
        x += rx_ * mu + ux * mv
        y += uy * mv
        z += rz_ * mu + uz * mv
    return x, y, z


def clear_of_actors(cam, look, fov, x, y, z, w, h, actors, margin=0.90, inset=0.12):
    """Move a text card off the figures, measured ON SCREEN.

    Round 3: giving cards a facing angle (so they stop rendering edge-on, shot 154) moved every
    floating card, and some landed on a head. Shot 101's "EVERY PRIEST" lost the stem of its T where
    a cardinal's cap met it, and shot 173's "THE DEAD MAN" lay straight across Stephen's face.
    stage_audit's occlusion test works on a 3-D cone from the lens and passed both, because card and
    actor never intersect in the WORLD - only on the screen. So test the screen.
    """
    if not actors:
        return x, y, z
    INSET = inset         # textCard pads its box; a stamp plate has no such padding
    def basis():
        fx_, fy_, fz_ = look[0] - cam[0], look[1] - cam[1], look[2] - cam[2]
        n = math.sqrt(fx_*fx_ + fy_*fy_ + fz_*fz_) or 1.0
        fx_, fy_, fz_ = fx_/n, fy_/n, fz_/n
        rx_, rz_ = -fz_, fx_
        rn = math.hypot(rx_, rz_) or 1.0
        rx_, rz_ = rx_/rn, rz_/rn
        ux_, uy_, uz_ = -(rz_*fy_), (rz_*fx_ - rx_*fz_), (rx_*fy_)
        un = math.sqrt(ux_*ux_ + uy_*uy_ + uz_*uz_) or 1.0
        return (fx_, fy_, fz_), (rx_, 0.0, rz_), (ux_/un, uy_/un, uz_/un)
    F, R, U = basis()
    def pr(p):
        v = (p[0]-cam[0], p[1]-cam[1], p[2]-cam[2])
        dep = v[0]*F[0] + v[1]*F[1] + v[2]*F[2]
        if dep <= 0.05:
            return None
        vh = 2*dep*math.tan(math.radians(fov/2)); vw = vh*ASPECT
        return ((v[0]*R[0] + v[2]*R[2])/(vw/2), (v[0]*U[0] + v[1]*U[1] + v[2]*U[2])/(vh/2), dep, vh, vw)
    def overlaps(xx, yy, zz):
        c = pr((xx, yy, zz))
        if not c:
            return 0.0
        cu, cv, _dep, vh, vw = c
        hw, hh_ = (w*(1-INSET))/vw, (h*(1-INSET))/vh
        worst = 0.0
        for nm, ax, az in actors:
            sc = CAST.get(nm, {}).get("scale", 1.0)
            hd = pr((ax, 1.75*sc, az)); ft = pr((ax, 0.0, az))
            if not (hd and ft):
                continue
            aw = (0.62*sc)/hd[4]
            ox = min(cu+hw, hd[0]+aw) - max(cu-hw, hd[0]-aw)
            oy = min(cv+hh_, max(hd[1], ft[1])) - max(cv-hh_, min(hd[1], ft[1]))
            if ox > 0 and oy > 0:
                worst = max(worst, (ox*oy)/max(1e-6, 4*hw*hh_))
        return worst
    if overlaps(x, y, z) <= 0.01:
        return x, y, z
    best = (overlaps(x, y, z), x, y, z)
    # try lifting the card above the heads first, then dropping it, then sliding it sideways
    # search up, down and sideways, and the diagonals: a card lifted clear of one head can still
    # graze a second, and a pure sideways move can run it into the frame edge.
    DY = [k*0.07 for k in range(1, 40)] + [-k*0.07 for k in range(1, 22)]
    DS = [0.0] + [k*0.11 for k in range(1, 32)] + [-k*0.11 for k in range(1, 32)]
    for ds in DS:
        for dy in [0.0] + DY:
            nx, ny, nz = fit_billboard(cam, look, fov,
                                       x + R[0]*ds, y + dy, z + R[2]*ds, w, h, margin)
            o = overlaps(nx, ny, nz)
            if o < best[0]:
                best = (o, nx, ny, nz)
            if o <= 0.002:
                return nx, ny, nz
    return best[1], best[2], best[3]

def fx_js(r, centre, d, fov, has_people, cam, right, look_y=1.15, look=None, actors=None):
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
        x, y, z = fit_billboard(cam, (cx0, look_y, cz0), fov, x, y, z, w, h, 0.90)
        x, y, z = clear_of_actors(cam, look or (cx0, look_y, cz0), fov, x, y, z, w, h, actors, 0.90)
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
        px_, py_, pz_ = fit_billboard(cam, (cx0, look_y, cz0), fov, px_, py_, pz_, pw, ph, 0.78)
        # ... and clear of anyone STANDING IN FRONT OF IT. Shot 233 is the last image of the film and
        # its HANGED stamp sat 0.55 m from the clerk, who is nearer the lens, so 31% of the plate was
        # behind his body and the word read "ANGED". The title-safe clamp says nothing about that.
        # ...and only a REAL stamp gets moved off the figures. Shots 22, 80, 190 and 210 are in
        # STAMP_WORD but resolve to a book or chalk; they keep the title-safe clamp above and
        # nothing else, so this change touches no shot that does not carry a stamp.
        if fn.startswith("pStampOf"):
            px_, py_, pz_ = clear_of_actors(cam, look or (cx0, look_y, cz0), fov,
                                            px_, py_, pz_, pw * 0.80, ph * 0.36, actors, 0.78, 0.0)
    bits.append('anim("%s%d", %d, %d, %s, u(f, %d, %d), %.2f, %.2f, %.2f, %.2f, %.2f)'
                % (key, r["n"], cw, ch, fn, r["a"], r["b"] + 1, px_, py_, pz_, pw, ph))
    return ",\n    fx: (f) => [" + ", ".join(bits) + "]"

def main():
    out, meta = [], []
    for i, r in enumerate(rows):
        p0, l0, f0, p1, l1, f1, centre, right, d, fov = shot_geometry(r, i)
        ppl_js, has_people, placed_at = actors_js(r, i, centre, right, d, fov, ctype(r["cam"], r["n"]))
        a, b = r["a"], r["b"] + 1
        light = LIGHT.get(r["light"], "day")
        name = r["nar"][:58].replace('"', "'")
        flash = ", flashAt: %d" % (a + 2) if re.search(r"flash", r["fx"], re.I) else ""
        shake = ", shakeAt: %d" % (a + 3) if re.search(r"shake", r["fx"], re.I) else ""
        out.append(
            '  // %3d %d-%d  %s/%s  %s\n' % (r["n"], r["a"], r["b"], r["set"], r["light"], ctype(r["cam"], r["n"])) +
            '  { a: %d, b: %d, light: "%s", set: "%s", sunAz: %d, sunEl: %d, dof: DOF, focus: [%.2f, %.2f, %.2f], name: "%s"%s%s,\n'
            % (a, b, light, r["set"], 120 if light in ("day", "golden") else 60,
               40 if light == "day" else 30, l0[0], l0[1], l0[2], name, flash, shake) +
            '    cam: [K(%d, [%.2f, %.2f, %.2f], [%.2f, %.2f, %.2f], %s), K(%d, [%.2f, %.2f, %.2f], [%.2f, %.2f, %.2f], %s)],\n'
            % (a, p0[0], p0[1], p0[2], l0[0], l0[1], l0[2], f0, b, p1[0], p1[1], p1[2], l1[0], l1[1], l1[2], f1) +
            '    people: (f) => %s%s },' % (ppl_js, fx_js(r, centre, d, fov, has_people, p0, right, l0[1], l0, placed_at)))
        meta.append({"n": r["n"], "centre": list(centre), "people": who_in(r), "corpse": corpse_shot(r),
                     "card": r["n"] in CARDS, "insert": r["n"] in INSERT_SHOTS})
    json.dump(meta, open(os.path.join(HERE, "shotmeta.json"), "w"))
    print("\n".join(out))

if __name__ == "__main__":
    main()
