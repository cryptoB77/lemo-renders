# Third-party notice

The story, camera path, timing and layout of this film are our own. Methods, shapes and numeric values in the files below
were adapted from the public project "squirrel-view-opus-5-6" (github.com/Zambrini/squirrel-view-opus-5-6, read at commit
58a137c), which is MIT licensed. None of its pictures, sounds or film is used.

| Our file | Adapted from | What was taken, and what is ours |
|---|---|---|
| `pawmesh.py` | `geo_paw.py` | one skin blended round the bones, bone weights, claws, fur in locks; our sizes, hair lengths, longer hand |
| `pawpose.py` | `pawpose.py` | two-bone arm, shoulder blade, finger poses, coat that follows the skin; our finger angles |
| `paws.py` | `rig.py`, `film.py`, `mats.py` | coat cut into pieces that are blurred as a whole, materials for skin, claw and fur, the grip on the nut (palms on its sides, fingers up over it, thumb side to the eye); our colours, steps, contact solver, and our own angles for each hand |
| `leafart.py` | `tex_leaf.py`, `leafshape.py`, `noise.py`, `meshlib.py` | painted leaf sheet, leaf outline, curled leaf; our colours, beech leaves, eaten holes |
| `plants.py` (acorn, press, ferns) | `geo_floor.py`, `mats.py`, `soil.py` | acorn shape with spiral scales, its materials, leaves pressed under a resting paw, fern fronds; our proportions, colours and places |
| `barkart.py` | `tex_bark.py`, `noise.py` | painted oak bark: ridges, plates, cracks, lichen; ours has coarser ridges, knots, rain runs and warmer colours |
| `den.py` | `geo_hero.py` (hollow), `mats.py` | one closed shape swept round the mouth, healed lip, soft heartwood; our shape, gnawed edge with growth rings, cracks and nest floor |
| `camera.py` | `film.py`, `render.py` (sample plan) | curve of the quick looks; more samples on frames where the picture moves far; our path, looks, timing and shutter |
| `light.py` (`bib`) | `extras.py` (`belly`) | soft light from the sunlit chest onto hands and nut; our place, strength and timing |
| `air.py` | `scene.py` (falling leaves) | loose leaves drifting down; our paths, count and the burst at the landing |
| `post.py` | `render.py` (finishing step) | some light noise mixed back, soft glow, colour fringe; built with Blender's own nodes, our ceiling for the sun's glow |

MIT License

Copyright (c) 2026 Zambrini

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
