---
name: "ricks-clips"
description: "Use AUTOMATICALLY whenever the owner asks for a vertical 55-70 s cartoon fable Short in the Rick's Clips look (flat 2D card characters in a painted 3D world, moving camera, word-by-word captions), asks to try it on a channel, or pastes a ricks-clips handoff or handback prompt. Web chat does the beginning and the end; Claude Code makes only the video."
---

# Rick's Clips (cartoon-shorts-kit, made to work like Nvidia 3D Animation and Stickman)

The owner's name for this skill is **Rick's clips**. It is the free MIT kit `WinkLore/cartoon-shorts-kit` v1.1 (derived from Mr omi's "Claude Animated Shorts", licence in the engine's `LICENSE-mr-omi`), wrapped in the owner's process: gates, a web-chat start and end, and a Claude Code middle that only makes the video.

**What it makes:** a vertical Short of 55-70 s, 1080x1920, 30 fps: a small fable about something REAL (a mechanism checked in 2 sources), told by flat 2D "card" characters (face always to camera, clothes sliding round an invisible cylinder, planted feet) inside a painted 3D world built in code with three.js and rendered by Remotion. One continuous moving camera, something new every 1-2 s, word-by-word captions, one big exaggeration, an ending that loops into the first frame.

**Be honest about it.** Measured by the kit's author: about 20 hours and about 7,700 new lines of code for one Short, about 23 min to render 62 s on an RTX 3060 Ti. Measured by us on the 2-core workspace: about 1.8 s per frame at 1080x1920 (an estimate of about 56 min for a 62 s Short, not a promise for the owner's Mac). It is heavy on Claude usage, and building sets and animation likely needs **Opus 5.5 or Fable**: say so in gate W1 and wait for the owner to switch the model. The first Short will look like the kit's example, not like a channel's thirtieth video. The checkers only measure; they never fix anything.

## The owner's standing rules for this skill (2026-12-19)
1. **Split of work:** the **web chat** does everything before the render (gates W1-W8) and after it (A1-A7). **Claude Code** does ONLY the video (C1-C13). Every hand-over ends with a ready paste prompt; he never writes one. A paste prompt carries everything inline: never "see the attached file".
2. **Lockstep:** every gate in `lockstep/ricks-clips.steps.json` is run in order with `python3 -I tools/lockstep.py` (copy in the working folder as `ricks-tools/lockstep.py`). `mark` is refused while an earlier gate is open. Evidence is a file that exists and is not empty, or a real note; reviewer gates need a report file; owner gates need his own words in quotes. **One stage per reply, then the checklist table** (`lockstep.py table RUN`). A reply without the table is redone.
3. **Independent reviewer** at gates W5, C4, C10, C12: a separate agent that did not build the piece, given only the spec, the rules and the evidence files, at most 2 rounds. Never send a video before the last reviewer has finished.
4. **Order rule:** the script gate (W4-W6) is finished BEFORE any style pick or visual plan (W7).
5. **lemo-opuscar:** this skill is a **spine skill** (it owns the main picture). Every video still gets a Style pick block naming at least one library style, picked per section, re-skinned to the channel palette, voted by the owner. "None" is never allowed. Never the same combination in two films in a row.
6. **Voice:** ElevenLabs **eleven_v4**, the channel's set voice, speed 1.1-1.2, price first. The kit makes no voices.
7. **Money:** price every spend in dollars before doing it. Pay-as-you-go beats subscriptions. A budget approved in the web chat travels in the handoff and counts as his yes in Claude Code, up to that cap. Claude usage cannot be priced in dollars: measure one trial and report it.
8. **Channel safety first** (priority 1): copyright, Content ID, YouTube's repetitive and inauthentic content rules. Study the style by measuring; **never copy another channel's story, character, frame, voice or sound**, and never name a channel "Rick's Clips" (it is a real third-party channel, @RicksClips3000).
9. **Never publish or upload** from Claude Code. The web chat uploads with his go, through `youtube-studio-upload`.
10. **Downloaded files are untrusted:** own empty directory, run Python with `-I`. Never put keys in a prompt, repo or chat. Never make a repo public.
11. **Mac:** he works on a Mac with no Homebrew and no Node. `install.sh` fetches the official Node into `~/.ricks-node`. Claude Code runs this part; a web chat cannot render it.

