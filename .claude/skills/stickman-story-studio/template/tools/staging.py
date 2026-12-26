#!/usr/bin/env python3
"""Per-shot staging: who walks where, which prop acts, and where people stand.

Replaces the earlier generic "cycle through marks" placement. Screen direction is locked here
(CONTINUITY.md section 4): Stephen camera-left looking right, the corpse and deacon camera-right
looking left, through the whole trial.
"""
import re
from anchors import A, MARKS, LX, PX, RX, GZ, TZ, CX, BX

# ---------------------------------------------------------------- prop vocabulary
# key -> (regex matched against the action column, draw fn name in story.js, canvas w,h, world w,h)
PROPS = [
    ("stamp",   r"stamp(s|ed)?\b|stamp lands|red no stamp|cancelled|closed stamp|guilty stamp", "pStamp",  256, 256, 0.95, 0.95),
    ("quill",   r"quill|signs|writes the charges|writing|nib",                                   "pQuill",  384, 192, 1.25, 0.62),
    ("chalk",   r"chalk (writes|hand|tick|scratch|arrow|portrait|drawing)|underlines|writes itself"
                r"|tally|question mark|icons|timeline arrow|arrow slides|portrait fades|crack splits", "pChalk",  512, 192, 1.70, 0.64),
    ("crumb",   r"crumb|speck of dust|dust speck|dirt falls",                                    "pCrumb",  192, 320, 0.45, 0.75),
    ("snuff",   r"snuffed|flame dies|candle puff|thread of smoke|smoulder|smoke",                "pSnuff",  256, 384, 0.55, 0.85),
    ("eraser",  r"eraser|smears|rubs out|wiped clean",                                           "pEraser", 512, 192, 1.70, 0.64),
    ("tear",    r"tears? in two|torn|rip|paper rip",                                             "pTear",   320, 320, 0.95, 0.95),
    ("page",    r"calendar|page(s)? flip|flips",                                                 "pPage",   320, 320, 0.85, 0.85),
    ("ripple",  r"ripple|splash|water",                                                          "pRipple", 512, 256, 3.20, 1.60),
    ("fire",    r"flames|burn|fire|curl in flames",                                              "pFire",   256, 320, 0.80, 1.00),
    ("shadow",  r"shadow of|wall shadow|silhouette|shadows only",                                "pShadow", 320, 384, 1.10, 1.35),
    ("cup",     r"\bcup\b|mug stands|untouched",                                                 "pCup",    192, 256, 0.40, 0.55),
    ("book",    r"law book|book snaps|book cover|book spine|books|scale|the stack|stacked",      "pBook",   320, 256, 0.95, 0.75),
    ("rubble",  r"plaster|chunk|rubble|knocked over|wrecked",                                    "pRubble", 384, 256, 1.60, 1.05),
    ("hand",    r"blessing hand|raised fingers",                                                 "pHand",   320, 384, 1.15, 1.40),
    ("bars",    r"through the (cell )?bars|cell bars|door closes",                               "pBars",   384, 384, 2.00, 2.00),
    ("cap",     r"cap tumbles|crown|tiara|cap onto|lowers a crown",                              "pCap",    256, 256, 0.70, 0.70),
    ("flag",    r"flag|banner",                                                                  "pFlag",   256, 320, 0.80, 1.00),
    ("spade",   r"shovel|dig|spade|earth flies|mound of earth",                                  "pSpade",  320, 320, 1.00, 1.00),
    ("pig",     r"\bpig\b",                                                                        "pPig",    448, 320, 2.30, 1.64),
    ("arrow",   r"timeline arrow|arrow slides",                                                  "pArrow",  512, 256, 2.40, 1.20),
]
DEFAULT_PROP = ("motes", "pMotes", 384, 384, 2.20, 2.20)   # drifting dust: nothing is ever dead

PROP_BY_KEY = {key: (key, fn, cw, ch, w, h) for key, pat, fn, cw, ch, w, h in PROPS}

