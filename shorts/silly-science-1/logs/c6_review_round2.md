# C6 INDEPENDENT REVIEW, ROUND 2 (characters) - silly-science-1

**VERDICT: PASS WITH CONDITIONS.** Two small new must-fix items (a jar inside the statue's toes; the donkey's tail and shadow under the sand) and three decisions for the owner. No third review round is needed if the two fixes each come with a check line.

Reviewer: independent (did not build this; edited no code, still or other log). Date 2026-12-20. Last allowed round.

What I did myself:
- Re-rendered DesertSet f0 at 1080x1920: sha256 b52e97c1cd17cb6e0edb6d93d8a8ada3ab797936869ba6dac4c7cce4e59f215c, equal to stills/c5_set_1080x1920.png. lights.ts is untouched (13:35, before the C6 work) and has no cast/dressing switch.
- Re-ran checks.ts: RESULT PASS, output identical to logs/c6_checks.txt.
- Rendered DesertCast f0, 250, 500, 750, 1000, 1250, 1500, 1750, 2000, 2029 at 540x960, f0 and f1000 at full size, CastLineup, CastMarks. My f0, line-up and marks renders are byte-identical to the stills in stills/ (the stills are current).
- Built the real geometry in node (ground mesh, sledge, statue, tufts with the world.ts push, baskets, leeks, cloths, papyrus, water station, sledge load, all nine kit characters with `buildCharacter`, the donkey with `buildDonkey`) and measured the meshes themselves: out/review3/measure.ts, m2.ts, measure.txt.
- Wrote my own colour script (own CIELAB code): scratchpad review3/col.py.
- Crops: /tmp/claude-0/s/739249193370/scratchpad/review3/ (sheet0.png, sheet1.png, crop_load_f0.png, crop_load_f1000.png, crop_station.png, crop_tamu.png, crop_donkey_marks.png, crop_marks_mid.png, facebox_tamu.png).

## Round-1 must-fix table

| # | Item | Verdict | My evidence |
|---|---|---|---|
| 1 | Off-road floor | **FIXED** (feet and hooves) | `meshHeight` equals a raycast on the real ground mesh on 4000 points (max error 0.000 mm). Haru and Bek now stand on the road. Lowest drawn point of every person is within 0.05 mm of the road top, at f0, f700, f1500. Donkey front hooves +2.0 mm over the drawn sand; hind hooves: centre +2 mm, uphill edge 3.5 mm in. The donkey's tail and shadow are a new fault (N2). |
| 2 | Gated colour metric | **FIXED** | My numbers match logs/c6_colour_540.txt within 0.2 on every frame (table below). Done with dressing: DesertSet is byte-identical, the grade and lights are untouched. Ledger line and script header corrected. |
| 3 | Tamu like crew 2 | **FIXED** | Six crew designs, one per hauler, no twins, none in teal + ochre. Clear in the line-up and the marks view. |
| 4 | Clearance check gaps + K1 assert | **PARTLY** | In now: every foot, 3 coils, both berms, pushed tufts, papyrus umbels, donkey footprint, CHECK-K1 (lean <= 0.08, sit 0), K1 row reworded. crew1 is 27 cm from the coil (was 4.2 cm inside). Still not in the check: the thin rope P6 and the haul ropes for non-crew (asked in round 1), and the new sledge load is in no check at all, which is how N1 got through. |
| 5 | Face L* | **PARTLY** | Tamu's face at f0, my measure: L* median 94.2 (builder 93.4), p90 95.1, against 96-99. Face / frame L90 = 1.12, inside 1.06-1.17. Short by about 2 L*. Logged as an owner question, not yet accepted (owner item O1). |

## My numbers

**Colour, lower 60 %, C* > 12, OB 30-110 / G 110-200 / BV 200-320 / PR 320-30 (target OB <= 80, G >= 8):**

