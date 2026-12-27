# T7d, what was changed after the third review (2026-12-27)

The reviewer passed the pictures `stills/10-r3-*`, made with commit `23dfba4`. That version is kept and can be put back in a minute.
The changes below came after the pass. They answer the reviewer's own should-fix list, and **no reviewer has seen them**: the owner
allowed one third review and no fourth. The owner judges them at T7e; the next independent look is T9, on the film.
Nothing was taken out of the scene, no detail or sample was cut, and nothing asked for by a prompt was changed.
The new pictures are `stills/11-*`, same size and quality as the film (540x960, 64 to 96 samples).

| Reviewer's point | What was wrong | What was changed | Look at |
|---|---|---|---|
| S1 hands on the acorn like wire tongs | Only the fingertips touched the nut, claws lay across its front, dark bare skin showed | The palms lie on the nut and two or three furred fingers of each hand run along its sides, as in the public squirrel film, turned so that cap and nut stay free. Bare skin of the palm is grey-pink, not black | 11-f228-acorn, 11-paws-close-acorn |
| S2 big pale leaves like paper | One colour, one kind | A different leaf under every hand (green-yellow, orange, brown), a fine net of veins, holes, dry edges, and small leaves lying across them | 11-f190-landing, 11-f205-grab, 11-f228-acorn |
| S3 left paw at the landing without fingers | Toes were as close as on the branch | On loose leaves the toes are thrown wide | 11-f190-landing |
| S4 hands low in the picture in the run | The head looked too high | In the run it looks 5 degrees lower, so the hands sit about 4 percent of the height higher (right hand of frame 106, knuckles to wrist: 81-87 before, 77-83 now). **Only partly solved:** in 38 of the 62 run frames a hand is above the lowest fifth (36 before). In the others the body is passing over the hands, as it does in a real run | 11-f106-run, 11-f118-run |
| S5 acorn cap like a golf ball | Round, even, pale bumps | Overlapping brown-grey scales, uneven, some chipped | 11-f205-grab, 11-f228-acorn |
| S6 black shadow on the branch | No light reached it | Light from the pale chest falls on the moss below, as it would in the sun. It only adds light | 11-f106-run, 11-f143-stop |
| S7 "tin roof" in the leap | Bare underside of the branch end | Bark with moss | 11-f160-leap |
| S8 pale plants in the distance | Ferns with a clear shine turned white in the low sun; two bare grey stones | The shine takes the leaf's green; the stones carry moss and lichen | 11-f106-run, 11-f118-run, 11-f143-stop |
| S9 no 16:9 pictures of stop, leap, landing | Not made | Made: stop, leap and landing at full quality. In all three both hands are inside the picture. For that the head looks 8 degrees lower after the landing, in the 16:9 version only (the 9:16 film is not touched by it). In the 16:9 run the right hand still touches the bottom edge (frame 106) | 11-f143-stop-wide, 11-f160-leap-wide, 11-f190-landing-wide |
| N1 paw close-ups not shown | They were not in the folder | Added, drawn at twice the size | 11-paws-close-run, 11-paws-close-grab, 11-paws-close-acorn |
| N3 leaf that read as a bare thumb | A loose leaf under the left wrist | Moved aside, with every leaf that lay under a hand | 11-f143-stop |
| 3D list 8, white stripe on the trunks | A clear shine on the bark in the low sun | Almost no shine, a thin green film up the trunk | 11-f106-run |

Left as they are, on purpose: the even ribs inside the hollow (3D list 4), the even green of the moss in the run (5), the cream glow in
the top left, which is the sun in the mist (7), the smooth fur right under the lens (9), the small far leaves (10), the falling
leaves (N2). The dark line across the right upper arm during the lift (N4) is the crease of the bent
elbow; it shows for about 8 frames, a quarter of a second.

## Checks on the new version
- The film's own command (`scene.py`, fresh start, input 32 samples) draws frame 106 exactly like the still `11-f106-run.png`: no pixel differs.
- `scene.py` is still the skill's template, unchanged. The five steps of Prompt 2 (`EYES_STAGE` 1 to 5) still build and draw.
- Planted hands: 23 of 24 do not slide at all, one slides 0.3 mm just before it lets go (left hand at the nut).
- Hands on the nut: skin at most 0.8 mm into it (1.5 mm for a moment at frame 216), claws at most 1.2 mm. The hands touch each other only at
  frames 213 to 217, behind the nut. Claws go at most 2.9 mm into the leaves (frame 214), behind the nut as well.
