---
name: cloud-code-handoff
description: "Use for EVERY video skill that has a Claude Code part (ricks-clips, nvidia-3d-animation, stickman-story-studio, the lockopia, miko, doomperk, zack-d, zelva, geoglobetales skills and any later one): where Claude Code runs, which model, the cloud preflight, and the automatic handoff block that ends every step."
---

# Cloud-first Claude Code + automatic handoff (owner rule, 2026-12-20)

Default: a Claude Code cloud session on the public repo cryptoB77/lemo-renders (4 cores, 16 GB, Node 22, Chrome, ffmpeg), Opus 5.5; Fable 5.2 only for quality gates (set or still, animation, independent reviews). The Mac is the fallback.

1. **Preflight first:** `bash tools/cloud_preflight.sh` (hosts, WebGL, install, selftest). `dl.polyhaven.org` must be in the environment's Allowed domains. Export `NODE_USE_ENV_PROXY=1` before any Node download (proxy variables cannot be saved as environment variables).
2. **Skills live in the repo:** a cloud session only sees `.claude/skills/` of its repo. Cloud sessions push to `claude/...` branches: merge into `main` after each step.
3. **Voice, music, images** are made in the web chat and committed with their sha256; the cloud session verifies and uses them.
4. **Render time is unknown until measured** (30 frames at full size): then choose cloud, GitHub Actions shards or the Mac.
5. **Automatic HANDOFF after every step:** push the state first (print the commit hash), then print ONE paste block: `HANDOFF <slug> step <done> -> <next>`, repo, branch, commit, skill and part, model (and why), done with evidence paths, next gate, budget left, do-not-touch list, open risks, the owner's quoted words with gate and date, files to read first. Say where to paste it. Push after every gate: a cloud session can end at any time.
6. One stage per reply with the checklist table, independent reviewer at big gates, price every spend in dollars first, nothing published or uploaded automatically, never send a video before the last reviewer has finished.
7. **Questions go through GitHub, not question cards (proven 2026-12-23).** The session picks camera and framing choices itself (its recommended option) and lists each in its report. It still asks about changes to closed or approved work, anything that costs money, and waiving or raising a rule. To ask: write question, options and recommendation to `<skill folder>/QUESTIONS.md`, commit and push it with the stills it refers to, stop and say "question waiting". The owner types "check" in the web chat, which reads the questions, looks at the stills and review report, and gives its picks. Only after the owner's yes does the web chat push `ANSWERS.md`. The owner then types "go" here: pull and read `ANSWERS.md`. An answer approves only the changes it names.
