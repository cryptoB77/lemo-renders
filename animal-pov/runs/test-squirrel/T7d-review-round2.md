# T7d, independent review, round 2 of 2 (2026-12-26)

Gate: C7 look, squirrel test, on the round 2 stills (`stills/9-r2-*`). I did not make this piece and I did not write
round 1. Order kept: pictures first and my own view noted, then the round 1 report point by point, then the makers'
notes (`T7d-fixes-round1.md`), then the film code (read only) to confirm causes.
Motion cannot be proven from stills. Such points are marked "film only" and are not counted as passed.

## Files looked at
All in `animal-pov/runs/test-squirrel/stills/`, each opened at full size:
- `9-r2-f030-hollow.png`, `9-r2-f030-hollow-wide.png`
- `9-r2-f105-run-row.png`, `9-r2-f106-run.png`, `9-r2-f106-run-wide.png`, `9-r2-f107-run-row.png`
- `9-r2-f143-stop.png`
- `9-r2-f205-grab.png`, `9-r2-f205-grab-wide.png`
- `9-r2-f227-end-row.png`, `9-r2-f228-acorn.png`, `9-r2-f228-acorn-wide.png`, `9-r2-f229-end-row.png`
- `9-r2-strip.png` (frames 30, 96, 143, 160 / 170, 172, 190, 228), `9-r2-strip-wide.png` (143, 160 / 172, 190)
- Before: `4-light-and-mist.png`, `7-prompt4-imperfection.png`, `8-prompt5-animal-camera.png`, `8-prompt5-strip.png`

Enlarged crops (paws of every frame 2x to 5x, litter, branch, hollow rim, each strip tile) are in
`/tmp/claude-0/s/321376793329/scratchpad/t7d-r2/`.
Also read: `references/reviewer.md`, `OWNER-RULES.md`, `animal-pov/ANSWERS.md`, `prompts/P2.txt` to `P5.txt`,
`T7a-prompt3.md`, `T7c-prompt5.md`, `T7d-review-round1.md`, `T7d-fixes-round1.md`; and, read only, `build.py`,
`camera.py`, `track.py`, `bl.py`, parts of `paws.py`. Nothing was rendered or run.

## My view before reading anything else
This is a large step up from round 1. The moss is now moss, the acorn is an acorn, the far forest goes soft and
the near things hold, the sticker leaves and the grey patch are gone. Frame 228 is a picture I would believe at
phone size. What stops me is the animal's own hands. In the hollow and all along the run they are bare,
skin-coloured, thick-fingered hands on smooth forearms: my first reading of frames 96, 106 and 107 was "a person
crawling along a log", not a squirrel. At the stop, the landing and the grab they turn into pale pink lumps with
no fingers. Only at the acorn (228) do they read as a small animal's hands. Three different-looking pairs of paws
in eight seconds, and the wrong one is on screen longest.

## The ten things that still read as 3D, worst first
1. **Human hands in the run and the hollow.** `9-r2-f106-run.png` (left hand x 120-230, y 565-650; right hand
   x 245-375, y 630-740), `9-r2-f107-run-row.png` (right hand x 250-450, y 750-900), `9-r2-f030-hollow.png`
   (x 195-330, y 675-760), strip frame 96, strip-wide frame 143. Four long thick fingers with round tips, bare
   skin-coloured backs, a narrow bare wrist, a smooth forearm. No claw can be seen in 106 or 107.
2. **Pale pink lumps instead of paws at the stop, the landing and the grab.** `9-r2-f205-grab.png` (x 0-200,
   y 325-420 and x 340-540, y 335-470): two fluffy pink mittens, one claw each, no fingers.
   `9-r2-f143-stop.png` (x 280-410, y 350-420 and x 415-530, y 385-520): knobbly tan clubs, digits fused.
   Strip frame 190: a pale knuckled club.
3. **Stepped motion blur on the fastest frames.** `9-r2-f229-end-row.png` (whole frame) and strip frame 170: the
   blur is not a smooth streak but four to six hard-edged copies of each leaf, like tiles. It reads as a broken
   frame, not as speed.
4. **Painted look from the noise filter at 32 samples.** Far trees, fur and ferns in every still are soft and
   blotchy; clearest in `9-r2-f106-run.png` (upper half) and `9-r2-f030-hollow.png` (ferns, x 230-480, y 470-700).
