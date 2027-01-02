---
name: "motion-design-studio"
description: "Use for ANY client or portfolio motion design job: SaaS or app launch video, UI animation, explainer, game trailer, 3D product commercial, or a revision of one. Runs the 12-prompt workflow word for word through gates."
---

# Motion design studio

**Route, over every Higgsfield line in this skill (owner 2 Jan 2027: "we only need higgsfield for soul model"):** Higgsfield is used for the Soul model only. Any other picture or video that a step or reference file here sends to Higgsfield is made on kie.ai: price the closest kie.ai model in dollars, say which one replaces which, and wait for his yes. A model that kie.ai does not have (Seedance, Genjutsu): say so and ask him; never send it to Higgsfield on your own. Prompt text stays as written; only the place it is run changes. Sounds and voices: ElevenLabs.

The workflow from Sanji Nai-Chien, "How I Make $3800/Day with AI Motion Design" (youtu.be/YnTFCbDFQ5Y), his skill file and his 12 prompts, run in our lockstep. The owner asked for exactly his process (27 Dec 2026). Lines marked OURS are additions.

**Nothing has to be attached.** Where a prompt says "SKILL.md", "the motion design skill" or "the provided skill", it means `references/motion-rules.md` in this folder: his file, unchanged. Read it in full at the start of every job, plus the preset file. Never ask the owner to attach the skill or paste a prompt.

His skill file and prompts are a free public download (guide page on higgsfield.ai, 27 Dec 2026). A copy lives in the public `lemo-renders` repo so cloud sessions there can use it, with his name kept. Do not sell it or present it as ours.

## Pick the preset

| Job | Preset | Read with motion-rules.md | Prompts, in order |
|---|---|---|---|
| SaaS or app launch, UI animation, explainer | `launch` | storyboard-template.md | P01, P02, P03, P04, P05, P06, P09b |
| Game trailer, hype edit | `trailer` | game-trailer-preset.md (it wins over motion-rules.md) | P01, P07, P08, P09, P09b |
| 3D product commercial, UI as objects | `3d` | 3d-product-preset.md | P01, P10, P10b, P11, P12, P02, P03 to P06, P09b |

P13 is every revision. P00 is his one-prompt version of a launch video: when the owner pastes it, run the `launch` preset with all its gates; it is never a way around them.

## How prompts are run, word for word

1. Print it: `python3 -I scripts/motion_gate.py prompt P01`. Never retype or improve it.
2. Save exactly what is sent to `JOB/prompts-used/P01.txt`: the prompt and nothing else. The attached files go on a first line that starts with `FILES:`.
3. Prove it: `python3 -I scripts/motion_gate.py used JOB P01`. The step cannot be closed without this, and it only works once the earlier steps are closed.
4. Only the client's facts may change, from a short list in the script (length, product type, objects in the room, colours). Declare each one: `--swap "30-second=>45-second"`. A trailer or 3D job must swap "SaaS product launch video" in P01 for what it is.
5. Paid prompts (P08, P10, P10b, P11) also need `--price "$1.20" --quote "his words"`, before anything is generated.
6. Prompts to Claude (P01 to P07, P09, P09b, P12, P13) are carried out by Claude itself. Prompts to Higgsfield (P08, P10, P10b, P11) go to the image or video model with the reference files attached.

## The steps

Start: `python3 -I scripts/motion_gate.py start JOB PRESET "name"`. Show `status JOB` in every reply. A step is closed only with `python3 -I scripts/motion_gate.py mark JOB M3 --evidence storyboard.md --quote "his words"` (repeat `--evidence` for more files; `--quote` only where he decides). M3 to M10 need real files, a different one for each step, and a new video for every render. Marking a closed step again reopens everything after it. Enter the same step in the step-guard log in the same minute, one by one; on 28 Dec 2026 three steps were entered late and the step keeper stopped the hand-over. Full list per preset: the script and `lockstep.steps.json`.

**M0. Job card.** Goal, preset, length, size, fps (60 unless the client says otherwise), deadline, what is handed over, money cap, where it renders. OURS: ask now if they expect an After Effects file; we deliver MP4 plus code. OURS: before the storyboard, check every product name, logo and brand in the film against the brand's own rules for using it, and search for an existing product with the same name (1 January 2027: a finished, approved film could not go on Upwork because Claude stood in the product name, and the new name cost two more revisions).

**M1. Assets.** Brief, brand book, UI exported from Figma as SVG, logo as SVG, fonts, backgrounds, music (for a trailer also gameplay footage and the character sheet). Never screenshots of UI, never a redrawn logo. A missing item gets a named stand-in the owner accepts. Note the licence of fonts and music.

**M2. References. Every site, every job.** Open each in Claude in Chrome, new tab, close it after. The gate refuses the job while one is missing:
- **Pinterest**, **Behance**, **Dribbble**: all three, always. He searches `saas product launch video` on Behance and Dribbble, and SaaS explainer video examples on Pinterest. Change the words to the client's product type.
  Links that worked in the owner's Chrome on 27 Dec 2026: `pinterest.com/search/pins/?q=saas%20explainer%20video%20examples`, `behance.net/search/projects/saas%20product%20launch%20video`, `dribbble.com/search/saas-product-launch-video` (can stay blank at first: reload and wait 10 seconds before calling it blocked).
