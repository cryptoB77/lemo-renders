# T7d, independent review, round 3 (the last one), 2026-12-27

Gate: C7 look, squirrel test, on the round 3 pictures (`stills/10-r3-*`). I did not make this piece and I did not
write rounds 1 or 2. I looked at the pictures first, then at the round 2 report, then at the makers' notes
(`T7d-fixes-round2.md`), and checked each line of those notes against the pictures.
Places are given as x (from the left) and y (from the top) in pixels of the picture named.

## Short answer
No must-fix is left. The three things the owner asked for at 13:07 are done, the two must-fix points of round 2
are done, and the lower half of the run shot is clearly brighter. The film now reads at phone size as a small
red-furred animal with claws: out of a hollow, along a mossy branch, a leap, a landing in leaves, an acorn held up.
The weakest picture is the last one: the hands that hold the acorn (frame 228) are thin and wiry and are the first
thing to improve. It is a should-fix, not a fail; my reasons are under S1.

## Files looked at
Every `10-r3-*` file, each opened at full size: f000-open, f030-hollow and -wide, f055-look, f106-run and -wide,
f118-run, f143-stop, f160-leap, f170-hit, f190-landing, f205-grab and -wide, f220-lift, f228-acorn and -wide,
strip, all, landing-frame-by-frame. For comparison: `9-r2-f106-run`, `9-r2-f228-acorn`, `9-r2-f205-grab`,
`9-r2-f143-stop`, and `4-light-and-mist`, `6-prompt3-same-shot`, `7-prompt4-imperfection`, `8-prompt5-animal-camera`.
My enlarged crops and side-by-side pictures are in `/tmp/claude-0/s/321376793329/scratchpad/review3/`.
The guide's example film (x.com/i/status/2135352552531108343): tried once, this session is not allowed to reach
x.com. No comparison with it was made and nothing below rests on one.

## Table: what was asked, and what the pictures show
| Asked | Result | Picture that shows it |
|---|---|---|
| **Owner fix 1 (13:07): clear fingers and claws, shorter arms, no grey dot** | **Fixed** | Fingers and dark claws: f030 (four fingers on each hand), f118, f143, f160, f205. Arms: compare `4-light-and-mist.png` (two long orange tubes) with f106. No grey dot in any picture. Small rests: S1, S3, S6 |
| **Owner fix 2: flat grey-green patch on the branch** | **Fixed** | f106, f118, f143: moss all over, no flat patch |
| **Owner fix 3: big sticker leaves floating by the lens** | **Fixed** | No large leaf hangs near the lens in any picture. Small far leaves in the air are falling leaves (N2) |
| **Owner change a (16:44): paws as one skin, claws, clumped fur, our colours** | **Fixed** as far as pictures can show | f143 (x 235-520, y 390-520), f205, f160: one furry paw without joints between pieces, fur in locks, dark hooked claws, rust colour |
| **Owner change b: one paw close-up (run and grab) looked at first** | **Could not check** | The two close-ups are not among the pictures I was given. The makers say it was done. See N1 |
| **Owner change c: brighten the lower half of the run shot, nothing darker or simpler** | **Fixed** | f106 lower half: brightness 32 before, 79 now (my own measure, 0 black, 255 white). Almost-black area 18.9 % before, 3.5 % now. Nothing looks removed |
| Round 2 M1: bare human hands in the hollow and the run | **Fixed** | f030, f106, f118: furred rust paws with claws. Side by side with round 2: `review3/cmp106.png` |
| Round 2 M2: no fingers at the stop, landing, grab | **Fixed** at 143 and 205, **partly** at 190 | f143 and f205: four claws a hand, fingers apart. f190: right paw shows three claws; left paw (x 100-185, y 680-800) is a soft furry stump with two claws, fingers not countable |
| S1 stepped blur | **Fixed** | f055, f170, f220: smooth streaks, no hard copies. It looks like camera blur |
| S2 paw cut in 16:9 at frame 30 | **Fixed** | f030-wide: both hands inside (left x 215-330, y 420-540; right x 550-700, y 350-540) |
| S3 painted look | **Mostly fixed** | Fine grain now instead of smear. Far trees in f106 and f118 are still a little blotchy |
| S4 long thin arms | **Partly** | f160 now shows shoulders and chest. f228: wrists are still very thin (about 35 px against a nut of 150 px). `-all` frames 210 and 216: two long arms from the bottom corners up to the acorn |
| S5 burnt sky, white flakes | **Fixed** | 0.00 % pure white in all sixteen stills (was 1.5 to 3.5 %). White flakes gone in f228-wide. What is left is a flat cream glow (3D list, 7) |
| S6 flat faces on the nut | **Fixed** | f205 (x 200-300, y 385-480): smooth nut, soft shine |
| S7 white slivers and white twig at frame 30 | **Fixed** | f030: branch flanks are moss, the twig is dark |
| S8 hollow rim like grey clay | **Fixed** | f000, f030: bark, a chipped lip, lichen, moss, a nest floor. Still a little regular (3D list, 4) |
| S9 brown leaf edges | **Fixed** | f190 and f205: brown, uneven edges and blotches on the large pale leaves |
| S10 veins like embossed card | **Fixed** | f190 (x 200-440, y 640-830): thin veins that branch and taper |
| S11 pale frond, smooth dome on the tip | **Partly** | Tip: fixed (f106, x 270-320, y 425-470). Pale grey-white plants are still there in the middle distance: f143 (x 150-265, y 280-335), f118 (x 30-120, y 480-545) |
| N1 unknown salmon shape, N2 red specks | **Gone** | f143 bottom left; f228 fingers |

