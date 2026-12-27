---
name: motion-design
description: Motion design rules for short product films and SaaS launch animations, with extra presets for game trailers and 3D product commercials. Use when planning, storyboarding, animating, reviewing or rendering a UI animation, explainer, logo reveal, launch video, game trailer or 3D product film in code. Covers storytelling, timing, easing, stagger, camera, type, composition, sound and render checks.
---

# Motion design

Minimalist SaaS motion: smooth, restrained, easy to follow. The viewer should remember the product, not the animation.

All frame counts assume 60 fps. At 30 fps, halve them. At 24 fps, multiply by 0.4.

## Pick the preset first

| Job | Read before you start |
|---|---|
| SaaS launch, app promo, UI explainer | This file is enough |
| Game trailer, sports, hype edit | `references/game-trailer-preset.md` (it overrides timing, easing and camera below) |
| 3D product commercial, UI as real objects | `references/3d-product-preset.md` (it adds depth, light and camera rules) |

If the user has no storyboard, write one with `references/storyboard-template.md` and wait for approval. Never animate without an approved storyboard.

## How to work

1. Read the brief and the brand book first. Write down the key message in one sentence.
2. Write a beat sheet: start frame, end frame, what the viewer sees, what they understand.
3. Build one still per beat with the final layout, type and colour. Show the stills before animating.
4. Animate the largest move in each beat, then the details inside it.
5. Render a low-resolution pass and watch it once without stopping. Fix the story before the polish.
6. Render the final and go through the checklist at the end of this file.

Use the supplied assets as they are. Never redraw a logo, change a brand colour or swap the typeface.

## Storytelling

One film carries one message. If a shot does not help that message, cut it.

- **Hook, first 3 seconds.** Show the problem as something the viewer recognises. No logo intro.
- **Tension.** Let the problem grow for a moment: more tasks, more tabs, a counter that stays at zero.
- **Turn.** The product does one simple thing. This is the most important moment in the film.
- **Proof.** Show the result happening in the real interface, step by step.
- **Payoff.** Turn the result into one number or one short line.
- **Invitation.** Logo, tagline, one button. Then stop.

Rules:

- Show the interface doing the work. Do not describe it in text on top.
- One idea on screen at a time. The viewer should never have to choose where to look.
- Keep cause and effect visible: click, response, result, in that order.
- Carry an object from one scene to the next. A card that becomes a counter is better than a cut.
- The story has to work with the sound off.

### Beat sheet for a 30-second film (1,800 frames)

| Beat | Frames | Length | Purpose |
|---|---|---|---|
| Hook | 0 to 180 | 3 s | The problem, recognised at once |
| Tension | 180 to 420 | 4 s | The problem gets heavier |
| Turn | 420 to 660 | 4 s | One action in the product |
| Proof | 660 to 1200 | 9 s | The work gets done on screen |
| Payoff | 1200 to 1500 | 5 s | The result as one number |
| Invitation | 1500 to 1800 | 5 s | Logo, tagline, button, hold |

Move the borders by up to 60 frames to land on the music. Do not add a seventh beat.

## Timing

| Move | Frames | Seconds |
|---|---|---|
| Small state change: check, toggle, colour | 12 to 18 | 0.2 to 0.3 |
| Element exits | 18 | 0.3 |
| Element enters | 36 | 0.6 |
| Element moves or resizes | 48 | 0.8 |
| Scene transition | 48 to 60 | 0.8 to 1.0 |
| Camera move | 90 to 150 | 1.5 to 2.5 |

- Exits take half the time of entrances. Attention belongs to what is arriving.
- After a scene settles, hold it still for at least 72 frames.
- Reading time for text: 18 frames per word, plus 30 frames. A five-word line needs 120 frames.
- Hold the final frame for at least 90 frames.
- Overlap moves instead of queueing them. Start the next one when the last is about 60% done.
- Use one slow moment in every film, usually just before the payoff.

## Key animation principles

1. **One primary move.** Each moment has one element that leads. Everything else supports it or holds still.
2. **Short travel.** Elements enter from 16 to 24 px away with a fade. They do not fly in from the edge.
3. **Ease every move.** Nothing starts or stops abruptly. Linear is only for progress and slow drift.
4. **No bounce.** No elastic or wobble by default. If a press needs feedback, scale to 0.97 and back. The one exception: when the brief or the user asks for overshoot, use a single 2 to 4% overshoot that settles once, on cards and badges only.
5. **Motion explains.** Direction shows where something came from and where it went.
6. **Keep objects solid.** Text and logos never stretch, skew or warp.
7. **Few properties.** Animate position, scale and opacity. Add blur or colour only with a reason.
8. **Consistent behaviour.** The same component enters the same way every time.

