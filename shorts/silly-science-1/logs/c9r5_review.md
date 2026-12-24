# Independent review: c9r5 no-caption test render (silly-science-1)

**Verdict: PASS.** Nothing in this render is visibly broken. 7 of the 8 requested items landed. Item (f), Haru in the statue shot, landed only partly: that is an owner decision, not a fault a viewer would see.

Reviewed: `out/c9d/silly-science-1_c9r5_nocaptions_1080.mp4` (2030 frames, 1080x1920, 30 fps) against `out/c9c/..._c9r4_nocaptions_1080.mp4`.
Method: every frame of both renders extracted at 360x640; consecutive-frame tiles for each item; crops from the 1080 file for the wave, collar, flag, Haru and the castle; a per-frame difference of new against old; Haru's shirt width measured per frame.
The picture changed only in f250-378, f590-795, f1476-1618 and f2022-2029, plus small prop changes in f800-833 and f1075-1093 (collar, flag). Everything else is the same picture as c9r4.

## The requested items

| Item | Landed | Evidence | Why |
|---|---|---|---|
| (a) 18th cut at f1537 | yes | f1516-1547 (0:50.5-0:51.6) | The wave fills the lower half of the frame on every frame through "wave." (f1520-1528) and holds to f1536. Hard cut at f1537 to Bek and the crew on the dark wet strip. No sand-only frame on either side. "Wet sand" (f1547-1558) is spoken over the wet strip with Bek in frame. The castle rises at Bek's feet from f1558 and is whole by about f1575, before "sandcastle" (f1593-1607). |
| (b) collar slides down | yes | f813-824 (0:27.1-0:27.5) | Seen on every frame: over the ears f814, across the forehead f815, down the left side of the head f816-818, at the neck from f819, settled by f821. It no longer vanishes. |
| (c) loop, no stream pop | yes | f2022-2029 into f0 (1:07.4-1:07.6) | The stream is drawn on all 8 pre-roll frames. The step f2029 to f0 measures the same as the steps beside it (mean difference 1.75 against 1.73-1.80). No pop. |
| (d) flag lighter, brighter | yes | f800-833; also f1075-1093 | Was dark red, now mustard yellow. It stands out from the red and teal blanket and can be seen at phone size. It is a dull mustard, not a bright yellow (COULD BE NICER 2). |
| (e) sand wave reads as sand | yes | f1482-1536 (0:49.4-0:51.2) | Grainy speckled texture like the mound, an uneven heaped shape with ridges, piled against the runner front and over the corner of the blue deck. It grows smoothly from f1482. The old smooth cream dome and lip are gone. |
| (f) Haru not hidden, list check seen | partly | f250-378 (0:08.3-0:12.6) | Haru is clear of Tamu, head and body, for f255 to about f300 (1.5 s). A small scroll shows in his hands at about f287-303. From about f305 he is behind Tamu's head and bandana knot again, only a sliver shows, and the tap on the list is not seen. Better than c9r4, where he was hidden for the whole shot. The builder's stated limit is honest; the real limit is a little earlier than "about f340". |
| (g) Haru push-in | yes | f610-742 (0:20.3-0:24.7) | Shirt width (360 px frame): 85 px at f610, 109 at f650, 144 at f662, 160 at f698, 171 at f742. That is 2.0x, never smaller from one frame to the next. The step tighter runs f654-662 as both arms go up. Head whole and raised hands inside the frame on every frame checked (f690, f698, f720, f728). |
| (h) F6 unchanged, mark removed | yes | f1696-1750; `qa/flaw_meta.json` | New and old frames are the same picture. The "planned" list no longer has 1712-1745, and the scan now reports f1715-1720 and f1741-1742 openly. |

## VISIBLY BROKEN

None found.

- No pop, one-frame flash, prop through a body, cut-off head or empty frame in the changed ranges.
- The new cut at f1537 is clean. The frames before it (f1529-1536) are a steady hold on the wave. The frames after it (f1537 on) have Bek's head whole in the upper third.
- All 18 cuts land on the declared frames: 87, 138, 250, 379, 447, 585, 800, 833, 960, 1094, 1126, 1216, 1313, 1537, 1621, 1810, 1829, 2022.

## COULD BE NICER (none of these is broken; all are optional)

1. **Haru in the statue shot, item (f). f305-378.** Hidden behind Tamu's head for the second half of the shot, so the list tap is not seen. A larger camera nudge is blocked by the 0.80 m camera distance check. Other ways: move Haru's mark about half a metre further to the right (changes closed C7 animation, needs the owner's word), or accept. A viewer does not miss it: the line is about the statue and dinner, and both read.
2. **Flag colour, item (d). f800-833, f1075-1093.** Mustard, not bright. A lighter, more saturated yellow would read faster. Prop colour only (C7 prop, already approved under O70).
3. **Flag on the mound. f1075-1093 (0:35.8-0:36.4).** The tiny flag (about 45 px wide at 1080) rises in front of the red-helmet hauler's head at the right, about 0.5 s after the word "flag" (f1060-1070). The new colour helps: the old red flag was lost against the red helmet. Same layout as c9r4. Fix would be camera only (frame the mound top clear of the head) or accept.
4. **Castle behind the near rope. f1567-1620 (0:52.2-0:54.0).** The thick rope in the foreground crosses the lower middle of the sandcastle, so it looks a little like a castle on a stick. The battlements still read as a castle. Same framing as c9r4 f1582-1620. Camera only: a small sideways nudge.
5. **Wave close-up details. f1484-1536.** The rope lies over the heap in three straight segments with sharp kinks. The rope's shadow on the ground has a stair-step edge (seen at f1490 at full size, faint on a phone). The heap's right outline shows a few straight facets. Set art and shadow settings only, no C7 change.
6. **Tamu's step towards the camera. f308-311 (0:10.3).** He grows about 1.4x in 3 frames. Same as c9r4. Reads as a quick punch-in on "sunset". Camera only: spread it over 6-8 frames.
7. **Quick pull-back before the wave close-up. f1454-1456 (0:48.5).** The walkers shrink by about a fifth in 2 frames. Same as c9r4. Camera only.
8. **F6 low road strip. f1715-1720, f1741-1742.** Left as it is by the owner's request. Still the top entries of the flaw scan. Mild on screen.
9. **Haru, small ease-back after the push. f742-752.** Shirt width goes from 171 px to 161 px (6 %) as his arms come down, before the flex. It is outside the requested range and is not noticeable at speed.

## The loop and the general look

- Loop: f2029 into f0 is seamless. Pose, camera, wet patch and stream all match.
- Look: clean and consistent. Colour and light hold across shots. Characters are the largest things in frame in every shot. The wave close-up now shows the thing the narration explains.
- The day-sky wave shot cuts to the warm-horizon Bek shot at f1537. This is the same light the Bek framing had in c9r4 and it reads as a new angle, not a jump in time.

## Could not check

- Sound: I did not listen to the voice. Word timing is from `words_en.json` only.
- Captions: this render has none, so caption overlap was not judged.
- Real-speed playback on a phone: judged from frame tiles, not from watching at 30 fps.
- Full 1080x1920 detail outside the crops I took (wave f1490-1536, donkey f802-828, Haru f255-372, castle f1553-1615, mound top f1050-1093, low strip f1800-1809).
- I did not re-run the checks or the flaw scan. I read their logs (`logs/c9_checks_r5.txt` RESULT PASS; scan 555 events, top ones are F6, the jug lift and lowering, and the collar entry, all known).