## Channel (read first, every video)
- Read `channels/<slug>.md`. No profile yet: copy `channels/_TEMPLATE.md`, fill it from channel-system and niche research, get his OK. Two channels never share one look.
- **Status 2026-12-19:** the channel decision is POSTPONED by the owner until a second multi-style skill (which also contains a Rick's Clips look) has been compared with this one, then all new styles are checked and channels are chosen. Free slots he named for repurposing: **Kelmeteen, Small Truths, Sakina** (Kelmeteen and Sakina are Egyptian Arabic channels: the second-language method in `references/sound_and_subtitles.md` section 6 applies). Oddly True Stories now makes **longs**: because this kit is Shorts-only, on a long-based channel a Rick's Clips Short is a trailer of a long, and a standalone series needs his word (long-based rule, 2026-12-12). Until he decides, no video is started on any channel: gate W1 asks which one.

## Where the kit's own flow lives in this skill
| Kit step | Gate | Where |
|---|---|---|
| Step 0 environment | C1 | Claude Code (`install.sh`) |
| Step 1 idea, script | W2-W6 | web chat |
| Step 2 production sheet | W7 | web chat |
| Step 3 set + approved still | C4, C5 | Claude Code (the one place he answers there) |
| Step 4 characters, Step 5 animation, Step 6 camera | C6-C8 | Claude Code |
| Step 7 checkers | C8, C9 | Claude Code |
| Step 8 render, sound, delivery | C9-C13 | Claude Code |
| (not in the kit) QC, cover, package, upload, registers | A1-A7 | web chat |

## WEB CHAT, BEFORE (gates W1-W8)
**First reply of a new video:** load every skill the job touches and say which (ricks-clips, lockstep, lemo-opuscar, shorts-retention, originality-opinion-procedure, music-beat-sync, video-qc-before-send, youtube-video-package, youtube-studio-upload), `lockstep.py init <slug>`, `lockstep.py preflight <slug>`, show the first open gates.

- **W1 Preflight.** Channel profile, format (vertical Short, 55-70 s), the model flag (Opus 5.5 or Fable for the Claude Code build), and the honest cost line above. Show the table.
- **W2 Topic.** Run the owner's outlier prompt once per niche (vidIQ credits are scarce: price in dollars and credits first and wait for his yes; save the results to `channels/<slug>-topics.md`):
  > Find me long-form and short-form outlier videos in my niche from channels my size or smaller from the last 90 days. Show me the ones that beat their channel's average by the widest margin, and tell me what idea each one is built on.
  Then show **10 ideas** in a table: title, hook line, the real mechanism, the I1-I10 idea test (`references/script.md` section 1; passes with the first 8 YES), a 1-10 rating and the single biggest swipe or click-away risk with its fix. Recipe: "done wrong, wins by physics". Avoid mystery without a mechanism, pure explainers, loose trivia. He picks.
- **W3 Truth, originality, safety.** The mechanism checked in 2 sources. Run originality-opinion-procedure, the copyright and monetization check, and the repetition check (never a previous film's set, story or style combination). Write `research.md` (each on-screen or spoken claim and its source). Whatever the voice claims is true.
- **W4 Script.** `references/script.md` sections 2-3: 205-235 words, hook of 14-15 words ("He + past-tense verb + object + absurd detail"), "You see," once before 15 %, a mocker before 40 %, a false alarm, the viewer's question aloud, the mechanism block at 58-75 %, a last sentence that repeats a noun from the hook, no CTA, no moral. Numbers and years written as words. **Run `python3 -I ricks-tools/rulecheck.py script script.txt <seconds>`**; fix every FAIL; keep the report as evidence. Title: a broad-specific QUESTION under about 55 characters (the owner's rule beats the kit's "The [object] That..."); `rulecheck.py title`. Show the script as one copy block with its word count.
- **W5 Reviewer.** Independent reviewer reads the script against the G list and the originality check and writes a report; apply every MUST-FIX; mark W5 with the report file.
- **W6 Owner approves the script** (approve / edit / rewrite). Nothing is voiced before this. If he edits, his version is the script.
- **W7 Production sheet + Style pick.** Only after W5 and W6. One row per sentence (`references/production_sheet.md`): action, a face to camera, camera, transition, sound, and the exaggeration marked. Then the lemo-opuscar Style pick: run its step A with the whole index, score each candidate 1-10 with biggest risk and fix, show real clips for every option, he votes. Roles that fit a Short (5-15 s each, never in the first 2 s, never back to back): a big-number beat (`shotcraft` count-up), a mechanism cutaway (`animated-svg`, an `fp2d-*` diagram look), a payoff pop (`pixelfx`). The kit's own look stays the main picture. Write the plan as a STYLE-PLAN table (row, status NOT BUILT / BUILT, evidence path): the film is not finished while a MUST row is NOT BUILT.
- **W8 Budget + handoff.** Price in dollars: ElevenLabs voice (about $0.10-0.30 a Short on pay-as-you-go), any Suno cue ($0.06) or Kie image ($0.09). He approves a cap. Write the **HANDOFF prompt**, save it to a file, run `python3 -I ricks-tools/handoff.py lint FILE` until PASS, then say **"Next: make this video in Claude Code. Write "start" there."** and give the prompt as ONE code block:

```
Use the ricks-clips skill, CLAUDE CODE part (gates C1-C13 only). Nothing is attached: all inputs are below. I am writing "start" now.
Channel: <profile slug>. Slug: <slug>. Working title: "<title>". Series: <name, part n>. Target length: <m:ss>.
Voice: ElevenLabs eleven_v4, <voice name + id>, speed <1.1-1.2>. Music: <none | original Suno cues, plan below>.
APPROVED BUDGET (counts as my yes up to these caps): voice about $<x>, Suno <n> x $0.06, Kie <n> x $0.09; total cap $<x>.
STYLE PICK (lemo, per section): <role -> style (slug), why, score/10, biggest risk + fix, ...>.
1. Step 0: run install.sh until INSTALL OK, then selftest. Fix any failure yourself and re-run; if Node is missing, install.sh fetches it.
2. Create the lockstep run and follow gates C1-C13 in order, one at a time, with the table after each. Mark each with real evidence.
3. Build the video exactly as the skill says. At gate C5 stop and show me the set still; wait for my words before animating.
Your job is ONLY the video: no title, description, tags, thumbnail text or schedule. Never publish or upload anything.
End with the web-chat paste prompt from HANDBACK.md.
=== SCRIPT (script.txt, read exactly, <n> words) ===
<the whole script>
=== PRODUCTION SHEET (one row per sentence) ===
<the whole table>
=== CLAIMS AND SOURCES (every spoken claim -> source URL) ===
<table>
=== CAST AND SAFETY NOTES ===
<invented characters only, designs, what is never shown>
LOCKSTEP block: at the start run lockstep.py init <slug> and preflight; mark each gate with evidence; final table at the end.
```
Tell him what comes back: the MP4, the .srt, cover candidates, and a paste prompt for a NEW web chat.

## CLAUDE CODE: video only (gates C1-C13)
Everything runs in the working copy made by `install.sh` (`ricks-work/my-shorts`), never inside the skills folder. Read only the reference for the step you are in, never the whole kit, never a file twice, files over 300 lines by `grep -n` and line ranges. Never open a frame at full size: make a contact sheet about 800 px wide and look at it once.
- **C1 Step 0.** In EVERY Claude Code session first run `export PATH="$HOME/.ricks-node/bin:$PATH"` (the installer's Node lives there and only its own process had it on the path; without it node, npm and npx are missing and the still render fails as a knock-on). Run commands from the folder that holds `ricks-work/` (on the owner's Mac: `~/Downloads`), or pass `--work`. Then `bash <skill dir>/install.sh` (about 2-5 min; skip it when selftest already says VERDICT: OK). It stops at the first failure and names the step. Fix it yourself and re-run. Then `python3 -I ricks-tools/selftest.py quick --work ricks-work/my-shorts --skill <skill dir>`: **VERDICT: OK**. The render route that works (`render.env`) is remembered. Network hosts needed: registry.npmjs.org, nodejs.org (only if Node is missing), dl.polyhaven.org; if one is refused say which and ask the owner to allow the exact host. Never a workaround host.
- **C2 Short folder.** `cp -R examples/pirate_ship shorts/<slug>` inside the working copy (same depth). Save the handoff's script, production sheet and style pick there. Create `RULES.md`: **every note from the owner becomes a numbered rule**, and each rule that can be measured becomes a PASS/FAIL check in that Short's `checks.ts`. Start it with the kit's hard rules below and the owner's.
- **C3 Voice.** ElevenLabs `creative_generate_speech`, model eleven_v4, the channel voice, 2 takes, keep the better one, speed 1.1-1.2 (priced inside the cap). Send both takes' file to the owner with SendUserFile only if he asked; otherwise save. Run `python audio/voice_prep.py take.mp3 --out voice_en.wav --lang en --text script.txt` (fixed gain, pauses trimmed, word times = the clock of everything), then `python3 -I ricks-tools/rulecheck.py voice voice_en.wav script.txt`: 55-70 s and 3.4-4.0 words/s. If the length is off, re-run with another `--speed` (only ffmpeg `atempo`, never rubberband, never per-take loudnorm).
- **C4 The set + still.** Write the set's level spec first (every part with detail, materials, lights, living elements), then build it complete once, from reusable functions (`Builder`, `paintedWood`, `Ropes`, `cloth`, `inkOutline`, `Sea`; `references/look_and_light.md`). One light preset per time of day, a strong warm key, blue fill, painted sky over a free HDRI, neutral tone mapping, night blue and bright. Everything in `layout.ts` as numbers. Render ONE still at 540x960, look, then one at 1080x1920. A **fresh reviewer subagent** compares it with the spec; at most 2 rounds.
- **C5 STOP 3.** Show the owner the still and wait for his words. Nothing is animated before. What he approved is never touched again.
- **C6 Characters** (`references/character_sheet.md`, `character_techniques.md`): `cast.ts` is data only, invented designs, never another series' characters. Debug the skeleton once. Place every character in every section where its place is on screen; nothing vanishes (it leaves, falls or flies out).
- **C7 Animation** (`references/acting_and_poses.md`): a pose is a pure function of the frame. Anticipation, strike, settle; chain reactions body, head, arm, object; a visual gag per sentence, the big gag as silence, charge, hit, wave; nobody freezes; hand contacts computed from the object's real shape.
- **C8 Camera** (`references/camera_and_cuts.md`): at most 10-12 cuts, framings at least 16 frames apart, roll at most 2 degrees per frame, still frames at most 8 %. Run the Short's checks: every line PASS before any long render. Log = evidence.
- **C9 Cost + test render.** Render 10 frames at 540x960, multiply, and tell the owner the total in one line BEFORE the full render. Then a test render WITHOUT captions (`PirateShipNoCaptions`-style composition: captions change on every word and would count as pops), `python checkers/flaw_scan.py video.mp4 outdir --meta flaw_meta.json`, look at every sheet; intended events go in the meta file as `planned`. Hit scan if the scene logs collisions.
- **C10 Plan-vs-build audit.** The STYLE-PLAN table and RULES.md: every MUST row BUILT with a frame or clip path. An independent reviewer checks it row by row. Inserts from the style pick are built and looked at as 5-15 s standalone clips BEFORE they are cut into the film.
- **C11 Full render + sound.** `npx remotion render <entry> <Comp> out/<slug>_en.mp4 --crf=16 --concurrency=2 --timeout=120000 $RENDER_FLAGS > logs/render.log 2>&1` (flags from `render.env`; show only `tail -5` and `grep -iE "error|warn"`). Run it in the foreground in resumable pieces, never as a detached job (a stopped job is lost). Start each batch 5 frames early and drop them. Keep one render without captions. Sound: cue times come from the animation code (frame / 30), never typed by hand; `audio/sound.py` mixes the voice untouched, effects on their frames (at least 1.1 per second, none that sounds like a voice), and music. **Music follows the owner's beat-sync rule**: the hook cut, counters, text and cuts sit on the music's real hits, designed as short cues (opening, build, reveal, ending), 18-22 LU under the voice. Final mix -14 LUFS, true peak at most -1 dBTP. If only the sound changes, mux again with ffmpeg; never re-render.
- **C12 Full-file QA.** `python3 -I ricks-tools/rulecheck.py video out/<slug>_en.mp4` must show no FAIL. Contact sheet every 3 s of the final file plus the loop strip (last 12 frames + first 6): LOOK at them, and watch the whole film. Write the timed `.srt` from the word times. Render 3 cover candidates (9:16, crest top centre, text and key subjects 8-80 % of the height). The independent reviewer on the final file finishes BEFORE anything is sent; one fix round, once.
- **C13 Deliver.** Save the files together, then `python3 -I ricks-tools/handoff.py back --slug .. --title .. --video .. --srt .. --cover .. --checks logs/final_checks.txt --cost .. --voice .. --style .. --channel ..`. END the last message with **"Next: open a NEW web chat, paste the prompt below, and drag in the video, the .srt and the cover candidates."**, then print the prompt in full. Nothing is published or uploaded.

### The kit's hard rules (copy into every `RULES.md`)
- Characters are 2D cards: face always to camera, body turns only round the vertical axis, never a 3D volume puppet. Everything sharp (blur only towards the edges and only sometimes). Varied colour, no sepia cast, no purple or dirty-pink cast on walls and skies.
- Word-by-word subtitles always on (one white word, black outline, centred at y = 1344). No on-screen text except signs that belong to the world (owner's additions are below). Music very low. No sound effect that sounds like a voice.
- Nothing is placed 'in the air' by eye: contacts come from numbers. Anything laid over a surface sits at least 4 cm above it.
- Something new at least every 2.5 s, checked by the 1 fps alike-frame test. A frame with over 35 % near-white pixels fails. Every mistake becomes a check.
- Study a style by measuring it; never copy another channel's scripts, characters, shots, frames, voices or sounds.

## WEB CHAT, AFTER (gates A1-A7), run from the handback prompt, one per reply
- **A1 QC.** Watch the whole video end to end first (frames every 3 s, the loop strip, the sound), then he sends notes by mm:ss. Apply every note in ONE pass as a numbered fix list; re-render only what changed, via Claude Code with a short paste prompt ("Use the ricks-clips skill, CLAUDE CODE part. Fix list for <slug>: ...; re-render only the affected pieces"). Use `video-qc-before-send`.
- **A2 Cover.** Pick and rate the 3 candidates 1-10 with the biggest click-away risk; the title must not repeat the cover text. `rulecheck.py cover FILE`.
- **A3 Package** (`youtube-video-package`): main title + 2-3 fallbacks scored on vidIQ (broad-specific question); the WHOLE description as one copy-all block (main keyword in the first sentence, sources, "original music made with Suno" if music is ours, never "AI voice"); 3-5 hashtags; tags; timed `.srt`; series name and part number with the next part; playlist with a description (Shorts and longs never share one); pinned comment with a dividing question; community post text. The video file is part of the package. Package only after the QC findings are fixed or approved.
- **A4 Schedule:** the MIDDLE hour of vidIQ's recommended window, Cairo time; no Short on a long's day; a go-live reminder.
- **A5 Upload** with his go, through `youtube-studio-upload` (Claude in Chrome, new tab, video muted, wait for the upload to finish before the form), info cards to related OWN-channel videos.
- **A6 Registers:** lemo-opuscar Channel looks row, the channel profile's film log, and the Style and Spine Browser sample (slug 76a8de10-bdb8-4a0d-9dc2-39f8a0a96cd0): the sample of this spine comes ONLY from a film made with it, cut from the posted version, labelled honestly. Until the first film exists the sample stays empty.
- **A7 Upgrade review:** a ranked list of what to change in the skill, taken from this video's evidence (reviewer files, notes, fix rounds, slow or costly steps): what happened, which file, the exact edit, the benefit. One line if nothing. He picks; for each pick show the `propose_skills` card in the same reply (a whole `.skill` file if other files change). Never edit the skill on your own.

## Where the owner's rules beat the kit (order of authority: owner > channel profile > kit)
| Kit default | Owner's rule that wins | What happens |
|---|---|---|
| Music very low, no beat link | Beat sync on every video with music; short cues, never one bed | cues on measured hits, still 18-22 LU under the voice |
| No on-screen text, no CTA | Trailer-pointer and end-card rules; Shorts cover text | web chat adds the cover and pointer at packaging; the picture stays text-free |
| Title "The [object] That..." | Broad-specific question titles | `rulecheck.py title` warns |
| Shorts-only standalone series | Long-based rule | standalone needs his word; otherwise the Short is a trailer |
| User records the voice | ElevenLabs eleven_v4 | made in C3 inside the cap |
| Stop 2 (script and voice approved together) | Script approved in the web chat (W6); the voice is measured (C3) and reviewed at QC (A1) | a changed voice is a fix-list item |
| Kit allows its own look only | Every video gets a lemo Style pick | W7, built and checked at C10 |
| No loudness target beyond -14 | -14 LUFS, true peak at most -1 dBTP after AAC | `rulecheck.py video` FAIL otherwise |
| Words may carry digits | Numbers and years as words in spoken text | `rulecheck.py script` warns |

## Files
```
SKILL.md                     this file
install.sh                   Node (if missing) -> engine -> npm install -> fetch-assets -> typecheck -> check -> selftest; prints INSTALL OK
engine.tar.gz                the kit v1.1 (kit/, examples/, checkers/, audio/, scripts/, licences, NOTICE)
MANIFEST.json                sha256 of every file here (selftest checks it)
lockstep/ricks-clips.steps.json   the 29 gates
tools/lockstep.py            init / check / mark / waive / preflight / table
tools/rulecheck.py           script, title, voice, video, cover checks: PASS / WARN / FAIL
tools/handoff.py             lint (the Claude Code prompt) and back (HANDBACK.md for the web chat)
tools/selftest.py            quick / full environment test; remembers the render route in render.env
references/*.md              the kit's 9 references (script, production sheet, look and light, character sheet and techniques,
                             acting and poses, camera and cuts, sound and subtitles, known errors)
channels/_TEMPLATE.md        a new channel's profile
```

## Honest limits (from the kit's own README, plus what we measured)
Nautical outdoor example only (no interiors, no indoor lighting presets). Blob shadows. No production layer in the kit (SEO, package, upload are ours). Not a one-click maker. No voices, music or sound effects included. Kit characters are the older generation. Remotion is free for individuals and small companies. The workspace cannot reach YouTube and has no GPU: the video is rendered on the owner's Mac. The kit was measured from 35 Rick's Clips Shorts; that channel (248K subscribers, Shorts of about 0.5M-35M views) tells fact-based fables acted out, so overlap with Oddly True's niche is real: the originality check at W3 is not optional.

## Lessons log
- 2026-12-19: built from the kit. Installed and verified here: `npm install`, `fetch-assets` (6 files, about 20 MB), `typecheck` clean, `check` RESULT: PASS, still render OK. Remotion's own browser download failed (`remotion.media` unreachable): the system Chrome route (`--browser-executable=... --gl=swangle`) worked, and `selftest.py` now tries the routes in order. A detached background render did not survive: never run a real render as a detached job.
- 2026-12-19: the owner's Mac has no Homebrew and no Node; a Claude Code chat, not a plain Terminal, is the place to run `install.sh`.
