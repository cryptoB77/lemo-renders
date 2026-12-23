# Independent review: c9r4 no-caption test render (silly-science-1)

**Verdict: PASS WITH CONDITIONS.** 6 of the 9 requested items landed. Two did not land well enough for a viewer (the wave pan and Haru's push-in), and F6 did not change the picture at all.

Reviewed: `out/c9c/silly-science-1_c9r4_nocaptions_1080.mp4` (2030 frames, 1080x1920, 30 fps), against `out/c9b/..._c9_nocaptions_1080.mp4`.
Method: every frame of both renders extracted at 360x640; consecutive-frame tiles for each fix; crops from the 1080 file for the donkey, jug and swing; a per-frame difference of new against old.
The difference shows where the picture changed: f190-201, f246-249, f587-799, f807-832, f1094-1105, f1478-1615, f1837-2007. Everything else is the same as the previous render.

## The 9 requested items

| Item | Landed | Evidence | Why |
|---|---|---|---|
| F1 collar flies in | yes | f807-815 (0:26.9-0:27.2) | Ring enters at the top edge at f807, is seen for 9 frames, sits on the head at f815. No one-frame flash. |
| F2 jug stays in hand | yes | f238-249 (0:07.9-0:08.3) | Jug is drawn in front of Tamu on every frame up to the cut at f250. |
| F3 jug spin at the mouth | yes | f192-204, f229-239 | Lift and lowering are continuous, no flip between frames. Lip on the mouth f205-228. |
| F4 wave pan no longer whips | partly | f1516-1582 (0:50.5-0:52.7) | The whip is gone. But the pan now starts 14 frames earlier, so the wave leaves the frame on the word "wave", and the empty stretch doubled (MUST-FIX 1). |
| F5 bowl-to-jug swing | yes | f1882-1922 (1:02.7-1:04.1) | Smooth. The donkey walks in from f1905 as a solid shape, no leg flicker. |
| F6 road-strip edge and shadows | no | f1696-1750 (0:56.5-0:58.3) | New and old frames are the same picture (mean difference 0.5 grey levels of 255 at most). The fix changed nothing on screen (SHOULD-FIX 1). |
| F7 ring shadow | yes | f800-833, f1094-1125 | No ring-shaped shadow on the sand in either shot. It was there in the old render at f821-832 and f1094-1104. |
| F8 donkey flag | yes | f800-833 | The flag sticks out sideways from the mouth corner, clear of the eyes and face. It is small and dark red against the red-striped blanket, so it is hard to read on a phone. |
| O68 Haru | partly | f585-800 (0:19.5-0:26.7) | The tighter shot at the flex landed (f747-799, about 1.45x larger, head whole, fist in frame). The slow push-in is not visible (MUST-FIX 2). |

## MUST-FIX

**1. Wave pan: the wave leaves on its own word, then about 1 s of empty sand. f1516-1556 (0:50.5-0:51.9). Camera only.**
- "wave." is spoken f1520-1528. The pan starts at f1516. The wave is a sliver at the top edge by f1520 and gone by f1524. The old render held the wave until f1530.
- f1524-1555 (32 frames, 1.07 s) shows only sand, a rope and sky. No character, no statue, no wave. The old render had about 14 such frames.
- "Wet sand" is spoken f1547-1558 over dry dune. Bek enters as a sliver at the right edge at f1555 and reads from about f1562.
- The builder's stated limit ("still crosses about 1 s of empty dune") is not acceptable as it stands: it is the longest subject-free stretch in the film and it sits on spoken words.
- Fix, in order of preference:
  - (a) Ask the owner for an 18th cut at about f1537, in the 19-frame gap between the two sentences: hold the wave close-up through f1530, then cut to Bek and the castle. The cut limit is 17 and all 17 are used (O46), so this needs the owner's word.
  - (b) No new cut: start the move at f1528, not f1516, and route it low along the rope and the dark wet strip so the strip fills the frame while "Wet sand" is spoken, with Bek readable by f1560. Accept a turn of up to about 6 deg/frame (it was 9.8, now 4.8).
- Neither changes closed C7 animation.

**2. Haru's slow push-in does not read. f610-742 (0:20.3-0:24.7). Camera only.**
- The owner said the shot "holds almost the same frame". In this render Haru's shirt is 95 px wide at f610 and 107 px at f717 (360 px frame). The old render had 90 px and 110 px. The framing for these 4.4 s is the same as before.
- He still grows and shrinks with each line (f639 107 px, f651 94 px, f693 120 px, f699 104 px), so there is no steady move towards him.
- "A tighter shot when his arms go up": both arms go up at f655-699 ("And then even more men!"). The tighter framing only comes at the flex, f747.
- Fix: a steady push with no pull-back, so that Haru is at least 1.35x larger at f742 than at f610. Or step tighter at about f655 when both arms rise, then tighter again at the flex. Keep the head whole and the raised hands in frame (R2-2).
- No C7 change.

## SHOULD-FIX

1. **F6 is reported as fixed but nothing changed. f1696-1750.** `qa/flaw_meta.json` marks f1712-1745 as "planned", and that range holds the F6 frames (f1716-1719, f1741-1742), so the scan can no longer flag them. What remains on screen is mild: the corner of the dark strip sweeps out of frame in 3 frames (f1716-1718), and the thin rope's kink shifts at f1741-1743. A viewer is unlikely to notice. Tell the owner F6 was left as it is, or ease the camera's forward speed over f1708-1722. Camera only.
2. **Collar after it lands. f815-822 (0:27.2-0:27.4).** On the head at f815, gone behind the head at f816, back at the neck from f819. It reads as "hit and vanish". Fix: let it slide down the side of the head over 3-4 frames. This changes C7 animation and needs the owner's word. Same as the old render.
3. **Haru hidden behind Tamu in the statue shot. f262-378 (0:08.7-0:12.6).** Only a sliver of Haru shows at Tamu's right shoulder, so his list check (row 5) is not seen. At f308-311 Tamu grows about 1.4x in 3 frames. Same as the old render. Fix: a small sideways camera nudge. Camera only.
4. **Loop. f2022-2029 into f0.** Pose, camera and wet patch match. The water stream is absent in f2022-2029 and appears at f0, a small pop on each loop. Fix: draw the stream in the last 8 frames (prop change in C7, needs the owner's word), or accept.
5. **Flag contrast. f800-833.** See F8 above. A lighter or brighter flag would read better (prop change, owner's word).

## The builder's two stated limits
- Empty dune in the slowed pan: **not acceptable**, see MUST-FIX 1.
- Jug lowering f230-243 still fast: **acceptable**. It takes about 10 frames, every frame is continuous and the jug stays in his hand. It reads as a quick cartoon drop.

## Nothing else broken
- No new pop, one-frame flash, prop through a body or cut-off head in the changed ranges.
- Haru's flex shake (f762-799) is larger on screen in the tighter framing but still reads as intended.
- All 17 cuts land on the declared frames.
- General look: clean, consistent colour and light. Characters are the largest things in frame, apart from the stretch in MUST-FIX 1.

## Could not check
- Sound: I did not listen to the voice. Word timing was taken from `words_en.json` only.
- Captions: this render has none, so caption overlap was not judged.
- Real-speed playback on a phone: I judged from frame tiles, not from watching at 30 fps.
- Fine detail at full 1080x1920 outside the crops I took (donkey f806-831, jug f190-246, swing f1902-1934, low line f1714-1744).
- I did not re-run the checks or the flaw scan. I read their logs.
