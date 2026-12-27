---
name: "nvidia-3d-animation"
description: "Use AUTOMATICALLY whenever the owner asks for a new tech or digital news documentary (NVIDIA, AI, chips, RAM and memory prices, Big Tech, CEO stories) in the Nvidia 3D Animation look (2D cartoon with 3D depth: caricatures, tilted 3D charts, night maps, painted locations), for the Drawn to Tech channel (@DrawnToTech-77) or any channel with a profile in channels/, or when he pastes a Nvidia 3D Animation handoff or handback prompt. Not the stickman look (that is stickman-story-studio)."
---

# Nvidia 3D Animation (tech-news cartoon documentaries, 16:9 longs)

The owner's name for this skill is **Nvidia 3D Animation**, so it is never confused with Stickman Animation (`stickman-story-studio`). The engine inside it is the StickStory pack: Remotion and React, CPU only.

Faceless news-explainer documentaries:
- a voiced script, read by an ElevenLabs narrator;
- caricatures of real tech CEOs (neutral only) and a viewer stand-in called **Max**;
- tilted 3D charts with counters, night maps with light beams, and painted locations;
- a calm camera (slow drifts, cross-fades) and freeze-frame rings;
- synthesized sound effects and an optional Suno music bed.

Everything is drawn in code. No stock footage, no AI video.

## HALF SIZE BEFORE FINAL (owner 2026-12-26)
Every clip or film rendered before the final render is HALF the final width and HALF the final height: test clips,
motion tests, previews, animatics, fix-round re-renders, and one WHOLE half-size film. 1080x1920 -> 540x960;
1920x1080 -> 960x540; 3840x2160 -> 1920x1080. This holds on every route (workspace, Claude Code, Modal, RunPod pod; never GitHub-hosted runners, owner 2026-12-26).
Order: half-size clips -> half-size WHOLE film -> check and fix -> the owner says yes in his words -> full size.
Where an older line below shows a full-size test clip or goes straight to the full render, this section wins.
Not clips, so unchanged: single approval stills, thumbnails and covers, and the one timed full-size frame used to
quote a render. Proof with the gate: `ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 FILE`.
Keep half-size frames and chunks in their OWN folder, so a resumed full render can never pick them up.
Nvidia 3D: `mkdir -p ../../99-exports/half && bash ../tools/render_long.sh <Comp> ../../99-exports/half/<slug>.mp4 public/<slug>/mix.wav 60 0.5`; after his yes the same command without `half/` and with scale `1`. Single clips: `npx remotion render ... --scale=0.5`.
**The lock (in `render_long.sh`):** above scale 0.5 it refuses until the half-size WHOLE film is approved. After his yes:
`bash ../tools/render_long.sh approve <Comp> <half.mp4> public/<slug>/mix.wav "his words"`. A later change in `src/` or the
video's `public/` folder needs a new preview. Full films render ONLY through this script, never with a typed
`npx remotion render`. Run `install.sh` again so an older install gets the lock. Never edit `approvals/` by hand.

