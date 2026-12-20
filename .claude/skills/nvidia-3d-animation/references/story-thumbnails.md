---
name: story-thumbnails
description: Stage 9 - design and render 3 different click-worthy YouTube thumbnails from scratch for a Stick Story video, matching the pro "cartoon CEO drama" thumbnail look (story background, huge expressive character with neon rim, hero object, 3D pop-out title).
---
# Thumbnail rules (learned from the reference thumbnails the channel owner supplied)
What the references do:
- **Background = the story's place or mood, painted and deep**: a candle-lit restaurant with bokeh, a dark sky with coloured
  volumetric smoke, a cliff edge over a glowing abyss, a dark vault with red laser beams. Dark overall, one strong colour
  (brand green, danger red, gold) glowing from behind the subject. Background is blurred/soft so the subject pops.
- **Character = the star**: 55-75 % of the frame height, close to camera, slightly low angle, extreme readable emotion (sweat
  drops, gritted teeth, wide eyes, smug grin), detailed hair strands, glasses, clothes with highlights, **thick black outline +
  neon rim glow** in the accent colour. Often 2 characters with opposite emotions (scared vs smug).
- **Hero object** close to camera and glowing: a GPU chip, a broken chip, a zipper, a leash, a logo trophy, a price tag; sparks,
  cracks, particles around it.
- **Depth**: foreground object > character > midground props > blurred background; light rays and smoke between layers.
- **Text**: ALWAYS at the very top (or bottom), 2-4 words, huge (≈15-20 % of height), heavy condensed font, ALL CAPS, white +
  one accent colour (red/green/gold) for the key word or number ("-$400B", "3 JOBS", "BLACKMAIL?"), thick black stroke,
  hard drop shadow / 3D extrusion so it pops OFF the art. Never blended or faded into the background.

# Approved standard: `src/videos/example-ram/Thumbs.tsx` (ExThumb1 number, ExThumb2 villain, ExThumb3 question). Render them once and LOOK before designing.

# How to build (engine: `src/styles/stickstory/thumb.tsx` + `rig2.tsx` + `fx/fx2`)
- Canvas 1920x1080 composition `Thumb1..3`, rendered with `npx remotion still` then resized to 1280x720 JPG (q 92).
- Layers: `ThumbBackdrop` (or a custom painted SVG scene: restaurant/vault/cliff/office/server hall; reuse the video's plates,
  blurred) → light rays / smoke → midground props → **character** large (`Character` R 140-200) wrapped in `neon(color)` →
  hero object large with glow + `ThumbSparks` → **`ThumbTitle`** (Anton, 3D extrusion, accent word) at top or bottom.
- 3 concepts must differ in emotion, layout (left/right/centre), colour and text:
  1. the shocking number ("NVIDIA -$400B"), 2. the conflict/villain ("AI ATE YOUR RAM"), 3. the question/curiosity ("WHY IS RAM SO EXPENSIVE?").
- Check at 160 px wide: the face emotion and the text must still read. Max 4 words; no small text; no clutter.
- Optional: if the viewer supplied an AI-painted background, use it (blurred) under the character instead of the SVG backdrop.
- Real people: caricature only; avoid implying unproven wrongdoing as fact (use a question mark or a clearly hypothetical angle).
