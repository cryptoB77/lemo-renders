# C6 characters: what was built, what was measured, what stays open

Date 2026-12-20, cloud session, branch ricks-cloud-c4fix. Gate C6 only; nothing is animated (C7) and the camera is still the C4 placeholder orbit (C8).

## Files
| file | what |
|---|---|
| cast.ts | data only: Tamu, Boss Haru, Bek, 4 crew designs, donkey colours. Invented designs, kit card characters. |
| donkey.ts | NEW card-style donkey (the kit has no animals): ink stick legs, hooves, bean body, striped blanket, a head that always faces the camera, half-moon eyes (roll-up eyes for the gag), ears, mane, tail. Pure function of a DonkeyPose. |
| acting.ts | resting stances on the marks (pure functions of the frame: blinks, donkey ears/tail/head). Feet on floorY at each mark. Bodies turn to a FIXED point (the loop camera), haulers half-turned along the haul (-x). |
| layout.ts | CREW_AT (3 haulers per rope, 0.30 m outside the rope V, on the road top), SECTIONS, LINEUP, MARKS_VIEW, PAPYRUS, tuftSpots(), floorY(); Bek and donkey marks moved (below). |
| Desert.tsx / Root.tsx | props cast / lineup / marks / skeleton; compositions DesertCast (film world with cast), CastLineup, CastMarks (1920x1080 stills only). DesertSet (cast off) is untouched. |
| set.ts / world.ts | C6 set dressing, film world only: leeks in all 5 baskets, 3 papyrus bundles; CS2 tuft-through-basket fix. All behind the `dressing` flag. |
| checks.ts | CHECK-CAST feet / crew / clear / spacing, CHECK-DRESS, OPEN lines for C7/C8. |

## Approved C5 still is untouched
`DesertSet` frame 0 at 1080x1920 re-rendered after all C6 work: sha256 b52e97c1...f215c, byte-identical to stills/c5_set_1080x1920.png (logs/c6_set_identity.txt). Every C6 change lives behind `cast` / `dressing`.

## Marks (metres, world): who stands where, every section
At C6 every character keeps its mark in EVERY section (layout SECTIONS, 10 sections from the sentence starts). Nothing appears or vanishes; C7 moves them, C8 decides who is on screen per cut.
| who | mark | note |
|---|---|---|
| Tamu | (-2.9, 0.5) | ahead of the runner noses, by the jug, on the wet patch (CB2 haul to -x) |
| Boss Haru | (3.1, 2.3) | behind the sledge, hands on hips |
| Bek | (-1.3, -1.95) | was (-1.4, -2.1): moved 0.18 m clear of reed tuft 8 and papyrus bundle 0 |
| crew x6 | x = -4.6 / -5.8 / -7.0 on each rope, 0.30 m outside the rope | on the road top (abs z <= 1.52 m) |
| donkey | (3.3, -3.6) | was (4.4, -2.9): it stood inside reed tuft 10 and 3 cm from basket 3 |

## Changes beyond pure addition (please confirm at the C6 stop)
1. **CS2 (C4 reviewer item, carried to C6):** two seeded reed tufts grew through the corner baskets. In the film world each is pushed straight away from its basket until the blades clear the rim by 4 cm. The approved still keeps them as approved.
2. **Set dressing (owner: "fixed with set dressing and not the grade"):** leeks (long green leaves, the crew's rations) in all 5 baskets; papyrus bundles at (-0.1,-2.3), (1.9,-2.4), (0.0,2.7). Two more bundle spots were tried and removed: each lay on a reed tuft (CHECK-DRESS).
3. **Boss Haru:** the kit's furCollar drew a spiky gold star at size 1.3 (first line-up), so his collar is a painted gold band.

## Measurements
- **C6 colour target (lower 60 %: orange-brown <= 80 %, green >= 8 %)**, hue-only split = the metric of record (C4 round-2 reviewer table): PASS on frames 0, 250, 500, 750, 1000, 2000 (worst: f1000 78.8 % / 8.1 %). Before dressing, frame 0 was 80.8 % / 5.8 % with the cast and 83.6 % / 5.4 % without it. The stricter chroma-gated view (C* > 8) passes frames 250-750 only: frames 0/1000/2000 are 81.9-82.4 % orange-brown in that view. logs/c6_colour_540.txt.
- **Frames 1250, 1500, 1750 FAIL** (87.5-89.2 % / 0.7-4.5 % green; f1750 71.6 % / 7.3 %). In those frames the placeholder orbit camera stands between the ropes, or less than 1 m from a hauler: 0.13 m from crew4 at frame 1375 (checks.ts OPEN line). The growing mound fills the lower frame there. C8 replaces this camera. Every C8 shot gets measured on its own.
- **CB1 on cast frames (reviewer SHOULD):** lit-minus-shadow b* sand +10.4 / +10.9, statue +11.5 / +11.3 (band +2..+12), shadow a* >= +7: PASS on f0 and f500. The share of statue shade pixels more than 12 under the lit median is 34-35 %. That margin is still thin, as at C5. logs/c6_cb1_cast.txt.
- **checks.ts:** RESULT PASS (logs/c6_checks.txt). CHECK-HAUL and CHECK-PROPS are unchanged.
- **Render cost:** a 1080x1920 DesertCast still (10 characters + donkey) took 6 s including start-up in this session. The 30-frame set-only test was 33 s at C5. A 30-frame cast test is due at C9.

## Open, carried forward
| id | item | gate |
|---|---|---|
| CS7 | Tamu's mark and the jug fall inside the full mound footprint (frames 780+); the mound is still full at the loop frame | C7/C8 |
| C8-cam | placeholder orbit passes 0.13 m from a hauler and stands between the ropes at frames ~1200-1750; the C8 camera must keep >= 0.8 m from every mark | C8 |
| C7-rope | haulers' hands are at rest (~0.8 m high); the rope at the haulers is ~0.36 m high. At C7 the hands must hold the rope, so the rope's shape must follow the hands. That changes the approved rope: owner's word needed then | C7 |
| CS3 | statue arm/torso gap 0.01 m: fixing it changes the approved still, not done; owner's word needed | owner |
| CS2-jug | the teal jug sits on the rope line from the camera (visual tangent); Tamu picks it up at C7 | C7 |
| edge | frame 0 shows a hauler's head cut by the right frame edge (placeholder camera) | C8 |
