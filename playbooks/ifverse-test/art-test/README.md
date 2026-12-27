# Ifverse art test (27 Dec 2026): painted places + code-drawn characters
Status: reviewed (independent reviewer: PASS on second round), waiting for the owner's choice. The skill is NOT changed yet.

**Route:** places painted as separate flat layers (background, ground, foreground, prop), characters and rope drawn in code
(`art.html`), one light and colour pass over all. `prep.py` cuts out and blurs the layers, `render.py stills` or `render.py clip 4`.
To rebuild: turn `layers/*.webp` back into PNG in `../gen/` beside a working folder that holds these files, run `prep.py`, then `render.py`.

**Cost:** 5 pictures on Higgsfield (Nano Banana 3): 3.5 credits, about $0.21 at their $6 per 100 credits top-up price (four 2K at 0.75, one 1K at 0.5).
2 pictures on Magnific's free daily images: $0. Higgsfield then refused more that day (daily limit on the current plan).
Kie was not used. The approved plan said Nano Banana Pro; Nano Banana 3 was used because it is cheaper and paints real transparency.

**What the test taught**
- Paint the background first, then feed it as the reference for every other layer: all layers matched first time.
- Faces: a few cream marks on a near-black ball head. No ears, lips, teeth or tongue (it starts to read as a racial caricature).
- Figures near-black (about 14,8,18), one thick edge light on the light side, only a hairline between fingers.
- Blur the ground layer a little too: sharp outlined furniture looks like a different artist.
- Ground, cast, shadows and contact props share ONE zoom factor, or feet slide.
- Flat-colour cut-outs bring a glowing outline: rebuild the edge colour from inside the shape (`prep.py`).
- Speed: about 1.1 s a frame at 1920x1080 here, so a long film needs speeding up first.

**Prompts** (Nano Banana 3, 2K, 16:9; layers use the finished background as reference image)
- Backgrounds: "Flat vector-style background plate for a cinematic 2D animated film, wide frame. <place>, seen from a low eye level... Solid clean shapes with soft gradients, a few large readable forms, strong atmospheric haze between the depth layers. Muted, restrained palette: <3 colours>, one <accent>."
- Ground: "One isolated cut-out layer on a fully transparent background, made to sit in front of the reference picture, same style, palette and light. The layer holds only the near <ground>, filling the bottom 30-34 percent... The wide centre is clear, open floor... Everything above is transparent."
- Foreground: "One isolated cut-out foreground layer on a fully transparent background, made to frame the reference picture from very close to the camera... The whole centre of the frame is transparent."
- Prop: "One single isolated object on a fully transparent background, same style and light... whole object visible, centred."
