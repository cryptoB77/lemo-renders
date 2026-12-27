---
name: "ricks-clips"
description: "Use AUTOMATICALLY whenever the owner asks for a vertical 55-70 s cartoon fable Short in the Rick's Clips look (flat 2D card characters in a painted 3D world, moving camera, word-by-word captions), asks to try it on a channel, or pastes a ricks-clips handoff or handback prompt. Web chat does the beginning and the end; Claude Code makes only the video."
---

# Rick's Clips (cartoon-shorts-kit, made to work like Nvidia 3D Animation and Stickman)

The owner's name for this skill is **Rick's clips**. It is the free MIT kit `WinkLore/cartoon-shorts-kit` v1.1 (derived from Mr omi's "Claude Animated Shorts", licence in the engine's `LICENSE-mr-omi`), wrapped in the owner's process: gates, a web-chat start and end, and a Claude Code middle that only makes the video.

**What it makes:** a vertical Short of 55-70 s, 1080x1920, 30 fps: a small fable about something REAL (a mechanism checked in 2 sources), told by flat 2D "card" characters (face always to camera, clothes sliding round an invisible cylinder, planted feet) inside a painted 3D world built in code with three.js and rendered by Remotion. One continuous moving camera, something new every 1-2 s, word-by-word captions, one big exaggeration, an ending that loops into the first frame.

**Be honest about it.** Measured by the kit's author: about 20 hours and about 7,700 new lines of code for one Short, about 23 min to render 62 s on an RTX 3060 Ti. Measured by us on the 2-core workspace: about 1.8 s per frame at 1080x1920 (an estimate of about 56 min for a 62 s Short, not a promise for the owner's Mac). It is heavy on Claude usage, and building sets and animation likely needs **Opus 5.5 or Fable**: say so in gate W1 and wait for the owner to switch the model. The first Short will look like the kit's example, not like a channel's thirtieth video. The checkers only measure; they never fix anything.

## HALF SIZE BEFORE FINAL (owner 2026-12-26)
Every clip or film rendered before the final render is HALF the final width and HALF the final height: test clips,
motion tests, previews, animatics, fix-round re-renders, and one WHOLE half-size film. 1080x1920 -> 540x960;
1920x1080 -> 960x540; 3840x2160 -> 1920x1080. This holds on every route (workspace, Claude Code, Modal, RunPod pod; never GitHub-hosted runners, owner 2026-12-26).
Order: half-size clips -> half-size WHOLE film -> check and fix -> the owner says yes in his words -> full size.
Where an older line below shows a full-size test clip or goes straight to the full render, this section wins.
Not clips, so unchanged: single approval stills, thumbnails and covers, and the one timed full-size frame used to
quote a render. Proof with the gate: `ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 FILE`.
Keep half-size frames and chunks in their OWN folder, so a resumed full render can never pick them up.
Rick's Clips: `render.py render ... --scale 0.5`. Gate C10H holds his yes; ask through QUESTIONS.md from a cloud session.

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
11. **Mac (fallback):** he works on a Mac (Intel, macOS 12.7.6) with no Homebrew and no Node, and its Code tab offers only Opus 5. `install.sh` fetches the official Node into `~/.ricks-node`. The Mac is now the FALLBACK for Claude Code; a web chat cannot render it.
12. **Where Claude Code runs (2026-12-20):** by default in a **Claude Code cloud session** (claude.ai/code) on the public repo `cryptoB77/lemo-renders`, on **Opus 5.5**, with **Fable 5.2** for C4 (set and still), C7 (animation) and the independent reviews at C10 and C12. Follow the skill `cloud-code-handoff`: cloud preflight first, state pushed to the repo after every gate, automatic HANDOFF block after every step. Voice, music and Kie images are made in the web chat (connectors live there) and committed with their sha256; the cloud session only verifies and uses them.

