# C4 INDEPENDENT SET REVIEW — silly-science-1 — ROUND 1
Reviewer: independent (did not build this). Image: out/set_1080.png (1080x1920, frame 0).
Date: 2026-12-20.

VERDICT: FAIL

Per-question verdicts:
- (a) hero object reads as a seated carved figure — **MUST-FIX**
- (b) 5 depth layers, foreground cut by the frame edge — **MUST-FIX** (4 read, L0 absent)
- (c) late-afternoon low warm key / coloured shadows — **MUST-FIX** (sun angle is right; shadow colour and b* band are wrong)
- (d) "detailed drawing", 4-6 dense corners, floors never plain — **MUST-FIX**
- (e) sepia rule, no family over 80 % — **PASS on the full frame, with a stated caveat** (see fix 6)
- (f) measured targets, spec §6 vs hue_1080.json — **PASS** (all six measurable rows)
- (g) safety — **PASS** (nothing prohibited is in the frame)

---

## MUST-FIX

### 1. The hero object does not read as a seated figure. It reads as a stepped stack of boxes with a temple gateway on top.
Breaks set_spec.md §1 "Hero object": *"a seated figure of painted limestone … broad calm face"*, and
look_and_light.md §6 *"One hero object per place"*.

The parts are in the code (set.ts lines 79-91: thighs, shins, feet, torso, arms, shoulders, neck, head,
headcloth) but not one of them reads in the frame:
- **No face.** The head (0.70 x 0.82 x 0.74 box, line 87) is a blank cube. No eye, brow, nose, mouth. The
  spec promises a "broad calm face"; the frame delivers a box.
- **The top reads as a trilithon, not a head.** The headcloth band (0.86 x 0.34 x 1.18, line 88) is wider
  than the head in both axes and sits above it, and the two lappets are hidden behind it. The silhouette is
  a horizontal lintel resting on two uprights — architecture, a gateway, not a head in a headdress. That is
  the first thing the eye reads, and it reads wrong.
- **No negative space.** A seated figure is legible from its gaps: between arm and torso, under the knees,
  between the calves, under the chin. The arms (0.32 wide at z ±0.82, line 83-84) merge into the torso
  silhouette from this angle. The whole statue is one unbroken solid.
- **Thighs (1.30 w) and torso (1.22 w) are nearly the same width and flush-stacked**, so there is no lap,
  no seat edge, no hip. The result is a ziggurat: wide slab, narrower slab, narrower slab, lintel.
- **The lean is 2.5°, not 14°.** set.ts line 95 is `g.rotation.z = -STATUE.lean * 0.18`, i.e. 18 % of the
  specced 14° forward lean. The "leaning forward over the knees" posture that would sell "seated" is gone.
- **Stone and wood share one texture.** `paintedStone` renders as strong vertical streaks that are visually
  identical to the sledge's `paintedWood` grain. A limestone statue on a wooden sledge currently looks like
  a stack of wooden crates on a wooden sledge.
- The `inkOutline(statue)` call (world.ts) outlines every internal box edge, not just the silhouette, which
  actively draws the box-stack. set_spec §1 allows only *"a 1.0 px far line on the statue silhouette"*.

**Change:** rebuild P3 so the silhouette alone says "seated person". Cut the headcloth band to narrower than
the shoulders and drop it onto the head, not above it. Carve an actual face (recessed eye sockets, a nose
wedge, a mouth line, a chin) — flat planes are fine, blankness is not. Open real gaps: pull the arms out to
clear the torso so sky shows between them, set the shins back so the knee edge casts a line, drop the
shoulders wider than the torso top. Restore the full 14° lean. Give the stone a different surface language
from the wood (mottled patches / chipped edges, not vertical streaks). Restrict the ink line to the outer
silhouette.
The code comment on layout.ts `desertCam` already admits the problem — *"3/4 view: dead-on, a seated figure
reads as a totem"* — and then ships the totem. A camera angle is not a fix for a shape that has no face.

