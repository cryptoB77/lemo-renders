# S3: Prompt 9, reading the squirrel project (fill: fox = wood duckling)
Source: github.com/Zambrini/squirrel-view-opus-5-6, commit 58a137c, MIT licence. Cloned fresh, read only. None of its code was run.
Read closely: README, make.sh, film, scene, render, rig, pawpose, geo_paw, geo_trees, floor, geo_consts, leafshape.
Read by structure only (function list and headings): geo_floor, geo_hero, geo_pile, extras, stage, mats, post, world, air, sunmap, soil, the two texture files, audio.

## How it builds the forest
- **Real sizes in metres.** The hollow is 6.56 m up an oak, the run is along a real-width branch. The eye sits 6-7 cm above the bark, so moss and crumbs look huge.
- **Set in rings.** Next to the eye: heavily detailed trunk, branch, soil and leaves. Further out: about 190 trees plus smaller undergrowth, using a few tree models turned and resized. Furthest: simple tree walls, then haze.
- **Trees grow by a rule.** Trunk, side branches, twigs, then leaves. Each part bends a little at random and reaches for the light (`geo_trees.py`).
- **The oak leaf is a drawn outline** with 4-5 lobes, painted in 8 ages from green to brown, veins included (`leafshape.py`, `tex_leaf.py`).
- **The floor is scattered, not patterned.** About 9,500 loose leaves from 27 shapes, moss in patches, ferns, sorrel, twigs, mushrooms. The path and the acorn's spot are kept clear (`floor.py`).
- **Bark is real relief**, not a flat picture (`tex_bark.py`, `geo_hero.py`).

## How it builds the paws
- **Shape:** 18 simple bones wrapped in one soft skin, four fingers with pads and hooked claws (`geo_paw.py`).
- **Fur:** about 98,000 hairs per arm, combed towards the hand and pulled into small locks. Each hair is dark at the root and reddish further out.
- **Movement:** the paw is put where it must touch, and the elbow is worked out from that. Fingers blend between named poses: land, press, reach, tuck, grip, hook (`pawpose.py`).
- **Contact:** while a paw is down it does not slide. Between steps it swings forward in a small arc and opens before touching.

## How it moves the camera
- The camera is the eye, with a 100 degree fisheye lens (`film.py` plans it, `scene.py` plays it).
- **Head separate from body.** The body follows the path; the head makes quick darts (0.1-0.2 s), then holds.
- **Layers on top:** breathing, sniffing, a bob timed to each bound, a small shake at speed, a spring after landing. The branch also dips under the weight.
- **Focus and pupil** jump with the gaze: far, then paw, then acorn. Blinks hide the cuts.
- The leap uses real gravity, played in slow motion.
- One baked file drives picture and sound, so steps are heard on the right frame.

## Turning the squirrel into a wood duckling
| Part | Squirrel | Wood duckling |
|---|---|---|
| What we see of itself | furry hands | two small webbed feet at the bottom of the frame, a bill tip, stubby downy wings in the fall |
| Moves | bounding run, 4 paws | waddle on 2 feet, side-to-side roll, head held steady between steps |
| Leap | branch to branch | steps out of the hole and drops, feet spread, tiny wings beating |
| Landing | grips a branch | belly bounce in soft leaves, a tumble, then stands up |
| Goal | picks up an acorn in its hands | cannot hold anything: it reaches the water and the brood, or pecks with the bill |
| Skin | red fur | dark and yellow down; scaly grey-brown feet with thin webs and small claws |
| Set | upper branch, neighbour tree | hole, bare drop, leaf floor, then the edge of a pond |
| Hollow | nest with acorns | wood chips and down, other ducklings and egg shells |
| Sound | claws on bark | soft peeps, webbed feet on wood and leaves, the mother calling below, water |
To check in two sources before scripting: the age at the jump, how high a drop they survive, whether the hen calls them down.

**Start with these files, in this order:**
1. `film.py`: the whole performance (path, gaze, steps, fall, landing). The largest change.
2. `geo_paw.py`, then `pawpose.py` and `rig.py`: replace the furry hand by a webbed foot, a bill and down.
3. `geo_consts.py` and `world.py`: where the hole, drop and pond are. Then `geo_hero.py` and `extras.py` for the hollow.
4. `floor.py`: softer landing leaves, and a pond edge, which does not exist in this project.
5. `audio.py`: peeps and water.
Trees, bark, leaves and haze (`geo_trees.py`, `tex_*.py`, `air.py`) could stay nearly as they are.

## What this means for us
- Its picture took about 16 s per frame at full size on an Apple M3 Pro graphics chip, roughly 4 hours in total. Our free runners have no graphics chip, so our scene must be lighter.
- Our films use our own code. Ideas worth keeping: real sizes, one baked performance, head darts, focus that follows the gaze, no sliding paws, fur blurred per limb instead of per hair.
