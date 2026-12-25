---
name: in-the-eyes-of
description: Use for any video in the series "The world through the eyes of a [animal]" (first-person animal nature films built in Blender by code), its idea bank, or a pasted in-the-eyes-of handoff or handback prompt.
---
# In the Eyes Of

First-person animal films, all code (no downloaded models, photos or video AI), from the owner's WILD Guide.
The camera is the animal's head. Channel slot: Sakina (nothing on it is renamed or deleted without the owner's word).
Format now: vertical Short, 1080x1920, 30 fps, 30-60 s. Every scene is also framed for 16:9 (longs later).
Honest limits: the guide's own 30 s squirrel film took 10+ hours of Claude at highest effort; CPU render speed for a
full forest is unknown until gate C14 measures it.

## Lockstep (never skip)
- Gates: `lockstep/setup.steps.json` (once) and `lockstep/episode.steps.json` (every episode). Tool:
  `python3 -I tools/lockstep.py setup|episode init|next|mark|waive|table RUN`. RUN = `animal-pov/runs/setup` or
  `animal-pov/runs/ep01`. `mark` is refused while an earlier gate is open.
- One gate at a time; every reply that closes a gate ends with the table.
- Reviewer gates: a separate agent with `references/reviewer.md`, at most 2 rounds, then ask the owner.
- Owner gates: his words in quotes. A skip is only his words, for one episode.

## The prompts run word for word
Before executing a guide prompt: `python3 -I tools/prompts.py use P<n> --run RUN [--fill "bracket=value"]`, then do
exactly what it prints. The gate refuses to close without that log. Never retype, shorten or merge prompts; one per step.
| Prompt | Gate | Note |
|---|---|---|
| P1 connection test | S2 | "my open Blender scene" = the headless scene the session creates |
| P9 read the squirrel code | S3 | clone github.com/Zambrini/squirrel-view-opus-5-6 into a new empty folder, read only, never run it; --fill "fox=<next animal>" |
| P8 episode writer | E2 | --fill "number=1"; it runs for episode 1 too, so the first 8 s come from its shot list |
| P2 first 8 seconds | C2a-C2e | five stills in the order the prompt says; --fill squirrel, hollow, branch, leaves, acorn |
| P3, P4, P5 | C4, C5, C6 | one at a time, check the still after each |
| P6 full render | C15 | Shorts: add --vertical (the only allowed wording change); longs: unchanged |
| P7 sound | C16 | |
**Animal note.** P2 and P7 say "furry paws", "claws on bark", "leaves on the landing". For another animal, keep the
prompt as it is and write one note AFTER it in RUN/animal-note.md (for example "paws = front flippers; claws on bark =
flippers on sand"). Show the note with the shot list at E5.
Parked: the guide's home walkthrough, product film and client message are kept in the private repo
(automated-channels, `ideas/wild-guide-client-work/`), for a possible Upwork offer. Not part of this skill.

## Where the work happens
Web chat: E1-E7 and A1-A4. Claude Code cloud session on cryptoB77/lemo-renders (newest Opus; Fable 5.2 at C2, C7,
C12, C17): S1-S4, C1-C18. GitHub runners: every film render. The owner's Mac (Intel, macOS 12) cannot run Blender 5.1.
Follow `cloud-code-handoff`: preflight first, push after every gate, a HANDOFF block after every step, questions in
`animal-pov/QUESTIONS.md`, answers in `ANSWERS.md` ("check" / "go"). Voice, images and paid calls: none needed.

## Build rules (Claude Code)
- Install: `pip install bpy` (5.1 or newer). Film code lives in `films/<slug>/`: copy `templates/scene.py` unchanged,
  write `build.py` with `setup(W, H, SAMPLES)` and `frame(f)`; the same frame number always draws the same picture.
- Stills only until C3 (yes to stills). Then small film only until C13. Full size only after C13.
- Stills: 540x960 and 960x540 of the same moment. Commit before every big change (the guide's "work on a copy").
- Open mid-movement (mid-leap, mid-run), not on a still view out of a hole: the biggest swipe risk.
- No floor of repeated instances that reads as a pattern; no text on screen.

## Rendering (free first)
Push the film folder to the branch and merge to main, then:
`gh workflow run render-eyes.yml -R cryptoB77/lemo-renders -f film=<slug> -f frames=<n> -f width=540 -f height=960 -f samples=16`
- C10 small film: 540x960, 16 samples. C14: time 2 full-size frames (frames=2, shards=1, 1080x1920, intended samples),
  state seconds per frame, total hours and hours per slice (frames / 20).
- C15: full size, only after C13. A failed run is resumed with `-f resume_run=<id>` and the same shards; frames are
  kept 5 days. Change the scene code: never resume old frames.
- Fetch: `gh release download render-<id> -R cryptoB77/lemo-renders`, check frame count and a looked-at frame, only
  then `gh release delete render-<id> --cleanup-tag -y`.
- **GPU later:** if a slice is estimated over 5 hours, or the owner says it is too slow, use `cloud-gpu-blender-render`:
  time it, quote dollars (provider, GPU, hourly price, hours, total), wait for his yes, stop the rental after.

## Story, safety, money
- Each episode: its own place, goal and ending (log in `animal-pov/series-log.md`). A new animal in the same clip is
  not enough. Check the fact before writing it. Search YouTube before rating an idea.
- Realistic film: "AI use" switch ON at upload. Re-check YPP rules at A3.
- Title, description, tags, hashtags, filename: main keyword early; main title + 2-3 fallbacks. Description says nothing
  about "AI voice" (there is none). Sound is made by code; no music.
- Longs (16:9, 8-10 min, one connected story, not stitched Shorts): first one after 8 episodes if at least 2 beat 60%
  stayed-to-watch; if none do, stop the series. Vertical watch time does not count toward the watch hours.
- Idea bank: private repo, `ideas/in-the-eyes-of/idea-bank.md`. Never publish the unused list.
- Publishing: only with the owner's go, through `youtube-studio-upload`.

## Handoff (E7) and handback (C18)
The handoff is one code block, nothing attached: "Use the in-the-eyes-of skill, CLAUDE CODE part. Branch, run folder,
next gate, model, animal, shot list with lengths, sounds, fact, bracket fills, animal note, style pick, budget $0
(free runners), owner words on record." The handback for a new web chat lists: film file, frame count, .srt, covers,
reviewer report, fact and sources, and "start at A1".