5. **The arms are still long thin tubes.** Strip frame 160 and strip-wide frame 160: two straight tubes from the
   bottom corners to the top third. `9-r2-f228-acorn.png`: thin forearms with a wrist and elbow like a person's,
   filling the lower 55 % of the frame.
6. **Burnt white sky and white flakes.** Left third of frames 105 to 107 (x 0-190, y 100-470) is still flat
   white: 3.5 % of the frame is clipped (4.7 % before). In `9-r2-f228-acorn-wide.png` and strip frames 172, 190
   the middle-distance litter is still many small pure-white flakes.
7. **The hollow rim is grey modelling clay.** `9-r2-f030-hollow.png` top right (x 360-540, y 0-150) and the
   whole bottom band (y 800-960); `-wide` right third. Even ridges, one grey, no bark plates, no rot, no moss.
8. **The acorn nut has flat faces.** `9-r2-f205-grab.png` (x 225-300, y 385-460): two flat planes meet in a hard
   edge with one flat highlight. `9-r2-f228-acorn.png` (x 235-325, y 415-525): faint vertical flats.
9. **Fallen leaves look like embossed card.** `9-r2-f205-grab.png` (x 230-500, y 610-800) and
   `9-r2-f228-acorn.png` (x 250-420, y 690-810): raised white veins of even width on pale flat sheets.
10. **White slivers on the branch and a pale frond.** `9-r2-f030-hollow.png`: two pure-white strips on the left
    flank of the branch (x 65-95, y 460-470 and x 65-95, y 518-532) and a white stripe on the twig left of it
    (x 0-50, y 525-540). `9-r2-f106-run.png`: the pale frond is still there (x 465-540, y 565-620), now grey-green
    instead of white.

## C7 list, item by item
| Item | Result | What I see |
|---|---|---|
| The whole animal is never shown | PASS | Only forearms, paws and near fur in all fifteen files. |
| Compare with the guide's example films | NOT DONE | The example film (x.com) cannot be reached from this session. No comparison was made and nothing here rests on one. |
| The 10 things that still read as 3D | Listed above | |
| Repeated leaves or plants | PASS with a note | No exact repeat found by eye in the litter of 205 and 228 (the big leaves differ in outline and vein layout), nor in ferns or twigs. The orange leaf spray right of the branch tip appears in 30, 105-107 and 143 because it is the same twig: correct. |
| Paws or body parts floating, clipping, wrong for the species | **FAIL** | Wrong for the species: 3D list items 1 and 2. Contact is good where it can be checked: at 143 both paws sit on the moss with a contact shadow and claw tips in it; at 228 claws hook over the cap rim and the nut is held, not floating; at 205 one claw of the left paw touches a leaf. At 30 the fingers are fanned up in the air with only the heel of the hand down: could be mid-step, film only. No clipping seen; sliding and passing through can only be judged in the film. |
| Horizon, scale and wide-lens near-ground view | PASS | Low, wide, level. Moss is now smaller than a finger. The acorn is about a hand and a half wide: believable. |
| Near things sharp | PASS with notes | 143: paws and moss cushions sharp, far forest soft. 205, 228: acorn, claws and near leaves sharp, background soft. 105-107: hands soft from movement but fingers countable. The fur nearest the lens is a blur in 143 (x 0-140, y 540-860) and 228 (bottom corners): acceptable at 2 to 3 cm from a lens. |
| Subject readable on a phone | PARTLY | 228: yes, at once (hands holding an acorn). 30, 105-107: readable, but as human hands. 205: the acorn reads, the paws do not. 143: "two pale things on a mossy branch". |
| 9:16 and 16:9 keep the subject inside (9:16 within 8 to 80 % of height) | PASS with one fault | 9:16: paw at 30 is at 70-79 %; hands at 106 at 59-77 %; paws at 143 at 36-54 %; acorn at 205 at 39-49 % and at 228 at 41-55 %. 16:9: 106, 143, 160, 172, 190, 205, 228 all inside. **Fault:** in `9-r2-f030-hollow-wide.png` the paw sits on the bottom edge (x 405-550, y 465-540) with the wrist cut off; the opening shot's only body part is half out of the 16:9 frame. |

