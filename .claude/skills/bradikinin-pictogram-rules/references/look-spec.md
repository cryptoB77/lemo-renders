# Look spec: Bradikinin (Pictogram Rules) (studied Bradikinin, @BradikininVideos, 26 Dec 2026)

What was checked: frames from 2 videos, muted, in the owner's Chrome, plus channel pages. NOT checked: voice, music, sound effects, transcripts, retention. Gate W2 closes those gaps.

## Visible evidence
- **Stage:** background #030303-#050505; thin grey ground line (#4f4f4f) at about 74 % of the height; lots of empty space; flat fills, only soft light cones and fades.
- **Figures:** solid white pictogram people (round detached head, rounded limbs, thin black inner line to separate the arm from the body), no face on the hero. Objects are white icons with black cut-outs (window, door, bed, lamp, clock, phone, hooks); a tiny dim city inside windows.
- **Colour:** white; amber-yellow (#f7cd43) for light, food and the rewind mark; red (#b8333f) for the underline and the one dangerous object.
- **Layout (16:9):** small grey header top left and running timecode HH:MM:SS:FF top right at about 7 % height, 5 % side margins; a row of small numbered boxes (current one filled) top centre once the rules begin; caption centred at about 83 %; small round badge bottom right.
- **Rule card:** huge "RULE n" with the number in a white rounded square, thin red underline, rule text typed on letter by letter in spaced capitals; an optional story row below (buttons or icons).
- **Captions:** one line, bold geometric sans capitals (Montserrat, OFL), slight tracking, white, following the voice phrase by phrase.
- **Elsewhere:** things happening somewhere else are drawn in dim grey, split off by a thin white vertical line, with drawn sound lines ("Zzz", a wavy line).
- **Motion (to confirm at W2 with sound; not judgeable from stills):** pictograms slide, step and swing; rewind shown with a double triangle and speed lines.
- **Thumbnails (not a C7R line):** strong flat colour or black, two or three huge words, one simple figure or object.

## Do NOT copy
their mascot (white head with black glasses and tie), their round sunglasses corner badge and avatar, the "FILE nnn // NAME" header paired with a timecode (use a different header shape), their rule texts, button texts, dinosaur, phone and party stories, topics, titles and thumbnail words. Ours gets its own header, accent colour, mascot and a visibly different rule card (number shape, underline, layout), set in the channel profile.
Also never: their voice, music, sound effects, channel name, avatar, banner, corner badge, frames or traced art. Vary layout, setting and story device every episode (YouTube repetitive-content rule). The mouse pointer in the stills is a capture artefact: never draw it.

## Build sheet (numbers estimated from small stills: treat as approximate)
- Canvas: CSS 1920x1080 filmed at scale 2 (3840x2160); tests at 1920x1080.
- Adult figure about 45 % of the frame height; head diameter about one fifth of the figure.
- Default timing (assumed): a card holds 2-3 s, typing about 25 characters per second, captions change with each spoken phrase.
- Page: one HTML file with `window.seek(t)`, filmed frame by frame in headless Chrome (puppeteer), JPEG frames to ffmpeg. GSAP from npm if used; record versions in ASSETS.md. Fonts are OFL files saved with the project.