# Per-shot overrides. The regex list is ordered, so a shot naming two props gets the first one; these
# say which prop the shot is actually ABOUT. (49 "a wax seal stamps" beat its own quill; 149 likewise.)
PROP_FORCE = {22: "book", 49: "quill", 80: "book", 32: "quill", 179: "book", 181: "book",
              107: "hand", 229: "bars", 59: "stamp",
              # round 3: the plan names bars, shadows and a dying flame in 122 and NONE of them were
              # in frame - the reviewer called it the only frame in 233 with nothing in it at all.
              122: "bars",
              # "a crowned figure settles onto the throne": the crown was never drawn
              146: "cap",
              # "chalk drawing of a pig behind bars": there was no pig
              232: "pig",
              # its dated card had to go; the arrow IS the shot
              201: "arrow"}
PROP_FN_OVERRIDE = {184: "pFlagWhite"}   # the corpse's surrender flag is WHITE, not Spoleto red   # Bassem 2026-12-23: make these two read as the story needs

# Props the reviewer could not read at the shot's distance: give them a bigger world size.
PROP_SIZE = {201: (2.60, 1.30), 233: (1.58, 1.58), 122: (2.20, 2.20), 146: (0.95, 0.95), 232: (1.90, 1.36), 229: (1.42, 1.66), 15: (2.60, 1.70), 41: (2.20, 2.80), 107: (1.80, 2.10), 110: (1.10, 1.40),
             56: (1.60, 2.00), 89: (2.60, 1.30), 90: (2.20, 1.40), 164: (2.00, 1.25),
             184: (0.60, 0.80), 176: (1.00, 1.00), 135: (1.80, 1.80)}

def prop_for(r):
    t = r["act"].lower()
    forced = PROP_FORCE.get(r["n"])
    hit = PROP_BY_KEY[forced] if forced else None
    if hit is None:
        for key, pat, fn, cw, ch, w, h in PROPS:
            if re.search(pat, t):
                hit = (key, fn, cw, ch, w, h)
                break
    if hit is None:
        hit = DEFAULT_PROP
    key, fn, cw, ch, w, h = hit
    w, h = PROP_SIZE.get(r["n"], (w, h))
    return key, fn, cw, ch, w, h

# where the prop sits, per set: near the thing the shot is about
PROP_AT = {
    "L": (LX + 0.6, 1.25, -5.0), "P": (PX + 0.35, 1.00, -0.25), "R": (RX + 0.8, 1.10, -0.5),
    "G": (0.8, 1.05, GZ + 1.4),  "T": (0.4, 0.55, TZ + 2.6),    "C": (CX + 0.5, 0.75, 0.2),
    "B": (BX + 0.0, 1.95, -3.62),
}

