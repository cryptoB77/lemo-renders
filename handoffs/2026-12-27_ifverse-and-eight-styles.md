# HANDOFF: the eight character styles, now at Monk Mode (updated Mon 28 Dec 2026, 13:00 Cairo)

This page replaces everything older in this file. The old notes are kept under "History" at the bottom: use them only to look something up.

## 1. First thing: restore check (tell him the result in the first reply)
Load these skills first: channel-system, niche-flip, lockstep, virality, monk-mode-films-flat-story.
1. `git pull` this repo and say the newest commit. Attach the private repo with add_repo (cryptoB77 / automated-channels, push access), then a small clone:
   `git clone -q --depth 50 --filter=blob:none --sparse <address add_repo gives> automated-channels`, then inside it
   `git sparse-checkout set tools lockstep channel-profiles monk-mode plugins handoffs double-take/niche-study-2026-12-27 skills-backup/pending`.
2. These must exist. This repo: `playbooks/monk-mode-study-tools/FULL-STUDY.md`, `RESULTS.md`, `pace-test/film.html`, `playbooks/film-lock/film_lock.py`.
   Private repo: `lockstep/stops.json`, `tools/reviewers/story_reviewer.md`, `monk-mode/sample-film-2026-12-28/topic-card.md`, `monk-mode/reference/SHA256SUMS` (run `sha256sum -c SHA256SUMS` inside `monk-mode/reference`: 51 files, all OK).
3. `python3 -I tools/step_guard.py stops` must end with "41 film skills set, 0 still guessed".
4. Say whether the note "FILM LOCK (automatic)" appeared at the start of the chat. It was seen working in the old chat: rules shown at the start, a render command stopped without a ticket, let through with one. No need to test it again.

## 2. NEXT STEP, APPROVED: the niche study ("The free niche study is approved, yes", 28 Dec 12:40)
Question to answer: which channel, niche and sub-niche does the Monk Mode look belong to, or should it stay a style in the library?
- Cost: $0. Free searches first; only the free daily vidIQ credits, and say how many before using them. No paid step.
- How: channel-system with niche-flip, step by step, log opened with `lockstep.py preflight new-channel LOG` (save under `monk-mode/niche-study-2026-12-28/` in the private repo). Use his exact outlier prompt (memory: standing-rules-detail), once per direction.
- Compare three directions, true and invented stories treated equally:
  A. inner battles, invented (habits, fear, regret, discipline); B. true endurance and survival; C. relationships, invented.
- For each: search demand; hits of the last 90 days from small channels; how many copies already failed; whether it can be monetized; whether the same viewer would want part 2 to 8; how well the look carries it.
- Films are opened and read, never judged by title. YouTube works through Claude in Chrome (new tab, paused and muted in the same step, closed afterwards). A separate checker opens the sources itself before reading our notes.
- Then the channel question. Facts so far: he cannot create new channels; he wants at most three channels in the end; Gesmak is now Oddly True Stories (its series order is fixed), Hagat Betetkalem is Drawn to Tech, Body Notes is On Purpose; Double Take's study of 27 Dec dropped its psychology series (many small failures), so direction A needs strong proof before it goes near Double Take. "No channel, keep it as a library style" is an honest answer too.
- Show him: one table, a clear recommendation, the biggest risk. He decides in plain words.

## 3. After his decision
1. Ask him ONCE whether the Monk Mode sample film is a style test for the Style and Spine Browser or a film for the chosen channel.
   Style test: `tools/step_guard.py ask LOG`, ask what may be skipped, write his answer with `exception`. My advice to give him: keep the story card and the character sheet, because the rejected test failed exactly there; the niche, topic, title and package steps can go.
   Channel film: every step, from W1.
2. Still open from him: his yes to the look rules (gate W2). The do-not-copy list is in FULL-STUDY.md.
3. Then story card (storytelling skill), story reviewer, character sheet for his yes, test clip, reviewer for story, look and faults.
4. After Monk Mode: Bradikinin, Lockopia, Miko, DoomPerk, Zack D. Films, Zelva, one at a time. Each gets the storytelling gate (W3S) in its text when its turn comes; the lock already asks for it. Ifverse is approved and finished, but its text needs that gate too.

## 4. His decisions (do not reopen)
- He never types a key. Plain words are enough.
- Style tests are the ONE exception to the full step list. HE gives it, each time; Claude never skips alone. Ask once, not step by step.
- Monk Mode pace: version A, measured on the real channel (median shot about 3.25 s, opening card about 4 s). Version B is out.
- The first test's story (lame, slow) and look are rejected. Stories may be true or invented.
- Storytelling is a required step in every story film. Niche and sub-niche come before any story.
- The Poon Lim pick is on hold. Its topic card is not ready: no channel line, no rivals read.
- Reviewers judge story, look and faults. A reviewer's number counts only after the blind test (`tools/reviewers/calibrate.py`). That test has not been run; offer it, it is not approved yet.
- Image model for painted places and objects: Nano Banana 3. Ifverse art approved.

## 5. Sent to him on 28 Dec, check whether he saved them
- Saved already: Monk Mode skill with the storytelling gate; Film Lock 0.1.0.
- Updates, status 28 Dec 13:00 (each has ONE place to save it): Film Lock 0.2.1 (newest, contains 0.2.0, which is what was installed at 12:55) in the old Monk Mode chat; monk-mode-films-flat-story and style-spine-sample-clips cards in the old Monk Mode chat; lockstep final card in the chat "Double Take #1" (the same text, byte for byte, as the Monk Mode chat's lockstep.skill; the older card in the Oddly True chat must not be saved). channel-system and lemo-opuscar are already in his account. First check in the new chat: is Film Lock 0.2.1 installed and does the lockstep skill contain "ONE EXCEPTION (owner 2026-12-28)"? If not, tell him where to save it.
- Backup zip (two parts) is in his Downloads: monk-mode-handoff-2026-12-28-part1.zip and -part2-sheets.zip.
- `python3 -I tools/skill_updates.py list` shows what is still waiting.

## 6. Where things are
| What | Where |
|---|---|
| Full study and measured pace | this repo, `playbooks/monk-mode-study-tools/` |
| Rejected test: code and small clips | same folder, `pace-test/` |
| Their four films, contact sheets, comparison picture | PRIVATE repo, `monk-mode/reference/` (never in this public repo) |
| Topic card, checker's report, 13 ideas | PRIVATE repo, `monk-mode/sample-film-2026-12-28/` |
| Locks, stop points, reviewer briefs | PRIVATE repo, `lockstep/`, `tools/`, `tools/reviewers/` |
| Film Lock add-on source | PRIVATE repo, `plugins/film-lock/` |
| Zip of the notes, sheets and test code | sent in the old chat as `monk-mode-handoff-2026-12-28.zip` |

- Scheduled tasks: none belong to the old chat, nothing to move (checked 28 Dec).
- Browser: no tab was left under the old chat's control. He heard a video playing at 03:38; the source was not found.
- Known limit of Film Lock: it reads the text of a command, so a note that only mentions a render command is stopped too. Put such text in a file.
- Recommended model for the new chat: Opus 5.6 at High effort.

---

# History (older notes, superseded where they differ)

## Old page of 27 Dec 2026

### Old restore check (do not run, use the one at the top)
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
