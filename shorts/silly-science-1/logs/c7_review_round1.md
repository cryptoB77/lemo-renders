# C7 review, round 1 - silly-science-1 (character animation, rows 1-31)

Independent reviewer, 2026-12-20. I did not build this. No project file was edited; my scratch files are in `out/rev/`.

**VERDICT: FAIL** - 7 picture faults and 1 check fault must be fixed before C8. The four owner changes are mostly there (O31, O32, O34 met; O33 partly; O35 not shown).

Frames are film frames at 30 fps. "Preview" = composition DesertActing (preview.ts). "Own camera" = the same world through a scratch camera of mine (out/rev/revcam.ts), used where the preview did not show the subject of the beat.

---

## 1. Owner rules O31-O35

| Rule | Result | Evidence |
|---|---|---|
| O31 row 6 laugh | **MET** | Still f416 and my wide render f417: haulers laugh with open mouths, arc eyes, right arms point at Tamu, bodies bounce (5 cm); Tamu line eyes, line mouth. Numbers: all six haulers and Bek wear the laugh mouth f400-428 (crew6 too: the check text "crew6 smirks" is wrong). Haru's glare starts f430, after the peak. Note: Bek is outside the preview frame at f416; I confirmed him only by numbers (laugh mouth, left hand towards Tamu). |
| O32 statue on "statue" | **MET on the preview** | Still f268: the statue fills the frame, Haru and Bek beside it. The scroll opens f280-292. The real check is C8's. |
| O33 row 23 glide | **PARTLY MET** | Travel: 2.6 m inside the sentence (f1384-1424), 5.06 m by f1457, 8.30 m by f1520. Relaxed haulers: met (own render f1410: upright, smiling, one hand on the rope, walking). **Not met: "things passing the camera".** There is no set object beside the road at x < -6.1 (tufts: none; palms at x +34 and +41; baskets, papyrus, jars all near the start). The sledge glides from x -2.3 to -18.8 through empty sand (stills f1405, f1440). Also the row-15 "strain" it should contrast with reads as laughing (MUST-FIX 6). |
| O34 row 24 wave | **MET** | Preview f1470, f1495, f1520: a pile sits across the front of the runners, moves with the sledge and grows to 56 cm (2.2 x the runner), 2.1 m wide. Readable in the low close shot. Its look is a SHOULD-FIX (flat-topped smooth disc). |
| O35 row 20 hold | **NOT SHOWN** | The crew lie flat from f1193 to f1289 (97 frames), not 20. They do move a little (f1210 vs f1222: 1.1 % of the pixels change). The check only proves that no joint stays within 2 mm for more than 20 frames, which a motion nobody can see also passes. Whether the owner means "20 frames on screen" is his call (list 4); if so it is a C8 cut plus a C8 check. |

---

## 2. MUST-FIX

1. **Tamu stands inside the sand mountain, rows 15-21 (f840-1289).**
   Where: Tamu's mark (-2.9, 0.5) in layout.ts / acting7.ts `tamuSpot`; mound footprint x -5.35..-2.35, |z| < 0.7 (layout.ts `MOUND`).
   Why: his ankles and knees are up to 52 cm under the mound surface (my probe, deepest at f1239). Own render f1150: only his head shows over the dome. checks.ts already prints "OPEN C7 CS7 marks inside the full mound footprint: tamu" and still ends RESULT: PASS.
   Verify: no body point of any actor more than 3 cm under `moundSurface`/`waveSurface` on f780-1414; make that a scored check; re-render f1150 from my camera.

2. **One-frame pops (a body or hand jumps in a single frame).** My probe (`out/rev/probe.ts`, joint moves over 0.20 m per frame):
   - f1349 Tamu grabs the thin rope: hips drop 0.47 m, hand 0.81 m in one frame; preview f1349 shows him ducked and faceless. Then every hauler in turn, f1351-1399 (crew1 f1351: hips 0.58 m, hand 0.78 m) - a ripple of 26 glitch frames under "took a thinner rope" and "The statue glided".
   - f1558 Bek lunges to the castle: hips 0.57 m, right hand 1.09 m; f1610 right hand 0.79 m back.
   - f273 and f390 Haru's right hand to and from the scroll: 0.82 m and 0.80 m (f273 is 5 frames after "statue").
   - f585 and f607 Haru's step starts and ends: knee 0.66 m, ankle 0.43 m.
   - f250 Tamu's jug from belly to hip: jug 0.49 m, hand 0.39 m.
   - f1842 the bowl hand-over: Tamu's hands 0.40/0.43 m, Bek's 0.47/0.51 m (the row-28 contact beat, a close shot).
   - f1729 and f1752 Tamu's hand 0.45 and 0.58 m; f1739 26 haulers let go, hands up to 0.63 m.
   Where: acting7.ts `handsTo` (the reach rule C7-3 moves the hips the same frame a target switches on), the holder switches in `jug`/`bowl`/`thinHeld`, and the stance-to-`stepWalk` switch in `haruPose`.
   Why: the brief's "does anything pop".
   Verify: a new check "no joint moves more than 0.20 m in one frame (0.30 m for a swinging foot or knee)" outside the falls f1189-1207, the snap frame, W1, W2 and the reset; my probe prints nothing for those frames.

