---
name: "stickman-story-studio"
description: "Use AUTOMATICALLY whenever the owner asks for a new video, Short, long, story or idea in the 3D toon stickman look, for ANY channel that has a profile in channels/ or that he wants to try it on."
---

# Stickman Story Studio (3D toon engine): Shorts and longs, any channel

True stories acted by 3D toon stickmen in painted sets, with a twist ending. Every picture is drawn in code: no stock footage, no AI video, no paid video model.

**Where Claude Code runs (2026-12-20):** by default in a Claude Code cloud session on the public repo `cryptoB77/lemo-renders` (4 cores, 16 GB), Opus 5.5, Fable 5.2 only for the quality gates (cast sheet, wide still, animation, independent reviews); the Mac is the fallback. Follow the skill `cloud-code-handoff` (cloud preflight, `NODE_USE_ENV_PROXY=1` before Node downloads, state pushed after every gate, automatic HANDOFF block after every step). Longs and any render the cloud machine cannot finish still go to GitHub Actions shards as before. Voice, music and images come from the web chat, committed with their sha256.

## HALF SIZE BEFORE FINAL (owner 2026-12-26)
Every clip or film rendered before the final render is HALF the final width and HALF the final height: test clips,
motion tests, previews, animatics, fix-round re-renders, and one WHOLE half-size film. 1080x1920 -> 540x960;
1920x1080 -> 960x540; 3840x2160 -> 1920x1080. This holds on every route (workspace, Claude Code, GitHub, rented GPU).
Order: half-size clips -> half-size WHOLE film -> check and fix -> the owner says yes in his words -> full size.
Where an older line below shows a full-size test clip or goes straight to the full render, this section wins.
Not clips, so unchanged: single approval stills, thumbnails and covers, and the one timed full-size frame used to
quote a render. Proof with the gate: `ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 FILE`.
Keep half-size frames and chunks in their OWN folder, so a resumed full render can never pick them up.
Stickman: `node render.mjs out/half "0-N" --w 540 --h 960 --workers 2` (long: `--w 960 --h 540`). GitHub `render-stickman`: inputs width/height at half.
**The lock (in `render.mjs`):** above half size it refuses more than 5 frames in a row until the preview is approved.
After his yes: `node render.mjs approve <half preview.mp4> --quote "his words"` (long: add `--story ../chapters/chNN.js`, one
approval per chapter). It writes `web/half-approval.json`, pushed with `web/`. Any change in `web/` after that needs a new
preview. Time full-size speed with 5 frames at most (this replaces the 40-frame full-size test run). Never edit the
approval file or the lock by hand.

