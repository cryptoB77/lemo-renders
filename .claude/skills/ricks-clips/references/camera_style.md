# Camera style: move library (measured 2026-12-24)
Screen-space measurements (2D fit on 3D moves), so treat numbers as close guides. Moves and counts read by eye at 5 frames/s. Use the moves and their timing on OUR shots; never rebuild one of their timelines. Per-frame curves: camera_moves.json (s = frame-to-frame scale, tx/ty px at 1080 wide, roll deg); entries with zoom_x over 10 are tracking errors, ignore their zoom.

| Move | What it does | Length | Size | Easing | Per Short |
|---|---|---|---|---|---|
| SNAP_IN | sudden extreme close-up on an eye, face or detail, on a key word | 0.3-0.8 s | 3.5-4.5x | fast start, soft stop | 2-4 |
| PULL_REVEAL | from a person or detail back to a huge scene | 1.0-1.2 s | about 1.7x wider or more, often with a tilt | ease in-out | 2-4 |
| TRAVEL | fly from one place straight into the next, motion blur | 1.0-1.6 s | new place | slow start, fastest at 65-80% | 2-4 |
| FOLLOW | chase a flying or falling object (bullet, ball, train) | about 1 s | object held in frame while world streaks | steady then snap off | 1-2 |
| DESCEND | crane down through ground or walls into a cut-away room | about 2.8 s | up to 4.5x | ease in-out | 0-1 |
| SLOW_PUSH | creep toward a talking or reacting character | 1.4-2 s and longer | 1.06-1.2x | gentle | most talking shots |
| ARC | swing round the hero object | 1.5-3 s | 30-60 degrees (by eye) | ease in-out | 1-2 |
| ROLL_LOW | low angle, tilted horizon, for anger or danger | with another move | roll 5-30 degrees total | ease | 1-2 |
| FOCUS_PULL | blur to sharp while the framing changes | 0.2-0.5 s | - | linear | joins |
Joins: mostly blur, fly-through or 0.2-0.4 s cross-fade; few hard cuts. The camera is never fully still.
Angles to mix: high aerial, seat level, low hero, inside an object, cut-away section, over an object in the foreground.

## Simulate in three.js (starting code, untested until the pilot)
```ts
const outCubic=(t:number)=>1-Math.pow(1-t,3);
const inOut=(t:number)=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const lateIn=(t:number)=>t<.7?0.5*Math.pow(t/.7,2):0.5+0.5*outCubic((t-.7)/.3);
// zoom z toward target P: distance = d0 / z, z interpolated in log space
const zoomPos=(cam0:Vector3,P:Vector3,z:number,e:number)=>P.clone().add(cam0.clone().sub(P).multiplyScalar(Math.pow(z,-e)));
export const MOVES={SNAP_IN:{sec:.35,z:4,ease:outCubic},PULL_REVEAL:{sec:1.2,z:1/1.8,ease:inOut},
 TRAVEL:{sec:1.3,z:1,ease:lateIn},DESCEND:{sec:2.8,z:4.5,ease:inOut},SLOW_PUSH:{sec:1.8,z:1.12,ease:inOut}};
```