## C7 list, item by item
| Item | Result | What I see |
|---|---|---|
| The whole animal is never shown | PASS | Only forearms, paws, and at f160 and f143 some chest fur right under the eye |
| Compare with the guide's example film | NOT DONE | x.com cannot be reached from here |
| Repeated leaves or plants | PASS with a note | No exact copy found. The four or five big cream leaves at the landing are all the same kind and colour (S2) |
| Body parts floating, clipping, or wrong for the species | PASS | Paws sit on the lip (030), on the moss with shadows (106, 118, 143), on the leaves with shadows under each claw (190, 205). The acorn lies in the leaves with a shadow (205) and is held, not hovering (228). No clipping seen in any still |
| Horizon, scale, wide-lens near-ground view | PASS | Low, wide, level. The acorn is about one and a half paw widths: right |
| Near things sharp | PASS | 143, 205, 228: paws and acorn sharp, forest soft. 030 and 190: the hands are a little softer than the bark and leaf beside them (they are moving) |
| Subject readable on a phone | PASS | Every still read at once at its real size. 228 reads as "claws holding an acorn" (see S1) |
| 9:16 within 8 to 80 % of the height | PASS with one fault | Hands at 030: 60-73 %. 143: 41-54 %. 160: 26-35 %. 190: 67-83 %. Acorn at 205: 39-50 %, at 228: 44-61 %. **Fault:** in the run the hands are often lower: f106 right hand 76-89 %, f118 both hands 80-100 % (S4) |
| 16:9 keeps the subject inside | PASS for the four given | 030, 106, 205, 228 wide: hands and acorn inside. f106-wide: the right hand touches the bottom edge (x 505-590, y 445-540). No 16:9 picture was given for 143, 160, 170, 190 |

## MUST-FIX
None.

## SHOULD-FIX (most important first)
- **S1. The hands in the last picture look like wire tongs.** `10-r3-f228-acorn.png`, left hand x 140-280,
  y 490-720, right hand x 280-400, y 500-720; the same in `-wide`. Enlarged: `review3/c228.png`. Each hand shows
  only two fingers. They are as thin as twigs with ragged fur, they stand off the nut in open hoops, and two long
  black claws (about 50 px, three times as long as a finger is thick) lie flat across the front of the nut
  (x 223-277, y 520-533 and x 280-333, y 533-547). Black ragged bands run down the inside of both hands
  (x 165-190, y 590-700 and x 350-375, y 600-720): bare dark skin where the fur stops. In round 2 this was the one
  frame where the hands read best; now it is the weakest hand frame, and it is the picture the film ends and
  holds on. Why it is not a must-fix: slender fingers, long dark curved claws and a bare palm are a squirrel's own,
  nothing floats or cuts into the nut, and at phone size the picture still reads at once as a small clawed animal
  holding an acorn. To fix, adding only: let three or four fingers of each hand lie on the nut so the nut rests
  in the hands, give the fingers the fuller short fur they have at frame 143, make the bare palm skin a grey-pink
  instead of black, and keep the claws the length they show at 143.
