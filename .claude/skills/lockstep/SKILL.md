---
name: "lockstep"
description: "Use together with ANY bible skill: runs it step by step with a gate. Applies to channel-system, niche-flip, script-reverse-engineer, visual-production-system, lemo-opuscar, music-beat-sync, video-qc-before-send and the other listed skills."
---

# Lockstep (owner rule 2026-12-05)

Lockstep is how a skill that must be followed like a bible is actually followed. The owner decided it covers: channel-system, niche-flip, script-reverse-engineer, visual-production-system, lemo-opuscar, music-beat-sync, video-qc-before-send, youtube-video-package, originality-opinion-procedure, channel-monetization-strategy, shorts-retention, hook-selector (steps H0-H6 in lockstep/hook-selector.steps.json, listed in the long, short and trailer-short jobs), storytelling (steps S1-S9 in lockstep/storytelling.steps.json, same three jobs, before hook-selector), n8n-workflow-release, on-purpose-style, the Open Case / Before the Billions / First Paycheck Club post-production and style skills, ai-drama-filmmaking, design-studio-lockstep (every design job, video or not; its own gates.md table is the run log when the automation repo is not attached), ttpov-ai-vlog (step list s1-s13 in lockstep/ttpov-ai-vlog.steps.json, reviewer gates at s5, s7, s11) and every other channel-specific production skill. Any skill that needs the same treatment gets added to this list on the owner's word.

## The 6 steps
1. **Gate script + run log.** Tool: `tools/lockstep.py` in the private repo `cryptoB77/automated-channels`; step lists in `lockstep/<skill>.steps.json` (curated for channel-system, niche-flip, visual-production-system, lemo-opuscar, on-purpose-style; the rest are DRAFTS extracted from the skill text: review and correct them the first time each skill is used). One run log per video or channel, kept next to it (`lockstep-log.json`). Before starting a stage: `python3 -I tools/lockstep.py check LOG SKILL`. A FAIL means the next stage is BLOCKED. A step is recorded with `mark LOG SKILL STEP --evidence <existing non-empty file or a real note>`; a file name that does not exist is not evidence.
2. **No checklist table, no stage.** Every stage result is shown to the owner with the checklist table the script prints (every step done with its evidence, or waiting with the dollar price of what is missing). A result without the table is rejected and redone.
3. **Independent reviewer at the big gates.** Visual DNA, Style Bible (incl. art direction + swap test), script (G5) and final audit (V11): a separate reviewer agent that has not seen the work gets only the skill text and the evidence files and reports missing or contradicting steps. One reviewer per deliverable, short brief. When the deliverable is a PLAN (a Claude Code handoff prompt, a STYLE-PLAN, a workflow or pipeline change plan), the reviewer works from the `plan-critique-skills` format: graded findings, each CONFIRMED with evidence or UNVERIFIED with what could not be checked.
4. **Reload after any restart or compaction.** The first action after a new chat or a compaction is to load every skill the job touches and say in the first line which were reloaded, then run `check`.
5. **Model check.** If the job needs a stronger model than Sonnet 5.5 medium (long multi-skill orchestration, full niche-flip), say so before starting.
7. **Prompt chain (owner rule 2026-12-05).** The three system prompts run in order and hand results forward. Before each prompt, check its input list (`lockstep/promptN-inputs.steps.json`); a MISSING input stops the run until Bassem supplies it or explicitly skips it. After each prompt, check its handover list (`promptN-handover`). Full lists in `channel-system`, section PROMPT CHAIN.
6. **Short numbered prompts with an output template.** Each stage runs as its skill's numbered prompt, produces the output the skill specifies, then the table. Never from memory, never a shortcut.

