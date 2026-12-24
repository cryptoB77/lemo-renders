# C10 plan-vs-build audit: silly-science-1 (2026-12-24)

Picture checked: the C9 test render 3 (`out/c9d/silly-science-1_c9r5_nocaptions_1080.mp4`, 540 copy `renders/silly-science-1_c9r5_test_nocaptions_540.mp4`), closed by the owner ("Q1: A. Close C9 now and go to C10").
Checks: `logs/c9_checks_r5.txt` RESULT PASS. Row stills: `stills/c10/rowNN_fFRAME.jpg`, sheet `stills/c10_rows_sheet.jpg`.

## 1. Style pick (STYLE-PLAN, style_pick.md)

| Row | Role | Style | Status | Evidence |
|---|---|---|---|---|
| 1 | Spine / main picture | ricks-clips look (flat 2D cards in a painted 3D world) | BUILT | the whole film: renders/silly-science-1_c9r5_test_nocaptions_540.mp4; review logs/c9r5_review.md PASS |
| 2 | Mechanism cutaway (MUST) | animated-svg look: grains and water bridges, desert palette, textless, 4 s | BUILT as a standalone clip (O5); NOT YET CUT IN (O4) | clips/silly-science-1_c10_mechanism_insert_1080.mp4 (120 f), stills/c10_insert_sheet.png, source Insert.tsx (composition MechanismInsert). Drawn as React SVG in the same Remotion pipeline, not with the animated-svg skill's HyperFrames renderer (no new install, $0). Cutting it in adds 2 cuts (to 20, over the owner's limit of 18): owner question. |

## 2. Production sheet, one row per sentence