## Prompt sentences check
### P3
- "Look at this still like a nature photographer." Done (T7a).
- "List the ten things that give it away as 3D, from the worst to the smallest." Done (T7a list).
- "Fix the first three": as of round 2, in the pictures:
  1. moss like mown grass: **fixed** (cushions, lumps, caught leaves; `9-r2-f030`, `9-r2-f143`).
  2. flat orange fur: fixed on the arms (locks and loose hairs, `9-r2-f105`, `9-r2-f228` bottom corners). Not on the hands.
  3. leaves hanging by the lens: fixed.
  4. (taken by the makers as their third) no beams, burnt sky corner: **partly.** Clipping down from 4.7 % to
     3.5 % in the run frames; the left third is still flat white. Soft shafts can be seen at 143 and 228.
- "and show me the same shot again." Done: frame 106 in both framings.

### P4
- "leaves with holes and brown edges": holes **done and now visible** (`9-r2-f228-acorn.png`, x 250-420,
  y 690-810: pinholes and a tear; `9-r2-f205-grab.png`, x 130-300, y 700-800). Brown edges: **not visible** in any
  picture; leaf rims are the same colour as the blade or paler.
- "uneven moss": done.
- "dirt on the bark": not provable. No bark is near enough in any round 2 still except the hollow rim, which is clean grey.
- "dust in the light": done (specks in 143 and 228; in `9-r2-f106-run-wide.png` they are dense enough to look like grain).
- "plants that are all a different size and angle": done as far as the pictures show.
- "Nothing should repeat.": no repeat found.

### P5
- "Make the camera move like an animal's head." Film only.
- "It breathes": film only. Code: 1.8 mm rise and a quarter-degree nod at about 1 Hz, only while the head is still.
- "it stops to look": 143 shows the planted paws and a changed look. Film only.
- "it shakes on landing": 170 is heavily blurred, 172 is settled. Film only; see finding S1 on how that blur looks.
- "and it is a little late when the body turns.": code now applies the 0.085 s lag from 0.25 s to the end. Film only.
- "Add motion blur": done. Shutter 0.09 in the run, 0.34 elsewhere (`camera.py` `shutter`). The fast frames have the stepped look (S1).
- "and keep only the near things in focus.": **done.** Focus follows the nearer paw, then the acorn (5.5 to 12 cm); the far forest is clearly soft in 143, 205, 228.
- No step merged or skipped. Still one thing in the P5 round that the prompt did not ask for: the run ends at 4.62 s to make room for the stop (as round 1 noted).

## The owner's three fixes (ANSWERS.md, 13:07)
1. **Paws: clear fingers and claws, shorter arms, no grey dot. Not really fixed; about half.**
   - Grey dot: gone in every frame. Fixed.
   - Clear fingers: yes at 30, 105, 106, 107, 160 and 228. **No** at 143, 190 and 205 (lumps, mittens).
   - Clear claws: yes at 105, 143, 160, 205 (one each) and 228 (thin, dark, hooked: good). **No** at 30 (one blunt dark tip), 106 and 107 (none).
   - Shorter arms: partly. Bent elbows now show (143, 228) and the upper arm is no longer a cone filling the corners (compare `7-prompt4-imperfection.png` with `9-r2-f106-run.png`). But the forearms are long and thin, and at 160 and 228 they span half the frame height.
   - And what replaced the old paws is wrong for a squirrel in most of the film (M1).
2. **Branch: flat grey-green patch. Fixed.** No such patch at 30, 96, 105-107 or 143. The white slivers on the flank at frame 30 (3D list, item 10) are a different, smaller thing, but they sit on the same branch and should go.
3. **Floating leaves. Fixed.** Nothing hangs unattached in front of the lens in any round 2 picture. The leaves near the branch at 143 sit on twigs or lie on the moss.

