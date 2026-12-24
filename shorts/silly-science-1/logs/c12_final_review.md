# C12 final independent review - silly-science-1 (2026-12-24)

File judged: out/c11/silly-science-1_en.mp4 (1080x1920, 30 fps, 2030 frames, 67.67 s, H.264 + AAC mono).
Reviewer did not build it. Method: all 2030 frames extracted; every 6th frame tiled and read; every frame
around the 19 cuts, the gags, the Bek shot and the loop; 1080 crops for the flag, snap, Haru, castle, crowd;
per-frame difference curve; audio measured (ebur128, per-cue level and spectrum of sound/sfx_stem.wav against
voice_en.wav); words_en.json checked against the voice waveform and against the burnt captions and the .srt.

## VERDICT: PASS WITH CONDITIONS

Nothing in the picture is broken (no pops, no glitch flicker, no floating feet, no cut heads beyond the
allowed walk-pasts, no text, loop clean). Two real faults remain, both fixable WITHOUT a picture re-render.

## MUST-FIX

**M1. Six sentence-opening captions flash for 1-2 frames and come 0.15-0.3 s after the voice.**
CAPTION + MUX ONLY (re-render captions.mov, lay over, same sound; no 3D render).
Cause: words_en.json gives these words a 0.02-0.08 s length and a late start; the voice really starts earlier.
Seen in the file: "TWO" f87 only (0:02.9), "BEK" f447 only (0:14.9), "DRY" f1457 only (0:48.6),
"WET" f1547 only (0:51.6), "BEK" f1829 only (1:01.0), "BOSS" f1910-1911 (1:03.7); "YOU" and "THE" (0:08.3, 0:08.9) 2 frames.
Fix (captions only, do NOT move animation anchors): start each on the measured voice onset and show every
word at least 5 frames. Measured onsets: Two 2.69 s, Bek 14.72, Tamu 43.60 (json 43.78), Dry 48.29, Wet 51.41,
Bek 60.69, Boss 63.48; also Soon 12.52, Water 16.79, scientists 54.77 (each ~0.1 s late).
Then rebuild the .srt from the same times (cues 2, 9, 27, 29, 38, 41 start late for the same reason).
Check: no word on screen for fewer than 5 frames; first word of every sentence within 2 frames of the voice.

**M2. The effect hits are almost pure 60-105 Hz, so a phone speaker will not play them (O76 not met on a phone).**
SOUND + MUX ONLY (sfx_cues.py -> stem -> mix; voice untouched).
Measured in sfx_stem.wav: every "thud" peaks at 105 Hz (centroid 120 Hz), "impact" at 60 Hz. Above 300 Hz the
three O76 hits are 17-20 dB under the voice: men_1 0:21.0 (f630.4) -35.7 dB, men_2 0:22.1 (f663.3) -32.6 dB,
flex 0:25.2 (f755.3) -31.3 dB, voice -13 to -16 dB in the same windows. Only a 1 ms click is left in the
phone band. Timing is right (all three within 0.4 frame of the arm raise); full-range level is right; the
spectrum is wrong for the device. Same for gasp_jolt 0:03.2, grab/dig 0:29-0:32, collar_hit 0:27.2, pats, stop.
Fix: add body at about 250-900 Hz plus a short noise burst to thud/impact/pop; cut the 60 Hz part by 6 dB or
more (it only feeds the limiter: the voice dips 2.9 dB at 0:22.0). Target, measured 300 Hz-4 kHz over 200 ms:
the three hits 6-10 dB under the voice, other thuds 10-14 dB under. Keep -14 +-1 LUFS and true peak <= -1 dBTP.
In the same pass (small, same file): pour 0:00.2 and drink 0:05.0 are -40 dB (not audible: the hook has no
water sound) -> raise about 12 dB; the three "land" sounds at 0:39.9-0:40.1 sit at 1.2 kHz and are 9 dB OVER
the voice in the speech band on the word "flat" -> lower 6 dB.

## SHOULD-FIX (taste, or already seen and left by the owner; none blocks)

Picture (each needs a re-render of the named frames only):
S1. 0:35.9-0:36.4 (f1076-1093): the flag's pole lands across the red-cap hauler's face and his chin is behind
    the mound (O63 asked for eyes and mouth clear to f1090; same kind of fault as O67/F8 on the donkey).
    Camera-only nudge in f960-1094 so the flag stands against the dune, plus a slow push to the mound top.
    This also treats the biggest swipe risk (below). Owner has seen row 17 as "partly built" and left it.
S2. 0:38.0 (f1140-1165): on "The rope snapped" no break is seen; a whole rope still runs across the frame
    behind the crew. Faces, the caption and the sound carry it. Camera-only fix if the break point can be framed.
S3. 0:10.3-0:10.8 (f308-326): a quick zoom in and out on Tamu with no motive (lands on "sunset"). Haru and his
    list are hidden behind Tamu from f305 (known, left by the owner).
S4. 0:43.8-0:47 (f1313-1420): Tamu, the named hero, walks half hidden behind the red-cap hauler; he is clear
    only in the push-in (f1434-1452, the wink reads).
S5. 0:52.8-0:54.0 and 1:01-1:03 (f1583-1621, f1829-1890): the near rope crosses the lower centre and the castle
    looks like a castle on a stick; 3-5 haulers behind show the backs of their heads (no face). Reads as people
    walking away, not as a glitch. Flagged in two earlier reviews.