## Owner decisions for the first videos (2026-12-19; replace the open questions)
1. **Format: standalone running series, Shorts only.** Rick's Clips is never a trailer for a long in another look (look mismatch), and never makes a long. Its channel is Small Truths (owner pick 2026-12-23). Oddly True keeps stickman longs with stickman trailers.
2. **Music: SUPERSEDED 2026-12-24 (see "Benchmark" below; music all the way).** Old text:** Music: kit default for now (option A): almost no music, very low under the voice.** For the SECOND video, prompt the owner in the same reply that finishes video 1's handback: offer to make a sample with designed Suno cues (about $0.18 for three, priced first, his yes needed) and a side-by-side comparison with the no-music version, so he decides whether to switch to option B (cues on measured hits, 18-22 LU under the voice). Until he switches, the beat-sync rule is waived for this skill by his word.
3. **No spoken CTA, no on-screen text beyond the word-by-word captions.** The cover text and the pinned question are added at packaging in the web chat.
4. **Titles: write BOTH a broad-specific question title (under about 55 characters) and a kit-pattern title ("The [object] That...") for every video, score both and the fallbacks on vidIQ (price in credits first), and use the higher score.** On a tie or a near tie, alternate from the previous video's pattern. The owner picks from the scored list.

## Benchmark: match Rick's Clips (owner 2026-12-24)
"Match the benchmark": read `references/benchmark.md` (targets = their measured range, character and world rules) and `references/camera_style.md` (move library with timing and code) at W7, C6-C8 and C11. Gates W7B, C6B and C11B enforce them; `tools/benchmark.py` measures the render. This REPLACES the 2026-12-19 "almost no music" decision: every Short has music nearly all the way, as original Suno cues built per story beat (opening, build, reveal, payoff), tempo near 92-117 as a starting point, on the cuts, mixed 14-17 dB under the voice; price first. Where this section and older kit limits (cut count, still frames, roll, caption case) disagree, this section wins, and the owner is told which check changed.

**Look lock for any character redesign or upgrade (owner 2026-12-24):** the card construction in `references/character_sheet.md` never changes (ball head with no neck, nose or ears; bean torso; ink stick limbs; hook feet; ball hands; simple ink face). Upgrades are added on top of it and drawn with the engine's own card character, never a new drawing kit. Every handoff that touches characters says this. The reviewer's first question, before any costume rule: side by side with the previous cast, is this the same drawing style? A no is a MUST-FIX. Show one character for the owner's approval before doing the rest.

**Resting eyes (owner 2026-12-25, overrides the black half-moons of `character_sheet.md` section 6 for resting faces):** white eyes with a dark pupil and a tiny white highlight up and to the left. Large solid black eyes at rest read as scary. Black squint half-moons stay for the bored look. The reviewer checks every resting face for this. The example set is one outdoor scene: many places need the concept-image plus CC0-pack route, after its 10-second pilot.

## SHOT CHECKS AND RENDER LOCK (owner 2026-12-27; code refuses, not memory)
Every Short has `shorts/<slug>/shots.ts` and `index.tsx` (copy `examples/shot_demo/`). `shots.ts` exports `film`:
camera(F) {pos, target, fov, roll in degrees}, shots (a, b, type, why, beat, light, join, fade, move, push, hold, lens, twist),
people(F) {feet x,y,z and height}, words (frames), cues (frame, kind). The scene MUST use the same camera and people
functions, and wraps only the 3D canvas in `<Joined shots={SHOTS}>` (kit/joins.tsx).

| Command (run in `my-shorts`, `python3 -I ../ricks-tools/render.py`) | What it does |
|---|---|
| `check <slug>` | the checks below, from the real camera path, in seconds |
| `render <slug> <Comp> out.mp4 --scale 0.5 -- <flags>` | checks, then half size. Full size is refused without an approved preview |
| `approve <slug> preview.mp4 --review report.md --quote "his words"` | needs the reviewer's `VERDICT: PASS` and his yes; any change after it voids it |
| `record <slug>` | after the final: adds the shot order and music to the two records (commit both) |

`npx remotion render` on its own is refused (`remotion.config.ts`). Never edit the lock, the gate or the records by hand.

