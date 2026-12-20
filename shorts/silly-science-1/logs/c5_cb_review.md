# C5 INDEPENDENT REVIEW of the CB1 + CB2 fixes — silly-science-1
Reviewer: independent (did not build this; measured only, edited nothing). Date 2026-12-20.
Image judged: stills/c5_set_1080x1920.png (frame 0). I re-rendered frame 0 from the current code:
byte-identical to the delivered still, so the still really is the current code.

## VERDICT
- **CB1 shadow colour: CLOSED on the set still** (band and a* met on sand AND statue, by my own boxes).
  Two caveats: the shadows are rose-BROWN (hue 45-50 deg), not plum (hue 345 deg); and the sand
  mountain (not in the still) fails the same rule from f780 on (S1).
- **CB2 haul direction: CLOSED** (statue face, ropes, Tamu, wet patch and mound all at -x, by numbers).
  The ">= 4 cm of air" clause has ONE failure in frame: a haul rope runs through a basket rim (M1).
- MUST-FIX before the owner sees the still: **M1 only** (one line, 6 s re-render).

## 1. CB2 — numbers
| thing | number | source | direction |
|---|---|---|---|
| haul | dir -1, nose x = -2.30 | layout.ts:49 | -x |
| statue face | brow/nose/eyes at local x -0.11..-0.13, head centre +0.22; feet -1.02, lap -0.46 | set.ts:82, 93-99 | -x |
| thick ropes | tie (-2.20, 0.242, +-0.82) -> far end (-13.64, 0.92, +-1.722); length 11.53 m | layout.ts:61-67 | -x |
| Tamu's mark | (-2.9, 0.5): 0.60 m ahead of the nose | layout.ts:72 | -x |
| wet patch | x -4.15..-2.35, z -0.8..1.6: back edge 0.05 m ahead of the nose | layout.ts:69 | -x |
| mound | centre x -2.85 -> -3.85, back edge always 0.05 m ahead of the nose, max 1.35 m | layout.ts:52-58 | -x |
| mound mesh | unit hemisphere scaled (rx, ry, rz) at (x, ROAD.rise, z) = the checked ellipsoid | world.ts:79-81, 134-136 | same |

- I re-ran checks.ts myself: exit 0, output identical to logs/cb2_checks.txt, CHECK-HAUL PASS.
- CHECK-HAUL code (checks.ts:98-128): signs are right (backGap = +0.05 m). The clearance formula
  (checks.ts:116-119) is the distance ALONG THE RAY from the mound centre, not the shortest distance,
  so it reads slightly high: it reports 20.1 cm; my brute-force shortest distance is **19.4 cm**
  (f1140). Both far above 4 cm. Mound height 1.35 m agrees with the mesh.
- Weak points of the check:
  1. `faceOK` (checks.ts:104) compares two constants (STATUE_FACES vs HAUL.dir). It cannot fail if
     someone turns the statue in set.ts. True today (I read set.ts), but it measures nothing.
  2. Air is tested for rope-vs-mound ONLY. Not tested: rope vs baskets, mound vs Tamu's mark, mound
     vs the jug, mound vs the camera. Three of those fail or nearly fail (M1, S2).
### M1 (MUST-FIX) rope through a basket — K8, in frame at f0
Basket at (-3.81, -1.06) (world.ts:64), radius 0.235 m, rim top y 0.2775. The near haul rope passes
17.7 cm INSIDE its footprint; rope centre y 0.301, radius 0.055, so rope underside y 0.246:
**3.1 cm inside the rim** (needs +4 cm of air). Visible in the still at about x 950-1080, y 1500-1560:
the rope lies on the lid. It was there before the fix too (same in before_cb1_cb2_540x960.png), so the
fix did not cause it, but the ropes are now the checked item and this is the frame the owner judges.
Fix: move that basket >= 0.35 m in -z (or to the L0 corner) and add rope-vs-basket/jug air to CHECK-HAUL.

## 2. CB1 — is the measuring method sound?
logs/cb1_measure.py: sound in principle. Rendering the same frame with the sun off gives the true
shadow colour and a clean lit/shadow split (lit: dL* > 18; shadow: |dL*| < 3). Faults:
1. One median per class hides local failures. At f0 the "sand shadow" class is ~53 % the far dune
   bank (98,730 px) and ~47 % real cast shadow near the sledge (88,192 px). Both pass here, separately.
2. Run at frame 0 only. Run on f1522 it prints **FAIL** (see S1): the script works, it was not asked.
3. Line 25 `ch=C>8` is never used: the hue families count near-grey pixels. That is why the "before"
   log shows lower-60 % orange-brown 65.3 %; with the chroma gate it was 88.9 %. The before/after
   lines in logs/cb1_measure_*.txt overstate the change and understate both absolute values.