## Channel and format (every time, before Step 0)
1. **Which channel?**
   - Read `channels/<slug>.md`. It holds the look, voice, title pattern, music and any open tasks (e.g. Gesmak's pending rename: follow its Name section).
   - **No profile yet:** copy `channels/_TEMPLATE.md`, fill it in from channel-system / niche research, and get the owner's OK. A channel that uses this as its main look needs its own re-skin, because two channels may never share one signature look.
   - **Owner didn't say which channel:** ask once.
2. **Format and length (master prompt steps 1-2, asked once per video, skipped when the owner already said):** aspect 9:16 / 16:9 / 1:1 (1:1 only on request: the engine frames are tall or wide) and length 30 s / 1 min / 1:30 / 5 min / 7 min / 10 min / custom. Word counts: 20 s about 75 words, 30 s 110, 1 min 220, 1:30 330, 5 min 1100 (our Short is 130-150 words because the voice is sped up 1.25x; the channel profile's count wins). **Short or long?** Ask once if it isn't clear. Each channel's default format is in its profile. Then follow the Short or Long column below.

| | Short (tested) | Long (built for, first one judged by the owner) |
|---|---|---|
| Frame | 1080x1920, 30 fps | 1920x1080, 30 fps (`--w 1920 --h 1080`); 24 fps saves 20% render time |
| Length | 45-62 s, about 33 shots | 4-10 min, a cold open of up to 30 s, then chapters of 60-120 s |
| Story files | `web/story.js` | one module per chapter: `web/chapters/chNN.js`. Each covers its own global frame range, imports `"../engine/..."`, and is rendered with `--story ../chapters/chNN.js` (tested 2026-12-11: identical frames) |
| Script | 130-150 words; hook line in under 2 s | about 168 words a minute raw, about 192 tightened (measured 2026-12-19; estimate runtimes with these, label them estimates). Hook plus promise in the first 15 s, so 30-s retention holds. Every chapter ends on an open loop or a real cliffhanger into the next (owner 2026-12-18; never fake) |
| Voice | voiceprep at TEMPO 1.25 | `TEMPO=1.0 python3 voiceprep.py`: natural pace, because stretching a long voice sounds robotic |
| Camera | framed for tall: close-ups and singles | framed for wide: two-shots, wides and over-the-shoulders. Never reuse Short cameras, which crop heads at 16:9 |
| Render time | about 90-100 min in the web workspace (2 workers, about 3 s/frame); never on the owner's Mac | LONGS RENDER ON GITHUB ACTIONS BY DEFAULT (owner rule 2026-12-04 plus the Cadaver Synod measurement 2026-12-19: his Mac, 4 cores / 8 GB, ran 15.75 s/frame software GL and 16.83 s/frame Metal, about 66-71 h for 8:27, and 2+ workers crash). Workflow `render-stickman` in the PUBLIC repo cryptoB77/lemo-renders: 40 slices, 20 at a time, picture only, about 1 h estimated (to be measured), $0. See Step 7, LONG RENDER ROUTE |
| Lemo inserts | 1-2 roles | chapter cards plus 1 supporting style per chapter, never the same combination in two chapters in a row |
| Thumbnails / SEO | 3 frames, no text | 3 frames at 1280x720, plus a few words added in code. Chapters (timestamps) go in the description |
| Repurpose | — | each chapter's best 45-60 s becomes a Short: re-render those shots at 1080x1920 with re-framed cameras and a new hook line (untested) |

## Step 0: automatic, every time (never skip, never ask the owner to request it)
1. Before anything else, run `python3 <skill dir>/selftest.py quick` (about 1 min). It checks the tools, all skill files (against MANIFEST.json) and a 2-frame WebGL render.
2. If `~/stickman-selftest/state.json` has no full result for this place yet, run `python3 <skill dir>/selftest.py full` once (12-15 min). It uses a throwaway sample script, never a video. If this chat cuts the command off, run the same command again: it measures the cut-off and tests resume.
3. In the owner's next message, run `python3 <skill dir>/selftest.py persist`, which confirms files survive between messages. Then run `python3 <skill dir>/selftest.py afterreply start`, end the reply, and schedule a check about 12 min later (`afterreply check`): it tells whether a detached render keeps running after a reply ends. Never assume it does.
4. Show the verdict table. **VERDICT: CLAUDE CODE** means stop rendering here. Steps 1-3 (story, script, shot plan) can still be done in this chat. Then give the owner the one-line Claude Code request to paste, with the script attached. Any other verdict: carry on here, using chunked renders if the table says so. Either way, when Step 3 is done, give the HANDOFF TO CLAUDE CODE section below (paste prompt + files to attach) for every new video. Whatever the verdict, never leave a real render running as a background job at the end of a reply: it is stopped.
5. Report the measured s/frame and any cut-off minutes in the Lessons section the first time a new place is tested.

**Where to run:** a web chat with code execution or Claude Code, whichever passes the self-test. Steps 1-3 and 10 (story, script, shot plan, SEO) need no code at all.

**Preflight (1 min, before step 4):** copy `template/` to a work folder, put `example/story.js` in `web/`, then run `node render.mjs out/test "0,900" --workers 1`.
- It must print `2/2 frames` and write 2 JPGs. Look at one: you should see a stickman in a lit set, not a black frame.
- Note the seconds per frame. Frames needed = seconds × 30 (a 61 s Short is 1,836; a 6-min long is 10,800).
- If Chromium or Playwright is missing, or WebGL fails (black frame or an ERR line), stop. Tell the owner to run the skill in Claude Code instead.

**Long renders in a web chat:** commands there may be cut off after a few minutes. Render in chunks, each as its own command, e.g. `RESUME=1 node render.mjs out/frames "0-199" --workers 2`, then `"200-399"`, and so on to the end. `RESUME=1` skips frames already on disk, so a cut-off chunk is simply re-run. After the last chunk, check that `ls out/frames | wc -l` equals TOTAL before going on.

**Use with:** channel-system (channel slot), originality-opinion-procedure (before the script), shorts-retention (hook and loop), **lemo-opuscar (style pick, step 7b; this skill is a spine skill listed in its index)**, video-qc-before-send (before sending), youtube-video-package (upload pack).

**Owner's standing rules (spine skill, lemo-opuscar 2026-12-04):**
- Voice: ElevenLabs on **eleven_v4** with the channel's set voice, read from `channels/<slug>.md` (Oddly True Stories / Gesmak: Christian - Warm Documentary Narrator, voice_id KMLpM4tgKxYUlv81Ue0p, set by the owner 2026-12-19). Every generation records voice_id, name, model and settings in the channel profile and in the video's `work/voice.json`, because a voice that was only named "Christian" took a full search to trace (there are 14 English voices with that name).
- Real people appear as drawn stickmen only, never photos. If a real portrait would help (e.g. Beaumont's painting) and was skipped, **flag it** in the report.
- Length: Shorts of 45-62 s are tested. Longs are chaptered (see the table above). The owner judges the first long before any second one.
- Series: if the channel runs a series name ("Medicine's Weirdest Deals, Part n"), it goes in the title and the end line. A series part's twist still pays off its own story; its very last line then opens a real cliffhanger that names the next part, paid off in that part's first minute (owner 2026-12-18; never fake). Never reuse another film's shot timeline.
- Every video ships a timed `.srt`, which `finish.py` writes. On-screen text and key subjects fill 8-80% of the height (80% RULE, owner 2026-12-11: bottom 20% clear of text and subjects, backgrounds may bleed, right edges inside x 940 of 1080 below mid-screen, no empty lower half).
- Channel looks register: each channel using this skill has a row in the lemo-opuscar register and a profile in `channels/`. Add or update both in the same turn as any look decision.

**Cost per video:** the voice from ElevenLabs, roughly $0.10-0.30 a Short or $1-3 a long on pay-as-you-go. Rendering, music and SFX cost $0.

## Files

```
template/                 copy to ~/shorts/<slug>/ for every new video
  web/index.html          import map: three r169, postprocessing 6.36.4 (both vendored in web/lib)
  web/engine/*.js         the toon engine: never edit per video (world, toon characters, ink outline, lens blur, grade, lights)
  render.mjs              node render.mjs out/frames "0-1835" --workers 2   (RESUME=1 skips frames on disk)
  voiceprep.py            voice/takeA.mp3 -> voice.wav (pauses cut to 0.1 s, then 1.25x tempo) + work/timemap.json
  mapwords.py             ElevenLabs word timestamps (work/words_src.json) -> work/words.json + work/phrases.json in frames
  timing.py               fallback when there are no timestamps: faster-whisper word timings
  sheet.py                python3 sheet.py <frames dir> <out.jpg> [cols]   labelled contact sheet
  audio.py                numpy music + SFX -> work/music.wav, work/sfx.wav (edit the 4 settings + CUE LIST)
  insert.py               python3 insert.py <style-insert.mp4> <first_frame> [--frames N] [--fit cover|contain]
                          drops a Lemo-Opuscar style insert into the film (replaces those frames; originals kept)
  finish.py               mix, master to -14 LUFS, encode, .srt captions, QA, thumbnail frames
  handback.py             python3 handback.py --video out/<slug>.mp4 --channel .. --story .. --cost .. --style ..: last step in Claude Code; bundles the files for packaging + writes the web-chat paste prompt
  rulecheck.py            python3 rulecheck.py all <script.txt> <PLAN.md> <web/story.js> [seconds]: the master-prompt rules as a free PASS/WARN/FAIL check
  tools/                  the Cadaver Synod generator (mkstory, staging, anchors, cards, assemble, mksheets) and its free gates (camcheck, visibility_check, plan_people_check, stage_audit, figure_check, cast_density, slate_check, text_edge_check, cross_check, card_clear, measure_hits): see the 2026-12-24 lessons
  castsheet.py            python3 castsheet.py <frames dir> <out.jpg> <cast.json>: labelled cast sheet (7 views per character)
  web/castsheet.js        cast sheet story module: reads web/cast.json, draws every character with THIS engine (never restyle)
references/kaz-master-prompts.md   the owner's two master prompts (PDF text, unchanged). EXECUTED through the MASTER PROMPTS section, minus the look rules
channels/                 one profile per channel (gesmak.md) + _TEMPLATE.md for a new channel
selftest.py               Step 0 environment test (quick / full / persist); selftest_ref/ = reference frames
example/                  the finished stomach-window video: story.js, PLAN.md, script.txt, SEO.md,
                          inserts/StomachSlam.tsx (shotcraft 200+ slam), audio-cues-stomach.py (its full cue list)
```

story.js goes in `web/story.js` (Short) or `web/chapters/chNN.js` (long; change its imports to `../engine/`). Copy `example/story.js` and rewrite it. Never start from an empty file. Take colours, outfits and board style from the channel profile.

## TOPIC PROMPT (run first in Step 1 of every video, every channel that uses this skill)
This is the owner's outlier prompt (stored 2026-12-04). Fill in the niche and send it as written:

> Find me long-form and short-form outlier videos in my niche from channels my size or smaller from the last 90 days. Show me the ones that beat their channel's average by the widest margin, and tell me what idea each one is built on.

- **Niche for Gesmak (rename pending):** true, strange-but-real stories (medical and body, crimes and cons, war absurdities, science accidents, odd jobs and laws) told as short acted stories.
- **Cost:** it uses vidIQ outliers, and vidIQ credits are scarce. Price it in dollars and credits first and wait for the owner's yes. Once per niche: save the results to `channels/<slug>-topics.md` (tag each one Short or long, with the idea each is built on). For the next videos, pick from that saved list and only re-run when the list is used up or older than 30 days, or when the niche splits.
- **Use:** Short outliers give hook and format evidence (trust a Short idea only if it shows up in 2+ channels); long outliers give topic and packaging evidence.
- **Then:** propose 3-5 topics from the results that pass this skill's three tests below (bizarre first sentence, proof, twist in the last 20%), each rated 1-10 with its biggest swipe risk, and let the owner pick. Never write a script before he picks.
- **If the owner sends the original Claude Code topic prompt, replace the quoted block above with it word for word** (this one is the closest stored match; the Claude Code original could not be found in past chats).

## Steps (a checklist table after each step)

1. **Story.** (Long: one deep story in chapters, or a 4-6 story compilation with a theme.) **First run the TOPIC PROMPT below, every video, before proposing any story.** Present exactly 10 ideas unless the owner already has one, each with: title (5-8 words, curiosity-driven), hook line (the first spoken sentence, a paradox stated as fact), the twist, why it animates well (2-3 big visual moments), and true / disputed / legend (verified by web search); rate each 1-10 with its biggest swipe risk, and let him pick a number or give his own. Every story must have: (a) a bizarre act you can say in the first sentence; (b) a clear "why it mattered" proof; (c) a twist in the last 20%. Check every fact (date, names, numbers) in 2 sources. Rate the idea 1-10 and name the biggest swipe risk. **LENGTH TEST for a long (owner 2026-12-19): before a long's topic is proposed, list at least 5 distinct story beats with 2 verified sources each (the bizarre act, why it happened, the trial or turn, the aftermath, a sequel or echo, a 'how do we know' source problem) and count that they carry about 1,600 spoken words with no padding (8:30 at the measured pace below). A topic that only fills 6 minutes is dropped or paired, never stretched; padding hurts retention.**
2. **Script.** Short: 130-150 words, which runs about 60 s after the 1.25x speed-up. Long: chaptered, with a chapter title for each. Pace to estimate with (measured on the Cadaver Synod narration, 2026-12-19): about 168 words a minute raw and about 192 after `TEMPO=1.0 voiceprep.py` tightening; the old 150 figure ran 1:40 short of the 8:00 mid-roll line. HUMOUR (owner 2026-12-19): every script carries deadpan gags wherever they fit, at least one every 60-90 s (callbacks to a planted rule, a flat one-line aside, an understatement); a gag never states or implies a false fact, and the independent reviewer rates each one. SCRIPT-WRITING SKILLS: before writing or revising a script, load script-reverse-engineer, originality-opinion-procedure, shorts-retention and lockstep and say so in the first line.
   - Line 1 is the hook: the bizarre act in under 2 s ("A doctor once fed a man through a hole in his stomach.").
   - Then two short punch lines ("On purpose. For science.").
   - Then: setting and date → the accident → the strange situation → escalation (a number) → conflict → the proof → "Now the twist." → the payoff, which ends the video on its last word.
   - Years and numbers are written as words ("eighteen twenty-two"). Plain spoken English with contractions, sentences mostly 8-15 words (short punch lines are fine). Never describe what the viewer already sees; every line must have a visual counterpart. Formula: hook, setting (when, where, who, one concrete detail), escalation (2-4 beats, each bigger, others doubt or mock, one exaggeration joke), pivot ("But when..." / "You see,": the real mechanism, with an everyday analogy), twist (short, ironic, the last words). No stage directions in the spoken text.
   - **Run `python3 rulecheck.py script script.txt <seconds>`** and fix every FAIL before showing the script.
   - Show the script in one copyable block with its word count and estimated runtime, then ask: **approve / edit (paste yours) / rewrite (another angle)**. If he edits, his version is the script and the shot plan is rebuilt to match. Nothing is voiced until he approves.
3. **Shot plan, PLAN.md.** The table has these columns: # | Frames | Narration | Set / light | Camera | Cast and action | FX / SFX.
   - No shot is held longer than 90 frames, and every shot changes the angle (never the same angle twice in a row). Cycle through: hook MCU (character fills the frame), wide reveal, two-shot, insert close-up (key object), reaction close-up (face fills the frame, expression change), environment move (camera travels through the space), bird's eye, low angle, over-the-shoulder.
   - Light for beats: day = normal, golden = drama, decline, emotion, night-blue = mystery and explanation, a 6-frame white flash for time jumps. Twist line: music stops, low hit, push-in with a 3-5 degree roll.
   - **Run `python3 rulecheck.py plan PLAN.md`** and fix every FAIL before showing the plan.
   - Use 3-4 sets in a Short, 2-4 per chapter in a long. In a long, every chapter has its own PLAN.md section and frame range.
   - Light moods (from `engine/grade.js`): day = normal, lamp = scheming or time passing, golden = escape or legacy, night = explanation and the twist.
   - One keyword board (set C) for the big number.
   - The music stops on the twist line with a low boom.
3b. **Cast sheet (every video, before the voice).**
   - List every character in the story with an outfit (jacket, pants, boots, hat, hair, moustache, build, props) in `web/cast.json`: `{"id": {"outfit": {...}, "seed": n, "scale": 1.0}}`. Use the same fields as the `O` table in `example/story.js` and only valid expression names.
   - **Tell characters apart by BUILD, not only by hat and colour (owner rule 2026-12-19).** Every character gets a `build` (adult | stout | kid) AND a height `scale` (about 0.7 for a small child, 0.85-0.95 slim or old, 1.0 average, 1.1-1.2 big or imposing). The engine already supports `scale` per person (world.js), so no engine edit is needed. In `story.js` add a table `const S = {id: scale}` and make `P()` return `scale: S[id] ?? 1` before `...extra`, so the film uses exactly the sheet's heights. No two characters who share a scene may share the same build+scale+hat+colour combination.
   - After the 7-view rows, render the **line-up** frame (the last frame, all characters standing side by side): `node render.mjs out/cast "<10*N>" --w 2400 --h 700 --story ../castsheet.js --workers 1`. Check silhouettes in it, not only colours.
   - Render and build the sheet: `node render.mjs out/cast "0-<10*N-1>" --w 720 --h 720 --story ../castsheet.js --workers 2` (about 1 s/frame), then `python3 castsheet.py out/cast out/castsheet.jpg web/cast.json`. Every character gets front, walk right, walk left, neutral, stern, shock and grin.
   - The sheet is drawn by this engine, so it is exactly what the film will show.
   - **Independent reviewer FIRST (owner rule 2026-12-19; never skipped).** Before the owner sees the sheet, a separate agent that did not build it reviews every row as crops: cropped heads or hats, outfit vs `cast.json`, look-alikes in the line-up, builds that fit the story. Use `references/sheet-reviewer-prompt.md`. Fix every MUST FIX, re-render the affected rows, and have it re-checked if the fix was large. Then send the sheet with the reviewer's rating and what was fixed, and wait for his OK or his changes. Never send a first draft that no reviewer has seen, and never say a sheet is "checked" when only the builder looked. Save it as `channels/<slug>-sheets/<video-slug>.jpg` with the `cast.json`.
   - `story.js` must copy these outfits unchanged: the `O` table equals `cast.json`. A character that changes between videos gets a new entry, never a silent edit. Attach `cast.json` and the sheet in the Claude Code handoff.
4. **Voice.**
   - Make it with ElevenLabs text-to-speech with timestamps, in the channel profile's voice (eleven_v4). Do 2 takes (`voice/takeA.mp3`, `takeB.mp3`) and keep the better one.
   - Save the alignment as `work/words_src.json` (`{"words":[{"text","type":"word","start","end"}]}`).
   - Run `python3 voiceprep.py` (long: `TEMPO=1.0 python3 voiceprep.py`), then `python3 mapwords.py`.
   - TOTAL frames = ceil(voice seconds × 30), plus a few frames after the last word.
5. **story.js.**
   - **Cast:** the `O` outfits table, with `jacket, pants, boots, hat (cap|tophat|bonnet|hair|shako), cap, hair, moustache, buttons, sash, belt, dress, build (stout|kid|adult), rifle`.
   - **Sets:** built once in `build(root, world)` from `kit.js` and `paint.js` helpers. Each set has its own x offset (`bx()`, `cx()`) so all sets share one world.
   - **Shots:** `SHOTS[]` entries look like `{a, b, light, set, sunAz, sunEl, dof, cam:[K(frame, pos, lookAt, fov, roll)...], people:(f)=>[P(f,id,x,z,{expr, mode, prop, hole...})], fx:(f)=>[...], flashAt, shakeAt}`.
   - **Expressions (the only valid names; an unknown one crashes the render):** neutral, stern, grin, laugh, whistle, nervous, shock, relief, relief_open, dazed, pained, smile, smile_closed, lick. ("happy", "frown" and "smirk" do NOT exist: use smile, stern, grin.)
   - **Poses (`mode`):** stand, march / stroll (walk cycles via `walker()`), sit, fall, push, swing, wave.
   - **Effects:** stars, sweat, puff, burst, note. Text and big-number boards use `textCard()`.
   - Every person breathes and blinks automatically (the engine does it; none is ever frozen more than 4 frames).
   - **Motion rules (master prompt step 10, executed):** (1) characters always face the way they move: use `walker()`, never slide a `P()` person sideways; (2) walkers use the walk phase for the legs (no gliding); (3) something always moves in every scene: flags, leaves, dust, water, capes; (4) big actions get anticipation (wind-up, overshoot, settle); stamps get a 2-frame dip plus a dust puff.
   - **Camera rules:** (1) never the same angle in consecutive shots; (2) every hold creeps: at least 2 `K()` keys with a slow push-in; (3) use smooth glides of 18-45 frames between keys; (4) continuous moves preferred (pull back from a close-up into a wide, crane through space), hard cuts only for place or time jumps; (5) 3-5 degree rolls on dramatic moments, a 7-frame shake on impacts; (6) the twist line gets music stop + low hit + push-in with roll.
   - **World building:** primitives with painted canvas textures from `paint.js` (planks, beam, stone, grass, dirt, plaster, roof tiles, marble), constant texel density, a 2-step toon gradient, fog = horizon colour, a background of hills, trees and painted clouds, set pieces driven by 0..1 progress with eased, staggered parts. Stage in depth, not width, in a tall frame.
   - **Run `python3 rulecheck.py story web/story.js <TOTAL>`** (and `rulecheck.py all ...` before the contact sheet).
6. **Contact sheet.** This step needs the owner's approval.
   - Render one middle frame per shot: `node render.mjs out/sheet "22,62,90,..." --workers 2`.
   - Then run `python3 sheet.py out/sheet out/contact.jpg 6`.
   - **Look check (master prompt step 11, executed):** on every still look for a character hidden behind a pillar or railing, a camera path through a building or bush, mirrored text on a sign or prop, characters too small in the frame, missing ink outlines, a character that does not match the approved cast sheet. **An independent reviewer (a separate agent, not the builder) checks the contact sheet first** with the same prompt file (`references/sheet-reviewer-prompt.md`, contact-sheet section): hidden characters, cropped heads, camera paths through walls, wrong outfits or builds against the cast sheet, mirrored text. Fix its MUST FIX items, then send the sheet with a one-line description of each shot and the reviewer's verdict, and wait for approval before the full render.
   - **Check frame 0 yourself:** the hook object, for example the beef on the string, must be on screen in the first frame. Fix any shot the owner rejects, then render the sheet again. Send the sheet as a numbered list (shot number, start timestamp, one-line description using the camera and transition names from hyperframes-core where they fit) and ask for ALL notes in ONE reply in the form `shot 12: ...`. Apply every note in one pass, then re-render only the shots that changed. Send the sheet as a numbered list (shot number, start timestamp, one-line description using the camera and transition names from hyperframes-core where they fit) and ask for ALL notes in ONE reply in the form `shot 12: ...`. Apply every note in one pass, then re-render only the shots that changed.
7. **Full render**, in the background (in a web chat, use the chunked commands from the preflight section). Short: `node render.mjs out/frames "0-<TOTAL-1>" --workers 2`. Long: for each chapter, `RESUME=1 node render.mjs out/frames "<a>-<b>" --w 1920 --h 1080 --story ../chapters/chNN.js --workers 2`. All chapters go into the same out/frames folder, so finish.py sees one film.
   - Speed is about 2.9 s per frame with 2 workers, so about 90 min for 61 s.
   - The "GPU stall due to ReadPixels" messages are normal.
   - If it stops, rerun with `RESUME=1`.
   - Changing one shot after this step (owner note or QC finding): delete only that shot's frame files (`f_NNNNN.jpg` for its range), then run the same command with `RESUME=1`. Never delete the whole frames folder for a one-shot fix; state which frame ranges were re-rendered.
   - Worker count is measured, not assumed. On a machine not yet timed, render the same 16 frames (`node render.mjs out/wtest "0,60,120,180,240,300,360,420,480,540,600,660,720,780,840,900" --workers N`) with N = 1, 2 and 4 (about 3 minutes in all), use the fastest N, and say the number and the s/frame. Measured 2026-12-11 on a 2-core web workspace: 1 worker 2.94 s/frame, 2 workers 2.95, 3 workers 3.10, 4 workers 3.32, so more workers than cores is slower and the default of 2 stays unless the test says otherwise.
   - Changing one shot after this step (owner note or QC finding): delete only that shot's frame files (`f_NNNNN.jpg` for its range), then run the same command with `RESUME=1`. Never delete the whole frames folder for a one-shot fix; state which frame ranges were re-rendered.
   - In Claude Code, check the core count first (`nproc`, or `sysctl -n hw.ncpu` on a Mac) and pass `--workers` as cores minus 1, at most 6 (each worker is a Chromium with WebGL, so watch memory); the default of 2 wastes a bigger machine. Say the number used and the measured s/frame.
   - Do steps 8 and 10 while it renders.

**LONG RENDER ROUTE (default for every long, owner rule 2026-12-19):** never estimate a render time from another machine. Measure the actual machine's s/frame first, and never put a long on a machine slower than about 1.5 s/frame; the picture of a long goes to Actions.
1. Gates first in Claude Code: cast sheet, wide-still gate with independent reviewer, rulecheck and plancheck PASS, contact sheet and the owner's OK. Nothing is pushed or rendered before that OK.
2. Push ONLY what the picture needs to the PRIVATE repo cryptoB77/automated-channels (safe-push-private-repo method), under `<channel-slug>/<video-slug>/`: render.mjs, web/ (story or chapters, engine, lib, cast.json) and package.json. No voice, music, words, narration text or keys. The public repo holds none of it: the workflow fetches the folder at run time with the read-only secret KIT_TOKEN.
3. Run workflow `render-stickman` (inputs: film_dir, story as `../chapters/chNN.js` when used, first, frames, shards 40, width 1920, height 1080, fps 30, workers 2). First run of a new film: a 40-frame test (first 0, frames 40, shards 1); report the s/frame from the log and show 3 frames. Full run only on the owner's go.
4. After the run: picture.mp4 must have exactly TOTAL frames; download, check, then clean up as a separate step (never delete before verified). The artifact is silent and public for its retention days: say so, and shorten retention if the film is unreleased.
5. Locally in Claude Code: finish.py takes picture.mp4 instead of a frame folder, mixes voice and music, masters to -14 LUFS / -1 dBFS, writes the .srt, QA, then handback.py.
One-time setup on the owner's Mac: `gh auth login` (done 2026-12-19). KIT_TOKEN exists in lemo-renders secrets.
7b. **Lemo-Opuscar style pick** (required: every video names at least one library style). Do it while the render runs. This skill owns the main picture (the toon stickman look). The library supplies **one supporting style per role**, re-skinned to the channel palette, never 3 looks in one Short. Run lemo-opuscar's step A (pick.py, score 1-10, owner vote with gallery links), then make the insert with that style's own path at the film's size (1080x1920 Short, 1920x1080 long), 30 fps, and drop it in with `insert.py`, which matches the size itself.
   Roles that fit this format (5-15 s each, cut at story boundaries):
   | Role in the Short | Replaces | Candidates to score (examples, the pick decides) |
   |---|---|---|
   | Big-number beat ("200+ experiments") | the set C keyword board | `shotcraft` count-up (standalone), `whiteboard`, `instruction-manual` |
   | Science proof ("it melts food with acid") | the explanation shots | `dark-documentary` (Radar Sweep), `fp2d-*` print or diagram looks, `whiteboard` |
   | Archive/date opener ("Michigan, 1822") | the establishing shot | `one-bit-dither`, `fp2d-*` engraving or woodcut looks, `complete-history-studio` parchment atlas |
   | Twist or payoff pop | 10-20 frames on the twist | `pixelfx` payoff pop or transition (standalone) |
   Rules: never in the first 2 s, because the hook stays in the toon look; never two inserts back to back; never the same combination in two films in a row. Add the insert's sounds as cues in `audio.py`, because the insert's own audio is ignored. Log the **Style pick block** (lemo-opuscar A5) in the report. "None" is not allowed.
8. **Music and SFX.** In `audio.py`, set `TOTAL`, `MUSIC_END` (the twist frame) and `MUSIC_LIFT` (the proof frame). Rewrite the CUE LIST with one `A(frame, sound(), gain)` per SFX cell in PLAN.md.
   - Sounds: whoosh, creak, ting, scratch, thump, bang, rip, sting, pluck, clink, jingle, twang, squelch, tick, chalk, hit, grumble, splash, quill, grind, buzzer, bubbles, fizz, applause, boom, wind, water, gull, bird, owl, step.
   - The default music is a minor-key pizzicato loop at 100 BPM (Am F G E) with a bass and a hi-hat tick. It lifts at MUSIC_LIFT and cuts dead at MUSIC_END. A channel profile can change the key, tempo or instrument, or use a Suno track saved as work/music.wav. In a long, change the music per chapter: drop out at each chapter's open loop and come back on the next hook.
   - The final sting lands on the last word by default.
   - **Sound design (master prompt step 13, executed):** whooshes on camera moves, thunks on stamps and impacts, rumble plus crash on collapses, metal scrape on weapons, ting or shimmer on reveals, a sting on the twist, ambience (wind, water, crowd, fire). Music about 6 dB under the voice and it stops at the twist line, then a low drone. SFX at about 50% of the voice level, peaks capped at 0.7x the voice peak. `finish.py` measures all of it.
   - Run `python3 audio.py`.
9. **Finish.** Run `python3 finish.py out/<keyword-slug>.mp4 --thumbs <f1>,<f2>,<f3>`.
   - Music sits 6 dB under the voice (`--music-db`) and the SFX bus at -14 dB (`--sfx-db`).
   - The master is -14 LUFS with true peak ≤ -1 dB.
   - The encode is H.264 CRF 17 + AAC 256k at the film's size and 30 fps.
   - It prints **QA PASS** or **QA FAIL**: frame count, black frames, frozen stretches of 0.4 s or more, loudness. Never send on FAIL.
   - Finishing takes about 2 min for a Short and about 1 min per minute of video for a long.
10. **Thumbnails and SEO.**
   - **Thumbnails:** 3 frames. (1) The hook act, e.g. the beef above the stomach hole. (2) The strange object close up. (3) The twist image. Number 3 spoils the twist, so it's only a fallback.
   - **Title pattern:** take it from the channel profile (Gesmak: "The <Person> Who <Bizarre act>"). Long: CTR-first title plus a 1280x720 thumbnail with 2-4 words in code; chapters in the description.
   - **SEO:** title with the main keyword first, plus 3 fallbacks. Description with the keyword in the first line, the real names and the year. 15-20 tags. 3 hashtags. File name = keyword slug.
   - Then run video-qc-before-send and watch or listen to the whole video once.
10b. **Deliver, thumbnails, upload details (master prompt steps 15-17, executed).** Send the MP4 with a brief description of each shot and offer: captions (the .srt is already made), tweaks to any shot, the next idea from the list. Show the 3 thumbnail frames and let the owner pick. Upload details: title under 70 characters plus 3 alternatives, a description of 3-4 sentences (hook, key facts, call to action, hashtags at the bottom), 15-20 tags, 3 hashtags for a Short. The owner's own packaging rules win where they differ (main title plus 2-3 fallbacks, main keyword first, chapters one per line).
10c. **Generate another? (master prompt step 18).** End with: more ideas from the saved topic list, his own idea, or done (a session summary of every video made).
11. **Report:** the Style pick block, QA line, loudness, skipped-portrait flags, cost in $, and what the owner must approve.

## MASTER PROMPTS (Kaz): EXECUTED in every video, minus the look rules
The owner's master prompts (`references/kaz-master-prompts.md`) are **run, not just stored**: every step of part 1 is a step of this skill (map below), its rules are written into those steps, and `rulecheck.py` checks the mechanical ones for free. He never pastes them.
**Order of authority, always:** (1) the channel profile, the approved cast sheet and the engine as built and tested in Claude Code, (2) this SKILL.md, (3) the master prompts. **Where the PDF and our styles differ, our styles win and are never overwritten**, whether the difference is in the PDF's text, its checklist or its example code. Never "fix" the engine, a channel look or a character toward the PDF.

| PDF step | Executed as | PDF text that is NOT used (ours wins) |
|---|---|---|
| Setup (clone engine, build toon.js, three r160) | Step 0 selftest; bundled `template/` (three r169) | the git clone and the toon.ts rebuild |
| 1 aspect ratio, 2 duration | Channel and format section, item 2 (menus) | 1:1 only on request |
| 3 ten topic ideas | Step 1, after the TOPIC PROMPT (vidIQ outliers) | free-form niche list: the channel profile's niche decides |
| 4 script, 5 approve/edit/rewrite | Step 2 + `rulecheck.py script` | word counts: the channel profile's count wins |
| 6 voiceover, 7 timing | Step 4 (ElevenLabs eleven_v4, priced first, `mapwords.py`) | free TTS, `timing.py` as the main route |
| 8 shot plan | Step 3 + `rulecheck.py plan` | none |
| 9 character code | Step 3b cast sheet + `castsheet.py` | **white heads, black stick limbs, black dot hands, no shoes, no nose rule**: our heads are skin-tone, with coloured jackets and trousers, boots, hats, hair, moustaches, props, exactly as the approved cast sheet shows |
| 10 world + story code | Step 5 (motion, camera, world rules) + `rulecheck.py story` | `OUTFITS`/`roman.js` structure: our `O` table equals `cast.json` |
| 11 look check | Step 6 contact sheet, owner's approval | none |
| 12 full render | Step 7 (tracked pieces, `RESUME=1`, in Claude Code) | `run_in_background`: never a hidden background job |
| 13 sound design, 14 mix + finish | Steps 8-9 (`audio.py`, `finish.py`) | `mix.py` and `finish.sh` |
| 15 deliver, 16 thumbnails, 17 upload details, 18 another? | Steps 10, 10b, 10c | none (owner's packaging rules win on titles) |
| Part 2 (Google Flow, OmniFlash) | not used | the manual route; only if he asks, and its character-sheet wording needs his OK because our look differs |

**Final quality checklist, run before any video is sent (copy the result into the report):**
- [ ] Every shot 90 frames or less; no static holds; camera creeps in every hold (`rulecheck.py` PASS)
- [ ] Characters match the approved cast sheet: same outfit, same head, same proportions (**this replaces the PDF's "pure white heads, black stick limbs" line**)
- [ ] Characters face the way they walk; walkers have active legs (no gliding)
- [ ] Every character breathes and blinks; none frozen more than 4 frames; something moves in every scene
- [ ] Camera angle changes every shot
- [ ] Music about 6 dB under the voice (`finish.py` measures it); SFX under the voice
- [ ] No frozen span of 0.4 s or more, no black frames (QA PASS), -14 LUFS, peak -1 dBFS
- [ ] The twist line has a sting or low hit, music stops
- [ ] 80% rule on text and key subjects; frame 0 shows the hook object

**Cast sheets and style changes made in Claude Code:** if the owner changes a look in Claude Code (a character, a palette, the engine), that change goes into `channels/<slug>.md`, the engine or `cast.json` of that video the same turn, and from then on it is the standard. A later video never goes back to the PDF's look. If a rule in the PDF would contradict a saved look, flag it in one line and keep the look.

## HANDOFF TO CLAUDE CODE (every video that has to be rendered; the owner never asks for it)
A web chat stops background jobs about 4 minutes after a reply ends (tested 2026-12-11), so real renders are made in Claude Code. At the end of Step 3 (or right after Step 0 if the verdict is CLAUDE CODE), always:
1. Say plainly: **"Next: make this video in Claude Code."** Do not start a render here.
2. LOCKS FIRST (owner 2026-12-24): the narration leaves only as `script-CHECKED.txt` from `tools/release_narration.py LOG script.txt`, and `python3 -I tools/handoff_lint.py <short|long> PROMPT-FILE LOG` must PASS (it runs the render gate itself). Then send every file he must attach with SendUserFile (named with its SEO name): `script-CHECKED.txt` (final narration), `PLAN.md` (shot plan), `SEO.md` (titles, description, chapters, tags; Step 10 is already done), the channel profile `channels/<slug>.md`, the approved `cast.json` and its sheet image, and any pictures he must supply. Say which are required and which are optional.
3. Give the paste prompt below as one code block, already filled in (channel, format, story name, voice, schedule). Never "fill in the blanks yourself".
4. Give the plain steps: open Claude Code on the Mac; start a new session; attach the files; paste the prompt; if Claude Code does not list `stickman-story-studio`, attach the three skill files (stickman-story-studio, lemo-opuscar, shotcraft) and add "install these first".
5. Tell him what comes back from Claude Code (MP4, .srt, 3 thumbnail frames, QA line, Style pick block, cost in dollars, in `out/handback/`) and that **everything after the render is done in a web chat**: Claude Code ends by telling him to open a new web chat with the files and the paste prompt that `handback.py` wrote.

Paste prompt (fill in the <...> parts, keep the rest):
```
Use the stickman-story-studio skill. Channel: <channel name>. Format: <Short 9:16 | Long 16:9>. Story: <title>.
Before anything else run `python3 -I tools/lockstep.py gate pre-render <log path>` in the repo cryptoB77/automated-channels and show me the line; if it does not say PASS, stop. The narration is script-CHECKED.txt (wherever this prompt says script.txt, use it). Run Step 0 (selftest quick) first and show me the table. Then start at Step 4 and make the video from my attached files: script.txt is the final narration (change nothing without asking me), PLAN.md is the shot plan, SEO.md is done (skip Step 10), channels/<slug>.md is the channel look, cast.json is the approved cast (the O table in story.js must equal it; do not restyle any character).
Voice: ElevenLabs eleven_v4, <narrator>; tell me the price in dollars and wait for my yes before generating it. No other paid step without a price and my yes.
Run the master-prompt rules too (the MASTER PROMPTS section of the skill): `python3 rulecheck.py all script.txt PLAN.md web/story.js <seconds>` must show no FAIL, and the final quality checklist goes in your report. Where they differ from the skill, the skill and my approved cast sheet win (never white heads or black limbs).
Every video needs the lemo-opuscar Style pick block (one library insert) and its shotcraft/sound cues. Longs: the picture renders on GitHub Actions (workflow render-stickman in cryptoB77/lemo-renders, see LONG RENDER ROUTE in the skill), never on this Mac; measure s/frame before any estimate. Shorts: tracked foreground pieces with RESUME=1, never a hidden background job.
Your job in Claude Code is ONLY the video: voice, story.js, contact sheet, render, Style pick insert, audio, finish and QA. Do NOT write the title, description, community post or pinned comment, and do not make the 9:16 cover: I do all of that in a web chat.
Before you stop: watch the whole video end to end and run the QA check (-14 LUFS, no black or frozen frames). Then run `python3 handback.py` (MP4, .srt, Style pick block, cost in dollars) and END YOUR LAST MESSAGE with: "Next: open a NEW web chat, attach the files in out/handback/, and paste the prompt from out/handback/HANDBACK.md." Show me that prompt in full. Do not delete anything until I have downloaded and checked it.
```
Exception: a video that is already finished does not get a handoff (the first Gesmak Short, The Man With a Window in His Stomach, is done).

## RETURN TO A WEB CHAT (every video rendered in Claude Code; the skill prompts him, he never has to remember)
Split of work: **web chat = everything before the render** (topic prompt, story, script, shot plan, cast sheet, SEO) **and everything after it** (QC watch, cover and thumbnail, package, community post, pinned comment, schedule, register updates). **Claude Code = only the video** (voice, story.js, contact sheet, render, Style pick insert, audio, finish, QA).
- **When Claude Code runs this skill** and finishes Step 9 (QA PASS): do not package. Run `python3 handback.py ...`, then end the last message with the line "Next: open a NEW web chat, attach the files in out/handback/ and paste the prompt from out/handback/HANDBACK.md", and print that prompt in full. If QA FAILs, fix it first; never hand back a failing video.
- **When a web chat receives that handback:** run the 7 steps of the prompt in order (video-qc-before-send first; no package until QC is done and the owner approves the findings). Steps 10, 10b and 11 (thumbnails pick, upload details, report) are done there, never in Claude Code.
- If the owner pastes the Claude Code report without files, ask for the MP4 and .srt first.

## Checks borrowed from Rick's Clips / cartoon-shorts-kit (added 2026-12-19; measured, so they run as numbers, not as taste)
These come from the kit's checkers. Add each one to the Short's/long's `RULES.md` and run it at the contact-sheet step and again on the final file. A FAIL is fixed before anything is sent.
1. **Every owner note becomes a numbered rule** in the film's `RULES.md`; when the rule can be measured it also becomes a PASS/FAIL line in the check script. One builds, one judges: the reviewer is a separate agent that did not build the piece, at most 2 rounds.
2. **Something new at least every 2.5 s** (a new framing, a new action or a new object). Test: take 1 frame per second and compare neighbours; a run of alike frames of 2.5 s or more FAILS.
3. **Camera numbers:** at least 16 frames between framings, no more than 2 degrees of turn per frame, at most 10-12 cuts in a 60 s Short, still (frozen) frames at most 8 % of the film.
4. **Near-white frames:** any frame with more than 35 % near-white pixels FAILS (flash or blank card).
5. **Black and freeze:** no black stretch of 0.4 s or more, no frozen picture of 1 s or more unless it is a planned beat listed in the run's meta file.
6. **Loop end (Shorts):** compare the last frame with the first; a deliberate loop ending repeats a noun from the hook, so the last sentence should reuse one hook noun.
7. **Render cost first:** render 10 frames, multiply, and tell the owner the total time in one line BEFORE the full render. Run a test render without captions for the flicker scan (captions change on every word and would count as pops).
8. **Known-errors table:** keep a symptom -> cause -> fix table in the skill's references and add one row for every mistake class found in a film.
9. **Contacts from numbers:** anything that sits on a surface or is held in a hand gets its position computed from the object's real shape, never placed by eye; anything laid over a surface sits at least 4 cm above it.

## Lessons (fix the whole class of problem)
- 2026-12-20, Cadaver Synod long: a generated 233-shot story.js passed camcheck.py and rulecheck.py (0 fail) yet 167 of 233 shots showed no person at all: the generator computed each camera from a set anchor (throne, desk, slate) and put actors on fixed world marks, so most actors stood outside the lens, and 25 shots that said 'the corpse' placed nobody because the character matcher keyed on the name. The independent reviewer caught it on the contact sheet; nothing in the checkers could. CLASS FIX: (1) the camera is driven by the shot's SUBJECT (actors if the plan puts people in the shot, otherwise the named prop or card): aim at the subject and set the distance from the shot size; place actors relative to the camera axis, keeping the screen-direction lock; (2) alias every plan wording to its character ('the corpse' = the dead man's character) before placing anyone; (3) before ANY contact-sheet render, run a free subject-in-frame test: for every shot, camera position, look vector and field of view against each placed actor's position, and the story must show a visible character (or a named prop or card) in every shot that the plan says has one; a shot with a plan-named subject that is not inside the frustum is a FAIL; (4) never report 'staging done' from rulecheck alone, because a walker rule passes when nobody walks and a prop animation can happen off-camera; (5) render a 30-shot sample from the trickiest scenes and look at it before the full sheet. The check script now ships in template/tools/ as visibility_check.py (see the next lesson).
- 2026-12-24, Cadaver Synod long, rounds 2-3 of the contact sheet. The generator and its free gates are in `template/tools/` (copy next to the film: `mkstory.py` + `staging.py` + `anchors.py` + `cards.py` build story.js from PLAN.md; the checks are `camcheck`, `visibility_check`, `plan_people_check`, `stage_audit`, `figure_check`, `cast_density`, `slate_check`, `text_edge_check`, `cross_check`, `card_clear`; they were written for the 233-shot film, so read each file's header and adapt the paths and constants before use). Lessons, each a class of mistake:
  1. FALSIFY EVERY GATE BEFORE TRUSTING IT: run it against a deliberately broken copy and require a FAIL. text_edge_check never fired for the whole film (caption fill #eef2e6 has blue 230, the test needed all channels above 232); visibility_check passed empty shots because its fallback anchor sits at the look point in every shot. A PASS from an untested gate is not evidence.
  2. MEASURE THE INTENT, NOT THE LETTER: 'no character in frame' was met (80 shots down to 28) while 68 of 233 shots were still a slate or card with a tiny figure. For a long of about 230 shots `slate_check` limits: full slates at most 25, card-tagged shots at most 45, never more than 2 slate-or-card shots in a row (one approved end run excepted), at most 12 slates in the last third. Convert a slate into the real set where the story happens, with the word as a floating card or caption.
  3. CARDS FACE THE LENS: card() emitted yaw 0, so an off-axis camera foreshortened text (shot 154 was a 78-degree sliver). Face every card to the lens, clamp it inside a title-safe box, and test cards AND stamps against figures in SCREEN space (`card_clear`): the 3-D occlusion test passes text lying across a face, and a red HANGED stamp 31% hidden behind the clerk read 'ANGED' on the last image of the film.
  4. FIGURE SIZE: measure from the figure's pixel top to its projected foot, never from a people-removed diff (it picks up the ground shadow). The toon body is 1.75 m per scale unit (11 clean samples, median 1.754). A hall looks empty from emptiness (one figure where the plan says seven cardinals), not from figure size.
  5. GENERATOR TRAPS found by reviewers: a walker's travel midpoint landing on a standing actor (`cross_check`), a stage centre inside the desk box (actors cut at the chest), a carried body drawn sitting on air (lay it horizontal at the bearers' hand height), 24 degrees of pitch under a 13-degree half-angle (horizon out of frame), an azimuth hash like (i*37)%11 giving shots 33 apart the same angle, a stamp drawn without its word, a prop placed coplanar with a board (z-fighting dropped the pig's head: stand it 0.12 m proud).
  6. GOLDEN MOOD IS AN EXTERIOR RIG: its shaded side is blue, so a golden interior reads cold lilac. Fixed with one ADDITIVE preset (LIGHTS.goldenWarm, GRADES.goldenWarm) used only for interior golden shots; never edit an existing preset.
  7. CONTACT-SHEET PROCESS: freeze the sheet before launching the independent reviewer and change nothing after launch (changing 43 shots after launch made findings stale); later rounds show the reviewer only the changed shots with a BEFORE-AFTER.md; a change log that says 'no visual change' is a claim to test; never dismiss a reviewer finding on a confounded measurement, look at a still first.
  8. COST ON AN OLD INTEL MAC (8 GB): about 12-18 s per 1920x1080 still with one worker (a 233-shot sheet is 50-70 min); two workers crash it; set the screenshot timeout in render.mjs to 180 s so one slow frame cannot kill a run.
- 2026-12-11: the skill was made channel-neutral and long-ready. A 16:9 render of the Short's story works at the same speed (about 3.4 s/frame), but the tall cameras crop heads, so longs need their own wide framing. A chapter module in web/chapters/ with ../engine imports renders identical frames.
- 2026-12-11: the first library insert was a shotcraft score-slam over the keyword board (frames 798-849). Time the slam to the narrated number word, and re-time the SFX cues in the same frames (whoosh in, hit + soft boom on impact, ticks during the count, pluck on '+', ting on the tag). Insert, then `audio.py`, then `finish.py`.
- 2026-12-11, stomach window. Shot 1 opened on a push-in of a face. The hook object has to be on screen from frame 0, so check frame 0 at the contact-sheet step.
- "-6 dB under the voice" means music loudness (LUFS over its active span) = voice LUFS − 6. `finish.py` measures this, so never guess volume numbers.
- ffmpeg `loudnorm` falls back to dynamic mode and lands about 1.4 LU short. `finish.py` uses gain plus a limiter and re-measures instead.
- The synthesized gulls and owl sound cartoony. That's fine for this toon look, but listen before sending.
- 2026-12-11, web chat (Anthropic cloud sandbox, 2 cores): 3.8 s/frame in the first run (3.3-3.4 on the resumed run), so a 61 s Short is about 116 min and a 6-min long about 11 h. One command ran 6.8 min without a cut-off; the tool moves commands to the background at 10 min but they keep running. Full post check passed (-14.2 LUFS, QA PASS). Files survived between messages (33 min). AFTER-REPLY TEST: detached heartbeat and render were stopped about 4 min after the reply ended (render reached 73/120 frames); the sandbox restarted, files stayed. `RESUME=1` finished the other 47 frames in 2 min 39 s. VERDICT: renders CANNOT run between replies here. Use Claude Code (or GitHub Actions in cryptoB77/lemo-renders) for real renders; use this chat for steps 1-3 (story, script, shot plan), SEO, packaging and short in-turn work. If a render must run here, keep working inside the turn in 10-min commands with `RESUME=1` (a Short needs about a dozen, a long about 70, so a long is not practical).
- 2026-12-11: the owner asked that every upcoming video ends Step 3 with a Claude Code handoff (paste prompt + files to attach) and that Step 1 always starts with the topic prompt. Both are now in this file (TOPIC PROMPT, HANDOFF TO CLAUDE CODE). The topic prompt stored here is his 12-04 outlier prompt; the original Claude Code one was not found, so replace it if he sends it.
- 2026-12-11: the owner's master prompts (Kaz PDF) were added as `references/kaz-master-prompts.md` with an authority order: channel profile + engine win over the PDF (our heads are skin-tone, with boots and coloured limbs, unlike the PDF). New: a per-video cast sheet (`castsheet.js`/`castsheet.py`, 1 s/frame, tested on the first Short's cast). Fixed a class of mistake: SKILL.md listed expressions that do not exist (happy, frown, smirk), which crashes the render; the valid list is now in Step 5, and the cast sheet uses `stern` for the angry face.
- 2026-12-11: the owner wants the master prompts EXECUTED, not just stored, while our modified styles are never overwritten. Done: every PDF step is mapped to a skill step (MASTER PROMPTS table), its rules are written into Steps 2, 3, 5, 6, 8, 10b, 10c, and `template/rulecheck.py` checks script, PLAN.md and story.js for free (found on the first Short: 2 shots over 90 frames, shots 27 and 32, 108 and 106 frames, although its PLAN.md says the rule holds). The PDF's look rules stay overridden by the cast sheet.
- 2026-12-11: the owner wants Claude Code used only for the video, with web chats before and after. Added `template/handback.py` (bundles files + writes the web-chat paste prompt) and the RETURN TO A WEB CHAT section; the Claude Code paste prompt now limits scope to the video and ends with the prompt to go back to a web chat.
- 2026-12-19, Cadaver Synod long: Claude's estimate of about 12-13 h came from the web workspace's 2.9 s/frame and was never measured on the owner's Mac, and the handoff omitted the Actions route his standing rule requires. Claude Code measured 15.75 s/frame (66 h) and crashes at 2+ workers. Fix of the whole class: a long's handoff always contains the render route (LONG RENDER ROUTE), render times are measured, and the workflow render-stickman now exists. Untested until the first 40-frame run on Actions passes.
- 2026-12-19, first long (Cadaver Synod): a 1,217-word script was estimated at 8:08 using 150 words a minute. The real voice read 7:15.6 raw and 6:19.8 tightened (168 and 192 wpm), 1:40 under the 8:00 line, and the plan's 14,637 frames were wrong. Fix for the whole class: the LENGTH TEST in Step 1 (enough verified beats before the topic is approved), runtime estimated at 192 wpm tightened, and the voice is the clock.
- 2026-12-19, Oddly True Stories video 1 cast sheet: (1) the sheet's close-up camera was set for adult height, so kid-build characters showed cropped heads and tall hats (shako, top hat) touched the frame edge; the sheet camera now follows build, hat and scale. I called it "how the engine draws them", which was wrong: it was a sheet miss. (2) The sheet went to the owner with only the builder's own look; an independent reviewer found the four white-robed popes indistinguishable. Rule added: an independent reviewer checks every cast sheet and contact sheet before the owner sees it. (3) Characters differing only in hat and colour were too alike, so build + height scale are now mandatory per character. Known open flaw in the engine, not fixed: in face close-ups the cap-brim line sits across the eyebrows (the owner has a marked sample); a fix would change every film and needs his yes and a regression check on `selftest_ref/`.
- 2026-12-19: a thinner front cap visor was tried to fix the brim scribble in close-ups; the owner rejected it (it no longer looked like a cap visor) and it was reverted. The engine's cap visor is unchanged. Any future engine edit: render the same frames with the old and new engine, compare, and show the owner before it ships.
- 2026-12-19: the first Short's narrator was recorded only as "Christian"; tracing it took a search of all ElevenLabs flows and a question to Claude Code (the connector has no History tab and a voice made in Claude Code leaves no flow). Fix for the whole class: every voice generation writes voice_id, voice name, model_id, settings and the chosen take into the channel profile and `work/voice.json` the same turn, and the handback includes it.