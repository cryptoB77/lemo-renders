# C4 INDEPENDENT SET REVIEW — silly-science-1 — ROUND 2 (final round)
Reviewer: independent (did not build this). Image: out/set_1080.png (1080x1920, frame 0, rendered 14:18).
Date: 2026-12-20. Round 2 of a maximum of 2 (rule O10).

**VERDICT: PASS** — conditional, with two carried items that must be closed before the full render.
Reasoning at the bottom. This is a narrow pass, not a good one.

---

## A. The eight round-1 MUST-FIX items, one by one

### 1. Hero object does not read as a seated figure — **PARTLY FIXED**
Fixed:
- **There is a face.** set.ts:93-99 adds brow ridge, nose, two eye sockets, mouth line, chin and jaw.
  In the frame the head occupies roughly x 280-470, y 440-700 (≈190x260 px of 1080x1920) and the
  features are plainly legible at delivery scale. Round 1's blank cube is gone.
- **The lintel is gone.** The headcloth band is now 0.62 wide against a 0.70 head (set.ts:88-89) and
  caps the head instead of floating above it. The lappets are at z ±0.44, clear of the head. The
  silhouette no longer reads as a trilithon; the topmost element is now the face.
- **A lap exists.** Thighs 1.46 wide vs torso 1.06 (set.ts:79/83), plus a seat-edge lip (:80), shins
  (:81) and feet (:82). In the frame there is a readable knee block, a seat lip and a forearm.
