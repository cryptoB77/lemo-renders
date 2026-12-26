# T7d, independent review, round 1 of 2 (2026-12-26)

Gate: C7 look, on the stills after Prompts 3, 4 and 5 of the squirrel test. I did not make this piece.
I formed my view from the pictures first, and read the makers' notes (T7a, T7c) only afterwards.
Motion cannot be proven from stills: such points are marked "film only" and are not counted as passed.

## Files looked at
Stills in `animal-pov/runs/test-squirrel/stills/` (540x960 and 960x540):
- `4-light-and-mist.png` (the "before" of Prompt 3)
- `6-prompt3-same-shot.png`, `6-prompt3-same-shot-wide.png`
- `7-prompt4-imperfection.png`, `7-prompt4-imperfection-wide.png`
- `8-prompt5-animal-camera.png`, `8-prompt5-animal-camera-wide.png`
- `8-prompt5-strip.png`: frames 30, 96, 143, 160, 170, 172, 190, 228, each 270x480, 9:16 only

Enlarged crops (paws 3x, lower third 2x, twigs, ferns, canopy, each strip frame 2.5x, the acorn 5x) are in
`/tmp/claude-0/s/321376793329/scratchpad/t7d/`.
Also read: `references/reviewer.md`, `OWNER-RULES.md`, `animal-pov/ANSWERS.md`, `prompts/P2.txt` to `P5.txt`,
`T7a-prompt3.md`, `T7c-prompt5.md`, and (read only, to confirm causes) `build.py`, `camera.py`, `track.py`,
`paws.py`, `plants.py`, `light.py` in `films/squirrel-test/`.

## The ten things that still read as 3D, worst first
1. **The arms.** Two long, tapering orange cones come in from the bottom corners in a V and meet the branch
   (stills 6 and 7, lower half; strip frame 160, where they are two straight tubes). A squirrel's forelegs are
   short and sit under the nose; these read as a person in a fur suit lying on the branch.
2. **Everything near the eye is the most blurred thing in the picture after Prompt 5** (still 8, strip frames 96,
   143, 190, 228). In the run it is a smear of straight streaks; at the stops the fur nearest the lens is a soft
   blob while leaves a hand away are sharp. A real small camera gives the opposite.
3. **The moss is a lawn.** In stills 6 and 7 (centre, y 480 to 960) it is upright grass blades of one length, as
   long as the squirrel's fingers, on a perfectly smooth cone. Finer than in still 4, but still mown grass.
4. **The paws.** Right paw (stills 6 and 7, x 270 to 330, y 600 to 640) reads as one curved hook, not fingers.
   In strip frame 30 the paw is a bare pink hand with thick fingers, closer to a monkey's or a baby's than a
   squirrel's. Claws are pale and blunt; a squirrel's are dark, thin and sharply curved.
5. **Bleached white fern fronds** (still 7, x 400 to 530, y 490 to 600, two of them; still 7 wide, x 670 to 760,
   y 350 to 420; still 6, x 450 to 540, y 560 to 640). They look like cut white paper. The makers' own list
   (item 8, "looks like plastic") names this and it is still there after Prompt 4, now whiter.
6. **Oil-paint smear from the noise filter.** Far leaves, fur and leaf litter have a soft, blotchy,
   painted look at 32 samples in every still (clearest in the still 7 canopy and the still 7 ferns).
7. **The leaf litter is confetti** (strip frames 160 to 228): flat, hard-edged flakes of similar size, with many
   pure white ones burnt out (4.0 to 4.7 % of those frames is clipped white). No curl, no thickness, no wet dark
   layer underneath.
8. **Burnt-out sky.** The left third of stills 6, 7 and 8 (x 0 to 200, y 100 to 450) is flat white. Measured:
   4.6 % of still 4 is clipped, 4.6 % of still 6, 4.7 % of stills 7 and 8. No change.
