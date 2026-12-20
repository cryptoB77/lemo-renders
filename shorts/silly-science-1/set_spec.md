# LEVEL SPEC - silly-science-1 "Why He Poured Water on the Desert"
Gate C4. Written BEFORE any set code. Every number here goes into layout.ts as a plain number.
Units: metres. 1 D (head width) = D_SCALE = 0.5 m, as the kit. Standing character ~3.3 D = 1.65 m.
Timeline: 2030 frames at 30 fps (67.67 s), from the real word times in words_en.json.

## 0. Spec conflict resolved (owner must confirm)
The CAST AND SAFETY NOTES say "a noon desert road". The production sheet says "the sun low
over the dunes" (row 7-13 s) and the script's whole engine is "reach the temple by sunset".
Noon and a low sun cannot both be true, and look_and_light.md allows ONE light preset per
time of day. DECISION: late afternoon, sun low behind camera-left. It serves the deadline
the story runs on and matches the production sheet. Flagged to the owner at C4.

## 1. The place
A single straight haul road of packed sand crossing open dunes.

### Haul direction (CB2, settled 2026-12-20, before any rigging)
The temple is at **-x** (never reached, never shown). Everything already built pointed there except two things:
| Item | Before | After | Why |
|---|---|---|---|
| statue face | local -x | unchanged | a statue rides facing where it goes |
| haul ropes | leave the nose towards -x | unchanged; tied at the two runner noses (z +-0.82), splayed 2.1x into a V | the mound piles up between them |
| Tamu's mark | x -2.9 (ahead of the nose at -2.3) | unchanged | the pourer works at the front |
| wet patch P18 | centre x -2.2 (half under the runners) | centre x -3.25, back edge 0.05 m ahead of the nose | water goes in front of the runners |
| sand mound P17 | centre x +2.8 (BEHIND the sledge), grew to 2.0 m | ahead of the nose at -x, back edge 0.05 m ahead, max 1.35 m | sand piles up where the sledge is going; the 2.0 m was a radius-1.5 sphere scaled by the 1.35 number |
| layout.ts comment | "+x towards the temple" | "the temple is at -x" | the only thing that said +x |
Rejected: flipping the ropes to +x (the statue would ride backwards and Tamu would pour behind it).
Measured by CHECK-HAUL (checks.ts), logs/cb2_checks.txt. Nothing religious, no
hieroglyphs, no tomb painting, no whip, no bound figure, anywhere in the set.

### Depth layers (look_and_light 6: 4-5 layers, foreground cut by the frame edge in >= 7/10 shots)
| Layer | Distance | Contents |
|---|---|---|
| L0 foreground | 0.6-2.5 m | dune shoulder, reed tufts, a dropped basket, rope coils - cut by the frame edge |
| L1 action | 3-14 m | the road, the sledge, the statue, the crew, the four named cast |
| L2 near dunes | 18-60 m | three dune ridges with wind ripples, a milestone board, two palms |
| L3 far dunes | 70-170 m | soft dune line, haze-lightened, a caravan silhouette (moving) |
| L4 sky | - | paintedSky over kloppenheim_06_puresky_2k.hdr, low sun halo |

### Hero object (one per place, 2-4x the character in its shot)
THE STATUE: a seated figure of painted limestone on a wooden sledge. Total height 5.1 m
(3.1 x a 1.65 m character). Invented likeness: broad calm face, no crown, no deity marks,
no cartouche. Material kit/painted_wood.ts `paintedStone({ base: "#d9c08a", cracks: 0.35,
metres: 2.2, seed: 1408 })`. Ink outline off on the world (look_and_light 5) except a 1.0 px
far line on the statue silhouette only if the test frame looks flat.

## 2. Parts list (every part, with its material)
| # | Part | Numbers | Material / builder |
|---|---|---|---|
| P1 | Road bed | 3.4 m wide, 0.06 m proud of the sand, 120 m long | paintedStone base #c8a86e, metres 1.4, cracks 0.1 |
| P2 | Dune ground | 400 x 400 m, 5-octave ridge noise, seed 1408, ripple wavelength 0.42 m | custom dune shader, base #e2bd7e -> #f4e0b8 (D3) -> **#eee3c6**, ripple -> **#d3c4a0** (D4 #3) |
| P3 | Statue | h 5.1 m, base 2.2 x 1.4 m, seated, 14 deg forward lean of the upper body about the hip; plinth flat on the pad | paintedStone, base #d9c08a -> #e0cba4 (D3) -> **#e4d4c2** (D4 #4) |
| P4 | Sledge | 4.6 x 2.0 m, runners 0.26 m deep, 7 cross beams, lashed corners | paintedWood({ base: "#9a6b3f", planks: 7, grain 0.5 }) |
| P5 | Haul rope (thick) | 22 m, 0.055 m radius, sag 0.06, 2 strands, tied at the two runner noses, splayed into a V towards -x | Ropes, ropeMat #c9a46a |
| P6 | Haul rope (thin) | 18 m, 0.028 m radius, sag 0.04 | Ropes, ropeMat #d8b878 |
| P7 | Tamu's jug | h 0.34 m, belly R 0.13 m | paintedStone base #2f7f96 (TEAL - anti-sepia) |
| P8 | Water bowl (Bek) | R 0.16 m, h 0.09 m | paintedStone base #3a8ea6 |
| P9 | Reed (Bek) | 1.3 m, R 0.012 m | flatPaint #8fae55 |
| P10 | Haru's gold collar | outer R 0.26 m, 5 rings | paintedMetal("#d8a93a", { metal: 0.55 }) |
| P11 | Milestone board | 1.2 x 0.5 m on a 1.7 m post | paintedWood, BLANK (no lettering, D2) |
| P12 | Palms (2) | h 4.2 / 3.6 m, 7 fronds each | flatPaint trunk #7d5a3a, fronds #5f8a46 |
| P13 | Reed tufts (14) | h 0.3-0.7 m, seed 1408, +-5 % value, +-3 deg hue | flatPaint #7f9b4e |
| P14 | Baskets (5) | R 0.22 m, h 0.26 m | paintedWood base #b07c42 |
| P15 | Donkey's blanket | 0.8 x 0.6 m | cloth(), drawing: 4 stripes #2f6f8f / #d8572f |
| P16 | Tiny flag (donkey gag) | pole 0.22 m, flag 0.10 x 0.07 m | cloth(), #e8e3d4 |
| P17 | Sand mountain | grows in front of the sledge (-x, back edge 0.05 m ahead of the nose), 0-1.35 m, half-length 0.5-1.5 m, half-width 0.4-0.7 m (between the ropes), driven by frame | same dune shader, displaced |
| P18 | Water patch | 1.8 x 2.4 m darkened, wet-sand sheen, alpha ramp | dune shader wet term, #8a6a3e |

