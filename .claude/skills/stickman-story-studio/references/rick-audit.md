# Rick's Clips rules: what the stickman engine took (2026-12-27)
GATE = the code refuses the film if broken. REVIEW = written rule the independent reviewer checks. TEXT = written only.
NOT = not taken, with the reason. Sources are the ricks-clips reference files.

## Joins (camera_and_cuts 4, camera_style, measured again on 4 Shorts today)
| Rick's rule | Stickman | How / why |
|---|---|---|
| Joins are mostly blur, fly-through or short cross-fade; few hard cuts | GATE | Cross-fade by default; hard cuts at most 2 a minute |
| Cross-fade 6 frames (5-8) | GATE | Default 5 (measured median 5) |
| 13-16 frames only when the voice says time jumped | GATE | Up to 16 only on a timejump beat |
| Join lands on a word | GATE | Within 4 frames of a word start, 80% of joins, once the voice exists |
| Hard cut is the main one, 7-15 a video | NOT | Old note; today's frames show 6 in 4 videos |
| One transition family per video | NOT | His videos mix fades, fly-throughs and cuts |
| Match cut with matching shapes | NOT | Needs shape placement per story; not built |
| Trip through a window or door | TEXT | Part of the fly-through rule |
| Screen that turns out to be a monitor | NOT | Optional story trick |
| First join at 0.8-3.1 s | GATE | New framing by frame 40 |
| Never a camera trip between places | NOT | You love fly-throughs, and camera_style lists TRAVEL into a new place |

## Lens and framing
| Rule | Stickman | How / why |
|---|---|---|
| Vertical fov 74-113, base 87.7, never under 70 | GATE | Under 70 needs a written reason |
| No depth of field | TEXT | Engine default off; a story can ask for it |
| No motion blur | NOT | His newer study blurs fly-throughs; blur there only |
| Camera at chest height 0.6-0.75 | GATE | Loose limits 0.3-0.9 on hook, two-shot, over-shoulder |
| Tilt 0-15 down, ground 35-65% | TEXT | |
| Face at 45% of the height | TEXT | |
| No face on the caption line 67-75% | GATE | |
| Wide figure 25-50% of height | GATE | Minimum 25%; 8% in wide, bird's-eye, travel |
| Three sizes per beat | TEXT | 9 shot types are gated |
| Never 6 s same size and angle | GATE | 3-second limit is stricter |
| Story object 2-4x the character | TEXT | |
| Low angle on who is in charge, high on the small one | TEXT | |
| Per 60 s: point of view, 2 object close-ups, top-down, through something, 1 Dutch | REVIEW | |
| Foreground cut by the frame edge in 7 of 10 shots | REVIEW | Code cannot judge it reliably |

## Movement
| Rule | Stickman | How / why |
|---|---|---|
| Camera never still (except holds) | GATE | |
| Drift 8-10% a second | TEXT | Gate only checks that it moves |
| Push 25-45 a minute | GATE | At least 25, shape checked |
| Reveal pull-back, 1-3 in first 6 s | GATE partly | pull_reveal 2 a minute; not tied to the first 6 s |
| Zoom hit 14-26%, on the contact | GATE partly | Size checked, timing not |
| Shake only on impacts | TEXT | Gate demands the shake on impacts |
| Whip inside the place | GATE partly | Turn checked, "same place" not |
| Reaction hold 12-31 frames, 1-4 a video | GATE | |
| Follow the object | GATE | Counts in the mixed group |
| Snap-in 3.5-4.5x, fast start soft stop | GATE | 2 a minute |
| Fly-through 1.0-1.6 s, fastest at 65-80% | GATE partly | 2 a minute; length and easing not checked |
| Descend, arc, low roll | GATE | Mixed group: 2 shots from 2 kinds |
| Focus pull on joins | NOT | Clashes with everything sharp |
| Slow push 1.06-1.2x | GATE | |
| Median shot 2.5-3.4 s / view change 1.8-2.5 s | GATE | Average 2.5 s or less, none over 3 s |

## Hook and ending
| Rule | Stickman | How / why |
|---|---|---|
| Another size before frame 40 | GATE | |
| Lead facing camera with the object, frame 0 | REVIEW | Gate checks something is on screen |
| Sound hit on frame 0 | TEXT not yet | Not checked by the audio step |
| Loop: last shot matches frame 0 | TEXT | Stickman ends on the twist |

## Acting, worlds, characters
| Rule | Stickman | How / why |
|---|---|---|
| Pose timing 2-6 in, 7-14 hold, no bounce | NOT | Master prompt wants wind-up and overshoot; yours to decide |
| Face changes in 1 frame on the word | TEXT not yet | |
| Chain reactions, one big exaggeration | NOT yet | Worth adding; story-level, not camera |
| Never walk much (2-4 walks) | NOT | Not asked |
| 10+ places or views, 4-8 signs, living world | NOT partly | Background motion and scenery are gated; counts are not |
| Light values, saturation, edge detail | NOT partly | Measured by the motion pilot tools, not the gate |
| Character design (ball head, hooks, eyes) | NOT | Stickman keeps its own approved cast |

## Voice, sound, captions
| Rule | Stickman | How / why |
|---|---|---|
| Music 14-17 dB under the voice | NOT | CONFLICT: your master prompt says 6 dB. Your call |
| Effect hits 5-17 a minute, one per movement | TEXT | Gate demands sounds for moves and impacts |
| No voice-like effects | TEXT not yet | |
| 3.34-3.74 words a second | NOT | Voice speed is set per channel |
| Burned word-by-word captions | NOT | Your packages ship an .srt |

## Numbers that still have no reference (mine, not Rick's)
Background motion 0.2% of the set; drone 8 dB under; the anti-template limits (4-type pattern 3 times,
6 types in an earlier order); idle-life 4 frames comes from your master prompt. Four videos cannot set these.

## What today's measurement could not do
Lens angle cannot be measured from a finished video; the fov numbers are the kit author's (35 Shorts).
Only 53 of 152 scene changes are clean enough to time a fade from.
