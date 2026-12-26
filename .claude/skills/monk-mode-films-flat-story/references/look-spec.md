# Look spec: Monk Mode Films (Flat Story Film) (studied Monk Mode Films, @MonkModeFilms, 26 Dec 2026)

What was checked: frames from 2 videos, muted, in the owner's Chrome, plus channel pages. NOT checked: voice, music, sound effects, transcripts, retention. Gate W2 closes those gaps.

## Visible evidence
- **Characters:** flat fills, dark outline about 0.4 % of the frame height, big rounded heads (reference fill about #ded8ca), dot eyes with thick brows, small simple bodies; adults and children differ by size.
- **Hands and limbs:** thin tube arms, round mitten hands.
- **Colour story:** warm in childhood, desaturated grey in adult life, one bright accent object; the hero carries one identity colour through all ages.
- **Backgrounds:** flat shapes with soft gradient skies (dusk pink, grey city, dark bedroom), a few props with soft shadows, rain or light beams as overlays.
- **Inner struggle:** the pull is shown by OUR own device named in the channel profile (an object that grows, a colour that takes over, a moving shadow); never a second glowing figure with a face.
- **Text:** rounded comic hand font (Comic Neue Bold, OFL); tag top left at about 5 % x, 13 % y (dark "AGE n" pill or plain "DAY n"); white sentence top centre at about 24 % y with a dark shadow; speech bubbles and message cards; near-black cards (#0f0e13) with one line or a large counter for time jumps.
- **Staging:** side-on for walks and wides, front-on for bed and face close-ups, top-down for a collapse; metaphors such as an identical marching crowd, signs that comment, an oversized shadow.
- **Pacing (rough, from one film):** a new picture about every 2-4 s early on, longer holds later.
- **Structure (not a C7R line):** one life shown across years, one object planted early and paid off at the end.
- **Thumbnails (not a C7R line):** large white 2-3 word line across the top, one strong facial expression.

## Do NOT copy
the hooded monk mascot, the red-glow shadow demon, the "Lust vs Love" series, their titles ("WORD | An Animated Short Film"), stories and banner line; their exact head (bald cream circle with flat brows): our hero gets a different head shape or fill and one fixed feature; the age-5-to-office arc, the unanswered voice message from Mom, the WORK/WORK/WORK board and other sign gags, their thumbnail lines. Ours gets its own hero and inner-struggle device, set in the channel profile.
Also never: their voice, music, sound effects, channel name, avatar, banner, corner badge, frames or traced art. Vary layout, setting and story device every episode (YouTube repetitive-content rule). The mouse pointer in the stills is a capture artefact: never draw it.

## Build sheet (numbers estimated from small stills: treat as approximate)
- Canvas: CSS 1920x1080 filmed at scale 2 (3840x2160); tests at 1920x1080.
- One character builder: head about 40 % of a child's height and 30 % of an adult's (estimates); adult about 40 % of the frame height in a mid shot, under 15 % in a lonely wide.
- Default timing (assumed): 2-4 s a picture, text in with a 0.2 s fade, time-jump cards 1.5 s.
- Page: one HTML file with `window.seek(t)`, filmed frame by frame in headless Chrome (puppeteer), JPEG frames to ffmpeg. GSAP from npm if used; record versions in ASSETS.md. Fonts are OFL files saved with the project.
