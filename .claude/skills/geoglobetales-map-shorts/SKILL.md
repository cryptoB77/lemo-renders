---
name: "geoglobetales-map-shorts"
description: "Use when the owner asks for a video in the GeoGlobeTales Map Shorts look or names the geoglobetales-map-shorts skill, or pastes a geoglobetales-map-shorts handoff or handback prompt (the look of GeoGlobeTales) (for ordinary work in a similar look prefer map-explainer-shorts). Web chat does the gates before and after; Claude Code makes only the video."
---

# GeoGlobeTales Map Shorts (geoglobetales-map-shorts)

**Look:** Real satellite imagery on a tilted globe with a continuous camera sweep, a self-drawing yellow route, hexagon photo frames, glowing green or red region fills with skull and danger icons, no characters.
**Format:** 9:16, Short, 1080x1920, 45-62 s. **Script:** 120-190 words at 2.6-3.2 words/s (unmeasured estimate, words per second were not measured on the references; the generated voice is the real clock).
**Reference channel:** GeoGlobeTales (youtube.com/@GeoGlobeTales). Study by measuring, never copy.
**Source:** Our own dissection of the channel's real videos (references/style-guide.md) from the Goretska AI video (https://youtu.be/LM-RnOFuB8Y, 2026-12-17). The guide is a set of measurements and a brief, not an engine. This skill adds our process around it.
**Overlap with skills we already own:** OVERLAPS map-explainer-shorts (Deep & Beyond), tilt-atlas-map (16:9) and remotion-terrain-flyover. This skill adds the GeoGlobeTales visual grammar for Shorts; use those skills' engines for the map drawing.

## How this skill works (same split as ricks-clips and nvidia-3d-animation)
1. **Web chat, before (W1-W8):** idea, script, reviewer, production sheet, claims, voice plan, asset list and budget, then ONE paste prompt for Claude Code, built and linted.
2. **Claude Code, video only (C1-C13):** voice, assets, tests, render, checks, independent reviewer, then `HANDBACK.md`.
   **Cloud-first (2026-12-20):** run this part in a Claude Code cloud session on the public repo `cryptoB77/lemo-renders` (Opus 5.5; Fable 5.2 only for the set or still, animation and independent reviews); the Mac is the fallback. Follow the skill `cloud-code-handoff`: cloud preflight first, `NODE_USE_ENV_PROXY=1` before Node downloads, state pushed after every gate, an automatic HANDOFF block after every step. **Inputs travel through the repo, never as attachments (owner 2026-12-26).** Before giving the hand-off prompt, the web chat pushes the script, voice audio, images and music of this video to `runs/<slug>/inputs/` on `main` of the public repo `cryptoB77/lemo-renders`, with `SHA256SUMS` (`rm -f SHA256SUMS; sha256sum * > SHA256SUMS`, run inside that folder), and names the folder on the prompt's INPUTS line. Claude Code runs `git pull`, then `sha256sum -c SHA256SUMS` inside it, and stops if anything is missing. Never ask the owner to attach or drag a file into the Claude Code chat. Keys, the refs/ study stills and other people's files never go to the public repo. A file whose licence forbids redistribution (for example Mixamo) is dragged into the WEB chat, which pushes it to the PRIVATE repo `cryptoB77/automated-channels` under `runs/<slug>/inputs/`; Claude Code adds that repo and fetches only that folder (sparse, blobless clone: the repo is about 7 GB). Not yet tried by us. The repo copy has no `refs/` folder (third-party frames): the handoff inlines what the build needs. Where refs/ is absent, gates C4S and C5 compare with the written look in references/style-guide.md, the evidence says so, and the side-by-side with the stills happens at A1.