## CALM CAMERA (owner 2026-12-27; wins over every older camera or transition line)
He watched the same opening four ways (original, Rick's Clips pace, eased, calm) and chose calm. Rick-style snap zooms, fly-throughs and
moving cards were "disorienting", "unjustified" and "jerking". So this channel does NOT use Rick's Clips camera techniques.
1. Every film is built with `<CalmFilm>` (`src/styles/stickstory/calm.tsx`): no whip, no zoom-through, no snap-in, no shake, no motion blur.
2. Camera: mostly still or a slow drift. Zoom at most 1.15, a move takes at least 0.8 s, and only when the words give a reason.
   Scene-internal `Cam` keys stay at 1.35 or less. The component stops the render with a list when a plan breaks a limit.
3. Scenes join with an 8-frame cross-fade on the script's cut. A scene that is still empty holds the previous picture (`show`). No black.
4. Labels, date chips, name tags, stamps and footnotes go in the scene's `O` layer, which the camera never moves. Name tags 50 px or more
   (`size={58}`), footnotes 28 px or more. A stamp never covers text the viewer is still reading.
5. Lists and cards: the camera stays still; each item animates on its own spoken word (border in its colour, slight grow, the others dim,
   its own small action such as a ballot dropping or a door opening).
6. Something in the PICTURE changes at least every 5 s (an item arriving, a counter, a light). Never fill a quiet stretch with a camera move.
7. A hero number starts moving in the first second. Only the sourced end figure is claimed; the climb is animation.
8. Page flips and similar effects never cover a header or make the object jump; only the part that changes moves.
9. Check before the half-size film: `python3 -I 00-setup/nv3d-tools/rulecheck.py calm src/videos/<slug>/` must show no FAIL.
Worked example (the accepted first minute of video 1): `example-ai-bubble/calm-minute-one/`.

## The owner's standing rules for this skill (2026-12-11)
1. **No attachments, ever.**
   - The engine ships inside this skill as `engine.tar.gz`, installed by `install.sh`.
   - Reference photos and logos are fetched from Wikimedia Commons by `tools/fetch_refs.py`.
   - Backgrounds are generated on Kie.
   - Everything a chat needs is passed between chats as **one paste prompt with all text inline and links** (GitHub raw links for files).
   - Never ask him to attach a zip, a script or a photo. If something truly cannot be fetched, say what and why in one line, then draw it from a description and flag it.
2. **The master prompts are executed, never pasted.** `references/master-prompts.md` holds MASTER-PROMPT.md and his kickoff ("extraction") prompt word for word. Every step in them is a step here (see the MASTER PROMPTS table). He never pastes them.
3. **Split of work:**
   - **Web chat** does everything before the render (Stages 1-7) and after it (Stages 9-10 pick, package, schedule, registers).
   - **Claude Code** does ONLY Stage 8: the video, plus rendering the 3 thumbnail options, because the engine only runs there.
   - Every hand-over ends with a ready paste prompt. He never has to remember or write one.
4. **Stage gate:** exactly ONE stage per reply. Save its output, then STOP and wait for "next", a choice or changes. Never build before "start". Reply in his language, short and direct.
5. **lemo-opuscar plug-in:**
   - This is a **spine skill**: it owns the main picture.
   - Every video still gets a **Style pick block** naming at least one library style ("None" is never allowed).
   - Supporting styles are picked **per section** from the whole index, re-skinned to the channel palette.
   - Never the spine alone, and never the same combination in two films in a row.
6. **Voice:** ElevenLabs **eleven_v4**. Video 1 used "Christian - Warm Documentary Narrator", `KMLpM4tgKxYUlv81Ue0p`. Keep the channel's voice once set. Price first: credits on his Creator plan cost $0 extra. Kokoro only for silent tests.
7. **Public figures:** neutral caricature from 2+ reference photos. **Flag every skipped portrait** (no usable free photo → drawn from a description, said in the report).
8. **Series rules:** a series has a fixed name, title pattern and a recurring opener and closer. Each episode is still a new story with new shots and timings (YouTube repetitive-content rule).
9. **Length option:** offered at Stage 4 (2-20 min with render-time estimates). Default 8:00-8:30, so mid-rolls are possible later.
10. **Long renders:** render in Claude Code with `render_long.sh` (8 min took about 20 min). If a video is over about 15 min, or the session cannot finish it: NO renders on GitHub-hosted runners (owner 2026-12-26, GitHub terms). After his yes on the half-size film, the full-size final goes to Modal first (say the estimated cost and the credit left before it starts), then to a RunPod pod only after his yes on a price in dollars, closed as soon as the file is downloaded and checked. Set-up: `cloud-gpu-blender-render`.
11. **Money:** price every spend in dollars before doing it.
    - Measured prices: Kie Nano Banana Pro 2K is 18 credits ($0.09) per image; Kie Suno V5 is 12 credits ($0.06) per call (2 versions); ElevenLabs is about 3,700 credits per 8 min on his plan ($0 extra).
    - A budget he approved in the web chat travels in the handoff prompt and counts as his yes in Claude Code, up to that cap.
12. **Channel safety first:**
    - Real people appear as neutral caricatures only. Facts are attributed ("Reuters reported", "the board said").
    - Allegations are never illustrated. Private people are never named or shown.
    - When an investigation is mentioned, say on screen that "an inquiry is not a finding of wrongdoing".
    - Opinions are framed as "bears argue / bulls point out".
    - Show "Not financial advice" and "Facts as of <date>".

## Channel
Read `channels/<slug>.md` first. Today the only profile is `channels/drawn-to-tech.md`: **Drawn to Tech** (@DrawnToTech-77, channel ID UCJFq2dvZpjIWVhXs20pq20w), the former Hagat Betetkalem slot, named and branded on 2026-12-12 (logo = Max, banner and watermark approved; branding files live in the private repo `cryptoB77/automated-channels` under `channel-profiles/assets/drawn-to-tech/branding/`).
- Tagline: "The tech story behind the headline." (alternate: "Tech news, drawn.").
- The channel-system run for this channel (path A) is in the repo profile `channel-profiles/drawn-to-tech.md`; its relaunch plan (upload order, schedule, first 3 topics) is step 7 of that run.
- A new channel using this skill as its main look needs its own re-skin: palette, accents, opener, narrator. Two channels never share a signature look.

## Files
```
SKILL.md                     this file (read first)
install.sh                   unpacks engine.tar.gz to ./nvidia-3d-work/StickStory-Pack, copies tools, runs setup.sh -> SETUP OK
engine.tar.gz                the StickStory pack (Remotion engine + kit + tools + story skills + video 1 source and docs), 5.7 MB
tools/fetch_refs.py          Wikimedia Commons reference photos and logos, free licences only, writes photo_credits.txt
tools/rulecheck.py           the master prompt's mechanical rules: script / video / thumbs -> PASS/WARN/FAIL (free)
tools/kie_suno.sh            one instrumental Suno V5 call via Kie ($0.06), downloads both versions, prints the charge
tools/music_bed.py           Suno cues -> one bed on the story's cuts (JSON plan; loops on matching bars)
tools/mix_music.sh           duck under the voice, master -14 LUFS / -1.6 dBTP, mux with the picture copied
tools/push_video_github.sh   MP4 + thumbnails + credits + voiceover -> videos/<slug>/ on a branch -> raw links
tools/handback.py            last Claude Code step: measures the MP4, writes HANDBACK.md = the web-chat paste prompt
references/master-prompts.md the owner's master prompt + kickoff prompt, verbatim (executed via the table below)
references/story-*.md        the pack's 6 skills: script (Stages 1-6), pipeline (Stage 8), style, toolkit, voice, thumbnails
quality-bar/                 the level to match: RAM example frame + 3 thumbs, video 1 frames at 12 timestamps + 3 thumbs
channels/_TEMPLATE.md, channels/drawn-to-tech.md
example-ai-bubble/           video 1 docs (8:04, 2026-12-11): script, research, upload pack, music plan
```
Inside the installed pack, video 1's source is the second quality bar: `00-setup/engine/src/videos/ai-bubble-nov-2026/`.
- Reuse `Kit.tsx`: Slam, Label, DateChip, QuoteCard, Headline, Stamp, Logo, Bubble, MoneyStack, Gpu, BillDoc, CardBg, Foot, BOARD.
- Also reuse `Locs.tsx` (boardroom, stage, data hall, Capitol, home office) and `Charts.tsx`.
- Copy them into the new video's folder and restyle them per film, never as a timeline with swapped words.

## WEB CHAT, BEFORE (Stages 1-7)
1. **First reply of a new video:** the kickoff prompt's step 5 runs here, minus the install, which is Claude Code's job:
   - check the ledger (`example-ai-bubble/` plus the ledger lines in the channel profile);
   - run one web search;
   - then **Stage 1** in the MASTER-PROMPT format: 8-10 trending categories, ending with "👉 Reply with a category number and I will give you 10 topics."
2. **Stages 2-5:** follow `references/master-prompts.md` and `references/story-script.md` exactly, plus his standing preferences:
   - vidIQ outliers and keyword research first;
   - rate every idea 1-10 with its biggest swipe or click-away risk and a concrete fix;
   - a main title plus 2-3 fallbacks, with the main keyword early;
   - for the script: a visual for every line in `script.md`, and `script_spoken.txt` with numbers written as words;
   - run `rulecheck.py script` (word count ±5 %, hook, no digits, sentence length) where code can run.
3. **Stage 6, material list (changed: he supplies nothing):** list
   - the real people (2 photos each, fetched by Claude Code);
   - the logos (Wikimedia, or text labels);
   - optional Kie backgrounds (prompts plus price);
   - music yes/no (4 Suno cues ≈ $0.24, cap $0.50);
   - the ElevenLabs credits.
   He approves a total budget. **Stage 7 = that approval**, not a zip.
4. **The lemo Style pick plan** (spine = this skill):
   - Propose per-section supporting styles from the lemo index, re-skinned to the channel palette: e.g. `shotcraft` count-ups for the hero numbers, `choreography-gallery` slam titles for act cards, `finance-documentary-studio` source clippings for quotes, `animated-svg` for a mechanism diagram.
   - Never the same combination as the last film (see the profile's film log).
   - He votes. The pick goes in the handoff.
5. **HANDOFF TO CLAUDE CODE (end of Stage 7, every video; he never asks for it):**
   1. Say: **"Next: make this video in Claude Code. Write "start" there."**
   2. Give ONE paste prompt as a single code block, filled in with no blanks. Everything goes inline: never "see the attached file".

```
Use the nvidia-3d-animation skill, CLAUDE CODE part (Stage 8 only). Nothing is attached: all inputs are below. I am writing "start" now.
Channel: <profile slug, e.g. drawn-to-tech>. Slug: <slug>. Working title: "<title>". Target length: <m:ss>. Research date: <date>.
Voice: ElevenLabs eleven_v4, <voice name + id>. Music: <yes: 4 Suno cues | no>.
APPROVED BUDGET (counts as my yes up to these caps): Kie images <n> x $0.09, Suno <n> x $0.06, ElevenLabs about <credits>; total cap $<x>.
STYLE PICK (lemo, per section): <role -> style (slug), ...>.
1. Run Step 0 (install.sh -> SETUP OK; look at quality-bar/). Re-check the news since the research date; change only lines whose facts changed and tell me which.
2. Fetch references with fetch_refs.py: <person -> search words, ...>; logos: <brand -> search words | text label, ...>. Generate backgrounds on Kie: <file: prompt, ...>.
3. Build Stage 8 exactly as the skill says (voice, timing, scenes, QA stills, SFX, music, render, rulecheck video, 3 thumbnails, push to GitHub, handback.py).
Your job is ONLY the video and the 3 thumbnail renders: no title, description, tags or schedule. End with the web-chat paste prompt from HANDBACK.md.
=== SCRIPT (script.md: line number | spoken line | visual) ===
<the whole script.md, every line with its visual note>
=== SPOKEN TEXT (script_spoken.txt, read exactly) ===
<the whole read-aloud text>
=== CLAIMS AND SOURCES (every number/claim on screen -> source URL) ===
<table>
=== CAST AND SAFETY NOTES ===
<people as neutral caricatures, poses allowed, what is never shown>
```
   3. Tell him what comes back: GitHub links for the MP4, the 3 thumbnails, the voiceover and credits, plus a paste prompt for a NEW web chat.

## CLAUDE CODE: Step 0 + Stage 8 only
**Step 0 (automatic, every session; never ask him to request it):**
1. `bash <skill dir>/install.sh` (about 1-4 min). Fix any failure yourself and re-run until `INSTALL OK` / `SETUP OK`. The pack is now at `./nvidia-3d-work/StickStory-Pack`, with the tools in `00-setup/nv3d-tools/`.
2. Look at `99-exports/selftest.jpg` and at `quality-bar/` (the level to match), then read `ENV-REPORT.md`.
3. Network: commons.wikimedia.org, upload.wikimedia.org, tempfile.aiquickdraw.com and api.kie.ai (Kie key = network secret: send `Authorization: Bearer proxy-injected`) are allowed in his environment. If one is refused, use `get_environment` / `update_environment` with the exact host; never use a workaround host.
4. Write the handoff's inline blocks to `02-videos/<slug>/` as `script.md`, `script_spoken.txt`, `research.md` (claims table), `cast.md` and `STATUS.md` (Stage 8). Then run `python3 -I 00-setup/nv3d-tools/rulecheck.py script 02-videos/<slug>/script_spoken.txt <minutes>`.

**Stage 8:** follow `references/story-pipeline.md` (in the pack: `.claude/skills/story-pipeline/SKILL.md`), plus:
1. **News re-check** since the research date. Change only the lines whose facts changed, and say which.
2. **References:** `python3 -I 00-setup/nv3d-tools/fetch_refs.py 02-videos/<slug>/in "<name>" p_<name> 2` per person and `... "<brand> logo" logo_<brand> 1 --logo` per brand.
   - LOOK at every file: a hit can be the wrong person.
   - Remove baked-in fake transparency checkerboards from logos and make white `_ondark` versions.
   - If nothing usable comes back: draw from a description and FLAG it in the report.
3. **Backgrounds (if budgeted):** Kie `nano-banana-pro` at 2K, 16:9, no people, no text, no logos. Check the balance before and after (`GET https://api.kie.ai/api/v1/chat/credit`) and report the actual charge.
4. **Voice:** ElevenLabs `creative_generate_speech`, model **eleven_v4**, one take. Fix single lines only if needed. Then trim and align with word timing (story-voice): `timing.json`, T.ts `ls/le/wt/cut`, DUR = voice + 1.0 s.
5. **Scenes:** one scene per line group inside `<CalmFilm>` (see CALM CAMERA), with something in the picture changing at least every 5 s, and every action starting on its word frame.
   - Reuse video 1's Kit, Locs and Charts.
   - The lemo Style pick inserts go in the sections named in the handoff, re-skinned. Build them with their own skill: `shotcraft`, `choreography-gallery`, `animated-svg`, etc.
   - Log the Style pick block: role, style (slug), why, score/10, biggest risk + fix, needs, cost, made by.
6. **QA stills before any full render:** `node stills.mjs <Comp> <dir> 0.5 <secs...>` every ~4 s and at every scene start. LOOK at the contact sheets.
   - Fix: overlaps, empty or dead frames, rings not enclosing their object, clipped text, unverified claims, skin tones.
   - `npx tsc --noEmit -p .` must pass, and `rulecheck.py calm src/videos/<slug>/` must show no FAIL.
7. **SFX:** `cues.json`, then `finalize_mix.sh`, giving the voice+SFX mix (built at -16 LUFS: the music mix masters it to -14).
8. **Music (if budgeted):**
   1. Design 4 cues on the acts (format: `example-ai-bubble/music-plan.md`) and make each with `kie_suno.sh` (12 credits / $0.06).
   2. Measure every version with the `listen` skill (`analyze`, `hits --band low`).
   3. `music_bed.py plan.json`, then `mix_music.sh` (ducked, -14 LUFS, -1.6 dBTP).
   4. Follow the `music-beat-sync` rules: the voice is the clock. Put the act-title booms on measured hits and report the measured sync honestly.
   5. Keep the no-music version too.
9. **Render** (from `00-setup/engine`): `bash ../tools/render_long.sh <Comp> ../../99-exports/<slug>.mp4 public/<slug>/mix.wav 60`, then with music `mix_music.sh` muxes the final file (chunked and resumable: delete one `part_NNN.mp4` to redo that minute).
10. **Full-file QA:**
    - `python3 -I 00-setup/nv3d-tools/rulecheck.py video 99-exports/<slug>.mp4 00-setup/engine/public/<slug>/vo.wav` must show no FAIL.
    - Contact sheet every 6 s of the final file, LOOKED at.
    - Write `99-exports/<slug>-credits.txt` (sources, voice, AI images with task IDs, photo credits, logos as trademarks, an "illustrative" note for shaped charts, music task IDs) and `02-videos/<slug>/chapters.json`.
11. **3 thumbnails** (`story-thumbnails`; example `Thumbs.tsx`): number / conflict / question.
    - Render at 1920x1080, save as 1280x720 JPG and check at 160 px.
    - Write `02-videos/<slug>/thumbs.md` (text + idea of each).
    - Run `rulecheck.py thumbs`.
12. **Delivery and handback:**
    1. `add_repo cryptoB77/Nvidia-3D-Animation` with push access, then a shallow clone.
    2. Write the session's commit attribution lines to a file, then `TRAILER_FILE=<that file> bash 00-setup/nv3d-tools/push_video_github.sh <clone> cryptoB77/nvidia-3d-animation video-exports <slug> 99-exports/<slug>.mp4 99-exports/<slug>-thumb{1,2,3}.jpg 99-exports/<slug>-credits.txt 99-exports/<slug>-voiceover-trimmed.mp3`
    3. Tell him: **the repo is public**, so the files are public until he deletes the branch or makes the repo private.
    4. Run `python3 -I 00-setup/nv3d-tools/handback.py --slug <slug> --title ".." --base "<BASE link>" --cost ".." --voice ".." --style ".." --channel ".."`.
    5. END the last message with: **"Next: open a NEW web chat and paste the prompt below (attach nothing)."**, then print the prompt in full.

**Final quality checklist** (copy the result into the report; it executes MASTER-PROMPT §6 plus lemo):
- [ ] length = voice + 1.0 s; 1920x1080, 30 fps, H.264 + AAC (`rulecheck video`)
- [ ] 10 random words: the action lands on the word
- [ ] calm camera: `rulecheck.py calm` PASS; no snap zoom or whip; labels stay put and readable; items animate on their words
- [ ] every ring encloses its object; no overlap (36 px gap); nothing clipped; at most 2 annotations at once
- [ ] contact sheet every 6 s of the final file LOOKED at; faces read at phone size; varied, normal skin tones in crowds and boards
- [ ] -14 LUFS (±1), peak ≤ -1.0 dBFS after AAC; no black stretch ≥ 0.4 s
- [ ] every on-screen number has a source in the credits; illustrative charts labelled; disclaimers on screen
- [ ] Style pick block names at least one library style (never "None"); the combination differs from the last film
- [ ] 3 thumbnails 1280x720, readable at 160 px, text top or bottom (`rulecheck thumbs`)
- [ ] skipped portraits flagged; costs in dollars measured from balances, not guessed

## CLAUDE CODE: trailer Shorts (9:16) of a long (added 2026-12-14)
Same Step 0. Build each Short as a NEW 1080x1920 composition from the long's source, never a crop. Worked example with every fix of
video 1's three Shorts: `example-ai-bubble/shorts-src/` (VKit.tsx, ShortA/B/C.tsx, plan.json): copy it to
`00-setup/engine/src/videos/<group>/` and register the compositions in Root.tsx.
1. **Voice:** one ElevenLabs eleven_v4 call per Short (hook + body + close + pointer). A later line fix is one new take of the last
   two sentences, led by the sentence before for context, cut at the quietest point (`voice_cut_check.py`), 15 ms crossfade, level
   matched; then forced alignment AND an independent transcript of the whole file.
2. **Fact-check rule (T10):** every on-screen question or teaser that restates a spoken claim is fact-checked WITH that spoken line,
   against the research dates. Video 1's Short A said "the first thing that sank the stock was one report about the SEC" and showed
   "WHAT STARTED IT?": both wrong, because the board inquiry began 8 Nov and the SEC reports came 17 and 20 Nov, after the 12 Nov
   resignation. Never write "it started with X" unless the long says so.
3. **Pointer to the long:** spoken pointer naming the long's real title, right after the closing question, in the same take, different
   wording per Short (`pointer_pick.py`, logged in `channel-profiles/pointer-log.json`). While the channel is not phone verified
   (`phone-verified.json`) never say "linked below" or "the related video"; never "link in bio". `EndCard` (VKit) shows the long's
   title from the first word of the pointer to the end (about 0.7 s tail, never under 2 s): plain text on ink, green
   "8-MINUTE EXPLAINER" label, Anton + Montserrat 800 title, cracked-bubble icon, soft push-in, no button shapes or arrows.
4. **Layout:** text and key subjects inside y 154-1536 of 1920, nothing below 1575, right edge inside x 940 below mid-screen; no empty
   band below 62 % on a content scene. Labels and chips leave before a new layer slides over them.
5. **CountUp labels never wrap** (`whiteSpace: "nowrap"` in VKit): a wrapped "PLANNED / DAY" read as a glitch.
6. **One page at a time:** never stack a semi-transparent flying page over the next one (Short C's calendar read as a glitch); use a
   hard cut with a small punch, and keep moving props from crossing a label.
7. **Small notes:** sources lines yes; "Not financial advice" goes in the description, not on screen in a Short (owner 2026-12-14);
   "An inquiry is not a finding of wrongdoing" stays on screen wherever the SEC is mentioned.
8. **Checks:** `rulecheck.py short <mp4> <vo.wav> <srt>` (1080x1920, 25-47 s, audio = picture, -14 LUFS, peak, black, SRT spelling),
   final_file_check --shape short, join scan, voice_cut_check, frame sheets of seconds 0-2, a full 2 fps watch, ONE reviewer.
9. **Delivery:** `TRAILER_FILE=<attribution lines> DEST=videos/shorts[/vN] bash push_video_github.sh ...` (never overwrite an earlier
   round: a new round gets a new folder), then `handback.py --shorts --item "A|mp4|srt|vo.wav" ...`.

## RETURN TO A WEB CHAT (after the render)
Run the handback prompt's steps in order, one per reply:
1. **QC:** he watches the video from its link and sends notes by mm:ss. Re-render fixes go back to Claude Code as a numbered fix list plus a short paste prompt ("Use the nvidia-3d-animation skill, CLAUDE CODE part. Fix list for <slug>: ...; re-render only the affected chunks").
2. **Stage 9 thumbnails:** open the 3 links and pick one. Rate all 3 (1-10, biggest click-away risk + fix). The title must not repeat the thumbnail text. Recommend YouTube Test & Compare for all 3.
3. **Stage 10 revisions.**
4. **Upload pack:** the format is in `example-ai-bubble/upload-pack.md`. Include SEO file name, title + 3 fallbacks, the description as one copy block (chapters, sources, disclaimers), tags, hashtags, pinned comment, end screen (no "watch next" slots while the channel has no other videos), category.
5. **Schedule:** day + Cairo time.
6. **Registers:**
   - add the video to the profile's film log (topic, style combination) so it is never repeated;
   - update the lemo register when the look changed;
   - send any changed skill files.

## MASTER PROMPTS: EXECUTED in every video
**Order of authority:**
1. the owner's later rules (this file's standing rules, his preferences, the lemo-opuscar spine rules);
2. the channel profile and the engine as built and tested;
3. the master prompts.

Where they differ, ours win, and the master prompt's text is never "fixed back".

| Master prompt part | Executed as | Text NOT used (ours wins) |
|---|---|---|
| Kickoff steps 1-2 (unzip, read, setup until SETUP OK) | Claude Code Step 0: `install.sh` from the bundled engine | "Attached is my zip": nothing is attached |
| Kickoff step 3 (selftest.jpg, ExampleRam f150, ExThumb2, ENV-REPORT, web search, Kokoro) | Step 0 items 2-3; the RAM example is `quality-bar/ram_*.jpg` (its 25 MB of media is not bundled, so ExampleRam is not rendered) | rendering ExampleRam; Kokoro as the voice |
| Kickoff steps 4-5 (STATUS.md, "✅ Fully ready" + Stage 1 categories) | Web chat, first reply of a new video | install report in the web chat (the engine runs in Claude Code) |
| §0 Startup | Step 0 | "run setup.sh at the start of every new chat" applies to Claude Code only |
| §1 Stage gate, Stages 1-5 | Web chat, one stage per reply | none |
| Stage 6 material list, Stage 7 collect | Material plan + budget approval; Claude Code fetches and generates everything | "the viewer sends one zip" |
| Stage 8 video | Claude Code, from the handoff prompt (= his "start") | Kokoro voice (ElevenLabs eleven_v4) |
| Stage 9 thumbnails | Rendered in Claude Code; picked and rated in the web chat | none |
| Stage 10 revisions | Web chat; re-render fixes as a fix list for Claude Code | none |
| §2 hard rules | Stage 8 steps 5-10 + checklist | **"No music (the viewer adds it)" and "-16 LUFS"**: owner added Suno music 2026-12-11 and the lemo standard is -14 LUFS / -1 dBTP |
| §3 style bible, §4 technique, §5 files | `references/story-style.md`, `story-toolkit.md`, the pack | none |
| §6 QA checklist | Final quality checklist above + `rulecheck.py` | -16 LUFS / -1.5 dBTP (ours: -14 / ≤ -1.0 after AAC) |
| §7 troubleshooting | as written | "Kokoro missing → ask the viewer for a voiceover" (ElevenLabs is the voice) |

## Lessons (video 1, ai-bubble-nov-2026; fix the whole class of problem)
- **Caricature race risk:** board members drawn as near-black faces with big white eyes read as a racist caricature. Crowds and boards always get varied, normal skin tones (`BOARD(i)` in Kit.tsx).
- **Accuracy and defamation:** three on-screen claims could not be verified and were cut. Every number on screen needs a source in the research file. Shaped chart paths get an "illustrative" footnote, and on-screen dates get their weekday checked.
- **Empty frames:** a card that appears on a late word leaves a dark empty card. Draw cards dim from the scene start and light them up on their words. Emojis do not render in the engine, so draw SVG icons.
- **End screen:** no "watch next" slots while the channel has no other videos. Use a centred end card instead (subscribe, comment question, disclaimer). Keep the tail so the video stays over 8:00.
- **File delivery:** the app's file card for a 91 MB MP4 was slow and cut out, so use `push_video_github.sh`. Releases are blocked for this session type, the limit is 100 MB per file, and a public repo makes the file public.
- **Music:** Suno V5 instrumentals came back at 58-96 s, so long acts need bar-aligned loops (matched at 0.96-0.99). Anchor each cue on a real low-band hit. Only 4 of 41 picture impacts sat within 50 ms of a music hit (chance level): report it and never move the picture.
- **Loudness:** AAC raises the peak about 0.4 dB, so master to -1.6 dBTP to land at about -1.2 dBFS.
- **Kie balance:** it dropped 1,644 credits between sessions from use elsewhere, so check it before spending.
- **No Style pick logged on video 1** (it was made before this skill was plugged into lemo). From video 2 the block is mandatory, and video 1's combination counts as "spine only" for the never-repeat rule.
- **Wikimedia:** it rate-limits bursts (HTTP 429); `fetch_refs.py` waits 1-5 min and retries, writing nothing until a download succeeds. Fetch people first and logos after, and never loop it. Logos come as the original SVG/PNG from upload.wikimedia.org: SVG thumbnails live on thumb.wikimedia.org, which is not allowed, and the engine draws SVG directly. Hits are ranked by title match, but a search can still return a sub-brand ("AMD logo" first gave the Radeon RX 9000 logo), so LOOK before use.
- **Stage 8 took one long session:** 80 lines, 66 scenes, about 115 QA stills, 9 render chunks (8 min rendered in about 20 min here). Budget the session for it.
- 2026-12-27: camera test on video 1's first minute. Rick-style snaps and fly-throughs were rejected as disorienting; fixed labels, still cards that react to words and an early-moving counter were accepted (CALM CAMERA). A camera move is not a fix for a quiet picture: the server hall at 0:41-0:47 still needs a second picture.
- 2026-12-11: packaged as Nvidia 3D Animation. The engine is bundled, there are no attachments, the master prompts are executed, and the skill is plugged into lemo-opuscar. It supersedes the earlier `stickstory-tech-news-studio` package; uninstall that one.
- 2026-12-14 (trailer Shorts, fix round 1): Shorts modes for `rulecheck.py` and `handback.py`; `push_video_github.sh` now needs
  TRAILER_FILE (attribution lines) and takes DEST (new folder per round, refuses to overwrite); fact-check rule for on-screen
  questions (T10); CountUp nowrap; one-page calendar; on-screen "Not financial advice" removed from Shorts; EndCard + spoken pointer.
