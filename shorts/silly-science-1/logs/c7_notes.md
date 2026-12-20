# C7 notes: silly-science-1 animation (rows 1-31), cloud build 2026-12-20

Owner's words for C7 (lockstep O30): "I approve production_sheet.md with four changes, plus the crowd (N-crowd), the rope change (N-rope), the new props and the new faces."
Changes 1-4 are O31-O34; the row-20 hold is O35 (RULES.md).

## What is built
- story.ts: the pure timeline (beats from words_en.json), the haul motion (stand still, glide 0.075 m/f, coast to a stop on "pull" f1727),
  the mound (grows rows 14-17, sinks under the glide), the wave (grows f1457-1528 against the runner nose, slumps), ropes, crowd slots,
  thin-rope line (27 people), the finale marks, the loop reset (match cut at f2022 back to frame 0's state).
- acting7.ts: every character's pose as a pure function of the frame (29 people + donkey), faces per beat, the jug, bowl, reed, scroll,
  collar, flag, sweat drop; contacts computed from the objects' shapes (handsTo + reach rule).
- ropes7.ts / props7.ts: ropes draped over floor, mound and wave; the props drawn from the acting's numbers.
- preview.ts: a C7-only preview camera for judging the acting (NOT the C8 camera; C8 designs cuts, framing, O25-O29).

## Measured (logs/c7_checks.txt, RESULT: PASS, all 2030 frames)
O31 laugh, O33 glide 8.30 m, O34 wave 2.2 x runner, O35 longest freeze 20 f, hands <= 1.4 cm, feet 0.0 cm sink / <= 1.9 cm float,
lying heads >= 1.25 m apart, torso lean <= 0.29 rad outside the falls. Approved stills byte-identical: logs/c7_set_identity.txt
(C5 set f0 b52e97c1..., C6 cast f0 cef6d7cd...).

## Known limits (honest)
- NOT measured yet: bodies against the sledge/mound/wave/each other while moving; the donkey sit pose's hooves and tail; ropes vs bodies.
- Hidden windows W1 (f1290-1312) and W2 (f1810-1827) jump marks and props: C8 must cut away from them.
- The preview camera still has foreground clutter at some beats (rows 7-9 reed tuft, row 25 the walking line in front of Bek's castle);
  the owner's O25-O28 foreground rules are applied at C8 with the real camera.
- Row 25 (Bek's castle) is partly hidden by the walking line from the -z side; C8 needs a high or +x framing for it.
- The glide's speed reads by the set passing a panning camera; at C8 the real camera must keep that (O33 "things pass the camera").
- Render cost: 540x960 stills with 29 characters about 8 s each; a 1080 still about 7.5 s here.

## Builder's deviations: RULES.md "C7 DEVIATIONS" C7-1..C7-9.
