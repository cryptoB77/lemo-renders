# HANDOFF: Ifverse upgrade and the eight character styles (Sun 27 Dec 2026, Cairo)

## READ FIRST: state on 28 Dec 2026, morning (wins over older lines below, including every line that asks him to type a key)
- He NEVER types a key. He answers in plain words (`topic_gate.py decide`). Rivals are read, never judged by title (`rivals.md`).
- Monk Mode sample film: stopped BEFORE the story. No channel, niche or sub-niche is defined. The Poon Lim pick is ON HOLD; the topic card is not ready (no channel line, no rivals read). Look approval still open.
- Story may be true or invented; let demand and proof decide. The first search tried only four invented ideas, all about habits, so invented stories were not searched fairly.
- NEXT: (1) if the film-lock add-on is installed, test that it fires: a harmless `python3 render.py` that only prints a word must be STOPPED; record the result here and in the private repo's CLAUDE.md. If it is not stopped, tell him the add-on's stopping half does not work in web chats. (2) With his yes: niche study for this look (three directions: inner-battle fiction, true endurance stories, relationship fiction), channel question included, $0. (3) blind test of the story reviewer (tools/reviewers/calibrate.py), with his yes. (4) topic card, his yes, storytelling S0-S9, W2 look yes, then the rest of the skill in order.
- Sent to him: monk-mode-films-flat-story.skill (storytelling gate W3S) and film-lock.plugin. Not known yet whether he saved them.
- Same storytelling gap in the text of the other look skills (Ifverse, Bradikinin, Lockopia, GeoGlobeTales, Miko, DoomPerk, Zack D. Films, Zelva): the lock already asks for storytelling there; add gate W3S to each skill's text when it is upgraded.
- Stop points still to set: see to_do in lockstep/stops.json (motion-design-studio and ai-timelapse first: they ask for 0 steps before a render).

## Start here (restore check, before anything else)
1. `git pull` this repo; say the newest commit.
2. Check these exist: `.claude/skills/ifverse-cinematic-stickman/tools/camera_check.py`, `references/measured.md`,
   `playbooks/ifverse-study.md`, `playbooks/ifverse-test/v3/film.html`, `playbooks/ifverse-study-tools/cam.py`.
3. Check whether the installed Ifverse skill has `tools/camera_check.py`. If not, he has not saved the new package yet: tell him.

## Where we are
- Task: upgrade the eight character styles like Double Take, one at a time, Ifverse first.
  Order after Ifverse: Monk Mode, Bradikinin, Lockopia, Miko, DoomPerk, Zack D, Zelva.
- Ifverse: skill updated and pushed with the measured style (hard cuts, mostly locked camera, 2.0:1 bars, camera check).
- Owner on test 3 ("Ifverse test 3 - hard cuts and story"): definitely better, but wants the art closer to theirs.
- APPROVED, NOT RUN: art test, cap $1 (about $0.50 expected), waits for his kie top-up (he said maybe Mon 28 Dec).
  Pool deck and seabed: image model paints the places as flat vector-style separate layers (Nano Banana Pro on kie,
  about $0.09 a picture; re-check the price), characters redrawn in code (hand shapes, folds, faces, poses), same
  light and colour pass. Show both beside the current ones. A full 8-minute video would be maybe $7 in pictures (rough guess).
- Recommended model for this chat: Opus 5.6 at HIGH effort (for the character redraw and scenes; not compared by test).

## His calls on the other seven (approved)
- Each gets the full Rick's Clips feel plus all the upgrades, like Double Take.
- Miko, DoomPerk, Lockopia keep hard cuts. Bradikinin: header and timecode stay fixed, no face close-ups.
  Ifverse keeps depth blur. Zelva: checks on the plan only. Zack D: test snap zooms. Monk Mode: pace test first.
- Measure each real reference channel the way Ifverse was measured when its turn comes (I recommend it; calibrate first).
- GeoGlobeTales (agreed split): use render lock, breakage tests, reviewer, music rules, anti-template, word-timed changes,
  fly-through as map sweep, snap-in and pull-back as map zooms. Leave out character shot types, faces, acting, holds,
  camera height, default cross-fades, Rick lens numbers, story-mood light.
- Later candidates: In the Eyes Of, 3D Kaz, advanced explainer, Hush Hollow.

## Done this stretch
- Nvidia: calm camera standard added to the skill (commit 342afb4). The package was sent; not known whether he saved it.
- Ifverse: study, three test films, skill update.

