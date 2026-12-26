---
name: "web-code-file-loop"
description: "Use whenever a web chat must read or answer a Claude Code chat on the owner's Mac or cloud: the check/go file loop through the shared folder or repo. Never screen control."
---

# Web chat <-> Claude Code file loop (owner rule 2026-12-24)

The owner does not want to copy and paste between the web chat and a Claude Code chat. The working method, proven on Rick's Clips (GitHub branch) and set up for the Cadaver Synod long (Mac folder), is a FILE LOOP. It is the only route. Do not try to watch the Claude Code chat with computer use: tested 2026-12-24, the device lists the Claude app but refuses to grant it, even with computer use on and macOS permissions set, and Claude in Chrome is blocked on claude.ai. Do not spend the owner's time on settings, restarts or macOS permissions for this.

## The cycle
1. Claude Code stops and writes `LOOP/QUESTIONS.md`, then ends its message with: "Written to LOOP/QUESTIONS.md. Tell the web chat: check."
2. The owner types **check** in the web chat.
3. The web chat reads QUESTIONS.md and every file it points to, verifies the evidence itself (stills, logs, reports, hashes), and writes `LOOP/ANSWERS.md`. It tells the owner in one or two lines what to type: **go**.
4. The owner types **go** in Claude Code. Claude Code reads ANSWERS.md first, says in one line what it read, and continues. What the owner types in Claude Code wins over the file.

## Where the files live
- Mac folder connected to the web chat (device folder, for example `Downloads/<project>/<film>/LOOP/`): read with device_list_dir and device_stage_files, write with device_commit_files. The folder is connected per web chat: in a NEW web chat the owner adds it again from the + menu (Add folder).
- Cloud Claude Code session: a branch of the repo (for example `shorts/<slug>/QUESTIONS.md` and `ANSWERS.md` on `ricks-cloud-<branch>` in cryptoB77/lemo-renders). The web chat fetches with git, answers in a git worktree, and pushes with `git push origin HEAD:<branch>` (push access through add_repo).

## What QUESTIONS.md must hold
Date and time (Cairo); Claude Code's own latest messages VERBATIM (never a summary, so nothing is lost between the two chats); the exact question or decision with options and its recommendation; status of any running job (workflow link, finished or not, measured numbers); blockers; paths of files the web chat should read. Previous versions are kept in `LOOP/history/QUESTIONS-<YYYYMMDD-HHMM>.md`. No keys or secrets in any LOOP file; pictures stay in the folder.

## Rules for the web chat
- Ask for "check" only when the owner types it; never poll.
- Never start a render or any paid step from an answer file; the owner's own "go" in the right chat is the only start. Two separate "go"s for the push-plus-test step and the full render stay as agreed.
- Verify before answering: open the stills and the report yourself, compare the report's claims with the files (a claim is not evidence).
- ANSWERS.md is short and numbered: the decision, the exact change wanted, what not to touch, and the next gate.
- If QUESTIONS.md is missing or old, tell the owner and give the Claude Code setup prompt below; do not guess.

## Setup prompt for Claude Code (give it in full, once per project)
```
From now on, use a file loop with my web chat. This is a communication change only. Do NOT start, stop or change any render, push, Actions run or lockstep step because of this message.
1. Create the folder <project>/LOOP/ if it does not exist.
2. Right now, write <project>/LOOP/QUESTIONS.md containing, in this order: the date and time (Cairo time); VERBATIM, word for word, every message you wrote to me since <the last prompt the web chat gave> (do not summarise or shorten them), under the heading "My messages since the last prompt"; the exact question or decision you are waiting on me for, in plain words, with the options you see and your recommendation; the status of any running test or job (run link, started or not, finished or not, measured numbers); anything else you are blocked on; the paths of any files my web chat should read.
3. From now on, every time you stop and wait for me (a question, a decision, a finished stage, a report), first overwrite <project>/LOOP/QUESTIONS.md in the same format (latest messages verbatim under "My latest messages"), and keep the previous version as <project>/LOOP/history/QUESTIONS-<YYYYMMDD-HHMM>.md. Then end your message with: "Written to <project>/LOOP/QUESTIONS.md. Tell the web chat: check."
4. When I type "go" in this chat, first read <project>/LOOP/ANSWERS.md if it exists. The web chat writes my answers there. Treat it as my instructions for that step, and tell me in one line what you read from it. If I type something else here, what I type here wins.
5. Never write API keys or secrets into LOOP files. Pictures go in the folder, not inside the file.
6. Reply to me with only: the path of the QUESTIONS.md you wrote, and its first 10 lines.
```