Checked: 9 shot types, each proven by the picture, each with its own `why`; no repeated pattern, not the order of an
earlier film; no framing over 3 s, a new view every 2.5 s or less; joins (above) on spoken words; snap-in, pull-reveal,
travel and two others per Short, proven from the path; pushes 25 a minute; camera never still outside a declared
reaction hold; wide lens, chest-height camera, face off the caption line; light by beat; one twist with push-in, roll,
low hit and drone.

**Stillness is Rick's (owner 2026-12-27: "allow the freeze that Rick's Clips does"):** reaction holds of 12-31 frames,
characters still between actions, rare blinks, no filler breathing. The master prompt's never-frozen rule is NOT used here.

Reviewer only (code cannot judge): foreground cut by the frame edge in 7 of 10 shots, facing and walking, something
moving in the world, per 60 s a point-of-view shot, 2 object close-ups, a cutaway, a shot through something.
Honest limit: proven on a plain test film (2026-12-27), not yet on a real Short.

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

- **W1 Preflight.** Channel profile, format (vertical Short, 55-70 s), where Claude Code runs and the model flag (cloud session, Opus 5.5, Fable 5.2 at C4/C7/C10/C12; one line on plan usage, which counts toward his limit; the Mac is the fallback), and the honest cost line above. Show the table.
- **W2 Topic.** Run the owner's outlier prompt once per niche (vidIQ credits are scarce: price in dollars and credits first and wait for his yes; save the results to `channels/<slug>-topics.md`):
  > Find me long-form and short-form outlier videos in my niche from channels my size or smaller from the last 90 days. Show me the ones that beat their channel's average by the widest margin, and tell me what idea each one is built on.
  Then show **10 ideas** in a table: title, hook line, the real mechanism, the I1-I10 idea test (`references/script.md` section 1; passes with the first 8 YES), a 1-10 rating and the single biggest swipe or click-away risk with its fix. Recipe: "done wrong, wins by physics". Avoid mystery without a mechanism, pure explainers, loose trivia. **Same-story check BEFORE the table is shown (added 2026-12-25, after the owner picked a custard-moat story that another Short had told 6 days earlier):** BEFORE any score is written (owner rule 2026-12-25), run one free WebSearch limited to youtube.com for EVERY idea on the story itself (action + object + twist, not only the fact), and add a column: clear / one match / crowded, with the link. Copies are one of six scores on the topic card (channel-system G2) and never drop a story alone (owner 2026-12-27): show him the table from `tools/topic_gate.py show topic-card.md` and wait for the key he types. No story or script work before the check says OPEN; a trailer Short is exempt. Say plainly that a web search cannot see every Short. **Story bar (owner 2026-12-25):** funny and unexpected, with a twist and a real protagonist who wants something and can lose it; a clever trick with a laughing neighbour is not enough, that shape is everywhere. He picks.
