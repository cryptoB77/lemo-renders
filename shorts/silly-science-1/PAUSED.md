> **RESUMED 2026-12-23 by the owner ("resume").** Fault 7 built (O39); Q2-Q4 answered (O40-O45); C7 reviewer round 2 (LAST) = PASS WITH CONDITIONS, 6 must-fix items (logs/c7_review_round2.md). Owner: "Fix all six now": fixed with checks + stills (logs/c7_notes.md). Waiting for the owner to close C7 before C8.

# silly-science-1 — PAUSED (2026-12-20)

Owner: "PAUSE until the owner returns (after Fri 25 Dec 2026, 6:00 Cairo)." No reviewer, no render, no build work until then.
Budget: $0 spent, cap $0.

## Current gate and status
- Gate **C7 (animation)**. Review round 1 was FAIL (logs/c7_review_round1.md). All round-1 fixes except fault 7 are built and
  pushed in 384c15a (later commits on ricks-cloud-c4fix only add this pause record).
- `checks.ts` RESULT: PASS (logs/c7_checks_r2.txt); the only OPEN line is the C8 placeholder camera.
- Approved pictures are unchanged: DesertSet f0 b52e97c1..., DesertCast f0 cef6d7cd... (logs/c7r2_set_identity.txt).
- **Reviewer round 2 (the last allowed) has NOT started.**
- Fault 7 (nothing passes the camera in the row-23 glide) is NOT built yet.

## Owner's answer, question 1 (fault 7), 2026-12-20
"A: yes, stakes + jars." That is 5 short wooden marker stakes and 2 water jars at the road edge. Each is smaller than a head
and kept out of the lower-centre (O25). It is recorded as RULES.md O39 and as lockstep note C7-fault7-glide-props, and is not built.

## Open questions for the owner (answer after the reset), as asked, with options and recommendation
**Q2. Row 23 travel**: "Row 23 travel: the sledge moves 2.6 m while 'The statue glided' is spoken (f1384-1424) and 5.06 m by the time row 24 starts (f1457). Is that enough?"
- "5 m by row 24 is OK": keep the speed; the glide reads over the sentence plus the pause after it.
- "5 m inside sentence": double the glide speed so 5 m happens while the words are spoken.
- **Recommendation: "5 m by row 24 is OK"**, because the passing stakes and jars (Q1) make the speed read. Doubling it would also
  change the wave timing of row 24 and the haul distance to the temple.

