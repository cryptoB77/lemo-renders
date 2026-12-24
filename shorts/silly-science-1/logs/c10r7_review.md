# C10 round 7 - independent review (2026-12-24)

Reviewer did not build the changes. Judged from half-size stills only (the 6 supplied + 76 more rendered
to the scratchpad: f586-800 every 3-10 frames, laugh shot, S1b, S12, insert). Not judged: sound hits,
captions (the stills carry none), motion at full speed.

## 1. 0:20-0:26 (f585-799) - VERDICT: holds attention now, one hauler is badly placed

What changes on screen, by frame:
- f585-612 Haru steps in, hands on hips. f626-641 one arm up ("More men").
- f655-664 both arms up and out, mouth open; the step tighter lands about f660.
- f684 first hauler (purple) appears at the left edge; whole face by f692.
- f693 second hauler (red cap) at the left edge; whole by f704. Third (green) slides out from behind
  Haru's body at the right f690-700, no pop.
- f712-730 Haru points to the sky; the three stand smiling, small arm bob. f740-754 wind-up, f758+ flex,
  haulers put their fists up by their heads. f797 collar gone, face "O O". f800 cut to the donkey.

Something new at least every 2.5 s: YES. Longest gap between new beats is about 41 frames (1.4 s).
Haru alone lasts f585-683 (3.3 s) but with three arm beats in it; before, it was 7.1 s.

Haru biggest: YES, by far (haulers are about a quarter of his height on screen).
Haru's head and raised hands: whole and uncovered on every frame checked. The haulers are behind him.
Reads as "even more men": YES. They arrive on "more" (f685) and all three are in by "men!" (f699-704).
Push-in and step tighter: both still there.
Edge cuts: purple cut by the left edge about f684-692 (9 f), red cap about f693-704 (12 f). Both under 20.
Faces: all three face the camera, smiling, blinking. None back-turned. No pop-in seen (f658-661 checked).
Feet: on the sand, each with a shadow. No floating seen.
Frozen: no; weight shift and arm bob visible between frames.

Problems found:
- P1. The purple hauler (hc2) stops half behind Haru. From about f708 to f799 (3 s) Haru's body outline
  cuts through his face; from f760 only half a head and a strip of shirt show. He also overlaps the
  red-cap hauler (heads touch f698-712). So the frame reads as two men and a half, not three.
- P2. During the wind-up (f740-754) Haru's dark fist crosses the purple hauler's pale head. The fist is
  not covered, but it reads worse than against the sky. Goes away if P1 is fixed.
- P3. The green hauler (hc1) stands right in front of the papyrus tuft and behind the leek bundle:
  green shirt on green plant, legs partly hidden. Readable, but the weakest of the three.
- P4. Entry is a little late: the line starts f655, first hauler pixel f684. f655-683 is Haru alone.
  Acceptable because the two-arm raise covers it.
- P5. (Not from this round, flagging only.) At f797-799 the collar is off Haru but I could not see it
  in flight in any of the three frames before the cut. Worth one look at full speed.

## 2. Other changes of this round

- Insert cut-in f1537-1583: clean. f1536 is the last frame of the fast move, f1537 the dry grains with
  drops, wet lattice by f1560, held to f1582, f1583 Bek and the castle. No half-frames, no text.
  The wet state sits nearly still for about 25 frames (f1560-1582); fine for 1.5 s.
- Castle shot f1583-1621: unchanged shot. Note only: the haulers behind Bek show the backs of their
  heads and a purple figure is cut by the right edge at f1620. Not from this round.
- Laugh shot f379-446: the purple hauler is fully out of frame for the whole shot; red cap, Bek and the
  orange-haired hauler are whole on all 8 frames checked. Nothing broken.
- S1b f138-250: fine. The red-cap hauler's bandana just touches the right edge in the last frames
  (about f245-249), far under 20 frames.
- S12 swing f1882-1922: fine. The donkey enters from the right f1902-1908 (about 8 f cut). Tiny distant
  heads at the left edge at f1882 only.
- logs/c10r7_checks.txt: RESULT PASS, 19 cuts declared and measured. No check covers P1 (a hauler
  covered by Haru), so the PASS does not speak to it.

## 3. Overall: PASS WITH CONDITIONS

MUST-FIX
1. P1 - show the purple hauler's whole face. ANIMATION change (his end mark in acting7.ts HC, row 12
   only; camera cannot fix it). Options: (a) move hc2 to Haru's right side next to the green one, where
   there is free width; or (b) shift hc2 and hc0 about 0.4 m to screen-left. With (b) the red cap ends
   about 25 px (half-size) from the left edge, so re-check the edge after the push-in. After the change
   re-render f690, f712, f760, f799 and confirm three whole faces and no head overlap.

SHOULD-FIX
2. P4 - start the shuffle 10-15 frames earlier so the first face is whole by "more" (f685). Animation.
3. P3 - move the green hauler 0.3 m off the papyrus tuft, or pick a non-green design for him. Animation.
4. Add a line to the checks: every row-12 hauler's head at least 80 % uncovered from f705 to f799.
5. P5 - owner or builder looks once at f795-800 at full speed to confirm the collar is seen leaving.

No owner decision is needed for any item; all stay inside what ANSWERS round 7 already approved
(animation change in that shot only).

Review stills: /tmp/claude-0/s/739249193370/scratchpad/review_r7/ (sheets s1-s5, e1-e3, g1-g4, h1).
