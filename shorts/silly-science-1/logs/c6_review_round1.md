# C6 INDEPENDENT REVIEW, ROUND 1 (characters) - silly-science-1

**VERDICT: FAIL (round 1). Five must-fix items. None of them needs the approved C5 still to change.**

Reviewer: independent (did not build this; edited no project file except this report; nothing committed).
Date 2026-12-20.

What I did myself:
- Re-ran checks.ts: output is identical to logs/c6_checks.txt (diff clean), RESULT PASS.
- Re-rendered DesertSet f0 at 1080x1920: sha256 b52e97c1...f215c = stills/c5_set_1080x1920.png.
- Rendered DesertCast at scale 0.5 for f0, 250, 500, 750, 1000, 1250, 1500, 1750, 2000, 2029, plus f0 keyoff and mask.
- Wrote three measuring scripts (scratch only, `out/review/verify.ts`, `tufts.ts`, `ground.ts`, `hue.py`):
  solved every actor's joints with the kit's `solvePose`, replayed the tuft push of world.ts, and
  interpolated the sand mesh exactly as set.ts builds it.
- Crops looked at: /tmp/claude-0/s/739249193370/scratchpad/review/ (lu_*.png, sk_*.png, marks_*.png,
  feet_haru_donkey_bek.png, f0_right_cmp.png, f0_left_cmp.png, f0_tamu.png, f500_mid.png, f250_coil.png, sheet0.png, sheet1.png).

Summary table:

| # | Item | Verdict |
|---|---|---|
| 1 | Character design | PASS WITH NOTE, one MUST (Tamu = crew2) |
| 2 | The donkey | FAIL (hooves against the sand) |
| 3 | Skeleton debug once | PASS WITH NOTE |
| 4 | Placement and the checks that measure it | FAIL |
| 5 | C6 colour condition | FAIL as scored; excluding f1250/1500/1750 is acceptable |
| 6 | Approved still and disclosure | PASS WITH NOTE |
| 7 | CB1 on cast frames, things a viewer would notice | PASS (CB1); notes on the frames |
| 8 | Open items deferred | PASS (all four correctly deferred) |

---

## 1. Character design - PASS WITH NOTE (one MUST)

Evidence: stills/c6_lineup_1920x1080.png (crops lu_left.png, lu_mid.png, lu_donkey.png), cast.ts, character_sheet.md.