# ---------------------------------------------------------------- travel (walker) shots
# shot -> (id, x0, z0, x1, z1, expr). Direction follows CONTINUITY section 4:
#   the rise travels left -> right, the exile and the fall right -> left, Sergius's return left -> right.
TRAVEL = {
      2: ("stephen",  LX - 4.6, 6.0,  LX - 2.6, -2.6, "stern"),    # strides in toward the throne
     13: ("formosus", BX - 4.2, 0.6,  BX - 1.0, -0.6, "neutral"),  # strolls in to the board
     18: ("formosus", RX - 4.0, 1.2,  RX + 2.6, 0.2,  "neutral"),  # left -> right, toward Bulgaria
     24: ("formosus", RX + 1.0, -1.0, RX + 4.6, -3.4, "neutral"),  # walks away across the square
     30: ("formosus", PX + 3.2, 2.6,  PX - 2.6, 0.4,  "nervous"),  # runs, right -> left (the exile)
     36: ("formosus", LX - 2.4, 7.0,  LX - 0.6, 1.4,  "grin"),     # through the great hall door
     45: ("spoletoDuke", RX - 3.6, 2.2, RX + 2.8, 0.6, "grin"),    # strides through Rome
     50: ("arnulf",   RX - 4.4, -2.0, RX - 0.4, -0.4, "stern"),    # soldiers march in through the gate
     51: ("arnulf",   RX - 3.0, 0.8,  RX + 3.0, 0.0,  "stern"),    # left -> right, the crowd parts
     56: ("monk",     RX + 3.4, 2.0,  RX - 2.0, 3.6,  "nervous"),  # cloaked figures hurry away
     66: ("arnulf",   RX + 1.2, -0.6, RX - 3.6, 1.8,  "neutral"),  # Arnulf's men walk off left
     71: ("guard",    -2.0, GZ + 6.0, -0.6, GZ + 2.6, "stern"),
     72: ("guard",    -3.0, GZ + 8.0, 2.4, GZ + 4.0, "stern"),     # carrying the corpse, left -> right
     73: ("guard",    LX - 2.0, 7.4,  LX - 0.8, -3.0, "stern"),    # carried into the hall
     74: ("cardinal", LX + 4.0, 6.4,  LX + 2.4, 1.0,  "neutral"),  # cardinals file into the benches
     87: ("cardinal", LX + 3.4, 3.4,  LX + 4.6, 5.0,  "shock"),
    108: ("guard",    -3.4, GZ + 7.0, 2.8, GZ + 5.0, "stern"),     # drag the bundle past the crosses
    120: ("monk",     RX - 3.4, 3.0,  RX + 1.4, 0.4,  "stern"),    # citizens march into the square
    128: ("monk",     -4.6, TZ + 6.0, 1.8, TZ + 4.4, "neutral"),   # monks walk the bank
    129: ("monk",     -1.0, TZ + 5.0, 2.6, TZ + 7.4, "neutral"),   # carry the body toward the sunrise
    131: ("theodore", -3.2, GZ + 9.0, 1.0, GZ + 3.4, "stern"),     # rushes across the graveyard
    139: ("cardinal", LX - 3.0, 4.0,  LX + 2.2, 1.6,  "neutral"),  # carry records toward the fire
    141: ("cardinal", LX + 2.6, 0.6,  LX - 2.8, 5.4,  "stern"),    # seven cardinals march out
    152: ("sergius",  PX - 2.6, -1.0, PX + 3.0, 2.2,  "pained"),   # escorted out through an arch
    163: ("guard",    LX - 3.6, 2.0,  LX + 2.6, 0.4,  "neutral"),  # builders carry planks
    165: ("sergius",  LX - 1.0, 6.4,  LX - 0.2, 0.8,  "grin"),     # back to the scene, left -> right
}

# Screen direction per travel shot, CONTINUITY section 4. mkstory v2 walked EVERY figure
# screen-left -> screen-right, so the exile and the fall (which the lock sends right -> left)
# travelled the wrong way. +1 = left to right, -1 = right to left.
TRAVEL_DIR = {
     30: -1,    # the exile: Formosus runs, thrown out            (P, lamp)
    152: -1,    # Sergius escorted out                            (P, lamp)
     56: -1,    # cloaked figures hurry AWAY from the throne cart
     66: -1,    # Arnulf's men walk off left
    141: -1,    # seven cardinals march OUT the door
}

# The Lateran bench rows sit at z = 3.0 and stand about 0.9 m proud. A 1.95 m eye looking at a
# walker's feet passes BELOW the bench top, so the legs were hidden in shots 2, 87, 139, 141 and the
# walk read as a standing figure. Looking over the benches fixes all four. CONTINUITY section 2
# allows 1.6-2.4 m.
TRAVEL_EYE_L = 2.32

