# silly-science-1: question for the owner (C8, after your ANSWERS round 1), 2026-12-23

Your round-1 answers are in logs/ANSWERS_round1.md (the questions are in logs/QUESTIONS_round1.md).
Write your answer in shorts/silly-science-1/ANSWERS.md, push, then type "go".

## What I did with your answers
- **Q2 A, wet patch: done.** It's dark, soft-edged and not shiny, present from f0, and grows under the stream. The loop frames (f2022-2029) match f0. See `stills/c8ans_wetpatch.png`.
- **Q3 A, one-eye wink: done.** Tamu has one eye shut, the other open and a smile, f1398-1410. The kit had no one-eye wink, so I added a 2-line kit change, saved as `kitpatch/wink.patch`. A new session must apply it after install.sh (it's in the handoff). See `stills/c8ans_wink.png` and the clip `clips/c8ans_glide_1384-1440_15fps.mp4`.
- **Q4 A, colour waived on the wide shots:** recorded as O57.
- **Note 1, mound close (f960-1094): done.** The mound now covers at most about 25 % of the frame (about 16 % at f965, 25 % at f1090), with the sledge nose visible and the faces about 150 px.
  - I tried a tighter version: faces about 190 px, mound about 33 %. But the mound then hid the red-cap hauler's face and the nose left the frame, so I went back to the looser one.
  - See `stills/c8ans_mound.png`.
- **Note 2, statue in S8 (f1216-1313): not done, as you allowed. Why:**
  - The statue faces the line (-x). Haru stands behind it (+x) with his face toward -z.
  - Any camera that sees the carved front puts the statue's own body in front of Haru. Rule K1 needs Haru's face in this beat: his sweat drop on "inch".
  - In W1 (f1290-1312) the statue face is being re-dressed, so the camera must not see it then anyway.
- **Q1 A, +z camera: built and tested, then undone. It can't give the picture you asked for.** My mistake: I recommended it without testing the whole move. Here is what I found:
  1. From any +z angle that keeps the statue in frame, the haulers walking ahead of Tamu are nearer the lens than he is. You get the "haulers first" picture you turned down, with Tamu small behind them. See `stills/c8q2/q1_plusz_attempt.png`, frames 7-8.
  2. In row 22 (f1313-1350) Tamu walks away from the +z side to reach the rope. That shows his back for 18-36 frames, and rule K1 allows none.
  3. Rope coil 0 (your approved C6 dressing, at x -5.2, z +1.1) sits right beside his walk and fills the lower-centre from that side.
  4. A camera can't cross from one side to the other without passing Tamu's back or going through the line.

  So the glide camera and the stakes are back to the version that passed: wide with 3 haulers and the stakes, a push-in for the wink, then back out wide with the statue gliding past the stakes. All checks pass on it, and your approved stills are byte-identical.

## Q1 (new). The glide, rows 22-23 (0:43.8-0:48.6)
The reviewer's open points on the current version:
- the statue is out of frame on "glided" (f1391-1415);
- Tamu is partly behind the red-cap hauler in row 22;
- at the push-in Tamu is only about 115 px, so the new one-eye wink is small on a phone (see `stills/c8ans_wink.png`).

| Option | What it is | Rule or C7 change |
|---|---|---|
| **A (recommended)** | A longer lens (about 50°) for the glide only. The camera rides beside the statue at the haul's speed, looking along the line. Result: the statue's carved side in the near frame edge, Tamu nearest of the line and big enough for the wink, the relaxed haulers behind him, and the stakes sliding past between statue and line. I'd build it and show you a test still before keeping it. | Waives set_spec 4 (lens only 74-87.7°) for f1384-1457 |
| B | Keep the current version as it is. | none; the three points above stay open |
| C | "Haulers first" from +z (`stills/c8q2/q1_plusz_attempt.png`): the haulers nearest, Tamu in the middle, the statue behind, the stakes moved to the +z edge. | Stakes move (you already approved it); Tamu small, as before |

## Still open (for your information)
- **Reviewer should-fix items, not yet done:**
  - the donkey's head is cut at the edge (f800-833, and f1094-1101);
  - a purple hauler's head sits on the laugh-shot edge;
  - a lying face sits in the caption band (f1196-1215);
  - the sandcastle top sits in the caption band (f1593-1607);
  - back-turned extras (f1560-1600, f1829-1895);
  - the flag landing reads weakly.
- **The video renderer crashes here for lack of memory.** Single stills work; the clips are built from stills. Must be solved before C9.
