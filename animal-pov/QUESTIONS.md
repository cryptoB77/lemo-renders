# Questions (Claude Code asks here)

## 2026-12-26 16:34 Cairo, squirrel test, gate T7d (answered 16:44 Cairo in ANSWERS.md: A, with three changes and one extra review round)
My message, word for word: "The independent reviewer failed the look twice, and two rounds is the limit. Round 1 had three
must-fixes: blur in the run, paws, unreadable acorn. Blur and acorn are now fixed. The paws are not: your fix 1 is about
half done. In the hollow and the run the hands look like bare human hands, with too little fur and no visible claws. At the
stop, the landing and the grab the fingers melt together into mittens. I agree with the reviewer. Your fix 2 (grey-green patch)
and fix 3 (floating leaves) are done."

Exact question: may I do one more paw round and then a third review?
Options:
A) Yes: fix the paws, plus these small ones in the same round: paw cut off at the bottom of the wide hollow frame, stepped
   blur on the quick looks, white fern frond, white slivers on the branch, brown leaf edges, flat faces on the nut. Then one
   third review.
B) Yes, but the paws only, then a third review.
C) Stop the squirrel test here.
Going to the film with the paws as they are is not an option: T7d closes only on a PASS.
My recommendation: A. The paws are on screen for most of the 8 seconds, and the same hands method will be used for the
next animals. Cost $0. This round took about 2.5 hours, mostly rendering; expect about the same.
What I would do to the paws: dense short rust fur with dark roots on the back of the hand and fingers, thinner fingers that
taper into the claw, claws that stay visible in the run, four spread fingers at the stop, the landing and the grab. Nothing in
the scene gets lighter.
Files to look at, in `animal-pov/runs/test-squirrel/`: `stills/9-r2-f106-run.png` (bare hands), `stills/9-r2-f205-grab.png`
(mittens), `stills/9-r2-f228-acorn.png` (the ending, good now), `stills/9-r2-strip.png` (all moments),
`T7d-review-round2.md` (report), `T7d-fixes-round1.md` (what changed).

## 2026-12-26 13:20 Cairo, in-the-eyes-of skill update (answered 14:28 Cairo in ANSWERS.md: lessons 1 and 6 are in the skill, the others wait until after T10)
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