### 2. Only 4 depth layers read, and there is no foreground cut by the frame edge.
Breaks look_and_light.md §6 *"4-5 depth layers; foreground cut by the frame edge in ≥ 7 of every 10 shots"*
and set_spec.md §1 depth-layer table, row L0 (*"0.6-2.5 m … dune shoulder, reed tufts, a dropped basket,
rope coils — cut by the frame edge"*).

What reads: L4 sky, L3 far dune line, L2 near dune ridge + milestone post, L1 statue/sledge/ropes/tuft/bowl.
**L0 is absent.** The bottom 25 % of the frame (y 1420-1920) is an empty sand plane — nothing enters from
the left, right or bottom edge. The only things cut by the frame edge are the ground plane and the two haul
ropes, and those are L1 (5-13 m), not 0.6-2.5 m.

L0 was built and then framed out: world.ts puts a berm at (-4.6, -3.9) and a second at (-3.2, 3.6), and a
rope coil at (-5.2, 1.1), with a code comment calling them *"cut by the frame edge"* and *"the frame's dark
anchor"*. None of them is in the delivered frame. Of the 14 specced tufts (P13) **2** are visible; of 5
baskets (P14) **0**; of 2 palms (P12) **0** — the palms are at x 34-41 m, 36 m off down the road, and the
baskets are at ±3-6 m but outside the frame.

**Change:** put a real L0 object inside 0.6-2.5 m of the camera and let the frame edge cut it — the rope
coil, two or three baskets and a tuft cluster along the bottom-left, in shade. Do not rely on a berm that
sits beside the camera at frame 0.

### 3. The set is sparse. Zero dense corners, and the floor is plain.
Breaks look_and_light.md §6: *"~4-6 small dense corners per video, each one its own set module"*,
*"Floors never plain: pebbles, marks, joints or reflections"*, *"Repeated pieces with variation"*.

The whole 2.07 MP frame contains roughly eight distinct objects: statue, sledge, two ropes, two reed tufts,
one bowl, one jug, one blank post. **Not one dense corner.** Over half the frame is bare sky; another
quarter is bare sand.

The sand ripples do not reach the screen. set.ts `sandTex` draws ~9.5 ripple lines at `lineWidth = W/420`
(≈2.4 px of a 1024 texture) and then tiles it `SAND.size/4 = 100` times across 400 m — those lines land at
roughly 1 cm wide on screen and mip away to nothing. What is left is three or four hairline squiggles across
the whole foreground. The specced 0.42 m ripple wavelength (P2) is invisible. The ground mesh is also only
220 segments across 400 m (1.8 m per quad), so near the camera the sand breaks into large flat-shaded facets
with hard straight boundaries.

**Change:** build 4-6 actual dressing clusters inside the camera's arc (rad 4.07-6.37 m) — a basket pile with
spilled grain, a rope coil with loose tails, a water-jar group, a tool bundle, a line of footprints and sledge
ruts. Drive the ripples with a shader or a displacement that survives at distance rather than a tiled canvas
line, and subdivide the ground near the road. Move the palms and at least one basket group into shot.

### 4. Shadows are yellow-brown, not the specced plum, and the b* band is missed in both directions.
Breaks set_spec.md §3 rows *"Shadow / contact colour #4a293b (the reference's day value, NOT grey)"* and
*"b* separation: lights − shadows b* +9 (band is +2..+12 by day)"*, and look_and_light.md §4
*"Coloured shadows, never grey"*.

Measured in CIELAB from the delivered PNG:

| Sample | hex | L* | a* | b* |
|---|---|---|---|---|
| spec shadow colour | #4a293b | 21.4 | +18.3 | **−4.9** |
| contact shadow under sledge | #4a3006 | 22.2 | +7.8 | **+28.9** |
| deep contact shadow | #31230a | 14.8 | +3.4 | +17.7 |
| lit sand | #e5c28e | 80.3 | +5.3 | +30.8 |
| statue lit side | #f2c17f | 81.0 | +9.5 | +39.8 |
| statue shade side | #605744 | 37.3 | **+0.3** | +12.4 |

- The ground shadow is **b\* +28.9** where the spec wants **−4.9** — 34 b\* units off, and on the wrong side
  of neutral. There is no plum anywhere in the frame's shadows.
- **Ground b\* separation = 30.8 − 28.9 = +1.9**, below the +2 floor of look_and_light §4. The lit sand and
  its own shadow are the same colour at different brightness. That is exactly the flat look the rule exists
  to prevent.
- **Statue b\* separation = 39.8 − 12.4 = +27.4**, more than double the +12 ceiling, and its shade side is
  a\* +0.3 — a near-neutral grey-brown. That is the "grey shadow" the reference forbids by name.

Root cause: lights.ts defines `PRESET.character.shadow = "#4a293b"` but only hands it to the *character*
light payload (`CharacterLight`). No character exists yet, so the specced shadow colour is applied to nothing
in this frame; the world's shadows are whatever the hemisphere fill happens to produce.

**Change:** tint the world's shadow/occlusion toward #4a293b (hemisphere ground-bounce and/or an AO/shadow
colour term on the sand and stone materials), then re-measure until lit−shadow b\* lands inside +2..+12 on
the sand and on the statue, with a\* staying clearly positive in shade.

