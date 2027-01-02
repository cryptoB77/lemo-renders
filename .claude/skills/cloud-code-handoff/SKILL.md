---
name: "cloud-code-handoff"
description: "Use for EVERY video skill that has a Claude Code part: where it runs (cloud session, Opus or Fable), the preflight, and the automatic handoff block after every step."
---

# Cloud-first Claude Code + automatic handoff (owner rule, 2026-12-20)

## Why
The owner's Mac (Intel, macOS 12.7.6) offers only Opus 5 in its Code tab. Claude Code on the web (claude.ai/code) offers Opus 5.5 and Fable 5.2 (he confirmed, 2026-12-20). Better model = better sets, animation and reviews. He plans a bigger Claude plan next month; until then usage is the limit (cloud sessions count toward his plan limits, and Fable costs the most).

## Rule 1: where the Claude Code part runs
- **Default: a Claude Code cloud session** on the repo `cryptoB77/lemo-renders` (PUBLIC by his choice: scripts, voice and videos in it are public; never keys, never a private repo made public).
- **Model:** the newest Opus in the cloud model list by default (Opus 5.6 as of Dec 2026; check the list; this also replaces older Opus 5.5 mentions below). Fable 5.2 only for the gates that decide quality: the set/still, animation, and the independent reviews. Say the model in every handoff, and say when to switch (`/model`). Never ask him to switch for routine steps.
- **The Mac is the fallback** (Node, local render), used when the cloud preflight fails or he says so.
- NO video renders on GitHub-hosted runners (owner 2026-12-26: GitHub terms). Every render before the final is half size. A render the cloud VM cannot finish in one go runs there in resumable pieces ($0); if that is too slow, Modal first (say the estimated cost and the credit left before it starts), then a RunPod pod only after his yes on a price in dollars, closed as soon as the file is downloaded and checked. Set-up: `cloud-gpu-blender-render`.

**Inputs travel through the repo, never as attachments (owner 2026-12-26).** Before giving the hand-off prompt, the web chat pushes every file the video needs (script, voice audio, images, music) to `runs/<slug>/inputs/` on `main` of the public repo `cryptoB77/lemo-renders`, with `SHA256SUMS` (`rm -f SHA256SUMS; find . -type f ! -name SHA256SUMS -exec sha256sum {} + > SHA256SUMS`, run inside that folder), and names the folder on the prompt's INPUTS line. Claude Code runs `git pull`, then `sha256sum -c SHA256SUMS` inside it, and stops if anything is missing. Never ask the owner to attach or drag a file into the Claude Code chat. API keys never go there. A file whose licence forbids redistribution (for example Mixamo) is dragged into the WEB chat, which pushes it to the PRIVATE repo `cryptoB77/automated-channels` under `runs/<slug>/inputs/`; Claude Code adds that repo and fetches only that folder (sparse, blobless clone). Not yet tried by us.

