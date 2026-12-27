---
name: "ifverse-cinematic-stickman"
description: "Use when the owner asks for a video in the Ifverse (Cinematic Stickman) look or names the ifverse-cinematic-stickman skill, or pastes a ifverse-cinematic-stickman handoff or handback prompt (the look of Ifverse) (for ordinary work in a similar look prefer stickman-story-studio). Web chat does the gates before and after; Claude Code makes only the video."
---

# Ifverse (Cinematic Stickman)

**Look:** black stick figures with a warm rim light in layered flat-vector scenes with soft gradients, depth blur and thin letterbox bars (2.0:1): a "what if you ..." story with real measurements on screen (the Ifverse look).
**Format:** 16:9 with letterbox bars, about 6-15 min. Slow to render at 4K because of the blur layers. Final master 3840x2160; every test render half size. Trailer Shorts are NOT built by this skill yet: make them as a separate run with shorts-retention (1080x1920, 8-80 % safe area).
**Script:** about 700-2,200 spoken words. Measured on their audio (27 Dec 2026): 3.0-3.6 words/s while talking, 1.4-2.1 words/s over the whole clip because of pauses. The generated voice is the real clock.
**Reference channel:** Ifverse (youtube.com/@IfverseTales). 65.4K subscribers, 49 videos, 5:48-17:53. Biggest videos 4.7M (about two months old), 1.4M, 710K; recent uploads 2K-58K; the hits continue as parts 2 and 3. (Checked 26 Dec 2026.) Study by measuring, never copy.
**Source:** the owner's tutorial video (https://youtu.be/9AEl1WTpdJ8) named the channel; the look was studied from real frames.
**Overlap with skills we already own:** Closest: stickman-story-studio (3D toon stickman). This one is layered 2.5D with film lighting.

Full look description and the do-not-copy list: `references/look-spec.md`. Read it before W2.

## MEASURED STYLE (owner approved 2026-12-27; wins over older pacing and camera lines)
Measured on the first 4 minutes of their four most viewed videos (numbers only in `references/measured.md`). He compared clips of ours and
called the measured-style one (with a few big moves) definitely better.
1. **Joins:** hard cuts, at least 8 in 10. No long soft fades. Cuts are not timed to words; one view per thought, 1.7-3 s.
2. **Camera:** most views locked; about 1 in 4 a slow push-in at 1-3 % a second (at most 4); pull-outs rare. Constant speed.
3. **Travelling moves (snap zoom, fly-through, fast pull-back, whip pan), measured on their channel with a blind second count:** about 3 a minute on average, at most 5 (their busiest video; the quietest had under 1). Sometimes in back-to-back pairs, up to 6 in 30 s. Use them for reveals; whip pans change the scene.
4. **Frame:** bars 2.0:1 (30 px at 960x540, 120 px at 3840x2160). Labels and numbers stay fixed on screen and never cover a face.
5. **Story:** voice from 0.0 s on a concrete moment with the power already working; a "normal person vs you" number early; a goal or an
   opponent; characters speak lines to each other (second voice); the title card between about 0:10 and 0:35, over a MOVING picture
   (a still card was the weakest spot of our test); end on an open question into the next part.
6. **Places:** change often; 3-4 depth layers with a blurred foreground; top-down, over-the-shoulder and full-screen diagram views.
7. **Characters:** dressed, hands with fingers, one colour per person. The pictures match the words and props stay joined to hands.
8. **Sound:** music and effects together 6-12 dB under the voice; master -14 LUFS.
9. **Check:** write the views to `views.json` and run `python3 -I tools/camera_check.py views.json` (no FAIL) before the half-size film.
10. **Worked example (pacing and story only):** `references/example-test3/` (26 s, placeholder voices). Its art is replaced by the art route below.