### Signs - REMOVED by the owner (deviation D2)
The kit's signage rule (look_and_light.md section 6: 4-8 readable signs, 1-4 words, English,
bold, emissive) is NOT applied to this film. Owner, 2026-12-19: "no on-screen text beyond the
captions". The five boards S1-S5 that this spec previously listed (TEMPLE THIS WAY, SLEDGE
ROAD, WATER, NO SHOVING, DINNER AT SUNSET) are struck out and are not built.
Knock-on: part P11 (milestone board) keeps its post and blank board as a silhouette prop only,
with no lettering; the emissive-bloom setting in section 3 now has no emissive surface to act
on and is inert for this film. Everything else in this spec is unchanged.

## 3. Light (one preset: exterior late afternoon)
| Setting | Value | Source |
|---|---|---|
| Preset | exterior day, low sun | look_and_light 4 |
| Sun direction | [-0.62, 0.34, 0.71] normalised, behind camera-left, 20 deg elevation | visible in frame as the halo |
| Key | mountLight strength 1.25 (x4.5, D3 kept), warm #ffd9a0 -> **#fff6e4 (D4 #5, owner: "I approve the key light colour change #ffd9a0 -> #fff6e4 (D4 #5).")** | strong warm key |
| Fill | sky hemisphere 0.42 (x2.45, D3 kept), skyCol -> **#d0a49a**, groundCol -> **#966660** (D4 #1-2) | rose fill: the shadows carry the colour |
| Shadow / contact colour | #4a293b (the reference's day value, NOT grey) | look_and_light 4 |
| b* separation | lights - shadows b* +9 (band is +2..+12 by day). MEASURED f0 1080: sand +10.9, statue +11.5 (logs/d3_d4_log.md) | look_and_light 4 |
| Sky | paintedSky over kloppenheim_06_puresky_2k.hdr, halo 0.55 | the only HDRI used |
| Fog / haze | near 22 m, far 165 m, horizon colour - lightens and cools L3 | look_and_light 4 |
| Tone mapping | neutral, fixed exposure 1.0, no per-shot change | kit default |
| Bloom | emissive signs only, threshold above the brightest lit sand; faces never bloom | look_and_light 4 |
| Vignette | corner/centre 0.95 | look_and_light 4 |
| DOF / motion blur / grain | none / none / none | look_and_light 3 |

## 4. Camera
| Setting | Value |
|---|---|
| Vertical FOV | 87.7 deg base; 74 deg for the two close shots (jug, Bek) |
| Height | 1.05-1.24 m (0.64-0.75 x 1.65 m character) |
| Roll | <= 2 deg, change <= 2 deg/frame |
| Cuts | <= 12, framings >= 16 frames apart |
| Still frames | <= 8 % |
| Loop (rule O6) | frame 2029 returns to the frame-0 framing: same subject (Tamu pouring), same screen centre (x 0.50, y 0.56), same subject height (0.42 of frame), same camera speed (2.6 px/frame) |

## 5. Living world (look_and_light 6: >= 3 moving things per outdoor shot)
1. Blown sand streamers off the dune crests (always, 2 layers)
2. Heat shimmer band at L3 (always)
3. The caravan silhouette crossing L3 (always)
4. Reed tufts bending in wind (L0, always)
5. Palm fronds (L2, when in frame)
6. The donkey's ears and tail (running gag)
7. Dust puffs from the crew's feet, keyed to footfalls
8. The sand mountain growing (26-38 s)

## 6. Measured targets for the C4 still (checked on the 540x960 frame)
| Metric | Target | Why |
|---|---|---|
| L50 | 51-76 | exterior day |
| L90 - L50 | >= 20 | contrast |
| C90 | 25-41 | saturation |
| Orange-brown share | <= 70 % | SEPIA RISK: a desert is the worst case in the whole kit |
| Blue-violet share | >= 18 % | the sky, the jug, the bowl, the blanket, the shadows |
| Pixels L* < 5 | <= 3 % | no crushed black |
| Face L* (Tamu crop) | 96-99 | look_and_light 2 |
| Face vs background | 1.06-1.17 x background high brightness | the face is the brightest thing |

## 7. Biggest risk
The sepia cast. Sand, wood, rope, baskets and skin are all orange-brown; the reference calls
over 70 % in a wide shot a failure. Countermeasures already in the numbers: a large blue sky
share, blue hemisphere fill, plum-violet shadows (#4a293b) instead of grey, and four
deliberately cool objects (teal jug P7, blue bowl P8, striped blanket P15, green reeds/palms
P9/P12/P13). The 540x960 still is measured for the hue split before anything is animated.
