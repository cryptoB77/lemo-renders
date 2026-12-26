# Questions (Claude Code asks here)

## 2026-12-26 13:20 Cairo, in-the-eyes-of skill update (waiting for an answer)
My message, word for word: "I have no skill edit in progress, and I have changed nothing under .claude/skills. What I have
is a list of lessons from stills 1 to 5 that I would add to the in-the-eyes-of skill. The web chat writes them if you approve."

Lessons I would add:
1. The public squirrel film is 30 seconds and 1920x1080 wide, not 8 seconds. Gates T9 and T10 should say the comparison
   is of look and movement, not length or shape.
2. Lens blur stays off until Prompt 5. With it on, the first paw still was smeared.
3. Before showing the paw still, check one running frame and one landing frame: paws must rest on top of the moss and
   the fallen leaves, not under them.
4. The sun must be at least 20 degrees high with an open lane in the trees toward it. At 13 degrees the paws sat in shade.
5. The free runners have only numpy (no SciPy, scikit-image, Numba, OpenCV). Film code must be plain numpy.
6. Code adapted from the public squirrel project needs `THIRD-PARTY-NOTICE.md` (MIT text) in the film folder.
7. Measured time: about 3.5 minutes a frame at 540x960, 32 samples, full forest, fur and real mist, on 4 cores.

Exact question: should the web chat add these lessons to the in-the-eyes-of skill?
Options: A) all seven now. B) only lesson 1 now (it changes how T9 is judged), the rest after T10. C) nothing until T10.
My recommendation: B. The test is still running, so more lessons will come; lesson 1 is the only one that changes a gate.
Files to look at: `animal-pov/runs/test-squirrel/squirrel-code-reuse.md`, `animal-pov/runs/test-squirrel/stills/`.
This does not block the test: T7a goes on meanwhile.

## 2026-12-26, squirrel test, gate T7 (answered 13:07 Cairo in ANSWERS.md: yes, with three fixes for T7a)
