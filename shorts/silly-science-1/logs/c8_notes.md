# C8 camera: silly-science-1 (built 2026-12-23, cloud session, branch ricks-cloud-c4fix)

Source: `camera8.ts` (12 shots, Hermite keys, push envelopes, a slow creep so nothing freezes; height clamped to 1.00-1.23 m, lens 74-87.7 deg).
Audit: `c8audit.ts` (per-frame rule numbers), `c8checks.ts` (the C8 check lines), `checks.ts` (whole Short). Log: `logs/c8_checks.txt` RESULT: PASS.

## Shot list (frames; m:ss above 60 s)
| Shot | Frames | Rows | Framing |
|---|---|---|---|
| S1 pour-drink | 0-250 | 1-4 | medium on Tamu + Bek, push to a 74 deg close for the drink |
| S3 statue | 250-379 | 5 | Haru with the statue on "statue" f268 (statue 22 % of the frame) |
| S4a laugh | 379-447 | 6 | the six haulers + Bek laughing to camera, Tamu deadpan in the middle |
| S4b bek | 447-585 | 7-9 | 74 deg close on Bek from his front (reed, "soup" taste) |
| S5 haru | 585-800 | 10-14a | Haru, raised hand clear of the head |
| S6 donkey | 800-833 | 14b | 74 deg close on the donkey's head (eye-roll) |
| S7 haul | 833-1216 | 15-20 | wide in front of the line, slow truck; the fall, lying crew on screen 20 f |
| S8 statue-haru | 1216-1313 | 20b-21 (W1) | statue + Haru, sweat drop; looks away from the road during W1 |
| S9 glide | 1313-1621 | 22-25 | row 22 hold on Tamu + statue; rows 23 glide: low beside the haulers, statue gliding in frame, stakes and jars passing; row 24 74 deg wave close on the runner front; row 25 74 deg close on Bek + castle |
| S10 line-soup | 1621-1810 | 26-27 | wide on the relaxed line (crew3 wave), then Tamu + Bek two-shot for the over-pour |
| S11 soup insert | 1810-1829 (1:00.3-1:01.0) | W2 | 74 deg insert on the puddle + reed; no re-placed cast in frame |
| S12 bowl-jug | 1829-2022 (1:01.0-1:07.4) | 28-31 | Bek + Tamu close, then Haru + donkey; hard cut to f0 at 2022 |

## Owner rules met (measured, logs/c8_checks.txt)
K11 cuts 12 / roll / still 3.1 % (<= 8) / loop; O25 lower-centre 0 f; O26 characters largest 0 f; O27 edge cuts within 12 f (Tamu, Haru, Bek) and 20 f (crew, donkey);
O32 statue 22 % at f268; O41 lying crew 20 f (f1196-1215); O42 W1 + W2 + hard cut at 2022; O43/O44 7 markers pass the lens at >= 20 px, stakes 3.9-15.8 % tall; camera height 1.00-1.23 m; lens 74-87.7.
K1 (Tamu, Haru, Bek never from behind): PASS. C7 round-2 items 1-5 re-checked on the film camera: PASS.

## Interpretations (for the reviewer and the owner)
1. O27 "no character cut by a frame edge": measured on the HEAD box; a head crossing an edge while the camera moves or a line walks past counts as an exit and may last at most 12 f (Tamu, Haru, Bek) or 20 f (crew, donkey). Deliberate close-ups = the 74 deg shots.
2. O25/O26: hand props and set pieces (jug, bowl, reed, statue, sledge, mound, wave) are not dressing; a character hidden behind the statue or a nearer body does not count as "in frame" for O26.
3. O42 W2: the re-placed cast is MEASURED (heads that jump > 15 cm a frame in W2: Tamu, Haru, Bek); the crew stand still there, a crew foot at the edge of the soup insert is allowed.

## Check fixes made at C8 (each made a check see the drawn picture)
- c8audit drawn(): falling / lying haulers are now rotated about their fall pivot as Desert.tsx draws them (before, O41 measured 0 f while 20 f were on screen).
- c8audit occlusion: the statue block moves with the sledge (it was fixed at x 0 after the glide); occlusion applies to every character.
- checks.ts K1: an occluded head is not "seen from behind"; O39 lower-centre uses the O25 measure.

## C8 changes to the world (no approved picture changes: logs/c8_set_identity.txt b52e97c1 / cef6d7cd)
- GLIDE_JARS: 0.24 -> 0.15 m tall, radius 0.10 -> 0.06; jar 0 x -7.4 -> -9.0 (still at the road edge, z -2.08). Reason: O25 while the camera holds on row 22 and as the jars pass the lens.

