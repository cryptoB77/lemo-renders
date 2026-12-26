---
name: "stick-figure-hud-whatif-style"
description: "Use when making a What If Daily video (long or Short): the channel's look, a stick-figure hero in lit rooms with ring badges, gauges and glowing numbers."
---

# Stick-figure + HUD "what if" animation style

> **LOCKSTEP (owner rule 2026-12-05):** run under the `lockstep` skill (`lockstep/stick-figure-hud-whatif-style.steps.json`, draft: review on first use); checklist table after every stage.

Studied 2026-11-22 from Stickadox, "What If You Had an IQ of 1000" (2:10, 1.29M views, outlier 457x, 3.5% engagement). This skill keeps the FORMAT LANGUAGE only. Never copy its scenes, wording, title, character or exact colours (YouTube reused-content rule, owner's copyright rule). Use it with animation-studio (drawing in code), music-beat-sync and video-qc-before-send.

## 1. What the style is
2D flat vector motion graphics (After Effects look): a simple stick-figure hero living a story, cut together with infographic/HUD shots (counters, bars, badges, diagrams). Every few seconds the picture changes and a number moves. The story climbs a ladder of powers, then hits a catch the power cannot solve, and ends on a question for the viewer.

## 2. Our version (do not change without the owner)
- HERO: the What If Daily hero: round lavender head with a dark outline, two big round white eyes with dark pupils, short brows, small smile; bright yellow hoodie with hood and two drawstrings; black mitten hands; thin black stick legs with small feet; soft oval ground shadow. Reference: what-if-daily/v10/host/what-if-daily-hero-lavender-reference.png in the automated-channels repo. He never changes clothes or colours.
- OTHER PEOPLE: simple stick figures in muted grey-blue, smaller and plainer than the hero, one prop each to say who they are (apron, glasses, cap).
- PALETTE (channel look, not the source's navy and gold): deep plum and indigo backgrounds (#1b1433, #2a1f4d, #3a2d6b), lavender #b3aef5, hero yellow #ffd23f, coral #ff6b5e for danger and warnings, amber #ffb347 for counters and highlights, off-white #f4f1ff for text. Night scenes with soft light cones; layered silhouettes for depth; glow only on tech/HUD elements. Flat fills, no grain, no realistic shadows.
- TEXT: one bold rounded sans (open licence), ALL CAPS for labels, big numbers in amber. Never a real logo or brand mark.

## 2b. ADOPTED LOOK (owner 2026-12-26, "B is definitely better"): lit rooms, same hero, same HUD
Applies to Shorts and longs. The map-explainer videos keep their own style. Where this section and an older line below differ, this section wins.
- PICTURE: a real place for every beat (kitchen at night, chess room at sunset, red alarm room), in 3 depth layers: blurred far wall with its own light, sharp hero, furniture and props in front. One main light per room with a soft glow, a thin warm or cool rim light on the hero's lit side, gentle vignette, a little floating dust. Studied from the technique of the Ifverse channel; never copy its character, rooms, labels or topics.
- HERO: unchanged (lavender head, yellow hoodie, mitten hands, stick legs). Do not darken him.
- SHOTS: a new shot every 2 to 4 s (wide, close-up, insert), each with a slow push-in; the background moves less than the front. No black bars on Shorts.
- TEXT (the old look's, owner: "the text in A looked better"): Poppins; amber or coral glow behind the number that matters; small letter-spaced white labels; a thin dark outline only where a label sits on a bright background; numbers pop in with a slight overshoot and count up; burst rays and a filled pill ("NEW RECORD") on a payoff; captions as before (white, dark outline).
- GADGETS (kept from the old look): the round HOUR badge with its second pulsing ring (coral for danger); a horizontal fuel or power bar with its props on a tray (sugar cubes eaten one by one); a vertical record gauge with the human record drawn as a coral line. Every progress beat gets a gauge, not only a number.
- SAFE AREA: text and subjects inside 8 to 80 % of the height.
- BUILD: free code. Reference renderer: `what-if-daily/look-b/film.py` in the private repo (Python, cairo, OpenCV, 1080x1920). It was built for one 12 s test on one Short: reuse its hero, HUD, gauges and rooms, and time the shots to each new voice. Longs need a 16:9 version of the rooms (not built yet; final master 3840x2160).
- CHECK: independent reviewer watches the whole clip before the owner sees it.

## 3. Shot grammar (what the source does)
- Average shot about 3.4 s (38 shots in 130 s). Range 1.5 s (snap inserts) to 9 s (the choice screen). For a long, average 3.5 to 5 s; never hold one picture longer than 8 s without a move, a counter or a new element.
- Shot types, mixed so no two in a row are the same type:
  1. STORY WIDE: hero in a place, one clear action (static camera or slow push-in).
  2. FACE CLOSE-UP: head fills the frame, expression change, HUD rings or circuit lines over it.
  3. INFOGRAPHIC: no hero; bell curve, progress bar, wireframe object, map, clock, book, chessboard seen from above.
  4. COUNTER INSERT: a number rolls up fast (odometer) with a label: "MOVES CALCULATED", "PAGES", "LIVES SAVED".
  5. BADGE: a round time badge ("DAY 1" in the source; ours: "HOUR 1", "8:00") opens each chapter.
  6. COMPARE CARD: "NORMAL: 5 YEARS" crossed out, "YOU: 3 DAYS" in amber.
  7. CHOICE SCREEN: two big buttons, one colour each, each with a tiny scene of its outcome.
  8. COUNTDOWN: big numbers 10 to 1 while the picture cuts between the two outcomes.
- Camera: mostly static; slow push-ins on emotion; SNAP ZOOM on a discovery; pan when the hero walks; shake only on an impact.
- Transitions: hard cuts. A quick wipe or match cut only between infographic shots. No dissolves.

## 4. Motion language
- Puppet animation: limbs rotate at joints, held poses for drama, blinks, eyes and brows carry the acting. Squash and stretch only on jumps and impacts.
- Ease in and out on every move (cubic). Pops overshoot slightly then settle.
- Numbers always COUNT to their value, never just appear. Lines draw on. Rings pulse.
- Something on screen moves every second: floating particles, blinking window lights, a pulsing ring, a ticking counter.

## 5. Story skeleton
1. HOOK, 0 to 8 s: the hero in the first frame, the question said in the first sentence, a number already rolling in second 2. Then one infographic that makes the number feel huge (the scale card).
2. LADDER: 4 to 6 steps, each opened by a badge, each bigger in reach: self, room, street, city, world. Each step = story wide + insert(s) + one counter or compare card + a reaction close-up.
3. THE CATCH: "But then" or "There's just one problem". Colours shift toward coral, music drops to a low drone.
4. THE CHOICE: both options tempting, each shown as a small scene. The power cannot answer it.
5. COUNTDOWN and QUESTION: 10 to 1 with a tick on every number, then the question on screen and spoken. End card holds both options so viewers comment.
- For a long (8 to 10 min): 8 to 10 ladder steps, a small open loop planted in the hook and paid off at the catch, one human thread (a friend or family member) that returns three times, and a pattern change every 60 to 90 s (new place, new shot type, music change).

## 6. Narration
- Second person, present tense ("You sit down..."). Calm, clear male voice, dramatic but not shouty. About 2.1 to 2.3 words per second with real pauses; our long narrations run about 2.7, so slow down or cut words when timing to picture.
- Phrases of 5 to 10 words. Number first, then meaning. One shouted line by the hero is allowed as a peak.
- What If Daily voice: Gemini TTS Sadachbia (owner's pick). Channel name only at the end.

## 7. Sound
- Music in three moods: curious synth pulse about 105 BPM for the ladder; low drone with a clock-like tick for the catch; riser plus a heavy tick per number for the countdown. Only our own Suno tracks made through kie.ai, or the YouTube Audio Library.
- Sound effects on every visible event, quiet and clean (the owner dislikes cheap ones): soft beep for HUD rings, tick for counters, whoosh for snap zooms and page flips, low thud for impacts, crowd cheer for wins, a lens whir for machines. Put cuts and counter starts on the music's hits (music-beat-sync).

## 8. Build method
- Draw in code (animation-studio): rig the hero once (head, eyes, brows, mouth, hoodie, hands, legs) and reuse it in every scene; build the HUD kit once (badge, counter, bar, compare card, choice buttons, countdown).
- Record the narration first, time each line, then give every line its shots. One encoded file per scene, joined without re-encoding.
- 16:9 at 1080p for longs with the action inside the centre so 9:16 Shorts can be cropped; 9:16 for Shorts with text and key subjects filling 8-80% of the height (80% RULE, owner 2026-12-11: bottom 20% clear of text and subjects, backgrounds may bleed, right edges inside x 940 of 1080 below mid-screen, no empty lower half).
- Before the full build: a 20 to 30 s style test (hook + first step) goes to the owner for a yes.
- Before sending: full check per video-qc-before-send, plus the independent reviewer for longs.

## 9. Originality and safety checklist
- Our hero, our palette, our scenes, our numbers with sources. No scene from the source (construction crack, surveillance machine, person-of-the-year stage).
- Title never word for word a competitor's.
- Real numbers only, each with a source in the description; say in the description when the premise is fiction (the source does: "fictional thought experiment").
- Real logos are allowed (owner 2026-12-12; correctly spelled); no real people, no garbled brand marks; fonts open licence.
- Animated cartoon, so the altered-content label is optional; keep "Visuals made with AI" out unless AI pictures are used.