## Open notes
- Test 3 reviewer fixes (face on inverted head, rope joined, "Air is not your problem", friend label) were not re-reviewed.
- Travelling moves use their measured rate, confirmed by a blind second count (about 3 a minute, at most 5, whip pans included). Test 3 had about 7 a minute, so it fails that one check: use fewer next time.
- `shorts-retention` step list is stale in automated-channels: run `step_guard.py build shorts-retention` before a ticket.
- Rules that apply: price in dollars and wait for yes; half size before final; never push refs/ or keys to this public repo;
  no video to him before an independent reviewer has finished (or label it "before review").

## Backups
- Zip of the test films, code and sheets: sent in chat and copied to Downloads/ricks-study/handoff-2026-12-27/.
- Reference videos stay on his Mac in Downloads/ricks-study/ifverse/ (never in the repo).
- Kokoro voice model files are not backed up (free re-download).
- Scheduled tasks: none belong to the old chat; nothing to move.

## Update 27 Dec, 12:55 Cairo (new chat)
- Restore check passed; the installed Ifverse skill matches the repo.
- Kie not topped up. The owner asked to use Higgsfield or Magnific instead: art test DONE for about $0.21. Files and lessons: `playbooks/ifverse-test/art-test/`.
- Next: his choice on the new art. If yes: put the art route in the Ifverse skill (card for him + this repo), speed up the renderer, then Monk Mode (pace test first).

## Update 27 Dec, 23:00 Cairo
- Owner APPROVED the Ifverse art. Skill updated here (art route, prompts, rules, faster renderer, gates W7 and C4) and sent to him as a .skill file to save.
- Now: Monk Mode, pace test first, measured on their real channel the way Ifverse was.
- Monk Mode sample chosen (their 4 most viewed, 27 Dec: 2.9M, 731K, 442K, 361K; whole videos, about 13 min). Download script for his Mac:
  `playbooks/monk-mode-study-tools/monk-download.sh` (makes monk1-4.mp4 in Downloads/ricks-study/monk/small). Waiting for those files. The videos never go in this repo.
- Measuring note: `ifverse-study-tools/cam.py` hides near-black figures. Monk Mode figures are light with dark outlines, so the mask must change and be calibrated again before any number is quoted.
- 27 Dec, 23:00: Style and Spine Browser: Ifverse entry now has our approved art test as clip 2 (clip 1 stays the real channel, labelled reference).
- Image model: owner switched painted places, objects, map scenes and thumbnail objects from Nano Banana Pro to Nano Banana 3 (kie: $0.02 1K, $0.03 2K, $0.045 4K). Cards sent for on-purpose-style, map-diorama-prompts, remotion-terrain-flyover, reference-board-and-stills (none of these has a copy in this repo). Realistic faces, real logos and the n8n workflows wait for tests (`pending-edits.md`, private repo).

## Update, 28 Dec 2026 (Cairo): Monk Mode pace test ready
- Measured results: `playbooks/monk-mode-study-tools/RESULTS.md`. Test code and small copies of both clips: `pace-test/` beside it.
- Version A = Monk Mode pace (41.7 s), version B = Rick's Clips pace (24.0 s). Independent reviewer: round 1 FAIL (she smiled after the refusal; he stopped while the music went on), round 2 PASS for both. Four smaller points were fixed after round 2 and checked only by the builder.
- WAITING: the owner's choice of pace. Then update `monk-mode-films-flat-story` (measured numbers, chosen pace, worked example), send it, update the repo copy the same turn, and go to the next style.
- Lessons for the skill: check each face against the line just spoken; a cleaned or changed prop must stay changed in every later shot; the hand plays as long as the music does; the first colour to return is the object the story is about; hold a leaving character about 0.7 s before the first step.

## Update, 28 Dec 2026: owner chose version A's pace; look and story of the test rejected
- Owner: B does not fit the style; A's pace approved; the test story is lame and the look is not Monk Mode. He asked for a full study before anything else.
- Done: `playbooks/monk-mode-study-tools/FULL-STUDY.md` (story, drawing, movement, editing, music, sound effects).
- NEXT: his yes on the look rules (gate W2), then the story through W1, W3 and W3R before any drawing. Do not build before that.

## Update, 28 Dec 2026 (Cairo, about 03:15): process repaired, sample film restarted from step 1
- Cause of the skipped steps: the locks live in the private repo, this repo never mentioned them, no log was opened, "tests" had no job type, and the test-clip ticket did not ask for a style skill's own gates. All fixed; see FILM LOCK in CLAUDE.md.
- Topic card, premises and the separate checker's report: private repo, monk-mode/sample-film-2026-12-28/.
- WAITING for the owner to type a key from the card, and his yes to the look. Then storytelling S0-S9, reviewer, then the character sheet. No drawing before that.
- Owner still to decide later: which channel this style belongs to. The "one word | An Animated Short Film" habit format is crowded: use the look, not that format.
