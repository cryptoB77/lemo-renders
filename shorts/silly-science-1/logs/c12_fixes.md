# C12 fix round (the one allowed) after logs/c12_final_review.md: 2026-12-24

**M1 captions (caption re-render + mux only).** tools8/caption_times.py measures the voice onset of every word that follows a
pause (gap >= 0.12 s, 10 ms RMS steps, threshold -38 dBFS, walking back along the same sound) and shows every word at least
5 frames; writes caption_times.json. Captions.tsx now reads it; words_en.json is untouched (the animation anchors).
Result: 211 words, words under 5 frames: 0, overlaps: 0. Sentence starts now: TWO f81 (2.70 s, voice 2.69),
BEK f442 (14.73, voice 14.72), TAMU f1308 (43.60), DRY f1449 (48.30, voice 48.29), WET f1542 (51.40, voice 51.41),
BEK f1821 (60.70, voice 60.69), BOSS f1904 (63.47, voice 63.48); also SOON f375, WATER f504, SCIENTISTS f1643.
captions.mov re-rendered (146 s); .srt rebuilt with the same starts (tools8/make_srt.py words_en.json srt caption_times.json).
Look: qa/c12_caption_onsets.jpg.

**M2 sound (sound + mux only).** sound/sfx_cues.py: every thud's body moved to 300 Hz; every thud, impact and pop gets a mid
"land" layer and a click burst; measured trims (TRIM); pour and drink raised, the falls lowered. Mix: effects bus lowshelf
100 Hz -6 dB (cuts the 60 Hz part), x0.15, amix normalize=0, +9.3 dB, alimiter 0.75. Phone band 300 Hz-4 kHz over 200 ms
(tools8/band_check.py, logs/c12_band_check.txt): O76 hits men_1 -8.1, men_2 -8.3, flex -7.9 dB under the voice (target 6-10);
other hits -10.4 to -12.5 (target 10-14); pour -13.2, drink -12.7 (were not audible); fall1 -10.4 (was 9 dB over the voice).
Final file: -14.2 LUFS, true peak -1.5 dBTP (logs/c12_rulecheck.txt, RESULT PASS, the loop WARN only).

**Not changed:** SHOULD-FIX S1 (flag pole across the red-cap hauler's face, 0:35.9-0:36.4): row 17 was seen and left by the owner
(QUESTIONS round 2/3); it needs a picture re-render, so it is offered, not done. The other SHOULD-FIX items are taste.
Covers (reviewer): cover_3_haru_f760 7/10, cover_1_pour_f20 6/10, cover_2_statue_f300 5.5/10.