## Rule 2: cloud preflight (first step of every Claude Code part, free)
Before any build, in the cloud session:
1. Required hosts are reachable (npm registry, the kit's asset host, GitHub). If one is refused, name the exact host and stop; the web chat asks him to allow it in the cloud environment. Never a workaround host.
2. Headless Chrome and Node work (the skill's selftest says VERDICT: OK).
3. Time 10 frames and print seconds per frame and the estimated full render. If the estimate is over about 2 hours, plan resumable pieces, then Modal, then a RunPod pod priced in dollars (never GitHub-hosted runners). Say it before building.
4. Connectors do NOT travel to the cloud session unless proven: make voice, images and music in the web chat (where the connectors are), commit them with their sha256, and let the cloud session only verify and use them.
If any check fails: stop, report it in two lines, give the Mac fallback handoff.

## Measured on 2026-12-20 (cloud session, Default environment, preflight PASS)
- Machine: 4 cores, 16 GB memory, about 59 GB disk, Node 22, Python 3.13, ffmpeg and Chrome for Testing present, WebGL OK. All Rick's Clips hosts open once `dl.polyhaven.org` was added to the environment's Allowed domains (it is not on the default list). `remotion.media` and `redirector.gvt1.com` are refused and nothing needed them.
- **Node downloads ignore the proxy.** In a cloud session export `NODE_USE_ENV_PROXY=1` before any Node download (the kit's install.sh and the preflight script now do it when a proxy variable is set). Proxy variables cannot be saved as environment variables (reserved), so the fix lives in the scripts.
- **Skills must live in the repo.** A cloud session sees only `.claude/skills/` of its repo, not the account's skills. Every skill used there is copied to `cryptoB77/lemo-renders/.claude/skills/<name>/` (done for ricks-clips). Cloud sessions push to a `claude/...` branch: merge it into `main` after each step so the next session starts from it.
- **Render time is NOT known.** The selftest estimated 5-7 hours for a 62 s Short, but its formula is a guess (10 frames including start-up). Decide at the real timing gate (30 frames at 1080x1920), then pick: the cloud session in pieces, Modal, a RunPod pod with his yes on the price, or the Mac (never GitHub-hosted runners).
- The preflight script is `tools/cloud_preflight.sh`; its output files are git-ignored.

## Rule 3: automatic handoff after EVERY step
Every reply that finishes a stage (a web gate group, or a Claude Code gate) ends with a HANDOFF block. He never has to ask for it or write one.
1. Push the state first: the working folder, the lockstep log, the reports and the last still/clip, to `story/<slug>/` (or the skill's folder) in the repo. Print the commit hash. Nothing is handed off that is not pushed.
2. Print ONE code block he can paste into a fresh session, with no placeholders and nothing "attached":
```
HANDOFF <slug> step <done> -> <next>
Repo: cryptoB77/lemo-renders, branch <b>, commit <hash>. Folder: <path>.
Skill: <name>, part <WEB|CLAUDE CODE>. Model: <Opus 5.5 | Fable 5.2 | Sonnet 5.5 medium> (reason in 6 words).
Done (evidence paths): <gate -> file>, ...
Next: <gate id and what it must produce>. Budget left: $<x> of $<cap>.
Do not touch: <approved things>. Open risks: <list>.
Owner words on record: "<quote>" (<gate>, <date/time>), ...
Read first: <lockstep log path>, <RULES.md path>.
```
3. The line before it says plainly where to paste it: "Next: paste this in a new Claude Code cloud session (model X)" or "in a new web chat".
4. A cloud session can end at any time, so push after every gate, not only at the end.
5. Owner gates carry his quoted words inside the handoff, so a fresh run never blocks on a gate he already passed.

## Rule 5: questions from the cloud session go through GitHub (proven 2026-12-23)
Whenever the web chat has to read or answer a Claude Code chat, in the cloud or on his Mac, load `web-code-file-loop`: it holds the check/go cycle, what each file must contain and the set-up prompt.

Put these points in the first prompt of every cloud session:
1. No question cards. The session decides camera and framing choices itself (its recommended option) and lists each one in its report. It still asks about changes to closed/approved work, anything that costs money, and waiving or raising a rule.
2. To ask, it writes question, options and recommendation to `<skill folder>/QUESTIONS.md`, commits and pushes it with the stills it refers to, stops and says "question waiting".
3. The owner types "check" in the web chat. The web chat fetches the branch (add the repo with push access), reads the questions, LOOKS at the stills and the reviewer report, and gives one pick per question plus any weak spot it sees.
4. Only after the owner's yes, it writes `ANSWERS.md` with exactly the approved answers and pushes it. An answer approves only the changes it names.
5. The owner types "go" in the cloud session, which pulls and reads `ANSWERS.md`.

Do not try to read the cloud chat with Claude in Chrome: claude.ai is blocked there (tested 2026-12-23).

Before asking the session for a new arrangement of characters ("X in front"), check what the finished animation allows: moving one character can force the rest of the film to be rebuilt.

A web-chat handover carries: the branch, the last commit, whether QUESTIONS.md is unanswered, and what the session is waiting for.

## Rule 6: the repo copy of a skill is updated with the skill (owner rule, 2026-12-26)
Whenever a skill is changed (new .skill file, proposal card or edit in any chat), update `.claude/skills/<name>/` in `cryptoB77/lemo-renders` in the same turn: push the branch and `main`, then compare. A cloud session reads only the repo, so an old copy runs old rules. Public repo: no keys, no other creators' reference frames (`refs/`, `quality-bar/`). Scripts, voice and images of our own videos are OK there (owner 2026-12-26). If the push cannot happen, say so and name the stale skill.

## Rule 7: fix your own picture before anyone reviews it (2026-12-27)
For every code-built still, set, character or animation: render a few frames at the real output shape, LOOK at them beside the approved target or reference, write down the 3 weakest things, fix them, render again. At most 4 rounds; stop earlier when the next three are trivial. List each round's three in the report. Put this in every Claude Code prompt. It never replaces the independent reviewer, the owner gates or the render locks. Source of the idea: a public motion-graphics prompt page; not yet measured by us.

## Rule 4: the existing rules still win
One stage per reply with the checklist table, independent reviewer at big gates, price every spend in dollars first, nothing published or uploaded automatically, never send a video before the last reviewer has finished.