- Arms keep their length: upper arm 42 mm, forearm 50 mm, never stretched.
- Flicker, checked on two neighbouring frames of the still ending (236 and 237): the difference is fine grain, about 1 of 255 in patches of
  24 pixels, no patch that pulses. Whether it disturbs in motion can only be seen in the film.
- Burnt white: 0.0 percent in every picture.
- Not checked, because it needs the film: all movement, falling leaves in motion, sound. Not checked: a full-size picture (1080x1920).

## Brightness, passed version to now (0 is black, 255 is white)
Against round 2, the pictures the owner knew when he wrote "nothing darker":

| Picture | whole picture | lower half | almost black | burnt white |
|---|---|---|---|---|
| hollow | 103 to 119 | 49 to 102 | 6.3 to 0.7 % | 1.7 to 0.0 % |
| run | 106 to 132 | 36 to 86 | 15.4 to 0.2 % | 3.5 to 0.0 % |
| stop | 87 to 127 | 50 to 94 | 5.3 to 0.0 % | 1.3 to 0.0 % |
| grab | 95 to 110 | 71 to 94 | 4.4 to 1.8 % | 1.9 to 0.0 % |
| acorn | 108 to 119 | 88 to 116 | 1.5 to 0.1 % | 2.4 to 0.0 % |
| hollow, 16:9 | 98 to 110 | 68 to 101 | 1.0 to 0.9 % | 1.1 to 0.0 % |
| run, 16:9 | 95 to 114 | 49 to 89 | 2.8 to 0.0 % | 1.5 to 0.0 % |
| grab, 16:9 | 79 to 95 | 75 to 94 | 8.4 to 2.0 % | 0.1 to 0.0 % |
| acorn, 16:9 | 82 to 107 | 80 to 112 | 1.7 to 0.5 % | 0.3 to 0.0 % |

Against the version the reviewer passed:

| Picture | whole picture | lower half | almost black | burnt white |
|---|---|---|---|---|
| opening | 106 to 105 | 94 to 93 | 2.2 to 2.2 % | 0.0 to 0.0 % |
| hollow | 120 to 119 | 103 to 102 | 0.7 to 0.7 % | 0.0 to 0.0 % |
| quick look | 148 to 147 | 101 to 99 | 0.6 to 0.6 % | 0.0 to 0.0 % |
| run | 137 to 132 | 89 to 86 | 3.0 to 0.2 % | 0.0 to 0.0 % |
| run, later | 137 to 132 | 96 to 92 | 1.3 to 0.0 % | 0.0 to 0.0 % |
| stop | 125 to 127 | 90 to 94 | 2.1 to 0.0 % | 0.0 to 0.0 % |
| leap | 116 to 115 | 96 to 95 | 0.4 to 0.5 % | 0.0 to 0.0 % |
| hit | 125 to 121 | 94 to 87 | 0.3 to 0.5 % | 0.0 to 0.0 % |
| landing | 140 to 135 | 130 to 121 | 0.1 to 0.2 % | 0.0 to 0.0 % |
| grab | 110 to 110 | 98 to 94 | 1.7 to 1.8 % | 0.0 to 0.0 % |
| lift | 126 to 123 | 117 to 112 | 0.2 to 0.2 % | 0.0 to 0.0 % |
| acorn | 124 to 119 | 123 to 116 | 0.1 to 0.1 % | 0.0 to 0.0 % |
| hollow, 16:9 | 111 to 110 | 102 to 101 | 1.0 to 0.9 % | 0.0 to 0.0 % |
| run, 16:9 | 115 to 114 | 90 to 89 | 1.1 to 0.0 % | 0.0 to 0.0 % |
| grab, 16:9 | 93 to 95 | 94 to 94 | 1.9 to 2.0 % | 0.0 to 0.0 % |
| acorn, 16:9 | 108 to 107 | 112 to 112 | 0.5 to 0.5 % | 0.0 to 0.0 % |

Every picture is brighter than in round 2. Against the passed version most are a few points lower, up to 9 of 255 in the lower half at
the landing. No light was turned down: the big cream leaves got colour, the white shine on trunks and ferns is gone, and in the run the
head looks lower, so less bright sky is in the picture. The almost-black areas in the run and at the stop are gone.

## Time
383 seconds a picture on average (228 to 525) on 4 processors, so about 26 hours for the 240 frames on one such machine. The day before it was
473 seconds and 31 hours for the passed version on the same kind of machine: these cloud machines are not all equally fast.