3. **Row 4, "Tamu licked the empty jug": the jug is not at his mouth.**
   Where: f205-226, acting7.ts `jug()` (the `atMouth` branch) and `tamuMouth`.
   Why: preview f210 (crop in out/rev/m6.png): the jug sits on his cap and forehead, the mouth is open and uncovered below it, so it reads as a jug worn as a hat. The tongue face reads as an open smile. The sheet asks for "jug lip at the mouth, 0 gap".
   Verify: re-render f210; the lip covers or touches the mouth in the picture. Add a check on the lip and mouth points as projected by the camera, not only in the formula.

4. **Boss Haru's left arm is pinned to the rolled scroll for rows 6-21, and the scroll is drawn as a brown peg under his body.**
   Where: acting7.ts `haruPose`, last line `return handsTo(p, k, null, sc0.a)` (every frame the scroll is not open); `scroll()` hip position.
   Why: his left hand is at (2.45, 0.62, 1.60) at f690, f760 and f1281. So row 12 "both hands up and out" has one arm (f690), row 14's double flex has one arm (f760), row 10 "hands on hips" one. A brown stub shows between his legs in f600-1289 (crops in m6.png). Row 11's raised hand is not visible in the f635 key beat either.
   Verify: stills f635, f690, f760: two arms as the sheet says, the raised hand clear of the head; left hand y >= 1.4 m at f690 and f760; no scroll after f390 (or tucked where it reads as a scroll).

5. **Row 21: the sweat drop cannot be seen.**
   Where: acting7.ts `sweat()` puts it at head z + 0.27; Haru faces -z, so the drop is on the far side of his head.
   Why: own render f1281 from his face side shows no drop.
   Verify: a still at f1270 from the side his face is on shows the drop on his temple.

6. **The "strain" face reads as laughing (rows 14-16, f872-1139; Haru's flex f751-797).**
   Where: acting7.ts `STRAIN` (line eyes + "teeth" mouth).
   Why: still f1100 (crop out/rev/m7.png): every hauler has squinted eyes and a wide toothy smile. Row 16 asks for "red-faced strain". It also removes the contrast the owner asked for in change 3 (relaxed in row 23 against strain in row 15); the lean is only 0.17 rad.
   Verify: re-render f1100 and f1410 side by side; the two must read as opposite moods at 540x960.

7. **O33: nothing passes the camera during the glide.**
   Where: the road from x -7 to -20 (story.ts / the set dressing); stills f1405, f1440.
   Why: owner change 3 asks for "things passing the camera so the speed reads". The world has nothing there to pass, so C8 cannot deliver it.
   Verify: objects on both sides of the road every few metres over x -20..-7, clear of the sledge (|z| > 1.5 m) and of the walkers; two frames 20 apart from a tracking camera show them shift clearly. New props need the owner's word (list 4).

8. **Checks that pass while the picture is wrong (K13).** Fix in checks.ts:
   - OPEN lines do not affect RESULT (fault 1 was printed and passed).
   - No pop check (fault 2).
   - CHECK-C7 hands only sees hands placed through `handsTo`. The thick-rope hands of rows 15-19 use another path and are not measured, though the ledger says "ropes". My quick measure gave about 20 cm against `ropeHands`, but still f1100 shows the hands on the rope, so my number is unconfirmed; the check must settle it.
   - CHECK-C7 glide: the lean it compares is hard-coded [0, 0] in `linePose`, so "0.000 rad" proves nothing; the window is labelled row 23 but runs to f1520.
   - CHECK-C7 wave compares the formula with itself (back edge = nose + 6 cm by definition).
   - CHECK-C7 still: 2 mm threshold, and it does not measure how long the crew lie (O35).
   - CHECK-C7 laugh: exempts crew6 for no reason; does not test the pointing hand or that the faces can be seen.
   - Nothing checks a face against a camera (K1); nothing checks the jug lip at the mouth, the sweat drop, Haru's two arms.
   Verify: each new check fails on today's code and passes after the fix.

---

## 3. SHOULD-FIX

- f1140 the snap: 26 actors' hands jump 0.8-1.0 m in one frame; give the release 2-3 frames.
- f1730-1731: all 27 walkers' last step moves 0.36 m a frame.
- The gold collar vanishes at W2 (f1810): the donkey wears it from f821, then has none in rows 30-31 (still f1945).
- Lying extras: right hands 2-6 cm under the floor at f1230 (xp4-xm9).
- The wave is a smooth flat-topped disc in the sand's own colour, with the thin rope kinked across it; a crest or loose grains would make it read as piling sand.
- Row 25: Bek's leg stretches long and wavy when the reach rule moves his hips (preview f1596); the castle is hidden by the walking line from -z (builder's own note).
- Row 23 wink: both eyes shut for 10 frames reads as a blink. Row 20: ring eyes, not X eyes.
- The flag is tiny (a speck at f1225) and sits in the donkey's mouth from frame 0 for 35 s.
- Tamu's cap hides his face from a camera more than about 25 degrees above him (preview f1844, f1880; from 0.5 m up, own render f1851, both faces and the bowl contact read well). A C8 constraint.
- The preview does not show the subject of rows 2, 21 and 23 (crew gasp, Haru and the statue, the haulers), and row 6 leaves Bek out of frame. I checked those with my own cameras: row 2 f118 good (chain gasp, crew6 unimpressed), row 23 f1410 good.
- A large flat green block fills the lower left of the preview in rows 10-13 (f585-745).
- Not measured (the builder says so): bodies against the sledge, ropes and each other in motion; lying bodies against the broken rope (f1225: one hauler looks to lie across the near rope); the donkey's sit pose. K8 for the new decals (soup disc 1.3 cm over the road, wet strips).

