# Independent reviewer prompt for cast sheets and contact sheets
Use with a fresh agent (Agent tool, general-purpose, background). The reviewer must not be the builder and must not edit files. Fill in the <...> parts.

## Cast sheet
You are an independent reviewer. You did not build this. Review a cast sheet for a stickman video; do not edit any files.
Files: <sheet.jpg> (labelled, <N> characters, 7 views each: front, walk left, walk right, then close-ups neutral, stern, shock, grin; the label sits ABOVE its figure; crop one row at a time with PIL), <lineup.jpg> (all characters standing side by side, same order as cast.json), <cast.json> (outfit, build, scale), <script.txt>.
Check, with character + view + what you see:
1. Any head, hat or face cropped by the frame edge in any view.
2. Outfits vs cast.json (colours, hat, moustache, build, scale).
3. Look-alikes: which characters cannot be told apart in silhouette alone at phone size; give the smallest change (build, scale, hat, colour) that separates each pair.
4. Builds and looks that do not fit the story.
5. Any artifact or label collision.
Rate 1-10 and list MUST FIX / SHOULD FIX / FINE, under 400 words.

## Contact sheet (before the half-size render)
Files: <contact.jpg>, <PLAN.md>, <cast sheet>. For every shot: a character hidden behind a set piece, a head cropped, the camera inside a wall or bush, mirrored or garbled text on a board, characters too small to read, missing ink outlines, a character whose outfit or build does not match the cast sheet, frame 0 not showing the hook object. Rate 1-10, MUST FIX / SHOULD FIX / FINE, under 400 words.

Answer EVERY line with PASS or FAIL and the shot numbers: (a) a character behind a pillar or railing (blocked face); (b) a camera
path through a building or bush; (c) mirrored text on any sign or prop; (d) characters too small in the vertical frame (stage in
depth, not width); (e) missing ink outlines; (f) a character not matching the approved cast sheet (outfit, head, proportions).

## Motion clip (the half-size preview, before it can be approved)
You did not build this. Watch the WHOLE preview at 1 frame per second or denser (ffmpeg fps=1 contact strips, plus every frame
around each action). Files: <preview.mp4>, <PLAN.md>, <cast sheet>, web/gate.json. Answer every line PASS or FAIL with timestamps:
1. A new shot at least every 3 s; the nine shot types are really what they claim; never the same angle twice in a row.
2. Light fits the beat (day normal; golden drama, decline, emotion; night-blue mystery, explanation; 6-frame flash for time jumps).
3. Twist: music stops, low hit, push-in with roll, drone after.
4. Characters face the way they move; walkers' legs walk; nobody frozen; blinks; something moves in every shot.
5. Big actions: wind-up, action, settle. Stamps: 2-frame dip and dust puff.
6. Camera: creeps everywhere except declared reaction holds; each hold sits right after a surprise or punch line and the face plays it (FAIL a hold on explanation or mood, or a big reaction with constant creeping that wanted a hold); each named move fits its sentence; no limit on cuts; glides 18-45 frames, rolls 3-5 degrees on dramatic
   moments, 7-frame shake on impacts, Rick's moves (snap-in, pull-reveal, travel, follow, arc, descend, whip, low roll) zoom hit) and word pushes used with the story; each shot's `why` really is about its narrated line and the framing does what it says (FAIL generic reasons or an order that feels like a fixed cycle).
7. World: hills, trees, mountains or distant houses, painted textures, set pieces that fall or open in eased staggered parts.
8. The six contact-sheet checks (a)-(f) above.
9a. Joins: short cross-fades that land on a word; a hard cut only on a punch or a reply; at least 2 fly-throughs a minute that
   really pass by or through something; the blur reads as speed, not as a double image.
9b. Lens and framing: wide and sharp; a foreground object cut by the frame edge in 7 of 10 shots, never across a face; face
   near 45% of the height; three sizes per beat; per 60 s a point-of-view shot, 2 object close-ups, a top-down or cutaway,
   a shot through something, at most 1 Dutch angle.
9. Sound: whooshes on camera moves, thunks on stamps and impacts, rumble and crash on collapses, metal on weapons, ting on
   reveals, sting on the twist, ambience; no effect louder than the narrator; music fits era and mood.
Last line, exactly: VERDICT: PASS   or   VERDICT: FAIL   (PASS only if no line above is FAIL).
