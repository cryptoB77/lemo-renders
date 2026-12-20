// silly-science-1 · LAYOUT: everything about WHERE and WHEN, as plain numbers and pure functions (no three.js, no browser).
// The scene reads it to place things; checks.ts reads the SAME numbers to measure the shot without rendering it.
// Units: metres. x = along the haul road, y = up from the sand, z = across the road.
// HAUL DIRECTION (CB2, 2026-12-20): the temple is at -x. The sledge travels towards -x: the statue faces -x, the ropes
// leave the runner noses towards -x, Tamu pours at the nose (-x) and the sand mountain piles up ahead of the nose (-x).
// Characters work in D (head width): 1 D = D_SCALE m. Every number here comes from set_spec.md.

export const FPS = 30, FRAMES = 2030, WIDTH = 1080, HEIGHT = 1920;
/** 1 D = 0.5 m: a standing character is ~3.3 D = 1.65 m */
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export const CHAR_H = 1.65;

// ---------- the place (set_spec.md section 1-2) ----------
export const SEED = 1408;
/** P1 road bed: packed sand strip down the middle of the dunes */
export const ROAD = { width: 3.4, rise: 0.06, length: 120 };
/** P2 dune ground */
export const SAND = { size: 400, ripple: 0.42, ridges: 5 };
/** P3 the statue (hero object): seated figure, 3.1 x a character */
export const STATUE = { height: 5.1, base: [2.2, 1.4] as [number, number], lean: 14 * Math.PI / 180, at: [0, 0] as [number, number] };
/** P4 the sledge under the statue */
export const SLEDGE = { length: 4.6, width: 2.0, runner: 0.26, beams: 7, deck: 0.18 };
/** P5/P6 the two haul ropes */
export const ROPE_THICK = { length: 22, radius: 0.055, sag: 0.06 };
export const ROPE_THIN = { length: 18, radius: 0.028, sag: 0.04 };
/** P7 Tamu's jug (teal: anti-sepia) */
export const JUG = { height: 0.34, belly: 0.13 };
/** P8 Bek's bowl */
export const BOWL = { radius: 0.16, height: 0.09 };
/** P9 Bek's reed */
export const REED = { length: 1.3, radius: 0.012 };
/** P10 Haru's gold collar */
export const COLLAR = { radius: 0.26, rings: 5 };
/** P11 milestone board: BLANK, no lettering (deviation D2) */
export const BOARD = { board: [1.2, 0.5] as [number, number], post: 1.7, at: [26, 6.2] as [number, number] };
/** P12 the two palms */
export const PALMS: { at: [number, number]; height: number; fronds: number }[] = [
  { at: [34, -9.5], height: 4.2, fronds: 7 },
  { at: [41, -12.0], height: 3.6, fronds: 7 },
];
/** P13 reed tufts in the foreground layer */
export const TUFTS = 14;
/** P14 baskets */
export const BASKETS: [number, number][] = [[-3.4, 2.2], [-3.9, 2.6], [-2.9, 2.9], [5.2, -2.6], [5.8, -2.2]];
/** the statue's face is built at local -x (set.ts: brow, nose, eyes at x -0.11..-0.13): it faces -x */
export const STATUE_FACES = -1;
/** the haul: dir -1 = towards -x (the temple). nose = x of the sledge's leading end. */
export const HAUL = { dir: -1 as const, nose: -SLEDGE.length / 2 };
/** P14: the three baskets of the foreground dense corner. The third moved from z -1.06 to -1.45: the haul rope ran 3 cm
 *  INSIDE its rim (C5 reviewer M1). CHECK-PROPS keeps >= 4 cm of air between every rope and every prop. */
export const CORNER_BASKETS: [number, number][] = [[-3.03, -3.37], [-2.36, -3.42], [-3.81, -1.45]];
export const BASKET = { radius: 0.22, height: 0.26 };
/** P7/P8 where the jug and the bowl stand until the cast picks them up (= Tamu's mark +0.42/-0.3, Bek's mark -0.5/+0.25) */
export const JUG_AT: [number, number] = [-2.48, 0.2];
export const BOWL_AT: [number, number] = [-1.9, -1.85];
/** P17 the sand mountain that grows in front of the sledge (26-38 s = f780-1140). Its back edge stays `gap` m ahead of
 *  the nose, it is never taller than `height` (set_spec P17: 0-1.35 m) and never wider than the gap between the ropes. */
