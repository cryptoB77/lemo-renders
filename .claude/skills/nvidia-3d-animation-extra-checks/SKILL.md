---
name: "nvidia-3d-animation-extra-checks"
description: "Use together with nvidia-3d-animation at Stage 8 (and its trailer Shorts) for the measured checks borrowed from the Rick's Clips kit: numbered RULES.md, alike-frame test, near-white, freeze, loop end, render cost first, known-errors table."
---

# Extra checks for Nvidia 3D Animation (borrowed from Rick's Clips / cartoon-shorts-kit, 2026-12-19)

The `nvidia-3d-animation` skill is a plugin skill, so it cannot be edited from a card. This small skill sits beside it. Load it in the same turn as `nvidia-3d-animation` whenever Claude Code does Stage 8, and again for trailer Shorts. It adds checks; it never replaces the skill's own steps, order or owner rules (owner rules win).

## Where Claude Code runs (2026-12-20)
- Default: a Claude Code cloud session on the public repo `cryptoB77/lemo-renders` (4 cores, 16 GB, Opus 5.5; Fable 5.2 only for the quality gates and independent reviews). The Mac is the fallback. Follow the skill `cloud-code-handoff`: cloud preflight first, `NODE_USE_ENV_PROXY=1` before any Node download, state pushed after every gate, an automatic HANDOFF block after every step.
- The repo holds a copy of `nvidia-3d-animation` under `.claude/skills/` (engine 7 MB, no `quality-bar/` frames) so `install.sh` works there. Load both skills in the same turn.
- Hosts the environment must allow: commons.wikimedia.org, upload.wikimedia.org, tempfile.aiquickdraw.com, api.kie.ai (Kie key = network secret, never in a prompt). Voice, music and Kie images are preferably made in the web chat and committed with their sha256.
- Deliver the MP4 and thumbnails with `push_video_github.sh` to a branch (100 MB per file limit, the repo is public), then merge the cloud branch into `main`.

## How to use
1. At Step 0, create `02-videos/<slug>/RULES.md`. **Every note the owner gives becomes a numbered rule there.** A rule that can be measured also becomes a PASS/FAIL line in the video's check script (extend `rulecheck.py` output, do not rewrite the tool).
2. Run the checks below on the QA stills (step 6 of Stage 8) and again on the final file (step 10). Any FAIL is fixed before anything is sent. Show the results as one table: check, result, evidence.
3. **One builds, one judges:** the final check is read by a separate reviewer agent that did not build the film, at most 2 rounds. Never send the file before the reviewer has finished.

## The checks
| # | Check | Long 16:9 | Trailer Short 9:16 |
|---|---|---|---|
| 1 | Alike-frame test: take 1 frame per second, compare neighbours; a run of alike frames fails | no run of 8 s or more (the skill's own rule is a visual change every 3-8 s) | no run of 2.5 s or more |
| 2 | Near-white frame: more than 35 % near-white pixels | FAIL | FAIL |
| 3 | Black stretch of 0.4 s or more | FAIL | FAIL |
| 4 | Freeze: an identical picture for 1 s or more, unless listed as a planned beat in the run's meta file | FAIL | FAIL |
| 5 | Frozen-frame share (still frames over total) | report it | at most 8 % |
| 6 | Loop end: last frame compared with the first; the last sentence repeats a noun from the hook | not required | required for Shorts that loop |
| 7 | Contacts from numbers: anything laid on a surface sits at least 4 cm above it; hand contacts follow the real object shape | yes | yes |

Camera numbers for Shorts only: at least 16 frames between framings, no more than 2 degrees of turn per frame, at most 10-12 cuts per 60 s.

## Process rules
- **Render cost first:** render 10 frames, multiply, and tell the owner the total time in one line BEFORE the full render (the skill's chunked render already reports per chunk; this gives the number up front).
- **Flicker scan on a test render without captions or counters** (they change on every word and would count as pops). Intended events go into the meta file as planned.
- **Known-errors table:** keep `references/known-errors.md` in the working folder as symptom -> cause -> fix. Add one row for every mistake class found in a film, and fix the whole class in every later video.
- Never run a real render as a detached background job; run it in the foreground in resumable chunks.

## Honest limits
The thresholds come from a 60 s vertical cartoon kit; the long-form values above are my adaptation, not measured on a Drawn to Tech film yet. Treat them as a starting point and adjust after video 2.