3. **Web chat, after (A1-A7):** QC, cover, package, schedule, upload (only on the owner's go), registers, upgrade review.
One stage per reply. After each stage show the lockstep table (done / waiting, evidence). Never skip ahead: `python3 -I tools/lockstep.py check RUN GATE` refuses.

## Owner rules (all channels; they beat the guide)
1. **Nothing attached.** The hand-off prompt has the script, production sheet, claims and style pick inline. Files reach Claude Code through `runs/<slug>/inputs/` in the repo, never as attachments.
2. **Research yourself**, list sources in the description; never copy another channel's story, characters, frames, voice, sound or title. The guide's study notes mention specific third-party videos: study by measuring, never reproduce. No named third-party channel in our titles.
3. **Script gate first:** finish the script reviewer (W3R) before any style pick, visual plan or spend. Always wait for each independent reviewer's report before the next stage.
4. **Style pick per section** through lemo-opuscar (real clips; load the Style and Spine Browser artifact 76a8de10-bdb8-4a0d-9dc2-39f8a0a96cd0; best style per section wins; the spine wins ties). Update the Channel looks register when a look is set.
5. **Voice:** ElevenLabs `eleven_v4` only. Every generated audio is downloaded and sent to the owner as audio at once.
6. **Sound:** about -14 LUFS, true peak -1 dBTP. Beat sync on the music's real hits (music-beat-sync, listen). Music as several short cues (music-cue-design), never one long bed. Descriptions say the music is original, made with Suno, when used. Never write "AI voice" in a description.
7. **Vertical Shorts:** 1080x1920 only; text and key subjects inside 8-80 % of the height; backgrounds may bleed. **Longs:** final master 3840x2160 (tests half size); thumbnail text 3 words or fewer; packaging before narration.
8. **Series from the start** (no one-off videos). Shorts of a long are trailers, with the question title (broad-specific-titles).
9. **Price every spend in dollars first** and wait for the yes. This style's route is free (code plus ffmpeg). Any optional paid step is priced first and waits for the owner's yes.
10. **Never publish or upload** without the owner's go. Upload only through YouTube Studio in Claude in Chrome (a new tab, video muted), after the package is complete.
11. **Whole video watched** before anything is sent; no file goes to the owner before the independent reviewer has finished (unless he asks).
12. **Handover discipline:** long chats get a handoff; files used more than once are pushed to the repo the same turn (never to a public repo, except cryptoB77/lemo-renders for code renders, which holds no keys; the owner accepts this video's script, voice and images being public there, 2026-12-26).
13. Timestamps above 60 s are written as minutes:seconds.

## Build route
**Route: public-domain satellite imagery (NASA Blue Marble / Visible Earth, about 500 m per pixel: global sweeps only; city-scale close-ups need a licence-checked higher-resolution source) on a tilted plane or globe in three.js or MapLibre, route lines, glow fills and icons drawn in code, free.** TESTED 2026-12-19: a flat vector map scored 4/10; with the NASA Blue Marble texture (4096x2048, fetched from the three-globe GitHub repo, free) plus a polygon glow fill it again scored 4/10 against the Spain clip but now reads as satellite imagery (`references/test-findings.md`). Mask glow fills with the country polygon, keep the route head at 30 to 45 percent of the height and the caption near 72 percent. Photos: public-domain or CC0 only, each licence recorded in ASSETS.md. Use the engines in map-explainer-shorts, tilt-atlas-map and remotion-terrain-flyover for the map drawing. Camera moves continuously (0-7 detected cuts at 0.25, up to 20 at 0.10, hard inserts exist): travel and overlays do the editing. Record licences for borders, flags and photos; sources and neutral wording for disputed borders and armed-group claims; this is one look inside the existing map system, not a new channel format. See `references/style-guide.md`.
This style does not normally need 3D humanoids, but if one appears, Mixamo is the free option (see `references/mixamo-and-assets.md`).

## The gates (lockstep/geoglobetales-map-shorts.steps.json)
| Gate | Where | What |
|---|---|---|
| W1 | web | Channel slot, ideal viewer, one-line promise; topic passes the owner's 4-point topic test and the originality/monetization check (originality-opinion-procedure, topic-selection-rules). New series from the start: name, part number, next part. |
| W2 | web | Style confirmed: read references/style-guide.md and look at refs/; write what is measured from the guide and what is NOT copied. |
| W3 | web | Script written (hook, open loops, payoff; a keyword CTA only if the format has one: loops have none); channel name at the end only; sources for every claim. |
| W3R | web | Independent script reviewer report read and every finding fixed or owner-approved (script gate before ANY visual plan). The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| W4 | web | Style pick per section first (lemo-opuscar, real clips, owner votes), then the production sheet: shots with time, subject action, camera, on-screen words, audio; text and key subjects inside 8-80 % of the height for vertical; model sheet and palette. |
| W5 | web | Claims and sources list (fact-checked, weak sources fixed BEFORE the package); copyright and monetization-safety check (music licence, no third-party characters/songs, repetitive-content rule). ALSO: licence recorded for every border set, flag and photo; neutral wording and sources for disputed borders and armed-group claims. |
| W6 | web | Voice (ElevenLabs eleven_v4) and music-cue plan (as many short cues as the story needs, beat sync on the music's real hits); written, nothing generated yet. |
| W7 | web | ASSET LIST with source and licence (Mixamo, Poly Haven, kie.ai, own) and APPROVED BUDGET in dollars with caps; the owner's yes in his own words. Prices come from references/test-findings.md (measured on the owner's account, never from third-party pages). Quote each spend in dollars as an estimate range; check the balance before and after each paid call and report the real cost. (owner's own words) |
| W8 | web | Hand-off prompt built with everything inline and linted (tools/handoff.py lint = PASS); owner says go. (owner's own words) |
| C1 | code | Environment check passed (tools/setup_env.sh prints ENV OK), disk checked before any large render (df). |
| C2 | code | Hand-off read in full; script measured (rulecheck script); lockstep run initialised. |
| C3 | code | Voice generated (eleven_v4), downloaded and sent to the owner as audio; real duration measured; script/shot sheet re-timed to the voice. |
| C4 | code | Assets collected: licences recorded in ASSETS.md; Mixamo files are the owner's downloads (never fetched by an agent); paid calls only after priced and approved. |
| C4S | code | LOCK: look at the character and set stills (or the first-frame render) on a contact sheet next to the reference still BEFORE any video call. Evidence = the saved sheet file (stills-sheet.jpg). Known faults from references/test-findings.md (stray text, primitive people, cropped heads) fixed or redrawn first. |
| C5 | code | First-frame test rendered at half size and looked at. BLOCK: put the first-frame test next to the reference still. If people are primitive shapes without faces, or a fault listed in references/test-findings.md shows, STOP: no more paid calls and no full render until the owner has seen the frame and said go in his own words. Paid routes: look at the stills BEFORE any video spend. |
| C5G | code | LOCK, owner gate: the owner has SEEN the first-frame test and the real cost so far and says go. Evidence = his words in quotes. No further paid call and no full render before this. (owner's own words) |
| C6 | code | Hardest-action test rendered at half size and looked at (the guide's most difficult shot). BLOCK: the hardest-action test must change shot at least every 1.5 s, every character exit and entrance must be visible, no text may be garbled, and the last frame must match the first frame's room. Any fault from references/test-findings.md that reappears stops the run until fixed. |
| C7 | code | Last-frame test rendered at half size and looked at; loop or end card checked if the format needs one. |
| C8 | code | Full render done in resumable pieces (tracked or foreground, never a detached background job). |
| C8S | code | LOCK: spend log written (SPEND.md: each paid call, balance before and after, real dollars) and compared with the approved budget from W7. Evidence = the SPEND.md file. Over budget = stop and ask. |
| C9 | code | tools/rulecheck.py video = no FAIL (size, loudness -14 LUFS / -1 dBTP, near-white, frozen stretches, alike-frame). |
| C10 | code | Sound: music cues on the beat (hook cut, counters, text pops), voice-over-music balance, SFX hit the contact frame. |
| C11 | code | Whole video watched end to end (frames every 3 s plus the last 12) and a contact sheet viewed; notes written with mm:ss timestamps. |
| C12 | code | Independent reviewer (separate agent that has not seen the build) finished and every finding fixed; report file saved. The reviewer scores every checklist item 0-10 against the reference with evidence, lists MUST-FIX defects apart from known limits, and says whether the clip is fit to show as a labelled rough test. The video file goes to the owner only after this report (owner rule), with an honest label. The report ends with the line VERDICT: PASS or VERDICT: FAIL. (reviewer report file) |
| C13 | code | HANDBACK.md written by tools/handoff.py back; video, .srt and cover candidates ready; nothing published. |
| A1 | web | QC in the new web chat: whole video watched, owner's notes by mm:ss fixed (video-qc-before-send). |
| A2 | web | Cover or thumbnail made (9:16 cover with crest top centre and text 8-80 %; long thumbnail with 3 words or fewer). |
| A3 | web | Package: main title + 2-3 fallbacks (broad-specific question title), whole description as one copy block, hashtags, tags, .srt, series, playlist, pinned comment, community post. |
| A4 | web | Schedule at the middle hour of vidIQ's recommended window (Cairo time); no Short on a long's day. |
| A5 | web | Upload through YouTube Studio in Claude in Chrome ONLY after the owner's go. (owner's own words) |
| A6 | web | Registers updated: Channel looks register, style used, assets and costs. |
| A7 | web | Upgrade review: what failed or surprised, fixed as a class in this skill (propose_skills card). |

Web chat after the render: `init RUN`, then `carry RUN C13 HANDBACK.md` (only with the real HANDBACK.md), then A1-A7. Run (with `export PATH="$HOME/.ricks-node/bin:$PATH"`): `python3 -I tools/lockstep.py init RUN`, then `check`, `mark RUN GATE --evidence FILE_OR_TEXT`, `preflight`, `table`. `waive` is only for the owner's own words in quotes. Evidence that looks like a file name must be a real, non-empty file.

## Hand-off prompt (gate W8): paste into Claude Code
Build it with everything inline, then `python3 -I tools/handoff.py lint prompt.txt`. It must contain these blocks:
```
Use the geoglobetales-map-shorts skill, CLAUDE CODE part. Your job is ONLY the video: never publish, upload or post anything.
Nothing is attached. Everything is below.
Slug: <slug>   Working title: "<title>"   Channel: <channel>   Series: <name, part N, next part>
Format: 9:16, Short, 1080x1920, 45-62 s
Voice: <ElevenLabs eleven_v4 voice, id, pace>
APPROVED BUDGET: <dollar caps per paid step; Claude Code stops at the cap and asks>
STYLE PICK: <lemo-opuscar pick per section, with the library style names>
INPUTS: runs/<slug>/inputs/   (pushed with SHA256SUMS; write none if there are no files)
ASSET LIST: <each asset: source, licence, who downloads it (Mixamo files = owner)>
OWNER GO: "<the owner's own words approving this build, in quotes>"
LOCKSTEP: first save this whole prompt as prompt.txt, then `python3 -I tools/lockstep.py init RUN` and `python3 -I tools/lockstep.py carry RUN W8 prompt.txt`, then gates C1-C13 in order; show the table after each; the independent reviewer at C12 is a separate agent.
=== SCRIPT
<the whole script, one sentence per line>
=== PRODUCTION SHEET
<shots with time, action, camera, words on screen, audio>
=== CLAIMS AND SOURCES
<claim, source URL, checked>
```
No `<placeholders>`, TODO, TBD or [link] may remain. At the end, Claude Code runs `python3 -I tools/handoff.py back ...` and gives the owner the `HANDBACK.md` paste prompt for a NEW web chat.

## Honest limits (read before promising anything)
- The library guide is a brief plus measurements from a few reference videos. It ships no engine, no assets and no selftest. Quality comes from our tests (C5-C7), not from the guide.
- Word counts and durations in `tools/style.json` are starting ranges. If the voice or the reference says otherwise, record the owner-approved change in the production sheet.
- Seedance, Veo and kie.ai results vary: keep takes, price retakes, never promise a result.
- Anything the guide says about Antigravity, Gemini or its own folders does not apply here.
- Copyright: original characters, original music, no third-party songs or mascots; film clips are flagged, not dropped (owner rule); real logos are fine.

## Files
- `references/style-guide.md`: the library guide, verbatim (for dissected styles: our own frame-by-frame dissection; `references/reas-prompt.md` is the video's reverse-engineering prompt). `refs/`: a sample of study stills (8 per style, resized; the guide may mention more: the full set is in the original zip; mascot-explainer has no stills).
- `references/test-findings.md` (dissected styles): what our 4 s tests showed, the measured kie.ai prices, the faults to prevent and the BLOCK rules. Read it at gate W7 and again at C5.
- `references/mixamo-and-assets.md`: Mixamo, Poly Haven and other free sources, with licence rules.
- `references/comparison.md`: how this style compares with the skills we already own (read before choosing between them).
- `lockstep/geoglobetales-map-shorts.steps.json`, `tools/lockstep.py`, `tools/handoff.py`, `tools/rulecheck.py`, `tools/setup_env.sh`, `tools/style.json`.
- `channels/_TEMPLATE.md`: copy to `channels/<channel>.md` at gate W1.
- `MANIFEST.json`: file list with sizes.

## Lessons log
Every mistake class found while using this skill is added here and fixed in the tools, per the upgrade review A7.

- 2026-12-26: a review of sister look skills found, and this skill now fixes: `carry` could mark later owner and reviewer gates done; a correctly filled hand-off prompt could fail the lint while long placeholders and an empty script passed; the style pick sat before the script gate; test renders were not set to half size; the subscribe warning was outdated.
- 2026-12-26 (second review): an empty script, sheet or claims block and a missing owner go could pass the lint; any file could carry or pass a gate; reviewer reports now need VERDICT: PASS; a wrong-size final only warned; ffmpeg was off PATH; the carry command in the prompt did not run as printed.
