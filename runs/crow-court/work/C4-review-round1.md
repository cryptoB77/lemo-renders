# C4 review, round 1 (independent reviewer, did not build the set)

## Files
Opened: work/C4-set-spec.md, work/C4-measure.txt, work/rules-check.txt, work/shotcheck-C4.txt, work/tools/measure.py, look_and_light.md (all), inputs/style-guide.md, prompt.txt (STYLE GUIDE, PAINTED LOOK, BUILD RULES, shot table), set-still-540x960.png, set-still-1080x1920.png, all-views.jpg, views/hook, low, dungeon, gold, bench, store, park, box, loop; targets picture-D-frame0-target, tan-and-backlight-target, court-wide-1, bench-and-witness-box-2.
Seen only as the small tile in all-views.jpg (no large file exists): cushion, exhibit, witness, tiers, gate, wide, rail, desk, tally.
Skipped: bored-face-target, cast-sheet-approved, hero-approved (figures only, no set), layout code, audio.
I re-ran work/tools/measure.py on the 9 large views, the still and 3 targets (read only, nothing rendered).

## My measurements (measure.py)
| View | L50 | L90-L50 | C90 | L<5 | orange-brown | Verdict |
|---|---|---|---|---|---|---|
| set still | 68 | 20 | 63 | 0.1 | 80 | on the limit |
| hook | 47 | 40 | 63 | 0.1 | **91** | hue fail |
| low | 59 | 29 | 50 | 0.3 | **89** | hue fail |
| gold | 62 | 21 | 63 | 0.1 | **86** | hue fail |
| dungeon | 65 | **15** | 60 | **4.0** | **81** | 3 fails |
| bench | 66 | 28 | 59 | 0.1 | 78 | ok |
| box | 64 | 21 | 44 | 0.2 | **96** | hue fail |
| loop | **79** | **13** | 48 | 0.2 | 68 | too bright, flat |
| park | 72 | **15** | 67 | 0 | 18 (green 61) | flat |
| store (night) | **40** | **8** | 24 | **9.7** | 20 (pink-red 36) | not a night |
| target picture D | 48 | 40 | 36 | 1.7 | 60 (pink-red 26) | reference |
C4-measure.txt lists only 7 of 18 views, by number not by place, and prints the failing numbers (91, 86, 84, 82, contrast 15/8/16, black 4.0/9.8) with no fail mark.
Hook view patches (L*): sky top left 88, stone wall 69, paving 64, honey panel 59, COURT plaque 32, dark panel 24.
Still colours: sky #7DC6F7 (target #94D5FB, fine), wall #C7A168 (target #E5C58A, darker, fine to the eye), paving #F0CC94, wood #521B0A (hue 44 deg = orange-brown, not wine), shadow on paving #95805F (grey-khaki; rule: plum #4a293b, never grey).

## Spec, row by row
| Part | Result | Note |
|---|---|---|
| Paving, carpet | present | slabs, joints, carpet with gold edges. Shadows on it are grey |
| Pit | present | dark blue blocks; depth not visible |
| Trapdoor | present | two doors, gold edge, iron hinges, open upward (hook, low) |
| Dock | present | 20 bars, gold balls, top ring, sunk in hook/wide, no roof |
| Witness stand | present | post, cap, iron plate, lever, red knob, chair beside. In the approval still the post is hidden behind the bars |
| Pillar, cushion, sack | present | "tassels" are solid gold knobs; tear is a black zigzag that reads as teeth; EXHIBIT A fine |
| High bench | partly wrong | panels, mouldings, cornice, throne, steps present. COURT is a bolted plaque, not carved, and covers a moulding. Honey panel too dark (MUST 1). Wood is brown, not wine (MUST 2). Portrait is a blank blue frame, cut at the edge of the desk view. Back panels beside the throne are uneven blocks. 5.2 m / 3.02x taken from rules-check; margin 2 cm, and I cannot tell whether it is measured to the cornice or the crest |
| Dungeon | present | gatehouse, sign, door swings, black inside. Torch is a few pixels |
| Balcony | not verifiable | brackets, balustrade, arch seen from below in dungeon.jpg only. Awning reads as a striped band painted on the battlement. Stairs down in no view. No balcony view (MUST 5) |
| Spectators | present | two tiers, left back |
| Rail | present | front right, turned posts, wide top |
| Walls | partly | battlements, 3 towers seen, slits, banners, arched gate. No gate leaves |
| Living parts | cannot judge | stills only; rays and bunting exist |
| Light | partly | sun direction and rays ok; shadow colour wrong (MUST 2) |
| Beyond the gate | partly | walls, trees, box, poster present. The "stone stair" reads as a square hole with a rim strip that runs across the foot of the box |
| Store room | wrong | MUST 3 |
| Park with net | wrong | MUST 4 |
| Tally board | present | 21 marks, 2 empty places |
| Paper world | not shown | no view; it is due at C5 |