## Round 1 points, one by one (from the pictures)
| Point | Result | Evidence |
|---|---|---|
| M1 near things blurred, subject lost | **Fixed** (still pictures); feel of the run film only | 105-107 keep countable fingers; 143, 205, 228 hold the paws or acorn sharp and soften the forest. |
| M2 owner's fix 1 | **Partly** | See above. Fingers exist now; they are the wrong hands in the run and missing at 143, 190, 205. |
| M3 ending cannot be read | **Fixed** | 228 in both framings: tan nut, scaled cap, claws over the rim, hands at the sides. 205 exists in both framings. |
| S1 moss as lawn | Fixed | 30, 143. |
| S2 white fern fronds | Partly | Darker and duller; one pale frond left at 106 (x 465-540, y 565-620) and in strip frame 96. |
| S3 litter confetti, burnt whites | Partly | Near litter has curl, layers and a dark base (205, 228). Middle distance is still white flakes (228 wide; strip 172, 190). Clipped area 1.9 to 2.4 % (was 4.0 to 4.7 %). |
| S4 burnt-out sky | Partly | 3.5 % clipped in the run frames (was 4.7 %); left third still flat white. |
| S5 smear, flicker | Not fixed (smear); flicker film only | Still 32 samples and the same painted look. Three frames in a row were supplied (105-107, 227-229), which was asked. |
| S6 bare pink hand at frame 30 | **Not fixed** | Still a bare skin-coloured hand; now also in the run. |
| S7 twig pipes, green cap, 16:9 pipe | Mostly fixed | Twigs have knots and kinks (143). The thick pipe in the 16:9 corner is gone. The tip is still a smooth dark-green dome at 105-107 (x 235-305, y 478-520). |
| S8 pale band at frame 30 | Partly | The band is gone; two white slivers and a white twig stripe remain (3D list, item 10). |
| S9 leaf holes provable | Fixed for holes | 205 and 228. Brown edges still not shown. |
| S10 no 16:9 strip | Fixed | `9-r2-strip-wide.png` plus four wide stills. Frames 170 and 228-229 have no wide tile, 228 has a wide still. |
| S11 frame 30 paw at 76-83 % | Fixed in 9:16 (70-79 %) | But in 16:9 the same paw is now cut by the bottom edge. |
| S12 late turn only after landing | Fixed in code | Film only. |

## Makers' notes checked (`T7d-fixes-round1.md`)
- M1 row (shutter 0.09 in the run, focus on the nearer paw, f/36): matches `camera.py` and `build.py`, and the pictures.
- M2 row "longer spread fingers, thin dark hooked claws, fur on the fingers": fingers and claws true. **"Fur on the
  fingers" is not supported by the pictures:** at 30, 96, 106, 107 the fingers and the back of the hand are bare.
  Cause in `paws.py`: each finger bone carries 420 hairs of 1.3 mm, the palm 15,000 of 2.3 mm, over a pale
  hand skin; too few and too short to cover, and in sun the hand fur and skin go pale pink (205).
- M3 row: true.
- S1, S3, S7, S10, S12 rows: true as far as stills can show. S2, S4, S8: partly (see table). S9: holes yes, brown edges no.
- "Stop before the leap: paws planted 4.60 to 5.00 s": 143 shows both paws down. Film only for the rest.
- "an arm never goes past 102 % of its length and no planted paw slides more than 1 mm (measured)": I cannot check this from stills; no stretched arm is visible in any round 2 picture.
- "Nothing was made lighter": tuft and leaf counts went up by their account; sample count and picture size are unchanged. I see nothing removed.

## Findings
### MUST-FIX
- **M1. In the hollow and for the whole run the paws read as bare human hands.** Files and places: 3D list,
  item 1. The run is 2.25 to 4.62 s and the hollow shot before it shows the same hand, so the wrong animal is on
  screen for about half of the 8 seconds. This fails the C7 item "wrong for the species", and it is the same
  fault round 1 raised at frame 30 (S6), now spread to the run. Fix, adding detail only:
  (a) cover the back of the hand and the backs of the fingers down to the last joint with short, flat-lying fur
  in the arm's own rust colour with dark roots, dense enough that no skin shows from above (the finger count per
  bone is now 420 hairs; it needs to be many times that); (b) make the fingers thinner and let each one taper
  into its claw instead of ending in a round pad; (c) dark claws that still show in 106 and 107 at shutter 0.09;
  (d) fur on the forearm that survives the run frames, so the arm is not a smooth skin-coloured tube;
  (e) render 30, 105, 106, 107 again in both framings and check them at phone size before any film.
- **M2. At the stop, the landing and the grab the paws have no fingers.** `9-r2-f205-grab.png` and `-wide`
  (both paws), `9-r2-f143-stop.png` (both paws), strip and strip-wide frame 190. The owner's fix 1 asks for
  "clear fingers and claws"; at these three story moments there are pale pink or tan lumps with one claw.
  The grab is the lead-in to the payoff. Fix: the same fur colour and density as M1 so the paw is not a pink
  mitten in sun; spread the four fingers at 143, 190 and 205 so the gaps between them show; four claws, not one,
  touching the moss or the leaves; keep the hand fur short so it does not fluff into a ball. Show 143, 190 and
  205 again. Never by lowering the sun or the exposure of the scene as a whole.