## ART ROUTE (approved by the owner 2026-12-27: "Yes, much better. Approved.")
Places are painted by an image model as separate flat layers; characters and everything a hand touches are drawn in code; one light and colour pass
goes over both. The target picture is `references/art-kit/approved-look.jpg`. Read `references/art-kit/PROMPTS.md` before W4 and C4: it holds the
order, the four prompts, the rules the test taught, and the measured cost and speed. Start from `references/art-kit/art.html`, never from the test 3 art.
- **Faces stay minimal** (cream marks on a black ball head, without ears, lips, teeth or tongue). A dark head with human features can read as a racial
  caricature: the C4 and C7R reviewers check it and a doubt is a FAIL.
- Painted places cost money: price them at W7 (3-4 pictures a place, places reused) and wait for his yes.

## WHEN TO USE EACH MOVE (studied 27 Dec 2026 and checked by a blind second reviewer)
Few rules are firm. Treat "weak" and "one video" as options, not laws. Numbers are cases that fit / cases seen.
| Move or change | Use it to... | How solid |
|---|---|---|
| Hard cut | carry on: the default join (about 9 in 10) | no special story job |
| Fast push-in | land on the thing being named, often as the way into the next shot | medium (13/16) |
| Fast pull-back | widen from a detail to the whole it belongs to (crowd, board, diagram, world) | medium (13/15), partly true of any pull-back |
| Torn-paper wipe | switch from the plus section (the gain) to the minus section (the cost), on the turn line ("Minus.", "The catch?") | strong (6/6), one video only |
| Torn split screen | show gain and cost side by side: once to announce the two sides, then to close each minus section before cutting back to plus | strong for the closing use (6 of 6 minus sections), one video only |
| Short dissolve | move to a new section, place or time. Most new sections still cut or whip. Rare: about 1 join in 20 | medium-strong (14/17) |
| Whip pan | jump to the next item, test or setup | weak (6/9), 2 of 4 videos |
| White or burst flash | accent a speed or reflex beat | weak (4/5), one video only |
| Punch-ins, then pull-back | tell three people's or items' fates one by one, then show the total | one list only |
| Follow | track a ball or object in flight | 3/3, one video only |
| Tilt or pan | carry the eye to the next picture | weak (3 cases) |
| Cut in a dialogue | show the person speaking | only 3 cases looked at |
| Slow push-in, locked frame | no story pattern found. Keep slow push-ins to about 1 view in 4; let something move inside a locked frame | none |

### The two-sided format (gain and cost), with the torn paper
1. Announce it: a torn line comes down the middle of the hero as the question is asked ("what's life like with ...?").
2. **Plus** section: warm colours, a plus badge in a corner.
3. **Torn-paper wipe**, left to right, about 0.25 s, on the turn line.
4. **Minus** section: cold colours, a minus badge.
5. **Torn split screen**, about 1.2 s: plus on the left, minus on the right. Then cut back to the next plus section. The last one holds longer (2.6 s).
Code: `references/moves/torn.js` (`tornWipe`, `tornSplit`; test-rendered on flat colours, not yet used in a film).
A split screen can also show two places at the same moment (seen once, another video). In `views.json` the wipe's join is `wipe`.

In the production sheet, every travelling move names its job from this table. A move with no job stays a locked frame.

