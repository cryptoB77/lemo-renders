# Public squirrel code: what we reuse (one row per file)

Source: github.com/Zambrini/squirrel-view-opus-5-6, commit 58a137c. Licence: MIT, "Copyright (c) 2026 Zambrini".
All 28 Python files, README.md, make.sh, .gitignore and LICENSE were read in full on 2026-12-26, before any building.
This table replaces the older one by topic. Owner's rule (16:44 to 16:59): keep the better one, part by part; what we take
is changed so our film is not a copy; the story stays ours.

How to read it
- **Take** = the code goes in almost as it is. **Adapt** = the method goes in, rewritten for our set. **Leave** = not used.
- **Verdict** says whose version is in the film after looking at stills of both. The evidence files are our own stills; their
  frames were looked at in the session and are not kept here (see the end of this page).
- S1 to S11, M1 and M2 are the points of review round 2 (`T7d-review-round2.md`).
- Every adapted file is also listed in `films/squirrel-test/THIRD-PARTY-NOTICE.md`.

| File | What it does | Decision | Why | Helps | Verdict and evidence |
|---|---|---|---|---|---|
| geo_paw.py | Builds one forelimb as a single skin: bones, pads, small thumb, hooked claws, 98,000 hairs in 3,600 locks | Adapt | Our paw was made of separate capsules, so it looked like a bare hand or a mitten | T7d (M1, M2), prompts 2 and 3, owner's fix 1 | **Theirs, changed** (`pawmesh.py`). `stills/10-r3-f106-run.png`, `10-r3-f205-grab.png` against `9-r2-f106-run.png`, `9-r2-f205-grab.png` |
| pawpose.py | Bends that skin: fingers, wrist, elbow, shoulder; the fur follows the skin | Adapt | One skin has no gaps at the joints, and the arm keeps its length | T7d (M1, M2, S4), prompt 5 | **Theirs, changed** (`pawpose.py`; our own finger angles and contact solver). `10-r3-f143-stop.png`, `10-r3-f228-acorn.png` |
| rig.py | Hair, skin and claw materials; coat cut in three pieces so it can blur cheaply | Adapt | Dark hair roots and dark skin hide the pink; colours change to our squirrel | T7d (M1, M2), prompt 3 | **Theirs, changed** (`paws.py`; darker rust fur, darker claws). `10-r3-f106-run.png`: claws and fur stay readable, in their run frames they do not |
| film.py | The whole performance: eye darts, footfalls, landing jolt, acorn grip, focus, exposure, blinks | Adapt | Gait, landing and grip methods are richer than ours; our story, places and beats stay | T7d, T7e, T8, prompt 5, later longs | **Mixed.** Theirs, changed: the curve of the quick looks, hands closing on the nut before it rises, and (after the T7d pass) the way the nut is held: palms on its sides, fingers up over it, thumb side to the eye. **Ours:** path, beats, step places, and the short shutter in the run and the leap (their run and landing frames smear until the paws are lost). `10-r3-strip.png` |
| scene.py | Puts movement on every object: camera, acorn, wind, falling leaves, bending branch | Adapt | We have no wind, no falling leaves and a stiff branch | T7d, T8, prompts 4 and 5 | **Theirs, changed:** leaves drifting down (`air.py`), leaves and ferns rocking in the breeze (`bl.py`). **Ours:** a burst of small leaves at the landing; our branch is as thick as an arm, so it does not bend. `10-r3-strip.png` |
| bl.py | Blender helpers and render settings | Leave | Two settings looked worth taking: softer reflections and better noise removal input; the Mac graphics part is left | T7d (S3), T8 | **No difference.** Both settings are already Blender's standard in our build (soft reflections 1.0, accurate noise removal with colour and shape). Checked in the settings, not on a still |
| meshlib.py | Shapes: leaf that rolls and twists, tubes, branches that grow out of a trunk | Adapt | Our leaves bend less naturally; our twigs just stick into the branch | T7d (S6, S7, S10), prompt 4 | **Theirs, changed** for leaves that roll, twist and curl (`leafart.py`). **Ours** for tubes and twigs. `10-r3-f205-grab.png` |
| noise.py | Seamless noise pictures | Take | Needed by the two texture files | S7, S8, S9 | **Theirs** (inside `leafart.py` and `barkart.py`) |
| geo_consts.py | Sizes and places of their oak and branches | Leave | That is their set, not ours | none | Ours: our layout and story |
| world.py | Shape of their ground and paths | Leave | Same reason | none | Ours: our layout and story |
| geo_hero.py | The near oak and branches with real bark relief; the lip of the hollow | Adapt | Our hollow rim looks like grey clay | S7, S8, prompt 3 | **Theirs, changed:** the hollow is one closed shape with a healed lip (`den.py`); gnawed edge, growth rings, cracks and nest are ours. `10-r3-f030-hollow.png` against `9-r2-f030-hollow.png` |
| geo_trees.py | Forest oaks, bushes, leafy shoots | Leave | Their near twigs have buds and bends; ours are smooth | S7, S11, prompt 4 | **Ours.** Theirs has denser leaves on the near twigs, ours leaves the run path and the sun lane open. `10-r3-f106-run.png` |
| geo_floor.py | Ground kit: leaves, moss tufts, acorn with 210 scales, ferns, mushrooms, crumbs, twigs | Adapt | Rounder acorn, finer moss, small debris between leaves | S5, S6, S11, prompts 3 and 4 | **Theirs, changed:** acorn with spiral scales, ferns (`plants.py`). **Ours:** moss, grown as cushions. `10-r3-f228-acorn.png`, `10-r3-f030-hollow.png` |
| floor.py | Places the ground kit along the route | Adapt | Denser and better mixed near the camera | S5, prompt 4 | **Ours, with one idea of theirs:** large bright leaves where the hands land, dense small litter near the lens. `10-r3-f205-grab.png` |
| soil.py | Raises soil to the resting hands and nut; 46,000 crumbs, scraps and root threads | Adapt | Hands press into soil instead of floating on leaves | T7d (M2), prompt 4 | **Theirs, changed:** the leaves are pressed flat under each resting hand (`press` in `plants.py`). `10-r3-f205-grab.png`: no leaf cuts through a finger |
| leafshape.py | Outline of an oak leaf | Adapt | First marked Leave; the painted leaves need the outline their veins were laid out for | S9, S10 | **Theirs, changed** (`leafart.py`): its outline and vein layout belong to the painted sheet. `10-r3-f205-grab.png` |
| tex_leaf.py | Paints leaves in 8 ages: brown edges, spots, fine veins | Adapt | Our veins look pressed into card and the brown edges do not show | S9, S10, prompts 3 and 4 | **Theirs, changed** (`leafart.py`): our colours, beech leaves, eaten holes, deep brown dry edges. `10-r3-f205-grab.png` against `9-r2-f205-grab.png` |
| tex_bark.py | Paints bark: plates, cracks, lichen, algae | Adapt | Our bark is softer and has white slivers | S7, S8, prompts 3 and 4 | **Theirs, changed** (`barkart.py`): coarser ridges, knots, rain runs. `10-r3-f000-open.png` |
| mats.py | All other materials: bark, leaf, hollow wood, acorn nut and cup, moss, soil | Adapt | Hollow wood, nut and cup answer three open points | S6, S7, S8, S10, S11 | **Theirs, changed** for nut, cup, fern and heartwood. **Ours** for moss. `10-r3-f228-acorn.png` |
| stage.py | Sun, sky with clouds, trees, moss placing, camera lens | Leave | Moss grows only where the bark is painted green; their sky has clouds. The lens stays ours | S5, S11, prompt 3 | **Ours.** Low warm sun through real mist; the lens stays ours. `10-r3-f106-run.png` |
| air.py | Haze with distance, sun disc | Leave | Compare with our mist: theirs has no noise, ours shows light shafts | S3, S5, prompt 3 | **Ours.** Theirs tints with distance and gives no light shafts; ours is real mist that does. `10-r3-f106-run.png`, `10-r3-strip.png` |
| lut.py | Copies Blender's film colours into a file | Leave | Only needed if the finishing step moves out of Blender | T8 only if post.py is used | **Not needed:** our finishing step runs inside Blender |
| sunmap.py | Shape of the sunbeam inside the hollow | Leave | Our film spends under 2 seconds there and the beam is already in the picture | none | Ours: real mist gives the beam |
| render.py | Renders in lots, picks samples per frame, checks for black holes | Adapt | More samples on slow frames, fewer on fast ones, at no loss. Never below today's 32 | S3, T8 | **Theirs, changed** (`care` in `camera.py`): 64 samples on every frame, up to 96 on the quick looks and the leap. Round 2 had 32. Test on frame 143: 32 to 64 gave most of the gain, 128 little more |
| extras.py | Nest, tail, body shadow, hawk, soft light from the chest onto the nut | Adapt (two parts) | Body shadow and chest light make the grab and landing real. Nest, tail and hawk belong to their story | M2 (light on the paws), prompt 3 | **Theirs, changed:** soft light from the chest on hands and nut (`light.py`). `10-r3-f228-acorn.png` |
| post.py | Cleans noise using the known camera path, then dust, glare, colour fringe, grain | Adapt | Answers the painted look without more render time; needs the finished frames in order | S3, T8, prompt 3 | **Theirs, changed** (`post.py`): some real noise kept, soft glow, colour fringe, built inside Blender. Their cleaning across neighbouring frames is left out: it needs the finished film in order. `10-r3-f106-run.png` |
| audio.py | All sound from the same movement data: paws, claws, breath, heart, birds, wind | Adapt | Every step sound lands on its frame. Our own sounds and mix, timed to our film | T8b, prompt 7 | Open on purpose: compared at T8b, when there is a film to put sound on |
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
