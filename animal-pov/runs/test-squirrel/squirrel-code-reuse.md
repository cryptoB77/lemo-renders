# Public squirrel code: what we reuse (one row per file)

Source: github.com/Zambrini/squirrel-view-opus-5-6, commit 58a137c. Licence: MIT, "Copyright (c) 2026 Zambrini".
All 28 Python files, README.md, make.sh, .gitignore and LICENSE were read in full on 2026-12-26, before any building.
This table replaces the older one by topic. Owner's rule (16:44 to 16:59): keep the better one, part by part; what we take
is changed so our film is not a copy; the story stays ours.

How to read it
- **Take** = the code goes in almost as it is. **Adapt** = the method goes in, rewritten for our set. **Leave** = not used.
- **Verdict** says whose version is in the film after looking at stills. "Open" = not compared yet.
- S1 to S11, M1 and M2 are the points of review round 2 (`T7d-review-round2.md`).
- Every adapted file is also listed in `films/squirrel-test/THIRD-PARTY-NOTICE.md`.

| File | What it does | Decision | Why | Helps | Verdict and evidence |
|---|---|---|---|---|---|
| geo_paw.py | Builds one forelimb as a single skin: bones, pads, small thumb, hooked claws, 98,000 hairs in 3,600 locks | Adapt | Our paw was made of separate capsules, so it looked like a bare hand or a mitten | T7d (M1, M2), prompts 2 and 3, owner's fix 1 | Open |
| pawpose.py | Bends that skin: fingers, wrist, elbow, shoulder; the fur follows the skin | Adapt | One skin has no gaps at the joints, and the arm keeps its length | T7d (M1, M2, S4), prompt 5 | Open |
| rig.py | Hair, skin and claw materials; coat cut in three pieces so it can blur cheaply | Adapt | Dark hair roots and dark skin hide the pink; colours change to our squirrel | T7d (M1, M2), prompt 3 | Open |
| film.py | The whole performance: eye darts, footfalls, landing jolt, acorn grip, focus, exposure, blinks | Adapt | Gait, landing and grip methods are richer than ours; our story, places and beats stay | T7d, T7e, T8, prompt 5, later longs | Open |
| scene.py | Puts movement on every object: camera, acorn, wind, falling leaves, bending branch | Adapt | We have no wind, no falling leaves and a stiff branch | T7d, T8, prompts 4 and 5 | Open |
| bl.py | Blender helpers and render settings | Adapt | Two settings are worth testing: softer reflections (`blur_glossy`) and better noise removal input; the Mac graphics part is left | T7d (S3), T8 | Open |
| meshlib.py | Shapes: leaf that rolls and twists, tubes, branches that grow out of a trunk | Adapt | Our leaves bend less naturally; our twigs just stick into the branch | T7d (S6, S7, S10), prompt 4 | Open |
| noise.py | Seamless noise pictures | Take | Needed by the two texture files | S7, S8, S9 | Open |
| geo_consts.py | Sizes and places of their oak and branches | Leave | That is their set, not ours | none | Ours: our layout and story |
| world.py | Shape of their ground and paths | Leave | Same reason | none | Ours: our layout and story |
| geo_hero.py | The near oak and branches with real bark relief; the lip of the hollow | Adapt | Our hollow rim looks like grey clay | S7, S8, prompt 3 | Open |
| geo_trees.py | Forest oaks, bushes, leafy shoots | Adapt | Their near twigs have buds and bends; ours are smooth | S7, S11, prompt 4 | Open |
| geo_floor.py | Ground kit: leaves, moss tufts, acorn with 210 scales, ferns, mushrooms, crumbs, twigs | Adapt | Rounder acorn, finer moss, small debris between leaves | S5, S6, S11, prompts 3 and 4 | Open |
| floor.py | Places the ground kit along the route | Adapt | Denser and better mixed near the camera | S5, prompt 4 | Open |
| soil.py | Raises soil to the resting hands and nut; 46,000 crumbs, scraps and root threads | Adapt | Hands press into soil instead of floating on leaves | T7d (M2), prompt 4 | Open |
| leafshape.py | Outline of an oak leaf | Leave | Ours already has a true oak outline | none | Ours: same idea, already in `plants.py` |
| tex_leaf.py | Paints leaves in 8 ages: brown edges, spots, fine veins | Adapt | Our veins look pressed into card and the brown edges do not show | S9, S10, prompts 3 and 4 | Open |
| tex_bark.py | Paints bark: plates, cracks, lichen, algae | Adapt | Our bark is softer and has white slivers | S7, S8, prompts 3 and 4 | Open |
| mats.py | All other materials: bark, leaf, hollow wood, acorn nut and cup, moss, soil | Adapt | Hollow wood, nut and cup answer three open points | S6, S7, S8, S10, S11 | Open |
| stage.py | Sun, sky with clouds, trees, moss placing, camera lens | Adapt | Moss grows only where the bark is painted green; their sky has clouds. The lens stays ours | S5, S11, prompt 3 | Open |
| air.py | Haze with distance, sun disc | Adapt | Compare with our mist: theirs has no noise, ours shows light shafts | S3, S5, prompt 3 | Open |
| lut.py | Copies Blender's film colours into a file | Leave | Only needed if the finishing step moves out of Blender | T8 only if post.py is used | Open, follows post.py |
| sunmap.py | Shape of the sunbeam inside the hollow | Leave | Our film spends under 2 seconds there and the beam is already in the picture | none | Ours: real mist gives the beam |
| render.py | Renders in lots, picks samples per frame, checks for black holes | Adapt | More samples on slow frames, fewer on fast ones, at no loss. Never below today's 32 | S3, T8 | Open |
| extras.py | Nest, tail, body shadow, hawk, soft light from the chest onto the nut | Adapt (two parts) | Body shadow and chest light make the grab and landing real. Nest, tail and hawk belong to their story | M2 (light on the paws), prompt 3 | Open |
| post.py | Cleans noise using the known camera path, then dust, glare, colour fringe, grain | Adapt | Answers the painted look without more render time; needs the finished frames in order | S3, T8, prompt 3 | Open |
| audio.py | All sound from the same movement data: paws, claws, breath, heart, birds, wind | Adapt | Every step sound lands on its frame. Our own sounds and mix, timed to our film | T8b, prompt 7 | Open, compared at T8b |
| geo_pile.py | Drops acorns into a heap with physics | Leave | Our test has no acorn store. Useful for a later long | later longs | Ours: not in our story |
| README.md | How the film was made | Leave | Read for facts only | all | Not part of a film |
| make.sh | Build order for a Mac | Leave | Owner's order: do not run it as it is. The order was followed by hand for comparison frames | comparison stills | Not part of a film |
| .gitignore | Keeps built files out of their repo | Leave | Nothing to use | none | Not part of a film |
| LICENSE | MIT licence | Take | The notice must stay with adapted code | THIRD-PARTY-NOTICE.md | Kept |

## Facts from reading
- Their film: 30 seconds, 1920x1080, about 16 seconds a frame on a Mac graphics chip, 26 to 56 samples a frame plus cleaning.
- Libraries now allowed and installed here: SciPy, scikit-image, OpenCV, Numba, OpenEXR. The GitHub workflow gets only the
  ones our film code really uses.
- Their asset scripts run here in under one minute in total, so their method costs almost no build time.

## Comparison frames
A copy of their code, changed to run on this machine's processor, renders single frames of their film so we can judge
side by side. Those frames stay in this session's temporary folder. They are never published, as the owner ordered.