4. The normal render has the vignette, the two debug renders do not (Desert.tsx:41-42): small L*
   bias at the edges; the 8-92 % centre crop mostly hides it. Mask background is not black (the
   HDRI shows through, world.ts:151) but the thresholds exclude it. Harmless.
5. It tests b* separation and a* >= 3 only. It never tests the HUE of the shadow against #4a293b.

## 3. CB1 — my own measurement of stills/c5_set_1080x1920.png (CIELAB, D65, box medians)
| sample (box x0,y0,x1,y1) | L* | a* | b* | C | hue |
|---|---|---|---|---|---|
| spec shadow #4a293b | 21.4 | +18.3 | -4.9 | 18.9 | 345 |
| lit sand, foreground (400,1740,800,1880) | 82.0 | +2.8 | +21.1 | 21.3 | 83 |
| lit sand, mid-left (120,1480,380,1560) | 82.7 | +2.6 | +21.4 | 21.6 | 83 |
| cast shadow on sand, near (720,1452,880,1496) | 26.9 | **+10.9** | +11.8 | 16.1 | 48 |
| cast shadow on sand, statue's shadow (10,1262,160,1318) | 34.6 | **+9.4** | +11.1 | 14.5 | 50 |
| far shadow, left (130,1044,280,1104) | 33.5 | **+9.6** | +9.7 | 13.7 | 45 |
| far dune bank in shade, right (700,960,1060,1080) | 33.5 | **+9.7** | +9.7 | 13.7 | 45 |
| deep contact beside the runner (300,1310,350,1345) | 26.9 | **+10.9** | +11.8 | 16.1 | 48 |
| statue lit, torso (420,720,540,860) | 86.3 | +4.8 | +18.2 | 18.9 | 75 |
| statue lit, lap front (420,960,600,1040) | 85.1 | +5.2 | +18.8 | 19.5 | 75 |
| statue shade face, lower block (330,900,390,1080) | 22.9 | **+12.9** | +8.3 | 15.4 | 33 |

Lit road (10,1150,140,1230): L* 68.1 a* +4.5 b* +19.5. Statue shade whole class (72,595 px): 22.9 / +13.0 / +8.3. Agrees with logs/cb1_measure_1080.txt within 1.2.

Separations, lit minus shadow b* (band +2..+12):
- sand: near cast **+9.4**, statue's shadow **+10.1**, deep contact **+9.4**, far left **+11.5**,
  far bank **+11.6**. Against the lit ROAD instead of lit sand: +7.7 to +9.8. All inside.
- statue: **+10.0** (torso) and **+10.5** (lap). Inside. Round 2 measured +33.8.
- shadow a*: +9.4 to +12.9 everywhere (round 2: -2.3 to +1.2). Clearly positive.
- Margin: the far bank sits 0.4 under the +12 ceiling. Other frames by the builder's script:
  f507 sand +11.1 / statue +10.5, f1015 sand +7.5 / statue +11.1 (both PASS), f1522 sand **-9.2 FAIL**.

Is the plum on screen? **No, not as plum.** The shadows are now a colour, not grey (C 14-16; they
were C ~6), but the colour is a dark rose-brown / maroon at hue 45-50 deg (sand) and 33 deg
(statue). #4a293b is hue 345 deg with b* -4.9. With lit sand at b* +21 the +2..+12 band forces
shadow b* >= +9, so true plum and the band cannot both hold on this sand; the builder chose the
band. That meets the two numbers CB1 names. Whether "rose-brown" is acceptable as "plum" is the
owner's call and belongs with the D4 question.

## 4. Regressions (K3) and spec section 6
Cast check on the still (medians):
- Sky top L* 67.0 a* +0.9 b* -22.3; sky mid a* -1.3 b* -19.8: blue. **No pink or purple on the sky.**
- Lit sand a* +2.7, hue 83: cream-yellow. **No pink on the sand.** Statue lit a* +5, hue 75: pale
  peach (it was a* +9.7, more orange, before).
- **Right-hand dune bank** (~9 % of the frame): was L* 41.5 a* -5.7 b* -2.0 (grey-green), is now
  L* 33.5 a* +9.7 b* +9.7: a dark dusty rose-brown slab, 8 L* darker than before. Not a cast on
  "walls and skies", but it is the one area a viewer could call dirty pink. Show it to the owner.
- Sepia: the shadows moved from neutral into the orange-brown family. Pixels at hue 20-60
  (rose-brown) went from 0.7 % to **16.1 %** of the frame (25.8 % of the lower 60 %).

