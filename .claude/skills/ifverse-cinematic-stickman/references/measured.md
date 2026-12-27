# Ifverse (@IfverseTales) measured, 27 Dec 2026
Sample: first 4:00 of the four most viewed videos (4.7M, 1.4M, 711K, 563K), 480p shown at 640x360, 24 fps.
Numbers only; no frames, words or files of theirs are stored here. Method: frame differences for joins, feature tracking
for camera motion, faster-whisper for word times, ffmpeg for loudness.

| Measure | Result |
|---|---|
| Picture shape inside the bars | 2.0:1 in all four (the look spec said 2.35:1) |
| Joins | hard cut about 8 in 10 or more; 17-22 hard cuts a minute; some dissolves; rare white flash |
| Shot length | median 1.7-2.7 s, average 2.1-3.1 s, longest 7.8-14.5 s |
| Camera, measured precisely (152 of 401 shots) | locked off 70 %, slow push-in 26 %, pull-out 3 %, pan only 1 % |
| Push-in speed | median 1.7 % a second (middle half 1.1-3.0), about 3.4 % over the shot, mostly constant speed |
| Cuts on word starts | no: at or below chance in all four |
| Voice | 3.0-3.6 words/s while talking, 85-123 words/min over the 4 min (22-39 % pauses) |
| Sound | about -15 LUFS; everything under the voice sits 6-12 dB lower (music and effects together) |
| Opening | voice from 0.0 s on a concrete moment with the power already working; measured "normal vs you" early; title card between about 0:10 and 0:35 |
| Story | second person, a goal or an opponent, lines spoken between characters, many locations |
| Pictures | 3-4 depth layers, blurred foreground, rim light, top-down and over-the-shoulder shots, full-screen diagrams, a recurring +/- or number badge |

Camera method (second pass): figures masked out, background points tracked frame by frame with a backwards check.
Tested on their frames with a known camera applied and moving shapes added: zoom error median 0.006 %/s, 95 % of
tests within 0.035 %/s. The test had one flat layer, so depth parallax is not covered. 249 shots could not be
measured (flat or blurred backgrounds, or too short); their camera is unknown. The first-pass figures (39 % push,
36 % still, 13 % pull-out) were wrong: character movement was counted as camera.

Limits: dissolve counts include some animated reveals; voices were not listened to, so separate character voices are
not confirmed; 4 minutes per video, not whole videos.

## Travelling moves (second pass, 27 Dec, replaces any earlier statement that they have none)
Fast zooms of the whole picture (push-through, pull-back, punch-in). Candidates by a zoom detector, then judged by eye by one viewer
(not independently checked). First 4:00 of each video: MroF1XmHOZw, 4kHPfx6Gy00, 9iB2XSmhxKo, -GFNcSZYgtY in study order v1-v4:
9, 9, 0, 17 moves. Total 35 in 16 minutes = 2.2 a minute (about 1.7 counting only the clear ones). Busiest 4.3 a minute.
Slower moves are not counted. The first camera pass measured only the middle of shots it could track and missed these.
