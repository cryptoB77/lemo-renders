// silly-science-1 · THE STORY CLOCK (C7): every beat frame, the world motion and the props, as PURE functions of the frame.
// No three.js scene here (only maths): the shot (Desert.tsx / world.ts) and checks.ts read the SAME numbers.
// Frames come from words_en.json (production_sheet.md, one row per sentence). Units: metres, world axes (layout.ts).
import * as THREE from "three";
import { FRAMES, HAUL, ROAD, ROPE_THICK, ROPE_THIN, SLEDGE, MOUND, moundAt, ropePoints, ropeZ, CREW_AT, WET } from "./layout";

const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (x: number) => { const t = clamp(x); return t * t * (3 - 2 * t); };
export const ramp = (f: number, a: number, b: number) => smooth((f - a) / (b - a));
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;

// ---------- the beats (word frames, production_sheet.md) ----------
export const B = {
  water: 20, gasped: 110, instantly: 166, licked: 205, statue: 268, sunset: 311, dinner: 353, laughing: 416,
  stirred: 448, desert: 522, soup1: 556, plan: 604, men1: 632, more: 681, engineering: 720, flexed: 751, flew: 797, hit: 815,
  grabbed: 869, pulled: 896, dug: 940, mountain: 965, top: 1076, enough: 1108, snapped: 1140, fell: 1189, flat: 1196,
  inch: 1280, took: 1345, thinner: 1355, glided: 1403, piles: 1467, wave: 1520, sandcastle: 1593, halves: 1704, pull: 1720,
  water2: 1757, soup: 1799, bowl: 1840, word: 1876, jug: 1945, drank: 2003, first: 2011,
};
/** HIDDEN WINDOWS (C7 deviation, C8 constraint): the cast is re-placed off camera inside these frames; the C8 camera must
 *  NOT show the road in them (a close-up elsewhere: W1 the statue's face / Haru, W2 the soup). */
export const W1: [number, number] = [1290, 1312];
export const W2: [number, number] = [1810, 1827];
/** the loop match cut: from RESET on, the world plays frames RESET-FRAMES .. -1, the 8 frames BEFORE frame 0 (Tamu lifting the jug) */
export const RESET = 2022;
export const storyF = (F: number) => (F >= RESET ? F - FRAMES : F);
export const inW1 = (F: number) => F >= W1[0];   // after W1 has happened (story frame)
export const inW2 = (F: number) => F >= W2[0];

// ---------- the haul: the sledge's offset along x (towards -x, the temple), m ----------
/** velocity m/frame: still until the glide (a 2 cm lurch on "dug"), accelerates on "statue glided", a CLEAR >= 5 m by the end of
 *  row 23 (O33), slows over the dry gap and the wet strip (rows 24-26), coasts to a stop on "pull" (f1727, owner sheet row 26). */
const vel = (F: number) => {
  if (F < 1384) return 0;
  if (F < 1394) return 0.075 * (F - 1384) / 10;
  if (F < 1456) return 0.075;
  if (F < 1690) return mix(0.075, 0.02, (F - 1456) / 234);
  if (F < 1727) return mix(0.02, 0, (F - 1690) / 37);
  return 0;
};
const CUM: number[] = (() => { const c = [0]; for (let f = 1; f <= FRAMES; f++) c.push(c[f - 1] + vel(f - 1)); return c; })();
/** the haul offset at frame F (<= 0). Pure. */
export const haulX = (F: number) => {
  if (F <= 0) return 0;
  // fix round 2026-12-24 (F4, 1.12x): the film is sampled at fractional frames, so the haul is read between whole frames (linear), never stepped
  const i = Math.min(FRAMES, Math.floor(F)), j = Math.min(FRAMES, i + 1), u = F - Math.floor(F), lurch = -0.02 * ramp(F, B.dug, B.dug + 4);
  return lurch - (CUM[i] + (CUM[j] - CUM[i]) * u);
};
export const nose = (F: number) => HAUL.nose + haulX(F);
export const N_END = nose(FRAMES - 1);
/** distance travelled (m) since frame 0, for the walkers' planted-foot gait */
export const travelled = (F: number) => -haulX(F);

