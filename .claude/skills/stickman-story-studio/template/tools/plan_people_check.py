#!/usr/bin/env python3
"""Does the STORY place a person in every shot whose PLAN names one?

Why this exists (2026-12-23). tools/visibility_check.py answers "is the subject the story placed
inside the frustum". When the story placed NOBODY it falls back to the prop anchor, and the prop
anchor is emitted at the look point in every single shot, so a shot with no people always passed.
The check was circular: it asked the story about the story. An independent reviewer found seven
shots where the plan names a person and the still contains none (39, 91, 103, 112, 146, 177, 193).

This test reads plan.json's ACTION column with its OWN vocabulary - deliberately not mkstory's
ALIAS table - and fails when the plan names a human and web/story.js places no actor.

Usage: python3 -I tools/plan_people_check.py web/story.js
Exit 1 if any shot fails.
"""
import json, re, sys, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
story = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "web", "story.js")).read()
rows = json.load(open(os.path.join(HERE, "plan.json")))
try:
    sys.path.insert(0, os.path.join(HERE, "tools"))
    from cards import INSERT_SHOTS, PORTRAIT_SHOTS
except Exception:
    INSERT_SHOTS, PORTRAIT_SHOTS = set(), set()

# An independent vocabulary of words that put a HUMAN on screen. Written from the action column, not
# copied from the generator, so a hole in the generator cannot hide itself here.
HUMAN = re.compile(
    r"\b(stephen|formosus|sergius|arnulf|theodore|boniface|philip|john|deacon|guard|guards|cardinal|"
    r"cardinals|bishop|bishops|priest|priests|monk|monks|councillor|councillors|council|clerk|lawyer|"
    r"duke|king|emperor|pope|popes|crowd|citizens|pilgrim|scholar|soldier|soldiers|builder|builders|"
    r"fisherman|boy|son|child|figure|figures|silhouette|silhouettes|man|men|he|she|his|her|him|they|"
    r"their|hands|head|face|grin|smile|cowers|glare|gasps|cheers|bows|kneel|kneeling|shakes hands)\b",
    re.I)
# Words that make the human a DRAWING or a SHADOW, not a body the engine must place.
NOT_A_BODY = re.compile(r"portrait|chalk (drawing|figure|tally|formosus|stephen)|tally marks|icon|"
                        r"shadow of|wall shadow|shadows only|silhouettes? (glare|behind)|"
                        r"scale reference|tiny popes", re.I)
# Words printed ON SCREEN are written in CAPS in the action column; character names are Title Case.
# Without stripping them, "A DEAD MAN ON TRIAL" and "NEVER A RIGHTFUL POPE" read as people.
CAPS = re.compile(r"\b[A-Z][A-Z0-9]+\b")

i = story.index("export const SHOTS = [")
blocks = re.findall(r"\n  // *(\d+) [^\n]*\n(.*?)(?=\n  // *\d+ |\n\];)", story[i:], re.S)
placed = {}
for n, b in blocks:
    m = re.search(r"people: \(f\) => \[(.*?)\]\s*,?\s*(?:\n|fx:)", b, re.S)
    body = m.group(1) if m else ""
    placed[int(n)] = len(re.findall(r'(?:P|walker|dead)\(f, "', body))

fails, soft = [], []
for r in rows:
    n = r["n"]
    if n in INSERT_SHOTS:                      # the viewer sees a standalone insert clip here
        continue
    act = CAPS.sub(" ", r["act"])
    if not HUMAN.search(act):
        continue
    if NOT_A_BODY.search(act) and n in PORTRAIT_SHOTS:
        continue
    if placed.get(n, 0) == 0:
        # An insert close-up is about its object by construction (the plan's camera column says
        # "macro on the stamp", "start on the sleeve"): a person named as the grammatical subject
        # there is the hand doing it, not a body the lens can hold at 1.5 m.
        drawing = bool(NOT_A_BODY.search(act)) or r["cam"].lower().startswith("insert close-up")
        (soft if drawing else fails).append((n, r["cam"].split(":")[0], act[:72]))

print("shots whose PLAN names a human      : %d" % sum(
    1 for r in rows if r["n"] not in INSERT_SHOTS and HUMAN.search(CAPS.sub(" ", r["act"]))))
print("of those, shots with NO actor placed: %d hard, %d drawing/shadow" % (len(fails), len(soft)))
for n, c, a in fails:
    print("   FAIL shot %-4d %-22s %s" % (n, c, a))
for n, c, a in soft:
    print("   ok   shot %-4d %-22s %s   (drawing or shadow, no body needed)" % (n, c, a))
print("PLAN-PEOPLE: " + ("PASS" if not fails else "FAIL"))
sys.exit(1 if fails else 0)
