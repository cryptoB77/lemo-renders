# HANDBACK: Why He Poured Water on the Desert

Made in Claude Code with the ricks-clips skill. Nothing was published or uploaded.

| Item | Value |
|---|---|
| Slug | silly-science-1 |
| Channel | Small Truths (owner, O45) |
| Video | silly-science-1_en.mp4, 1080x1920, 30 fps, 1:08 (67.7 s), 71.9 MB |
| Captions | silly-science-1_en.srt |
| Cover candidates | cover_3_haru_f760.png (reviewer 7/10), cover_1_pour_f20.png (6/10), cover_2_statue_f300.png (5.5/10) |
| Voice | ElevenLabs eleven_v4, Jacob L., the locked take at 1.2x (owner D1 "1": keep the take as is); voice_en.wav 67.67 s |
| Style pick | spine ricks-clips look (whole film) + mechanism cutaway animated-svg-style insert, built in code, cut in at 0:51.2-0:52.8 on "Wet sand sticks together" (owner round 7 Q1 "A"). Both STYLE-PLAN rows BUILT (logs/c10_audit.md) |
| Cost | $0 (voice already made; no Suno, no Kie; sound effects synthesised in code; no music, owner O74) |

## Last checks (tail of the check log)
```
 steps: 0 % (target 8 % or less)
RESULT: PASS (0 FAIL, 1 WARN)
men_1       f  630  effect  -33.9 dB  voice  -25.9 dB  effect-voice  -8.1
men_2       f  663  effect  -29.4 dB  voice  -21.1 dB  effect-voice  -8.3
flex        f  755  effect  -31.9 dB  voice  -24.1 dB  effect-voice  -7.9
gasp_jolt   f   96  effect  -33.6 dB  voice  -22.7 dB  effect-voice -10.9
collar_hit  f  815  effect  -35.8 dB  voice  -23.3 dB  effect-voice -12.5
dig1        f  905  effect  -37.6 dB  voice  -25.1 dB  effect-voice -12.5
snap_hit    f 1142  effect  -37.6 dB  voice  -25.6 dB  effect-voice -12.0
stop        f 1727  effect  -38.6 dB  voice  -26.7 dB  effect-voice -11.9
pour        f    6  effect  -38.7 dB  voice  -25.5 dB  effect-voice -13.2
drink       f  150  effect  -35.4 dB  voice  -22.7 dB  effect-voice -12.7
fall1       f 1197  effect  -32.8 dB  voice  -22.4 dB  effect-voice -10.4
checks.ts: RESULT: PASS
```

## Paste this into a NEW web chat, then drag in the video, the .srt and the cover candidates
```
Use the ricks-clips skill, WEB CHAT part (after the render). Run the gates A1-A7 in order, one per reply, with the lockstep table after each.
Slug: silly-science-1. Working title: "Why He Poured Water on the Desert". Channel: Small Truths. Format: standalone vertical Short, 1:08 (67.7 s). No music (owner choice); sound = voice + synthesised effects.
I attach: the video (silly-science-1_en.mp4), the .srt, the 3 cover candidates. Nothing else is needed. A no-caption version exists (silly-science-1_nocaptions_en.mp4) if needed.
First action: load ricks-clips, lockstep, lemo-opuscar, video-qc-before-send, youtube-video-package, youtube-studio-upload, shorts-retention. Say which were loaded. Then run preflight and show the open gates.
A1 QC: watch the whole video end to end first (frames every 3 s plus the loop strip), then I send my notes by mm:ss.
A2 cover, A3 package (main title + 2-3 fallbacks, whole description as one copy block, hashtags, tags, .srt, series, playlist, pinned comment, community post), A4 schedule at the middle hour of the vidIQ window (Cairo time), A5 upload with my go, A6 registers, A7 upgrade review.
Style pick used: ricks-clips look (spine) + a 1.6 s textless mechanism insert (water bridges between sand grains) on "Wet sand sticks together". Voice: ElevenLabs eleven_v4, Jacob L., 1.2x, kept as is.
Claude Code results to know: final independent review PASS WITH CONDITIONS, both must-fixes done (captions on measured voice onsets, effects audible in the phone band: Haru's three hits 8 dB under the voice). Final file -14.2 LUFS, true peak -1.5 dBTP, rulecheck video PASS (1 WARN: the loop pre-roll, looked at and clean). 19 cuts (owner raised the limit). Spend $0.
Open points for QC: (1) biggest swipe risk per the reviewer 0:32-0:36.4 (mound close-up); the flag pole crosses the red-cap hauler's face at 0:35.9-0:36.4 (owner had left row 17; a fix is a re-render of f960-1094 in Claude Code). (2) The sound was measured, not heard: listen on a phone speaker. (3) The sound-engine A/B (Earshot vs synth) was not run: the synth made every effect; the channel has no engine pick yet.
On-screen text: none beyond the captions (owner D2). Titles: broad-specific question, both patterns scored on vidIQ at packaging.
Rules: never publish before my go; never send a file before the independent reviewer has finished; price every spend in dollars first.
```