9. **Twigs are smooth dark pipes**, and the branch ends in a glossy green cap (stills 6 and 7, x 255 to 285,
   y 465 to 480) from which three twigs spring at once. In 16:9 a thick smooth pipe crosses the bottom right
   corner (still 7 wide, x 740 to 960, y 380 to 540).
10. **Trunks and the hollow.** Trunks are even columns with no flare, moss or stubs at the foot (all stills).
    The hollow's rim in strip frame 30 (bottom right and top right) is smooth grey, like cloth or stone, not oak.

## C7 list, item by item
| Item | Result | What I see |
|---|---|---|
| The whole animal is never shown | PASS | Only forearms, paws and nearby fur in every file. |
| Compare with the guide's example films | NOT DONE | x.com could not be reached from this session (host not resolvable). No comparison was made; nothing here rests on one. |
| The 10 things that still read as 3D | Listed above | |
| Repeated leaves or plants | PASS with a note | No exact repeat found by eye in stills 6, 7 or the strip. Two near-identical white fronds sit side by side in still 7; fronds inside one fern share one shape. |
| Paws or body parts floating, clipping, wrong for the species | FAIL | No clipping seen at this size. Wrong for the species: arm length and V pose, hook-shaped right paw, bare pink hand in frame 30. Left paw in stills 6 and 7 lies mostly beside the branch, fingers over the background (x 125 to 190, y 545 to 590): may be mid-stride, film only. In frame 228 no fingers can be seen holding anything. |
| Horizon, scale and wide-lens near-ground view | PASS with a note | Horizon level, lens clearly wide and low. Scale fault: moss blades as long as fingers. |
| Near things sharp | FAIL after Prompt 5 | Stills 6 and 7: sharp. Still 8 and strip frames 96, 143, 190, 228: the nearest things are the least sharp. |
| Subject readable on a phone | FAIL after Prompt 5 | Stills 6 and 7: "two furry arms on a mossy branch" reads. Still 8: no paw, finger or moss detail survives. Frame 228: the acorn cannot be recognised. |
| 9:16 and 16:9 keep the subject inside (9:16 within 8 to 80 % of height) | PARTLY | Frame 106: paw tips at 57 to 65 % in 9:16, inside in 16:9: pass. Frame 30: the paw sits at about 76 to 83 %, on the limit. Frames 160 and 228: inside in 9:16. The strip has no 16:9 version, so the hollow, jump, landing and acorn moments are unchecked in 16:9. |

## Prompt sentences check
### P3
- "Look at this still like a nature photographer." Done (T7a).
- "List the ten things that give it away as 3D, from the worst to the smallest." Done. Ten are listed. I would
  order them differently (the arms and paws are the worst give-away, not fifth), but a list exists.