## Preflight, so no skill is ever skipped (owner rule 2026-12-14, after the trailer Shorts were built without the Shorts and QC step lists being run)
- ROOT CAUSE: the gate only fires if someone runs it, and the step lists for shorts-retention, originality-opinion-procedure and music-beat-sync were stale DRAFTS with no trailer rules, so even a run would have passed what was missing.
- FIRST ACTION of every video, Short, channel or workflow job, in any chat: load every skill the job touches, then `python3 -I tools/lockstep.py preflight JOB LOG` (JOB = trailer-short, short, long, new-channel or workflow from lockstep/jobs.json). It checks EVERY skill of the job at once and prints the open steps; show them in the first reply. The same command runs before every stage change, every Claude Code handoff, every package and every send.
- Every Claude Code handoff prompt is linted before it is given: `python3 -I tools/handoff_lint.py JOB FILE` (trailer-short, long, fix-round) must PASS. The prompt itself carries a LOCKSTEP block: preflight at the start, mark each step with evidence, final table at the end.
- A step is marked only with real evidence or 'WAIVED by Bassem <date> (quote)'. Step lists are CURATED, never left as DRAFT: when a skill gains a rule, the same turn adds it to lockstep/<skill>.steps.json; a DRAFT list is curated before its first use.
- Job types and their skills live in lockstep/jobs.json: when a new skill joins a job, add it there.

## Step guard and step keeper (owner 2026-12-25, every procedural skill, every channel)
Why: on the Double Take crow Short two steps were skipped although the lists existed. Nothing stood between the maker and the paid call, 67 of 172 steps had no gate, and the maker marked its own work. Tools in the repo: tools/step_guard.py, tools/step_keeper_brief.md, lockstep/actions.json.
1. TICKET. Before any paid or irreversible action (image, voice-sample, voice, music, video-clip, render, handoff, package, upload) run `python3 -I tools/step_guard.py ticket LOG ACTION` and show its line in the reply. NO TICKET means stop, also when the call goes through a connector. Automatic locks do not run in web chats (tested), so the visible ticket line is the owner's proof.
2. SKILLS READ. Record each one with `step_guard.py loaded LOG SKILL`. After 12 hours, a compaction or a change to the skill it must be read again.
3. STEP KEEPER. At the end of the script, plan and package stages run `step_guard.py sheet LOG STAGE`, then send one separate agent with tools/step_keeper_brief.md. Its only job is missed, late or half-done steps. The maker never edits its report. WEAK, MISSED or an unlisted step blocks the next ticket.
4. EXACT PROMPTS. A prompt whose wording is fixed is saved to a file as used and checked with `step_guard.py exact LOG SKILL N FILE`.
5. EVERY PROCEDURAL SKILL (owner 2026-12-25: "a new ticketing system applied to all of our skills that need that"). `step_guard.py loaded LOG SKILL` ties a skill to the job; if the skill is new or changed, its step list is built from its own words at that moment, and its steps must be done before the ticket. A job that is not a video (drama, n8n workflow, job application) opens with `step_guard.py start LOG SKILL...` and uses the action send or submit. `step_guard.py coverage` shows any skill still missing. Tool manuals that need no list are named in lockstep/reference-skills.json. No list means no ticket. Steps the keeper finds in no list are added the same turn. The keeper also reads the never and always lines of each skill and reports broken ones as BROKEN; that blocks the ticket too.
6. Late steps cannot be made on time any more: do them now, and only the owner's own words accept the lateness.

## Locks on every video, every channel (owner 2026-12-24)
These apply to all videos on all channels made with Claude (longs, Shorts, trailers). They are enforced in the repo cryptoB77/automated-channels (lockstep/gates.json).
1. The first reply on a new video shows `lockstep.py preflight JOB LOG` before any script work.
2. A script or voice file reaches the owner ONLY as `<name>-CHECKED.txt`, written by `python3 -I tools/release_narration.py LOG script.txt`. Never paste or send it any other way. A file without -CHECKED is not to be voiced.
3. `lockstep.py gate pre-render LOG` must PASS before any render. The evidence-board engine enforces it; for other engines run it by hand and put its PASS line in the Claude Code handoff (handoff_lint requires it).
4. `lockstep.py gate pre-package LOG` must PASS before any package.
5. Every documentary long uses all four elements of the long template: peak cold open plus reset line, plant and payoff, call to action on a cliffhanger near 37%, comment-sourced topic plus who's-next question (tools/template_gate.py, step R3b). Drama keeps its own structure bible.
6. A step is skipped only with `lockstep.py waive LOG SKILL STEP --quote "his words"`, for that one video, shown as SKIPPED. Never suggest a skip.
7. A new standing rule or template goes into a step list AND gates.json in the same turn he approves it. A rule that lives only in notes is not enforced.
If the repo cannot be attached, say so and do not hand over a script file.

