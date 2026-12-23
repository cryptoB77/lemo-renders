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