# ---------------------------------------------------------------- CAST DENSITY (Bassem 2026-12-23)
# "The film must not lean on boards, text cards and prop inserts." 80 of 233 shots had no character
# in frame. These shots keep their board or prop and gain a figure DOING the action, taken from the
# characters the plan already has in that moment. No new story beat and no new character.
CONVERT = {
    122: ["stephen"],     # "through the bars, shadows only" - the shadow is HIS, so he must be there
     10: ["formosus"],     # chalk underlines TRIAL on the slate: the dead man it is about
     22: ["oldPope"],      # the law book snaps shut: the pope who said no
     32: ["formosus"],     # the quill signs the X on the map: his own oath
     34: ["formosus"],     # still beat, years passing in exile: him at the window as scale
     49: ["formosus"],     # the letter to Arnulf is his
     55: ["cardinal"],     # the untouched cup beside the deathbed cardinals of shot 54
     57: ["cardinal"],     # the papal cap tumbles; a cardinal watches it go
     78: ["deacon"],       # the deacon reads and ticks the charge sheet
     89: ["cardinal"],     # still beat after the quake: a cardinal in the fallen plaster
     90: ["guard"],        # the wrecked nave behind the chunk
     98: ["stephen"],      # the torn ordination scroll is in his hand two shots later
    104: ["cardinal"],     # the church icons on the board, a cardinal counting them
    107: ["deacon"],       # the blessing hand and the three fingers (prop pHand)
    109: ["guard"],        # the guards who dug the grave open it again
    111: ["guard"],        # the river after the splash, the guard who threw it
    114: ["deacon"],       # chalking the translation under the Latin
    115: ["stephen"],      # the HORRIBLE stamp
    116: ["monk"],         # the review card and the mug
    118: ["monk"],         # the room turns gold: a figure as scale, no dust-only shot
    119: ["stephen"],      # the crack splitting his own chalk portrait
    123: ["fisherman"],    # the riverbank at dawn, the man who finds it next shot
    127: ["monk"],         # the sceptical monk from shot 126 holding the book
    140: ["cardinal"],     # feeding the trial records into the fire
    143: ["deacon"],       # the deacon wrote the new rule in shot 142
    145: ["sergius"],      # the eraser smears THE END; he takes the throne next
    150: ["sergius"],      # the calendar flips backwards on him
    154: ["sergius"],      # the CANCELLED stamp is his
    158: ["sergius"],      # the plan NAMES him tearing it; an insert had dropped him
    161: ["deacon"],       # the dim corridor, the deacon who shrugs next shot
    164: ["guard"],        # the builders repairing the wall
    167: ["monk"],         # chalking the tally of popes
    169: ["monk"],         # the throne on the board flickering through eight
    170: ["monk"],         # the calendar flipping 897 to 904
    173: ["stephen"],      # the GUILTY stamp on the dead man's portrait
    176: ["cardinal", "monk"],   # the crown passes HAND TO HAND: hands need people
    178: ["monk"],         # the scholar's scroll smoulders
    179: ["monk"],         # ash over his stack
    182: ["monk"],         # the scale tipping
    183: ["monk"],         # the beam wobbling
    190: ["stephen"],      # theory one is about him
    196: ["monk"],         # the eraser rubs out the chalk Formosus
    201: ["monk"],         # walking the street past the timeline arrow
    202: ["cardinal"],     # watching the portrait fade
    203: ["boniface"],     # the board turns to 1303 and he arrives next shot
    208: ["lawyer"],       # the lawyer of shot 207 writing the charges
    210: ["philip"],       # the red cross over the tiara is his charge
    217: ["cardinal"],     # the council cardinals of 216 closing the case
    218: ["cardinal"],     # the empty verdict box and the bell: a figure, no dust-only shot
    220: ["monk"],         # the summary drawn on the board
    222: ["stephen"],      # the chalk arrow points at HIM; the twist beat
    231: ["monk"],         # chalking NEXT TIME on the clean slate
    233: ["lawyer"],       # the quill signs the receipt's last line
}