**Q3. O35**: "Rule O35 (no hold over 20 frames): the crew lie on the sand for 97 frames (f1196-1290). They keep breathing and twitching, so no frame is frozen. Does that meet O35, or must the lying part on screen be 20 frames at most?"
- "Breathing is enough": no frozen run over 20 f; the C8 camera may still show the lying crew longer.
- "20 f on screen max": at C8 the camera cuts away so at most 20 f of lying is shown.
- **Recommendation: "20 f on screen max"**. Rows 20-21 (Haru's line, the sweat drop) give the camera somewhere else to look,
  and a long shot of bodies lying still is a swipe risk.

**Q4. Builder choices as built**: "Builder choices from C7: ring eyes stand in for X eyes, the wink is happy closed eyes, and the tongue is an open smile. The re-dress happens in two hidden windows (f1290-1312 on the statue face, f1810-1827 on the soup). Row 27 is staged on the camera side, the donkey's mark is moved, the flag shows from f0, and the loop is a hard cut at f2022. Do you approve all of these as built?"
- "Approve all": keep every one of these as built.
- "Change some": tell me which to change.
- **Recommendation: "Approve all"**, with one note: the C8 camera must really cut away during both hidden windows (C7-1).

## Exact next steps after the reset
1. New session: `export PATH="$HOME/.ricks-node/bin:$PATH"`, run install.sh and selftest (below). Copy this folder from the
   repo into ricks-work/my-shorts/shorts/silly-science-1, regenerate voice_en.wav (below), and run checks.ts (expect RESULT: PASS).
2. Ask the owner Q2-Q4 above (word for word) and record the answers in the lockstep notes and RULES.md.
3. Build fault 7 (O39): 5 stakes and 2 jars at the road edge that the glide passes in f1384-1457, each smaller than a head and
   out of the lower-centre. Add a check (props pass the preview camera, size, O25), re-run checks.ts, and re-render the
   glide stills (f1410, f1440) plus the identity stills.
4. C7 reviewer round 2, the LAST allowed: a fresh Fable 5.2 agent, given only the spec, the rules and the evidence. It writes
   logs/c7_review_round2.md. Wait for it.
5. Show the owner the stills with the checklist table and the handoff block, then STOP. C8 is not started.

## Files that are not in git, and how to make them again
- **Node, the engine and node_modules**: from the folder that holds ricks-work/ (/home/user in the cloud):
  `export NODE_USE_ENV_PROXY=1; bash /home/user/lemo-renders/.claude/skills/ricks-clips/install.sh` (prints INSTALL OK), then
  `python3 -I ricks-tools/selftest.py quick --work ricks-work/my-shorts --skill /home/user/lemo-renders/.claude/skills/ricks-clips` (VERDICT: OK).
  engine.tar.gz itself is in the repo, inside the skill folder.
- **voice_en.wav** (in the working-copy Short folder):
  `cp /home/user/lemo-renders/story/silly-science-1/voice_1.2x.mp3 .` and check that its sha256 is
  528774d99c106bb5b5f5b8c740de1e507e52c268a0ff9b469732d1849ce040be. Then run
  `python3 ../../audio/voice_prep.py voice_1.2x.mp3 --out voice_en.wav --lang en --speed 1.0 --cut 999 --no-words`
  and expect fit **67.67 s = 2030 frames** (raw 67.73 s, -18 LUFS). Do not regenerate words_en.json: the Short's own copy is in
  the repo and already has the 0.0600 s head trim (logs/c3_words.txt). Never touch the root words_en.json or story/.../voice_1.2x.mp3.

## Open risks
- Fault 7 is not built. Reviewer round 2 is the last allowed round: if it fails, stop and report both reports.
- Thin colour margins (0.8 points of green, 1.8 of orange-brown) at C6/C8.
- The preview camera is not the C8 camera. It does not show the haulers in the glide (f1410, f1440) or Haru in f1270, and Bek is
  partly hidden at the castle (f1565). The C8 camera must keep >= 0.8 m from every mark (the placeholder passes 0.09 m from crew5 at f1663).
- Hidden windows W1 f1290-1312 and W2 f1810-1827 must be cut away at C8.
- The SHOULD-FIX items from round 1 are not done: wave look (a flat disc), tiny flag, Tamu's cap hiding his face from high cameras,
  lying extras' hands 2-6 cm under the floor, collar vanishing at W2.
- The new checks were shown failing on the code after the first round-1 edits, not on commit a83d63e (logs/c7_notes.md).
- The GitHub-runner render route (O38) is untested on C7.

## Owner quotes so far
- "W1 to W8 were done in the web chat on 2026-12-20"; W2 "yes"; W6 "yes"; D1 "1" (keep the take as is);
  D2 "no on-screen text beyond the captions" (2026-12-19).
- D3: keep, "choose what right based on what you said"; albedos "Yes if measured"; MANIFEST "okay".
- C5: "I approve the C5 set still stills/c5_set_1080x1920.png." / "I approve the key light colour change #ffd9a0 -> #fff6e4 (D4 #5)."
- C6: "I approve the C6 cast and line-up."; "accept L* 93-94 as is."; "keep."; "keep the props in the world, with a condition."; "leave as is."
- C7 sheet: "I approve production_sheet.md with four changes, plus the crowd (N-crowd), the rope change (N-rope), the new props and the new faces."
- Process (2026-12-20): stills-first review, GitHub-runner full renders (RULES O36-O38).
- C7 fault 7: "A: yes, stakes + jars."
- Pause: "PAUSE until the owner returns (after Fri 25 Dec 2026, 6:00 Cairo)."

## Files to read first
RULES.md (O1-O39, C7 deviations C7-1..C7-12), PAUSED.md (this file), logs/c7_review_round1.md, logs/c7_notes.md,
logs/c7_checks_r2.txt, production_sheet.md, logs/silly-science-1.lockstep.json.
