# RULES - silly-science-1
Authority order: owner > channel profile > kit. Every note from the owner is a numbered rule.
Each rule that can be measured becomes a PASS/FAIL check. "Where" says which checker owns it.

## KIT HARD RULES (copied into every RULES.md)
| # | Rule | Measurable | Where |
|---|---|---|---|
| K1 | Characters are 2D cards: face always to camera, body turns only round the vertical axis, never a 3D volume puppet | yes | checks.ts CHECK-K1 cards (C6): torso sway <= 0.08 rad, no pitch/roll, donkey sit 0; faces are built towards the camera by the kit's face layer and donkey.ts (by construction, not measured) |
| K2 | Everything sharp; blur only towards the edges and only sometimes | partly | eye, contact sheet C12 |
| K3 | Varied colour; no sepia cast, no purple or dirty-pink cast on walls and skies | yes | flaw_scan.py colour cast, C9 |
| K4 | Word-by-word subtitles always on: one white word, black outline, centred at y = 1344 | yes | CHECK-CAP (captions y), C11/C12 |
| K5 | No on-screen text except signs that belong to the world | yes | TIGHTENED by owner to ZERO on-screen text (D2); CHECK-NOTEXT at C12 |
| K6 | Music very low; no sound effect that sounds like a voice | n/a this film | music = none (owner rule O16) |
| K7 | Nothing placed 'in the air' by eye: contacts come from numbers | yes | checks.ts checkContacts (C7) |
| K8 | Anything laid over a surface sits at least 4 cm above it | yes | checks.ts clear/air (C7) |
| K9 | Something new at least every 2.5 s (1 fps alike-frame test) | yes | flaw_scan.py alike frames, C9 |
| K10 | A frame with over 35 % near-white pixels fails | yes | flaw_scan.py near-white, C9 |
| K11 | At most 10-12 cuts; framings at least 16 frames apart; roll at most 2 deg/frame; still frames at most 8 % | yes | checks.ts checkCamera (C8) |
| K12 | Study a style by measuring; never copy another channel's script, character, shot, frame, voice or sound | no | originality check (W3, waived to web chat) |
| K13 | Every mistake becomes a check | process | this file |