## Staging
Dock in front of the bench: yes. Post with lever left: yes. Empty chair beside it: yes. Cushion pillar right: yes. Dungeon door behind it: yes. Balcony right wall: yes, a sliver in the still. Gate at the back: yes. COURT readable at 540: yes, and it sits beside the head position. Brightest patch behind the boy's head in the hook view: NO.

## Age read
The court reads as a clean mobile-game castle, about 8 to 12, younger than picture D: candy saturation (C90 60 to 64 against 36 in D), yellow-orange everywhere, two rows of five-colour bunting (the owner already named bright bunting as a cause), glossy toy gold. The park (ball trees, daisies) reads preschool. MUST 2 and 4 are the fix; nothing here is baby-show on its own.

## Signs
COURT, DUNGEON, EXHIBIT A, LOST: ONE TIGER: all spelled right, all on the allowed list, Archivo Black. No other text found. Banners carry a crown, no words. LAW, WELCOME, WANTED are props not in these views.

## MUST-FIX
1. Hook patch. hook.jpg, panel at x 295-365, y 140-370: L 59, darker than sky (88), wall (69) and paving (64). Rule: brightest patch of the picture behind the boy's head. Raise the panel to clearly the brightest area (L 85+), or darken the sky corner and wall. Same patch in bench.jpg (lower left) is an airbrushed blob that fades out mid-panel and spills over the moulding: give it one clean sun edge.
2. Sepia cast and wrong wood and shadow colour. hook 91, low 89, gold 86, box 96, dungeon 81 percent orange-brown (limit 80; picture D 60). Visible to the eye: wall, floor, wood and gold merge into one yellow-brown. Change: bench, doors and trapdoor to real wine (red-violet side, as in D, which has 26 percent pink-red; ours 0 to 1); cast shadows to plum near #4a293b instead of grey-khaki #95805F (worst in box.jpg, tiers, gate: the floor looks dirty); add cool sky fill; bring big surfaces down toward C90 about 45 to 50; cut the bunting to two or three duller colours. Then measure all 18 views by name and mark fails.
3. Store room. store.jpg: L50 40 (night interior 8 to 22), contrast 8, no lantern in view (spec: one lantern), mauve cast (36 percent pink-red; rule: slate blue, never purple), 9.7 percent near-black at the ceiling. Flat and cheap. Make it night: slate-blue walls, one warm lantern in frame at figure height, moonlight through the door, dress the shelf.
4. Park. park.jpg: contrast 15, C90 67; the net hangs in the air at x 350-450, y 520-640 with its shadow lying apart, which reads as floating; ball trees and daisies read preschool. Lay the net on the ground or on a pole until a figure holds it, deepen tree and ground shadows to reach 20, mute the green.
5. Balcony. No view shows it, though 2b and 6b play there. The awning in dungeon.jpg (top right) reads as a painted stripe, not cloth standing out from the wall; the stairs the king and cook walk down are in no picture. Add a balcony view and a stairs view; fix the awning.

## NICE-TO-HAVE
- dungeon.jpg: door opening is 4 percent pure black; use dark slate blue. Torch beside the door is too small to read as the light source of 2c and 11a.
- set still, top right (x 1010-1080, y 480-530): a stray dark diagonal line in the sky. Green cone tips poke over the wall (still x 905, y 620; cushion view top) and read as spikes.
- set still: the bunting rope hangs across the throne crest where Haru's head and wig will be; move the rope.
- COURT: carve it into the panel or keep the plaque off the mouldings.
- Gate: add the open leaves the spec names.
- Lane (box.jpg, loop.jpg): make the stair read as a stair; the rim strip crosses the box's foot. loop.jpg lower third is one blank slab and L50 79.
- Sack tear: jagged cloth, not black teeth. Cushion: hanging tassels.
- Back panels beside the throne: one finished shape. Show the portrait whole in the desk view.
- Approval still: sack and tag hidden behind the rail, post hidden behind the bars.
- State what the 5.2 m is measured to; 3.02x leaves no margin.

Score: 6/10. The court layout, staging and signs are right and the build is solid; colour, the hook patch and the two side places are not at gate level.

VERDICT: FAIL