- **W3 Truth, originality, safety.** The mechanism checked in 2 sources. Run originality-opinion-procedure, the copyright and monetization check, and the repetition check (never a previous film's set, story or style combination). Write `research.md` (each on-screen or spoken claim and its source). Whatever the voice claims is true.
- **W4 Script.** FIRST run the skill `story-eight-beats` (owner pick 2026-12-20, from the engine comparison): write the 8-beat table (beat, picture, action, line: hook, stakes, doubter, rival, escalation, reversal, mechanism, callback) and get the owner's OK on the table, THEN write the narration from it. Where the 8-beat skill and the kit or owner rules differ, the owner and kit rules win. Then `references/script.md` sections 2-3: 205-235 words, hook of 14-15 words ("He + past-tense verb + object + absurd detail"), "You see," once before 15 %, a mocker before 40 %, a false alarm, the viewer's question aloud, the mechanism block at 58-75 %, a last sentence that repeats a noun from the hook, no CTA, no moral. Numbers and years written as words. **Run `python3 -I ricks-tools/rulecheck.py script script.txt <seconds>`**; fix every FAIL; keep the report as evidence. Titles: per the owner decisions above, one broad-specific question title (under about 55 characters) AND one kit-pattern title, both scored on vidIQ, the higher score wins (alternate on a tie); `rulecheck.py title` on each. Show the script as one copy block with its word count.
- **W5 Reviewer.** Independent reviewer reads the script against the G list and the originality check and writes a report; apply every MUST-FIX; mark W5 with the report file.
- **W6 Owner approves the script** (approve / edit / rewrite). Nothing is voiced before this. If he edits, his version is the script.
- **W7 Production sheet + Style pick.** Only after W5 and W6. One row per sentence (`references/production_sheet.md`): action, a face to camera, camera, transition, sound, and the exaggeration marked. Then the lemo-opuscar Style pick: run its step A with the whole index, score each candidate 1-10 with biggest risk and fix, show real clips for every option, he votes. Roles that fit a Short (5-15 s each, never in the first 2 s, never back to back): a big-number beat (`shotcraft` count-up), a mechanism cutaway (`animated-svg`, an `fp2d-*` diagram look), a payoff pop (`pixelfx`). The kit's own look stays the main picture. Write the plan as a STYLE-PLAN table (row, status NOT BUILT / BUILT, evidence path): the film is not finished while a MUST row is NOT BUILT.
- **W8 Budget + handoff.** **Inputs travel through the repo, never as attachments (owner 2026-12-26).** Before giving the hand-off prompt, the web chat pushes the script, voice audio, images and music of this video to `runs/<slug>/inputs/` on `main` of the public repo `cryptoB77/lemo-renders`, with `SHA256SUMS` (`rm -f SHA256SUMS; sha256sum * > SHA256SUMS`, run inside that folder), and names the folder on the prompt's INPUTS line. Claude Code runs `git pull`, then `sha256sum -c SHA256SUMS` inside it, and stops if anything is missing. Never ask the owner to attach or drag a file into the Claude Code chat. Keys, the refs/ study stills and other people's files never go to the public repo. A file whose licence forbids redistribution (for example Mixamo) is dragged into the WEB chat, which pushes it to the PRIVATE repo `cryptoB77/automated-channels` under `runs/<slug>/inputs/`; Claude Code adds that repo and fetches only that folder (sparse, blobless clone: the repo is about 7 GB). Not yet tried by us. The prompt also carries an OWNER GO line (his own words); Claude Code saves the prompt as prompt.txt and runs `lockstep.py init <slug>` then `lockstep.py carry <slug> W8 prompt.txt`. Price in dollars: ElevenLabs voice (about $0.10-0.30 a Short on pay-as-you-go), any Suno cue ($0.06) or Kie image ($0.09). He approves a cap. Write the **HANDOFF prompt**, save it to a file, run `python3 -I ricks-tools/handoff.py lint FILE` until PASS, then say **"Next: make this video in Claude Code. Write "start" there."** and give the prompt as ONE code block:

```
Use the ricks-clips skill, CLAUDE CODE part (gates C1-C13 only). Nothing is attached: all inputs are below. I am writing "start" now.
Channel: <profile slug>. Slug: <slug>. Working title: "<title>". Series: <name, part n>. Target length: <m:ss>.
Voice: ElevenLabs eleven_v4, <voice name + id>, speed <1.1-1.2>. Music: <none | original Suno cues, plan below>.
OWNER GO: "<the owner's own words approving this build>"
INPUTS: runs/<slug>/inputs/ (on main, with SHA256SUMS)
APPROVED BUDGET (counts as my yes up to these caps): voice about $<x>, Suno <n> x $0.06, Kie <n> x $0.09; total cap $<x>.
STYLE PICK (lemo, per section): <role -> style (slug), why, score/10, biggest risk + fix, ...>.
0. Run in: Claude Code cloud session on cryptoB77/lemo-renders (public), model Opus 5.5; switch to Fable 5.2 with /model at C4, C7, C10 and C12 only. Inputs are in the INPUTS folder: git pull, sha256sum -c SHA256SUMS; use those files as they are and never regenerate them. Anything not in that folder (the voice at C3) is made as the skill says. After every gate push the state and print a HANDOFF block (skill cloud-code-handoff).
1. Step 0: cloud preflight (hosts, headless Chrome, 10-frame timing; stop and report if it fails, the Mac is the fallback), then run install.sh until INSTALL OK, then selftest. Fix any failure yourself and re-run; if Node is missing, install.sh fetches it.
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
LOCKSTEP block: at the start save this prompt as prompt.txt, run lockstep.py init <slug>, carry <slug> W8 prompt.txt and preflight; mark each gate with evidence; final table at the end.
```
Tell him what comes back: the MP4, the .srt, cover candidates, and a paste prompt for a NEW web chat.

## CLAUDE CODE: video only (gates C1-C13)
Everything runs in the working copy made by `install.sh` (`ricks-work/my-shorts`), never inside the skills folder. Read only the reference for the step you are in, never the whole kit, never a file twice, files over 300 lines by `grep -n` and line ranges. Never open a frame at full size: make a contact sheet about 800 px wide and look at it once.
- **C1 Step 0.** In EVERY Claude Code session first run `export PATH="$HOME/.ricks-node/bin:$PATH"` (the installer's Node lives there and only its own process had it on the path; without it node, npm and npx are missing and the still render fails as a knock-on). Run commands from the folder that holds `ricks-work/` (on the owner's Mac: `~/Downloads`), or pass `--work`. Then `bash <skill dir>/install.sh` (about 2-5 min; skip it when selftest already says VERDICT: OK). It stops at the first failure and names the step. Fix it yourself and re-run. Then `python3 -I ricks-tools/selftest.py quick --work ricks-work/my-shorts --skill <skill dir>`: **VERDICT: OK**. The render route that works (`render.env`) is remembered. Network hosts needed: registry.npmjs.org, nodejs.org (only if Node is missing), dl.polyhaven.org; if one is refused say which and ask the owner to allow the exact host. Never a workaround host. **Cloud session (default):** first the cloud preflight of `cloud-code-handoff`: the hosts above plus github.com reachable, headless Chrome and Node working, then time 10 frames at 540x960 and print seconds per frame and the estimated full render. Over about 2 hours: say so and plan the Full render route below (Modal, then a RunPod pod with his yes; never GitHub-hosted runners) before building. Any failed check: stop, two-line report, give the Mac fallback handoff.
- **C2 Short folder.** `cp -R examples/pirate_ship shorts/<slug>` inside the working copy (same depth). Save the handoff's script, production sheet and style pick there. Create `RULES.md`: **every note from the owner becomes a numbered rule**, and each rule that can be measured becomes a PASS/FAIL check in that Short's `checks.ts`. Start it with the kit's hard rules below and the owner's.
- **C3 Voice.** If the INPUTS folder already holds the approved voice take, use it and skip generation. Otherwise: ElevenLabs `creative_generate_speech`, model eleven_v4, the channel voice, 2 takes, keep the better one, speed 1.1-1.2 (priced inside the cap). Send both takes' file to the owner with SendUserFile only if he asked; otherwise save. Run `python audio/voice_prep.py take.mp3 --out voice_en.wav --lang en --text script.txt` (fixed gain, pauses trimmed, word times = the clock of everything; COUNT CHECK, found 2026-12-25: with `--text` the kit feeds the script to the transcriber as a hint and its word list can silently lose the opening, 47 of 230 words on the crow Short, so the captions would start late. The number of timed words must equal the script's word count, otherwise transcribe again WITHOUT the hint and match the result to the script word by word; when the handoff supplies a checked word list, use it and never re-run this step), then `python3 -I ricks-tools/rulecheck.py voice voice_en.wav script.txt`: 55-70 s and 3.4-4.0 words/s. If the length is off, re-run with another `--speed` (only ffmpeg `atempo`, never rubberband, never per-take loudnorm).
- **C4 The set + still.** Write the set's level spec first (every part with detail, materials, lights, living elements), then build it complete once, from reusable functions (`Builder`, `paintedWood`, `Ropes`, `cloth`, `inkOutline`, `Sea`; `references/look_and_light.md`). One light preset per time of day, a strong warm key, blue fill, painted sky over a free HDRI, neutral tone mapping, night blue and bright. Everything in `layout.ts` as numbers. Render ONE still at 540x960, look, then one at 1080x1920. A **fresh reviewer subagent** compares it with the spec; at most 2 rounds.
- **C5 STOP 3.** Show the owner the still and wait for his words. Nothing is animated before. What he approved is never touched again.
- **C6 Characters** (`references/character_sheet.md`, `character_techniques.md`): `cast.ts` is data only, invented designs, never another series' characters. Debug the skeleton once. Place every character in every section where its place is on screen; nothing vanishes (it leaves, falls or flies out).
- **C7 Animation** (`references/acting_and_poses.md`): a pose is a pure function of the frame. Anticipation, strike, settle; chain reactions body, head, arm, object; a visual gag per sentence, the big gag as silence, charge, hit, wave; nobody freezes; hand contacts computed from the object's real shape.
- **C8 Camera** (`references/camera_and_cuts.md`): the joins, lens and moves of SHOT CHECKS above; framings at least 16 frames apart, roll at most 2 degrees per frame. `render.py check <slug>` must print SHOTS: PASS before any render. Log = evidence.
- **Stills-first review (owner pick 2026-12-20, from the engine comparison; runs after C7/C8, before C9).** Render key frames with `remotion still` at every shot start and about every 3 s (540x960), plus one frame on each anchor word of the production sheet, and tile them into contact sheets. A fresh reviewer compares every frame with the narration word it sits on and answers: where does the picture stop matching the words? For each fault: the time (m:ss above 60 s), what to change, what stays fixed (voice timing, the approved C5 still), and the frames to compare. Fix, then re-render the SAME frames and compare. A fault that repeats becomes a numbered rule in RULES.md and, if measurable, a check in checks.ts. No full render while a fault from this review is open. Known traps from the engine test: a beat whose picture does not show the spoken noun ("the statue" with no statue in frame), a payoff that barely moves (a glide of 1.5 m), a science beat too small to read at phone size, faceless or back-turned extras in a crowd beat, and props larger than a head in the lower-centre foreground.
- **C9 Cost + test render.** Render 10 frames at 540x960, multiply, and tell the owner the total in one line BEFORE the full render. Then a test render WITHOUT captions (`PirateShipNoCaptions`-style composition: captions change on every word and would count as pops), `python checkers/flaw_scan.py video.mp4 outdir --meta flaw_meta.json`, look at every sheet; intended events go in the meta file as `planned`. Hit scan if the scene logs collisions.
- **C10 Plan-vs-build audit.** The STYLE-PLAN table and RULES.md: every MUST row BUILT with a frame or clip path. An independent reviewer checks it row by row. Inserts from the style pick are built and looked at as 5-15 s standalone clips BEFORE they are cut into the film.
- **Full render route (owner 2026-12-26: NO video renders on GitHub-hosted runners, GitHub terms; do not dispatch `ricks-shards.yml`).** Every render before the final is HALF size. For the full-size final, in this order: (1) Modal (the owner's account; tested 2026-12-26 and 27 with Blender and a 2D Short, this kind of render not timed there yet; $1 of credit and no GPU until his card is on it, planned January 2027, then set a spending limit with him; sign-in and prices in `cloud-gpu-blender-render`; time a few frames, then say the cost and the credit left before the run); (2) a rented RunPod pod, priced in dollars, only after the owner's yes, and stopped as soon as the file is downloaded and checked; (3) the fallback is the cloud session or chat workspace below, slower ($0). Render in resumable pieces in the foreground; keep the no-caption and caption versions; sound is mixed afterwards (C11 sound step).
- **C10H Half-size film.** The whole film at `--scale 0.5` with sound in `out/half/`; he watches it and answers. No full render before his yes.
- **C11 Full render + sound.** `python3 -I ../ricks-tools/render.py render <slug> <Comp> out/<slug>_en.mp4 -- --crf=16 --concurrency=2 --timeout=120000 $RENDER_FLAGS > logs/render.log 2>&1` (flags from `render.env`; show only `tail -5` and `grep -iE "error|warn"`). Run it in the foreground in resumable pieces, never as a detached job (a stopped job is lost). Start each batch 5 frames early and drop them. Keep one render without captions. Sound: cue times come from the animation code (frame / 30), never typed by hand; `audio/sound.py` mixes the voice untouched, effects on their frames (at least 1.1 per second, none that sounds like a voice), and music. **Music follows the owner's decision above (kit default, almost none, until he switches to designed cues at video 2); once switched, it follows the beat-sync rule**: the hook cut, counters, text and cuts sit on the music's real hits, designed as short cues (opening, build, reveal, ending), 14-17 dB under the voice. Final mix -14 LUFS, true peak at most -1 dBTP. If only the sound changes, mux again with ffmpeg; never re-render.
- **C12 Full-file QA.** `python3 -I ricks-tools/rulecheck.py video out/<slug>_en.mp4` must show no FAIL. Contact sheet every 3 s of the final file plus the loop strip (last 12 frames + first 6): LOOK at them, and watch the whole film. Write the timed `.srt` from the word times. Render 3 cover candidates (9:16, crest top centre, text and key subjects 8-80 % of the height). The independent reviewer on the final file finishes BEFORE anything is sent; one fix round, once.
- **C13 Deliver.** Save the files together, then `python3 -I ricks-tools/handoff.py back --slug .. --title .. --video .. --srt .. --cover .. --checks logs/final_checks.txt --cost .. --voice .. --style .. --channel ..`. END the last message with **"Next: open a NEW web chat, paste the prompt below, and drag in the video, the .srt and the cover candidates."**, then print the prompt in full. Nothing is published or uploaded.

### Automatic handoff after every step (owner, 2026-12-20)
End EVERY finished gate (W-groups and C-gates) with: the state pushed to the repo (working folder, lockstep log, reports, last still or clip) with the commit hash printed, then ONE paste block in the format of `cloud-code-handoff` (done with evidence paths, next gate, model to use, budget left, do-not-touch list, the owner's quoted words for W2, W6, W7 and the W5 report path, so a fresh run never blocks on W1-W8). Say where to paste it (new cloud session on which model, or new web chat). Push after every gate, because a cloud session can end at any time. He never asks for it.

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
- **A7 Upgrade review (after video 1, also offer the music sample and side-by-side for video 2, priced first):** a ranked list of what to change in the skill, taken from this video's evidence (reviewer files, notes, fix rounds, slow or costly steps): what happened, which file, the exact edit, the benefit. One line if nothing. He picks; for each pick show the `propose_skills` card in the same reply (a whole `.skill` file if other files change). Never edit the skill on your own.

## Where the owner's rules beat the kit (order of authority: owner > channel profile > kit)
| Kit default | Owner's rule that wins | What happens |
|---|---|---|
| Music very low, no beat link | Owner decision 2026-12-19: kit default for now; sample plus side-by-side offered at video 2 | cues on measured hits (option B) only after the owner switches |
| No on-screen text, no CTA | Trailer-pointer and end-card rules; Shorts cover text | web chat adds the cover and pointer at packaging; the picture stays text-free |
| Title "The [object] That..." | Owner decision 2026-12-19: write both patterns, vidIQ score picks, alternate on a tie | `rulecheck.py title` warns on the kit pattern: ignore that warning when the score picked it |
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
lockstep/ricks-clips.steps.json   the 30 gates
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
- 2026-12-20: compared with the NoCodeHack animation engine on the same script and voice: Rick's Clips won on picture quality (the engine plateaued at about 6/10 after six review rounds: faceless extras, stiff staging). Borrowed from it: the 8-beat story method (W4), the stills-first review (before C9) and the split render on GitHub (ricks-shards.yml; 20 runners, frame-identical, about 11 min for 2030 frames; that route was stopped on 2026-12-26, GitHub terms).
- 2026-12-20: Claude Code moved cloud-first (Opus 5.5 default, Fable 5.2 at the quality gates) because his Mac offers only Opus 5; automatic handoff after every step; the first cloud run must do the preflight (hosts, headless Chrome, frame timing) and nothing is assumed until it passes.