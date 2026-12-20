<!-- Our own 4 s tests of this look, 2026-12-19. -->

# Test findings: GeoGlobeTales look (read with common-tests.md)

Route tested: free three.js flat vector world map (world-atlas countries, three colours) with a tilted camera sweep, a self-drawing yellow route (Madrid to Beijing), a hexagon placeholder frame, a red "27 years" tag and captions. Reviewer fidelity 4/10.
- Worked: continuous camera sweep with no cuts (8/10), self-drawing route (8/10), caption weight (7/10), red counter tag.
- FAULT FIXED in the test: a thin diagonal streak across the Arctic from polygons that cross the antimeridian. Fix: for any ring whose neighbouring points jump by more than 180 degrees of longitude, add 360 to every negative longitude of that ring before building the shape. Check the first 1.5 s of every map render for streaks.
- NOT a match: flat three-colour land instead of satellite imagery; no glow region fills, no danger icons. The real look needs a satellite texture (NASA Blue Marble, global sweeps only) plus region fills drawn in code. Blue Marble WAS obtained (see the re-test below).
- LAYOUT: the top 30 % of the frame was empty navy except the tag and hexagon. Tilt or offset the map so land fills the frame, keeping text and subjects inside 8 to 80 % of the height.
- The red tag appeared only from the second frame: show it from frame 1.

## Re-test with a satellite texture (2026-12-19), free
- Texture: NASA Blue Marble, 4096x2048, from the MIT-licensed three-globe GitHub repo (raw.githubusercontent.com/vasturiano/three-globe/master/example/img/earth-blue-marble.jpg). The workspace can fetch it; eoimages.gsfc.nasa.gov and Wikimedia are blocked. Record the source in ASSETS.md and check the repo's stated provenance before shipping; resolution only suits continent-wide sweeps, not city close-ups.
- Method: texture on a tilted plane, continuous sweep, self-drawing route, glow fill from the country polygon, red tag from frame 1. Reviewer fidelity 4/10 against the Spain clip (base map, sweep and route only; no flags, no danger icons); all four earlier faults fixed.
- Layout rules learned: keep the route head at 30 to 45 percent of the height and the caption near 72 percent so they never overlap; keep the tag at 11 percent or lower on the page (inside 8 to 80); use our own number in the tag, never the reference's text.
- Remaining faults: the glow is a rough strip that ignores the coastline (mask it with the polygon); the avatar is a grey placeholder; the tag does not build in letter by letter; the texture is soft.

## Measured on the owner's kie.ai account (2026-12-19). Price from THESE, never from third-party pages
- Nano Banana (google/nano-banana): 4 credits = $0.02 per image (1 credit is about $0.005).
- Seedance 2.0 (bytedance/seedance-2), 4 s, 720p, no audio, 3 reference images: 9:16 cost $0.82 (164 credits, about $0.205/s); 16:9 cost $1.22 (244 credits, about $0.305/s). Quote $0.82 to $1.22 per 4 s clip until the difference is confirmed, and say it is an estimate. A third-party page had quoted $0.82 for 16:9: it was wrong by 50 %.
- A 4 s look test (3 stills + 1 clip) costs about $0.88 to $1.28. Check the balance before and after each paid call and tell the owner the real cost.

## How a kie.ai test is built (worked)
1. Three stills with Nano Banana: two character sheets and one set, created with `POST https://api.kie.ai/api/v1/jobs/createTask` (model `google/nano-banana`, input `prompt`, `output_format`, `image_size`). Poll `jobs/recordInfo?taskId=`. The key is read from the owner's key file or environment, never typed into a prompt or file.
2. LOOK at the three stills before any video spend. Character sheets can add stray text (a caption "KRONOS" appeared under a giant): say "no text on the sheet" in positive wording ("a plain grey background with nothing written on it") and re-draw if it shows.
3. One Seedance clip: model `bytedance/seedance-2`, input `prompt`, `reference_image_urls` (all three stills, never together with `first_frame_url`), `resolution`, `aspect_ratio`, `duration`, `generate_audio` false for look tests. Write one action per shot and name each character the same way in every shot.
4. Contact sheet (12 to 16 frames), cut count with ffmpeg scene 0.25, then the independent reviewer, then the clip goes to the owner with an honest label.

## What 4 s tests showed on every style
- Every test had ONE cut in 4 s (0.25 cuts/s). All four references cut faster (0.44 to 1.15 cuts/s). A real build plans many short clips (about 4 to 6 s of AI footage each, cut inside to at least one change every 1.5 s) and joins them in code. A 2 s motionless close-up is a retention fault: hold a still close-up at most 1.5 s.
- No audio was generated in the tests: loudness and sound design are untested for these four skills.
- Independent reviewers scored the four tests 3 to 5 out of 10 against the references. Treat the skill's first real video as a test, not a guaranteed match.