What is right:
- cast.ts is data only (61 lines: constants and one interface, no function, no three.js).
- Names Tamu, Haru, Bek are invented. No whip, chain, bound figure, religious symbol or text anywhere in cast.ts, donkey.ts or the stills. The crew smile. Safety (O16, O20, cast_safety.md): PASS.
- Sheet rules hold: 2-4 big shapes each, one face mark at most (Haru's moustache), ink hands, hook feet, no nose or ears.
- Haru reads at once: 1.3 size (2.11 m head top), 1.32 width, royal blue, gold band, bald with three hairs, moustache, teeth. Bek reads: narrow (width 0.8), green stripes, half lids, smirk.
- Every head faces the camera in every still I looked at (line-up, f0, f500, f1500, the high marks view).

Faults:
- **MUST. Tamu is not distinct from crew design 2.** Tamu: tunic #0E857F, headwear #D9962B, "O" eyes, size 0.92 (cast.ts:18-23). Crew 2: tunic #0A97A3, headwear #F5B72A, "O" eyes, size 0.97 (cast.ts:49). In lu_left.png / lu_mid.png they are the same character at 5 % different size. Crew 2 is also used twice among the six haulers (layout.ts:132-133), so the film has three near-copies of its hero, two of them standing on the ropes behind him (marks_right.png: three ochre heads over teal bodies).
- SHOULD. Tamu's "ochre headband" (cast_safety.md) is drawn as the kit's full bandana cap with a tail. It reads as a cap.
- SHOULD. Bek's "spiky dark hair" does not read. cast.ts:39 gives `spikes: 5` with no `amp` and no `tufts`, so hats.ts draws a flat hairline and no crown spikes. At f0 he reads bald (f0_left_cmp.png); at f500 the hair shows as a black crescent on one side of the head (f500_mid.png).
- SHOULD. Crew 4 wears red (#C8382C) with no hat: the comment at cast.ts:3 ("every costume carries a cool colour") is not true for it.
- SHOULD. Six haulers come from four designs; the two repeats are exact twins (same size, colours, face).
- NOTE (K12). Crew 1-3 keep the kit's default polka-dot bandana, and crew 3 the default striped shirt (cast.ts:47-51, BASE at :11). That is the "sailor" archetype of the measured reference style (sheet section 7). I cannot check it against a named series here, and the originality check is waived to web chat. Plain headbands would remove the question.
- NOTE. Every figure in the line-up still stands in shade (lilac-grey skin, crew 4 reads maroon). It is a weak colour reference; f0 shows the true colours.
- **Face brightness misses set_spec section 6 and is not reported anywhere.** Spec: "Face L* (Tamu crop) 96-99" and "face 1.06-1.17 x background high brightness". Measured on stills/c6_cast_f0_1080x1920.png: Tamu's face box (850,1075)-(930,1095) L* median 61.7, p90 78.7, b* -18 (two thirds of the face is deep lilac shade, f0_tamu.png); Bek's face L* median 71.9, p90 91.9. Frame L90 is 84.5, so Tamu's face is 0.93 x the background highlights. Sheet section 9 asks for about 4 % lightness loss at the shadow edge. Listed as MUST-FIX 5 (fix the character light, or log an owner deviation).

## 2. The donkey - FAIL

Evidence: lu_donkey.png, feet_haru_donkey_bek.png, donkey.ts, out/review/verify.ts and ground.ts.

- It reads as a donkey: long ears with pink insides, cream muzzle, nostrils, tail tuft, grey body, ink outline in the kit's weight. Head faces the camera in the line-up and in the high marks view. Head code (donkey.ts:113-116) is correct for a parentless root with the camera given in group space.
- **MUST. Its hooves are not on the sand.** `donkeyPose` puts all four hooves on one flat plane at the floor of the MARK (acting.ts:58-59, donkey.ts:83). The mark (3.3, -3.6) is on a slope. Heading is -2 degrees, so the body lies along z:

| hoof | at (x, z) | hoof bottom y | floorY() there | rendered sand mesh there | bottom minus rendered sand |
|---|---|---|---|---|---|
| front | (3.42, -3.20) | 0.119 | 0.053 | 0.102 | +1.8 cm |
| front | (3.16, -3.20) | 0.119 | 0.053 | 0.102 | +1.7 cm |
| hind | (3.44, -4.02) | 0.119 | 0.226 | 0.253 | **-13.4 cm** |
| hind | (3.18, -4.03) | 0.119 | 0.225 | 0.254 | **-13.5 cm** |

  The hind legs are buried about 13 cm (a leg is 0.61 m). By numbers only: no evidence still shows the hind hooves from the side, and the donkey is outside the frame on almost the whole placeholder orbit.
- CHECK-CAST feet does not include the donkey at all (checks.ts:161 loops SCENE and LINEUP_ACTORS only).
- SHOULD. In profile it reads as a two-legged animal: the near and far legs share the same z (donkey.ts:79), so each pair draws as one leg (lu_donkey.png).
- SHOULD. The blanket reads as a striped ball stuck on the flank, not a cloth over the back; the stripes run along the body though the comment says across (donkey.ts:75-77).
- SHOULD. Even on flat ground the hoof ellipsoid sits 0.01 D (5 mm) below the floor: centre 0.08, half-height 0.09 (donkey.ts:83, :91).
- SHOULD. The footprint model is a 0.6 m disc (checks.ts:182). It covers body and hooves (hooves within 0.45 m). The head centre is 0.77 m from the mark plus 0.25 m radius at 0.9-1.4 m height; not covered. Nearest tall thing today: tuft 10, 50 cm away. Acceptable now, wrong once it moves.
- C7 CARRY (by reading, not rendered). The `sit` branch cannot keep the front hooves on the floor: the legs are children of the pitched, lowered body, and line 89 undoes only the rotation, not the pivot offset or the 0.55 drop (the `* 0` term is a leftover). Also dead code at donkey.ts:108-111, :117 (`headW`, `userData.face`).
- NOTE (K1). The body is a true 3D ellipsoid, not a camera-built card silhouette like the kit's bean. It holds up side-on. `sit` pitches it about a horizontal axis, which K1's wording forbids ("body turns only round the vertical axis"). Decide at C7.
- No debug overlay exists for the donkey (see 3).

## 3. Skeleton debug once - PASS WITH NOTE

Evidence: stills/c6_lineup_skeleton_1920x1080.png (sk_left.png, sk_right.png).
- All seven kit characters: spine, shoulders, elbows, hands, hips, knees, ankles, toes sit where the drawing is. Knees bend forward, elbows out and back, no flipped joint, no stretched limb. Toe and ankle dots are on the road line.
- NOTE. The line-up stands on the flat road (z = 0). It could not show the off-road problem in section 4.
- NOTE. The donkey has no joints and no overlay; its legs were never debugged.

## 4. Placement - FAIL

### 4.1 What holds (my own numbers, out/review/verify.ts)
- On the road, every foot is right: Tamu and the six haulers have the planted foot 1.6-1.8 cm over the road top (0.034 D x size) and the free toe touching. Nobody's foot leaves the road slab (outermost toe z -1.67, edge 1.70).
- Haulers against the rope V: nearest limb to a rope axis 13.2 cm (crew1, right shin); rope radius 5.5 + stroke 1.6, so 6 cm of air. Nobody touches a rope. Each hauler is 0.30 m outside its rope, as claimed.
- Marks spacing 1.20 m minimum: correct.
- Nothing vanishes by code: Desert.tsx:43-52 builds all nine people and the donkey on every frame with no condition. `SECTIONS` (layout.ts:137) is declared and used nowhere; "every section" is true only because nothing is ever switched off.
- `tuftSpots()` replays set.ts `buildTufts` exactly: position error 0.000 m on all 14 tufts (I ran both). The reach model is safe (0.35-0.57 m modelled, 0.23-0.33 m true).
- The papyrus segment maths matches three.js: rotation.y = t sends local +x to (cos t, -sin t) in (x, z), as checks.ts:170 says.

### 4.2 MUST. Off the road, the floor the cast stands on is not the sand that is drawn
`floorY()` (layout.ts:97) uses the analytic `groundHeight`. The drawn sand is a 220 x 220 mesh over 400 m (set.ts:40): one cell is 1.82 m, with vertex rows at z = +-1.82 and +-3.64. Between those rows the mesh is a straight ramp, while the formula stays at 0 until |z| = 2.5. So the drawn sand is above `floorY()` everywhere off the road near it:

| who / what | at | floorY | drawn sand | result |
|---|---|---|---|---|
| Haru, mark | (3.10, 2.30) | 0.000 | 0.045 | feet and shadow under the sand |
| Haru, left foot / toe | (2.75, 2.42) / (2.63, 2.39) | 0.000 | 0.057 / 0.054 | foot top is at 4.2 cm: fully buried |
| Bek, right toe | (-1.44, -2.26) | 0.000 | 0.027 | half buried |
| papyrus 0 / 1 / 2 | z -2.3 / -2.4 / +2.7 | 0.005-0.010 | 0.030-0.084 | sunk 2.5 / 3.5 / 7 cm |
| donkey | see section 2 | | | hind hooves -13.5 cm |

Seen in the still: feet_haru_donkey_bek.png (from c6_marks_1920x1080.png). Haru's legs end with no hook feet and he has no contact shadow, while every hauler in the same still has both. He reads as floating.

"CHECK-CAST feet: worst error 0.0000 D" (checks.ts:160-163) cannot catch this. `stance()` sets the foot to `0.034 + groundD(at)` and the check compares it with `groundD(at)`: the formula is tested against itself, at the mark, not under each foot and not against the mesh. (The C5 baskets and tufts are sunk 1-7 cm for the same reason; that is the approved set and not this gate's fault.)

### 4.3 MUST. CHECK-CAST "clear" measures less than its line claims
"least body-to-prop gap 17 cm" is a bean disc (0.18 m) against baskets, jug, bowl, sledge, papyrus and tufts. It leaves out:
- **the feet** (they reach 0.15-0.25 m from the mark);
- **the three rope coils** (world.ts:42, :111-112), **berm2** on the road (world.ts:105), the thin rope P6, the haul ropes for anyone who is not crew;
- **the pushed tufts**: world.ts:73-81 moves tufts in the film world, but the check uses the unpushed spots.

Measured consequences:
- **crew1 at (-4.60, 1.31): left toe at (-4.92, 1.39) is 4.2 cm inside the outer radius of the coil at (-5.2, 1.1), R 0.44** (6.4 cm inside its outer edge), 1.7 cm over the road against a coil 2-6.4 cm high. The ankle is 4.1 cm outside. Visible in marks_right.png. crew2's right foot is 7.6-9.2 cm from the same coil.
- berm2: no foot stands on it above road level (checked every ankle and toe). Fine, but unmeasured by the gate.
- Pushed tufts: FOUR move, not two (the notes and world.ts:70 say two): tuft 0 by 0.18 m, tuft 2 by 0.35 m, tuft 5 by 0.33 m, tuft 13 by 0.03 m. None comes within 0.7 m of a mark, so no result flips. Side effect: tuft 2 lands 0.488 m from the centre of the coil at (-3.22, -3.77), whose outer edge is at 0.484 m; it was 0.645 m. Its blade bases now stand in the coil's outer turn. Tuft 5 lands 0.60 m from tuft 10 (blades meet).

### 4.4 CHECK-DRESS
- Measures papyrus only. The leeks are not measured. By hand: a leaf top reaches at most about 0.45 m from its basket centre at 0.9 m height; the nearest rope is 0.50 m away at 0.30 m height and the nearest mark 0.80 m. Clear.
- The papyrus model stops at half-length 0.8 m + radius 0.18 = 0.98 m, but the umbels reach 1.01 m at the +x end (set.ts:224). The line "least gap 12 cm (papyrus1 / papyrus0)" is at exactly that end: the true gap is about 9 cm, under the check's own 10 cm. Harmless on screen; the number is wrong.
- The leeks start at y 0.06 inside each basket and pass through the basket's solid lid (set.ts:169, a capped cylinder at y 0.26). f250_coil.png: leaves stand through a closed wooden top.

### 4.5 MUST. The K1 check promised for this gate does not exist
RULES.md K1 row: "checks.ts (card/billboard assert, C6)". checks.ts has no such assert and the ledger has no K1 line. K1 holds today by construction (kit build.ts for people, donkey.ts:113-116 for the donkey head), and by my eye on six frames. Either add the assert (head faces the camera; no pitch or roll on any body, donkey included) or change the K1 row to say how it is checked.

## 5. The C6 colour condition - FAIL as scored

My re-measure with logs/c6_colour.py on my own renders gives the builder's numbers exactly (f0: 77.1 % / 9.2 %; all ten frames match logs/c6_colour_540.txt to 0.1). The arithmetic is honest. The choice of metric is not supported.

**"Hue-only = the metric of record" is wrong on the evidence.**
- references/look_and_light.md section 1 defines the kit split: "Of the pixels with colour (C > 12) ... orange-brown 30-110, green 110-200, blue-violet 200-320". c6_colour.py uses no chroma gate and other bounds (20-100 / 100-180 / 180-330), and says they come from hue_540.json, which holds no bounds.
- The C4 round-2 baseline (lower 60 %: 91.5 / 3.0 / 5.5; full frame 48.1 / 1.5 / 50.4) sums to 100 % in each row with pink 0.0: a split of coloured pixels.
- The C4 frame is gone, so I tested on the nearest survivor, stills/before_cb1_cb2_540x960.png:

| method | full frame OB / G / BV | lower 60 % OB / G / BV |
|---|---|---|
| C4 round-2 record | 48.1 / 1.5 / 50.4 | 91.5 / 3.0 / 5.5 |
| kit bounds, C > 8, coloured pixels | 48.8 / 1.5 / 49.7 | 90.9 / 2.9 / 6.2 |
| kit bounds, C > 12 (the written rule) | 49.6 / 1.6 / 48.8 | 96.0 / 3.2 / 0.8 |
| builder's hue-only | 40.7 / 6.1 / 53.1 | 65.3 / 9.4 / 25.1 |

  A chroma-gated split reproduces the record within 1 point on all six numbers. Hue-only is 26 points away on the number the condition is about. (Not proof: that frame is not the C4 frame. It is the best evidence there is, and the reference text agrees with it.)
- Hue-only passes because it counts near-grey sand and road as "blue-violet" (11-12 % of the lower 60 %), which dilutes orange-brown by about 5 points.

**The same frames under the chroma-gated methods (lower 60 %, orange-brown / green):**

| frame | builder hue-only | kit bounds C > 8 | kit rule C > 12 | result |
|---|---|---|---|---|
| set only, f0 | 83.6 / 5.4 | 89.3 / 5.7 | 91.9 / 7.1 | (before) |
| f0 (the loop frame) | 77.1 / 9.2 | **81.9** / 9.9 | **83.8** / 12.0 | orange-brown FAIL |
| f250 | 68.7 / 17.8 | 76.6 / 16.1 | 77.2 / 19.9 | PASS |
| f500 | 60.7 / 26.0 | 73.9 / 18.9 | 72.3 / 24.7 | PASS |
| f750 | 58.8 / 28.3 | 61.4 / 30.8 | 57.3 / 38.4 | PASS |
| f1000 | 78.8 / 8.1 | **82.6** / 8.2 | **83.4** / 9.9 | orange-brown FAIL |
| f2000 | 77.2 / 8.7 | **81.0** / 9.2 | **80.9** / 12.2 | orange-brown FAIL (by 1) |
| f2029 (loop) | 78.2 / 8.9 | **83.1** / 9.6 | **83.7** / 12.7 | orange-brown FAIL |

- Green >= 8 %: met on every scored frame by every method (thinnest: f1000, 8.1-8.2 %). Real gain from dressing: 5.4-7.1 % to 9.2-12.0 % at f0. The grade was not touched (DesertSet is byte-identical; only geometry was added).
- Orange-brown <= 80 %: met only by the hue-only split. Short by 2-4 points at f0, f1000 and f2029; f0 is the loop frame and the approved framing.
- The notes do print the stricter view and say it passes f250-750 only. That is honest disclosure. Calling the looser split "of record", and writing PASS in the RULES ledger on it, is the part I do not accept.

**Excluding f1250 / 1500 / 1750: acceptable, with corrections.**
- The camera really is unusable there: 0.44 m, 0.36 m and 0.48 m from a hauler (f1500 is filled by crew 4's body, sheet1.png). Those framings cannot survive C8. Scoring them would measure a camera bug. Not goalpost-moving, provided C8 scores every real shot on its own, as RULES already says.
- The stated reason is partly wrong: the camera is never "between the ropes" (0 frames inside the V). It runs along the near hauler line.
- The scale is understated: the camera is under 1.0 m from a mark for frames 1120-1839, 720 frames = 35 % of the film, not three frames.
- At f500 and f750 green is 19-38 % of the lower frame: the foreground is a wall of green leaves. Show the owner.

## 6. The approved still - PASS WITH NOTE

- DesertSet f0 at 1080x1920, rendered by me from the current code: sha256 b52e97c1cd17cb6e0edb6d93d8a8ada3ab797936869ba6dac4c7cce4e59f215c, equal to stills/c5_set_1080x1920.png. Root.tsx:9 leaves DesertSet with `cast` off; Desert.tsx:26 ties `dressing` to `cast`. The approved composition is untouched.
- The film is rendered from the dressed world, so frame 0 of the film is no longer the approved picture. The notes say so and ask the owner to confirm ("Changes beyond pure addition"). Good. Three things are missing from that disclosure:
  1. Four tufts move, not two (section 4.3). Tufts 5 and 13 are by the far baskets at +x.
  2. At the loop framing the leeks in the corner basket at (-3.81, -1.45) stand between the camera and Tamu: about two thirds of the teal jug and one of Tamu's legs are hidden (f0_right_cmp.png, approved left, cast right). The jug is the loop subject's prop and one of the four planned cool objects.
  3. The leeks pass through solid basket lids and read as dark green planks three times the basket's height.
- Leeks and papyrus are fair "set dressing" in kind: geometry only, nothing approved deleted. Moving Bek's and the donkey's marks is cast placement, not a set change. Whether the amount of green is what the owner wants is his call at the C6 stop.

## 7. CB1 on cast frames, and what a viewer would notice

CB1: PASS. My own f0 none / keyoff / mask renders through logs/c6_cb1_share.py: sand lit-minus-shadow b* +10.4, shadow a* +6.9; statue +11.5, a* +9.6; statue shade pixels over +12: 34.5 %. Same as logs/c6_cb1_cast.txt. The thin statue margin is as disclosed.

Seen in the frames (sheet0.png, sheet1.png and crops):
- f0: Tamu's face mostly lilac shade (section 1). A hauler's head is cut by the right edge (disclosed). A reed tuft stands right behind Tamu's hand and reads as a bunch he holds (f0_tamu.png). Tuft 8 covers Bek's shins (f0_left_cmp.png). The jug is hidden (section 6).
- f1000 onward: Tamu is inside the mound. At f2000 and f2029 only the top of his head shows over it; f0 shows him whole. The loop pops (CS7, section 8).
- f1250: a hauler's head fills the top-left corner. f1500: crew 4 fills the frame. Placeholder camera.
- High marks view: Haru has no feet and no shadow (section 4.2); crew1's toe is on the coil (section 4.3).
- No face turned away from the camera, no floating person on the road, no text, no broken limb in any frame.

## 8. Open items - all four correctly deferred

| item | my reading | verdict |
|---|---|---|
| CS7 mound vs Tamu | Tamu's body enters the mound footprint at about f900-990 and stays to f2029; the mound is 0.40 m high at his mark at full size, the jug (0.34 m) is buried, and the wet patch is 0 % at f0 against 72 % at f2029. It needs animation (C7) and the real camera (C8). | Deferred correctly. Hard blocker at C7: the mound must not exist at the loop frames and Tamu must never stand in it. |
| Placeholder camera 0.13 m from a hauler | True, and wider than stated: under 1 m for 720 frames. | C8, correct. |
| Hauler hands vs rope | Measured: hands at 0.85-0.91 m, 0.50-0.79 m from the rope; rope about 0.33 m high there. It also climbs to 0.92 m at its free end, 6.6 m past the last hauler. Changing it changes the approved rope. | C7 with the owner's word, correct. |
| CS3 statue arm gap | Changes the approved still. | Owner, correct. |

---

## MUST-FIX (blocks closing C6)

1. **Off-road floor (K7).** Make the floor the cast stands on equal the sand that is drawn, and measure it under each foot. Today: Haru's feet and shadow are under 4.5-5.7 cm of drawn sand (visible in c6_marks_1920x1080.png), Bek's right toe is half buried, the donkey's hind hooves are 13.5 cm under the sand and its front hooves 1.7 cm over it. CHECK-CAST feet must sample the rendered surface at every ankle, toe and hoof, and include the donkey. (layout.ts:97, set.ts:40, acting.ts:24-29, :58-59, checks.ts:160-163)
2. **C6 colour, orange-brown at the loop frame.** Score with a chroma-gated split (the kit's written rule, look_and_light section 1), which is what reproduces the C4 baseline. On it f0 is 81.9-83.8 %, f1000 82.6-83.4 %, f2029 83.1-83.7 % against <= 80 %. Close the 2-4 points with dressing at the loop framing (not the grade), or put both readings in front of the owner and get his ruling in words. Correct the RULES ledger line and the header of logs/c6_colour.py either way.
3. **Tamu must not look like crew 2.** Change crew 2 (colour, headwear, eyes) or Tamu; cast.ts:18-23 against :49.
4. **CHECK-CAST "clear" must measure what it claims.** Add feet, the three coils, berm2, the thin rope and the pushed tuft positions; then move crew1 (or the coil's neighbour mark) so the left toe is not 4.2 cm inside the coil at (-5.2, 1.1). Add the K1 assert that RULES.md promises "at C6", or reword that row.
5. **Face brightness (set_spec section 6).** Tamu's face at f0 is L* 61.7 median / 78.7 p90 against the 96-99 target, and 0.93 x the background highlights against 1.06-1.17. Fix the character light or the stance turn so the hero's face is lit at the loop frame, or log it as an owner deviation. Report the number either way.

## SHOULD (fix now if cheap, otherwise say so at the C6 stop)

- Leeks hide the jug and Tamu's leg at f0; they pass through solid basket lids; they read as planks. Lower or move the bunch in the corner basket at (-3.81, -1.45).
- Donkey: stagger the far legs (it reads two-legged), make the blanket read as a cloth, lift the hoof 5 mm, widen the footprint model to cover the head.
- Bek's hair: add `amp` and `tufts` so "spiky" reads; he looks bald at f0.
- Crew: vary the two twin haulers; crew 4 is not a cool colour (fix the comment or the tunic); consider plain headbands in place of the kit's default polka-dot bandana (K12).
- Tamu's headwear reads as a cap, the sheet says headband.
- Notes and comments to correct: four tufts move, not two (world.ts:70, c6_cast_notes.md); the camera is never between the ropes, and it is under 1 m from a mark for 720 frames; CHECK-DRESS under-models the papyrus umbel end by 3 cm (true papyrus0/papyrus1 gap about 9 cm).
- The tuft push ignores coils: tuft 2 now stands at the edge of the coil at (-3.22, -3.77).
- Take the character reference still in light, not shade. Add a debug view for the donkey.
- `SECTIONS` is unused: either use it in a "nothing vanishes" check or drop the claim that sections were checked.

## CARRY to C7 / C8

- C7: CS7 (mound gone at the loop frames, Tamu and the jug never inside it, wet patch equal at f0 and f2029). Hard blocker.
- C7: hands on the rope; the rope's free end hangs at 0.92 m with nobody holding it (owner's word, approved rope).
- C7: donkey `sit` leaves the front hooves off the floor by its own maths (donkey.ts:68, :86-89), and pitching the body is against K1's wording. Remove the dead code.
- C7: Haru's collar is a painted band (cast.ts:30); the "collar pings off" gag needs the P10 prop.
- C7: CS2 jug on the rope line.
- C8: camera at least 0.8 m from every mark on every frame (720 frames fail today); no head cut by the frame edge at the loop frame; each real shot measured for colour with the chroma-gated split, the two 74 degree close shots as full frames; Tamu's face L* at each shot that holds him.
- C8: the three frames not scored here (f1250, f1500, f1750) stay failed until a real shot replaces them.
- Owner: CS3 statue arm gap; the amount of green in the foreground at f500-750.