| Row | Frames | Sentence | Anchor | Built | Still |
|---|---|---|---|---|---|
| 1 | 0-68 | Tamu poured his last water onto the sand. | "water" f20 | BUILT (reviewer checks the picture matches) | stills/c10/row01_f20.jpg |
| 2 | 87-121 | Two hundred men gasped! | "gasped" f110 | BUILT (reviewer checks the picture matches) | stills/c10/row02_f110.jpg |
| 3 | 138-176 | The sand drank it instantly! | "instantly" f165 | BUILT (reviewer checks the picture matches) | stills/c10/row03_f165.jpg |
| 4 | 194-234 | Tamu licked the empty jug. | "licked" f205 | BUILT (reviewer checks the picture matches) | stills/c10/row04_f205.jpg |
| 5 | 250-362 | You see, the statue had to reach the temple by sunset or nobody got dinner. | "statue" f268, "sunset" f310, "dinner" f350 | BUILT (reviewer checks the picture matches) | stills/c10/row05_f268.jpg |
| 6 | 379-428 | Soon, nobody would be laughing. | laugh peak on "laughing" f415 | BUILT (reviewer checks the picture matches) | stills/c10/row06_f415.jpg |
| 7 | 447-492 | Bek stirred the sand with a reed. | "stirred" f455 | BUILT (reviewer checks the picture matches) | stills/c10/row07_f455.jpg |
| 8 | 508-530 | Water in the desert? | "desert" f525 | BUILT (reviewer checks the picture matches) | stills/c10/row08_f525.jpg |
| 9 | 542-566 | Are we making soup? | "soup" f560 | BUILT (reviewer checks the picture matches) | stills/c10/row09_f560.jpg |
| 10 | 585-612 | Boss Haru's plan. | "plan" f605 | BUILT (reviewer checks the picture matches) | stills/c10/row10_f605.jpg |
| 11 | 626-641 | More men. | "men" f635 | BUILT (reviewer checks the picture matches) | stills/c10/row11_f635.jpg |
| 12 | 655-699 | And then even more men! | "more" f685 | BUILT (reviewer checks the picture matches) | stills/c10/row12_f685.jpg |
| 13 | 709-729 | That's engineering! | "engineering" f725 | BUILT (reviewer checks the picture matches) | stills/c10/row13_f725.jpg |
| 14 | 745-833 | He flexed so hard his collar flew off and hit the donkey. | "flexed" f760, "hit" f815 | BUILT (reviewer checks the picture matches) | stills/c10/row14_f760.jpg |
| 15 | 833-923 | A whole crew grabbed the rope and pulled the wooden sledge. | "grabbed" f850, "pulled" f895 | BUILT (reviewer checks the picture matches) | stills/c10/row15_f850.jpg |
| 16 | 936-1016 | It dug in and a mountain of sand grew in front of it. | "mountain" f975 | BUILT (reviewer checks the picture matches) | stills/c10/row16_f975.jpg |
| 17 | 1025-1082 | The donkey planted a tiny flag on top. | "top" f1075 | BUILT (reviewer checks the picture matches) | stills/c10/row17_f1075.jpg |
| 18 | 1094-1117 | It had seen enough. | "enough" f1112 | BUILT (reviewer checks the picture matches) | stills/c10/row18_f1112.jpg |
| 19 | 1129-1153 | The rope snapped. | "snapped" f1140 | BUILT (reviewer checks the picture matches) | stills/c10/row19_f1140.jpg |
| 20 | 1168-1222 | Two hundred men fell flat on their backs. | "flat" f1195 | BUILT (reviewer checks the picture matches) | stills/c10/row20_f1195.jpg |
| 21 | 1237-1289 | The statue hadn't moved an inch. | "inch" f1280 | BUILT (reviewer checks the picture matches) | stills/c10/row21_f1280.jpg |
| 22 | 1313-1369 | Tamu and a hundred friends took a thinner rope. | "thinner" f1355 | BUILT (reviewer checks the picture matches) | stills/c10/row22_f1355.jpg |
| 23 | 1384-1424 | The statue glided. | "glided" f1405 | BUILT (reviewer checks the picture matches) | stills/c10/row23_f1405.jpg |
| 24 | 1457-1528 | Dry sand piles up in front of a sledge like a wave. | "wave" f1520 | BUILT (reviewer checks the picture matches) | stills/c10/row24_f1520.jpg |
| 25 | 1547-1607 | Wet sand sticks together like a sandcastle. | "sandcastle" f1600 | BUILT (reviewer checks the picture matches) | stills/c10/row25_f1600.jpg |
| 26 | 1621-1727 | In a lab, scientists found the right dampness roughly halves the pull. | "halves" f1700 | BUILT (reviewer checks the picture matches) | stills/c10/row26_f1700.jpg |
| 27 | 1727-1810 | But too much water and you really do get soup. | "soup" f1800 | BUILT (reviewer checks the picture matches) | stills/c10/row27_f1800.jpg |
| 28 | 1829-1846 | Bek got a bowl. | "bowl" f1844 | BUILT (reviewer checks the picture matches) | stills/c10/row28_f1844.jpg |
| 29 | 1856-1884 | He didn't say a word. | "word" f1880 | BUILT (reviewer checks the picture matches) | stills/c10/row29_f1880.jpg |
| 30 | 1910-1980 | Boss Haru carried Tamu's jug for the rest of the day. | "jug" f1945 | BUILT (reviewer checks the picture matches) | stills/c10/row30_f1945.jpg |
| 31 | 1993-2021 | The donkey drank first. | "first" f2018 | BUILT (reviewer checks the picture matches) | stills/c10/row31_f2018.jpg |

## 3. RULES.md, every rule

