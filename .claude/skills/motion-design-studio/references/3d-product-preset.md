# 3D product preset

For commercials where the interface lives inside a real space and the camera moves between objects. Base timing and easing come from SKILL.md.

## 1. One room, two states

- Build the room once. Make two versions with the same geometry, the same camera and the same main objects.
- State A (before): night, one warm lamp, clutter, notes, open windows.
- State B (after): soft morning sun, clean desk, finished results on the wall.
- Everything that changes between A and B must mean something in the story.

## 2. The transformation

- Trigger it with one visible action: a click on the main button.
- Loose papers, cards and windows lift, break apart and spiral toward the screen.
- Keep the camera and the room geometry locked while the light changes. Two things moving at once hides the effect.
- Length: 90 to 150 frames. Finish on a clean, still frame.
- As a generated clip: state A is the start frame, state B is the end frame.

## 3. Interface as objects

- Export the UI from the design file and split it into parts: bar, button, card, chip, list row, calendar cell.
- Give every part thickness, rounded edges and a contact shadow. Buttons are thicker than cards, cards thicker than text.
- Keep text on the surface, sharp and flat. Never extrude body copy.
- Place parts on three to five depth layers. The active part is closest to the camera and in focus.
- Depth of field blurs what is not being talked about. Never blur a line the viewer has to read.

## 4. Light

- One key light with a clear direction, soft fill, small rim on edges.
- Brand colours come from materials, not from coloured lights on everything.
- Shadows stay soft and connected to the object. A floating shadow makes the part look pasted in.

## 5. Camera

- One continuous path per scene. Use objects as doors: dive into a card to reach the next scene.
- 120 to 240 frames per move, camera curve, motion blur at a 180 degree shutter.
- Come to rest on every readable part for at least 72 frames.

## 6. How to build it

- Light version: Three.js or CSS 3D rendered frame by frame. Good for cards, dashboards, type and simple materials.
- Full version: Blender scenes that Claude writes and renders through Python scripts. Needed for real glass, soft light, particles and room interiors. Expect longer renders and a machine with a good GPU.
- Generated rooms and transitions from Higgsfield can be used as backgrounds for either version.

## Checks

- [ ] State A and state B line up when you flip between them.
- [ ] No text is blurred, mirrored or cut by the frame while it matters.
- [ ] Shadows touch their objects.
- [ ] The camera never passes through a part by accident.