---

## 4. Needs the owner's decision

1. **C7-1 hidden windows** (f1290-1312, f1810-1827): two forced cutaways for C8. Inside them the fallen crew are standing in a line with no get-up, Bek moves 20 m, the donkey 17.8 m, Haru 27 m, berm 2 and a rope coil leave the road, wet strips appear.
2. **C7-8 faces**: the approved X eyes were not built (ring eyes instead); the wink is two shut eyes; the tongue face reads as a smile.
3. **C7-4**: row 27's over-pour is in front of Tamu on the camera side, not "at the side".
4. **O35**: does "at most 20 frames" mean the time the lying crew are on screen (the world holds them 97 frames), or only "never frozen"?
5. **O33**: new roadside objects for the speed (which ones); and is 2.6 m inside the sentence, 5.06 m by the next sentence, the "clear 5 m" he meant.
6. **Not in the builder's list**: the donkey's mark moved from the approved (3.3, -3.6) to (-3.6, 2.55) with a flag in its mouth from frame 0; the loop is a hard cut at f2022 (the last 8 frames replay the 8 frames before frame 0; f2029 to f0 is continuous, worst joint 3 cm).

Acceptable without his word: C7-2 (face cheat), C7-5, C7-6, C7-7, C7-9 (the falls, already in the approved sheet). C7-3 (reach rule) is acceptable once fault 2 is fixed.

---

## 5. Rows 1-31 in short

OK as built: 1, 2, 3 (patch gone by f172), 5, 6, 7-9 (reed stir, point, taste), 17-20 (flag, sit, snap, fall), 22 (apart from the pops), 23 acting, 24, 26 (wave at camera f1680-1722), 27 (stream lands in the puddle, reed in it), 28-29 faces, 30-31 (jug to the muzzle), loop.
Faulty: 4 (fault 3), 10-14 (fault 4), 14-16 (fault 6), 15-21 Tamu (fault 1), 21 (fault 5), 22/25/28 (fault 2), 23 speed cue (fault 7).

Kit rules: K5 no text seen in any frame. K7 contacts come from numbers, with the gaps in fault 8. K1: no face from behind found on a beat that needs one, except the pop frame f1349 and the high-camera cap issue above.

---

## 6. What I verified myself

- Re-ran the checks (`esbuild checks.ts` -> `node out/checks_rev.cjs`): output identical to logs/c7_checks.txt, RESULT: PASS.
- Approved stills: rendered DesertSet and DesertCast f0 at 1080x1920; sha256 b52e97c1... and cef6d7cd... match stills/c5_set and stills/c6_cast_f0. (This covers the old compositions only; the animated film's frame 0 is a different picture by design.)
- Read production_sheet.md, RULES.md, story.ts, acting7.ts, ropes7.ts, preview.ts, Desert.tsx, the C7 block of checks.ts.
- Looked at the three contact sheets and the eight 1080 stills.
- Probes `out/rev/probe.ts`, `out/rev/probe2.ts`: per-frame joint and prop jumps on all 2030 frames including the wrap; body points under the mound and wave; lying bodies at f1230; the route's set dressing; thick-rope hands; jug, scroll and sweat positions.
- 21 renders at 540x960 (out/rev/): preview f172, 210, 690, 760, 1210, 1222, 1340, 1349, 1470, 1495, 1596; own cameras f118, 417, 1150, 1281, 1410, 1851; placeholder orbit f0, f118; plus the two identity stills. Montages m1-m8.png.
- Not checked: sound, captions, the C8 camera, render cost.
