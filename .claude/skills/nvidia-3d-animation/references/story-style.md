---
name: story-style
description: Locked Stick Story look - character, environment, map, chart, motion, camera, text and sound rules (tokens and timings). Use when designing or reviewing any frame.
---
# Locked style (approved calibration: `02-videos/_example-ram`)
Must feel the same every video:
1. Clean premium 2D that reads as 3D: shading, rim light, parallax depth, glow; tidy compositions with one focus.
2. Characters that ACT the narration with clear poses and big readable expressions.
3. A calm camera (owner 2026-12-27): slow drifts and cross-fades; freeze + hand-drawn ring + handwritten label on details. Labels never move with the camera.

Bans: cluttered frames ("khichdi"), rings that don't enclose their object, generic flat backgrounds, Minecraft-like blocky
scenes, stick figures inside charts unless the script needs a character there, random camera shake, music beds, stock emoji,
text in more than 2 fonts per frame, more than 2 annotations at once.

Tokens: ink #17110d · accents green #76ff3a, cyan #47d7ff, red #ff3b30, gold #ffc23d, violet #9b6bff · tag box rgba(12,12,16,.82)
with a 7 px accent bar · fonts Kalam 700 (tags, labels, captions), Montserrat 800/900 (UI, numbers), Anton (thumbnails).
Motion: pose spring {damping 12, stiffness 160 (snappy 240-260 for shocks, soft 90-120 for sighs)}; expression pop 1.06x;
glide 0.5-0.9 s bezier(.65,0,.35,1); no whips; scene cross-fade 8 frames; camera zoom at most 1.15, moves 0.8 s or longer; freeze 0.8-1.0 s with desat + white pop;
ring draw 0.42 s; tag type 16-20 cps; counters 0.6-0.8 s ease-out; push 3-7 % per scene.
Sound: smooth stereo synth set (whoosh, whip, swoosh_up, pop, click, tick, sparkle, freeze, marker, riser, boom, thud, boing,
womp, error, beam, blip, powerup, roomtone); levels in story-pipeline §8; mix -16 LUFS.
Composition bank (rotate): desk reaction · product page zoom + freeze · black caption card · 3D chip/object flip reveal · tilted
night map with beams · map route flow · 3D bar chart · line chart with counter · two-character dialogue (two-shot ↔ singles) ·
boardroom/stage scene · city exterior pull-back · news-ticker split · stacked money/chips pile · timeline of logos · silhouette reveal.