// ---------- the ground the haul crosses ----------
/** the original wet patch: Tamu pours (f8-44), the sand drinks it "instantly" (shrinks to nothing in 4 f, f166-170) */
export const wetPatch = (F: number) => {
  // C8 owner O55: present from f0 (the stream lands at f0), dark and soft, grows under the stream to full size by f44; the loop frames (story f0-7) match
  // C8 owner O60: about half the size at f45 (area) and slightly lighter - wet sand, not a hole
  const g = 0.25 + 0.46 * clamp(F / 44), op = 0.5 + 0.22 * clamp(F / 44), s = 1 - ramp(F, B.instantly, B.instantly + 4);
  return { opacity: op * s, scale: Math.max(0.001, g * s), at: WET.at };
};
/** the WET STRIPS made off camera in W1 (row 23 "over the wet strip"): wet - dry gap (row 24 the wave) - wet again (row 25) */
export const STRIPS: { x: [number, number]; z: number }[] = [{ x: [-7.4, -3.2], z: 1.1 }, { x: [-5.8 - 18.6, -13.3], z: 1.1 }];
export const stripOpacity = (F: number) => (inW1(F) ? 0.55 : 0);
/** the sand mountain: grows f780-1140 (set P17), then the gliding sledge ploughs it flat in 30 f (sheet N-mound) */
export const mound = (F: number) => { const m = moundAt(F), sink = 1 - ramp(F, 1384, 1414); return { ...m, ry: m.ry * sink, visible: m.k > 0.01 && sink > 0.01 }; };
/** height of the mound's surface at (x, z) (0 off it): the thin rope drapes over it */
export const moundSurface = (F: number, x: number, z: number) => {
  const m = mound(F); if (!m.visible) return 0;
  const u = ((x - m.x) / m.rx) ** 2 + ((z - m.z) / m.rz) ** 2; return u >= 1 ? 0 : m.ry * Math.sqrt(1 - u);
};
/** berm2 and the foreground coil: the crew clear the road in W1 (C7 deviation: the haul path must be free) */
export const roadCleared = (F: number) => inW1(F);

/** OWNER CHANGE 4 (O34): the dry-sand WAVE piled against the FRONT of the moving runner, growing over row 24, slumping on the wet
 *  strip in row 25. front = x of the wave's leading foot, h = crest height (m), back = x where it presses on the runner nose. */
export const WAVE = { width: 2.1, hMax: 0.62 };   // C7 check: peak >= 2 x the runner (0.55 gave 1.9 x)
export const wave = (F: number) => {
  const grow = ramp(F, 1457, 1528), late = 0.06 * ramp(F, 1528, 1547), slump = 1 - ramp(F, 1547, 1582);
  const h = (WAVE.hMax - 0.06) * grow * slump + late * slump, n = nose(F), depth = 0.25 + 0.9 * h;
  return { h, back: n + 0.06, front: n - depth, depth, visible: h > 0.01 };
};

// ---------- the ropes ----------
export const ROPE_R = ROPE_THICK.radius, THIN_R = ROPE_THIN.radius;
/** hand height on the thick rope while pulling (m, world y) and while holding the thin rope */
export const PULL_H = 0.6, THIN_H = 0.62;
/** the cut point of the snap (row 19): the middle between the runner nose and the first hauler */
export const SNAP_X = -3.3;
/** the rest shape of a thick rope (the C6 rope, CatmullRom through layout.ropePoints) as y(x) */
const restCurve = [-1, 1].map((s) => new THREE.CatmullRomCurve3(ropePoints(s).map((p) => new THREE.Vector3(...p))).getPoints(240));
export const restY = (side: number, x: number) => {
  const pts = restCurve[side < 0 ? 0 : 1];
  for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i]; if ((x - a.x) * (x - b.x) <= 0) { const t = (x - a.x) / (b.x - a.x || 1); return mix(a.y, b.y, t); } }
  return pts[pts.length - 1].y;
};
export const ropeEnds = (side: number) => { const p = ropePoints(side); return { a: p[0], b: p[3] }; };

// ---------- the crowd (sheet N-crowd): the six named haulers + 20 small background haulers in two far rows ----------
export type Slot = { id: string; design: number; side: 1 | -1; at: [number, number]; extra: boolean; j: number };
export const EXTRA_X = (j: number) => -9.0 - 1.6 * j;   // j = 0..9 per side: 1.6 m apart, so they can lie flat without touching (row 20)
/** the thick rope's line across the road: the C6 V up to its last control point, then straight on (the rope is 22 m long) */
export const lineZ = (x: number, side: number) => { const { b } = ropeEnds(side); return x >= b[0] ? ropeZ(x, side) : b[2]; };
export const THICK_END_X = HAUL.nose - HAUL.dir * 0.1 + HAUL.dir * ROPE_THICK.length;   // -24.2
export const THICK_SLOTS: Slot[] = [
  ...CREW_AT.map((c, j) => ({ id: `crew${c.design + 1}`, design: c.design, side: c.side, at: c.at, extra: false, j })),
  ...[1, -1].flatMap((side) => Array.from({ length: 10 }, (_, j) => {
    const x = EXTRA_X(j); return { id: `x${side > 0 ? "p" : "m"}${j}`, design: (j + (side > 0 ? 0 : 1)) % 3, side: side as 1 | -1, at: [x, lineZ(x, side) - side * 0.30] as [number, number], extra: true, j };   // C7 checks: outside the rope they stood astride the road edge (a foot 6 cm in): now on the road, inside their rope
  })),
];
/** the thin-rope line after W1 (row 22): Tamu first (nearest the sledge), then the six, then the twenty, alternating sides */
export const LINE_X0 = -5.8, LINE_DX = 0.95, LINE_Z = 0.35;
export const lineSpot = (i: number): [number, number] => [LINE_X0 - LINE_DX * i, (i % 2 === 0 ? 1 : -1) * LINE_Z];
export const LINE_ORDER = ["tamu", ...THICK_SLOTS.map((s) => s.id)];
export const lineIndex = (id: string) => LINE_ORDER.indexOf(id);
/** when each hauler's hands take the thin rope (row 22: Tamu first, the rest 2 f apart) */
export const thinGrab = (i: number) => B.thinner - 6 + 2 * i;
/** after the stop (f1727) the haulers stand easy; Tamu leaves the line (row 27) */
export const STOP = 1727;