# Shots that stay PURE CARD or pure prop, with the reason, because the word, the number or the
# withheld picture IS the beat. Written to CONVERTED.md as evidence.
KEEP_PURE = {
      9: "the slate slamming in with A DEAD MAN ON TRIAL is the title beat",
     12: "locked insert: illuminated chapter card",
     15: "Bassem 2026-12-23: leave as is",
     16: "locked insert: illuminated fact card ONE",
     27: "locked insert: illuminated fact card TWO",
     40: "locked insert: illuminated fact card THREE",
     59: "the gag lands on the number: milk lasts longer than DAY 16",
    113: "SYNODUS HORRENDA, the Latin name itself is the beat",
    117: "ONE WORD: HORRIBLE, the one word is the beat",
    136: "locked insert: Shotcraft count-up 20 DAYS",
    144: "THE END underlined twice is the beat",
    168: "locked insert: Shotcraft count-up EIGHT POPES",
    172: "the narrator's aside, the line itself is the beat",
    174: "INNOCENT then GUILTY, the two words are the beat",
    180: "LATER WRITERS heads the sources section",
    181: "LIUTPRAND 950s, the name and date are the beat",
    186: "FOUR THEORIES 1 2 3 4, the list is the beat",
    197: "NO BODY NO TOMB is the beat",
    200: "the board's ??? is the beat",
    209: "NEVER A RIGHTFUL POPE, the charge itself",
    211: "the two phrasings side by side ARE the beat",
    214: "Bassem 2026-12-23: leave as is",
    215: "1303 / 1311, the dates are the beat",
    219: "897 1000 1100 1200 1303, the four century ticks are the beat",
    221: "WHY? written large, the twist word",
    230: "the channel end card",
    232: "the closing pig tease",
}