- **S2. The big pale leaves under the hands look like sheets of paper.** f190 (x 60-540, y 600-960),
  f205 (x 0-180, y 470-600 and x 60-360, y 690-940), f228 (x 130-420, y 820-960). Flat, cream, all one kind, with
  pink-brown stains like watercolour; in f190 they fill the lower half. Give them curl, some different colours
  (brown, orange, green-yellow), a rib that stands up, and mix smaller leaves over them.
- **S3. Left paw at the landing has no fingers to count.** f190 (x 100-185, y 680-800). Fur and colour are right;
  spread the fingers as on the right paw.
- **S4. In the run the hands sit in the lowest fifth of the 9:16 picture much of the time.** f118 (both hands
  y 765-960), f106 (right hand y 730-850), `-all` frames 96, 102, 108. That is where a phone app puts its buttons
  and text. The makers' note says "43 to 80 percent"; f106 does not match that. Carry the hands a little higher in
  the picture, or look down a little more.
- **S5. The acorn's cap is pale grey-white and too regular.** f205 (x 255-320, y 375-475), f228 (x 240-370,
  y 425-545). Round even bumps in neat rows, like a golf ball or a knitted hat, and a white stalk. Make the cap
  brown-grey, the scales uneven and overlapping, a few chipped.
- **S6. Black shadow on the branch in the run.** f106 (x 180-300, y 690-960): the moss in the animal's shadow is
  almost pure black (the blue part of the colour is zero). Let some green show in the shadow. This asks for more
  light there, not less anywhere.
- **S7. Pale ribbed shape in the leap.** f160 (x 450-540, y 60-130): reads as a tin roof. The makers say it is
  the underside of the branch end. Give it bark and moss or keep it out of the picture.
- **S8. Pale grey-white plants in the middle distance.** f143 (x 150-265, y 280-335), f118 (x 30-120,
  y 480-545), f106 (x 35-90, y 410-440).
- **S9. No 16:9 pictures of the stop, leap, landing.** The 16:9 film now looks 10 degrees lower during the run
  than the 9:16 one, so it is a film of its own and needs its own check before it is used.

## NOTE
- N1. Owner change b (the paw close-up first): put the two close-up pictures in the stills folder so the owner
  can see them. I could not confirm this step.
- N2. Small leaves in the air are falling leaves by the makers' account: f106 (an orange dot at x 478-498,
  y 478-496), f106-wide (x 690-710, y 195-213). In a still they look stuck on. Whether they read as falling can
  only be judged in the film. They are small and far and are not the owner's "sticker leaves".
- N3. f143 (x 335-385, y 505-525): a tan pointed blade sticks out under the left wrist. It is a leaf, but it can
  be read as a bare thumb.
- N4. f220 (x 410-525, y 760-780): a dark band across the right upper arm, like an armband. A shadow edge between
  rust and pale fur. Check in the film.
- N5. Claws are light grey in the run (f106, f118) and dark at 030, 160, 205. It is shine and blur, but worth a look.
- N6. f106 is no longer the exact shot the owner saw in the Prompt 3 round: the head is 2.6 cm higher and looks
  down more. That was done to show the hands from above. The three fixes can still be seen in it.
- N7. Added by the makers without a prompt asking: falling leaves, small leaves that jump at the landing, the
  acorn held cap up, a calm hold in the last 13 frames, a lower look for 16:9. None of these hurts the look.
- N8. None of the should-fix points needs fewer trees, leaves, hairs, samples or a smaller picture.

## The 10 things that still read as 3D, worst first
1. The wiry hands on the acorn with black bands and blade claws (f228; S1).
2. The big flat cream leaves at the landing, like paper (f190, f205, f228; S2).
3. The acorn cap: pale, even bumps in rows, white stalk (f205, f228; S5).
4. The inside of the hollow: even stepped ribs in one tan colour, like carved sandstone
   (f000, x 20-130, y 280-640); the lip breaks into pale blocky chips like plaster (f030, x 330-540, y 450-600).
5. The moss is one smooth even green coat: at f030 the branch is a clean green cone (x 40-330, y 200-610), in the
   run it streaks like green fur. Few twigs, bare bark spots or leaves break it.
