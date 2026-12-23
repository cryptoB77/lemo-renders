# C9 test render report: silly-science-1 (2026-12-23)

## Render
- Composition DesertFilm (no captions), 1080x1920, 30 fps. The joined file has **2030 frames, 67.67 s** (counted with ffprobe).
- Review copy pushed: `renders/silly-science-1_c9_test_nocaptions_540.mp4` (540x960, 4.6 MB). The 1080 file (85 MB) stays in the session: `ricks-work/my-shorts/out/c9b/`.
- **Cost:** $0.
- **Speed measured here:**
  - 10 frames at 540x960: 17 s.
  - 30 frames at 1080x1920: 37 s.
  - Whole film at 1080: about 1.0 s per frame, about 40 min of rendering in 60-frame pieces, with 1 browser tab.

## Render faults found and fixed during C9 (render setup only, the film is unchanged)
1. **A memory leak per frame in the film composition.** Every frame rebuilds the cast and props, and a browser tab dies after about 80-130 frames.
   - It crashed the local renders.
   - It made **6 of 20 GitHub Actions slices time out** (run 51431053244, failed, $0).
   - Workaround: short pieces, each in a fresh browser. Pieces of 60 frames, and 30 frames for f1560-1619 and f1800-2029, where the leak is heavier.
   - The real fix (find which object is never freed) is still open. It's needed before the GitHub Actions route can render this film.
2. **66 broken frames (only a tiled sky drawn)** when 2 browser tabs rendered at once. These were render glitches: the same frames render correctly as stills. Re-rendered with 1 tab: 0 broken frames. The same speed (about 1 s per frame), because the graphics work is the slow part.

## Flaw scan (checkers/flaw_scan.py, cuts skipped): 672 events, the worst sheets reviewed
Real faults to fix:

| # | Frame (time) | What | Where the fix is | Needs the owner? |
|---|---|---|---|---|
| F1 | f814 (0:27.1) | The donkey's collar ring appears for ONE frame, large, in the sky, then is gone | C7 prop (collar arc) | yes (C7 animation) |
| F2 | f246 (0:08.2) | Tamu's jug vanishes from his hand in one frame (245 -> 246) | C7 prop / hand contact | yes (C7 animation) |
| F3 | f196-f237 (0:06.5-0:07.9) | The jug spins too fast near his face while he drinks (it flips in 1-2 frames) | C7 animation | yes (C7 animation) |
| F4 | f1532-f1537 (0:51.1-0:51.2) | Whip pan in the wave close: the camera swings across the sand and rope in about 6 frames | camera8.ts S9 keys 1530-1546 | no (camera) |
| F5 | f1908-f1910 (1:03.6-1:03.7) | The donkey passes very close to the lens while the camera swings (legs flicker) | camera8.ts S12 keys 1895-1912 | no (camera) |
| F6 | f1716-f1719, f1741-f1742 (0:57.2-0:58.1) | The edge of the dark road strip and long shadows jitter in the low line shot | camera height/angle in S10, or the strip's edge | no (camera/set check) |

Intended motion, to be marked "planned" in qa/flaw_meta.json:
- f1140 rope snap and the crew stagger;
- f1193-f1196 the fall;
- f872 crew faces strain;
- the walking line (f1455 and similar).

## Loop and contact sheet
- `qa/c9_loop_strip.jpg`: f2022-f2029 match f0-f5 (the hard cut at f2022 lands on the opening frame).
- `qa/c9_contact_every3s.jpg`: one frame every 3 s, all frames drawn.