## Order rule (owner 2026-12-15)
For every video the script gate is finished BEFORE any style pick or visual plan: all script-reverse-engineer steps R1-R6 marked with evidence, the independent reviewer's report read and its fixes applied, channel-system G5 passed. Preflight lists style work (lemo-opuscar, visual-production-system) as BLOCKED until then. Each independent reviewer's report is awaited before the next stage starts, never skipped or run in parallel with the next stage.

## Pattern to lesson: prompt at once (owner rule 2026-12-26, all work, any chat)
Applies to every kind of work: renders, fix rounds, scripts, packaging, uploads, workflows, handoffs, job applications.
1. TRIGGER: the same kind of error, fix, workaround or owner correction shows up a second time, or a written lesson failed to stop a repeat.
2. PROMPT AT ONCE, in the same reply, without waiting for the job to end: one line each for what happened (both times), which skill changes and the exact edit, then the propose_skills card (or a whole .skill file if other files change). Work carries on while he decides.
3. Prefer a gate or a step over a note: when the rule can be checked, add the check or the step-list line, and say so if the repo is not attached and it is still only a note.
4. After he saves it, update the lemo-renders copy in the same turn. Never edit a skill without his yes.
5. Look back at the end of every fix round and every handoff: name any pattern found, or say there was none.

## After each video: upgrade review (owner rule 2026-12-11)
When a video is done (sent and approved, or published), before closing the job, Claude writes a short list of what should change for next time, taken from the evidence of this video: the QC and reviewer files, the owner's notes, every fix round, anything done by hand, any step that was slow or costly. Each item is one line: what happened, which skill or script it would change, the exact edit, and the benefit in time or dollars. Rank them. Claude does NOT edit any skill on its own: the owner reads the list and picks which upgrades go in. For each one he picks, Claude shows the propose_skills card in the same reply (a whole .skill file if other files change; never a chat patch). Items he does not pick are dropped, not carried forward. If nothing needs upgrading, the list says so in one line.