| Rule | Rule (short) | Status | Evidence |
|---|---|---|---|
| K1 | Characters are 2D cards: face always to camera, body turns only round the vertical axis, never a 3D volume pup | MEASURED PASS | CHECK-K1 PASS |
| K2 | Everything sharp; blur only towards the edges and only sometimes | see evidence (owner decision, process or visual) | eye, contact sheet C12 |
| K3 | Varied colour; no sepia cast, no purple or dirty-pink cast on walls and skies | see evidence (owner decision, process or visual) | flaw_scan.py colour cast, C9 |
| K4 | Word-by-word subtitles always on: one white word, black outline, centred at y = 1344 | C11/C12 (captions not built yet) | CHECK-CAP (captions y), C11/C12 |
| K5 | No on-screen text except signs that belong to the world | MEASURED PASS | CHECK-NOTEXT PASS |
| K6 | Music very low; no sound effect that sounds like a voice | pending C11 (owner: O14 "none" vs O45 channel default) | O14, O45 |
| K7 | Nothing placed 'in the air' by eye: contacts come from numbers | see evidence (owner decision, process or visual) | checks.ts checkContacts (C7) |
| K8 | Anything laid over a surface sits at least 4 cm above it | see evidence (owner decision, process or visual) | checks.ts clear/air (C7) |
| K9 | Something new at least every 2.5 s (1 fps alike-frame test) | see evidence (owner decision, process or visual) | flaw_scan.py alike frames, C9 |
| K10 | A frame with over 35 % near-white pixels fails | see evidence (owner decision, process or visual) | flaw_scan.py near-white, C9 |
| K11 | At most 10-12 cuts; framings at least 16 frames apart; roll at most 2 deg/frame; still frames at most 8 % | see evidence (owner decision, process or visual) | checks.ts checkCamera (C8) |
| K12 | Study a style by measuring; never copy another channel's script, character, shot, frame, voice or sound | see evidence (owner decision, process or visual) | originality check (W3, waived to web chat) |
| K13 | Every mistake becomes a check | see evidence (owner decision, process or visual) | this file |
| O1 | The voice is ALREADY made and ALREADY sped up 1.2x. Never generate a new take. Never apply atempo again. Run v | see evidence (owner decision, process or visual) | CHECK-VOICE-SHA (sha256 must equal 528774d9...040be), C3 |
| O2 | The same audio is used by the other engine in the comparison: it must not change | see evidence (owner decision, process or visual) | CHECK-VOICE-SHA re-checked at C11 mux |
| O3 | Budget cap $0. Voice $0 (already made), Suno 0, Kie 0. ANY spend needs a new yes | see evidence (owner decision, process or visual) | spend ledger, every gate |
| O4 | Insert: grains-and-water-bridges cutaway, desert palette, 4 s maximum, on "like a sandcastle" | BUILT standalone, NOT YET CUT IN | 120 f = 4.0 s (ffprobe); cut-in needs 2 more cuts (limit 18, O69): owner question |
| O5 | The insert is built as a STANDALONE clip and looked at BEFORE it is cut in | BUILT, looked at | clips/silly-science-1_c10_mechanism_insert_1080.mp4, stills/c10_insert_sheet.png |
| O6 | The last row is the loop: it ends on Tamu pouring again, same subject, centre, size and camera speed as frame  | MEASURED PASS | CHECK-LOOP PASS |
| O7 | The production sheet is expanded to ONE ROW PER SENTENCE with anchor words and frames from the REAL word times | see evidence (owner decision, process or visual) | expanded sheet shown after C3 |
| O8 | Target length 1:08; the voice decides | MEASURED PASS | CHECK-DUR PASS |
| O9 | At C5 STOP and show the set still; wait for the owner's words before animating | see evidence (owner decision, process or visual) | C5 gate |
| O10 | If the C5 set still fails the independent reviewer TWICE, stop and tell the owner so he can decide | see evidence (owner decision, process or visual) | C4/C5 |
| O11 | At C9 report render cost and measured minutes in ONE LINE before the full render, and note how long the whole  | see evidence (owner decision, process or visual) | C9 |
| O12 | Everything runs in the FOREGROUND; nothing detached | see evidence (owner decision, process or visual) | every command |
| O13 | Job is ONLY the video: no title, description, tags, thumbnail text or schedule. Never publish or upload | see evidence (owner decision, process or visual) | C13 |
| O14 | Music: none (test film) | see evidence (owner decision, process or visual) | CHECK-NOMUSIC (no music track in the mix), C11 |
| O15 | Channel undecided: this is a test film for an engine comparison, so no channel profile | see evidence (owner decision, process or visual) | - |
| O16 | Never show whips, slavery imagery, religious symbols or a real tomb painting | see evidence (owner decision, process or visual) | asset/prop review, C4 and C12 |
| O17 | The narration says "scientists found", never "the Egyptians did this" | MEASURED PASS | CHECK-WORDING PASS |
| O18 | The word "pyramid" does not appear in the film | MEASURED PASS | CHECK-PYRAMID PASS |
| O19 | A giant STONE STATUE on a wooden sledge, never pyramid stones | see evidence (owner decision, process or visual) | set spec review, C4 |
| O20 | Invented characters only: no real names, no real person, no third-party character | see evidence (owner decision, process or visual) | cast.ts review, C6 |
| O21 | If raw.githubusercontent.com is refused, name the exact host; never a workaround host | see evidence (owner decision, process or visual) | C3 |
| O22 | Opus 5 is the model for this build (5.5 not available); say so if the C5 set fails the reviewer twice | see evidence (owner decision, process or visual) | C5 |
| O23 | (C6, 2026-12-20) "accept L* 93-94 as is": face L* 93-94 is accepted; ratio to frame L90 stays 1.06-1.17 | owner decision recorded | C6/C12 face crop |
| O24 | (C6) character paint light turned towards the camera: "keep" | see evidence (owner decision, process or visual) | C6 |
| O25 | (C6) "keep the props in the world, with a condition": in EVERY C8 shot no prop larger than a character's head  | see evidence (owner decision, process or visual) | C8 checks (prop screen size vs head, lower-centre box) |
| O26 | (C6) characters are the largest and clearest things in frame | see evidence (owner decision, process or visual) | C8 checks (character screen height vs every prop) |
| O27 | (C6) no character cut by a frame edge unless the shot is a deliberate close-up | see evidence (owner decision, process or visual) | C8 checks (character bbox inside frame) |
| O28 | (C6) readability wins over the colour metric: if moving a prop out of view misses the 80 % orange-brown limit  | see evidence (owner decision, process or visual) | C8 |
| O29 | (C6) statue arm gap CS3: "leave as is" | see evidence (owner decision, process or visual) | closed |
| O30 | (C7, 2026-12-20) "I approve production_sheet.md with four changes, plus the crowd (N-crowd), the rope change ( | see evidence (owner decision, process or visual) | C7 |
| O31 | (C7 change 1) row 6: the haulers and Bek visibly LAUGH (point at Tamu, mouths open, shaking) before any glare; | see evidence (owner decision, process or visual) | C7 check: laugh faces/mouths active on f400-428 |
| O32 | (C7 change 2) row 5: the statue is in frame on the word "statue" (f268) | see evidence (owner decision, process or visual) | C8 check: statue on screen at f268 |
| O33 | (C7 change 3) row 23: the statue glides >= 5 m, speed readable (things pass the camera), haulers relaxed vs ro | see evidence (owner decision, process or visual) | C7 check: haul travel >= 5 m over rows 23-27; hauler lean |
| O34 | (C7 change 4) row 24: the sand wave piles against the FRONT of the moving runner and grows, readable at phone  | see evidence (owner decision, process or visual) | C7 check: wave at the runner front, height grows |
| O35 | (C7) row 20: the lying hold is <= 20 f and never frozen (breathing or a twitch) | see evidence (owner decision, process or visual) | C7 check: max still run of any character <= 20 f |
| O36 | (process, web chat 2026-12-20, owner-approved, applies from C9 on) STILLS-FIRST REVIEW before C9's test render | see evidence (owner decision, process or visual) | C9 (before the test render) |
| O37 | (process) every fault the O36 review finds twice becomes a numbered rule here and, if measurable, a check in c | see evidence (owner decision, process or visual) | C9-C11 |
| O38 | (process) FULL RENDER ROUTE: full-length renders (with and without captions) run on free GitHub runners: push  | owner decision recorded | C9/C11 |
| O39 | (owner 2026-12-20, C7 fault 7) Row 23 glide: "A: yes, stakes + jars." 5 short wooden marker stakes + 2 water j | MEASURED PASS | CHECK-O39 PASS |
| O40 | (owner 2026-12-23, Q2 row 23 travel) Asked why the glide was 8.3 m before and 2.6 m now: the speed never chang | see evidence (owner decision, process or visual) | C7 |
| O41 | (owner 2026-12-23, Q3 O35) "20 f on screen max": the lying crew (f1196-1290) may be on screen at most 20 frame | see evidence (owner decision, process or visual) | C8 |
| O42 | (owner 2026-12-23, Q4) "Approve all": ring eyes, closed-eye wink, open-smile tongue, re-dress in W1 f1290-1312 | see evidence (owner decision, process or visual) | C8 |
| O43 | (owner 2026-12-23, row 23) "C8 camera shows speed": keep the glide speed (5.06 m by f1457, relaxed haulers); t | see evidence (owner decision, process or visual) | C8 |
| O44 | (owner 2026-12-23, row 23 for the record) "C8 camera shows the speed. Keep the glide speed and the relaxed hau | see evidence (owner decision, process or visual) | C8 |
| O45 | (owner 2026-12-23) "This film's channel is Small Truths." Skill synced from main 5184b7f (standalone Shorts se | see evidence (owner decision, process or visual) | all |
| O46 | (owner 2026-12-23, C8 round 1) "For this film only, the cut limit is raised to 16." Extra cuts only where they | see evidence (owner decision, process or visual) | camera8.ts, checks.ts |
| O47 | (owner 2026-12-23) Laugh "A, Medium": Tamu centred, big and unobstructed, Bek one of the big laughers. Haul "A | see evidence (owner decision, process or visual) | camera8.ts |
| O48 | (owner 2026-12-23) "I waive the colour target for the wave and soup sand inserts." Wides re-measured after the | owner decision recorded | logs/c8_colour_540.txt |
| O49 | (owner 2026-12-23) O27: "Yes, measured on heads, but the donkey must be whole in frame on its own beats (rows  | MEASURED PASS | CHECK-O27 PASS; CHECK-O49 PASS |
| O50 | (owner 2026-12-23 notes) Opening pour readable from f0 (tipped jug, thick stream, dark wet patch, closer on Ta | see evidence (owner decision, process or visual) | camera8.ts |
| O51 | (owner 2026-12-23, laugh S4a) "Keep the coil, O25 waived for this shot only. But clear the hauler hiding behin | MEASURED PASS | CHECK-O25 PASS |
| O52 | (owner 2026-12-23, row 23 glide) "A, camera only, no C7 change. Tamu must be fully unobstructed between the ha | see evidence (owner decision, process or visual) | camera8.ts S9 |
| O53 | (owner 2026-12-23, process for this film) "Don't ask me with question cards." Camera and framing choices: deci | see evidence (owner decision, process or visual) | QUESTIONS.md / ANSWERS.md |
| O54 | (owner ANSWERS.md 2026-12-23) Q1 "A (camera on +z for rows 22-25, move the 5 stakes and 2 jars to the +z road  | MEASURED PASS | CHECK-O43 PASS; CHECK-O39 PASS |
| O55 | Q2 "A (dark, soft-edged wet patch present from f0, growing under the stream; loop frames f2022-2029 match)" | see evidence (owner decision, process or visual) | props7.ts |
| O56 | Q3 "A (one-eye wink for Tamu only, f1398-1410)" | see evidence (owner decision, process or visual) | acting7.ts |
| O57 | Q4 "A (colour target waived for this film's wide shots)" - the C6 colour target is waived for the whole film ( | owner decision recorded | - |
| O58 | Extra notes, camera only: "f960-1094: the mound must not fill more than about a third of the frame, and it mus | see evidence (owner decision, process or visual) | camera8.ts S7b, S8 |
| O59 | (owner ANSWERS round 2, 2026-12-23) Q1 "A (glide, rows 22-23, f1384-1457 only), with limits": "Waives set_spec | MEASURED PASS | CHECK-C8 PASS |
| O60 | Wet patch: "About half the current size at f45, and slightly lighter. It should read as wet sand, not a hole.  | see evidence (owner decision, process or visual) | story.ts, world.ts |
| O61 | Mound: "Give it a lighter, grainy sand surface with a rougher top so it reads as piled sand, not a boulder. Ke | see evidence (owner decision, process or visual) | world.ts mound, camera8.ts S7b |
| O62 | "S8 statue from behind (f1216-1313): Accepted as it is." Renderer: "Solve it before C9. If it cannot be solved | owner decision recorded | - |
| O63 | (owner ANSWERS round 3, 2026-12-23) Mound close: "Q1: A ... Camera at 1.55 m for this shot only. Waives CHECK- | MEASURED PASS | CHECK-CAMHEIGHT PASS |
| O64 | Glide B: "The statue must be on screen while "glided" is spoken (f1391-1415): hold the wide shot until the wor | see evidence (owner decision, process or visual) | camera8.ts S9, acting7.ts wink |
| O65 | Should-fixes: "The donkey's head must not be cut by the frame edge (f800-833 and f1094-1101)." "The lying face | see evidence (owner decision, process or visual) | camera8.ts S6, S7d, S7c |
| O66 | (owner ANSWERS after C9, 2026-12-24) "Q1: A, with additions. Fix F1-F3 as you described (closed C7 animation,  | MEASURED PASS | CHECK-F3 PASS |
| O67 | "F7: a ring-shaped shadow lies on the sand with no ring above it (seen near f820-830 and f1090-1100). Fix it s | see evidence (owner decision, process or visual) | props7.ts |
| O68 | "Boss Haru alone, about 0:20-0:26, holds almost the same frame. Add a slow push-in, then a tighter shot when h | see evidence (owner decision, process or visual) | camera8.ts |
| O69 | (owner ANSWERS after C9 round 4, 2026-12-24) "Q1: A. Raise this film's cut limit from 17 to 18. Hold the wave  | see evidence (owner decision, process or visual) | camera8.ts |
| O70 | "Q2: A. All three: the collar slides down the side of the head onto the neck over 3-4 frames; draw the water s | see evidence (owner decision, process or visual) | acting7.ts, props7.ts |
| O71 | Q3 sand wave: "Give it the same grainy sand material as the mound, with a ridged, piled-up shape (heaped again | see evidence (owner decision, process or visual) | props7.ts, camera8.ts, qa/flaw_meta.json |
| C7-13 | (C7 round 2, repeated fault: a prop at the lips hidden by the face) The kit draws the head ball and face layer | MEASURED PASS | CHECK-R2-3 PASS; CHECK-R2-5 PASS |
| C7-14 | (C7 round 2, repeated fault: a raised hand hidden behind the head card, Haru rows 11/13 and crew3 row 26) A ra | MEASURED PASS | CHECK-R2-2 PASS; CHECK-R2-4 PASS |
| C7-15 | (C7 round 2) The pop easing triggers on legs only for real pops (> 30 cm a frame): a walk cycle is never avera | MEASURED PASS | CHECK-R2-6 PASS; CHECK-C7 PASS |
| C8-1 | (C8) O27 is measured on the head box: an exit or entry during a camera move or a walk-past may last 12 f (Tamu | MEASURED PASS | CHECK-O27 PASS |
| C8-2 | (C8, repeated fault: a check measured an undrawn body) Every C8 measure uses the DRAWN body: fall rotation abo | MEASURED PASS | CHECK-O41 PASS |
| C8-3 | (C8) W2 re-placed cast is measured (heads jumping > 15 cm a frame): Tamu, Haru, Bek; standing crew may show at | MEASURED PASS | CHECK-O42 PASS |
| C8-4 | (C8, repeated fault: the spoken noun out of frame) The beat's noun is in frame on its words: statue in S9 rows | see evidence (owner decision, process or visual) | logs/c8_notes.md |
| CHECK-PYRAMID | O18 | see evidence (owner decision, process or visual) | PASS (0 occurrences in script.txt) |
| CHECK-WORDING | O17 | see evidence (owner decision, process or visual) | PASS ("scientists found" present; "the Egyptians did" absent) |
| CHECK-WORDCOUNT | - | see evidence (owner decision, process or visual) | PASS (211 words, matches handoff) |
| CHECK-VOICE-SHA | O1, O2 | see evidence (owner decision, process or visual) | PASS (sha256 528774d9...040be matches; mp3 untouched) |
| CHECK-DUR | O8 | see evidence (owner decision, process or visual) | PASS (67.67 s = 2030 f, inside 55-70) |
| CHECK-INSERT | O4, O5 | standalone length 4.0 s PASS; placement waits for the owner | clips/silly-science-1_c10_mechanism_insert_1080.mp4 |
| CHECK-LOOP | O6 | MEASURED PASS | logs/c9_checks_r5.txt |
| CHECK-NOMUSIC | O14 | see evidence (owner decision, process or visual) | not yet run |
| CHECK-NOTEXT | D2, K5 | MEASURED PASS | logs/c9_checks_r5.txt |
| CHECK-HAUL | CB2, K8 | see evidence (owner decision, process or visual) | PASS: one haul direction (-x); mound 5 cm ahead of the nose, <= 1.35 m; rope-to-mound air  |
| CHECK-PROPS | M1 (C5 reviewer), K8 | see evidence (owner decision, process or visual) | PASS: least rope-to-prop air 22.7 cm (basket 3 moved z -1.06 -> -1.45; it was 3 cm inside  |
| D1 | words/s band 3.4-4.0 | see evidence (owner decision, process or visual) | "1" (keep the take as is), web chat 2026-12-20 |
| D2 | kit signage rule (look_and_light 6: 4-8 readable signs) and kit hard rule K5 | see evidence (owner decision, process or visual) | "no on-screen text beyond the captions", decided 2026-12-19 |
| D4 | CB1 shadow colour | see evidence (owner decision, process or visual) | ground-bounce + shadow colour: D3 decision; albedos: "Yes if measured"; key colour: ASKED |
| CB1 | **FIXED 2026-12-20 (cloud), pending owner OK of the key colour (D4 #5)**: sand lit-shadow b* +10.9, statue +11 | see evidence (owner decision, process or visual) | before C9 |
| CB2 | **CLOSED 2026-12-20 (cloud)**: the temple is at -x. Ropes (already -x), statue face (-x), Tamu (-2.9) and the  | MEASURED PASS | CHECK-HAUL PASS |
| CS1 | Rope sag that reads, varying diameter, terminated near end, and the specced lashed sledge corners (P4) | see evidence (owner decision, process or visual) |  |
| CS2 | The teal jug sits on the rope line (visual tangent); a reed tuft grows through the right-hand basket. TUFT FIX | see evidence (owner decision, process or visual) |  |
| CS3 | NOT DONE at C6: it changes the approved still, needs the owner's word. Open a real arm/torso gap on the statue | see evidence (owner decision, process or visual) |  |
| CS4 | Fog to the specced 22/165; the right-hand dune bank is still L* 47 against foreground L* 79 | see evidence (owner decision, process or visual) |  |
| CS5 | Palms into shot; add footprints and sledge ruts; more dense corners (2 of the 4-6 built) | see evidence (owner decision, process or visual) |  |
| CS6 | Write D3's changed numbers into the spec, or restore them (owner: KEEP D3; D4 logged in logs/d3_d4_log.md) | see evidence (owner decision, process or visual) |  |
| CS7 | C5 reviewer S2: the camera orbits on the -x side, so the growing mound now stands between camera and sledge; f | see evidence (owner decision, process or visual) |  |
| CS8 | C5 reviewer: the right-hand dune bank reads dark rose-brown (L* ~34), ~9 % of the frame | see evidence (owner decision, process or visual) |  |
| C7-1 | Two hidden windows W1 f1290-1312 and W2 f1810-1827: marks and props reset there (ropes relaid, finale marks) | see evidence (owner decision, process or visual) | story.ts, logs/c7_notes.md |
| C7-2 | Card faces cheated towards the loop camera's side (-z) where two characters face each other (finale, Haru's sp | see evidence (owner decision, process or visual) | acting7.ts cheat() |
| C7-3 | A body-to-object reach rule in handsTo: hips move (<= 0.85 D) or crouch (<= 1.1 D) towards an object beyond th | see evidence (owner decision, process or visual) | acting7.ts handsTo |
| C7-4 | Row 27 staged on the camera side: Tamu turns to camera and over-pours in front of him; the soup sits where the | see evidence (owner decision, process or visual) | acting7.ts jug(), soupAt() |
| C7-5 | Extras stand INSIDE their thick rope, on the road (0.30 m) | see evidence (owner decision, process or visual) | story.ts THICK_SLOTS |
| C7-6 | Haru's finale mark on the camera side of the donkey (TS.x-0.25, -1.4) | see evidence (owner decision, process or visual) | story.ts HARU_FROM/HARU_TO |
| C7-7 | Wave peak 0.62 m (was 0.55) | see evidence (owner decision, process or visual) | story.ts WAVE |
| C7-8 | Ring eyes stand in for X eyes (DIZZY); the wink uses happy closed eyes | see evidence (owner decision, process or visual) | acting7.ts faces |
| C7-9 | The falls rotate the whole card about the foot pivot (K1 exception for the falls only) | see evidence (owner decision, process or visual) | Desert.tsx, acting7.ts fallOf |
| C7-10 | Tamu side-steps two steps at f800 from his mark to (-2.75, 1.25) and stands there until W1 | see evidence (owner decision, process or visual) | acting7.ts TAMU_SIDESTEP, tamuInAt |
| C7-11 | Poses are eased over +-6 frames, but ONLY where a drawn joint jumps (> 0.8 of the pop limit in one frame); fee | see evidence (owner decision, process or visual) | acting7.ts eased, EASING |
| C7-12 | handsTo: a free hand moves with the body; a hand folded onto its shoulder (< 0.45 D) moves the body away (side | see evidence (owner decision, process or visual) | acting7.ts handsTo |

## 4. Corrections after the independent review (logs/c10_review.md), 2026-12-24
The rows marked "see evidence" above are placeholders. The reviewer's statuses below replace them; logs/c10_review.md section 3 has the frames.
| Rule | Status | Evidence |
|---|---|---|
| O27, C8-1, O49 | NOT MET in one shot (owner question) | laugh shot f379-446: the purple hauler's head is cut by the right edge for 67 f (limit 20); CHECK-O27 counts only heads that cross an edge, not one that stays cut (check gap, K13) |
| O4, CHECK-INSERT | BUILT standalone, placement = owner question | clips/silly-science-1_c10_mechanism_insert_1080.mp4 (120 f) and ..._wet_1080.mp4 (47 f), stills/c10_insert_sheet.png; iris removed, drops clear of the deck (review) |
| K11 | owner-raised to 18 cuts (O69); rest MEASURED PASS | CUTS 18, cut gap 19 f, roll 0, still 0.4 % |
| O25, O26, O31, O32, O34, O35, O41, O42, O69, O33, O40, O43, O44, K7, K8 | MEASURED PASS | the CHECK lines in logs/c9_checks_r5.txt (see review section 3) |
| O47 | PARTLY; later owner words O51 stand | laugh shot f379-446 |
| O50, O52 | PARTLY; superseded by O59, O64 | f0-68, f1340-1446 |
| O58 | superseded by O61, O63 | mound f960-1092 |
| O55, O56, O60, O61, O63-O68, O70, O71, O16, O19, O20, K2, K5 | BUILT, seen | review section 3 frames |
| K3, K9, K10 | MEASURED by the reviewer | near-white at most 15 % (f1095; limit 35 %); no 2.5 s alike stretch |
| O1, O2 | PASS on the ledger; re-run CHECK-VOICE-SHA at the C11 mux | - |
| CB1, D4 | CLOSED | owner C5: "I approve the key light colour change #ffd9a0 -> #fff6e4 (D4 #5)." |
| K4, O13, O14, O23 | pending C11-C13 (captions, music, face crop) | - |

## 5. Round 7 (owner answers 2026-12-24), status after the build
| Item | Status | Evidence |
|---|---|---|
| O4/O5 insert | BUILT and CUT IN at f1537-1583 (wet half), 19 cuts | stills/c10r7_insert_cutin.png, CHECK-INSERT PASS |
| O27 | MEASURED PASS after the check fix (close-ups = shots marked close only; a head wholly outside is not cut) and camera nudges | logs/c10r7_checks.txt |
| O75 row 12 | BUILT: three haulers behind Haru f680-799, heads clear (CHECK-O75) | stills/c10r7_haru_row12.png, logs/c10r7_review.md (must-fix 1 fixed: hc2 moved 0.2 m screen-left) |
| O74 / O76 | pending C11 (no music; hits on the arm raises; captions clear of Haru) | - |
