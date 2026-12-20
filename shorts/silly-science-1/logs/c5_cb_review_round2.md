# C5 INDEPENDENT REVIEW, ROUND 2 (last) of the CB1 + CB2 fixes — silly-science-1
Reviewer: independent (did not build this; measured only, edited no project file). Date 2026-12-20.
Image judged: stills/c5_set_1080x1920.png (frame 0). I re-rendered frame 0 at scale 0.5 from the current
code: byte-identical to stills/c5_set_540x960.png (max pixel difference 0). The still is the current code.
My own renders (scratch only): f0 keyoff + mask at 1080; f507, f1140, f1522 at 540, the last two also keyoff + mask.

## VERDICT
- **CB1: CLOSED** on the still, and on the grown mound (f1140, f1522). Thin margin: see section 1.
- **CB2: still CLOSED** (CHECK-HAUL PASS, nothing in layout.ts moved against -x).
- **M1: CLOSED. S1: CLOSED. S3: CLOSED** (lean is forward; plinth is flat on the pad).
- **Still READY TO SHOW THE OWNER: yes**, with the three disclosures in section 6 said in the same message.
- **MUST-FIX: none.**

## 1. CB1 — my own measurement of stills/c5_set_1080x1920.png (CIELAB D65, box medians)
| sample (box x0,y0,x1,y1) | L* | a* | b* | hue |
|---|---|---|---|---|
| lit sand, foreground (400,1740,800,1880) | 84.6 | +2.7 | +20.5 | 83 |
| lit sand, mid-left (150,1500,440,1550) | 85.2 | +2.7 | +20.7 | 83 |
| lit road, left (20,1165,120,1200) | 71.4 | +4.3 | +18.8 | 77 |
| cast shadow on sand, near (560,1525,680,1570) | 46.2 | **+6.9** | +9.5 | 54 |
| cast shadow, left of the sledge (20,1285,90,1320) | 46.5 | **+6.6** | +9.8 | 56 |
| shadow on the road by the sledge (500,1440,680,1465) | 37.0 | **+8.2** | +10.3 | 51 |
| deep contact under the sledge (column x 300, y 1362-1370) | 30.6 | **+8.3** | +9.9 | 50 |
| far shade, left dune (20,1080,280,1125) | 43.8 | **+7.2** | +8.8 | 51 |
| far dune bank in shade, right (720,1030,1060,1110) | 43.8 | **+7.3** | +8.4 | 49 |
| statue lit, torso (420,720,540,860) | 85.4 | +5.4 | +18.1 | 73 |
| statue lit, lap front (470,960,640,1040) | 86.7 | +5.4 | +19.2 | 74 |
| statue shade, lap side (330,920,400,1060) | 35.2 | **+9.5** | +7.0 | 36 |
| statue shade, plinth side (290,1150,380,1200) | 35.1 | **+9.1** | +6.9 | 37 |
| statue shade, torso side (330,760,360,880) | 36.3 | **+9.1** | +6.2 | 34 |

Lit minus shadow b* (band +2..+12):
- sand: near cast **+11.0**, left of sledge **+10.7**, deep contact **+10.6**, road shadow +10.2 (+8.5 against
  the lit road), far left **+11.7**, far right bank **+12.1** (0.1 over, against the foreground lit sand).
- statue: torso minus lap side **+11.1**, torso minus torso side **+11.9**, lap front minus lap side **+12.2**.
- shadow a*: +6.6 to +9.5 in every box (need >= +3). No shadow pixel in either class is below a* +3.

Whole classes, by the builder's method with my own keyoff + mask renders (same numbers as logs/cb1_measure_1080.txt):
| class | lit b* | shadow L* / a* / b* | separation | shadow px over +12 |
|---|---|---|---|---|
| sand + road, f0 | +20.3 | 43.8 / +7.3 / +9.5 | **+10.9** | 0.4 % |
| statue, f0 | +18.5 | 35.2 / +9.5 / +7.0 | **+11.5** | **35.8 %** (worst 1 %: +13.2) |
| sand, f1140 / f1522 | +18.8 / +19.3 | b* +10.3 / +8.7 | +8.6 / +10.6 | - |
| statue, f1140 / f1522 | +18.7 / +18.7 | b* +7.2 / +8.5 | +11.6 / +10.1 | - |

