# C11 full render + sound: silly-science-1 (2026-12-24)

**Picture.** DesertFilm rendered here, 1080x1920, 2030 frames, in 39 fresh-browser pieces (out/c11/run.sh, concurrency 1, --gl=angle),
about 31 min of render time, $0. Joined with ffmpeg concat: out/c11/silly-science-1_c11_nocaptions_1080.mp4 (2030 frames counted).
Includes the C10 round-7 changes: the insert at f1537-1583 (19 cuts), the camera nudges, the row-12 haulers behind Haru.

**Captions (K4).** Captions.tsx: one white word with a black outline, centred at y 1344, from words_en.json (the voice clock).
Rendered alone on a transparent canvas (ProRes 4444, 2.5 min) and laid over the picture with ffmpeg, so the 3D film is rendered once.
At 0:20-0:26 the words sit on Haru's belly, below his face and raised hands (O76). "SANDCASTLE" (f1593) sits above Bek's castle.

**Sound.** No music (O74, owner Q3 "A"). Voice untouched (voice_en.wav, the locked take, D1). Effects: 37 cues synthesised with the
sound-from-motion synth engine (sound/sfx_cues.py -> sound/cues.json -> sound/sfx_stem.wav), $0, no recordings, nothing voice-like.
Cue times are the animation's contact frames (story.ts B, acting7.ts ramps). O76 hits measured in the stem: "men" f630 (peak f630.4),
both arms f663 (f663.3), the flex f755 (f755.3). Earshot was not installed, so the synth is the engine (no A/B was run).
Mix: effects bus x0.38 (about 8 dB under the voice), amix normalize=0, +8.9 dB, alimiter 0.75, AAC 256k.

**Files.**
- out/c11/silly-science-1_en.mp4 (captions + sound, the master; 72 MB, not in git)
- out/c11/silly-science-1_nocaptions_en.mp4 (no captions + sound; 87 MB, not in git)
- renders/silly-science-1_c11_en_540.mp4 (540 preview in git)
- sound/sfx_stem.wav (effects only, full length from 00:00), sound/mix.wav (final mix), sound/cues.json, sound/sfx_cues.py

**Checks.** logs/c11_rulecheck.txt: RESULT PASS (0 FAIL, 1 WARN): -14.4 LUFS, true peak -1.6 dBFS, 67.7 s, nothing white, nothing frozen.
WARN loop: last frame differs from the first by 59 (the pre-roll at f2022-2029 is the hook shot 8 frames earlier; looked at in
qa/c11_contact_every3s.jpg: same framing, Tamu with the jug). Contact sheet every 3 s: qa/c11_contact_every3s.jpg.
Not yet done (C12): the full-file watch, the .srt, the 3 cover candidates and the final independent reviewer.
