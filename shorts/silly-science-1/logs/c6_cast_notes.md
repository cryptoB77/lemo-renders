# C6 characters: what was built, what was measured, what stays open (round 2)

Date 2026-12-20, cloud session, branch ricks-cloud-c4fix. Gate C6 only. Nothing is animated (C7), and the camera is still the C4 placeholder orbit (C8).
Round 1 review: logs/c6_review_round1.md (FAIL, 5 must-fix). This file describes the build after the round-1 fixes.

## Files
| file | what |
|---|---|
| cast.ts | data only: Tamu, Boss Haru, Bek, SIX distinct crew designs (one per hauler), donkey colours. Invented designs on the kit's card characters. Skin #FFFBF5 (round 2, face brightness). |
| donkey.ts | NEW card-style donkey (the kit has no animals): four staggered stick legs, each hoof on the drawn sand under it (donkeyHooves), a draped striped blanket, a head built facing the camera, contact shadow from the real key. Pure function of a DonkeyPose. |
| acting.ts | resting stances on the marks (pure functions of the frame: blinks, donkey ears, tail and head). Every foot sits on the DRAWN floor (floorY = the ground mesh's own triangles off the road). Bodies turn to a fixed point (the loop camera); haulers half-turned along the haul (-x). |
| layout.ts | meshHeight / floorY, COILS, BERM2, marks, CREW_AT, SECTIONS, LINEUP, MARKS_VIEW, PAPYRUS, WATER, SLEDGE_LOAD, tuftSpots(). |
| Desert.tsx / Root.tsx | props cast / lineup / marks / skeleton; compositions DesertCast (film world with the cast), CastLineup, CastMarks (1920x1080 stills only). DesertSet (cast off) is untouched. Character paint-light cheat (below). |
| set.ts / world.ts | C6 set dressing, film world only, all behind the `dressing` flag: leeks on top of 4 baskets, a blue cloth on basket 2, 3 papyrus bundles, the water station, the sledge's water load; reed tufts pushed off baskets AND rope coils. |
| checks.ts | CHECK-CAST feet / hooves / crew / clear / spacing / sections, CHECK-K1 cards, CHECK-DRESS, CHECK-DRESS water, OPEN lines for C7/C8. |

## Approved C5 still is untouched
`DesertSet` frame 0 at 1080x1920 was re-rendered after every round-2 change. Its sha256 is b52e97c1...f215c, byte-identical to stills/c5_set_1080x1920.png (logs/c6_set_identity.txt).

## Marks (metres, world). Every character keeps its mark in every one of the 10 sections (CHECK-CAST sections)
| who | mark | note |
|---|---|---|
| Tamu | (-2.9, 0.5) | ahead of the runner noses, by the jug, on the wet patch (CB2 haul to -x) |
| Boss Haru | (3.1, 1.3) | behind the sledge on the road top, hands on hips (round 1: moved onto the road, his feet floated off-road) |
| Bek | (-1.3, -1.42) | on the road top beside the sledge front; stance changed to both feet down (round 2: his weight -1 stance lifted a toe 5 cm) |
| crew x6 | +z rope: x -4.2 / -6.0 / -7.1; -z rope: x -4.6 / -5.45 / -7.1; z = rope + 0.30 m outside | on the road top. -5.45 was -5.9 (its body stood 1.8 cm into the sand berm berm2) |
| donkey | (3.3, -3.6) | off the road; each hoof on the drawn sand (2 mm air) |

## Changes beyond pure addition (please confirm at the C6 stop)
1. **CS2 tufts:** in the film world, FIVE seeded reed tufts (round-2 reviewer count; earlier notes said four) are pushed straight away from the nearest basket or rope coil until their blades clear it by 4 cm. The approved still keeps them as approved.
2. **Set dressing (owner: "fixed with set dressing and not the grade"):**
   - Leeks (the crew's rations) sit on top of four baskets.
   - A folded blue cloth covers basket 2 (its leeks had hidden the jug).
   - Papyrus bundles lie at (-0.1,-2.3), (1.9,-2.4) and (0.0,2.7).
   - **NEW in round 2, the water station:** a blue linen cloth 0.8 x 1.05 m at (-2.91, -2.33), off the road, laid 4 cm over the drawn sand, with two blue-glazed water jars.
   - **NEW in round 2, the sledge's water load:** a folded blue blanket across the two front cross beams, with a flap over the front beam's face and two more jars on it. Reviewer N1: the rear jar moved from x -1.42 to -1.62 (its lip was 1.9 cm into the statue's feet); CHECK-DRESS sledge load: 7.0 cm clear. It moves with the sledge at C7.
   - Both are story props: the water that gets poured.
3. **Boss Haru:** the kit's furCollar drew a spiky gold star at size 1.3, so his collar is a painted gold band.
4. **Character paint-light cheat:** the characters' paint light keeps the real key's height but swings 70 % of the way round towards the camera (CHAR_FRONT 0.7). The contact shadow under each body stays on the real sun. Without it, the faces in the loop framing were in their own shade (L* 61.7). The set keeps the real sun.

## Measurements
- **C6 colour, gated metric of record** (look_and_light section 1; C* > 12; orange-brown 30-110 deg, green 110-200 deg).
  - Target: lower 60 % at most 80 % orange-brown and at least 8 % green.
  - The 7 scored frames (0, 250, 500, 750, 1000, 2000, 2029) PASS. After the reviewer fixes, the worst is f1000 at 78.2 % orange-brown; the lowest green is 8.8 % (f0, f2029). The margins are thin: 0.8 points of green, 1.8 points of orange-brown.
  - Before the round-2 dressing, the same metric gave f0 86.6 %, f1000 84.6 % and f2029 86.7 %.
  - Excluded: frames 1250 and 1500 (84.6 / 86.3 %), because the placeholder camera there stands under 1 m from a hauler; C8 replaces it. Frame 1750 is 36.1 % orange-brown.
  - Evidence: logs/c6_colour_540.txt.
- **Faces:** Tamu's face is L* 93.4 against the 96-99 target. Face / frame L90 is 1.11 against the 1.06-1.17 band, a PASS. The last 2.6 L* would need a stronger character key, which is a D3 value, so it is not changed (logs/c6_face.txt). This is an OWNER QUESTION.
- **CB1 on cast frames:**
  - Sand lit-minus-shadow b* is +10.6 (f0) and +11.2 (f500); statue +11.5 and +11.3. All are inside the +2..+12 band, and shadow a* is at least +7: PASS.
  - The share of statue shade pixels more than 12 under the lit median is 33-37 %, the same thin margin as at C5.
  - Evidence: logs/c6_cb1_cast.txt.
- **checks.ts:** RESULT PASS (logs/c6_checks.txt). The feet check uses the kit's solvePose ankles and toes after the size scaling, measured against the drawn floor under each foot. Clearances cover body discs and every foot against baskets with leeks or cloth, the jug, bowl, sledge, 3 coils, both berms (the part above the road), papyrus with umbels, the water station and the pushed tufts. The donkey's whole footprint, head included, is checked too.
- **Render cost:**
  - A 1080x1920 DesertCast still takes about 6-7 s including start-up; five 1080 stills took 34 s.
  - Ten 540x960 frames took 75 s, about 7.5 s each including start-up.

## Open, carried forward
| id | item | gate |
|---|---|---|
| CS7 | Tamu's mark falls inside the full mound footprint (frames 780+), and the mound is still full at the loop frame | C7/C8 |
| C8-cam | the placeholder orbit comes under 1 m from a mark on frames 1120-1839 (closest 0.09 m from a hauler at frame 1663). The C8 camera must keep at least 0.8 m from every mark | C8 |
| C7-rope | the haulers' hands are at rest; at C7 the hands must hold the rope, so the rope's shape follows the hands. That changes the approved rope: owner's word needed then | C7 |
| N2 (fixed) | donkey tail tuft was 8.4 cm under the uphill sand and its flat shadow plane 5-6 cm under at the corners: tail held 1.5 cm over the sand, shadow is now a grid draped on the floor (CHECK-CAST donkey tail+shadow) | C6 |
| C7-donkey | donkey sit pose: legs ignore the body pitch. Unused at C6 (sit = 0, checked) | C7 |
| CS3 | statue arm/torso gap of 0.01 m. Fixing it changes the approved still, so it is not done. Owner's word needed | owner |
| face | face L* 93.4 (reviewer 94.2) vs 96-99. Reviewer: the skin red channel is already at 254; the gap comes from the warm TINT of the character light, not its strength. Closing it needs a whiter character-light colour (D3/D4) or an accepted deviation | owner |
| edge | frame 0 shows a hauler's head cut by the right frame edge (placeholder camera) | C8 |
