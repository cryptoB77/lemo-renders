---
name: "monk-mode-films-flat-story"
description: "Use when the owner asks for a video in the Monk Mode Films (Flat Story Film) look or names the monk-mode-films-flat-story skill, or pastes a monk-mode-films-flat-story handoff or handback prompt (the look of Monk Mode Films) (for ordinary work in a similar look prefer ricks-clips). Web chat does the gates before and after; Claude Code makes only the video."
---

# Monk Mode Films (Flat Story Film)

**Look:** flat 2D cartoon with thick outlines and round simple heads, a life or habit story told with picture, short on-screen lines and age or day tags (the Monk Mode Films look).
**Format:** 16:9, about 2.5-5 min. Final master 3840x2160; every test render half size. Trailer Shorts are NOT built by this skill yet: make them as a separate run with shorts-retention (1080x1920, 8-80 % safe area).
**Script:** No narration plan: a beat sheet plus short on-screen lines (about 40-120 words in the whole film, provisional). No speech was found in four of their films (Whisper, 28 Dec 2026): the story is carried by picture, on-screen words, music and effects.
**Reference channel:** Monk Mode Films (youtube.com/@MonkModeFilms). 33.4K subscribers, 27 videos, 2:44-7:35. Biggest video 2.9M ("Lust vs Love", about two months old), then 730K, 442K, 360K; the latest uploads 11K-19K; the numbered series "Lust vs Love" (11 parts) holds most of the higher ones. (Checked 26 Dec 2026.) Study by measuring, never copy.
**Source:** the owner's tutorial video (https://youtu.be/9AEl1WTpdJ8) named the channel; the look was studied from real frames.
**Overlap with skills we already own:** Closest: ricks-clips and ai-story-shorts (both vertical, both different in look).

Full look description and the do-not-copy list: `references/look-spec.md`. Read it before W2.

## TESTS: ONE EXCEPTION, HIS TO GIVE (owner 2026-12-28)
A film for a channel follows every gate below. A film made only to test this style or a technique (for example for the Style and Spine Browser) may skip gates, but only the ones he approves: run `tools/step_guard.py ask LOG`, ask him ONCE in plain words what may be skipped, write his answer with `step_guard.py exception LOG "WHAT IS TESTED" "HIS WORDS"` (`--only` for some of them), then take the ticket. Never skip alone, never decide alone that something is a test. A test film never goes on a channel; for that it starts again at W1. Why: the first film made with this skill was rejected as lame and slow: it was called a pace test, had no story card, no look approval and no log. The lock now asks for these steps and for the storytelling skill before a test clip, a render or a hand-off (`tools/step_guard.py ticket` in cryptoB77/automated-channels). If that repo cannot be attached, stop and say so.

## How this skill works
1. **Web chat, before (W1-W8):** channel and niche, topic, STORY CARD (storytelling skill), beat sheet, independent story reviewer, production sheet, claims, audio plan, budget, then ONE paste prompt for Claude Code, built and linted.
2. **Claude Code, video only (C1-C13):** audio, art, tests, independent look review (C7R), render, checks, independent final reviewer, `HANDBACK.md`.
   Cloud-first on the public repo `cryptoB77/lemo-renders` (follow `cloud-code-handoff`); the Mac is the fallback. The repo copy has no `refs/` folder.
   **Inputs travel through the repo, never as attachments (owner 2026-12-26).** Before giving the hand-off prompt, the web chat pushes the script, voice audio, images and music of this video to `runs/<slug>/inputs/` on `main` of the public repo `cryptoB77/lemo-renders`, with `SHA256SUMS` (`rm -f SHA256SUMS; sha256sum * > SHA256SUMS`, run inside that folder), and names the folder on the prompt's INPUTS line. Claude Code runs `git pull`, then `sha256sum -c SHA256SUMS` inside it, and stops if anything is missing. Never ask the owner to attach or drag a file into the Claude Code chat. Keys, the refs/ study stills and other people's files never go to the public repo. A file whose licence forbids redistribution (for example Mixamo) is dragged into the WEB chat, which pushes it to the PRIVATE repo `cryptoB77/automated-channels` under `runs/<slug>/inputs/`; Claude Code adds that repo and fetches only that folder (sparse, blobless clone: the repo is about 7 GB). Not yet tried by us.