Spec section 6 on the 540x960 stills (my script; "gated" = only pixels with C > 8):
| metric | target | BEFORE (before_cb1_cb2_540x960.png) | AFTER (c5_set_540x960.png) | result |
|---|---|---|---|---|
| L50 | 51-76 | 63.2 | 62.9 | PASS |
| L90 - L50 | >= 20 | 15.9 | **19.2** | **FAIL by 0.8** — not new: worse before |
| C90 | 25-41 | 32.1 | 27.4 | PASS, 2.4 above the floor (dropped 4.7) |
| orange-brown | <= 70 % | 40.7 (gated 47.7) | 53.9 (gated 55.4) | PASS, up 8-13 points |
| blue-violet | >= 18 % | 53.1 (gated 49.8) | 44.4 (gated 42.9) | PASS |
| L* < 5 | <= 3 % | 0.00 | 0.00 | PASS |
| lower 60 %: orange-brown / green (C6 target <= 80 / >= 8) | | 65.3 / 9.4 (gated 88.9 / 4.8) | 86.6 / 2.6 (gated 92.2 / 2.8) | deferred to C6; further away now |

- The only section-6 FAIL is L90-L50 = 19.2. It already failed in the "before" still here (15.9); the
  fix improved it. But hue_540.json from the Mac C4 still says 21.9 (and L50 57.3), so the cloud
  "before" still is not the picture round 2 passed. Nobody has explained that difference.
- Sepia risk went UP, not down: the C6 lower-frame condition (<= 80 % / >= 8 % green) is now harder,
  because a quarter of the lower frame is brown shadow that used to be neutral.

## 5. Other things found (not caused by the fix unless said)
- **Statue leans BACKWARDS and its plinth floats.** set.ts:103 `rotation.z = -lean*0.55` moves the
  top towards +x; the face looks to -x. So the "14 deg forward lean" is a 7.7 deg backward lean.
  The plinth base is at y 0.54 over a pad top at 0.49 (world.ts:34, set.ts:116): 5 cm of air flat,
  and with the tilt the front edge is ~20 cm up while the back edge sinks ~10 cm into the pad. The
  dark wedge under the plinth front is visible in the still. K7. CS3 mentions the angle, not the sign.
- **Mound vs camera (NEW, caused by CB2).** The camera orbits on the -x side; the mound is now on
  that side too. Least camera-to-mound air 0.84 m at f1430; at f1522 the mound fills the lower-right
  quarter of the frame and covers the sledge nose.
- **Loop (O6).** moundAt(0).k = 0, moundAt(2029).k = 1: frame 2029 shows a full 1.35 m mound, frame 0
  shows none. CHECK-LOOP only compares the camera. The mound never shrinks (layout.ts:55).
- **Mound material.** world.ts:80 is a flat #dcb678, not sandMaterial() (spec P17 "same dune
  shader"); it did not get the D4 albedo. Its shade side is b* +28.7 -> separation -9.2 at f1522.
- **Tamu's mark and the jug end up inside the mound.** Jug (-2.48, 0.2) is inside the footprint
  from f790; Tamu's mark (-2.9, 0.5) from about f1030; the wet patch lies under it.
- Also: Tamu's mark is 1.9 cm from the near rope (0.6 m body); wet patch 1.2 cm over the road (K8, opacity 0 at f0); ropes still read as rigid poles (CS1); jug still on the rope line (CS2).
- Stale text: set_spec.md:116 still says "blue hemisphere fill" (it is rose-plum now); set_spec.md:30
  stone #d9c08a; set_spec.md:75 fog 22/165 (code 38/210); lights.ts:1 says the sun is "behind
  camera-left" but at f0 it is exactly side-on from screen right (sun . view = 0.00, elevation 19.8 deg).
## 6. MUST-FIX (blocks showing the still)
- **M1** Rope through the basket rim: -3.1 cm, needs +4 cm. world.ts:64 third basket. Re-render f0.
## 7. SHOULD-FIX (does not block the still; gate in brackets)
- **S1** Mound material = sandMaterial(), then re-run cb1_measure.py on f1140 and f1522 [before C9].
- **S2** Settle mound vs camera, mound vs Tamu's mark/jug/wet patch, and the f2029 vs f0 loop pop;
  add them to CHECK-HAUL / CHECK-LOOP [before C7].
- **S3** Statue: lean forward (flip the sign at set.ts:103) and seat the plinth on the pad [C6, with CS3].
- **S4** Tell the owner with D3/D4: shadows are rose-brown, not plum; the right dune bank is a dark
  rose-brown slab; L90-L50 is 19.2 (target 20); the lower frame is 87-92 % orange-brown [C5].
- **S5** cb1_measure.py: use the `ch` gate (line 25), report near and far shadow separately, add a
  hue test, and run it on at least f0, f507, f1015, f1522 [before C9].
- **S6** Make `faceOK` measure something, or delete it from the PASS line [C7].
- **S7** Update the stale spec lines listed in section 5 [C5, with CS6].
