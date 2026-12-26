# Public squirrel code: what we can reuse

Source: github.com/Zambrini/squirrel-view-opus-5-6 (commit 58a137c). Licence: MIT, "Copyright (c) 2026 Zambrini".
Read only, never run. The licence notice is kept in `films/squirrel-test/THIRD-PARTY-NOTICE.md`, and every adapted
part is marked in our code. File and line numbers below are in that project's `src/` folder.

Facts first: their film is 30 seconds (900 frames), 1920x1080 wide, not 8 seconds. Our test is the guide's 8 seconds.
It needs SciPy, scikit-image, Numba and OpenCV, which the free runners do not have; we rewrite in plain numpy.

## Fur
| Method | Where | Use it? |
|---|---|---|
| Hair colour per hair, with a slate root, russet band, pale tip on some, a few near-black hairs | rig.py:5-14 | Yes, adopted in `paws.py` |
| Coat cut into pieces per bone, each blurred as a rigid piece (per-hair blur is far too slow) | rig.py:37-53 | Already our method |
| 98,000 hairs per limb, 0.030-0.043 mm thick, 1.1-4.5 mm long, 7% longer guard hairs | geo_paw.py:58-66 | Yes, counts and sizes matched |
| Clumping: 3,600 clump centres, tips pulled 72% together | geo_paw.py:58-66 | Yes at T7a, rewritten without SciPy |
| Fur stays on the skin as the wrist bends (hairs rebuilt on the moved skin each frame) | pawpose.py:46-49 | Later: ours is rigid per bone, joints are hidden by fur |
| Hand as one smooth skin (blended shapes, with thumb and 6+ pads), curved flat-sided claws | geo_paw.py:18-57 | Partly: needs scikit-image; we keep capsules and copy pad and claw sizes |
| Paws driven by a list of footfalls, 7 finger poses mixed by weight | film.py:55-67, pawpose.py:21-22 | Already our method |
| Soil raised to meet the resting hands, wrist kept 4.2 mm over the real surface | soil.py:31-50, film.py:31-33 | Yes for the landing spot |

## Leaves and plants
| Method | Where | Use it? |
|---|---|---|
| Real oak outline as mesh (no cut-out cards), bent by fold, wave, roll, twist and curl | leafshape.py:9-23, meshlib.py:47-65 | Already ours; we add their roll and curl |
| Veins that turn dark when the sun shines through the leaf | mats.py:21-31 | Yes, at T7a |
| 8 leaf ages from fresh green to rotten, brown edges, paler back side | tex_leaf.py:53-76 | Yes: colours as node colours (no painted picture needed) |
| Moss tufts placed by the same mask that paints the bark green | stage.py:96-101 | Yes |
| Leaf carpet in tiles with finer leaves near the run, fewer where moss grows | geo_floor.py:26-37, floor.py:27-30 | Partly: ours is one scatter with three rings |
| Falling leaves that pass the eye, slight wind sway on twigs | scene.py:42-63 | Yes, at T7b/T7c |
| Wedges of forest kept open toward the sun | stage.py:49, 57 | Already ours |

## Camera
| Method | Where | Use it? |
|---|---|---|
| Quick eye jumps with holds between them (min-jerk curve), separate lists for turn, tilt and roll | film.py:18-21, 89-91 | Yes, at T6/T7c |
| Head bob tied to each stride, 11.5 mm on the limb, with small tilt and roll | film.py:79, 92 | Yes (ours was 3.4 mm, too small) |
| Breathing 1.2 mm at 0.9 per second; sniffing 1.1 mm at 7.5 per second | film.py:82, 114 | Yes, at T7c (Prompt 5 asks for it) |
| Landing: 4.5 degree jolt at 9 per second, fading fast; the branch sags too | film.py:86, 92; scene.py:79-86 | Yes, at T7c |
| Focus pulled in jumps, f-stop changed per moment (leap sharp, pauses soft) | film.py:93-94, 120 | Yes, at T7c |
| Shutter 0.42 of a frame, camera saved 3 times per frame for blur | scene.py:9-31, 78 | Already our method |
| Eye-like exposure change (dark hollow to bright sky) and blinks | film.py:94-95, 121 | Yes for exposure; blinks only if the story needs them |
| Fisheye lens 21 mm, about 100 degrees wide | stage.py:82-84 | Ours is 17 mm for the vertical frame |

## Render ideas worth more than any single look
| Method | Where | Use it? |
|---|---|---|
| Haze inside the far materials instead of a fog volume; sun shafts added after render | air.py:5-17, post.py:52-142 | Decide at T5: a real fog volume looks truer but costs render time |
| Clean-up across neighbouring frames using the known camera path, so 26-56 samples are enough | post.py:30-50 | Strong candidate for T8: it cuts render time without cutting the scene |
| 50 frames per process, finished frames skipped, black-frame check | render.py:28-42 | Already in our workflow |

Mac-only parts we cannot use: the Metal graphics setting and GPU clean-up (bl.py:102-104), and `make.sh` (zsh).