- **Stone and wood no longer share a texture.** paintedStone now renders horizontal strata
  (set.ts:74, base #e0cba4, cracks 5) against the sledge's plank-and-nail grain. They read apart.
- **The ink outline is gone** (world.ts:113-114). The box-stack edges are no longer drawn.

Not fixed:
- **There is still no negative space.** set.ts:84-85 comments *"a gap of air between it and the torso"*.
  The arm spans z 0.63→0.93; the torso spans z −0.62→+0.62. The gap is **0.01 m**, sub-pixel at 7.9 m.
  Sky never shows between arm and torso, in this frame or from any angle on the arc. The arm also
  tops out at y 2.49 against shoulders at y 3.32, so it is a post stuck to the lap, not an arm from
  a shoulder.
- **The lean is 7.7°, not the specced 14°.** set.ts:103 is `g.rotation.z = -STATUE.lean * 0.55`.
  Round 1 was 0.18; this is 0.55. Still not the spec number, and the "leaning over the knees" posture
  is still not what the frame shows.
- At squint scale (240x427) the silhouette still reads as a stepped stack with a small head, not as
  a person. It reads as a carved figure only once the face resolves.

Net: the failure that mattered — "the thing the story is about has no face and reads as architecture" —
is cured. The remaining two are quality, not legibility.

### 2. Only 4 depth layers, no foreground cut by the frame edge — **FIXED**
Projecting every dressing object through `desertCam(0)` (cam at (−5.333, 1.08, −3.829), fov 87.7°):

| object | distance from lens | screen (x, y) |
|---|---|---|
| basket at (−3.03, −3.37) | **2.59 m** | (−84, 1702) → **cut by the left frame edge** |
| basket at (−3.81, −1.06) | 3.34 m | (937, 1508) |
| rope coil at (−2.52, −3.27) | 3.04 m | (−72, 1550), cut by the left edge |
| L0 reed tufts (world/set.ts:164-165) | 2.8-3.3 m | in frame, lower left and right |

Five layers now read: L4 sky · L3 far dune line · L2 near dune bank + milestone post (projected to
(110, 1092), visible) · L1 statue/sledge/ropes/bowl/jug · **L0 basket + tufts + coil, cut by the edge**.
The ≥7/10 frame-edge rule is satisfied for this framing.

Caveat worth recording, not a blocker: **both berms are still framed out** (berm projects to screen
x −3895, berm2 to x 2746). Round 1 said "do not rely on a berm that sits beside the camera" — the
berms were moved and are still outside the frame. L0 is carried entirely by the baskets and tufts.

### 3. Sparse set, zero dense corners, plain floor — **PARTLY FIXED**
- **Ripples now reach the screen.** set.ts:33 `lineWidth = max(5, W/150)` (was W/420) and repeat
  SAND.size/4.2. The foreground shows readable wind lines. The floor is no longer plain.
- **One real dense corner was built** (world.ts:86-100): two rope coils + three relocated baskets +
  three reed tufts within 2-3.4 m of the lens. A second, thinner cluster (basket + tuft) reads at
  frame right.
- Not delivered: the footprints, sledge ruts, spilled grain, water-jar group and tool bundle round 1
  asked for. **The palms are still off-camera** (projected to screen x −619 and −696, 39.8 m and
  47.1 m away) — round 1 explicitly asked for them in shot and they were not moved.
- The lower-left quadrant (≈560x540 px, ~14 % of the frame) still contains one object and four
  ripple lines. "4-6 dense corners" is answered with 2.

### 4. Shadows are not plum; b* band missed — **NOT FIXED** (the direction reversed, the band is still missed)
lights.ts changed `groundCol` to `#6e4a62` (plum bounce) and pushed `P.shadow = #4a293b` onto the
world palette. Measured in CIELAB on the delivered PNG:

| sample | L* | a* | b* |
|---|---|---|---|
| spec shadow colour #4a293b | 21.4 | **+18.3** | −4.9 |
| lit sand (3 boxes averaged) | 77.8 | +5.8 | **+29.3** |
| cast shadow on sand, near | 54.0 | **+1.2** | +12.4 |
| cast shadow on sand, further | 42.0 | **−2.3** | +1.6 |
| deep contact under the sledge | 30.9 | **+0.4** | +3.4 |
| statue lit face | 77.4 | +9.5 | +38.2 |
| statue shade face | 28.9 | **−1.2** | +4.4 |

- **Ground b\* separation is now +17.0 to +27.7.** The band is +2..+12. Round 1 was +1.9 (under the
  floor); this is over the ceiling by 5 to 16 units. The spec's own §3 row asks for +9.
- **Statue b\* separation is +33.8** (was +27.4). It got worse.
- **a\* in shadow is +1.2, −2.3, +0.4 and −1.2** — neutral to slightly cool. look_and_light §4 says
  *"Coloured shadows, never grey"*, and the spec names #4a293b at a\* +18.3. There is still no plum
  anywhere. The shadows went from warm-grey to cool-grey; they did not become coloured.

The fix moved the number across the band rather than into it.

### 5. Far dunes darker than near sand — **PARTLY FIXED**
Fog is now `[38, 210]` (lights.ts) against the specced 22/165 — closer than round 1's [60, 420] but
still 1.7x near and 1.3x far. `fogColor` is #dfe7f0.

| sample | L* | a* | b* |
|---|---|---|---|
| foreground sand | 78.7 | +5.8 | +30.0 |
| far dune line, LEFT of frame (skyline) | 70.6 | +2.3 | **−3.4** |
| far dune bank, RIGHT of frame (skyline) | **47.3** | −4.2 | +0.5 |
| round 1's measurement of the same right-hand bank | 44.0 | −6.0 | +1.1 |

The left-hand far dune now behaves — lightened to within 8 L\* of the foreground and genuinely cooled.
**The right-hand dune bank, which is the larger of the two and fills the midground right of the
sledge, is unchanged: 31 L\* darker than the foreground sand and near-neutral.** It still reads as a
grey-green cardboard cut-out. The caravan silhouette at 126 m is still not visible.

### 6. Sepia is structural; a character framing goes through 70 % — **PARTLY FIXED** (see section D)

| region | L50 | L90−L50 | orange-brown | green | blue-violet |
|---|---|---|---|---|---|
| full frame (round 1 → now) | 58.2 → **57.3** | 21.7 → **21.9** | 51.8 → **48.1 %** | 0.4 → **1.5 %** | 47.1 → **50.4 %** |
| lower 60 % (round 1 → now) | 68.9 → **65.9** | 11.3 → **13.8** | 93.3 → **91.5 %** | 0.8 → **3.0 %** | 5.1 → **5.5 %** |
| lower 50 % | 70.0 → **67.3** | 10.2 → **12.3** | 97.6 → **95.6 %** | 0.8 → **3.3 %** | 1.1 → **1.2 %** |

Every number moved the right way and every one moved a little: green roughly quadrupled off a base of
0.4 %, orange-brown in the lower 60 % fell by 1.8 points, contrast rose 2.5. The counter-mass round 1
asked for (palms in shot, blue cloth over the baskets, the wet patch readable, plum shadows) was not
added — the gain comes from the reed tufts and the cooler road texture alone. Judged in section D.

### 7. Haul ropes read as rigid rails; no lashing — **NOT FIXED**
- world.ts:48 now builds a CatmullRom with two depressed mid-points, so sag exists in the data. **It
  does not read.** In the frame (crop 560-1080 x, 1240-1420 y, inspected at 2x) the two ropes are
  smooth, perfectly straight, constant-diameter cylinders of uniform colour. No sag, no taper, no
  strand twist, no terminated end. They read as two steel pipes or a handrail. The visual complaint
  is word-for-word still true.
- `TubeGeometry(curve, 40, rad, 7, false)` — radius is a constant; nothing varies the diameter.
- **No lashing anywhere on the sledge.** buildSledge (set.ts:108-120) is runners + 7 beams + a pad.
  Spec P4 asks for "lashed corners". Zero code addresses this. Untouched since round 1.

### 8. Flat crescent artifact on the sand — **FIXED**
world.ts:136 `mound.visible = k > 0.01`, and at F=0 k=0, so the mound is not drawn. Nothing at
(x 50-180, y 1215-1250) in the delivered frame. Confirmed in code and in the image.

**Score: 2 FIXED, 4 PARTLY FIXED, 2 NOT FIXED.**

---

## B. New faults introduced this round

### N1. The haul ropes pull the sledge the wrong way. (new, and the most serious of these)
`a = (−SLEDGE.length/2 + 0.1, …)` = x −2.2; `b = (−ROPE_THICK.length * 0.62, …)` = **x −13.64**
(world.ts:46-47). The ropes leave the sledge toward −x. layout.ts:3 defines **+x as "along the haul
road towards the temple"**, and MOUND.at = **[2.8, 0]** — the sand mountain that *"grows in front of
the sledge"* is at +x. So the mound forms ahead of the sledge while the ropes haul it backwards.
Both rope far-ends project **behind the camera** at frame 0 (negative view depth), which is why the
ropes sweep across the frame and exit right instead of running away down the road. Either the rope
anchors or MOUND.at is sign-flipped. This has to be settled before C7 animates the haul, and it
changes the rope rig.

### N2. The teal jug is skewered by a rope.
Jug projects to screen (796, 1306) at 5.01 m; the near rope end projects to (798, 1280) at 5.51 m.
They do not intersect in 3D — the rope is 0.5 m behind — but at this framing the rope runs straight
through the jug's neck. The one cool prop in the lower frame is visually impaled. A 0.15 m move of
either fixes it.

### N3. A reed tuft grows through the right-hand basket and through the rope.
At frame right the P13 tuft and the P14 basket at (−3.81, −1.06) occupy the same spot; the reeds
appear to sprout out of the basket, and the haul rope passes through the clump. Reads as a placement
collision, not as dressing.

### N4. Undocumented deviations from set_spec §3 numbers, with no DEVIATIONS row.
set_spec.md line 4 says *"Every number here goes into layout.ts as a plain number."* Changed without
a deviation entry in RULES.md: statue stone base #d9c08a → **#e0cba4** and cracks 0.35 → **5**
(set.ts:74); fog 22/165 → **38/210**; key strength ×4.5 and fill ×2.45 (lights.ts); `groundCol`
#c79a5e → **#6e4a62**; sky top #8fb6d8 → **#7fb2dc**. Several of these are good calls. None of them
is written down. That is a K13 process miss, not a picture fault.

---

## C. Safety — PASS, clean
No whips. No bound figures or slavery imagery. No religious symbol, no deity mark, no cartouche, no
hieroglyph, no tomb painting. No pyramid shape anywhere — the dune silhouettes are rounded ridges, and
the statue is a statue on a sledge (O19). The milestone board is blank (D2); zero on-screen text in
the frame (K5/D2). The carved face reads as a face — angular, mask-like — and the grooves do not read
as glyphs. O16, O18, O19 all hold.

---

## D. The declared open issue — the lower-60 % crop (91.5 % orange-brown, contrast 13.8)

**I accept it, for a reason the builder did not give, and with a condition.**

The builder's stated argument — "C6 puts the cast, the contact shadows, the blanket and the wet patch
in that region" — is an argument about unbuilt work, and on its own I would not take it. The reason
I accept it anyway is geometric and checkable now:

`desertCam` (layout.ts:66-78) targets `y = 5.1 × 0.38 + 0.22·sin(θ+0.7)` = **1.72-2.16 m** for every
one of the 2030 frames, from a camera at 1.08-1.22 m. **The camera always looks slightly up.** The
horizon therefore sits below frame centre on the entire arc (measured at y ≈ 1000 in this frame), and
sky holds roughly half the frame throughout. Round 1's failure scenario — "the moment the camera tilts
down to hold a character, sky share collapses" — is not in the camera that was built. There is no
framing on this arc where the lower-60 % crop becomes the whole frame. The measured gate (spec §6) is
defined on the full frame, look_and_light §1's 80 % ceiling is written for "a wide shot of a place",
and the delivered wide shot is at 48.1 %, with 22 points of headroom.

**Condition, and it is not optional.** set_spec §4 still calls for **two 74° close shots (the jug, and
Bek)**. Those are not on this arc, they will be low and ground-dominated, and on today's set they
would land near 95 % orange-brown with contrast 12. So:
- at C6, after the cast is in, re-run the hue split on the **lower-60 % crop** and require ≤ 80 %
  orange-brown and green ≥ 8 % there (it is 3.0 % now);
- at C8, measure **each close-shot framing as its own full frame** against spec §6, not just the arc;
- if either misses, that is a colour problem to solve with set dressing, not with a grade.

I do not accept "it will be fine at C6" as closing this. I accept it as deferred, measured, and owned.

---

## E. Verdict

**PASS.**

The question is whether a 67-second film can be animated on this set, not whether the set is finished.
It can:

- The hero object now reads. It has a face at delivery scale, a lap, a seat edge, knees and feet, and
  the gateway silhouette is gone. An orbiting camera will show a carved seated figure from every angle
  on the arc, not eleven more views of a stack of boxes. That was round 1's first and heaviest reason
  for failing, and it is substantially answered.
- Five depth layers read, with an L0 basket cut by the left frame edge at 2.59 m.
- Every measured target in spec §6 passes with margin: L50 57.3 (51-76), L90−L50 21.9 (≥20),
  C90 33.4 (25-41), orange-brown 48.1 % (≤70), blue-violet 50.4 % (≥18), L\*<5 at 0.00 % (≤3).
- The sepia risk is bounded by the camera geometry, not by hope (section D).
- Safety is clean.
- Nothing left on the list requires the set to be rebuilt. The shadow tint is a light/material term and
  a re-render. The ropes have to be re-rigged at C7 anyway to haul. The jug tangent is a 15 cm move.

That is why this is a pass and not a second fail. It is a narrow one. Two named MUST-FIX items came
back untouched or reversed, and that is a poor response to a review.

**Carried as blocking work, to be closed before the full render at C9:**
1. **Fix 4, shadow colour.** Land lit−shadow b\* inside **+2..+12** on both the sand and the statue
   (currently +17 to +28 and +33.8) with **a\* clearly positive in shade** (currently ≈ 0 and −1.2).
   Re-measure, do not re-argue. This is cheap now and a full re-render later.
2. **N1, haul direction.** Resolve the rope anchors against MOUND.at before C7 rigs the haul.

**Carried as should-fix, not blocking:**
3. Fix 7 — rope sag that actually reads, varying diameter, a terminated near end, and the specced
   lashed sledge corners (P4). Owned by C7.
4. N2 and N3 — move the jug off the rope line; separate the tuft from the basket.
5. Fix 1 remainder — open a real arm/torso gap (0.01 m is not a gap) and restore the 14° lean.
6. Fix 5 remainder — fog to the specced 22/165, and get the right-hand dune bank off L\* 47.
7. Fix 3 remainder — palms into shot; add the footprints and sledge ruts.
8. N4 — write the changed §3 numbers into RULES.md DEVIATIONS, or restore them.

Rule O10/O22 note: this was round 2 of 2. It passes, so the owner is not being asked to decide. The
two carried blocking items are the reviewer's conditions on that pass, not new gate work.