// ---------- the finale marks: all round the spot where Tamu stops (no extra walk: the sheet's three walks stay three) ----------
/** where Tamu (first on the thin rope) stands when the sledge stops on "pull" */
export const TAMU_STOP: [number, number] = [LINE_X0 + haulX(STOP), LINE_Z];
const TS = TAMU_STOP;
/** row 27: Tamu over-pours AT HIS SIDE (+z): the soup puddle */
export const SOUP = { at: [TS[0] - 0.35, 0.0] as [number, number], r: 0.42 };   // C7: approximate (preview framing); the drawn puddle uses acting7.soupAt(), where the stream lands
export const soup = (F: number) => ({ r: SOUP.r * ramp(F, 1762, 1800), bubbles: ramp(F, 1788, 1800) });
/** row 25: Bek pats a wet-sand castle beside the road (he waits there from W1) */
export const BEK_SPOT: [number, number] = [TS[0] + 0.85, 1.25];
export const CASTLE = { at: [TS[0] + 1.42, 1.38] as [number, number], h: 0.32, r: 0.17 };
export const castle = (F: number) => ({ k: ramp(F, 1558, 1600), visible: F >= 1558 });
/** W2: Tamu steps to Bek with the bowl (row 28, hand to hand) */
export const TAMU_FINAL: [number, number] = [TS[0] + 0.55, 0.4];
/** row 30: Haru walks in with the jug (walk 3 of 3) */
export const HARU_FROM: [number, number] = [TS[0] - 2.2, -1.4];   // C7 stills: on the camera side of the donkey (on its line he stood inside its head)
export const HARU_TO: [number, number] = [TS[0] - 0.25, -1.4];   // C7: beside the donkey's muzzle, camera side, the jug within reach
/** row 31: the donkey faces Haru (heading -x) and drinks from the jug */
export const DONKEY_FINAL: [number, number] = [TS[0] + 1.3, -0.95];
/** the donkey's C7 mark for rows 1-30 (C7 deviation: next to the mound, so the collar can hit it and it can toss the flag) */
export const DONKEY_C7: [number, number] = [-6.0, -4.4];   // C8 R1 owner "Move donkey mark": was [-3.6, 2.55] (behind the mound from every face-side camera); now on the open (-z) side, facing -z (away from the corner)
/** Haru's mark after his row-10 step */
export const HARU_STEP = { from: [3.1, 1.3] as [number, number], to: [2.5, 1.3] as [number, number], f0: 585 };
/** the far end of the thin rope (it lies on the road beyond the last hauler) */
export const THIN_END = (F: number) => lineSpot(LINE_ORDER.length - 1)[0] - 1.2 + haulX(F);

// ---------- props on arcs (positions in world metres) ----------
const arc = (a: [number, number, number], b: [number, number, number], t: number, lift: number): [number, number, number] =>
  [mix(a[0], b[0], t), mix(a[1], b[1], t) + lift * 4 * t * (1 - t), mix(a[2], b[2], t)];
export { arc };
/** the dust puffs: [x, z, start frame] */
export const PUFFS: [number, number, number][] = [[SNAP_X, -0.95, B.snapped], [SNAP_X, 0.95, B.snapped]];
/** sanity: the mound never pokes through the glide (it is flat before the nose reaches its back edge + 0.3 m) */
export const MOUND_CLEAR = MOUND.gap;
export const SLEDGE_FRONT = -SLEDGE.length / 2;
export const RISE = ROAD.rise;

/** the wave's surface height at (x, z) (0 off it): a half-ellipsoid pressed against the runner nose (its back half inside the runner) */
export const waveSurface = (F: number, x: number, z: number) => {
  const w = wave(F); if (!w.visible) return 0;
  const xc = w.back - 0.18, u = ((x - xc) / w.depth) ** 2 + (z / (WAVE.width / 2)) ** 2; return u >= 1 ? 0 : w.h * Math.sqrt(1 - u);
};