- **YouTube**, for trailers: the official trailers of big studios (he opens the PlayStation channel, Videos, Popular).

Take at least 2 from each site (the number is OURS), from the item's own page. For each, save a picture and note at least one thing to take. Across the board all four of his headings must be covered: **typography** (fonts, scale, how text enters), **composition** (UI layout, hierarchy, camera angles), **animation** (pacing, easing, how elements pass from scene to scene), **visual style** (colour, light, gradients, texture, shadow). Do not look for one perfect video: typography from one, camera movement from another, UI rhythm from a third. Build a mood board with his four areas (Typography, Camera movement, UI rhythm, Visual style), saved as `refs/moodboard.png`, pictures plus one-line notes such as "one push-in per scene, then it settles". Show it, get the owner's pick. `refs JOB` must say OK. A site that is blocked or asks for a sign-in stops the step: tell the owner, never drop it quietly. OURS: browse like a person, no bulk saving, references are for learning only and stay in the private job folder.

**Read the style rules by their purpose (owner, 28 Dec 2026: "Otherwise, we'll get boring designs").** The rules in motion-rules.md stop ugly motion; they are not a reason to pick the plainest version.
- "Text and logos never stretch, skew or warp" means text is not distorted on its own. A whole screen turned in perspective is a solid object seen from the side, so it is allowed. The owner found it much better than the flat one.
- In a `launch` film, let the whole-screen view of the interface start tilted (tested: about 19 degrees sideways, 9 degrees back, 1.5 degrees rolled, a coloured edge for thickness, a soft shadow) and straighten during the push-in. It is fully straight before anything has to be read or typed. Headlines, and tables the viewer must compare, stay flat. Too strong a tilt makes the text look slanted: look at the still. It is drawn in code, so it costs nothing and needs no Blender.
- An accent line under a word sits UNDER the letters and never touches them (owner, 28 Dec 2026, on his approved film). Leave a gap of about 7% of the letter size below the lowest ink of that word, tails (p, g, y) and commas included, and keep clear space below the line too. Measure it on a full-size still of every underlined word.
- Never drop something from the approved mood board because a rule seems to forbid it. Quote the rule and its file, draw both versions as stills, and let the owner pick.

**M3. Storyboard (P01).** Attach brief, brand guidelines, mood board. Key message in one sentence, then the template. Frames add up to the total. No code. Show it, wait for the owner. On a paid job the client approves it too: it is the first milestone.

**Helper skills are opened before the work, not after.** At the start of M4, and again after every chat compaction, open each helper skill this film uses, then build. On 28 Dec 2026 six were opened again only after the render, and it cost a round.