## OWNER'S RULES (this handoff, 2026-12-20)
| # | Rule | Measurable | Where |
|---|---|---|---|
| O1 | The voice is ALREADY made and ALREADY sped up 1.2x. Never generate a new take. Never apply atempo again. Run voice_prep.py with speed 1.0 | yes | CHECK-VOICE-SHA (sha256 must equal 528774d9...040be), C3 |
| O2 | The same audio is used by the other engine in the comparison: it must not change | yes | CHECK-VOICE-SHA re-checked at C11 mux |
| O3 | Budget cap $0. Voice $0 (already made), Suno 0, Kie 0. ANY spend needs a new yes | yes | spend ledger, every gate |
| O4 | Insert: animated-svg grains-and-water-bridges cutaway, re-skinned to the desert palette, 4 s MAXIMUM, at about 0:45-0:50 on the words "like a sandcastle", then back to the picture | yes | CHECK-INSERT (<= 4.0 s, anchored on those words), C10 |
| O5 | The insert is built as a STANDALONE clip and looked at BEFORE it is cut into the film | yes | C10 evidence = standalone clip path |
| O6 | The last row is the loop: it ends on Tamu pouring again, same subject, centre, size and camera speed as frame 0 | yes | CHECK-LOOP (loop strip: last 12 frames + first 6), C12 |
| O7 | The production sheet is expanded to ONE ROW PER SENTENCE with anchor words and frames from the REAL word times (voice_prep.py), and shown to the owner BEFORE building | yes | expanded sheet shown after C3 |
| O8 | Target length 1:08; the voice decides | yes | CHECK-DUR (55-70 s), C3 and C12 |
| O9 | At C5 STOP and show the set still; wait for the owner's words before animating | process | C5 gate |
| O10 | If the C5 set still fails the independent reviewer TWICE, stop and tell the owner so he can decide | process | C4/C5 |
| O11 | At C9 report render cost and measured minutes in ONE LINE before the full render, and note how long the whole build took | process | C9 |
| O12 | Everything runs in the FOREGROUND; nothing detached | process | every command |
| O13 | Job is ONLY the video: no title, description, tags, thumbnail text or schedule. Never publish or upload | process | C13 |
| O14 | Music: none (test film) | yes | CHECK-NOMUSIC (no music track in the mix), C11 |
| O15 | Channel undecided: this is a test film for an engine comparison, so no channel profile | note | - |
| O16 | Never show whips, slavery imagery, religious symbols or a real tomb painting | yes | asset/prop review, C4 and C12 |
| O17 | The narration says "scientists found", never "the Egyptians did this" | yes | CHECK-WORDING (grep script.txt), C2 |
| O18 | The word "pyramid" does not appear in the film | yes | CHECK-PYRAMID (grep script.txt + any on-screen text), C2 |
| O19 | A giant STONE STATUE on a wooden sledge, never pyramid stones | yes | set spec review, C4 |
| O20 | Invented characters only: no real names, no real person, no third-party character | yes | cast.ts review, C6 |
| O21 | If raw.githubusercontent.com is refused, name the exact host; never a workaround host | process | C3 |
| O22 | Opus 5 is the model for this build (5.5 not available); say so if the C5 set fails the reviewer twice | note | C5 |
| O23 | (C6, 2026-12-20) "accept L* 93-94 as is": face L* 93-94 is accepted; ratio to frame L90 stays 1.06-1.17 | yes | C6/C12 face crop |
| O24 | (C6) character paint light turned towards the camera: "keep" | note | C6 |
| O25 | (C6) "keep the props in the world, with a condition": in EVERY C8 shot no prop larger than a character's head in the lower-centre of the frame | yes | C8 checks (prop screen size vs head, lower-centre box) |
| O26 | (C6) characters are the largest and clearest things in frame | yes | C8 checks (character screen height vs every prop) |
| O27 | (C6) no character cut by a frame edge unless the shot is a deliberate close-up | yes | C8 checks (character bbox inside frame) |
| O28 | (C6) readability wins over the colour metric: if moving a prop out of view misses the 80 % orange-brown limit by a little, show the owner the number and ASK; never add clutter to pass | process | C8 |
| O29 | (C6) statue arm gap CS3: "leave as is" | note | closed |
| O30 | (C7, 2026-12-20) "I approve production_sheet.md with four changes, plus the crowd (N-crowd), the rope change (N-rope), the new props and the new faces." | process | C7 |
| O31 | (C7 change 1) row 6: the haulers and Bek visibly LAUGH (point at Tamu, mouths open, shaking) before any glare; Tamu deadpan centre | yes | C7 check: laugh faces/mouths active on f400-428 |
| O32 | (C7 change 2) row 5: the statue is in frame on the word "statue" (f268) | yes | C8 check: statue on screen at f268 |
| O33 | (C7 change 3) row 23: the statue glides >= 5 m, speed readable (things pass the camera), haulers relaxed vs row 15 | yes | C7 check: haul travel >= 5 m over rows 23-27; hauler lean |
| O34 | (C7 change 4) row 24: the sand wave piles against the FRONT of the moving runner and grows, readable at phone size | yes | C7 check: wave at the runner front, height grows |
| O35 | (C7) row 20: the lying hold is <= 20 f and never frozen (breathing or a twitch) | yes | C7 check: max still run of any character <= 20 f |
| O36 | (process, web chat 2026-12-20, owner-approved, applies from C9 on) STILLS-FIRST REVIEW before C9's test render: 540x960 stills at every shot start, ~every 3 s and on each anchor word of production_sheet.md, tiled into contact sheets, given to a FRESH independent reviewer (Fable 5.2) with the narration words and times: "where does the picture stop matching the words?" Each fault: time (m:ss above 60 s), what to change, what stays fixed, frames to compare. Fix, re-render the SAME frames, compare. Known traps: picture not showing the spoken noun; a payoff that barely moves; a science beat too small at phone size; faceless/back-turned extras in a crowd beat; props larger than a head in the lower-centre foreground | process | C9 (before the test render) |
| O37 | (process) every fault the O36 review finds twice becomes a numbered rule here and, if measurable, a check in checks.ts; NO full render while an O36 fault is open | process | C9-C11 |
| O38 | (process) FULL RENDER ROUTE: full-length renders (with and without captions) run on free GitHub runners: push the Short folder to ricks-cloud-c4fix, dispatch ricks-shards.yml on main (inputs ref=ricks-cloud-c4fix, short=silly-science-1, comp=<id>, frames=2030, shards=20, check_frame=1015, voice empty), poll, fetch ricks-film-out latest; accept ONLY if latest/report.txt shows exactly 2030 frames and ONE unique check-frame hash. Sound is mixed afterwards (C11) on the joined picture, never in the slices. Two workflow failures -> render here and say so | yes (report.txt) | C9/C11 |
| O39 | (owner 2026-12-20, C7 fault 7) Row 23 glide: "A: yes, stakes + jars." 5 short wooden marker stakes + 2 water jars at the road edge slide past the camera so the speed reads; each smaller than a head and never in the lower-centre (O25). BUILT 2026-12-23 (layout.ts GLIDE_STAKES/GLIDE_JARS, props7.ts buildMarkers; CHECK-O39 markers placed + CHECK-O39 glide markers PASS; stills/c7f7/) | yes (props pass the camera in f1384-1457; size and O25 checks) | C7 (after the pause) |
| O40 | (owner 2026-12-23, Q2 row 23 travel) Asked why the glide was 8.3 m before and 2.6 m now: the speed never changed, the windows did (f1403-1520 vs the spoken sentence f1384-1424; both 5.06 m by f1457). Owner: "If the stakes and jars don't make the speed read in the stills, take '5 m inside sentence'." Built stills: the stakes read only 1-2 px at phone size, so the speed-up is due, BUT it makes the relaxed haulers jog about 15 km/h (O33 conflict): owner asked before building | stills/c7f7 | C7 |
| O41 | (owner 2026-12-23, Q3 O35) "20 f on screen max": the lying crew (f1196-1290) may be on screen at most 20 frames; the C8 camera cuts away (Haru's line, the sweat drop) | yes (C8: frames with the lying crew in frame, per shot <= 20) | C8 |
| O42 | (owner 2026-12-23, Q4) "Approve all": ring eyes, closed-eye wink, open-smile tongue, re-dress in W1 f1290-1312 and W2 f1810-1827, row 27 on the camera side, donkey mark, flag from f0, hard-cut loop at f2022, with the note that the C8 camera must cut away during both hidden windows | yes (C8: no frame of W1/W2 shown) | C8 |
| O43 | (owner 2026-12-23, row 23) "C8 camera shows speed": keep the glide speed (5.06 m by f1457, relaxed haulers); the C8 camera runs low beside the haulers so the O39 stakes pass 2-3 m from the lens and read large | yes (C8: each passing stake >= 3 % of the frame height on screen in f1384-1457) | C8 |
| O44 | (owner 2026-12-23, row 23 for the record) "C8 camera shows the speed. Keep the glide speed and the relaxed haulers." Condition: at C8 a check that the stakes and jars read on a phone in the glide: each at least 20 px wide in the 1080x1920 frame while passing, and at least 3 of them passing the lens. If the C8 glide stills still do not make the speed read, show the owner BEFORE C9 with options (stakes closer to the camera path, taller, more of them). Never make the haulers jog | yes (C8: CHECK-O44 px width >= 20 and passing >= 3; hauler speed unchanged) | C8 |
| O45 | (owner 2026-12-23) "This film's channel is Small Truths." Skill synced from main 5184b7f (standalone Shorts series on Small Truths; kit-default near-silent music; no on-screen text beyond captions). No closed gate reopened, approved script unchanged | no (record) | all |
| O46 | (owner 2026-12-23, C8 round 1) "For this film only, the cut limit is raised to 16." Extra cuts only where they make the narrated thing readable; an early cut ~f87 to the gasping crew (row 2), back to Tamu by f138. Then (2026-12-23, donkey sit): "17th cut (Recommended)" - the limit is 17 | CHECK-CUTS limit 17 | camera8.ts, checks.ts |
| O47 | (owner 2026-12-23) Laugh "A, Medium": Tamu centred, big and unobstructed, Bek one of the big laughers. Haul "A, extra cut": close from ~f960 on sledge nose, mound, flag landing and the WHOLE donkey sitting, back to the line by f1130 for snap and fall; the wide tighter (heads read on a phone, no half frame of empty sand); the dressed corner is not moved. Statue "B, Front, Bek side" (low sun on "sunset" if possible) | stills (C9 stills-first) | camera8.ts |
| O48 | (owner 2026-12-23) "I waive the colour target for the wave and soup sand inserts." Wides re-measured after the fixes; no added props, no grade | colour log | logs/c8_colour_540.txt |
| O49 | (owner 2026-12-23) O27: "Yes, measured on heads, but the donkey must be whole in frame on its own beats (rows 17-18)." Donkey eye-roll f528 off screen: "Accept", its own close-up (f800-833) must show the eye-roll clearly | CHECK-O27, CHECK-O49 donkey whole | c8checks.ts |
| O50 | (owner 2026-12-23 notes) Opening pour readable from f0 (tipped jug, thick stream, dark wet patch, closer on Tamu and the jug); row 23 Tamu nearest, >= 4 relaxed haulers behind him, statue behind them, statue travel against the stakes obvious; soup insert shows the reed stirring; ask before any change to closed C7 animation | stills | camera8.ts |
| O51 | (owner 2026-12-23, laugh S4a) "Keep the coil, O25 waived for this shot only. But clear the hauler hiding behind Tamu so Tamu's outline is clean. Use the smallest camera nudge that keeps Bek and the other laugher whole. If it needs anyone moved, ask me first." The figure behind Tamu was Haru (far); a 0.35 m camera nudge separates them | CHECK-O25 (coil0 exempt f379-446 only) | c8checks.ts, camera8.ts |
| O52 | (owner 2026-12-23, row 23 glide) "A, camera only, no C7 change. Tamu must be fully unobstructed between the haulers nearest the camera, with his face big enough for the wink to read on a phone around "glided". If 4 haulers would block or shrink him, show 3 instead. The statue's travel past the stakes must stay obvious." | probe: Tamu not hidden f1384-1424, >= 3 haulers in frame, markers O44 | camera8.ts S9 |
| O53 | (owner 2026-12-23, process for this film) "Don't ask me with question cards." Camera and framing choices: decide (recommended option) and list each in the report; NOT closed C7 animation, money, or waiving/raising a rule. When the owner is needed: write question, options and recommendation to shorts/silly-science-1/QUESTIONS.md, commit and push it with its stills, stop and say "question waiting". On "go": pull the branch, read ANSWERS.md as the owner's answer, continue. | process | QUESTIONS.md / ANSWERS.md |
| O54 | (owner ANSWERS.md 2026-12-23) Q1 "A (camera on +z for rows 22-25, move the 5 stakes and 2 jars to the +z road edge, re-shoot the wave close-ups from +z)" | CHECK-O43/O44, CHECK-O39 | layout.ts GLIDE_*, camera8.ts S9 |
| O55 | Q2 "A (dark, soft-edged wet patch present from f0, growing under the stream; loop frames f2022-2029 match)" | stills f0/f45/f2025 | props7.ts |
| O56 | Q3 "A (one-eye wink for Tamu only, f1398-1410)" | still f1403 | acting7.ts |
| O57 | Q4 "A (colour target waived for this film's wide shots)" - the C6 colour target is waived for the whole film (inserts O48 + wides) | - | - |
| O58 | Extra notes, camera only: "f960-1094: the mound must not fill more than about a third of the frame, and it must read as piled sand against the sledge nose. Keep the faces bigger." "f1216-1313: show the statue so it reads as the statue (face or carved front), not dark blocks." "If either can't be done this way, leave it and tell me why." | probe | camera8.ts S7b, S8 |
| O59 | (owner ANSWERS round 2, 2026-12-23) Q1 "A (glide, rows 22-23, f1384-1457 only), with limits": "Waives set_spec 4 (lens) for f1384-1457 only." "ONE test sheet only. It passes only if all three are true: the statue is clearly recognisable on "glided" (f1391-1415), Tamu is not hidden behind anyone, and his one-eye wink reads at phone size." "If it misses, keep the current version (B) and move on. No second attempt." | CHECK-C8 lens (exempt f1384-1457) + the one test sheet | camera8.ts S9 |
| O60 | Wet patch: "About half the current size at f45, and slightly lighter. It should read as wet sand, not a hole. Still present from f0 with a soft edge." | stills f0/f45/f2025 | story.ts, world.ts |
| O61 | Mound: "Give it a lighter, grainy sand surface with a rougher top so it reads as piled sand, not a boulder. Keep BOTH faces (Tamu and the red-cap hauler) fully clear for the whole shot. This approves the needed change to the approved set art, for the mound only." | probe: tamu + crew1 heads clear of the mound f960-1094 | world.ts mound, camera8.ts S7b |
| O62 | "S8 statue from behind (f1216-1313): Accepted as it is." Renderer: "Solve it before C9. If it cannot be solved quickly, render on GitHub Actions (free) on this repo." | - | - |
| O63 | (owner ANSWERS round 3, 2026-12-23) Mound close: "Q1: A ... Camera at 1.55 m for this shot only. Waives CHECK-CAMHEIGHT for f960-1094. The red-cap hauler's eyes and mouth must be clear of the mound through f1090." | CHECK-CAMHEIGHT exempt f960-1094; stills f1060/f1090 | camera8.ts S7b |
| O64 | Glide B: "The statue must be on screen while "glided" is spoken (f1391-1415): hold the wide shot until the word is finished, then push in for the wink about a second later, and move Tamu's one-eye wink into the push-in. No new lens test. Stay within rows 22-23 and the existing rules; if it cannot fit, keep B as it is and say why." (this approves moving the C7 wink frames) | statue in frame f1391-1415; wink inside the push-in | camera8.ts S9, acting7.ts wink |
| O65 | Should-fixes: "The donkey's head must not be cut by the frame edge (f800-833 and f1094-1101)." "The lying face must be out of the caption band (f1196-1215)." "The other should-fix items stay as they are." Then C9 test render, GitHub Actions if the local renderer still crashes; "STOP after C9". | probe: donkey head inside frame; lying faces above y 65 % | camera8.ts S6, S7d, S7c |
| O66 | (owner ANSWERS after C9, 2026-12-24) "Q1: A, with additions. Fix F1-F3 as you described (closed C7 animation, these changes only) and the F4-F6 camera faults." F1 collar seen flying in 6-8 frames; F2 jug in hand until the cut f250; F3 jug turn <= 12 deg/frame. | flaw scan; CHECK-F3 jug turn | props7.ts, acting7.ts, camera8.ts |
| O67 | "F7: a ring-shaped shadow lies on the sand with no ring above it (seen near f820-830 and f1090-1100). Fix it so a shadow only shows with a visible ring." "F8: the donkey's flag runs down the middle of its face (f800-833) and looks stuck in its head. Move it clear of the face." (C7 change approved) | stills f800-833, f1090-1100 | props7.ts |
| O68 | "Boss Haru alone, about 0:20-0:26, holds almost the same frame. Add a slow push-in, then a tighter shot when his arms go up. Keep existing rules." Render: "Skip the memory-leak fix for this film. Render here in short pieces". Then checks, flaw scan, render, independent reviewer, push, STOP. | CHECK lens/cuts unchanged | camera8.ts |
| O69 | (owner ANSWERS after C9 round 4, 2026-12-24) "Q1: A. Raise this film's cut limit from 17 to 18. Hold the wave close-up through f1530, cut at about f1537 straight to Bek and the castle. No empty frames." (replaces the limit 17 of O46 for this film) | CHECK cut count <= 18 | camera8.ts |
| O70 | "Q2: A. All three: the collar slides down the side of the head onto the neck over 3-4 frames; draw the water stream in f2022-2029 so the loop has no pop; make the flag lighter and brighter." (C7 changes approved) | stills | acting7.ts, props7.ts |
| O71 | Q3 sand wave: "Give it the same grainy sand material as the mound, with a ridged, piled-up shape (heaped against the front of the runners). This is a set-art change and it is approved." Q4: "Small sideways camera nudge so Haru is not hidden behind Tamu and his list check is seen. Camera only." Haru push-in "at least 1.35x by f742, a step tighter at about f655"; F6 "leave the picture as it is. Remove the 'planned' mark on f1712-1745". "The owner intends this to be the last polish round." | stills, flaw scan | props7.ts, camera8.ts, qa/flaw_meta.json |
| O72 | (owner 2026-12-24, C10 Q1) "A. Wet half of the insert at f1537-1583 on "Wet sand sticks together", then Bek and the castle f1583-1621 on "like a sandcastle". Cut limit 18 -> 19." | yes | CHECK-INSERT, CUTS (19) |
| O73 | (owner 2026-12-24, C10 Q2) "A. Camera nudge in the laugh shot so the purple hauler's head is whole or fully out, and teach CHECK-O27 to catch a head that stays cut." Done: O27 now treats only shots marked close as close-ups (a 74 deg lens alone no longer exempts a shot), and a head wholly outside the frame is not "cut". The honest check found 11 over-long cuts; all fixed by camera nudges (S1b, S2, S4a, S7d, S9, S9c, S12) | yes | CHECK-O27 (c8audit.ts rules) |
| O74 | (owner 2026-12-24, C10 Q3) "A. No music (O14). Sound effects and voice only." | yes | CHECK-NOMUSIC (C11) |
| O75 | (owner 2026-12-24) "make sure the biggest swipe risk is fixed as well" - 0:20-0:26: row 12 built as planned: background haulers shuffle in behind Haru on "And then even more men!" (f655+) and stay through the flex (to f799); Haru the biggest, his head and raised hands uncovered, no hauler cut by an edge > 20 f. Built with three haulers (two enter from the frame edge, one steps out from behind Haru), drawn only inside shot S5 | yes | CHECK-O27, stills/c10r7_haru_row12.png, reviewer |
| O76 | (owner 2026-12-24, same) Sound: a clear hit on each arm raise ("men" about f626, both arms about f655, the flex about f747), audible over the voice without covering it. Captions: word by word through the stretch, not covering Haru's face or hands | yes | C11 sound mix, CHECK-CAP band |
| O77 | (owner 2026-12-24, after C11) The stirring shot f447-584 (0:14.9-0:19.5, rows 7-9): "a slow, clearly visible camera push-in on Bek across the shot", camera only, no cut; face, mouth and reed in frame; captions clear of his face; only f420-599 re-rendered and spliced; joins checked | yes | stills/c12r8_bek_pushin.png, qa/c12_bek_joins.jpg |
| O78 | (owner 2026-12-24, after C12, reviewer S1) Mound shot f960-1094 (0:32.0-0:36.5): camera only, the flag stands against the dune, clear of the red-band hauler's face (eyes and mouth clear to f1090, O63), a slow clearly visible push-in toward the mound top; no animation change, no cut; only f960-1139 re-rendered and spliced | yes | tools8/flagface.ts (flag over a face 0 % f1062-1093), stills/c12r9_mound_pushin.png, qa/c12r9_mound_joins.jpg |
| O79 | (owner 2026-12-24, fix round, F4) "Make the whole film 1.12x faster (about 60 s)": composition DesertFilm112, 1813 frames (60.4 s); video frame n shows story frame n x 1.12 (fractional, nothing dropped or blended; the haul offset is read between frames); voice atempo=1.12 (pitch unchanged); caption and effect times divided by 1.12. "This overrides RULES O1 for this round only." | yes | Root.tsx, Desert.tsx speed, story.ts haulX, sound/cues112.json, voice_en_112.wav |
| O80 | (owner, fix round F1) 0:27.8-0:32 "push the camera in on the straining faces": S7a end key moved in (heads about 1.3x) | yes | camera8.ts S7a, stills/fr1_sheet.png |
| O81 | (owner, fix round F2) 1:07.4 to end "clear the FIRST caption at the cut, so it never sits on the opening shot": every caption ends by the loop cut (story f2022) | yes | Captions.tsx LOOP_CUT |
| O82 | (owner, fix round F3) 0:41-0:43.5 "show the whole statue, head in frame and brighter": new shot S8a f1216-1290 from the statue's sunlit side (whole statue, head in frame), then a cut to the old Haru close at W1 (f1290) so the re-dress stays hidden (O42). One more cut (20) | yes | camera8.ts S8a |
| O83 | (owner, fix round F5) "Captions: mixed case instead of all capitals, slightly smaller, still one word, same place": 94 px (80 px over 9 letters), was 108/92; every word at least 6 story frames (5.4 video frames) | yes | Captions.tsx, tools8/caption_times.py |
| O84 | (owner, fix round F6) "replace the white lower half of every body with a coloured garment that suits each one": GARMENT colours in cast.ts (and the row-12 haulers in acting7.ts); Bek and crew3 get a band too | yes | cast.ts, acting7.ts |
| O85 | (owner, fix round F7) "raise saturation from about 80 to about 100 (0-255 average) without blowing out the sky": ffmpeg eq=saturation=1.28 on the joined picture before the captions; measured 80.8 -> about 100, clipped sky pixels unchanged | yes | tools8/sat_measure.py, logs/fr_saturation.txt |
| O86 | (owner, fix round F8) three snap zooms, 0.3 s in (ease-out), 3x onto the eyes, hold 0.7 s (Haru's shortened so it is back by the f800 cut), 0.3 s back: story f180 Tamu, f519 Bek, f759 Haru; drawn at the narrow angle, so sharp | yes | camera8.ts ZOOMS, zoom8.json, tools8/zoom_heads.ts |
| O87 | (owner, fix round) "Where a camera check (cut count, roll, still frames) fails only because of F1, F3 or F8, record it as approved by this round": APPROVED this round: cuts 20 (limit 19, F3); CHECK-C8 lens fov 28.2 deg inside the zooms (F8); CHECK-R2-3 jug-to-mouth in pixels f205-226 (the F8 zoom magnifies it); CHECK-O26 f1216-1230 15 f and CHECK-C7 K1 Bek seen side-on/from behind f1216-1289 at the left edge of S8a (F3; flagged to the owner) | yes | logs/fr_checks.txt |
| O88 | (fix round, flagged to the owner) rulecheck "near-white over 35 %" fails only inside the Bek snap zoom, 15.5-16.0 s (41-42 %), where his cream face fills the frame at 3x (Haru passes since the review re-aim). Measured: even 2.3x stays at 39 %. The reviewer: not covered by O87 as written. Owner 2026-12-24: "A" = WAIVED for this zoom only (see O91) | waived | logs/fr_rulecheck.txt |
| O89 | (fix round, measured) full renders on GitHub Actions: the vendored kit cache kept one material and canvas per character per frame (the light is turned to the camera every frame) and tabs died after about 100 frames; once() now keeps the newest 600 entries and disposes the rest (donkey: 120). Run 51639496993: 20 slices, 1813 frames, one check hash, about 11 min, $0. Every runner film is glitch-scanned (tools8/glitch_scan.py) before use | yes | kitc/build.ts, donkey.ts, out report |
| O90 | (fix-round review, logs/fr_review.md, must-fix 1-2) Bek's zoom is aimed at his mouth (the smirk) so it sits above the caption line; Haru's zoom is 1.8x, aimed between his face and the raised fist the camera sees, so the flex is in frame. Camera only | yes | camera8.ts ZOOMS, qa/fr_zooms_final.jpg |
| O91 | (owner 2026-12-24 21:39 Cairo, fix round Q1) "A": the near-white-over-35 % rule is waived for Bek's snap zoom only (0:15.5-0:16.0), Bek stays at 3x. The rule stays for every other frame and for later videos. Picture, sound and timing unchanged | yes | logs/ANSWERS_fr_q1.md, logs/fr_rulecheck.txt |
| C7-13 | (C7 round 2, repeated fault: a prop at the lips hidden by the face) The kit draws the head ball and face layer about 0.45 m in front of the head centre: any prop meant to touch a mouth is placed on the DRAWN mouth (drawnMouth, the face slide included) and drawn on top of the head for that window | yes (CHECK-R2-3, CHECK-R2-5) | C7, C8 |
| C7-14 | (C7 round 2, repeated fault: a raised hand hidden behind the head card, Haru rows 11/13 and crew3 row 26) A raised hand is placed beside the head as the camera sees it (>= 1.35 head radii from the head centre on screen), never straight above it | yes (CHECK-R2-2, CHECK-R2-4) | C7, C8 |
| C7-15 | (C7 round 2) The pop easing triggers on legs only for real pops (> 30 cm a frame): a walk cycle is never averaged (it made the feet skate) | yes (CHECK-R2-6, CHECK-C7 pops) | C7 |
| C8-1 | (C8) O27 is measured on the head box: an exit or entry during a camera move or a walk-past may last 12 f (Tamu, Haru, Bek) or 20 f (crew, donkey); the 74 deg shots are the deliberate close-ups | CHECK-O27 | c8audit.ts, c8checks.ts |
| C8-2 | (C8, repeated fault: a check measured an undrawn body) Every C8 measure uses the DRAWN body: fall rotation about the pivot, the statue where the glide carried it, occlusion for every character | CHECK-O41, O26, K1 | c8audit.ts |
| C8-3 | (C8) W2 re-placed cast is measured (heads jumping > 15 cm a frame): Tamu, Haru, Bek; standing crew may show at the edge of the soup insert | CHECK-O42 | c8checks.ts |
| C8-4 | (C8, repeated fault: the spoken noun out of frame) The beat's noun is in frame on its words: statue in S9 rows 22-23, the wave in S9 row 24, the soup in S11 | stills (C9 stills-first review, O36) | logs/c8_notes.md |

## CHECK LEDGER (rule -> check -> status)
| Check | Rule(s) | Added | Status now |
|---|---|---|---|
| CHECK-PYRAMID | O18 | C2 | PASS (0 occurrences in script.txt) |
| CHECK-WORDING | O17 | C2 | PASS ("scientists found" present; "the Egyptians did" absent) |
| CHECK-WORDCOUNT | - | C2 | PASS (211 words, matches handoff) |
| CHECK-VOICE-SHA | O1, O2 | C3 | PASS (sha256 528774d9...040be matches; mp3 untouched) |
| CHECK-DUR | O8 | C3 | PASS (67.67 s = 2030 f, inside 55-70) |
| CHECK-CAMERA (K11) | K11 | C2 (limits wired) | runs on the template shot until C8 |
| CHECK-CONTACTS (K7,K8) | K7, K8 | C7 | template geometry until C7 |
| CHECK-INSERT | O4, O5 | C10 | not yet built |
| CHECK-LOOP | O6 | C12 | not yet built |
| CHECK-NOMUSIC | O14 | C11 | not yet run |
| CHECK-NOTEXT | D2, K5 | C12 | not yet run (no signs built, captions only) |
| CHECK-HAUL | CB2, K8 | CB2 (cloud) | PASS: one haul direction (-x); mound 5 cm ahead of the nose, <= 1.35 m; rope-to-mound air >= 20 cm (>= 4) |
| CHECK-PROPS | M1 (C5 reviewer), K8 | CB1 (cloud) | PASS: least rope-to-prop air 22.7 cm (basket 3 moved z -1.06 -> -1.45; it was 3 cm inside the rim) |
| CHECK-SHADOW-B (logs/cb1_measure.py) | CB1, look_and_light 4 | CB1 (cloud) | PASS at f0: sand +10.9, statue +11.5 (+2..+12); shadow a* +7.3 / +9.6 (>= +3). Re-run at C6/C8 on the cast frames |
| CHECK-CAST (feet, hooves, crew, clear, spacing, sections) | K7, K8, C6 "nothing vanishes" | C6 | PASS (round 2): every foot (kit solvePose ankles/toes, size-scaled) 0-2.5 cm over the DRAWN floor; donkey hooves 2 mm over the sand; 6 haulers on the road, 0.30 m outside their rope; least gap 11.5 cm (crew5 foot / berm2) for body discs, feet and the donkey footprint vs every prop, coil, berm, tuft, papyrus, water station; marks >= 0.85 m apart; all on their marks at every section start/end |
| CHECK-DRESS (+ water) | K8 | C6 | PASS (round 2): papyrus (umbels included) >= 9.4 cm from everything; water station cloth >= 5.7 cm from tufts, coils, ropes, the bowl and off the road top, laid 4 cm over the sand |
| CHECK-K1 cards | K1 | C6 | PASS: torso sway <= 0.06 rad, donkey sit 0 |
| C6 COLOUR (logs/c6_colour.py) | C4 round-2 condition, set_spec 6 | C6 | PASS (round 2, GATED metric of record = look_and_light s1, C* > 12): f0/250/500/750/1000/2000/2029 lower 60 % orange-brown <= 78.7 %, green >= 8.8 %; f1250/1500 excluded (placeholder camera < 1 m from a hauler, C8) |
| C6 FACE | look_and_light (face L* 96-99, face/L90 1.06-1.17) | C6 | ratio 1.11 PASS; face L* 93.4 SHORT (needs a D3 light strength: owner question, logs/c6_face.txt) |
| CHECK-SHADOW-B on cast frames (logs/c6_cb1_share.py) | CB1 | C6 | PASS f0 + f500: sand +10.4/+10.9, statue +11.5/+11.3; statue shade px over +12: 34-35 % (thin margin) |
| CHECK-C7 laugh | O31 | C7 | PASS: f400-428 Bek + 5 haulers in the laugh face every frame, shake >= 5.2 cm; Tamu laughs on 0 frames (crew6 smirks: the row-2 joke carried) |
| CHECK-C7 glide | O33 | C7 | PASS: 8.30 m of travel in row 23 (f1403-1520), 5.06 m by f1457; hauler lean+bend 0.000 vs 0.175 rad in row 15 |
| CHECK-C7 wave | O34 | C7 | PASS: back edge on the runner nose (+6 cm) every frame f1460-1528, body ahead of the nose, never shrinks, peak 56 cm = 2.2 x runner |
| CHECK-C7 still | O35, K "nobody freezes" | C7 | PASS: longest frozen run 20 f (every joint within 2 mm), hidden windows W1/W2 excluded |
| CHECK-C7 hands | K7 (contacts from numbers) | C7 | PASS: 16,432 hand-on-object frames, drawn hand within 1.4 cm of its contact point (jug, bowl, ropes, reed, scroll, castle) |
| CHECK-C7 feet | K7, K8 | C7 | PASS: no foot sinks (0.0 cm); the lower foot at most 1.9 cm over the drawn floor while standing or walking (falls excluded) |
| CHECK-C7 falls + K1 | K1 (exception: the approved falls) | C7 | PASS: lying heads >= 1.25 m apart at f1230; torso lean <= 0.29 rad (<= 0.30) outside the falls |
| NOT YET CHECKED at C7 | K7/K8 | C7 -> C8 | bodies against the sledge, mound, wave and each other in motion; the donkey's sit hooves/tail; the camera (C8) |

## DEVIATIONS (owner-accepted)
| # | Rule | Deviation | Owner's words | File |
|---|---|---|---|---|
| D1 | words/s band 3.4-4.0 | 3.12 words/s (211 words over 67.67 s); his 55-65 s target also exceeded | "1" (keep the take as is), web chat 2026-12-20 | voice_deviation.md |
| D2 | kit signage rule (look_and_light 6: 4-8 readable signs) and kit hard rule K5 | NO signs built: zero on-screen text except the word-by-word captions. Spec parts S1-S5 struck; P11 board left blank | "no on-screen text beyond the captions", decided 2026-12-19 | set_spec.md section 2 |

| D4 | CB1 shadow colour | skyCol, groundCol, sand + stone albedo, key colour changed; old/new/measurement per value | ground-bounce + shadow colour: D3 decision; albedos: "Yes if measured"; key colour: ASKED | logs/d3_d4_log.md |
| D3 (owner: KEEP, 2026-12-20, "choose what right based on what you said"; only ground-bounce and shadow colour may be re-tuned for CB1) | set_spec.md section 3 numbers ("every number here goes into layout.ts as a plain number") | Light and material numbers changed during the C4 look pass without a deviation row: statue stone #d9c08a -> #e0cba4 and cracks 0.35 -> 5; fog 22/165 -> 38/210; key strength x4.5, fill x2.45; groundCol #c79a5e -> #6e4a62 (plum bounce); painted sky top #3f93e0 -> #7fb2dc; sand albedo raised to #f4e0b8; road cooled to #cfc0a6 | NOT yet shown to the owner - raised by the C4 round-2 reviewer (fault N4). Flagged to him at C5 | c4_review_round2.md |

## CARRIED WORK from the C4 reviews (round 2 passed with conditions)
BLOCKING - must close before the full render at C9:
| # | Item | Why | Owner gate |
|---|---|---|---|
| CB1 | **FIXED 2026-12-20 (cloud), pending owner OK of the key colour (D4 #5)**: sand lit-shadow b* +10.9, statue +11.5, shadow a* +7.3 / +9.6 (logs/cb1_measure_1080.txt, logs/d3_d4_log.md). Was: Shadow colour. Lit-minus-shadow b* must land inside +2..+12 on BOTH sand and statue (measured +17..+27.7 and +33.8) and a* must be clearly positive in shade (measured ~0 and -1.2). look_and_light 4 "coloured shadows, never grey" | The plum #4a293b is still not on screen; the fix moved the number across the band, not into it | before C9 |
| CB2 | **CLOSED 2026-12-20 (cloud)**: the temple is at -x. Ropes (already -x), statue face (-x), Tamu (-2.9) and the wet patch (moved to x -3.25, ahead of the nose) and the mound (moved ahead of the nose at -x; now a unit hemisphere scaled to max 1.35 m - it grew to 2.0 m before) all point one way. CHECK-HAUL PASS in logs/cb2_checks.txt. Was: Haul direction. The ropes leave the sledge toward -x; layout.ts defines +x as "towards the temple" and MOUND.at is [2.8, 0], so the sand mountain grows ahead while the ropes haul backwards | Contradiction must be settled before C7 rigs the haul | before C7 |

SHOULD-FIX (not blocking):
| CS1 | Rope sag that reads, varying diameter, terminated near end, and the specced lashed sledge corners (P4) | C7 |
| CS2 | The teal jug sits on the rope line (visual tangent); a reed tuft grows through the right-hand basket. TUFT FIXED at C6 in the film world (four tufts pushed 4 cm clear of baskets AND rope coils; the approved still keeps them). Jug: C7 (Tamu picks it up) | C6/C7 |
| CS3 | NOT DONE at C6: it changes the approved still, needs the owner's word. Open a real arm/torso gap on the statue (currently 0.01 m). LEAN DONE in CB1: the whole statue tilted 7.7 deg BACKWARDS about its base (plinth floated at the front); now the upper body leans the specced 14 deg forward about the hip, plinth flat on the pad (it floated 5 cm) | C6 |
| CS4 | Fog to the specced 22/165; the right-hand dune bank is still L* 47 against foreground L* 79 | C8 |
| CS5 | Palms into shot; add footprints and sledge ruts; more dense corners (2 of the 4-6 built) | C8 |
| CS6 | Write D3's changed numbers into the spec, or restore them (owner: KEEP D3; D4 logged in logs/d3_d4_log.md) | C5 |
| CS7 | C5 reviewer S2: the camera orbits on the -x side, so the growing mound now stands between camera and sledge; frame 2029 shows a full mound and frame 0 none (the loop would pop); the jug and Tamu's mark fall inside the mound footprint late in the film. The mound must be gone (or not yet) at the loop frames | C7/C8 |
| CS8 | C5 reviewer: the right-hand dune bank reads dark rose-brown (L* ~34), ~9 % of the frame | C8 |

REVIEWER'S CONDITION on the lower-frame colour (accepted as deferred, measured and owned):
- at C6, after the cast is in, re-measure the lower-60 % crop: require <= 80 % orange-brown and >= 8 % green (it is 91.5 % / 3.0 % now)
- at C8, measure EACH close-shot framing (the two 74 deg shots) as its own full frame against spec section 6
- a miss is a set-dressing problem, not a grade problem

Note on O7/O1: pause trimming was disabled (--cut 999) so the approved 67.76 s timing is
preserved. Default prep cut 29 pauses down to 59.75 s, which would have changed the audio
shared with the other engine (O2). Trimmed variant kept as voice_en_pausetrimmed.wav.

## C7 DEVIATIONS and decisions (builder's, for the C7 reviewer and the owner; none changes an approved still)
| # | What | Why | File |
|---|---|---|---|
| C7-1 | Two hidden windows W1 f1290-1312 and W2 f1810-1827: marks and props reset there (ropes relaid, finale marks) | the story needs the scene re-dressed between rows 21/22 and 27/28; C8 must cut away (never show these frames) | story.ts, logs/c7_notes.md |
| C7-2 | Card faces cheated towards the loop camera's side (-z) where two characters face each other (finale, Haru's speech, Bek at the castle) | the kit draws no face from behind (build.ts 312); preview stills at f1757-2015 showed faceless heads | acting7.ts cheat() |
| C7-3 | A body-to-object reach rule in handsTo: hips move (<= 0.85 D) or crouch (<= 1.1 D) towards an object beyond the arm; planted feet kept | measured misses up to 69 cm (thin-rope grab from the sand, Haru's jug at the donkey) | acting7.ts handsTo |
| C7-4 | Row 27 staged on the camera side: Tamu turns to camera and over-pours in front of him; the soup sits where the stream lands | at his +z side the jug and stream were hidden from every -z camera | acting7.ts jug(), soupAt() |
| C7-5 | Extras stand INSIDE their thick rope, on the road (0.30 m) | outside, xp1 stood astride the road edge with one foot 6 cm in | story.ts THICK_SLOTS |
| C7-6 | Haru's finale mark on the camera side of the donkey (TS.x-0.25, -1.4) | on the donkey's line he stood inside its head (still f1945) | story.ts HARU_FROM/HARU_TO |
| C7-7 | Wave peak 0.62 m (was 0.55) | O34 check: 2 x the runner | story.ts WAVE |
| C7-8 | Ring eyes stand in for X eyes (DIZZY); the wink uses happy closed eyes | the kit has no X-eye shape | acting7.ts faces |
| C7-9 | The falls rotate the whole card about the foot pivot (K1 exception for the falls only) | row 19-20 "fell flat" needs bodies lying; owner approved the crowd and falls with the sheet (O30) | Desert.tsx, acting7.ts fallOf |
| C7-10 | Tamu side-steps two steps at f800 from his mark to (-2.75, 1.25) and stands there until W1 | review round 1 fault 1: his mark lies inside the mound that grows at f840-1289, so his body was buried; the mark itself is unchanged | acting7.ts TAMU_SIDESTEP, tamuInAt |
| C7-11 | Poses are eased over +-6 frames, but ONLY where a drawn joint jumps (> 0.8 of the pop limit in one frame); feet keep their drawn height | review round 1 fault 2 (one-frame pops); a global ease broke contacts, planted feet and the laugh shake | acting7.ts eased, EASING |
| C7-12 | handsTo: a free hand moves with the body; a hand folded onto its shoulder (< 0.45 D) moves the body away (sideways or up, never down); sides can be fixed | round 2 checks: free hands were left in the air when the body crouched; Bek's hands traded sides at f1557 | acting7.ts handsTo |

REPEATED FAULT -> RULE (C7 round 1 and 2):
- R-C7a: every pose change that switches a target in one frame is a pop: CHECK-C7 pops measures every DRAWN joint (0.20 m a frame, 0.30 m legs).
- R-C7b: a body turn between two headings always takes the short way (mixAng); a plain mix spun Haru 4.5 rad in 8 frames.
- R-C7c: checks measure the drawn picture (joints as drawn, the camera's projection), never the formula that made it (wave, lean, jug, sweat, faces).