### 5. The haze is wrong: the far dunes are darker than the near sand, not lighter.
Breaks look_and_light.md §4 *"Background haze lightens and cools what is far"*, set_spec.md §1 row L3
(*"soft dune line, haze-lightened"*) and §3 *"Fog / haze: near 22 m, far 165 m"*.

lights.ts ships `fog: [60, 420]` — **2.7 × the specced near distance and 2.5 × the specced far distance**.
The result: the far dune ridge measures #5e6b66 = **L\* 44.0, a\* −6.0, b\* +1.1**, against foreground sand
at **L\* 80.3**. The far layer is 36 L\* **darker** and desaturated to near-neutral grey-green. It reads as a
flat grey-green cardboard cut-out behind the statue, not as distance. The caravan silhouette (L3, set_spec
§5 item 3) is invisible at 126 m for the same reason.

**Change:** set fog to the specced 22/165 against `fogColor "#d9e2ec"`, and check that L3 comes out
*lighter and cooler* than L1, not darker.

### 6. The sepia pass is structural, not real: the frame is a blue slab stacked on an orange slab, and any
### character framing goes straight through 70 %.
look_and_light.md §1: *"in a wide shot of a place no family goes over 80 %"*; set_spec.md §7 names the sepia
cast as the biggest risk of the film.

Row-band measurement of the delivered frame:

| region | L50 | L90−L50 | orange-brown | green | blue-violet |
|---|---|---|---|---|---|
| full frame (what was measured) | 58.2 | 21.7 | 51.8 % | **0.4 %** | 47.1 % |
| lower 60 % (a plausible character framing) | 68.9 | **11.3** | **93.3 %** | 0.8 % | 5.1 % |
| lower 50 % | 70.0 | **10.2** | **97.6 %** | 0.8 % | 1.1 % |
| below the horizon | 73.4 | **6.8** | **98.2 %** | 0.9 % | 0.5 % |

Every row above the horizon is 99-100 % blue-violet; every row below it is 94-100 % orange-brown. Both halves
are far past the 80 % ceiling on their own — the 51.8 % headline number is just the average of two monochrome
slabs. The spec §7 countermeasures are not doing the work: the teal jug and blue bowl together are a fraction
of a percent of the frame, the striped blanket belongs to a character who does not exist yet, and the palms
and most of the reeds are off-camera — **green is 0.4 % of the frame and 0.0 % across most of the ground**.

This is not an academic point. The camera sits at 1.08-1.22 m (layout.ts `CAM_H`) and the cast stand 1.65 m;
as soon as C6 tilts down to hold a character, sky share collapses and the shot lands at 93-98 % orange-brown
with contrast at 6.8-11.3 against a ≥20 target. The set will fail K3 and look_and_light §1 the moment it has
people in it.

**Change:** put real cool and green mass into the lower half of the frame before C6 — the palms in shot, a
tuft cluster across the foreground, the baskets with a blue-striped cloth over them, the wet patch readable,
and the plum shadow of fix 4 (which alone moves a large area off the orange wedge). Then re-measure the
*lower 60 %* crop, not only the full frame, and require orange-brown ≤ 70 % there too.