6. The black block of shadow on the branch (f106, x 180-300, y 690-960; S6).
7. The flat cream glow in the top left of every outdoor picture (f106 x 0-150, y 0-420; f055 the whole left
   half; f190 x 0-130, y 0-250). No longer burnt white, but an empty area with no sun, rays or branches in it.
8. Far tree trunks are smooth straight poles with a white stripe down the sunny side
   (f106 x 445-475, y 40-400; f118 x 445-470, y 0-380).
9. The animal's own fur right under the lens is a smooth pale band (f030 y 880-960, f143 y 800-960); at f160 the
   two upper arms meet in a neat V with a grey patch (x 60-200, y 640-800), like a pair of trouser legs.
10. Far litter is small round pink-orange flakes of one size, like confetti (f160 x 150-420, y 380-800;
    f106 right side), and the tin-roof shape at f160 (S7).

## Prompt sentences that were not done, merged or skipped
### P3
- "Look at this still like a nature photographer." Done (T7a).
- "List the ten things that give it away as 3D, from the worst to the smallest." Done (T7a).
- "Fix the first three": done in the pictures (moss, fur, leaves by the lens; and the sky is no longer burnt).
- "and show me the same shot again.": done in the Prompt 3 round. The round 3 frame 106 is the same moment with
  a changed head height (N6).
### P4
- "leaves with holes and brown edges": brown edges done (f190, f205). **Holes: I cannot point to a clear hole in
  any round 3 picture**; there are small dark specks on the pale leaves (f205, x 60-200, y 700-800) that may be
  holes. Round 2 showed holes clearly (frame 228 then). Partly shown.
- "uneven moss": done at f030 and f143 (lumps and cushions). In the run it looks even (3D list, 5).
- "dirt on the bark": done on the hollow lip (f030: grit, lichen, moss). No other bark is near enough to judge.
- "dust in the light": done (specks in f160 and f106-wide).
- "plants that are all a different size and angle": done as far as the pictures show.
- "Nothing should repeat.": no exact copy found; the big cream leaves are too alike (S2).
### P5
- "Make the camera move like an animal's head.", "It breathes", "it stops to look", "it shakes on landing",
  "it is a little late when the body turns": cannot be judged from stills. Signs that fit: f143 shows the stop
  with planted paws, f170 the blur of the hit, frames 171-174 of the landing sheet settle, 175 is a quick look.
- "Add motion blur": done, and it now looks like camera blur (f055, f170, f220).
- "and keep only the near things in focus.": done (f143, f205, f228).
- No step merged or skipped.

## The makers' notes, checked against the pictures
True in the pictures: every row of the first table except as marked "partly" in my table above (M2 at 190, S4,
S11). Also true: both hands on the lip at 030; hands on top of the branch; the fist is gone; the acorn lies in
the leaves; the ending is held still (`-all` frames 228, 234, 239 are the same picture); the nut is chestnut with
a small shine; no bare soil behind the acorn; daylight inside the hollow (f000); the landing frames 167 to 171
now show hands coming down (`-landing-frame-by-frame`), though as brown blurs.
Does not match: "hands at 43 to 80 percent of the height" in the run (f106 right hand reaches 89 %).
The brightness table: my own measures use another formula but agree in every case I checked (run lower half
32 to 79; hollow lower half 42 to 95; pure white 0.00 % everywhere).
Cannot be checked from pictures: 182,000 hairs a paw, 7,264 moss cushions, 24 more leaves, hands slide 0.00 mm,
claws at most 1.4 mm into the moss, forearms in the moss at 5 of 1,025 moments, fingertips within 5 mm of the nut,
64 to 96 samples, 473 seconds a picture, and the paw close-up done first.

## What I could not check
- The guide's example film (x.com is blocked here).
- All movement: breathing, the stop, the landing shake, the late turn, whether the run reads at 30 frames a
  second, whether falling leaves read as falling, sliding or popping, flicker of the grain from frame to frame.
- Sound.
- Frames between the ones given at full quality (the `-all` sheet is only good for poses and places).
- 16:9 at the stop, leap, hit and landing.
- The makers' counts and measurements listed above, and owner change b.
- I did not render, did not run film code, lockstep.py or prompts.py, did not use git, and changed no file but
  this one.

VERDICT: PASS
