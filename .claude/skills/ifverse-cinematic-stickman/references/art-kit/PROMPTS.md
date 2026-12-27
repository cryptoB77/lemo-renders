# Art kit: painted places + code-drawn characters (approved by the owner 27 Dec 2026: "Yes, much better. Approved.")
`approved-look.jpg` is OUR target picture. `art.html` holds the drawing engine and both scenes as a worked example.

## Order
1. **Background plate first**, on its own. Look at it full size before painting anything else.
2. **Ground, foreground, big props** next, each as a see-through layer, always with the finished background as the reference picture.
3. `prep.py layers` (blur, clean edges), then `render.py stills`, look, then `render.py clip SECONDS scene`.
4. Characters, hands, rope, watches and anything a hand touches are drawn in code, never painted.

## Prompts (read each line before sending; say what IS there, never "no X")
Settings: Nano Banana 3, 2K, 16:9, PNG; background "opaque" for the plate and "transparent" for every other layer.
A model that cannot do transparency: ask for "one single flat uniform pure magenta colour, hex FF00FF" and let `prep.py` cut it out.

**Background plate**
Flat vector-style background plate for a cinematic 2D animated film, wide frame. <PLACE>, seen from a low eye level. <3-5 LARGE FORMS, each with its position in the frame>. <LIGHT SOURCE, side and colour, and how it fades across the frame>. The horizon line sits at <62-64> percent of the frame height; below it lies a smooth, simple, dark <GROUND> with a soft sheen. Solid clean shapes with soft gradients, a few large readable forms, strong atmospheric haze between the depth layers. Muted, restrained palette: <THREE COLOURS>, one <ACCENT>. The place is deserted and calm.

**Ground layer**
One isolated cut-out layer on a fully transparent background, made to sit in front of the reference picture, in the same flat vector style, palette and light from the <SIDE>. The layer holds only the near <GROUND>, running from the left edge to the right edge and filling the bottom <30-34> percent of the frame. Standing at the far left: <ONE SIMPLE OBJECT>. Standing at the far right: <ONE SIMPLE OBJECT>. The wide centre is clear, open floor. Solid shapes, soft gradients, plain surfaces. Everything above the ground and around the objects is transparent.

**Foreground layer**
One isolated cut-out foreground layer on a fully transparent background, made to frame the reference picture from very close to the camera, in the same flat vector style and palette. On the <LEFT> edge: <ONE LARGE DARK SHAPE>, covering the outer <17> percent of the width. In the <OPPOSITE> corner: <ONE LARGE DARK SHAPE>, covering the outer <24> percent. The whole centre of the frame is transparent.

**Prop**
One single isolated object on a fully transparent background, in the same flat vector style, palette and light as the reference picture: <OBJECT, its parts, two flat shading tones>. The whole object is visible with a small clear margin on all sides, centred.

## Rules the test taught
| Thing | Rule |
|---|---|
| Faces | A few cream marks on a near-black ball head: ovals with a pupil, short brows, a line or small oval mouth, or squeezed-shut chevrons. Leave out ears, lips, teeth, tongue, nose. The first draft had them and began to read as a racial caricature: the reviewer checks this in every film. |
| Black | Figures near-black (about rgb 14,8,18), darker than everything around them. Haze and grading must not lift it. |
| Edge light | One colour, one side, whole figure (`part()`); about 7-8 px at 1920 wide. Only a hairline between fingers. |
| Limbs | Thin and tapered; the legs are longer than the body. Few suit folds, starting at a seam: more look like muscles. |
| Hands | Joined to the prop: palm behind, fingertips over one edge, thumb in front. Enlarge every hand before a render. |
| Blur | Far plate blurred, ground slightly, foreground strongly. Sharp outlined furniture looks like another artist. |
| Contact | Ground, cast, shadows and touching props share ONE zoom factor, or feet slide. A soft shadow under each shoe. |
| Water, dust | Starts on a real edge (chin, elbow), grows, falls in clear air, lands. |
| Cut-out glow | Magenta cut-outs keep a bright outline: rebuild the edge colour from inside the shape (`prep.py`). |
| Remaining gap | Theirs has simpler places and a bolder edge light than our approved picture. Ask for fewer, plainer objects. |

## Cost and speed (measured 27 Dec 2026)
- Higgsfield: 0.75 credits a 2K picture, about $0.045 at $6 per 100 credits. It stopped after 5 pictures in a day on his small plan, so it cannot supply a film.
- kie: Nano Banana 3 starts at $0.02 a picture (lowest size). Read the 2K price on kie before quoting. Count 3-4 pictures per place and reuse places.
- Magnific free plan: 20 pictures a day, no transparency, smaller size: fine for blurred layers.
- Render: about 0.27 s a frame at 1920x1080 on one core (was 1.14 s). An 8-minute film at 30 frames a second is about 65 minutes of one core, half that on two.
- Not done yet: a 4K render, a film with many scenes, a scene with a travelling move through these layers.
