# Look spec: Ifverse (Cinematic Stickman) (studied Ifverse, @IfverseTales, 26 Dec 2026)

What was checked: frames from 2 videos, muted, in the owner's Chrome, plus channel pages. NOT checked: voice, music, sound effects, transcripts, retention. Gate W2 closes those gaps.

## Our approved target (27 Dec 2026)
`art-kit/approved-look.jpg`: the owner approved it. C7R compares test frames with this picture first, then with the lines below.

## Visible evidence
- **Characters:** near-black bodies, thick limbs, large round heads, readable fingered hands, simple shoes or boots; warm cream-orange rim light; small expressive cream eyes (our own shape: ovals with a pupil, or closed chevrons), without ears, lips, teeth or tongue; one coloured garment or hat to tell people apart.
- **Art:** flat vector shapes with soft gradients; steam and dust particles.
- **Scenes:** 3-4 depth layers (blurred foreground object, sharp subject, hazy background), one warm light source with soft bloom; each location has its own 2-3 colour grade.
- **Frame:** letterbox 2.0:1, measured 27 Dec (black bars about 5.6 % of the height each, 120 px at 3840x2160); all text inside the picture area.
- **Inserts:** extreme close-ups of hands and objects, magnifier circles, expanding rings for senses.
- **Numbers:** heavy rounded font (Nunito Black, OFL) with a dark outline; small caps label plus large value, baseline in white and the "you" value in our accent; thin leader line; big amber read-outs on devices.
- **Motion (measured 27 Dec, see measured.md):** hard cuts; camera mostly locked, some slow push-ins.
- **Opening (not a C7R line):** an object in close-up with the change already happening, no title card.
- **Thumbnails (not a C7R line):** one huge two-word phrase, the hero with a confident face, one prop showing the power.

## Do NOT copy
their red hoodie hero, the doorway logo and banner, "Every what if becomes a story", their topics (IQ, reaction time, battery), titles, scenes, phone and ruler openings, their black-head white-slit-eye face, the NORMAL:/YOU: wording with its white/orange pairing, PART 2 / FINAL PART badges. Ours gets its own hero colour, eye shape, labels, palette and series structure, set in the channel profile. Several channels already reuse the Ifverse name and avatar, so we take the technique only.
Also never: their voice, music, sound effects, channel name, avatar, banner, corner badge, frames or traced art. Vary layout, setting and story device every episode (YouTube repetitive-content rule). The mouse pointer in the stills is a capture artefact: never draw it.

## Build sheet (numbers estimated from small stills: treat as approximate)
- Canvas: CSS 1920x1080 filmed at scale 2 (3840x2160); tests at 1920x1080.
- Head about one third of the figure; limbs about 3 % of the frame height thick (estimates).
- Background blur done once per layer at quarter size and reused; render in pieces.
- Page: `art-kit/art.html`, filmed frame by frame by `art-kit/render.py`. GSAP from npm if used; record versions in ASSETS.md. Fonts are OFL files saved with the project.