Reading: the medians pass on sand and statue, and a* is clearly positive. The margin is thin: the statue
median sits 0.5 under the ceiling and a third of its shade pixels are 0 to 1.2 over it; the far right bank is
at the ceiling. Round 1 had more room (+9.4..+11.6). Any warmer key or yellower stone puts it out again.

Mound (S1), measured where it is grown: at f1140 and f1522 the side the camera sees is the mound's own
shade. f1140 mound shade L* 40.8 a* +6.7 b* +8.0 (lit sand +18.8: separation +10.8). f1522 mound shade
L* 41.7 a* +6.8 b* +8.6; its lit sliver b* +16.0 (+7.4), lit sand +19.3 (+10.7). In band. Round 1: -9.2 FAIL.

The plum is still not on screen as plum: shadows are rose-brown, hue 49-56 on sand and 34-37 on the statue,
C about 12 (#4a293b is hue 345, b* -4.9). Same finding as round 1; lighter now (L* 44 against 34).

## 2. M1 / S1 / S3
- **M1 CLOSED.** Basket 3 is at (-3.81, -1.45) (layout.ts CORNER_BASKETS). My own distance, using the real
  rim (radius 0.235, not 0.22): 50.2 cm from the rope axis, **21.2 cm of air** (the check prints 22.7).
  In the still the rope passes clear behind the lid. I re-ran checks.ts: exit 0, output identical to
  logs/cb1_checks.txt, 14 PASS lines.
- **CHECK-PROPS would have caught the old basket.** By hand at z -1.06: plan distance 0.113 m, so side air
  0.113 - 0.22 - 0.055 = -0.162; rope underside y 0.246 against 0.06 + 0.26 = 0.32, so over = -0.074;
  air = max of the two = -7.4 cm. I also ran the bundled check with that one number put back:
  `FAIL CHECK-PROPS: least rope-to-prop air -8.0 cm (basket 3)`, RESULT FAIL.
- Weak points of CHECK-PROPS: it tests the three corner baskets, the jug and the bowl only. Not tested: the
  reed tufts (S-A below), the thin rope, the coils. It uses radius 0.22 where the rim is 0.235 (1.5 cm
  optimistic) and puts the basket base on the road top although the baskets stand at y 0 (4 cm pessimistic).
- **S1 CLOSED.** world.ts mound uses sandMaterial(); numbers in section 1.
- **S3 CLOSED.** set.ts: nested `B.at([0.30, 1.30, 0], [0, 0, +STATUE.lean])`. A +z rotation moves a point at
  height y by -y sin(14 deg) in x: the head centre goes from x +0.22 to **-0.44**, towards -x, the way the
  face looks. f507 (side-on view) shows the upper body tipped towards the feet. Plinth base y 0.49 = pad top
  0.49 (world.ts statue.position), plinth footprint inside the pad on all four sides. No wedge under it now.
- Statue intersections: the front bottom edge of the torso sinks 13 cm into the lap (solid stone, hidden:
  fine). Arms: still 1 cm from the torso in z (CS3, open) and still vertical while the torso leans; their
  tops end 0.5 m under the shoulder slab, as before. Nothing floats in the still.

## 3. Regressions (K3) and spec section 6
- Sky: top L* 64.7 a* +0.9 b* -23.1, mid a* -1.3 b* -19.7, cloud a* +1.8 b* -21.6. Blue. No pink, no purple.
- Lit sand a* +2.7, hue 83: cream. No pink. Lit statue a* +5.4, hue 73: pale peach (the stone lost its
  yellow: b* was about +44 before, +18.5 now). It reads paler and pinker than the C4 statue. Owner's call.
- Right-hand dune bank: L* 43.8 a* +7.3 b* +8.4 (round 1: 33.5 / +9.7 / +9.7). Lighter and less coloured
  than round 1; still a taupe-rose slab. CS8 stays open.
- Pink-red hue family (hue 330-20): 0.1 % of the frame. No pixel class sits in purple.

Spec section 6 on stills/c5_set_540x960.png (my script; "gated" = only pixels with C > 8):
| metric | target | round 1 | now | result |
|---|---|---|---|---|
| L50 | 51-76 | 62.9 | 63.3 | PASS |
| L90 - L50 | >= 20 | 19.2 FAIL | **21.6** | PASS |
| C90 | 25-41 | 27.4 | 29.0 | PASS |
| orange-brown | <= 70 % | 53.9 | 54.6 (gated 56.2) | PASS |
| blue-violet | >= 18 % | 44.4 | 43.6 (gated 42.0) | PASS |
| L* < 5 | <= 3 % | 0.00 | 0.00 | PASS |
| lower 60 %: orange-brown / green | C6: <= 80 / >= 8 | 86.6 / 2.6 | 86.3 / 2.8 (gated 92.0 / 3.0) | deferred to C6, far away |

All six targets pass. Sepia: rose-brown pixels (hue 20-60) are 15.6 % of the frame at f0, 21.6 % at f507,
30.7 % at f1140, 34.9 % at f1522 (56 % of the lower frame there). The C6 lower-frame condition is the real
risk, and it gets worse while the mound is up.

## 4. Other things in the still
- No text on screen (the milestone board is blank). No floating object, no broken geometry, no black crush.
- **S-A (new). Reed tufts 3 and 4 stand ON the haul road, between the ropes, in front of the sledge nose:**
  (-3.76, -0.77) and (-3.98, -0.59) (set.ts buildTufts, `i < 5` branch; positions rebuilt from the seed).
  Tuft 3's centre is 17 cm from the near rope axis, blades 0.55 m tall, rope at y 0.30: the rope runs through
  the blades (K8, the same class as M1). In the still it reads as grass behind the rope, so it does not block.
  Both tufts are inside the wet patch, and tuft 4 is inside the mound footprint (f1522: it sticks out of it).
- Ropes still read as straight brown poles (CS1). The jug still sits on the rope line (CS2).
- The feet slab overhangs the plinth front by 0.40 m and the torso overhangs the back of the lap by 0.51 m
  (set.ts, unchanged since C4). Reads as a block carving at f0; the back is never on camera.
- Real statue height is 4.89 m (the lean lowers it), not 5.1: CHECK-HERO and CHECK-FRAMING use the constant.
  2.96 x a character and about 38.7 % of frame height: both still inside their bands.
- f1140 / f1522 (not the owner's still): the mound is a flat rose-taupe mass over the lower-right quarter and
  the sledge is in full shade. CS7 covers it; it must be settled before C7.

## 5. Stale text (CS6 / round-1 S7, still open)
set_spec.md:87 fog 22/165 (code 38/210, D3 kept); set_spec.md:42 stone #d9c08a, cracks 0.35; set_spec.md:128
"blue hemisphere fill"; set_spec.md:10 and :81, lights.ts:1 and :16 "sun behind camera-left": at f0 the sun is
exactly side-on from screen right (sun . view = 0.00), and the halo is not in frame.

## 6. What the owner must be told with the still (not defects of the still)
1. **Key light colour #ffd9a0 -> #fff6e4 (D4 #5) is not approved.** logs/d3_d4_log.md and RULES.md say
   "ASKED - not yet given". It is a spec section 3 value, outside his D3 exception. The still contains it.
   Ask for his word on it in the same message as the still.
2. Shadows are rose-brown, not the plum #4a293b; with this sand the band and true plum cannot both hold.
3. The statue is paler and pinker than at C4; the lower frame is 86-92 % orange-brown (C6 needs <= 80 %).

## 7. SHOULD-FIX (none blocks the still; gate in brackets)
- **S-A** Move tufts 3 and 4 off the road and out of the rope, wet patch and mound; add the tufts, the thin
  rope and the coils to CHECK-PROPS, with the real rim radius 0.235 [C6, with CS2].
- **S-B** CB1 has 0.5 of margin on the statue. Re-run cb1_measure.py on f507, f1140, f1522 and on every cast
  frame at C6/C8; report the share of shade pixels over +12, not only the median [C6].
- **S-C** Measure the statue's real height in CHECK-HERO / CHECK-FRAMING (4.89 m, not the constant) [C6].
- **S-D** Stale spec and comment lines in section 5 [C5, with CS6].
- **S-E** Round-1 S2 (mound vs camera, loop pop f2029 vs f0, jug and Tamu's mark inside the mound), S5 (the
  unused chroma gate in cb1_measure.py) and S6 (`faceOK` compares two constants) are still open [before C7].