## Gate honesty (owner rule 2026-12-26, from the Cadaver Synod long: 12 gates, 4 of them blind at some point)
A gate is evidence only if it can fail. Every free check, script or reviewer step follows these rules:
1. FALSIFY FIRST: before a new gate is trusted, run it on a deliberately broken copy and show it FAILS (and passes on the fixed one). Record both runs.
2. PRINT WHAT IT SAW: every gate prints how many items it examined (calls matched, frames read, shots checked) and REFUSES TO PASS when that number is zero. A gate that reports 'floating props: 0' after matching 0 of 236 calls is a blind pass. Re-check this every time the code or a function signature the gate parses changes (5-argument K(), dead() instead of P(), an extra anim() argument each broke a gate silently).
3. CALIBRATE AGAINST MEASURED GROUND TRUTH: a model of a measurement (for example camera speed from keyframes) must reproduce the real measurement on a known clip within a stated tolerance, or it is used only for ranking and says so above its own numbers.
4. A MEASURED NULL RESULT IS A RESULT: when a metric does not separate the good clip from the bad one (near-duplicate frames, still time, framing changes per minute), record it as a null result and stop using it as a pass condition.
5. CHECK A THEORY AGAINST THE FRAMES BEFORE REPORTING IT: a plausible mechanism is not a cause until a render or a measurement reproduces it. Retract wrong diagnoses plainly.
6. WIRING CHECK: a stage is done only when its effect is visible in the FINAL render (a costume pass imported only by the cast sheet was never in the film; the corpse was still in the old outfit). Look at the finished frames, not at the code.
7. THE REVIEWER LOOKS AT THE FINISHED FILE: a review of stills does not review the video. 'It is replaced at the splice step' is not a defence until the splice has been run.
8. NEVER DESCRIBE A SHOT AS BUILT FROM THE PLAN: say what the frames show. Three stills (start, middle, end) are the evidence for any action shot.
9. VARIETY IS NOT SPEED, AND COLOUR IS NOT CONTENT: measure the distribution (median, 25th and 90th percentile) of what you claim; a spike inside a still shot does not make a moving shot; whole-frame colour histograms are driven by the SET, so recolouring the cast does not change a cut detector.
10. ENGINE OR LOCKED-FILE EDITS need the owner's yes, a backup outside the project first, and an exact-zero pixel proof on every existing frame the edit should not touch.
11. A FIX IS ONLY FIXED IN THE FINISHED FILE: before any 'fixed' or 'built' claim, print the finished clip's file time next to the file times of everything changed for it (the clip must be newer), and pull the proof frames from that clip file, not from separate stills. No rebuilt clip means the item stays open. (2026-12-26, Cadaver r2f: two fixes were reported while the only 60-second clip was older than both.)
12. A JOIN IS PROVEN BY DECODING EVERY FRAME: when clips are joined without re-encoding, match the encoder settings too (not only size, colour format and range), then decode the whole finished file and count the frames. Packet count and duration can read complete while playback stops partway. A measuring tool that reads fewer frames than expected must abort. (2026-12-26, Cadaver: a joined clip reported 1800 frames and stopped at 872.)

## Plan-vs-build audit (owner rule 2026-12-15, after the Amelia film shipped for review with the intro, the library supporting styles and the zooms never built, while the Style pick block listed them)
- ROOT CAUSE: a style plan was written, then the build drifted to the spine alone; nothing compared the plan with the finished film, and a plan row could be called done without a picture.
- STYLE-PLAN table: one row per planned thing (intro, each supporting style with its narration window, each zoom, print resolution), status NOT BUILT / BUILT. A row becomes BUILT only with an evidence path (a frame or a clip that exists). The film is not finished, packaged or sent while any MUST row is NOT BUILT.
- INSERT-FIRST ORDER: every library insert is built and looked at as a short standalone clip BEFORE it is cut into the film or any long render starts. Inserts that fail the look are fixed while they are 60 seconds long, not after a 95-minute render.
- RELOAD BLOCK: the first action after any restart or compaction is to read the STYLE-PLAN table and say which rows are open.
- INDEPENDENT REVIEWER (reviewer agent that has not seen the work) checks the table row by row against the files and the final video, before anything is sent. The Style pick block may name only styles that were built.
- Never stop a build to ask a question that is not blocking: ask it in the same reply as the next piece of work.

## Standing quality rules (from the On Purpose video 1 review)
- Visual DNA is a visual prompt: always watch the reference's visuals (vidIQ video_watch or the owner's link), never only its script; the owner reviews it before any Style Bible or style pick.
- Art direction (characters, objects, places, motion rules) is mandatory in every Style Bible; nothing proceeds without it.
- The channel swap test is run before a style is approved.
- Music and beat sync are Claude's responsibility, with movie-trailer and motion-graphics-commercial pacing, never documentary pacing.
- Character locks, location locks and the continuity log exist BEFORE animation starts.
- The final audit includes the main objective: is it worth watching, and does it serve the channel goal. A film that is mostly numbers, cards or text on screen fails.
- Stand by your own choices (for example code-drawn) and deliver something presentable. Lemo styles are templates chosen for visual appeal and engagement, never stripped to a bare grammar.
- Topic test (channel-system G2) needs search demand and a 3x+ outlier on the EXACT subject plus the 'still early?' check before any script work.