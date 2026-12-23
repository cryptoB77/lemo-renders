# silly-science-1: question for the owner (after C9), 2026-12-23

Your round-3 answers are in logs/ANSWERS_round3.md. Write your answer in shorts/silly-science-1/ANSWERS.md, push, then type "go".

## What changed (C8 round 3, commit 9cabd52)
- **Mound (O63):** the camera is at 1.55 m for f960-1094 only, and the peaks of the rough top are a little lower. The red-cap hauler's **eyes are clear through f1090; his mouth touches the mound top from about f1080 (0:36.0).** He stands right behind the highest point, and 1.55 m is the limit you set. See `stills/c8ans3_mound.png`.
- **Glide (O64):** the wide shot holds through "glided" (f1384-1418) with the statue in frame. The camera then pushes in on Tamu, and the one-eye wink plays at f1440-1452. All 7 stakes and jars pass the size check. See `stills/c8ans3_glide_A.png` and `stills/c8ans3_glide_B.png`.
- **Should-fixes (O65):** the donkey's head stays inside the frame (f800-833, f1094-1101), and the lying face is above the caption band (f1196-1215). See `stills/c8ans3_shouldfix.png`.
- All checks pass, and your approved C5 and C6 stills are byte-identical. C8 is marked done.

## C9 test render: see logs/c9_report.md
- `renders/silly-science-1_c9_test_nocaptions_540.mp4`: the whole film, no captions, 2030 frames.
- **Render time here:** about 1 s per frame, about 40 min for the full film at 1080.
- **GitHub Actions** failed on this film (6 of 20 slices timed out) because the film leaks memory every frame. Finding that leak is code work with no rule change; I'd do it next, so the free runners can be used.
- **The flaw scan found 6 real faults.** F4-F6 are camera fixes I can make myself. F1-F3 change closed C7 animation, so they need your word.

## Q1. May I fix F1-F3 (closed C7 animation)?
- **F1** f814 (0:27.1): the collar ring flashes for one frame, large, in the sky. **Fix:** start its arc inside the frame, so it is seen flying in for 6-8 frames before it lands.
- **F2** f246 (0:08.2): Tamu's jug vanishes from his hand in one frame. **Fix:** keep the jug in his hand until the cut at f250.
- **F3** f196-237 (0:06.5-0:07.9): the jug spins too fast at his mouth. **Fix:** slow its turn to 12° per frame or less, with the same start and end poses and the same timing of the gulp.

| Option | What it is |
|---|---|
| **A (recommended)** | Fix F1-F3 as above, plus F4-F6 camera fixes, re-run all checks, then the leak fix and a new test render. |
| B | Fix only the camera faults F4-F6; leave F1-F3 as they are. |
