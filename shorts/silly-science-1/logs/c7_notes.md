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


## Round 1 fixes (C7 review round 1, FAIL) -> what changed, how it is measured
| Fault | Fix | Check (logs/c7_checks_r2.txt) |
|---|---|---|
| 1 Tamu inside the mound f840-1289 | two-step side-step at f800 to (-2.75, 1.25), feet on the drawn ground (C7-10) | CHECK-C7 bodies: deepest joint 2.1 cm (<= 3) |
| 2 one-frame pops | eased only around drawn-joint jumps (C7-11); Haru's turn the short way; Bek's hands keep their sides; free hands follow the body; poles for the windmill, the laugh point and Haru's hands on hips | CHECK-C7 pops: 0 joint-frames over the limit (was 196 when the check was first written) |
| 3 jug on his cap (row 4) | jug body beside the face, lip at the drawn mouth | CHECK-C7 jug at mouth: 0.0 cm, 0 px |
| 4 Haru one arm, scroll peg | scroll tucked at the belt, both arms free; akimbo poles | CHECK-C7 sweat + Haru arms: lower hand 1.86 m (f690), 1.81 m (f760) |
| 5 sweat hidden | on the camera side of the head (needs the camera, now passed in) | sweat behind the head on 0 frames |
| 6 strain read as a laugh | STRAIN face: line eyes, wavy mouth, brows down | still f1100 |
| 7 nothing passes the camera in the glide | NOT DONE: needs the owner's word for new roadside props | - |
| 8 checks | pops, bodies, glide spine, wave surface, laugh faces + pointing, K1 faces, jug at mouth, sweat + arms; OPEN lines now fail RESULT unless they are C8 items | RESULT: PASS |

Honest limits: the new checks were written against the code after the first round-1 edits, so "fails before" is shown on that
code (pops 196, K1 2 actors, sweat 37 f, travel 4.05 m in the wrong window, contact 23 cm on the thick rope), not on commit a83d63e.
The preview camera does not show the haulers in the glide (f1410, f1440) or Haru in f1270: those framings are C8 work.
Identity: DesertSet f0 b52e97c1..., DesertCast f0 cef6d7cd... (re-rendered after the fixes, both match).
