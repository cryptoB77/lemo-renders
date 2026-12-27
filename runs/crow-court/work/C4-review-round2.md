# C4 review, round 2 (independent reviewer, did not build the set, last round)

## Files
Opened: work/C4-review-round1.md, work/C4-fixes-round1.md, work/C4-set-spec.md, work/C4-measure.txt, work/tools/measure.py, work/shotcheck-C4.txt (view names per shot), inputs/style-guide.md, prompt.txt (STYLE GUIDE, PAINTED LOOK, BUILD RULES), look_and_light.md (targets part), set-still-1080x1920.png, all-views.jpg, all 20 files in views/ at full size, targets picture-D-frame0-target, tan-and-backlight-target, court-wide-1, bench-and-witness-box-2.
Measured only, not opened as a picture: set-still-540x960.png (same render as the 1080 still, half size).
Skipped: bored-face-target, cast-sheet-approved, hero-approved (figures, no set), layout code, audio, rules-check.txt.
I re-ran work/tools/measure.py on all 20 views and the still (read only). My numbers equal C4-measure.txt line for line; the misses are marked honestly.

## 1. Round-1 MUST-FIX
| # | Item | State | Seen in |
|---|---|---|---|
| 1 | Hook patch | PARTLY. Clean slanted edge, mouldings show through, panel went from L 59 to L 80 (median, p90 86). But it is not the brightest patch: the sky glare top left is L 86 median, p90 97; front paving L 82. Round 1 asked for L 85+ or a darker sky corner. In the 1080 still the patch (L 83) does beat the sky (L 77). | hook.jpg x 260-410, y 130-410; sky x 60-240, y 0-300 |
| 1b | Patch in the bench view | closed as a blob (no fade mid-panel), but its edges bloom about 40 px and 11 percent of the frame is L>95 | bench.jpg lower left |
| 2 | Sepia, wood, shadows | CLOSED. Wood #5F1B1A reads wine-brown against gold; hook 91 to 72, low 89 to 70, dungeon 81 to 74, still 80 to 66; bunting in three dull colours; shadows read mauve, not khaki | still, hook, low, wide, gold |
| 3 | Store room | PARTLY. Night now (L50 22), lantern in view, moon in the door: two sources, one warm, one cool. Still open: floor #533C5E and wall #3B334C are purple (a* +17 and +10; rule: slate blue, never purple or black, night shadow #2c2d3e); ceiling is L 4, near-black 11.7 percent (limit 3, was 9.7) | store.jpg floor y 620-960, ceiling y 0-60 |
| 4 | Park | CLOSED. Net lies on the grass as a dome with its shadow under it, ragged crowns, contrast 33, C90 46 | park.jpg |
| 5 | Balcony, stairs, awning | CLOSED. Both views exist; awning stands out on poles with a valance; stairs run from the balcony corner down the wall | balcony.jpg, stairs.jpg, dungeon.jpg |

## 2. New or still clumsy
- gate.jpg: the whole frame lies in the wall's shade; lower 40 percent is one grey-mauve floor (#796267, chroma 10: grey, not plum). The dullest picture of the set.
- stairs.jpg: hairline vertical seams run down the stair wall from each tread (x 285, 350, 420, 510, y 380-900). Treads read as shelves on a wall, no risers.
- box.jpg, loop.jpg: the dungeon stair opening still reads as a dark blue metal frame; the box's foot stands on its rim (box.jpg x 350-400, y 600-920). Not fixed since round 1.
- Cypress tips still stand over the wall, against what the fix note says: cushion.jpg x 300-340, y 60-130; tiers.jpg x 262, y 225; gold.jpg x 35, y 290.
- desk.jpg: a thin dark line crosses the throne back (x 150-490, y 40-80; also bench.jpg x 220-370, y 290). Portrait is still a blank blue rectangle cut by the left edge.
- exhibit.jpg: the rip is a dark flap with white stitches; the tag sticks out past the sack's outline on the right.
- store.jpg: lantern flame is a flat egg shape.
- park.jpg: two white dots remain on the grass (x 135, y 567; x 470, y 598); trunks are thin sticks under heavy crowns.
Nothing floats, nothing is cut off in a way a viewer would read as an error.

## 3. Measured misses
Matter to the eye:
- store: contrast 17, black 11.7 percent, purple floor (see MUST 1).
- gate: L50 47, contrast 9, orange-brown 83. A lighting choice, not a close object (MUST 3).
- hook: no marked miss, but the patch-against-sky order is wrong (MUST 2).
- bench: L50 77, contrast 18, L>95 11.2 percent: the blown patch plus sky. Mild.
- loop: L50 78, contrast 14: sky and pale paving, blank lower third. Mild; the black crow, the box and the tiger will add the contrast.
Come from what fills the picture, fine to the eye:
- desk (L50 21), exhibit (40), rail (42), tally (29, green 93), cushion (49), witness (49): one dark or one-coloured object close to the lens.
- box 88, stairs 88: paving or a sandstone wall fills the frame.
- gold 83, tiers 82: the wine wood sits at hue 31 degrees, one degree inside the orange-brown family, so the count tips over; the eye sees wine, gold, purple, red and blue.
Saturation C90 is 51 to 62 in the court views against 25-41 in the kit; the owner's guide says bright and saturated, so no fault.

## 4. Age read
About 9 to 12 for the empty set, up from 8 to 12: the wine wood, the duller bunting and the plain park help. It still reads as a clean mobile-game castle beside the targets (flat fills, little brushwork, toy gold balls, pure blue sky). The 13+ read must come from the figures and the acting; the owner decides this, no must-fix.

## 5. Signs
COURT, DUNGEON, EXHIBIT A, LOST: ONE TIGER: spelled right, all on the allowed list, readable at 540. Tally: 21 marks, 2 empty places. No other text. The poster shows only through the gate in gate.jpg (19b), not in the court views.

## MUST-FIX
1. store.jpg, floor (y 620-960), walls and ceiling (y 0-60): turn the floor and walls to slate blue (a* under +5, near #2c2d3e lifted), lift the ceiling to dark slate L 10 to 14 so near-black falls under 3 percent. Colour only. Breaks "slate blue, never purple or black" and the 3 percent limit; open part of round-1 item 3.
2. hook.jpg, sky top left (x 60-240, y 0-300) against the panel (x 260-410, y 130-410): the sky glare is brighter than the patch. Take the glare down to under L 80 or lift the patch to L 88, then measure both. Breaks "the brightest patch of the picture sits behind the boy's head"; open part of round-1 item 1.
3. gate.jpg, whole frame: contrast 9 against 20, L50 47 against 51. Let the sun reach the wall top or a band of the floor in front of the gate, and tint the shade plum instead of grey.

## NICE-TO-HAVE
- bench.jpg lower left: give the patch the same hard edge as in hook.jpg, keep it under L 95.
- stairs.jpg: remove the hairline seams, add risers.
- box.jpg, loop.jpg: stone rim and visible stone steps for the dungeon stair, box clear of the rim.
- cushion, tiers, gold: remove the cypress tips, as the fix note already claims.
- desk.jpg: remove the line across the throne; show the portrait whole with something in it.
- loop.jpg: a shadow or carpet edge in the lower third.
- exhibit.jpg: tag inside the sack's outline. store.jpg: flame shape. park.jpg: the two white dots.

Score: 7.5/10. Layout, staging, signs, wood colour, park and balcony are at gate level; three small light and colour faults remain.

VERDICT: FAIL
