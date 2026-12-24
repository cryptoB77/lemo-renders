# silly-science-1, fix round: independent review

Reviewed file: `out/fr/silly-science-1_fr_en.mp4` (and the no-captions twin), against `out/c11/silly-science-1_en.mp4`.
Judged from the rendered files only. No source file was edited.

## Verdict: PASS WITH CONDITIONS

Six of the eight changes are done cleanly. F8 is only partly done: the three zooms have the right time, speed, size and sharpness, but two of them do not show the thing the owner named. Nothing is glitched, frozen or popped.

## F1-F8

| # | Status | New time | Evidence |
|---|---|---|---|
| F1 push in on straining faces | Done (modest) | 0:24.8-0:28.6 | Camera now travels in through the shot. At the last frame before the cut (frame 855) the nearest head is about 285 px wide against about 210 px in the old cut, so about 1.35x. Faces read better, but it is still a medium-wide shot with sky over the top 40 %. |
| F2 clear "first" at the cut | Done | 1:00.2 | Last frame with a caption is 1805; the cut to the opening shot is at frame 1806; frames 1806-1812 carry no caption. Loop into frame 0 is clean. |
| F3 whole statue, head in frame, brighter | Done | 0:36.2-0:38.4 | New shot from the sunlit side: whole statue, head and face in frame, pale stone against blue sky. "hadn't moved" reads. See should-fix 3 and 4. |
| F4 1.12x faster | Done | whole film | 1813 frames, 60.43 s (old 2030 frames, 67.67 s). All 20 cuts sit at old frame / 1.12. No duplicated frames and no single-frame spikes in a full frame-difference scan. Voice 67.67 s to 60.43 s (ratio 1.12); median voice pitch 149.5 Hz in both old and new voice files, so pitch is unchanged. |
| F5 captions mixed case, smaller | Done | whole film | Mixed case, one word at a time. Median caption box height 84 px against 92 px before; widest word 480 px against 658 px. Centre unchanged at x 540, y 1344. |
| F6 coloured garments | Done | whole film | No white lower halves found on Tamu, Haru, Bek, the red-helmet man, the front crew, the striped man, the purple man or the distant row at 0:55.6. Each has a coloured lower garment or band. |
| F7 saturation 80 to 100 | Done | whole film | My own measure (every 5th frame): 80.7 to 98.9. Pure-white pixels in the top half fell from 3.6 % to 2.8 %; pixels with any one channel at maximum rose slightly, 7.8 % to 9.1 %. Sky is not blown out. |
| F8 three snap zooms | Partly | 0:05.4, 0:15.4, 0:22.6 | Timing, about 0.25-0.3 s in, about 3x, return and sharpness are all right (lines are crisp at full size, no upscaling blur). Holds: Tamu about 0.77 s, Bek about 0.75 s, Haru about 0.63 s (shortened to clear the cut at 0:23.8, as the builder says). But all three are aimed at the eyes, which is wrong for two of them: see must-fix 1 and 2. |

Other checks
- Caption sync: at 31 of 37 sentence or phrase starts the caption appears within 0.05 s of the voice onset. The other six are limits of my detector, not drift; I looked at 0:36.8-0:38.4 by eye and each word is on time.
- Standing rules: no on-screen text other than captions; haulers walk (about 0.6 s per step, no airborne frames in the 0:39.4-0:41.4 and 0:48.6-0:50.6 strips); no music (the mix drops to -50 to -60 dB in voice pauses apart from short effects).
- Audio: no clipping (peak 0.76), no new pops against the old mix, tail ends in silence.

## MUST-FIX

1. **Bek zoom (0:15.4-0:16.5): the smirk is under the caption.** The owner asked for the doubter's smirk. The zoom centres on his eyes, which puts the mouth at the caption line, so "desert", "Are" and "we" sit on top of the smirk for the whole hold. Re-aim lower so the mouth lands clear above the caption band.
2. **Haru zoom (0:22.6-0:23.5): the flex is not in the frame.** The owner asked for Haru's flex. The arm goes up at 0:22.2-0:22.4, then the zoom goes to his squinting face and the arms are out of frame for the whole hold. About 40 % of the frame is blank forehead and the features sit in the right third. Re-aim to hold the flexing arm with the face.

Both are camera-target changes only. They would also cut the amount of cream face in frame, which is what trips the near-white check (see O88 below).

## SHOULD-FIX

1. **Tamu zoom (0:05.4-0:06.4):** the surprised eyes are clear for about 0.4 s, then the jug swings across and covers most of the frame for the rest of the hold. Consider starting the zoom a few frames earlier or aiming so the eyes stay clear of the jug.
2. **F1 could go tighter.** The push-in is real but mild. If the owner meant a close shot of faces, about 1.35x will not feel like it.
3. **F3, Bek at the left edge (0:36.2-0:38.4):** he stands half out of frame, side-on, with his head cut by the edge in the first frames. The builder flagged this (O87). Move him or the frame edge.
4. **F3, last 0.4 s of the owner's window (0:38.4-0:38.8):** after the cut the old dark framing returns, with the statue in shadow and its head cut off. The line has finished by then, so it does not hurt the read.
5. **Haru zoom leaves 2 frames of wide shot** (frames 713-714) before the cut at 715. It reads as a flicker frame by frame; harmless at speed.
6. **SRT file:** cue 36 is the single word "pull." for 0.2 s, and cues 6-7 and 41-42 break mid-phrase. Re-flow if the SRT will be uploaded.
7. Pre-existing, not from this round: stair-stepped shadow edge on the sand at 0:44.5 (same in the old cut).

## Opinion on O88 (near-white FAIL inside the zooms)

The cause is correctly identified. The fail happens only at 0:15.5-0:16.0 and 0:22.5-0:23.0, and only because a cream face fills the frame at 3x. The picture is not blown out there: the face is cream, not clipped white.

I do not think the owner's rule covers it as written. O87 quotes the rule as approving a "camera check (cut count, roll, still frames)" that fails only because of F1, F3 or F8. Near-white is a picture check in the rulecheck, not one of the camera checks listed. The builder was right to flag it instead of marking it approved, and it should stay a flag: `fr_rulecheck.txt` still ends in RESULT: FAIL, and this should not be reported as a pass until the owner says yes.

It may also go away without shrinking the zoom. Must-fix 1 and 2 move the aim off the forehead and bring garment and arm into frame, which should lower the cream share. Re-run the check after the re-aim before offering the owner a 2.5x zoom.
