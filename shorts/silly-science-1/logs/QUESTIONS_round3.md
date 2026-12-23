# silly-science-1: question for the owner (C8, after your ANSWERS round 2), 2026-12-23

Your round-2 answers are in logs/ANSWERS_round2.md. Write your answer in shorts/silly-science-1/ANSWERS.md, push, then type "go".

## What I did with your answers
- **Glide lens test (Q1 A): missed. Version B kept, no second attempt (your rule).** Sheet: `stills/c8ans_glide_lens_test.png`.
  - Statue recognisable on "glided": **yes.** The camera rode ahead of the line on the +z side with a 50° lens, and the statue is big, centred and shows its carved face.
  - Tamu not hidden: **yes.**
  - One-eye wink readable on a phone: **no.** At phone size it looks like two shut eyes. Tamu is about 116 px wide, and the nearer purple hauler is bigger than he is.
  - The test also broke rules outside your waiver: the stakes were only 11-13 px wide (O44 needs 20 or more), the camera came 0.45 m from a hauler at f1463 (0.80 m is the limit), and props crossed the lower-centre on the way in. The test is undone; all checks pass again on B.
- **Fix 1, wet patch: done.** It's about half the size at f45 and lighter, reads as wet sand, and is there from f0 with a soft edge. The loop frame matches f0. See `stills/c8ans2_wetpatch.png`.
- **Fix 2, mound look: done.** The surface is lighter and grainy, with a rougher top. See `stills/c8ans2_mound.png`.
- **S8 statue from behind:** accepted, unchanged.
- **Renderer crash:** not fixed in this session; still images render fine. I'll use the GitHub Actions route (O38, owner-approved and already tested from the web chat at 2030 frames, about 11 min, $0) for the C9 test and full renders, unless the local renderer works then.

## Q1. Mound close, red-cap hauler's face (f960-1094)
You asked for both faces fully clear for the whole shot. Tamu's face is clear throughout. **The red-cap hauler's face is clear until about f1050 (0:35.0), then half hidden behind the mound top.**

- **Why:** he stands directly behind the pile from every camera position that sees faces. The mound grows to 1.18 m tall, and rule CHECK-CAMHEIGHT keeps the camera at 0.99-1.24 m, so it can't look over the top.
- **Angles I ruled out:**
  - from the +z side we see everyone's back (rule K1);
  - from the far end, other haulers fill the lens;
  - pulling back puts the approved dressed corner in the lower-centre (rule O25).
- **The fix I tested:** raising the camera to 1.55 m clears his face. Compare the first two frames of `stills/c8ans_mound_height_test.png` (1.23 m, what's built now) with the last two (1.55 m).

| Option | What it is | Rule change |
|---|---|---|
| **A (recommended)** | Camera at 1.55 m for this one shot (f960-1094); both faces clear the whole time. | Waives CHECK-CAMHEIGHT for f960-1094 only |
| B | Keep as built: his face is clear until about 0:35.0, then the top of the mound covers half of it. | none |

## Still open (for your information)
- **Reviewer should-fix items, not yet done:**
  - the donkey's head is cut at the frame edge (f800-833, and f1094-1101);
  - a purple hauler's head sits on the laugh-shot edge;
  - a lying face sits in the caption band (f1196-1215);
  - the sandcastle top sits in the caption band (f1593-1607);
  - back-turned extras (f1560-1600, f1829-1895);
  - the flag landing reads weakly.
- **Glide (version B):** the statue is out of frame on "glided", and the wink is small. You decided to keep B if the test missed.