export const MOUND = { from: 780, to: 1140, height: 1.35, rx: [0.5, 1.5] as [number, number], rz: [0.4, 0.7] as [number, number], gap: 0.05 };
/** the mound at frame F: centre x, half-length rx (along x), height ry, half-width rz. Pure function of F. */
export const moundAt = (F: number) => {
  const k = Math.min(1, Math.max(0, (F - MOUND.from) / (MOUND.to - MOUND.from)));
  const rx = MOUND.rx[0] + (MOUND.rx[1] - MOUND.rx[0]) * k, rz = MOUND.rz[0] + (MOUND.rz[1] - MOUND.rz[0]) * k;
  return { k, x: HAUL.nose + HAUL.dir * (MOUND.gap + rx), z: 0, rx, ry: k * MOUND.height, rz };
};
/** P5 the two thick haul ropes: tied to the two runner noses, splayed into a V towards the haulers (so the mound
 *  piles up BETWEEN them). Four control points of a Catmull-Rom curve, in world metres. side = -1 | +1. */
export const ropePoints = (side: number): [number, number, number][] => {
  const zA = side * (SLEDGE.width / 2 - 0.18), zB = zA * 2.1;          // runner centre line -> splayed 2.1x at the far end
  const a: [number, number, number] = [HAUL.nose - HAUL.dir * 0.1, ROAD.rise + SLEDGE.runner * 0.7, zA];
  const b: [number, number, number] = [HAUL.dir * ROPE_THICK.length * 0.62, ROAD.rise + 0.86, zB];
  const lerp = (t: number, y: number): [number, number, number] => [a[0] + (b[0] - a[0]) * t, y, a[2] + (b[2] - a[2]) * t];
  return [a, lerp(0.33, ROAD.rise + 0.30), lerp(0.66, ROAD.rise + 0.26), b];
};
/** P18 the wet patch Tamu pours: AHEAD of the runner noses (CB2), its back edge 0.05 m in front of the nose */
export const WET = { size: [1.8, 2.4] as [number, number], at: [-SLEDGE.length / 2 - 0.05 - 0.9, 0.4] as [number, number] };

// ---------- cast marks (m) ----------
export const TAMU_AT: [number, number] = [-2.9, 0.5];
export const HARU_AT: [number, number] = [3.1, 2.3];
export const BEK_AT: [number, number] = [-1.4, -2.1];
export const DONKEY_AT: [number, number] = [4.4, -2.9];

// ---------- camera (set_spec.md section 4) ----------
export const FOV_BASE = 87.7, FOV_TIGHT = 74;
export const CAM_H = { low: 1.08, high: 1.22 };   // 0.65-0.74 x CHAR_H (band is 0.60-0.75)
/** the loop mark (rule O6): frame 0 and the last frame share this framing */
export const LOOP = { centre: [0.50, 0.56] as [number, number], subjectH: 0.42, speed: 2.6 };

export type Shot = { pos: [number, number, number]; target: [number, number, number]; fov: number; roll: number };

/** C4: ONE continuous moving camera on a closed arc round the statue, so frame 0 and the last frame
 *  share their framing (rule O6). Every term is a function of theta = 2*pi*u, so the path is periodic by
 *  construction: it must come back. The real shot list is cut from this at C8. */
export const desertCam = (F: number): Shot => {
  const u = F / FRAMES, th = u * Math.PI * 2;                   // F/FRAMES, not F/(FRAMES-1): f0 and fN meet
  const ang = Math.PI + 0.66 + 0.42 * Math.sin(th);             // 3/4 view: dead-on, a seated figure reads as a totem
  const rad = 5.22 + 1.15 * Math.sin(th + 1.1);                 // dolly in and out; keeps the frame alive without widening the sweep
  const y = CAM_H.low + (CAM_H.high - CAM_H.low) * (0.5 - 0.5 * Math.cos(th));
  const cx = STATUE.at[0] - 0.4, cz = STATUE.at[1];
  return {
    pos: [cx + rad * Math.cos(ang), y, cz + rad * Math.sin(ang)],
    target: [cx + 0.58 * Math.sin(th), STATUE.height * 0.38 + 0.22 * Math.sin(th + 0.7), cz + 0.48 * Math.sin(th + 2.0)],
    fov: FOV_BASE,
    roll: 0.6 * Math.sin(th),                                   // <= 2 deg, and <= 2 deg per frame
  };
};