# ---------------------------------------------------------------- role-based standing marks
ROLE_MARK = {
    "L": {"stephen": (A["L.podium"][0], A["L.podium"][2]),      # camera-left, looking right
          "deacon":  (A["L.deacon"][0], A["L.deacon"][2]),      # camera-right, looking left
          "cardinal": (LX + 4.3, 2.4), "guard": (LX - 3.4, 4.8),
          "sergius": (LX + 3.0, 1.6), "john": (LX + 0.0, -5.4), "theodore": (LX - 0.8, -4.6),
          "boniface": (LX + 0.0, -5.6), "lawyer": (LX - 2.4, -3.0), "spoletoKid": (LX + 3.6, 0.6),
          "monk": (LX - 2.0, 3.0), "fisherman": (LX + 2.6, 4.0), "oldPope": (LX - 1.0, -5.2),
          "arnulf": (LX - 1.6, -4.0), "spoletoDuke": (LX + 2.0, -2.0), "philip": (LX + 2.2, -4.4),
          "formosus": (LX - 1.4, -4.8), "kingBulgaria": (LX + 2.8, -1.2)},
    "P": {"stephen": (PX - 1.1, -0.2), "formosus": (PX - 2.6, 1.2), "sergius": (PX + 2.0, 1.0),
          "cardinal": (PX + 2.6, -1.6), "arnulf": (PX - 2.8, -1.8), "theodore": (PX - 0.6, -0.4),
          "oldPope": (PX + 1.6, -2.2), "spoletoDuke": (PX + 2.2, 1.6), "deacon": (PX - 3.0, 2.0),
          "lawyer": (PX + 1.2, -2.6), "philip": (PX - 2.2, -2.4), "monk": (PX + 3.0, 2.4),
          "guard": (PX + 3.2, 2.8), "john": (PX - 1.8, -2.0), "boniface": (PX + 0.8, -2.4),
          "fisherman": (PX - 3.2, 2.6), "kingBulgaria": (PX + 2.8, -0.6), "spoletoKid": (PX + 1.0, 2.2)},
    "R": {"formosus": (RX - 1.0, 1.0), "arnulf": (RX + 2.0, -0.4), "spoletoDuke": (RX + 1.4, 1.8),
          "spoletoKid": (RX + 2.4, 2.4), "oldPope": (RX - 2.4, -0.2), "kingBulgaria": (RX + 1.8, 0.8),
          "monk": (RX - 2.8, 2.6), "fisherman": (RX + 3.0, 2.0), "guard": (RX - 1.8, -1.2),
          "cardinal": (RX + 0.6, 2.8), "stephen": (RX - 0.6, 0.2), "deacon": (RX + 2.2, 3.0),
          "sergius": (RX - 2.0, 1.6), "boniface": (RX - 0.8, -1.6), "philip": (RX + 2.6, -1.0),
          "lawyer": (RX + 1.0, -2.0), "theodore": (RX - 1.4, 2.2), "john": (RX + 0.2, 1.4)},
    "G": {"guard": (-1.2, GZ + 5.2), "monk": (2.2, GZ + 5.0), "deacon": (-3.5, GZ + 11.0),
          "theodore": (0.0, GZ + 3.0), "john": (2.6, GZ + 9.0), "formosus": (0.0, GZ + 3.0),
          "fisherman": (2.6, GZ + 9.0), "cardinal": (-3.5, GZ + 11.0), "stephen": (-1.2, GZ + 5.2),
          "sergius": (2.2, GZ + 5.0), "oldPope": (0.0, GZ + 3.0), "arnulf": (-1.2, GZ + 5.2),
          "spoletoDuke": (2.2, GZ + 5.0), "spoletoKid": (2.6, GZ + 9.0), "boniface": (0.0, GZ + 3.0),
          "philip": (-3.5, GZ + 11.0), "lawyer": (2.6, GZ + 9.0), "kingBulgaria": (-1.2, GZ + 5.2)},
    "T": {"fisherman": (-0.8, TZ + 5.5), "monk": (-6.0, TZ + 4.0), "guard": (3.0, TZ + 6.2),
          "deacon": (1.4, TZ + 9.0), "formosus": (-0.8, TZ + 5.5), "stephen": (3.0, TZ + 6.2),
          "cardinal": (1.4, TZ + 9.0), "theodore": (-6.0, TZ + 4.0), "john": (3.0, TZ + 6.2),
          "sergius": (1.4, TZ + 9.0), "oldPope": (-0.8, TZ + 5.5), "arnulf": (-6.0, TZ + 4.0),
          "spoletoDuke": (3.0, TZ + 6.2), "spoletoKid": (1.4, TZ + 9.0), "boniface": (-0.8, TZ + 5.5),
          "philip": (-6.0, TZ + 4.0), "lawyer": (3.0, TZ + 6.2), "kingBulgaria": (1.4, TZ + 9.0)},
    "C": {"stephen": (CX + 1.2, 0.9), "guard": (CX - 1.0, 0.4), "deacon": (CX + 0.9, -1.9),
          "cardinal": (CX - 1.0, 0.4), "formosus": (CX + 1.2, 0.9), "monk": (CX + 0.9, -1.9),
          "sergius": (CX + 1.2, 0.9), "theodore": (CX - 1.0, 0.4), "john": (CX + 0.9, -1.9),
          "oldPope": (CX + 1.2, 0.9), "arnulf": (CX - 1.0, 0.4), "spoletoDuke": (CX + 0.9, -1.9),
          "spoletoKid": (CX - 1.0, 0.4), "boniface": (CX + 1.2, 0.9), "philip": (CX - 1.0, 0.4),
          "lawyer": (CX + 0.9, -1.9), "fisherman": (CX + 1.2, 0.9), "kingBulgaria": (CX - 1.0, 0.4)},
    "B": {"formosus": (BX - 1.6, -0.4), "stephen": (BX + 1.6, 0.0), "cardinal": (BX - 2.6, 1.2),
          "deacon": (BX + 0.2, -1.4), "boniface": (BX + 1.8, -0.6), "monk": (BX - 2.2, 0.8),
          "sergius": (BX + 2.2, 0.8), "guard": (BX - 2.8, 1.6), "theodore": (BX - 1.0, 0.6),
          "john": (BX + 1.2, 1.0), "oldPope": (BX - 2.0, -0.8), "arnulf": (BX + 2.4, 0.2),
          "spoletoDuke": (BX + 1.0, 1.4), "spoletoKid": (BX - 1.2, 1.6), "philip": (BX + 2.6, -0.2),
          "lawyer": (BX - 0.6, 1.8), "fisherman": (BX + 0.6, 1.6), "kingBulgaria": (BX - 2.4, -1.0)},
}

def mark_for(s, who, j):
    m = ROLE_MARK[s].get(who)
    if m:
        # nudge the second and third figure so two characters never share a mark
        return (m[0] + (0.0 if j == 0 else (0.9 if j == 1 else -0.9)), m[1] + (0.0 if j == 0 else 0.5 * j))
    return MARKS[s][j % len(MARKS[s])]