3. **Web chat, after (A1-A7):** QC against the stills, thumbnail, package, schedule, upload (only on the owner's go), registers, upgrade review.
One stage per reply. After each stage show the lockstep table. Never skip ahead: `python3 -I tools/lockstep.py check RUN GATE` refuses.

## Owner rules (all channels)
1. **Nothing attached.** The hand-off prompt has the script, production sheet, claims and style pick inline. Files reach Claude Code through `runs/<slug>/inputs/` in the repo, never as attachments.
2. **Research yourself**, list sources in the description; never copy another channel's story, characters, frames, voice, sound or title. Third-party videos are studied by measuring, never reproduced. No named third-party channel in our titles.
3. **Script gate first:** finish the script reviewer (W3R) before any style pick, visual plan or spend. Always wait for each independent reviewer's report before the next stage.
4. **Style pick per section** through lemo-opuscar (real clips; load the Style and Spine Browser artifact 76a8de10-bdb8-4a0d-9dc2-39f8a0a96cd0; best style per section wins; the spine wins ties). Update the Channel looks register when a look is set.
5. **Voice:** ElevenLabs `eleven_v4` only. Every generated audio is downloaded and sent to the owner as audio at once.
6. **Sound:** about -14 LUFS, true peak -1 dBTP. Beat sync on the music's real hits (music-beat-sync, listen). Music as several short cues (music-cue-design), never one long bed. Descriptions say the music is original, made with Suno, when used. Never write "AI voice" in a description.
7. **Vertical Shorts:** 1080x1920 only; text and key subjects inside 8-80 % of the height; backgrounds may bleed. **Longs:** final master 3840x2160 (tests half size); thumbnail text 3 words or fewer; packaging before narration.
8. **Series from the start** (no one-off videos). Shorts of a long are trailers, with the question title (broad-specific-titles).
9. **Price every spend in dollars first** and wait for the yes. The default route here is free code; any paid image or clip needs a dollar price and the owner's yes. Never put a key in a prompt, repo or chat.
10. **Never publish or upload** without the owner's go. Upload only through YouTube Studio in Claude in Chrome (a new tab, video muted), after the package is complete.
11. **Whole video watched** before anything is sent; no file goes to the owner before the independent reviewer has finished (unless he asks).
12. **Handover discipline:** long chats get a handoff; files used more than once are pushed to the repo the same turn (never to a public repo, except cryptoB77/lemo-renders for code renders, which holds no keys; the owner accepts this video's script, voice and images being public there, 2026-12-26).
13. Timestamps above 60 s are written as minutes:seconds.

## Build route (free by default)
HTML + SVG + GSAP puppet rig: one character builder with parts (head, eyes, brows, mouth, limbs) reused in every shot, filmed headless to MP4 with puppeteer (in the build folder `npm i puppeteer gsap`; say the download size first; record versions in ASSETS.md). Free, but the most drawing work per new setting.

## The gates (lockstep/monk-mode-films-flat-story.steps.json)
| Gate | Where | What |
|---|---|---|
| W1 | web | Channel first, then niche, sub-niche, ideal viewer and one-line promise; only then stories. Topic card opened (tools/topic_gate.py in cryptoB77/automated-channels: channel line, 10+ searched ideas, rivals read, separate checker, the owner's yes in plain words). True and invented stories are judged on the same scale. Originality/monetization check (originality-opinion-procedure). New series from the start: name, part number, next part. |
| W2 | web | Visual DNA confirmed: read references/look-spec.md, open refs/, watch at least one more current video of the reference with SOUND (voice, music, pacing, first 30 s), update the spec, then show the owner the DNA and the NOT-COPIED list and get his yes BEFORE any style bible. No style pick here. (owner’s own words) |
| W3S | web | STORY CARD, required (owner 2026-12-28): load the storytelling skill and run S0-S7 in order: techniques chosen with reasons, core word, question, ending line, hero's want, obstacle, the choice that costs him, loops, beats joined by BUT / THEREFORE, hook. This film has no narrator, so 'exact words' in the card are the on-screen line or the picture action. `story_gate.py card story-card.md` = PASS and the card shown to the owner. No card, no beat sheet. |
| W3 | web | Beat sheet built FROM the story card (every beat names the card line it serves), with every on-screen line: hook image in the first 2 s, planted object, escalation by age or day tags or a score, payoff that returns to the planted object; channel name at the end only. A beat that serves no card line is cut. |
| W3R | web | Independent story reviewer (tools/reviewers/story_reviewer.md in cryptoB77/automated-channels, plus storytelling S9): judges whether the story is worth watching, against one hit and one flop, not only mistakes; every finding fixed or owner-approved (script gate before ANY visual plan). The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| W4 | web | Only after W3R: lemo-opuscar style pick per section (real clips, owner votes; a supporting style may not replace the look in look-spec.md). Then the production sheet: shots with time, action, camera, on-screen words, audio; model sheet and palette. |
| W5 | web | Claims and sources list (fact-checked, weak sources fixed BEFORE the package); copyright and monetization-safety check (music licence, no third-party characters/songs, repetitive-content rule). |
| W6 | web | Music and SFX cue plan (several short cues that follow the story, beat sync on real hits); voice only if W2 chose one (ElevenLabs eleven_v4); written, nothing generated yet. |
| W7 | web | ASSET LIST with source and licence (own drawn art, fonts, Suno music, SFX; any paid item priced in dollars) and APPROVED BUDGET with caps; the owner's yes in his own words. (owner’s own words) |
| W8 | web | Hand-off prompt built with everything inline and linted (tools/handoff.py lint = PASS); owner says go. (owner’s own words) |
| C1 | code | Environment check passed (tools/setup_env.sh prints ENV OK), disk checked before any large render (df). |
| C2 | code | Hand-off read in full; script measured (rulecheck script); lockstep run initialised. |
| C3 | code | Audio made first (voice if any, music cues), downloaded and sent to the owner at once; real duration measured; beat or shot sheet re-timed to it. |
| C4 | code | Character and prop kit drawn as our own vectors per the channel profile (hero, accent colour, fonts); licences in ASSETS.md; nothing traced or cut from the reference; the kit sheet is checked by a separate agent, then shown to the owner and approved in his own words. (owner’s own words) |
| C5 | code | First-frame test rendered at half size and looked at. |
| C6 | code | Hardest-action test (the most difficult shot in the production sheet) rendered at half size and looked at. |
| C7 | code | Last-frame test rendered at half size and looked at; end card checked if the format needs one. |
| C7R | code | Look review before the full render: an independent agent that did not build compares the test frames and one 15 s half-size test clip with references/look-spec.md line by line (each line PASS or FAIL with a timestamp), checks the NOT-COPIED list and that the channel's own hero, colour and fonts are used; every FAIL fixed. If refs/ is absent (repo copy), say so in the report: the A1 side-by-side check is then the first look-match proof. The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| C8 | code | Full render done in resumable pieces (tracked or foreground, never a detached background job). |
| C9 | code | tools/rulecheck.py video = no FAIL (size, loudness -14 LUFS / -1 dBTP, near-white, frozen stretches, alike-frame). |
| C10 | code | Sound: music cues on the beat (hook cut, text pops, age and day cards), SFX hit the contact frame; voice balance only if W2 chose a voice; the .srt holds the on-screen lines. |
| C11 | code | Whole video watched end to end (frames every 3 s plus the last 12) and a contact sheet viewed; notes written with mm:ss timestamps. |
| C12 | code | Independent reviewer (separate agent that has not seen the build) watches the finished file and writes three verdicts: STORY, LOOK, FAULTS, each ending PASS or FAIL, plus the sha256 of the file it watched; every finding fixed; a file changed after its PASS goes back. Report file saved. The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| C13 | code | HANDBACK.md written by tools/handoff.py back; video, .srt and cover candidates ready; nothing published. |
| A1 | web | QC in the new web chat: whole video watched; 8 of our frames placed side by side with refs/ (technique matches, nothing copied); owner's notes by mm:ss fixed (video-qc-before-send). |
| A2 | web | Thumbnail (16:9, 3 words or fewer, crest top left). |
| A3 | web | Package: main title + 2-3 fallbacks (broad-specific question title), whole description as one copy block, hashtags, tags, .srt, series, playlist, pinned comment, community post. |
| A4 | web | Schedule at the middle hour of vidIQ's recommended window (Cairo time); no Short on a long's day. |
| A5 | web | Upload through YouTube Studio in Claude in Chrome ONLY after the owner's go. (owner’s own words) |
| A6 | web | Registers updated: Channel looks register, style used, assets and costs. |
| A7 | web | Upgrade review: what failed or surprised, fixed as a class in this skill (propose_skills card). |

Run (with `export PATH="$HOME/.ricks-node/bin:$PATH"`): `python3 -I tools/lockstep.py init RUN`, then `check`, `mark RUN GATE --evidence FILE_OR_TEXT`, `preflight`, `table`. `waive` only with the owner's own words in quotes. After the render: `init RUN`, `carry RUN C13 HANDBACK.md`, then A1-A7.

## Hand-off prompt (gate W8): paste into Claude Code
Build it with everything inline, then `python3 -I tools/handoff.py lint prompt.txt`.
```
Use the monk-mode-films-flat-story skill, CLAUDE CODE part. Your job is ONLY the video: never publish, upload or post anything.
Nothing is attached. Everything is below.
Skill files: use the installed skill; if it is not installed, read `.claude/skills/monk-mode-films-flat-story/` in cryptoB77/lemo-renders (references/look-spec.md is the only visual reference there).
Slug: <slug>   Working title: "<title>"   Channel: <channel>   Series: <name, part N, next part>
Format: 16:9, 3840x2160, 150-300 s
Voice: <voice: none, music and SFX only (or the eleven_v4 voice chosen at W2)>
APPROVED BUDGET: <dollar caps per paid step, or "$0 free code route">
STYLE PICK: <lemo-opuscar pick per section, with the library style names>
INPUTS: runs/<slug>/inputs/   (pushed with SHA256SUMS; write none if there are no files)
ASSET LIST: <each asset: source, licence, who downloads it>
OWNER GO: "<the owner's own words approving this build, in quotes>"
LOCKSTEP: first save this whole prompt as prompt.txt, then `python3 -I tools/lockstep.py init RUN` and `python3 -I tools/lockstep.py carry RUN W8 prompt.txt`, then gates C1-C13 in order (C7R after C7); read references/look-spec.md first; the reviewers at C7R and C12 are separate agents; show the table after each gate.
=== STORY CARD
<the whole story-card.md that passed story_gate.py>
=== SCRIPT
<beat sheet: one beat per line with its on-screen words>
=== PRODUCTION SHEET
<shots with time, action, camera, words on screen, audio; hero, accent colour and fonts from the channel profile>
=== CLAIMS AND SOURCES
<claim, source URL, checked; or "fiction, no real-world claims">
```

## Honest limits
- No film has been made with this skill yet: nothing here is proven. The C5-C7R tests decide whether the look holds.
- The first study covered frames from 2 videos, muted. The full study of 28 Dec (four films, with sound) is in lemo-renders `playbooks/monk-mode-study-tools/FULL-STUDY.md` and goes into look-spec.md once the owner approves the look. Retention is not known.
- The reference channel is young; its view counts can fall, and other channels may copy the same look. Check the demand again at W1.
- The alike-frame and frozen-stretch checks in rulecheck.py can WARN on calm or dark scenes; look before changing anything.
- Copyright: original characters, art, music and stories only.

## Files
`references/look-spec.md`; `refs/` (8 study stills, third-party, analysis only, never in a video or a public repo); `channels/_TEMPLATE.md`; `lockstep/`; `tools/`; `MANIFEST.json`.

## Lessons log
- 2026-12-28: this skill never named the storytelling skill; its only story step was one line (W3). A test film was drawn without a story and the owner found it lame. Fix: gate W3S, a story reviewer at W3R, three verdicts at C12, and the lock asks for all of it.
- 2026-12-26 (second review): an empty script, sheet or claims block and a missing owner go could pass the lint; any file could carry or pass a gate; reviewer reports now need VERDICT: PASS; a wrong-size final only warned; ffmpeg was off PATH; the carry command in the prompt did not run as printed.
