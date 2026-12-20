<!-- Library guide, verbatim. Study notes mention third-party videos: measure, never copy. Our process rules are in ../SKILL.md and win on any conflict. -->

---
name: ink-stickman
description: Stage a visual joke with expressive ink faces, textured clothing and flexible limbs in a dimensional set. Move the eyes first, then turn the head and shoulders. Pause at contact.
---

# Ink Stickman

Stage a visual joke with expressive ink faces, textured clothing and flexible limbs in a dimensional set. Move the eyes first, then turn the head and shoulders. Pause at contact.

**Default frame** — 9:16. Adapt timing to the requested length.

**Try this idea** — A busker tries to charge a passerby for humming along. The passerby pays in applause.

## Visual references

Inspect the 81 study images in the adjacent refs folder before storyboarding. Compare silhouette, lens, palette, typography and shot changes. Use the notes for timing and create fresh artwork.

## Production brief

First identify the opening image, turning point and final image. Plan each shot with time, subject action, camera, words on screen and audio. Keep a model sheet for recurring characters and a palette for recurring sets. Animate a short motion test before the full sequence.

Use the following notes as visual guidance. Frame numbers and timestamps describe examples from style studies. No reference files or prebuilt engine are required to read this guide. Create original scenes and use your own or appropriately licensed assets. Check factual claims and label fictional reconstructions. Follow the requested topic and runtime over example details.

## How the demo is animated

| Frames | Camera and action | Story function |
| --- | --- | --- |
| 0–33 | A low close-up pulls back as the baker leans forward. The boy walks in, and the price board rises. | Establish the absurd rule. |
| 34–89 | The camera drifts toward the boy. Steam curls from the loaf, his eyes close, then a sweat drop appears. | Show what he is being charged for. |
| 90–137 | Push toward the pocket. Both arms reach down and spread apart with the coins. | Let the audience expect a normal payment. |
| 138–173 | A three-frame dissolve carries the move into a close-up. The coins touch on frames 147 and 159. Bright ticks and two metal strikes mark contact. | Make the sound feel like a physical transaction. |
| 174–250 | A four-frame dissolve opens onto the boy’s face. The mouth changes shape as he speaks. Both coins go back down. | Reveal the trick. |
| 251–299 | Cut to the baker. His eyes widen and his hat lifts off his head. The camera backs away while the boy walks off. | Hold the reaction long enough to complete the joke. |

### Character construction

The characters are drawn on upright transparent planes in a 3D set. Each turns toward the camera around its vertical axis. The shoulders and hips move with the body. Each limb is a curve with a root, a bend control and an endpoint. The coin meshes follow the two hand endpoints in world space. The baker’s hat moves independently of his head.

The boy’s torso is 0.77 head diameters wide, his legs are 1.10 diameters long and the limb stroke is 4.3% of the head diameter. The baker is about 22% larger by head diameter. Head tilt, lean, breathing and arm positions interpolate, while expressions change quickly. A blink takes two frames on the boy.

### Set and colour

The shop uses textured geometry for depth, with broad colour shapes and simple highlights. The foreground stays crisp while the shelves soften during close-ups. Slab seams, lamp pools, crumbs, scored crusts and small shadows under the props make the scale legible. These are base colours used in the demo before lighting and grading.

| Element | Colour |
| --- | --- |
| Ink and warm face | #1B1517 and #F7F5F0 |
| Boy’s shirt and overalls | #FFB017 and #136DAE |
| Baker’s shirt and apron | #E03825 and #FFF3CF |
| Storefront and trim | #135155 and #23857D |
| Awning | #B72024 and #FFDEB1 |
| Bread crust and scoring | #ED9B42 and #FFCF76 |
| Paving | #E4C1A0 and #DCB7A8 |

The captions use white Montserrat ExtraBold at 74 pixels, a 12-pixel black stroke, and a soft shadow. Their centre sits at 70.3% of frame height. Short word groups swap directly on speech cues.

## Final review

Watch once muted for visual clarity and once with audio for sync. Check first and last frames, contact poses, caption placement and continuity at every cut. Record asset credits. Report what was actually rendered and checked.
