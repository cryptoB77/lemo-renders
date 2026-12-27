# Parts guide for the painted sheets (boy, crow, tiger)
One picture per part is in boy/, crow/ and tiger/. The *-sheet.png files show them together. parts.json holds each part's size and its pivot (the point it turns on), in pixels from the top left of that part's picture.

What the painted part must keep:
1. The same picture shape (width : height) as the file here, 2x to 4x larger, transparent background, same file name.
2. The part in the same place and size inside that picture, so its pivot does not move. A few pixels do not matter.
3. No eyes, brows or boy's mouth on any head: code draws them. No arms or legs for the boy.
4. The same finish and light on every part: warm sun from the upper left and behind, thin light edge on the upper left. Tamu's skin #E0A06B.
5. The hidden end of each part (under the next part) is painted too, or a gap shows when it turns.

More parts than the first list in the prompt, because the rig shows them: the tiger's body (chest), its throat (inside of the mouth) and one striped front leg (foreleg = a flat strip of fur that is wrapped round the leg). far1 and far2 of the crow are optional: without them the near wing is used, darker.
Boy's pictures here are plain shapes for size only: paint him from inputs/look/hero-approved.png.

Where they go: runs/crow-court/inputs/parts/<figure>/<part>.png, or one sheet per figure with the same names; then SHA256SUMS is made again.
Needs his price and yes first. Nothing here was paid for.
