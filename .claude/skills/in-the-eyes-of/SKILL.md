---
name: "in-the-eyes-of"
description: Use for any video in the series "The world through the eyes of a [animal]" (first-person animal nature films built in Blender by code), its idea bank, or a pasted in-the-eyes-of handoff or handback prompt.
---

# In the Eyes Of

First-person animal films, all code (no downloaded models, photos or video AI), from the owner's WILD Guide.
The camera is the animal's head. Channel slot: Sakina (nothing on it is renamed or deleted without the owner's word).
Format (owner 2026-12-26): LONGS (16:9, one connected story), National Geographic from inside the animal, something new
every 30-60 s (goal, danger, setback, chapter). Length is what the story needs with no padding, even under 8 minutes.
Vertical Shorts are trailers for them. Insects are in the series: show how that insect really sees, facts checked (no
kaleidoscope of repeated images). Every scene is also framed for 9:16.
Honest limits: the guide's own 30 s squirrel film took 10+ hours of Claude at highest effort; CPU render speed for a
full forest is unknown until gate C14 measures it.

## Effort and render host (owner 2026-12-26)
- The Claude Code part runs at **max effort**: the guide's squirrel film took over ten hours at the highest setting. He
  types `/effort max` in the session before "go"; it lasts for that session only, so every HANDOFF block says it first.
  Max uses much more of his plan; it does not by itself prove better quality, so the reviews and stills still decide.
- Final films will most likely render on a rented GPU (he tops up at the start of a month). Stills and half-size
  previews stay free. Every rental is priced in dollars and waits for his yes.

## Adopt what is better (owner 2026-12-26)
Compare the public squirrel project's way with ours on stills or clips and keep the better one: paws, fur, lighting,
textures, plants, blur, post, camera path, timing, sound. Our story stays our own. Anything taken from their camera
path, timing or sound is changed enough that the film does not look or sound like theirs.

## HALF SIZE BEFORE FINAL (owner 2026-12-26)
Every clip or film rendered before the final render is half width and half height: 540x960 (long: 960x540), in its own
folder; never resume a half-size run into the full one. Single approval stills and the timed full-size frames at C14 are
not clips. Gates C10 and C15 read the file's size with ffprobe and refuse the wrong one.

## First: the squirrel test (before episode 1)
`lockstep.py test init animal-pov/runs/test-squirrel`: the squirrel, 8 seconds, never published, ending with his
comparison with the online squirrel. That film is 30 seconds and 1920x1080 wide, so T9 and T10 compare look and
movement only, never length or shape. Then episode 1 is the wood duckling unless he says otherwise
(`animal-pov/runs/ep01`, P8 and P2 filled for the duckling).
The test runs the guide's prompts in its order: P2 stills and the owner's yes (T1-T7), then P3, P4, P5 one at a time,
a reviewer and his yes on the look (T7a-T7e), the half-size film (T8), then P7 sound on it (T8b). P1, P9 are done in
S1-S3. P8 and the full-size P6 belong to real episodes; the test stays half size unless he asks.

## Lockstep (never skip)
- Gates: `lockstep/setup.steps.json` (once) and `lockstep/episode.steps.json` (every episode). Tool:
  `python3 -I .claude/skills/in-the-eyes-of/tools/lockstep.py setup|test|episode init|next|mark|waive|table RUN`, run from the repo root. RUN = `animal-pov/runs/setup` or
  `animal-pov/runs/ep01`. `mark` is refused while an earlier gate is open.
- One gate at a time; every reply that closes a gate ends with the table.
- A prompt can be used only when its own gate is next; its gate closes only on the output file itself; closed gates
  cannot be changed. Prompt and render gates cannot be waived. Fills are at most 6 words, shown to the owner with the
  shot list; `animal-note.md` holds only `word = word` lines. A 16:9 long: `episode init RUN --long`.
- Reviewers also compare each gate's output with the prompt text it came from and name anything skipped or merged.
- Reviewer gates: a separate agent with `references/reviewer.md`, at most 2 rounds, then ask the owner.
- Owner gates: his words in quotes. A skip is only his words with the date, for one episode;
  setup, preflight, reviewer and owner gates cannot be skipped.

## The prompts run word for word
Before executing a guide prompt: `python3 -I .claude/skills/in-the-eyes-of/tools/prompts.py use P<n> --run RUN [--fill "bracket=value"]`, then do
exactly what it prints. The gate refuses to close without that log. Never retype, shorten or merge prompts; one per step.
| Prompt | Gate | Note |
|---|---|---|
| P1 connection test | S2 | "my open Blender scene" = the headless scene the session creates |
| P9 read the squirrel code | S3 | clone github.com/Zambrini/squirrel-view-opus-5-6 into a new empty folder, read only, never run it; --fill "fox=<next animal>" |
| P8 episode writer | E2 | --fill "number=1"; it runs for episode 1 too, so the first 8 s come from its shot list |
| P2 first 8 seconds | C2a-C2e | five stills in the order the prompt says; --fill squirrel, hollow, branch, leaves, acorn |
| P3, P4, P5 | C4, C5, C6 (test T7a-T7c) | one at a time, check the still after each |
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
Commit the film folder, push the branch and merge to main (the film folder and run log only), then:
`gh api repos/cryptoB77/lemo-renders/actions/workflows/render-eyes.yml/dispatches -f ref=main -f 'inputs[film]=<slug>' -f 'inputs[frames]=<n>' -f 'inputs[width]=540' -f 'inputs[height]=960' -f 'inputs[samples]=16'`
Watch with `gh api repos/cryptoB77/lemo-renders/actions/runs` (`gh workflow run` and `gh release` are refused here).
- C10 small film: 540x960, 16 samples. C14: 2 full-size frames (`inputs[frames]=2`, `inputs[shards]=1`,
  `inputs[width]=1080`, `inputs[height]=1920`, intended samples); state seconds per frame and total hours.