| frame | OB | G | BV | PR | result |
|---|---|---|---|---|---|
| f0 | 77.7 | 8.8 | 11.3 | 2.3 | PASS |
| f250 | 76.1 | 15.4 | 7.3 | 1.2 | PASS |
| f500 | 73.1 | 21.2 | 4.9 | 0.8 | PASS |
| f750 | 66.9 | 25.9 | 5.0 | 2.2 | PASS |
| f1000 | 78.6 | 9.6 | 8.7 | 3.1 | PASS |
| f1250 | 84.5 | 2.4 | 9.8 | 3.3 | FAIL (excluded: placeholder camera, C8) |
| f1500 | 86.2 | 1.8 | 7.6 | 4.5 | FAIL (excluded: placeholder camera, C8) |
| f1750 | 35.2 | 14.0 | 26.1 | 24.7 | passes, but a hauler fills the frame |
| f2000 | 74.1 | 9.2 | 13.2 | 3.5 | PASS |
| f2029 | 77.1 | 8.9 | 12.0 | 2.0 | PASS |

- At full size: f0 77.9 / 8.7, f1000 78.8 / 9.6. Same result.
- The margins are thin: green passes by 0.8 points at f0, orange-brown by 1.4 points at f1000.
- Full frame at f0: OB 44.5, BV 49.6 (spec section 6: OB <= 70, BV >= 18): PASS.

**Round-2 props, measured on the real meshes:**

| what | measured | result |
|---|---|---|
| Water station cloth top over the drawn sand | 3.99-4.06 cm over the whole cloth | K8 PASS |
| Cloth hem / white border | hem drops to 0.49 cm (a vertical edge, by design); border 4.3 cm | ok |
| Station to road edge / coil 2 / tufts 3 and 8 / baskets / bowl | 10.5 / 9.5 / 24.6 and 24.5 / 28-35 / 45 cm | clear |
| Station to Bek / crew4 | 82 / 115 cm | clear |
| Station jars on the cloth | sand slopes 5.8 % there: each jar foot is 4.8 mm into the cloth uphill, 4.8 mm off it downhill | note |
| Sledge blanket to the wood under it / flap to the beam face | 0.2 cm / 1.3 cm; no vertex inside the wood | contact ok; K8 by the letter, see SHOULD |
| Sledge load to the ropes | 18.1 and 41.1 cm | clear |
| **Rear sledge jar (-1.42, 0.14) against the statue** | **7 jar vertices are inside the statue: the lip is 1.9 cm into the underside of the toes** | **FAIL (N1)** |
| Front sledge jar (-1.74, -0.36) | nothing above it; 19 cm ahead of the toes | clear |
| Leeks over the basket lids | lowest leaf 0.3-0.5 cm over the lid (round 1: through it) | fixed |
| Papyrus | bundle 0: 6 mm into the sand; bundles 1, 2: 1.3-1.4 cm over it | note |
| Cast to cast, nearest meshes | 33 cm (crew4 / crew5) | clear |
| Haulers to their rope (mesh to rope surface) | 5.3 / 6.5 / 8.0 cm (+z row), 16-26 cm (-z row) | clear |
| crew6 to the thin rope; Tamu to a haul rope; Tamu to the jug | 19 cm; 31 cm; 19 cm | clear (not in the check) |
| crew5, crew6 against berm2 | both outside the berm's solid | clear |

**Safety and story:** the new props are plain blue cloths with a white border and plain blue-glazed jars. No symbol, no text, no whip, chain or bound figure. Names and designs are invented. Nothing is switched off on any frame (Desert.tsx builds all nine people and the donkey every frame).

## NEW MUST-FIX (conditions of this pass)

**N1. A sledge jar stands inside the statue's toes.**
- The statue's feet overhang the plinth to sledge x -1.40, with their underside at 0.97 m. layout.ts SLEDGE_LOAD only allows for the plinth ("6 cm clear of the plinth at -1.10").
- The rear jar at (-1.42, 0.14) is 0.994 m tall at the lip, so the lip is 1.9 cm inside the stone on its rear half.
- It shows: in crop_load_f0.png and crop_load_f1000.png both jar necks run into the toe block, as if the jars hold the statue up.
- Fix: move that jar forward (centre at x <= -1.55 clears the toes by 4 cm) or use a shorter jar. Add a check line for the sledge load against the statue (feet included), the pad and the ropes.