## How this skill works
1. **Web chat, before (W1-W8):** idea, script or beat sheet, independent reviewer, production sheet, claims, audio plan, budget, then ONE paste prompt for Claude Code, built and linted.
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
9. **Price every spend in dollars first** and wait for the yes. In this skill the places are painted (paid, small) and the rest is free code: every picture batch needs a dollar price, a cap and the owner's yes. Never put a key in a prompt, repo or chat.
10. **Never publish or upload** without the owner's go. Upload only through YouTube Studio in Claude in Chrome (a new tab, video muted), after the package is complete.
11. **Whole video watched** before anything is sent; no file goes to the owner before the independent reviewer has finished (unless he asks).
12. **Handover discipline:** long chats get a handoff; files used more than once are pushed to the repo the same turn (never to a public repo, except cryptoB77/lemo-renders for code renders, which holds no keys; the owner accepts this video's script, voice and images being public there, 2026-12-26).
13. Timestamps above 60 s are written as minutes:seconds.

## Build route
One canvas page with `window.seek(scene, t)` (`references/art-kit/art.html`): painted layers at different depths, code-drawn cast with one edge light, soft shadows,
dust, grade, labels and bars. Filmed headless by `render.py` (Python playwright) to MP4. About 0.27 s a frame at half size on one core: render one scene per process, in pieces.

## The gates (lockstep/ifverse-cinematic-stickman.steps.json)
| Gate | Where | What |
|---|---|---|
| W1 | web | Channel slot, ideal viewer, one-line promise; topic passes the owner's 4-point topic test and the originality/monetization check (originality-opinion-procedure, topic-selection-rules). New series from the start: name, part number, next part. |
| W2 | web | Visual DNA confirmed: read references/look-spec.md, open refs/, watch at least one more current video of the reference with SOUND (voice, music, pacing, first 30 s), update the spec, then show the owner the DNA and the NOT-COPIED list and get his yes BEFORE any style bible. No style pick here. (owner’s own words) |
| W3 | web | Script written in second person: "what if you had X", a measured normal-versus-you comparison early, stakes that rise, a cost of the power, a hook into the next part; channel name at the end only; sources for every science number. |
| W3R | web | Independent script reviewer report read and every finding fixed or owner-approved (script gate before ANY visual plan). The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| W4 | web | Only after W3R: lemo-opuscar style pick per section (real clips, owner votes; a supporting style may not replace the look in look-spec.md). Then the production sheet: shots with time, action, camera, on-screen words, audio; model sheet and palette. |
| W5 | web | Claims and sources list (fact-checked, weak sources fixed BEFORE the package); copyright and monetization-safety check (music licence, no third-party characters/songs, repetitive-content rule). |
| W6 | web | Voice (ElevenLabs eleven_v4) and music/SFX cue plan (several short cues, hits on the number reveals); written, nothing generated yet. |
| W7 | web | ASSET LIST with source and licence (painted places: number of pictures, model and dollar price read that day; own drawn art, fonts, Suno music, SFX) and APPROVED BUDGET with caps; the owner's yes in his own words. (owner’s own words) |
| W8 | web | Hand-off prompt built with everything inline and linted (tools/handoff.py lint = PASS); owner says go. (owner’s own words) |
| C1 | code | Environment check passed (tools/setup_env.sh prints ENV OK), disk checked before any large render (df). |
| C2 | code | Hand-off read in full; script measured (rulecheck script); lockstep run initialised. |
| C3 | code | Audio made first (voice if any, music cues), downloaded and sent to the owner at once; real duration measured; beat or shot sheet re-timed to it. |
| C4 | code | Art kit per references/art-kit/PROMPTS.md: places painted as separate layers inside the approved cap, characters and hand props drawn in code per the channel profile (hero, accent colour, fonts); licences in ASSETS.md; nothing traced or cut from the reference; the kit sheet (every place, face and enlarged hand) is checked by a separate agent, caricature check included, then shown to the owner and approved in his own words. (owner’s own words) |
| C5 | code | First-frame test rendered at half size and looked at. |
| C6 | code | Hardest-action test (the most difficult shot in the production sheet) rendered at half size and looked at. |
| C7 | code | Last-frame test rendered at half size and looked at; end card checked if the format needs one. |
| C7R | code | Look review before the full render: an independent agent that did not build compares the test frames and one 15 s half-size test clip with references/look-spec.md line by line (each line PASS or FAIL with a timestamp), checks the NOT-COPIED list and that the channel's own hero, colour and fonts are used; every FAIL fixed. If refs/ is absent (repo copy), say so in the report: the A1 side-by-side check is then the first look-match proof. The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| C8 | code | Full render done in resumable pieces (tracked or foreground, never a detached background job). |
| C9 | code | tools/rulecheck.py video = no FAIL (size, loudness -14 LUFS / -1 dBTP, near-white, frozen stretches, alike-frame). |
| C10 | code | Sound: music cues on the beat (hook cut, counters, text pops), voice-over-music balance, SFX hit the contact frame. |
| C11 | code | Whole video watched end to end (frames every 3 s plus the last 12) and a contact sheet viewed; notes written with mm:ss timestamps. |
| C12 | code | Independent reviewer (separate agent that has not seen the build) finished and every finding fixed; report file saved. The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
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
Use the ifverse-cinematic-stickman skill, CLAUDE CODE part. Your job is ONLY the video: never publish, upload or post anything.
Nothing is attached. Everything is below.
Skill files: use the installed skill; if it is not installed, read `.claude/skills/ifverse-cinematic-stickman/` in cryptoB77/lemo-renders (references/look-spec.md is the only visual reference there).
Slug: <slug>   Working title: "<title>"   Channel: <channel>   Series: <name, part N, next part>
Format: 16:9, 3840x2160, 360-900 s
Voice: <ElevenLabs eleven_v4 voice, id, pace>
APPROVED BUDGET: <dollar cap for the painted places, plus any other paid step>
STYLE PICK: <lemo-opuscar pick per section, with the library style names>
INPUTS: runs/<slug>/inputs/   (pushed with SHA256SUMS; write none if there are no files)
ASSET LIST: <each asset: source, licence, who downloads it>
OWNER GO: "<the owner's own words approving this build, in quotes>"
LOCKSTEP: first save this whole prompt as prompt.txt, then `python3 -I tools/lockstep.py init RUN` and `python3 -I tools/lockstep.py carry RUN W8 prompt.txt`, then gates C1-C13 in order (C7R after C7); read references/look-spec.md first; the reviewers at C7R and C12 are separate agents; show the table after each gate.
=== SCRIPT
<the whole script, one sentence per line>
=== PRODUCTION SHEET
<shots with time, action, camera, words on screen, audio; hero, accent colour and fonts from the channel profile>
=== CLAIMS AND SOURCES
<claim, source URL, checked; or "fiction, no real-world claims">
```

## Honest limits
- No full film has been made with this skill yet. Proven so far: pacing and story in a 26 s test, and the art in two 4 s scenes (independent reviewer PASS, owner approved). A whole film, a 4K render and travelling moves through painted layers are not proven.
- The first study used muted stills; the 27 Dec study measured 4 videos (4 minutes each). Writing quality and retention were not measured, and 249 of 401 shots could not be measured for camera.
- The reference channel is young; its view counts can fall, and other channels may copy the same look. Check the demand again at W1.
- The alike-frame and frozen-stretch checks in rulecheck.py can WARN on calm or dark scenes; look before changing anything.
- Copyright: original characters, art, music and stories only.

## Files
`references/look-spec.md`; `references/art-kit/` (approved picture, prompts, engine, layers); `references/measured.md`; `refs/` (8 study stills, third-party, analysis only, never in a video or a public repo); `channels/_TEMPLATE.md`; `lockstep/`; `tools/`; `MANIFEST.json`.

## Lessons log
- 2026-12-27 (art test): painted places plus code-drawn characters approved. First version failed review (stopwatch hand, friend standing inside a lounger, brownish figures, sliding contact): the causes are now rules in `references/art-kit/PROMPTS.md`.
- 2026-12-27: the look notes' "slow push-ins and drifts" and 2.35:1 bars were guesses; measured: locked camera, hard cuts, 2.0:1. A first camera measurement was also wrong (character movement counted as camera): mask figures and calibrate before quoting a number.
- 2026-12-26 (second review): an empty script, sheet or claims block and a missing owner go could pass the lint; any file could carry or pass a gate; reviewer reports now need VERDICT: PASS; a wrong-size final only warned; ffmpeg was off PATH; the carry command in the prompt did not run as printed.
