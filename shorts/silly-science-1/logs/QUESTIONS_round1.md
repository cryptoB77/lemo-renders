# silly-science-1: questions for the owner (C8, after reviewer round 2), 2026-12-23

Reviewer round 2 (the last): **PASS WITH CONDITIONS**. Full report: logs/c8_review_round2.md.
Everything below needs your word, because each one touches closed C7 work or a rule.
Write your answers in shorts/silly-science-1/ANSWERS.md (Q1: A, and so on), push, then type "go".

---

## Q1. Glide, rows 22-23 (0:43.8-0:48.6): the camera side
Reviewer must-fix C1 and C2:
- C1: the statue is off screen on "glided" (f1391-1415).
- C2: in row 22 (f1313-1366), Tamu is half hidden behind the red-cap hauler.

On the side the camera uses now (-z), the red-cap hauler always stands between the lens and Tamu. Making Tamu clear and big pushes the statue out of frame.

I tested a camera that rides with the line and keeps the statue in frame. Tamu is behind the red cap in almost every frame, so it doesn't work: see `stills/c8q/q1_zminus_tamu_blocked_or_no_statue.png`. The current version (Tamu clear on the wink, statue missing) is in `stills/c8q/q1_current_glide_strip.png`.

On the other side (+z), Tamu is nearest the lens, the haulers are behind him, and the statue shows behind them. That is your original order, and it measures Tamu at about 115 px with the statue in frame.

The +z side has two catches:
- **The markers:** the stakes and jars stand on the -z road edge. From +z they would sit behind the line, small and blocked, so your phone-size rule O44 would fail.
- **The crossing:** the wave close-ups (f1500-1546) are on -z, so the camera would have to cross the haul ropes to get there.

| Option | What changes | Risk |
|---|---|---|
| **A (recommended)** | Camera on +z for rows 22-25. Move the 5 stakes and 2 jars to the +z road edge (same sizes, same spacing). Re-shoot the wave close-ups from +z (camera only). | A C7 prop move. Your approved stills don't change (the markers appear only in the film). |
| B | Keep the camera as now. | C1 and C2 stay open: no statue on "glided", Tamu partly hidden in row 22. |
| C | Add an 18th cut at about f1384 (from row 22 on +z to the glide on -z). | Raises the cut limit again. The statue on "glided" is still hard to get on -z. |

## Q2. Opening wet patch, rows 1-2 (f0-45)
Your note 1 asks for "a dark wet patch". Reviewer C3: there is no dark patch at f0-15. It fades in over f20-45 as a hard-edged sheet, and the spot where the stream lands gets brighter (luma 178 at f0, 220 at f60), because the sun reflects off it. Stills: `stills/c8q/q2_pour_f0000.png`, `stills/c8q/q2_pour_f0045.png`.

| Option | What changes |
|---|---|
| **A (recommended)** | C7 change: the patch is dark (wet sand, about 40 % darker, not shiny), present from f0, grows under the stream with a soft edge. The loop frames f2022-2029 get the same patch, so the loop stays clean. |
| B | Camera only: move the opening camera off the sun line so the patch reads darker. It still appears late (f20-45). |

## Q3. Tamu's wink on "glided" (f1403)
The reviewer says Tamu's wink face is the same closed-eye face the red-cap hauler beside him wears, so it doesn't read as *his* wink. That face was approved at C7. Still: `stills/c8q/q3_wink_f1404.png`.

| Option | What changes |
|---|---|
| **A (recommended)** | C7 change: a one-eye wink for Tamu only (one eye closed, one open, a small smile), f1398-1410. |
| B | Keep it as approved. |

## Q4. Colour target on the wide shots (not waived)
Your C6 target (lower 60 % at most 80 % orange-brown, at least 8 % green) fails on 11 of the 12 wides: 83-96 % orange-brown, and 0-2 % green on ten of them. Only f269 passes (74.4 %, but 6.1 % green). Numbers: `logs/c8r1fix_colour_540.txt`.

Rule O28 says no added clutter, and the grade is off the table. So passing needs new dressing in frame.

| Option | What changes |
|---|---|
| **A (recommended)** | Waive the colour target for this film's wide shots. The desert stays mostly sand; colour comes from the cast, sky and props. |
| B | Approve specific green dressing (for example palm clumps and green cloth at the far road edge, out of the lower-centre). This costs a re-check of every shot. |

---

## Not questions (for your information)
- **Fixed, round 2:** the haul shots, the laugh, the statue front, the bowl above the caption band, the soup stirring, the donkey eye-roll, the gasp cut, and 17 cuts.
- **Should-fix items** (I'll do these as camera choices after your answers, then show them):
  - the donkey's head is cut at the edge (f800-833, and f1094-1101);
  - a purple hauler's head sits on the laugh-shot edge;
  - a lying face sits in the caption band (f1196-1215);
  - the sandcastle top sits in the caption band (f1593-1607);
  - back-turned extras (f1560-1600, f1829-1895);
  - the statue is seen from behind in S8;
  - the flag landing reads weakly.
- **The video renderer crashes here for lack of memory**, even at concurrency 1. Single stills work. I'll find the cause before the C9 test render.