### SHOULD-FIX
- **S1. Stepped blur on fast frames.** `9-r2-f229-end-row.png`, strip frame 170. Cause not confirmed from the
  code (camera keys are linear, three per frame); most likely too few samples spread over the open shutter, then
  sharpened into copies by the noise filter. Fix: more samples on frames where the head turns fast, or a shorter
  shutter during the quick looks. Frame 229 falls inside the acorn hold (the quick look at 7.60 to 7.66 s), so a
  broken-looking frame lands in the payoff. Whether it reads as a flick or as a fault can only be judged in the
  film; check frames 169-171 and 228-231 in a row first.
- **S2. Frame 30 in 16:9: the paw is cut by the bottom edge** (`9-r2-f030-hollow-wide.png`, x 405-550,
  y 465-540). Bring the paw up into both framings.
- **S3. Painted look at 32 samples** (every still). Raise the sample count for the film if the free runners'
  time allows (OWNER-RULES 3 leaves about 26 minutes a frame; these took 2.5 to 6). Flicker is film only.
- **S4. Arms still long and thin at the leap and at the acorn** (strip frame 160; 228, lower half). Shorter,
  thicker forearms with fuller fur; at 228 start the arms lower so they do not span half the frame.
- **S5. Sky still burnt out on the left in the run** (105-107, x 0-190, y 100-470) and white flakes in the
  middle-distance litter (228 wide; strip 172, 190). Hold tone in the sky; give the palest leaves a colour.
- **S6. Acorn nut with flat faces** (205, x 225-300, y 385-460). More sides and smooth shading on the nut, a
  soft highlight.
- **S7. White slivers on the branch flank and white twig stripe at frame 30** (places in 3D list, item 10).
  Find what is bare and bright there (wood, or leaves edge-on in sun) and darken or cover it.
- **S8. Hollow rim** (frame 30, top right and bottom band): bark plates, cracks, darker rot at the lip, some moss.
- **S9. Brown leaf edges** (P4) are not visible anywhere. One near leaf with a clear brown rim, or stronger rims.
- **S10. Leaf veins like embossed card** (205, 228 lower half): thinner veins that taper, not white.
- **S11. Pale frond** (106, x 465-540, y 565-620; strip frame 96) and the smooth dome on the branch tip (105-107).

### NOTE
- N1. `9-r2-f143-stop.png`: the moss in the lower third is streaked on a diagonal although this is the stop;
  and a smooth salmon-coloured shape sits in the bottom left corner (x 0-175, y 880-960) that I cannot identify
  (a leaf by the lens, or the body). Film only.
- N2. `9-r2-f228-acorn.png` and `-f227-`: three or four small pure-red specks on the fingertips and knuckles
  (x 198, y 402; x 168, y 419; x 343, y 432). Present in both frames, so not noise. Probably red leaves showing
  between the fingers; worth one look so they do not read as blood.
- N3. Frame 30: the fingers are fanned up off the moss. Film only.
- N4. Breathing, the stop, the landing shake and the late turn are all in the code now; none can be passed from stills.
- N5. The right hand at 228 is in its own shadow and reads as one dark shape with a thick black claw; the left
  hand carries the picture. Fine at phone size.
- N6. None of the fixes above needs fewer trees, leaves, hairs, samples or a smaller picture. M1, M2, S3 and S6
  all ask for more, not less.

## What I could not check
- The guide's example film (x.com unreachable). No comparison was made.
- All motion: breathing, the stop, the landing shake, the late turn, flicker, popping, sliding paws, whether the
  run reads at 30 frames a second, whether the stepped blur frames are noticed.
- The makers' measured claims (arm never past 102 %, paw slide under 1 mm).
- Frames between the ones supplied: the climb out of the hollow (1.1 to 2.25 s), the take-off, the walk to the acorn (5.8 to 6.75 s).
- 16:9 at frames 170 and 229.
- Dirt on the bark (no near bark in any round 2 still).
- I did not render, did not run any film code, lockstep.py or prompts.py, and changed no file but this one.

VERDICT: FAIL