## Lessons from the Cadaver Synod long (2026-12-24 to 26), 12 rounds of this loop
- ANSWERS FILE NAMES: when a round's answers differ from the last one, write a NEW file (`ANSWERS-r2b.md`, `-r2c.md` ...) instead of overwriting, and give the owner ONE complete prompt that names the read order (newest first, then the older ones). The newest wins where they differ; older files stay the master list for items the new one does not change. Never leave the owner guessing which file counts.
- BIG FILES: `device_stage_files` times out (wall-clock) by upload speed, not only by size. Measured 2026-12-26: a 172 MB zip and its 50 MB parts timed out; a 15 MB part passed. Keep any file to be staged under about 15 MB, and check large files on the Mac instead (one Terminal line that writes a small result file, then stage that). A finished video is not staged: tell the owner the exact Mac folder path to open it, and review it through frame sheets (1 frame per second, full-size tiles) that Claude Code writes into LOOP/.
- THE STOP DISCIPLINE THAT WORKED: Claude Code stops at named stops (STOP 1, 1b, 1c, 2), not after every step; each stop file holds measured numbers, evidence paths, honest failures and the questions that need the owner. Put in every ANSWERS file: the decisions quoted from the owner, the order of work, the next stop, and a short Do-not list (what stays locked).
- CLAUDE CODE MAY STOP AND REFUSE: it stopped correctly when a rule blocked it (a locked engine file, a failed calibration, a safety script that assumed another machine). Answer the blocker, never push it to proceed; prefer the route with no change to locked files.
- VERIFY, DO NOT TRUST: open the stills yourself; check pixel proofs and counts; a reviewer's report beats a builder's summary. Things Claude Code reported that were wrong and caught only by checking: a gate that passed by matching 0 of 236 calls, a costume pass never wired into the film, replacement shots described as built that were empty, a diagnosis never checked against the frames. Ask for the evidence path every time.
- NEVER SEND A CLIP BEFORE THE REVIEW: the independent reviewer must look at the FINISHED clip (not stills) before the owner sees it; the owner's standing rule.
- DECISIONS THAT NEED THE OWNER, written plainly in the web chat reply (he does not code): engine or lighting file edits, any change to something already approved, any spend. Give pros, cons and a recommendation in two or three lines.
- MEASURE "FEELS SLOW": when the owner says a film feels slow or empty, turn it into numbers first (the benchmark script, per-shot speeds) before planning, and say plainly when a gate cannot certify an absolute number.

## Handoff
Every web-chat handoff (HANDOFF.md) must name this skill, the exact LOOP path or branch, and whether the folder must be re-added in the new web chat, so the loop survives a chat switch.

BACKUP ZIPS IN A HANDOFF: write the restore check as one Mac Terminal line (unzip into a new restore-check/ folder, `shasum -a 256 -c`, counts into restore-check.txt) so nothing large has to be uploaded to a new web chat. The line prints how many files it checked and zero is a FAIL. BEFORE GIVING THE OWNER THE LINE: take every path from the zip's real file list (a zip often unpacks into one top folder, for example `oddly/`), never from memory, and run the same line in the workspace on a small copy with that layout: it must pass on a good copy and FAIL on a broken one. (2026-12-26: an untested line looked one folder too high and checked 0 of 0.) EXPECTED VALUES in a handoff (counts, word totals, durations) are measured from the backed-up files with a command when the handoff is written, and each names its exact file; never write them from memory. (2026-12-26: the handoff gave the raw voice take the finished voice's 507 s; the take is about 545 s.)