// silly-science-1 · C8 THE FILM CAMERA (composition DesertFilm). A pure function of the frame: filmCam(F).
// The camera runs on the STORY clock (storyF): the last 8 video frames (2022-2029) are story frames -8..-1, the opening shot's own
// lead-in, so video frame 2029 flows into frame 0 (the approved hard-cut loop at f2022, O42; O6 loop framing).
// 12 shots, 11 cuts inside the story + the loop cut at f2022 = 12 cuts (K11: at most 12). Rhythm inside the shots comes from moving
// cameras and pushes on anchor words (camera_and_cuts 2). fov 87.7 base, 74 on the close shots (set_spec 4). Owner rules met here:
// O25-O27 (foreground readability), O32 (statue in frame at f268), O41 (lying crew <= 20 f on screen), O42 (cut away from W1/W2),
// O43/O44 (the glide camera runs low beside the haulers, the stakes pass the lens). Every number is measured by checks.ts (C8 block).
import type { Shot } from "./layout";
import { storyF } from "./story";

type V3 = [number, number, number];
export type Key = { f: number; pos: V3; tgt: V3; fov?: number };
export type ShotDef = { id: string; rows: string; a: number; b: number; close?: boolean; closeFrom?: number; line?: boolean; keys: Key[]; pushes?: [number, number][] };
const BASE = 87.7, TIGHT = 74;
const k = (f: number, pos: V3, tgt: V3, fov = BASE): Key => ({ f, pos, tgt, fov });