S6. 0:12.6-0:14.9 laugh: only the red-cap hauler and Bek read as laughing; Tamu's head is about 120 px.
S7. 0:40.5-0:43.8: Haru grins while "the statue hadn't moved an inch" (sheet said blank); statue is dark blocks (O62 accepted).
Mux:
S8. Colour tags: master is BT.601 matrix (bt470bg), limited range, primaries/transfer untagged; the no-caption
    file is FULL range (yuvj420p). Pictures match when decoded by the tags. Since M1 re-encodes anyway, write
    both as bt709, limited range, fully tagged, so no player guesses.

## Answers to the 8 questions

1. Retention. Hook: yes. Frame 0 already shows the tipped jug, stream and dark patch; the patch grows; cut to the
   gasp at 0:02.9; three gags in the first 8 s. Weak points of the hook: the stream is a thin dark line, no
   water sound (M2), calm face. Stretches over 2.5 s with nothing new for a viewer (the automatic K9 test
   passes only because the camera drifts): 0:09.5-0:12.6 (Tamu stands in front of the statue), 0:32.0-0:35.9
   (mound close-up), 0:40.5-0:43.8 (Haru and the statue's back; ends in 0.8 s with no voice, no caption, no sound).
   BIGGEST SWIPE RISK: 0:27.8-0:36.4, worst at 0:32.0-0:36.4. Two near-still framings back to back (4.2 s wide
   haul with the lower 45 % empty sand, then 4.5 s mound close-up), the two men idle, the donkey of the
   sentence not on screen, the flag gag tiny and on a face, and thuds a phone cannot play. M2 helps; S1 helps more.
2. Picture. Nothing broken. Flaw-scan hits are real fast moves (jug f230-237, camera swing f1712-1742).
   Feet on the ground; no body through an object; heads cut only in walk-pasts (red cap f1726-1736, 10 f).
   Insert 0:51.2-0:52.8: reads well (drops fall, blue bridges link the grains, runner on top), clean cuts both sides.
   Props: jug larger than the head at f204-228 but upper-left (lick gag); near rope in the lower centre (S5).
3. Story. Rows 1-4, 10-16, 18, 20, 23-24, 26-31 match. Row 5 partly (statue on "statue" yes; list check and belly
   rub not readable). Row 6 partly (S6). Rows 7-9: yes, see Bek shot. Row 12 yes (three haulers arrive on "more").
   Row 17 partly (S1). Row 19 partly (S2). Row 22 partly (S4). Row 23 yes (stakes and jar pass, statue travels).
   Row 24 yes (wave grows against the runner). Row 25 partly (S5). Row 26 yes.
   BEK SHOT f447-584 (owner's last change): PASS. Push-in is continuous and clearly visible (head about 1.6x
   wider from first to last frame, no step); face, mouth and reed stay in frame; reed tip reaches the mouth on
   "soup" f558-564; captions sit on his chest; both joins are the existing hard cuts, no flash frame, sound
   unchanged. It no longer reads as one framing. Small: the reed tip in the sand is out of frame after about f470.
4. Captions. One word, white with black outline, y 1344, readable on every background, never on a speaking
   face (Haru, Bek, lying crew, insert all clear). All 211 words present and in order; fault = M1.
   .srt: 43 cues, same 211 words as script.txt and words_en.json, no overlaps, last cue ends 1:07.36.
5. Sound. Voice clear and dominant (limiter touches 15 % of 10 ms windows, median 1.6 dB). Integrated -14.4 LUFS,
   true peak -1.6 dBTP, no clipping. No music: the stem is silent 82 % of the time, 37 separate synthetic cues,
   nothing tonal or voice-like by spectrum (ticks 5.2 kHz, air noise, sweeps). Effects on their frames: all
   within 0.6 frame of cues.json. The three hits: timing yes, phone audibility no (M2).
6. Loop. Yes. f2029 against f0 differs by 1.7 (same as two neighbouring frames); stream and patch match.
   The check's WARN of 59 compares against the previous shot, not a fault. Hard cut at f2022 (O42) is clean.
7. Covers (Shorts feed).
   cover_3_haru_f760: 7/10. Biggest face, clear emotion, clean shape. Risk: nothing in it says water or desert, so it does not answer the title.
   cover_1_pour_f20: 6/10. It is the title. Risk: at feed size the stream reads as a stick, face is calm, lower 45 % is empty sand.
   cover_2_statue_f300: 5.5/10. Most colour and scale. Risk: nobody does anything; blank stare; busy lower third.
8. Channel safety. Content ID: no music, synthetic effects, no third-party footage or stills: nothing to match.
   Claims: "in a lab, scientists found ... roughly halves the pull" matches the 2014 Amsterdam study in claims.md;
   no "Egyptians did", no "pyramid", no whips, no religious symbols, no text, flag blank.
   Repetitive/inauthentic: original script, own animation, sourced fact: fine for this film. Watch at channel
   level: the bean-body stick-figure look is a common webcomic/Shorts look and the kit is modelled on another
   channel's look; the originality check (K12, W3) was waived to web chat and I could not compare.
   Upload settings to decide on purpose: "made for kids" (cartoon + donkey) and the voice tool's commercial licence.

## Could not check
- Listening by ear: voice tone, whether any effect sounds voice-like, how the hits feel. All sound findings are measured.
- Real phone-speaker playback (M2 is inferred from the spectrum) and motion at full speed.
- Likeness to the reference channel or any existing character; the voice tool's licence; YouTube's own processing.
- Full 1080 detail outside the crops taken (flag, snap, row 5, Haru f1220-1305, castle, crowd f1856, loop).