**N2. The donkey's tail and contact shadow are under the sand.**
- The mark (3.3, -3.6) lies on a slope, across a crease of the ground mesh (vertex row at z = -3.64).
- The tail tuft at (3.32, -4.27) is 8.4 cm under the drawn sand; about half of it is buried.
- The body's contact-shadow plane is 5.3-5.8 cm under the sand at all four corners, so only a strip along the crease shows (crop_donkey_marks.png: a faint smudge). The hind hoof shadows are 2.5 cm under on their uphill half.
- CHECK-CAST hooves measures the four hoof centres only, so it passes.
- Fix: move the donkey onto one flat facet, or lift the tail and lay the shadow in pieces on the sand. Extend the check to the tail and the shadow corners.

## Items for the OWNER's decision

- **O1. Face brightness.** L* 94.2 (builder 93.4) against 96-99; the face is 1.12 x the background highlights, which passes. The face pixels are RGB 254 / 237 / 212 (b* +13.7): red is already at the top. So the gap is the warm tint of the character light, not its strength. Closing it means a whiter character light colour (a D3/D4 value), or accepting 94 as a deviation. logs/c6_face.txt says "a stronger key"; that would only clip.
- **O2. The character paint-light cheat** (Desert.tsx CHAR_FRONT 0.7). The cast is shaded as if lit from the camera's side, while the set is lit by the real sun, which is behind them. Contact shadows stay on the real sun. It follows the camera. Without it the faces are L* 62. No D3 strength or colour was changed.
- **O3. The film world is no longer the approved picture.** Added, film only: leeks on four baskets, a blue cloth on one, three papyrus bundles, the water station (cloth and two jars), the sledge blanket with two jars. Five reed tufts moved (the notes say four). At f0 the two station jars (0.42 m) are the biggest saturated objects in the lower frame and stand nearer the lens than Tamu; his own teal jug is 0.34 m. The colour target passes only because of these props.
- **O4. Still open from before:** CS3 statue arm gap; the rope shape once hands hold it (C7).

## SHOULD

- Checks: add the thin rope and the haul ropes for everyone to CHECK-CAST clear. The check replays the tuft push with a reach circle while world.ts uses a bounding box: not the same rule (my mesh measure found no contact).
- K8 by the letter (>= 4 cm): sledge flap 1.3 cm off the beam face; basket cloth top 3.2 cm over the rim, skirt 2.3 cm off the sides. Make them 4 cm, or have the owner say K8 means flat overlays only.
- The sledge blanket reads as a rigid blue slab and the station cloth as a tray with a thick side. Soften the edges if cheap.
- Level the two station jars (5 mm in / out of the cloth). Papyrus 0 is 6 mm in the sand.
- Notes: five tufts move (0, 1, 2, 5, 13 by 18 / 9 / 40 / 33 / 3 cm), not four. Tufts 0 and 2 end 2.5 cm apart, tufts 5 and 10 3.9 cm.
- CHECK-CAST hooves prints "2.0 mm over" while the hind hoof's uphill edge is 3.5 mm in. Measure the hoof's lowest point on the slope.
- Still as in round 1: the reed tuft behind Tamu's hand reads as a bunch he holds (crop_tamu.png); his headband reads as a cap; the line-up still is in shade (lilac-grey skin); the leeks read as 1.0 m green planks.
- crew4's tunic (#1F8A70) is close to Tamu's (#0E857F, delta E 12). They differ by head only (hair against the ochre band). A greener tunic would settle it.
- crew6's toe is 1 cm from the road edge (z -1.69 against 1.70).

## CARRY to C7 / C8

- C8: the placeholder camera passes 0.37 m from the leek leaves at f830 and is under 0.5 m from them for about 148 frames (the wall of green at f500-750). It is under 1 m from a mark on 714 frames. The C8 camera must keep its distance from the dressing as well as from the cast.
- C8: f1250 and f1500 stay failed on colour until a real shot replaces them; every real shot is measured with the gated split, and Tamu's face L* wherever he is held. The f0 hauler's head is cut by the right edge.
- C7: CS7 (Tamu's mark is inside the full mound; the mound must not exist at the loop frames). The full mound spans x -5.35 to -2.35; the sledge load's front is at -2.05 and must stay clear as both move.
- C7: hands on the rope; donkey sit pose; Haru's collar prop; the jug on the rope line.