**M4 and later** follow the preset:
- `launch`: six stills (one per scene, owner looks), then **P02** build, then the fix round. Expect the first render to be rough.
  **Stranger read before the build (OURS, owner's film of 28 Dec 2026; every preset).** The stills, in order, go to a separate agent that knows only the title. It writes what is offered, every moment that confuses or bores, and whether the ending makes the tagline true. Each MUST-FIX is fixed or accepted in the owner's words before P02. On that film this read came after the finished render: the skipped step was never completed, yet the tagline said "Done, with proof."
- `trailer`: **P07** makes this job's own preset, **P08** three cinematic shots, **P09** edit to the beat.
- `3d`: **P10** night room, **P10b** morning room from that image, **P11** transition with the two as start and end frame, UI split into parts in Figma, **P12** plus **P02**.

**Fix round (P03, P04, P05, P06), one problem per message.** He runs them on the launch video; running all four on every launch and 3D job, even when the render looks fine, is OURS: layout, cards, camera, counter. Look at the frames before and after each one. Overshoot is for cards. On a row of text a small way back can move the letters in whole-pixel steps, so it trembles (28 Dec 2026, seen by the reviewer in the table of step results): look at the landing frame by frame, and take the overshoot off if it does. If a fix has nothing to change, write which frames prove it.

**Sound (P09b).** He uses this prompt on the trailer; we run it on every film (OURS). Music goes in first; scene borders move to its beats. One sound per visible event.

**M9. Render checks.** Every line of "Render checks" in motion-rules.md and "Checks" in the preset, on frames taken from the finished file: every scene border and the middle of every scene, at the file's full size. Before running a check script, tell it about every element added since its last run, then run it once on the older film where the fault was visible: it must fail there (28 Dec 2026: a layout script passed two overlapping headlines because it did not know the new one). List every text on screen with the frames it stands, small table texts too. Write the results down, then mark M9 with two files: `--evidence checks.md --evidence final.mp4`. That film is the one that gets reviewed and delivered.

**M10. Independent reviewer.** A separate agent that has not seen the work gets the finished file, brief, storyboard, `motion-log.json`, this file and the rules. Two jobs: is the film right, and was any step missed, late or half done. Its report names the film's fingerprint (`motion_gate.py film JOB FILE`) and ends with `VERDICT: PASS` or `VERDICT: FAIL`. The maker never writes or edits it. After a FAIL: fix, mark M9 again with the new film and new checks, and send it back to the reviewer. Nothing goes to the owner or the client before it.

**M11. Approval and delivery.** Owner first, then the client. In the step guard, the `send` ticket is for the approval copy that goes to him, `submit` is for the delivery after his yes. After his yes to a half-size copy, only points he agreed to are changed, through P13 and R1; M9 and M10 run again on the full-size file. Export in maximum quality, in the sizes promised. Mark M11 with the reviewed film; the gate refuses any other. Cut-downs in other sizes come from that film and are watched before sending.

**When the film goes on Upwork or YouTube (OURS).** He approved three points on 2 January 2027, after the first sample: count the description, upload pictures just before publishing, and have ticket, channel and title ready before a drop. The rest is Claude's working detail. Settle the text and the title before he is asked for a yes; upload the pictures after it.
- Count the characters of the Upwork entry first: title at most 70, description at most 600, and write both counts under the text he reads. Upwork's form help and its preview do not mention the 600; it refuses only when the entry is saved (on 2 January he approved a 648-character text and had to approve a shorter one). For another kind of entry, look up its limits before writing.
- Upload the pictures after his yes, just before publishing, never the evening before (pictures about 13 hours old were flagged and had to be uploaded again). Then read the saved draft back before it is published.
- Before he is asked to drop a film into YouTube Studio: send the package step keeper, take the `upload` ticket, settle the channel with him and the title through `title-formulas`. That day the ticket was missing and he had to accept it afterwards.

**M12. Close.** Revisions use **P13** (`used JOB P13 --swap "[PASTE THE CLIENT'S MESSAGE]=>their message"`), which reopens M9 to M12 so the new film is checked and reviewed again: numbered list of changes, only those components, a still of EVERY scene changed since his last yes, all in one picture and one message, his yes (step R1 in the step-guard log), then the render. In that same message put every rule the change bends, so he is asked once (28 Dec 2026: he was asked three times). Know which rules bend by running the job's check scripts on the changed page first, reading time and layout at least: on 1 January 2027 he was told it "bends no new rules" before the script had run, it was wrong, and he had to be asked again. Say also what the change takes away: that day the reworded first line no longer said who was speaking, and he heard it only with the finished film. A new version also makes old ticks untrue: in the step-guard log set R1 back to waiting before the new stills are made (the render ticket asks for R1, so an old yes could let a render through), and M9 to M12 and the steps of video-qc-before-send before the render; tick them again only with his new yes and with reports about the new file (the video-qc steps were missed twice that evening). Two rounds are included. Ask in writing for portfolio permission. Save references and lessons.

## Money
Before P08, P10, P10b, P11: read the Higgsfield balance, estimate the cost, say it in dollars, wait for the owner's yes. The video uses Higgsfield, so Higgsfield is the default here. If credits are short or a take fails twice, show the kie.ai price beside it and let him choose; note the change in the job log. Failed takes: `higgsfield-film-take-check`.

## Where it runs
Client files are confidential. They live in the PRIVATE repo `cryptoB77/design-studio` under `client-jobs/<slug>/`, never in the public lemo-renders repo, and no render runs on GitHub's machines. Films for our own channels and products are not confidential: they can be built in a cloud session on `lemo-renders`, which holds a copy of this skill. Short 2D films render in the chat workspace; longer ones in a Claude Code cloud session on `design-studio` (use `cloud-code-handoff`); Blender on a rented GPU priced first (`cloud-gpu-blender-render`). Model: Opus 5.6, high effort (what he uses on screen).

## Skills that help inside a step (they never replace his prompts)
- Code: `gsap-skills`, `hyperframes-core`, `threejs-skills`; Blender: `blender-3d`.
- Camera: `camera-moves`, `shot-director`. Sound: `listen` (find the beats), `music-beat-sync`, `sound-from-motion`.
- Image and video prompts: `prompt-craft-library-rules`. Final watch: `video-qc-before-send`.
- Winning the job: `upwork-job-scan`. Static designs: `design-studio-lockstep`.
- When a helper disagrees with motion-rules.md, motion-rules.md wins. Known clash: `launch-motion` keeps everything drifting and overshoots by default; his rules hold still for 72 frames after a scene settles and allow overshoot only when asked (P04 asks for it, on cards).

## What to know about the video
- The video shows the rooms made with Higgsfield. The questions section of his guide page (read 27 Dec 2026) says the rooms, glass and particles in the finished film are Blender scenes that Claude built through scripts. Prompts 10 to 12 alone give depth, not that film. Say so before promising it.
- 24-hour delivery and $1,500 are his figures, not ours. Quote a date we have proven.
- If a client asks, we animate in code with AI tools.