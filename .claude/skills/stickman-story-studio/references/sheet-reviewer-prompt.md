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

## Contact sheet (before the full render)
Files: <contact.jpg>, <PLAN.md>, <cast sheet>. For every shot: a character hidden behind a set piece, a head cropped, the camera inside a wall or bush, mirrored or garbled text on a board, characters too small to read, missing ink outlines, a character whose outfit or build does not match the cast sheet, frame 0 not showing the hook object. Rate 1-10, MUST FIX / SHOULD FIX / FINE, under 400 words.