/** the shot list, story frames [a, b) */
export const SHOTS: ShotDef[] = [
  { id: "S1 pour-drink", rows: "1-4", a: -8, b: 250, keys: [
      k(-8, [-2.22, 1.15, -1.32], [-3.02, 0.92, 0.5]),
      k(80, [-2.16, 1.13, -1.26], [-3.06, 0.94, 0.85]),
      k(112, [-1.76, 1.2, -1.22], [-4.30, 1.0, 1.05]),
      k(136, [-1.74, 1.2, -1.19], [-4.50, 1.0, 1.05]),
      k(164, [-2.10, 1.12, -0.98], [-3.10, 0.62, 0.72], TIGHT),
      k(195, [-2.40, 1.1, -0.6], [-2.98, 1.05, 0.48], TIGHT),
      k(250, [-2.47, 1.09, -0.46], [-2.95, 1.12, 0.5], TIGHT)],
    pushes: [[20, 0.14], [205, 0.15]] },
  { id: "S3 statue", rows: "5", a: 250, b: 379, keys: [
      k(250, [7.8, 1.1, -1.2], [2.15, 3.0, 1.85]),   // C8 R1 fault 4: the whole statue (head and shoulders against the sky) inside the frame on "statue" f269
      k(282, [7.5, 1.1, -1.3], [2.15, 2.85, 1.75]),
      k(312, [5.5, 1.05, -1.6], [2.2, 2.1, 1.1]),   // then settle on Haru for "sunset" f311
      k(379, [5.0, 1.02, -1.1], [2.7, 1.75, 1.2])],
    pushes: [[268, 0.13], [350, 0.14]] },
  { id: "S4a laugh", rows: "6", a: 379, b: 447, keys: [
      // C8 R1 fault 2: on Tamu's axis from the far end of the line: Tamu centred and clear, the laughers on both sides, all seven faces to camera
      k(379, [-12.5, 1.2, -5.0], [-2.86, 0.85, 0.46], TIGHT),
      k(447, [-12.0, 1.2, -4.7], [-2.86, 0.85, 0.46], TIGHT)],
    pushes: [] },
  { id: "S4b bek", rows: "7-9", a: 447, b: 585, keys: [
      k(447, [-3.05, 1.24, -1.84], [-1.35, 1.2, -1.42], TIGHT),
      k(585, [-3.0, 1.22, -1.74], [-1.35, 1.22, -1.42], TIGHT)],
    pushes: [[455, 0.13], [525, 0.14], [560, 0.15]] },
  { id: "S5 haru", rows: "10-14a", a: 585, b: 800, keys: [
      k(585, [3.65, 1.2, -1.35], [2.40, 1.68, 1.15]),
      k(680, [3.75, 1.2, -0.60], [2.75, 1.8, 1.75]),
      k(760, [3.80, 1.2, -0.5], [2.85, 1.7, 1.60]),
      k(800, [3.70, 1.2, -0.45], [2.50, 1.9, 1.80])],
    pushes: [[605, 0.13], [635, 0.15], [685, 0.15], [725, 0.16], [760, 0.15]] },
  { id: "S6 donkey", rows: "14b", a: 800, b: 833, close: true, keys: [
      k(800, [-1.40, 1.12, 1.62], [-3.56, 0.85, 2.03], TIGHT),
      k(833, [-1.45, 1.1, 1.69], [-3.56, 0.85, 2.03], TIGHT)],
    pushes: [[815, 0.2]] },
  { id: "S7 haul", rows: "15-20", a: 833, b: 1216, keys: [
      // C8 R1 fault 1: a low three-quarter view from the open (-z, -x) side, past the dressed corner: every hauler faces the camera,
      //   the sledge nose and the growing mound in the aisle are on screen ("pulled" f895, "mountain" f965, the flag on "top" f1076),
      //   then a drift reveals the donkey for its sit ("enough" f1108), and the line again for the snap and the fall
      k(833, [-7.4, 1.2, -8.2], [-4.2, 1.0, 0.8]),
      k(960, [-7.0, 1.2, -8.0], [-4.2, 1.0, 0.8]),
      k(1060, [-6.4, 1.2, -7.7], [-4.2, 0.85, 0.9]),
      k(1100, [-6.00, 1.2, -7.90], [-4.20, 0.8, 0.40]),
      k(1132, [-6.20, 1.2, -8.00], [-4.20, 0.85, 0.30]),
      k(1216, [-6.70, 1.2, -8.00], [-4.40, 0.95, 0.30])],
    pushes: [] },   // C8 R1: no pushes here - a push brings the dressed corner into the lower-centre (O25)
  { id: "S8 statue-haru", rows: "20b-21 (W1)", a: 1216, b: 1313, keys: [
      k(1216, [1.0, 1.15, -3.2], [1.3, 2.2, 0.3]),
      k(1313, [1.2, 1.12, -2.9], [1.4, 2.1, 0.4])],
    pushes: [[1280, 0.15]] },
  { id: "S9 glide", rows: "22-25", a: 1313, b: 1621, line: true, keys: [
      k(1313, [-8.3, 1.05, -3.8], [-5.35, 1.0, 0.0]),
      k(1350, [-8.90, 1.05, -2.90], [-2.90, 1.8, 0.90]),
      k(1384, [-7.78, 1.05, -3.6], [-4.78, 1.3, 0.3]),   // C8 R1 fault 3: the camera rides beside Tamu on the open (-z) side, Tamu clear of the near file, statue in frame on "statue" f1387
      k(1400, [-7.35, 1.05, -2.7], [-6.45, 1.15, 0.3]),   // closer for the wink on "glided" (f1403): Tamu centred, crew1 clear beside him
      k(1412, [-8.05, 1.05, -2.30], [-7.50, 1.15, 0.10]),
      k(1424, [-10.75, 1.05, -3.80], [-8.20, 1.3, -1.10]),
      k(1457, [-13.50, 1.05, -3.30], [-8.00, 1.4, 1.25]),
      k(1500, [-12.4, 1.0, -1.75], [-10.8, 0.2, 0.0], TIGHT),
      k(1530, [-14.2, 1.0, -1.65], [-12.6, 0.25, 0.0], TIGHT),
      k(1546, [-14.9, 1.15, 0.9], [-17.0, 0.65, 2.2], TIGHT),
      k(1560, [-18.85, 1.12, 1.45], [-21.4, 0.65, 1.25], TIGHT),
      k(1621, [-19.05, 1.1, 1.5], [-21.45, 0.65, 1.25], TIGHT)],
    pushes: [[1520, 0.16], [1600, 0.15]] },
  { id: "S10 line-soup", rows: "26-27", a: 1621, b: 1810, line: true, keys: [
      k(1621, [-26.5, 1.05, -3.7], [-24.9, 1.1, -1.8]),
      k(1700, [-26.3, 1.05, -3.6], [-24.7, 1.1, -1.8]),
      k(1728, [-23.50, 1.12, -1.80], [-22.40, 0.7, 0.35]),
      k(1810, [-22.80, 1.1, -1.40], [-22.30, 0.6, 0.40])],
    pushes: [[1700, 0.15], [1800, 0.16]] },
  { id: "S11 soup insert (W2)", rows: "W2", a: 1810, b: 1829, close: true, keys: [
      k(1810, [-22.3, 1.0, -1.2], [-22.7, 0.02, -0.25], TIGHT),
      k(1829, [-22.3, 1.0, -1.2], [-22.7, 0.02, -0.25], TIGHT)] },
  { id: "S12 bowl-jug", rows: "28-31", a: 1829, b: 2022, closeFrom: 9999, keys: [
      k(1829, [-19.8, 1.12, 1.75], [-21.55, 0.85, 0.9], TIGHT),   // C8 R1 fault 5: tilted down so the bowl sits at y 50-60 %, above the caption word (y 70 %), both faces above it
      k(1895, [-19.8, 1.12, 1.6], [-21.55, 0.85, 0.85], TIGHT),
      k(1912, [-18.8, 1.15, -1.9], [-21.9, 1.0, -0.3]),
      k(1942, [-20.95, 1.13, -3.4], [-21.9, 0.9, -0.9]),
      k(2022, [-21.0, 1.14, -3.6], [-22.0, 0.9, -0.9])],
    pushes: [[1844, 0.14], [1880, 0.13], [1945, 0.14], [2018, 0.15]] },
];
export const CUTS8 = [...SHOTS.slice(1).map((s) => s.a), 2022];