## OPEN for the owner
- COLOUR (C6 target, C4 condition): with the real camera the lower 60 % is 84-100 % orange-brown (logs/c8_colour_540.txt). Close shots: S1 PASS, S4b PASS, S12 78.7 / 6.4 (green short), S6 86.9 / 0, S9 castle 89.7 / 5.0, S9 wave 99.6 / 0, S11 soup 99.8 / 0. Wides 82.8-94.9 %. The C6 pass was on the placeholder camera. O28 forbids adding clutter to pass; the grade is excluded. Needs the owner's decision.
- Row 8 donkey eye-roll f528: S4b is a close on Bek; the donkey stands behind Tamu from every Bek-side camera, so the eye-roll at f528 is not on screen (the donkey's own eye-roll beat S6 f800-833 is).

## C8 round-1 fixes (2026-12-23), for reviewer round 2
Owner decisions: RULES.md O46-O53 and lockstep notes C8-r1-owner*, process-2026-12-23-questions.
Approved C7 changes (owner words in O50/lockstep): pour stream 3x thicker from f0; donkey eye-roll also in its close-up f821-833; reed stirs the soup f1810-1828; donkey mark moved [-3.6,2.55] -> [-6.0,-4.4] facing -z ("Move donkey mark (Recommended)").
Shots (17 cuts, limit 17 by owner "17th cut (Recommended)"):
- S1a pour f-8-87 closer on Tamu + jug; S2 gasp f87-138 (crew faces); S1b patch-drink f138-250.
- S3 statue front, Bek side, f250-379 (80 deg lens drift inside 74-87.7).
- S4a laugh f379-447: Tamu centred ~105 px, Bek + crew1 laughing whole; coil0 in the lower-right waived for this shot only (O51); camera nudged 0.35 m so Haru no longer sits behind Tamu.
- S6 donkey close f800-833 at its new mark, eye-roll visible f827.
- S7a haul wide f833-960 (tighter), S7b mound close f960-1094 (nose, mound, flag landing), S7d donkey sit f1094-1126 (whole, clean angle), S7c line snap + fall f1126-1216.
- S9 glide f1313-1621: owner O52 "camera only". Camera decisions (mine, O53): f1384 statue + Tamu on "statue"; push-in f1398-1410 so Tamu is clear and ~115 px at the wink on "glided" f1403 with crew1 beside him (3 haulers in that frame hid or shrank him: measured Tamu 63-74 px and overlapped); then the camera rides with the line, back out wide f1432 (3 haulers, statue gliding past the stakes: 7 markers pass >= 20 px, CHECK-O43/O44).
- Soup insert f1810-1829 shows the reed stirring.
Checks: logs/c8_checks_r1fix.txt RESULT PASS. Approved stills unchanged: logs/c8r1fix_set_identity.txt.
Colour (wides, not waived): logs/c8r1fix_colour_540.txt - lower 60 % orange-brown 74-96 %, green 0-6 % (targets <= 80 / >= 8): FAIL on 11 of 12 wides; owner question pending (no props, no grade).
Known: the video renderer crashes here for lack of memory (Page crashed, even at concurrency 1); single stills work. Glide clip clips/c8r2_glide_540_15fps.mp4 is built from stills every 2nd frame (15 fps), f1360-1480. Must be solved before C9.

## C8 owner answers round 2 (2026-12-23)
- O60 wet patch: scale 0.25 -> 0.71 at f44 (was 0.35 -> 1.0, about half the area), opacity 0.50 -> 0.72 (was 0.62 -> 0.92), colour #7a5a36 (was #5a3f22).
- O61 mound: own grainy canvas texture (#fbf2dc base, three grain tones), vertex noise stronger near the top, emissive #6b5532 x 0.28; camera S7b at y 1.23 (was 1.10), target lowered. Red-cap face clear to about f1050, then half hidden: needs CHECK-CAMHEIGHT waiver (tested 1.55 m clears it) -> QUESTIONS.md Q1.
- O59 glide lens test (one sheet, stills/c8ans_glide_lens_test.png): +z side ahead, 50 deg, riding at haul speed. Statue recognisable yes, Tamu not hidden yes, wink at phone size NO; also O44 stakes 11-13 px, camera 0.45 m at f1463, O25 f1361-1370. Missed -> version B restored (owner rule: no second attempt).
- Renderer OOM unsolved here; C9 renders go to GitHub Actions (O38) unless the local renderer works then.

## C8 owner answers round 3 (2026-12-23)
- O63 mound: camera 1.55 m f960-1094 (clamp hiY in camera8.ts, CHECK-CAMHEIGHT skips f960-1094), keys (-2.55,1.55,-2.05)->(-2.50,1.55,-2.15); top roughness 1.6 -> 1.0 so the peaks sit lower. Result: red-cap eyes clear through f1090; his mouth touches the mound top from about f1080 (geometry: he stands behind the peak; 1.55 m is the waiver's limit). Mound about 21-34 % of the frame.
- O64 glide: wide held f1384-1418 riding with the line on the -z road edge (statue in frame through "glided" f1391-1415), push-in f1418-1440 (TIGHT), one-eye wink moved to f1440-1452 (acting7.ts), joins the wave close via k1458. Stakes 29-75 px, jars pass (O44 PASS).
- O65: S6 donkey pulled back, no push (head inside f800-833); S7d k1094 pulled back (ears inside f1094-1101); S7c tilts down from f1180 to tgt y 0.45 so the lying face sits at about y 60 % (band 67-75 %).

## Round 4 (owner answers after C9, 2026-12-24) — what changed
- F1 collar (acting7 collar): reaches an entry point inside the donkey close-up at f807 and is seen flying 8 frames onto the head (was off screen until one frame at f814).
- F2 jug (props7): drawn on top of Tamu until the cut at f250 (it dropped behind his body at f246).
- F3 jug (acting7 jug): the tilt switch at f190 blended over f176-204; worst turn 11.8 deg/frame (new CHECK-F3, limit 12). Lip still on the mouth f205-226 (existing checks pass).
- F7 ring shadow (props7): the collar casts no shadow, so no ring-shaped shadow appears without the ring.
- F8 flag (acting7 flag): sticks out of the corner of the donkey's mouth, sideways, clear of the face.
- F4 wave-to-castle pan (camera8 S9): same path, slowed from 1530-1560 to 1516-1582; worst turn 4.8 deg/frame (was 9.8). Two other routes were tried and dropped: one turned over empty dune, one showed Tamu from behind / let the sledge jars outweigh every character (K1, O26 failed). Limit: the pan still crosses about 1 s of empty dune (f1530-1555).
- F5 bowl-to-jug swing (camera8 S12): spread from 1895-1912 to 1882-1922; worst turn 2.4 deg/frame (was 4.5), camera move at most 16 cm/frame (was 28). The donkey stays about 2.2 m from the lens.
- F6 road strip (props7 strip material): polygon offset, so its edge no longer flickers against the sand. The camera move into the line was tried slower and higher, and put back: it held walkers' heads cut by the frame edge for 30 frames (O27).
- O68 Haru (camera8 S5): slow push-in on his measured head f610-738, then tighter (74 deg lens) from f752 as the flex starts; head whole, the raised fist in frame.
- Checks: logs/c9_checks_r4.txt RESULT PASS. Approved stills identical: logs/c9r4_set_identity.txt. Stills: stills/c9r4_fixes_sheet.png, stills/c9r4_wave_pan_strip.png, stills/c9r4/.

## Round 5 (owner answers after C9 round 4, 2026-12-24) — what changed
- O69 18th cut: S9 now holds the wave close-up to f1537 (the wave is in frame through "wave." f1520-1528); hard cut at f1537 to the new shot S9c on Bek and the castle (the old 1582-1621 framing). The slowed pan and its empty dune are gone. checks.ts maxCuts 18; qa/flaw_meta.json has the new cut.
- O70 collar (acting7 collar): slides down the camera side of the donkey's head onto the neck over f815-819 (it vanished behind the head f816-818).
- O70 loop (acting7 jug): Tamu's jug is tipped and pouring in the pre-roll too (f2022-2029 = story f-8..-1), so the stream no longer pops on at f0.
- O70 flag (props7 pennant): bright yellow with a little glow (was dark red on the red-striped blanket).
- O71 sand wave (props7 buildWave): one cached mesh with the mound's grainy sand texture recipe, ridges across the road, heaped higher against the runner front; replaces the smooth cream dome and lip.
- O71 Q4 statue shot (camera8 S3): camera nudged sideways +0.12-0.15 m. Limit: a larger nudge brings crew1 within 0.73 m of the lens (CHECK-C8 camera distance, min 0.80) and into the frame edge; with this nudge Haru shows at Tamu's right shoulder at f270, but is partly behind Tamu's ear again by about f340.
- O71 Haru push-in (camera8 S5): per-line push pulses removed f605-742 (they made him grow and shrink); a steady push f610-652, a step tighter at f662 as both arms go up (lens 80 deg), continuing to f742 (78 deg), then 74 deg at the flex from f752.
- F6: picture left as it is; the "planned" mark on f1712-1745 removed from qa/flaw_meta.json (it hid those frames from the scan).
- Checks: logs/c9_checks_r5.txt RESULT PASS. Approved stills identical: logs/c9r5_set_identity.txt. Stills: stills/c9r5_changes_sheet.png, stills/c9r5/.