- "Fix the first three" **Partly done.** The note says six were fixed. In the picture:
  - 1 moss like mown grass: finer and more varied in colour, but still reads as grass. Not fixed.
  - 2 flat orange fur: fixed. Locks, darker roots and loose long hairs are visible (still 6, lower left).
  - 3 leaves by the lens: fixed (see owner's fix 3).
  - 4 sun with no beams, burnt-out sky corner: **not fixed.** The clipped area is unchanged (4.6 % before and
    after). Faint shafts can be made out at the left of still 6, but nothing a viewer would call beams.
- "and show me the same shot again." Done: frame 106, same view, both framings. More than the fixes changed
  between stills 4 and 6 (twig layout, ferns), which makes a like-for-like check harder but is not a fault.

### P4
- "leaves with holes and brown edges": **not shown.** The code has it (`plants.py` `leaf_mat`), but no hole or
  brown edge can be seen at 540 px in still 7 or in the litter of the strip. No picture proves it.
- "uneven moss": partly. Bark shows through at the branch edges and the greens vary, but the top is still one
  even carpet (see 3D list, item 3).
- "dirt on the bark": faint. The right trunk in still 7 is a little darker and streakier than in still 6.
- "dust in the light": done. Pale specks are visible, clearest in still 7 wide. They are hard white dots.
- "plants that are all a different size and angle": mostly done. Ferns differ from still 6 and from each other.
- "Nothing should repeat.": no exact repeat found; the two white fronds are the nearest thing to one.

### P5
- "Make the camera move like an animal's head." Film only.
- "It breathes": film only. In the code, 1.2 mm at about 1 Hz, only while still.
- "it stops to look": frame 143 shows a changed gaze. Film only.
- "it shakes on landing": frames 170 and 172 look almost the same. Film only.
- "and it is a little late when the body turns.": **partly, by the code.** The 0.085 s lag is switched on only
  after the landing (`camera.py`, `late`), so not when leaving the hollow or along the branch. Film only.
- "Add motion blur": done, shutter 0.42. In the run it wipes out the subject (still 8, frame 96).
- "and keep only the near things in focus.": **not done as written.** Result in the pictures: the nearest
  things are blurred, things 10 to 30 cm away are sharp, the far forest is only slightly soft (compare the
  right trunk in stills 7 and 8). Cause in the code: focus is the distance to the gaze point, capped at 12 cm
  (`camera.py`, last line of `pose`), while the arms are 2 to 6 cm away; and the opening is f/32
  (`build.py`), so the distance barely softens.
- No step merged or skipped in P5. One step done in the P5 round that is not in the prompt: the run was
  shortened to end at 4.62 s (`track.py`), to make room for the stop.

## Makers' notes checked against the pictures
- T7a "moss ... Fixed": not supported (still lawn).
- T7a "sun ... sky corner burnt out. Fixed": not supported (clipping unchanged).
- T7a "arms 14 % shorter with a bent elbow": not visible. Paw tips sit at the same height as in still 4 and no
  elbow can be seen.
- T7a "fur now covers the wrist joint, which was the grey dot": supported.
- T7c faults 1 to 3 (run frames very blurred, upper arms out of focus, far forest only slightly soft): all
  true, and I rate them more serious than the note does.

## Owner's three fixes (ANSWERS.md, 13:07)
1. **Paws: clear fingers and claws, shorter arms, no grey dot. NOT really fixed.**
   - Grey dot: gone. Fixed.
   - Fingers and claws: left paw shows three to four fingers with claws at 3x zoom; right paw is a hook with
     no separate fingers. At phone size neither reads as a hand with fingers. Frame 160 (mid-jump) does show
     splayed fingers. Half fixed.
   - Shorter arms: not visible in the picture. Paw tips are at y 548 and 612 in still 6 against 540 and 595
     in still 4, and the arms still fill the lower 40 % of the frame.
2. **Branch: flat grey-green patch. Fixed at frame 106** (stills 6, 7). But strip frame 30 shows a pale
   grey-white band across the moss near the hollow (upper part of the branch in that tile). It may be bare
   bark from Prompt 4; it needs a full-size look so the same fault does not come back in another place.
3. **Floating leaves. Fixed.** No leaf hangs in front of the lens in stills 6, 7, 8 or any strip frame.

## Findings
### MUST-FIX
- **M1. After Prompt 5, near things are not sharp and the subject is lost.** Files: still 8 and its wide
  version (whole lower half), strip frames 96, 143, 190, 228 (lower third). The run lasts 2.25 to 4.62 s, so
  about 2.4 of the 8 seconds would be an orange and green smear; at the stops the fur by the lens is a blur
  and the mid ground is sharp. Fails two C7 items and one P5 sentence. Fix: (a) focus on the leading paw or
  its contact point (about 4 to 8 cm) instead of the gaze distance capped at 12 cm; (b) open the lens so the
  far forest goes clearly soft while the paws stay sharp; (c) shorten the shutter for the run (about 0.2 to
  0.25) so fingers survive a frozen frame; (d) show frame 106 again in both framings, plus three frames in a
  row from the run, before any film render.
- **M2. Owner's fix 1 is not met.** Files: stills 6 and 7, paws at x 110 to 340, y 540 to 650, and arms
  below. Fix: make the forearms visibly short, with a bent elbow that shows, and bring the paws in under the
  nose; give the right paw four separate fingers on the moss as the left has; thin, dark, curved claws; fur
  on the backs of the fingers. Show the same frame so the change is visible beside still 4.
- **M3. The ending cannot be read.** File: strip frame 228 (centre, 52 to 70 % of height). The acorn is a
  dark brown blob on dark brown leaves under an arch of two arms; no fingers are visible and nothing says
  "acorn". This is beat 3, the payoff, and there is no full-size still of it in either framing. Fix: paler
  tan nut with a clearly scaled cap, a touch of sun on it, fingers visibly wrapped round it, a darker and
  calmer patch of litter behind it; then show frame 228 (and one frame near 205, the grab) at 540x960 and
  960x540.

### SHOULD-FIX
- **S1. Moss reads as lawn** (stills 6, 7, centre). Much shorter and denser cushions with rounded tops,
  blades far smaller than a finger, lumps and dips in the branch itself, a few dead leaves and bare bark on
  the top, not only at the edges.
- **S2. White fern fronds** (stills 6, 7 and wide; places in 3D list, item 5). Give the pale fronds a
  yellow-brown dying colour with some green left, and less shine.
- **S3. Litter confetti and burnt whites** (frames 160 to 228). Curl the leaves, give them thickness and a
  darker wet layer below, and bring the pale leaves down so they hold colour.
- **S4. Burnt-out sky** (left third of stills 6, 7, 8). Hold some tone and colour in the sky and make the
  shafts of light readable against shade.
- **S5. Noise-filter smear and risk of flicker.** Render three frames in a row at a higher sample count and
  flip between them before T8. Flicker itself is film only.
- **S6. Bare pink hand** (strip frame 30). See M2; check this frame at full size too.
- **S7. Twig pipes, the green cap on the branch tip, and the thick pipe in the 16:9 corner** (stills 6, 7 and
  wide). Add bends, buds and bark; let twigs leave the branch at different points.
- **S8. Pale band on the branch in strip frame 30.** Full-size still of frame 30 to rule out owner's fix 2
  coming back.
- **S9. Prompt 4 leaf holes and brown edges are not provable in any picture.** One close crop or still where
  a leaf is near enough to show them.
- **S10. No 16:9 strip.** Frames 30, 160, 172 and 228 in 16:9, to check the subject stays inside.
- **S11. Frame 30 paw at 76 to 83 % of height** in 9:16: raise it a little inside the 80 % line.
- **S12. The late turn works only after landing.** Let the gaze lag a little on every turn of the body.

### NOTE
- N1. Left paw in stills 6 and 7 is mostly beside the branch, not on it. Film only.
- N2. The hollow rim in frame 30 looks like smooth grey cloth; trunks have no flare or moss at the foot.
- N3. Breathing is 1.2 mm; it may be too small to notice. Film only.
- N4. Frames 170 and 172 look the same; the landing shake may be weak. Film only.
- N5. None of the fixes above needs fewer trees, leaves, hairs, samples or a smaller picture. S5 asks for
  more samples, not fewer.

## What I could not check
- The guide's example film (x.com unreachable from this session). No comparison was made.
- All motion: breathing, the stop, the landing shake, the late turn, flicker, popping, whether the run blur
  feels right at 30 frames a second.
- 16:9 framing of any moment other than frame 106.
- The hollow, jump, landing and acorn moments at full size: only 270x480 tiles exist.
- Leaf holes and brown edges (seen in the code only).
- Clipping or paws passing through the branch or the acorn: nothing seen, but the tiles are too small and
  too blurred to rule it out.
- I did not render, run any film code, lockstep.py or prompts.py.

VERDICT: FAIL