### 7. The haul ropes read as rigid rails, not rope.
Breaks set_spec.md §2 P5 (*"22 m, 0.055 m radius, sag 0.06, 2 strands"*) and P6 (*"sag 0.04"*).
In the frame the two ropes are dead-straight cylinders of constant diameter running off frame-right at a
uniform height — they read as metal pipes or a handrail laid on the sand. No sag is visible, no twist or
strand pattern survives at this scale, and the ends do not taper or terminate. The sledge's specced
*"lashed corners"* (P4) are not present at all: there is no lashing anywhere on the sledge.

**Change:** let the catenary actually sag between the sledge nose and the far anchor, vary the diameter,
give the rope a visible strand twist at the near end, and lash the sledge corners with the same rope.

### 8. A flat crescent artifact lies on the sand to the left of the sledge.
There is a zero-thickness sheet on the ground with a hard dark edge and a blunt cut-off corner at roughly
(x 50-180, y 1215-1250). It has no volume, no shadow and no explanation in the picture. It is the P17 sand
mound (world.ts: `SphereGeometry(1.5, …)` with `mound.scale.set(1.5, 0.001, 1.0)`) rendering its flattened
silhouette at frame 0 instead of being invisible.

**Change:** hide the mound entirely before frame 780 (`mound.visible = false`), or start it from a genuine
zero-radius scale rather than a 0.001 flat plate.

---

## What genuinely works

- **Safety is clean.** No whips, no bound figures or slavery imagery, no religious symbols, no hieroglyphs,
  no cartouches, no tomb painting, no pyramid shapes anywhere in the frame or the dune line. The statue
  carries no inscription and no deity mark; the milestone board (P11) is blank. Deviation D2 is honoured —
  zero on-screen text. Rules O16, O18, O19 all hold on this still.
- **The measured targets in spec §6 all pass** on hue_1080.json: L50 58.2 (51-76), L90−L50 21.7 (≥20),
  C90 34.5 (25-41), orange-brown 51.8 % (≤70), blue-violet 47.1 % (≥18), L\*<5 at 0.00 % (≤3). hue_540.json
  agrees to within 0.1. The two face rows are untested and correctly deferred to C6.
- **The sun genuinely reads low and late, not midday.** Sun elevation computes to 19.8° against the specced
  20°; the statue separates 81 L\* lit against 37 L\* shade; the cast shadows are long and raked; the warm
  horizon halo is there. The §0 noon-vs-sunset conflict was resolved the right way and is flagged in writing.
- **The sledge is the best-built thing in the frame.** Seven cross beams, two runners, nails and knots in the
  wood, correct proportion under the load, and it reads instantly as a wooden sledge.
- **Camera discipline matches §4.** FOV 87.7°, height 1.08-1.22 m (0.65-0.74 × 1.65 m), roll ≤ 0.6°, and the
  orbit is periodic by construction (`u = F/FRAMES`, every term a function of 2πu) — that is the right way to
  guarantee the O6 loop rather than hand-matching frame 2029 to frame 0.
- **The cool props exist and are the right instinct.** The teal jug (#2f7f96) and blue bowl are the only
  non-sepia objects in the lower frame and they do pull the eye. They are simply far too small and too few.
- The spec itself is unusually honest: it names the sepia risk up front, flags the owner conflict, and
  documents D2 and the struck signs. The failures below are execution, not planning.

---

## Bottom line

**This still is not good enough to animate a 67-second film on.** Two of the faults are structural rather
than cosmetic. The hero object — the thing the whole story is about, on screen for most of 2030 frames — does
not read as what the script says it is; a camera that orbits it for 67 seconds will show the same stack of
boxes from eleven more angles. And the colour passes only because this particular framing is half sky; the
moment the camera tilts down to hold a character at C6, the shot is 93-98 % orange-brown with contrast at
half the required floor, which means re-grading the whole set after the cast is already in it.

Fix 1 (the statue), fix 2 (L0 foreground), fix 3 (density) and fix 4 (shadow colour) before re-rendering.
Fixes 5, 7 and 8 are small code changes that can ride along. Then measure the lower-60 % crop as well as the
full frame.

Note for rule O10/O22: this is round 1 of 2. One more failure and the owner decides.