- C15, only after C13: same command with all frames, 1080x1920 and the samples timed at C14. A failed run is resumed
  with `inputs[resume_run]=<id>` and the same shards (frames kept 5 days). Changed scene code: never resume.
- Fetch: `git fetch origin eyes-film-out && git show FETCH_HEAD:<run id>/picture.mp4 > picture.mp4`.
  A film over 90 MB is in parts: list with `git ls-tree --name-only FETCH_HEAD <run id>/`, `git show` each part in
  order into picture.mp4 (`>` for the first, `>>` for the rest).
  Check the frame count and look at frames. Never delete releases, branches or runs.
- **Never lighten the scene to fit a renderer (owner, 2026-12-26):** the final film keeps every tree, leaf, hair,
  sample and pixel the approved stills have. Find a faster place to render it whole (more slices, a GPU); if none,
  wait for GPU rentals. Half size stays for previews only.
- **GPU later:** if a slice is estimated over 5 hours, or the owner says it is too slow, use `cloud-gpu-blender-render`:
  time it, quote dollars (provider, GPU, hourly price, hours, total), wait for his yes, stop the rental after.

## Story, safety, money
- Each episode: its own place, goal and ending (log in `animal-pov/series-log.md`). A new animal in the same clip is
  not enough. Check the fact before writing it. Search YouTube before rating an idea.
- Realistic film: "AI use" switch ON at upload. Re-check YPP rules at A3.
- Title, description, tags, hashtags, filename: main keyword early; main title + 2-3 fallbacks. Description says nothing
  about "AI voice" (there is none). Sound is made by code; no music.
- Longs (16:9, one connected story, no padding, not stitched Shorts): `episode init RUN --long`. Vertical watch
  time does not count toward the watch hours. (Replaces the old "first long after 8 Shorts" rule, owner 2026-12-26.)
- Idea bank: private repo, `ideas/in-the-eyes-of/idea-bank.md`. Never publish the unused list.
- Publishing: only with the owner's go, through `youtube-studio-upload`.

## Handoff (E7) and handback (C18)
The handoff is one code block, nothing attached: "Use the in-the-eyes-of skill, CLAUDE CODE part. Branch, run folder,
next gate, model, animal, shot list with lengths, sounds, fact, bracket fills, animal note, style pick, budget $0
(free runners), owner words on record." The handback for a new web chat lists: film file, frame count, .srt, covers,
reviewer report, fact and sources, the branch and run folder, and "start at A1". The new web chat first fetches that branch from lemo-renders and works in that run folder (its `lockstep.json` carries the earlier gates; no `init`).

## Also from the guide
- Three beats every episode: it looks out, it moves and leaps (or crosses), it arrives and takes the thing.
  We only see paws, nose or beak, never the whole animal.
- S1 creates `animal-pov/` with `series-log.md`, `QUESTIONS.md` and `ANSWERS.md`.
- The first ten episodes of the guide are in the idea bank (marked "WILD Guide").
- The guide's `./make.sh` (running the public project as it is) is not done: it is a Mac script. S3 reads the code. The
  owner allows adapting and running parts of it (2026-12-26): read each file before running it.
- Licence: if any code is adapted from the public squirrel project (MIT), the film folder carries
  `THIRD-PARTY-NOTICE.md` with its full MIT licence text, and each adapted part is marked in our code.
- The guide's connector steps and "if Claude cannot see Blender" are replaced by headless `bpy`: if S1 fails, check
  the `pip install bpy` output and the Python version.
- Honest size: the squirrel film was 10+ hours at highest effort; the guide advises starting with a simpler kind.
  Keep episode 1 to 30-40 s.
- Money rules (guide): ads need 1,000 subscribers plus 4,000 public watch hours in 12 months or 10 million Shorts views
  in 90 days; announced for new applicants from 2027-02-01: 8,000 hours or 20 million. Re-check at A3.
- After posting (A4): write the next episode.
- Example films, for reviewers: squirrel x.com/i/status/2135352552531108343, hummingbird x.com/i/status/2135427396690198992,
  rock climb x.com/i/status/2135973064211083688, dirt bike x.com/i/status/2135432730058031590.
- The repo is public: never put the unused idea list, keys or client material in it; owner quotes in run logs are the
  short approval words only.