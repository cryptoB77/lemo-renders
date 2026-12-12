# Remotion + MapLibre terrain flyover (pilot, 2026-12-12) — saved for reuse

A 10 s, 1080x1920, 30 fps silent Short of a 3D terrain flyover with a live counter, drawn from REAL elevation data
(AWS Terrain Tiles, Terrarium encoding, no key). Renders FREE on GitHub Actions, about 8-10 min per clip.
Status: the render setup works; the Grand Canyon camera design was never approved (4 independent reviews, all FAIL on content).

## How to render
1. Create a branch of this repo, then Actions > render-remotion > Run workflow on that branch.
2. The workflow runs `scripts/elev.mjs` (finds rim/river, writes src/path.json + src/elev.json), probes software-GL modes, renders, and pushes the mp4 to the branch `remotion-pilot-out`.
3. Public repo: no keys, no unreleased narration.

## What is here
- `src/TerrainFlyover.tsx` — map + overlay (title/hook panel, counter panel, source line, gold end punch). Text sits in 8-80% of height.
- `src/camPath.mjs` — shared easing (camera starts at speed, lands softly).
- `scripts/elev.mjs` — reads ground height along the path; counter = depth below the rim (deepest so far, smoothed).
- `test/fake_tiles.py` — offline fake tiles for local layout tests (the workspace cannot reach tile hosts; numbers are meaningless).

## Hard-won lessons
- maplibre-gl must be 5.24.1 (v6 is ESM-only and breaks in Remotion). Use `--gl=swangle` (software GL) on the runner; the workflow tries several modes.
- Each frame: `delayRender`, `jumpTo`, wait for `idle` + two animation frames, `continueRender`.
- A counter must show a REAL, labelled, sourced fact that matches the picture. An invented metric ("vertical metres crossed", 2,979 m for a 1,800 m canyon) was rejected.
- To show a descent INTO a gorge the camera must be low and near-vertical (pitch ~35-60) above the target; a high-pitch camera sitting on the plateau never enters. v4.4 still showed 40% flat plateau in the lower half and a counter stall (1,137 m for 2.5 s): the path needs hand design along the gorge.
- Label honesty: along Yavapai Point to Phantom Ranch the data gave rim 2,025 m, river 728 m, 1,297 m. NPS average depth is about 1 mile (1.6 km); Wikipedia max about 1,857 m. Label such a counter "depth, south rim to river (this route)".
- Overlay: panel opacity 0.9, hook on frame 0, no jump cuts; keep the glow-scaled end number clear of the source line.