const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], sub = (a: V3, b: V3): V3 => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const sc = (a: V3, s: number): V3 => [a[0] * s, a[1] * s, a[2] * s];
/** cubic Hermite through the keys, tangents from the neighbours (Catmull-Rom on uneven times): already moving at both ends */
function herm(keys: Key[], f: number, get: (q: Key) => number[]): number[] {
  const n = keys.length; let i = 0; while (i < n - 2 && f > keys[i + 1].f) i++;
  const A = keys[i], Bk = keys[i + 1], h = Bk.f - A.f, t = Math.max(0, Math.min(1, (f - A.f) / h));
  const slope = (j: number) => { const lo = Math.max(0, j - 1), hi = Math.min(n - 1, j + 1); const P = get(keys[lo]), Q = get(keys[hi]); return P.map((p, d) => (Q[d] - p) / (keys[hi].f - keys[lo].f)); };
  const p0 = get(A), p1 = get(Bk), m0 = slope(i), m1 = slope(i + 1), t2 = t * t, t3 = t2 * t;
  return p0.map((_, d) => (2 * t3 - 3 * t2 + 1) * p0[d] + (t3 - 2 * t2 + t) * h * m0[d] + (-2 * t3 + 3 * t2) * p1[d] + (t3 - t2) * h * m1[d]);
}
const sm = (x: number) => { const t = Math.max(0, Math.min(1, x)); return t * t * (3 - 2 * t); };
/** a push: in over 4 f to the anchor, hold 8 f, out over 7 f (19 f, camera_and_cuts 2: 16-22 f, in 3-5, out 5-7), +amt of scale */
export const pushEnv = (f: number, at: number) => (f < at - 4 || f > at + 15 ? 0 : f <= at ? sm((f - at + 4) / 4) : f <= at + 8 ? 1 : 1 - sm((f - at - 8) / 7));

export const shotAt = (Fs: number) => SHOTS.find((s) => Fs >= s.a && Fs < s.b) ?? SHOTS[SHOTS.length - 1];
/** the camera on the story clock (Fs may be -8..-1: the opening's lead-in shown at video frames 2022-2029) */
export function storyCam(Fs: number): Shot {
  const s = shotAt(Fs);
  let pos = herm(s.keys, Fs, (q) => q.pos) as V3; const tgt = herm(s.keys, Fs, (q) => q.tgt) as V3, fov = herm(s.keys, Fs, (q) => [q.fov ?? BASE])[0];
  let push = 0; for (const [at, amt] of s.pushes ?? []) push = Math.max(push, pushEnv(Fs, at) * amt);
  if (push > 0) { const d = sub(tgt, pos), L = Math.hypot(...d); pos = add(pos, sc(d, (1 - 1 / (1 + push)) * (L > 0 ? 1 : 0))); }
  // creep: every shot drifts in slowly (1.5 mm a frame, at most 5 % of the distance) so no stretch of the film is a frozen frame (K11 still <= 8 %)
  { const d = sub(tgt, pos), L = Math.hypot(...d), cr = Math.min(0.05 * L, 0.0015 * (Fs - s.a)); if (L > 0) pos = add(pos, sc(d, cr / L)); }
  pos = [pos[0], Math.min(1.23, Math.max(1.0, pos[1])), pos[2]];   // CHECK-CAMHEIGHT band 0.99-1.24 m (a push or a Hermite overshoot never leaves it)
  return { pos, target: tgt, fov: Math.min(BASE, Math.max(TIGHT, fov)), roll: 0 };
}
/** the film camera on the VIDEO clock */
export const filmCam = (F: number): Shot => storyCam(storyF(F));
