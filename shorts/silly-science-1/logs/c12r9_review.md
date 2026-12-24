# C12 round 9 - independent review of the mound shot (f960-1094, 0:32.0-0:36.5, rows 16-17)

Reviewer did not build the shot. Looked at: out/c11/silly-science-1_en.mp4 (finished file, with captions),
frames f945-1104 extracted, every frame at f957-962, f1060-1096; old pieces out/c11/old9/p016-p018 for the
same frames. Tiles, face/flag crops and per-frame measurements in the session scratchpad (review_r9/).

## Verdict: PASS (no MUST-FIX)

## What was asked, and what the frames show
1. Flag clear of every face, against the dune, f1076-1093: YES. The flag appears at f1076 (on "TOP") to the
   right of the red-cap hauler's head, pole and pennant wholly on the dune band, in all 18 frames. It never
   touches a face; the smallest gap between pennant tip and his head is about 10 px (f1079-1081), 40+ px later.
   Old version: the pole and pennant sat across his face and cap in every frame f1076-1093.
2. Red-cap hauler's eyes and mouth to f1090: YES. Both eye strokes and the small mouth mark are visible in
   every frame to f1093. The mound crest only reaches the very bottom of his chin from about f1089.
   Old version: the mound hid the lower face by f1088-1090 as well as the flag crossing it.
3. Push-in: YES, continuous and visible. Red-cap head area grows 1.9x (about 1.38x in width) from f964 to
   f1093; Tamu's head about 100 px -> 140 px wide. Tamu's left edge moves 7, 7, 8, 7, 8, 8, 8, 8, 8, 9, 8, 9,
   9, 10, 11, 9, 11, 12, 11 px per 6 frames: no step, no stall, a gentle ease-in, head height steady
   (y 830-842). On a phone it reads as a slow move toward the mound top, not as a locked frame.
   (The Bek shot push is 1.6x; this one is a bit gentler but clearly more than a drift.)
4. Animation, cuts: the flag still lands on f1076, hauler and Tamu poses match the old pieces frame for frame;
   no added cut inside f960-1093.
5. Joins: f959/960 and f1093/1094 are the same hard cuts as before, no flash, black or repeated frame.
   f1094 onward matches the old piece (mean luma difference 0.4 outside the caption band).
6. Captions: one word, same place (y 1344), over the mound or Tamu's legs, never on a face. "TOP" is on
   screen when the flag lands.

## Anything newly broken?
- Heads cut by an edge (O27): a third hauler's white head pokes in at the right edge twice:
  f1068-1075 (8 f, a sliver about 12 px wide) and f1088-1093 (6 f, up to about a third of the head, 45 px).
  14 frames in all, inside the 20 f crew allowance (C8-1), and the second runs into the cut. Not in the old
  version. See SHOULD-FIX 1.
- Tamu: head whole and face clear in every frame (nearest the left edge at f1093, still 110 px inside).
- Props in the lower-centre (O25): none new. The sledge beam at lower-left f960-1040 is as before and
  thinner than a head; it leaves the frame as the camera pushes.
- Mound size (O61): it grows with the push to roughly 35-40 % of the frame at f1093. By the same rough
  colour measure the old version ended as large or larger, so this is not a regression; both faces clear.
- Jumps or flicker: none found.

## MUST-FIX
None.

## SHOULD-FIX (optional, none blocks release)
1. f1068-1075 and f1088-1093: the third hauler's head at the right edge. A camera aim about 0.5-1 degree
   further left in f1065-1093 (or the push ending a touch tighter on the left) would keep it wholly out;
   only do it if the flag stays at least as far inside the frame as now (pole is about 115 px from the edge).
2. f1076-1093: the flag is small (pennant about 65 px wide, pole about 150 px tall) and ochre on a tan dune,
   so it is low in contrast, and it is on screen 0.6 s. It reads now, which it did not before, but it is
   still a small gag. Making it bigger or brighter is an art/animation change, outside this camera-only
   instruction; note for the owner only.

## Better or worse than the old version
Better, clearly. The old shot was a locked frame with the flag pole across the red-cap hauler's face; the new
one moves toward the mound top, the flag stands alone against the dune, and both faces stay readable.
The only thing the old version did better is the clean right edge (no third head poking in).
