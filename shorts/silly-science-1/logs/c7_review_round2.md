# C7 review, round 2 (last round) - silly-science-1 (animation, rows 1-31)

Independent reviewer, 2026-12-23. I did not build this. No source file was edited.
Frames are film frames at 30 fps. "Preview" = composition DesertActing (preview.ts), which is NOT the C8 camera.

**VERDICT: PASS WITH CONDITIONS** - not a clean pass. The structure is sound: the owner's four sheet changes are in,
the pops, the mound, the strain face and the glide markers are fixed. But one round-1 must-fix is still not in the
picture (the sweat drop), two are only partly there (jug at the mouth, Haru's raised hand), and I found three new
faults (two missing gags, one foot-skate caused by the pop fix). All six are small and local. C8 may start, but no
C8 shot on rows 4, 9, 11, 13, 21, 23 (Tamu's feet) or 26 is final until conditions 1-7 are closed with RENDERED stills.
If the process allows no pass while a round-1 must-fix is open, read this as FAIL on round-1 fault 5.

## 1. Owner's sheet changes (C7 part)

| Rule | Result | Evidence |
|---|---|---|
| O31 row 6 laugh | met | sheet A f416 and my wide render f415: open laugh mouths, arc eyes, arms point at Tamu, Tamu deadpan |
| O32 statue on "statue" | met on the preview | f270, my f273: statue fills the frame. The real check is C8's |
| O33 row 23 glide | met for C7 | 2.59 m in the sentence, 5.06 m by f1457 (my probe = the check). My side renders f1410, f1440: haulers upright, arc eyes, walking; against f1100: chevron eyes, wavy mouth, lean. Stakes and a jar are on the road edge (O39). Speed read is C8's (O43) |
| O34 row 24 wave | met | f1495: the pile sits across the runner front; check: grows to 56 cm |
| O35 row 20 hold | met for C7 | no joint frozen over 20 f; the six breathe/twitch 4-6 cm. "20 f on screen" is C8's (O41) |

## 2. Round-1 MUST-FIX items

| # | Round-1 fault | Status | Evidence |
|---|---|---|---|
| 1 | Tamu inside the mound | **fixed** | my render f1150 from his side: he stands beside the dome, whole head clear; check 2.1 cm |
| 2 | One-frame pops | **fixed** (one side effect: new fault 6) | my own probe, camera passed in, all 2030 frames: no joint over 0.20 m (0.30 m legs) a frame; largest 24 cm on walking knees. Jug and bowl: no jump over 20 cm. Stills f1349-1360, f1558-1596, f1830-1846, f586-590, f197-248 show no broken pose |
| 3 | Row 4 jug not at the mouth | **partly** | my 1080 render f210: the jug is no longer a hat, but it sits beside his cheek and ear. Its rim is about 60 px (of 1080) from the drawn mouth; mouth and tongue are uncovered. It reads as a jug held to the ear. The check says "0 px" |
| 4 | Haru's pinned arm, scroll peg | **partly** | f690 and f760: two arms, fixed. f635 (row 11): NO raised hand in the picture, from the preview or from my straight-on camera; the arm goes up behind the head. f725 (row 13): only a ball on top of the head. The scroll at the belt still reads as a brown peg by his leg (f586-f2015) |
| 5 | Row 21 sweat drop not seen | **not fixed** | my close renders f1255, f1270, f1285 from two sides of his face: no drop. It is a 3.5 cm ball placed 0.20 m from the head centre, inside Haru's head (size 1.3). Test in my scratch copy only: at 0.45 m it shows, half clipped. The check passes on a dot product |
| 6 | Strain read as laughing | **fixed** | f1100: chevron eyes, wavy mouth, brows down, leaning; opposite mood to f1410 |
| 7 | Nothing passes the camera | **fixed for C7** | 5 stakes + 2 jars built (stills/c7f7, CHECK-O39). They are 1-2 px in the far preview; the owner moved the speed read to C8 (O43) |
| 8 | Checks pass while the picture is wrong | **partly** | pops, bodies, spine lean, wave surface, laugh faces, K1 added and sound. But the jug, sweat and arm checks pass on pictures that are wrong (3, 4, 5), and nothing checks rows 9 and 26 or foot slide |

## 3. MUST-FIX (conditions; each closed by a rendered still, not by a formula)

1. **Row 21 sweat drop is invisible** - f1244-1289 (0:41.5-0:43.0). acting7.ts `sweat()`, props7.ts line 120.
   Change: put the drop outside the head's surface on the camera side (at least head radius + drop size from the centre, or
   drawn over the head), and large enough to read (>= 12 px tall at 540x960 in a medium shot).
   Stays fixed: timing (in f1244-1252, slides f1252-1288), Haru's blank face and pose.
   Verify: still f1270 from his face side shows the drop on his temple; the check tests "outside the head", not a dot product.
2. **Row 11 raised finger hidden; row 13 pointing arm hidden** - f626-641 (0:20.9-0:21.4), f709-729 (0:23.6-0:24.3). `haruPose`.
   Change: the raised hand goes up beside the head, at least a hand's width clear of the head outline as the camera
   sees it, forearm visible. Stays fixed: two free arms at f690 and f760, mouths, the step.
   Verify: stills f635 and f725; add f635 and f725 to the arms check, measured in the camera's view.
3. **Row 4 lick: the jug rim is not at the mouth in the picture** - f205-226 (0:06.8-0:07.5). `jug()` atMouth, `tamuMouth`.
   Change: the rim overlaps the DRAWN mouth (jug tipped up in front of the lower face), tongue at the rim. `tamuMouth`
   is likely not where the face layer draws the mouth; measure against the drawn one.
   Stays fixed: hold length, both hands on the jug, no pop at f197-205 and f226-250. Verify: 1080 still f210.
4. **Row 26: nobody waves** - f1680-1722 (0:56.0-0:57.4). acting7.ts line 377 returns before the wave on line 378 runs;
   crew3's right hand stays at 0.66 m (my probe; my crop f1705 shows every hand on the rope).
   Change: raise crew3's free right hand before the `thinHeld` return. Stays fixed: the left hand on the rope, the walk.
   Verify: hand at 1.6 m or more on f1685-1718; still f1700.
5. **Row 9 tasting is not readable** - f542-566 (0:18.1-0:18.9). `reed()`, `bekPose`.
   My renders f552, f560: Bek squats (hand at 0.39 m) and the reed runs up BEHIND his body and head.
   Change: he stands; the reed tip is in front of his mouth on the camera side. Stays fixed: stir (row 7), point (row 8), mouths.
   Verify: still f560.
6. **Tamu's feet skate through the payoff** - f1395-1480 (0:46.5-0:49.3), rows 23-24. acting7.ts `eased` (C7-11).
   His supporting foot slides 4.3 cm a frame on average (max 8.3); the crew behind him 0.2. His normal walk trips the
   ease trigger (knee steps 23-24 cm > 0.8 x 30 cm), so 86 frames of his walk are averaged.
   Change: do not ease a regular walk cycle (trigger on real pops only), or hold the planted foot's x and z.
   Stays fixed: CHECK-C7 pops at 0. Verify: new check, supporting-foot slide <= 1 cm a frame mean and <= 4 cm max.
7. **Checks (K13)**: each of 1-6 gets a check that FAILS on today's code and passes after, and the stills named
   above go into stills/ with the log. The coordinator looks at them; the checks alone do not close an item.

## 4. SHOULD-FIX

- Row 27 f1790: faces are swapped against the sheet. Tamu wears the "O" face, Bek a smirk; the sheet gives Bek "O O".
- Row 5 f350: Bek's belly rub is one hand at the edge of his body; hard to see even close.
- Haru's tucked scroll reads as a brown peg from f390 to the end (also f1945, 1:04.8). Hide it after row 5.
- Smaller foot slides from the same easing: Haru's walk f1919-1933 (1:04.0-1:04.4) 1.8 cm a frame; the line's stop at
  f1733 moves a planted foot 10 cm in one frame; Tamu's side-step f794-827 1.8 cm a frame.
- Row 29 f1880: the bowl is in one hand, the sheet says both.
- Carried from round 1, not rebuilt: wave is a smooth flat disc; Bek's long wavy leg at the castle (f1596); the collar
  is gone after W2; lying extras' hands under the floor (not re-measured).
- PAUSED.md still says "paused until after 25 Dec"; RULES.md O40-O43 record owner answers dated 23 Dec. Update it.

## 5. C8 notes (not C7 failures)

- O43: the stakes are 26 cm tall. From 6 m (my f1410) they are still small; the camera must run low, 2-3 m from them.
- O42: cut away for all of W1 f1290-1312 and W2 f1810-1827. O41: the lying crew on screen 20 f at most.
- Conditions 1, 2, 3 and 5 depend on the camera (the props are placed towards it): re-render those stills with the C8 camera.
- Tamu's cap hides his face from a camera more than about 25 degrees above him (preview f1565, f1842).
- The preview does not show: the crew in row 2, Haru in rows 21 and 5 (tiny, the scroll is a speck), the haulers in row 23,
  Bek in row 6, the castle behind the walking line in row 25. All read well from my own cameras except as listed above.
- Foreground: the green block lower-left in rows 10-13; cut heads at f815; the donkey's back fills the lower frame in rows 28-29 (O25-O27).

## 6. What I did

- Read production_sheet.md, RULES.md, the round-1 review, c7_notes.md, c7_checks_f7.txt; looked at both c7r2 sheets and the glide sheet.
- Re-ran checks.ts: output identical to logs/c7_checks_f7.txt, RESULT: PASS (only OPEN line: the C8 placeholder camera).
- Own probes (scratch, esbuild): joint steps on every frame, prop jumps, jug/mouth and Haru's hands in the camera's
  view, sweat position, reed, crew3's hands in row 26, supporting-foot slide, lying movement.
- 67 own renders through a scratch COPY of the folder (preview camera and my own cameras): rows 1, 3-5, 6-14, 17-23, 25-31.
  Scratch files: /tmp/claude-0/s/739249193370/scratchpad/rev/ (probe.ts, ms/out/*.png). The renders used the repo's
  node_modules through a link, so webpack wrote its cache under node_modules/.cache; nothing else outside logs/ was written.
- Not checked: sound, captions, the C8 camera, video playback (stills and numbers only), rows 15-16 and 24 beyond the given stills.