## Easing

Put these in one shared file and import them everywhere. Do not write curves inline.

| Name | Curve | Use |
|---|---|---|
| enter | cubic-bezier(0.16, 1, 0.3, 1) | Anything arriving |
| exit | cubic-bezier(0.7, 0, 0.84, 0) | Anything leaving |
| move | cubic-bezier(0.65, 0, 0.35, 1) | Repositioning, resizing, scene changes |
| camera | cubic-bezier(0.45, 0, 0.15, 1) | Pans, pushes, pull-backs |
| settle | cubic-bezier(0.34, 1.3, 0.64, 1) | The single allowed overshoot |

## Stagger

- Offset each element in a group by 3 to 4 frames from the one before it.
- Follow reading order: top to bottom, left to right, or outward from the element that was clicked.
- A full group finishes entering within 60 frames. With more than 12 items, stagger by row or column.
- Parent related elements to one container. Animate the container first, then the children inside it.

## Camera

- One camera container per scene. The camera moves or the content moves, not both at full strength.
- Always use the camera curve. A full-width pan takes at least 48 frames, a push-in at least 90.
- Zoom only to answer a question the viewer already has: what was typed, what was clicked, what changed.
- Every element the viewer has to read stays inside the frame for its whole reading time.

## Type

- One headline on screen at a time, seven words or fewer.
- Reveal by word or by line with a 3-frame offset. Never reveal by letter unless something is being typed.
- Highlight one word per headline with the brand accent.
- Headlines and UI never overlap. If both are needed, move the headline out before the UI arrives, or give each its own area.
- Load every font before frame 0. A fallback font is a bug.

## Composition

- Default canvas: 1920 x 1080, 60 fps. Position everything from the centre so the film can be re-cut to 9:16 and 1:1.
- Keep text and controls 5% inside every edge.
- UI comes in as SVG. A screenshot turns soft as soon as the camera pushes in.
- Empty space is part of the layout. If a frame feels busy, remove an element before making one smaller.

## Counters, clicks and cursors

- A counter runs for at least 60 frames and never jumps to the final value in one frame.
- Each counted item gets its own visible checkmark on the same frame the number changes.
- The cursor moves on a slight arc, eases in and out, and rests for 8 frames before a click.
- Response to a click starts within 4 frames.

## Sound

- Lay the music in before the animation. Mark the beats, then move scene borders to them.
- One sound per visible event: click, card, check, transition. Do not score every small move.
- Drop the music for 10 to 20 frames before the payoff, then bring it back with the result.
- UI sounds sit well below the music. If you notice them as separate sounds, they are too loud.

## Build

- Every frame is a pure function of the frame number. No timers, no CSS transitions, no real-time logic.
- One component per scene, stitched on one timeline. Shared camera, cursor, counter and headline components.
- Copy, numbers, colours and durations live in one config file, so a client revision is a one-line change.
- With a terminal: build the project, render stills, then render the MP4. Without one: write the full project and give the exact install and render commands.

## Revisions

1. Turn the client's message into a numbered list of changes and show it.
2. Change only the components those points touch. Keep timing, layout and copy everywhere else.
3. Render a still of each changed scene for approval, then the full film.

## Render checks

- [ ] Nothing overlaps: check stills at every scene border and in the middle of every scene.
- [ ] Nothing leaves the canvas unless it is exiting on purpose.
- [ ] Fonts, logo and colours match the brand book.
- [ ] Every line is on screen long enough to be read twice.
- [ ] Cards, rows and checkmarks come in one by one, never all at once.
- [ ] Counter and checkmarks agree on every frame.
- [ ] No camera move is faster than the timing table.
- [ ] The film makes sense with the sound off.
- [ ] Total length matches the storyboard to the frame.

## References

- `references/storyboard-template.md`: scene-by-scene format.
- `references/game-trailer-preset.md`: beat-synced cuts, speed ramps, shake, impact flashes, sound cues.
- `references/3d-product-preset.md`: UI as physical objects, two-state room, environment transition.
- `references/prompts.md`: the 12 prompts from the guide, in order.
- `references/outreach-template.md`: the client pitch and the job-post checks.
