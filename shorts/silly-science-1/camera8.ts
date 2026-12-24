// silly-science-1 · C8 THE FILM CAMERA (composition DesertFilm). A pure function of the frame: filmCam(F).
// The camera runs on the STORY clock (storyF): the last 8 video frames (2022-2029) are story frames -8..-1, the opening shot's own
// lead-in, so video frame 2029 flows into frame 0 (the approved hard-cut loop at f2022, O42; O6 loop framing).
// 17 shots, 16 cuts inside the story + the loop cut at f2022 = 17 cuts (O46: 16, raised to 17 by the owner for the donkey sit). Rhythm inside the shots comes from moving
// cameras and pushes on anchor words (camera_and_cuts 2). fov 87.7 base, 74 on the close shots (set_spec 4). Owner rules met here:
// O25-O27 (foreground readability), O32 (statue in frame at f268), O41 (lying crew <= 20 f on screen), O42 (cut away from W1/W2),
// O43/O44 (the glide camera runs low beside the haulers, the stakes pass the lens). Every number is measured by checks.ts (C8 block).
import type { Shot } from "./layout";
import { storyF } from "./story";
import ZH from "./zoom8.json";   // fix round F8: the zoomed heads (tools8/zoom_heads.ts)

type V3 = [number, number, number];
export type Key = { f: number; pos: V3; tgt: V3; fov?: number };
export type ShotDef = { id: string; rows: string; a: number; b: number; close?: boolean; closeFrom?: number; line?: boolean; keys: Key[]; pushes?: [number, number][] };
const BASE = 87.7, TIGHT = 74;
const k = (f: number, pos: V3, tgt: V3, fov = BASE): Key => ({ f, pos, tgt, fov });

/** the shot list, story frames [a, b) */
export const SHOTS: ShotDef[] = [
  // C8 R1 owner note 1: the pour reads from f0 (tipped jug, thick stream, dark wet patch), closer on Tamu and the jug
  { id: "S1a pour", rows: "1", a: -8, b: 87, close: true, keys: [
      k(-8, [-2.1, 1.1, -1.55], [-3.15, 0.62, 0.45], TIGHT),
      k(87, [-2.30, 1.1, -1.20], [-3.15, 0.66, 0.45], TIGHT)],
    pushes: [[20, 0.12]] },
  // C8 R1 owner (O46): the first cut lands by ~3 s, on the gasping crew (row 2), back to Tamu by f138
  { id: "S2 gasp", rows: "2", a: 87, b: 138, keys: [
      k(87, [-8.5, 1.2, -4.0], [-5.6, 0.9, -0.5], TIGHT),
      k(138, [-8.05, 1.2, -3.65], [-5.6, 0.9, -0.5], TIGHT)],
    pushes: [[110, 0.12]] },
  { id: "S1b patch-drink", rows: "3-4", a: 138, b: 250, keys: [
      k(138, [-1.95, 1.15, -1.15], [-3.6, 0.8, 0.8]),   // C10 O27: targets 0.1 m to -z so crew1 is not cut by the edge for 46 f
      k(164, [-2.10, 1.12, -0.98], [-3.10, 0.62, 0.62], TIGHT),
      k(195, [-2.40, 1.1, -0.6], [-2.98, 1.05, 0.38], TIGHT),
      k(250, [-2.47, 1.09, -0.46], [-2.95, 1.12, 0.4], TIGHT)],
    pushes: [[205, 0.15]] },
  // C8 R1 owner Q3 "B, Front, Bek side": the carved front, lit by the low sun behind the camera, Tamu and Bek below it
  //   (the sun itself is behind the camera here: it cannot be in frame and show the front)
  { id: "S3 statue", rows: "5", a: 250, b: 379, keys: [
      k(250, [-4.95, 1.05, 0.80], [0.0, 2.35, -0.6], 80),   // O71 owner Q4: nudged sideways (+0.12-0.15 m) so Haru and his list are not hidden behind Tamu
      k(379, [-4.45, 1.05, 0.60], [0.0, 2.15, -0.6], 80)],
    pushes: [[311, 0.10]] },
  // C8 R1 owner Q1 "A, Medium" then "Smaller, more laughers": Tamu centred (~105 px), Bek and crew1 laughing whole in frame
  { id: "S4a laugh", rows: "6", a: 379, b: 447, keys: [
      k(379, [-7.85, 1.15, 0.25], [-3.0, 1.0, 0.3], TIGHT),   // C10 owner Q2 "A": nudged 0.2 m so the purple hauler (crew2) is fully out of frame, not cut by the right edge
      k(447, [-7.55, 1.15, 0.25], [-3.0, 1.0, 0.3], TIGHT)],
    pushes: [] },
  { id: "S4b bek", rows: "7-9", a: 447, b: 585, keys: [
      k(447, [-3.05, 1.24, -1.84], [-1.35, 1.2, -1.42], TIGHT),   // owner 2026-12-24 (after C11): a slow, clearly visible push-in on Bek across the shot,
      k(585, [-2.42, 1.21, -1.63], [-1.33, 1.22, -1.42], TIGHT)],   //   camera only; face, mouth and the reed stay in frame (the pulses removed: they read as grow-and-shrink)
    pushes: [] },
  { id: "S5 haru", rows: "10-14a", a: 585, b: 800, keys: [
      k(585, [3.65, 1.2, -1.35], [2.40, 1.68, 1.15]),
      k(610, [3.75, 1.2, -0.95], [2.62, 1.66, 1.30]),   // O68/O71 owner: Haru alone 0:20-0:26, a steady push-in, no pull-back ...
      k(652, [3.60, 1.2, -0.50], [2.60, 1.66, 1.30]),
      k(662, [3.52, 1.2, -0.30], [2.58, 1.65, 1.30], 80),   // ... a step tighter as both arms go up (f655) ...
      k(742, [3.44, 1.2, -0.10], [2.57, 1.64, 1.30], 78),
      k(752, [3.52, 1.2, -0.28], [2.56, 1.62, 1.30], TIGHT),   // ... and tighter again at the flex ("flexed" f751): head and the raised fist in frame
      k(800, [3.50, 1.2, -0.25], [2.56, 1.62, 1.30], TIGHT)],
    pushes: [[760, 0.15]] },   // O71: the per-line push pulses removed in 605-742 (they made him grow and shrink)
  { id: "S6 donkey", rows: "14b", a: 800, b: 833, close: true, keys: [   // C8 R1: the donkey's new mark on the open -z side; the eye-roll f821-833 on its face
      k(800, [-4.55, 1.1, -6.30], [-6.00, 1.05, -4.40], TIGHT),   // O65 owner should-fix: pulled back, no push, so the donkey's head stays inside the frame
      k(833, [-4.50, 1.1, -6.40], [-6.00, 1.05, -4.40], TIGHT)],
    pushes: [] },
  // C8 R1 owner Q2 "A, extra cut": a tighter wide on the pull, a close on the nose, the mound, the flag and the whole donkey sitting,
  //   back to the line by f1130 for the snap and the fall (the dressed corner is not moved)
  { id: "S7a haul wide", rows: "15-16", a: 833, b: 960, keys: [
      k(833, [-8.45, 1.15, -5.20], [-5.1, 1.0, 0.3], TIGHT),
      k(960, [-7.30, 1.15, -4.40], [-5.4, 1.05, 0.3], TIGHT)],   // fix round 2026-12-24 F1 (owner): pushes in on the straining faces, 0:27.8-0:32 (heads about 1.3x)
    pushes: [] },
  { id: "S7b mound close", rows: "16-17", a: 960, b: 1094, close: true, keys: [
      k(960, [-2.45, 1.55, -2.75], [-3.25, 1.05, 1.4], TIGHT),   // owner S1: starts further back for the push-in; the nose, the growing mound and the flag landing on top ("top" f1076)
      k(1094, [-2.00, 1.55, -1.70], [-3.60, 1.15, 1.4], TIGHT)],   // owner 2026-12-24 (after C12, S1): a slow push-in toward the mound top; the flag lands against the dune, clear of the red-band hauler's face
    pushes: [] },
  // C8 R1 owner "17th cut (Recommended)": the donkey (new mark, open -z side) sits whole on "enough" f1108, a clean angle with no dressing
  { id: "S7d donkey sit", rows: "18", a: 1094, b: 1126, keys: [
      k(1094, [-4.35, 1.1, -6.50], [-6.0, 0.85, -4.4], TIGHT),
      k(1126, [-4.80, 1.1, -6.25], [-6.0, 0.85, -4.4], TIGHT)],
    pushes: [[1108, 0.10]] },
  { id: "S7c line snap-fall", rows: "19-20", a: 1126, b: 1216, keys: [
      k(1126, [-8.15, 1.15, -4.95], [-5.1, 1.0, 0.3], TIGHT),
      k(1180, [-8.30, 1.15, -5.08], [-5.1, 0.98, 0.3], TIGHT),
      k(1194, [-8.40, 1.15, -5.15], [-5.1, 0.45, 0.3], TIGHT),   // O65 owner should-fix: tilts down as the crew land so the lying face sits above the caption band (f1196-1215)
      k(1216, [-8.45, 1.15, -5.20], [-5.1, 0.45, 0.3], TIGHT)],
    pushes: [] },
  // fix round 2026-12-24 F3 (owner): 0:41-0:43.5 the WHOLE statue, head in frame, from its sunlit side (every view that also shows Haru's face looks at the shaded side and has dressing in the lower-centre),
  // so "hadn't moved" reads; at W1 (f1290) a cut to the old close on Haru (his blank face), which keeps the hidden re-dress hidden (O42)
  { id: "S8a statue whole", rows: "20b-21", a: 1216, b: 1290, keys: [
      k(1216, [-2.62, 1.23, 4.55], [-0.5, 2.45, 0.6], TIGHT),   // from the SUNLIT side (sun behind camera-left): the stone is bright; no lying hauler, no prop in the lower-centre
      k(1290, [-2.45, 1.23, 4.20], [-0.5, 2.45, 0.6], TIGHT)],
    pushes: [] },
  { id: "S8 statue-haru", rows: "20b-21 (W1)", a: 1290, b: 1313, keys: [
      k(1216, [1.0, 1.15, -3.2], [1.3, 2.2, 0.3]),
      k(1313, [1.2, 1.12, -2.9], [1.4, 2.1, 0.4])],
    pushes: [[1280, 0.15]] },
  { id: "S9 glide", rows: "22-24a", a: 1313, b: 1537, line: true, keys: [
      k(1313, [-8.3, 1.05, -3.8], [-5.35, 1.0, 0.0]),
      k(1350, [-8.90, 1.05, -2.90], [-2.90, 1.8, 0.90]),
      k(1368, [-8.40, 1.05, -3.30], [-3.90, 1.65, 0.60]),
      k(1384, [-8.30, 1.20, -3.00], [-4.10, 1.75, 0.70]),   // O64 owner: hold the WIDE through "glided" (f1391-1415): the statue gliding past the stakes, riding at haul speed
      k(1418, [-10.60, 1.20, -3.00], [-6.40, 1.65, 0.70]),
      k(1440, [-10.99, 1.20, -3.20], [-10.12, 1.10, 0.00], TIGHT),   // then push in on Tamu about a second after the word; the one-eye wink f1440-1452 (O64)
      k(1452, [-11.80, 1.20, -3.20], [-10.93, 1.10, 0.00], TIGHT),
      k(1458, [-12.80, 1.10, -3.00], [-11.60, 1.00, 0.20]),
      k(1474, [-13.70, 1.03, -2.70], [-10.60, 0.80, 0.20]),
      k(1500, [-12.4, 1.0, -1.75], [-10.8, 0.2, 0.0], TIGHT),
      k(1530, [-14.2, 1.0, -1.65], [-12.6, 0.25, 0.0], TIGHT),   // O69 owner: hold the wave close-up through "wave." (f1520-1528) ...
      k(1537, [-14.25, 1.0, -1.66], [-12.65, 0.25, 0.0], TIGHT)],
    pushes: [[1520, 0.16]] },
  // C10 owner Q1 "A": the mechanism insert covers f1537-1583 (Desert.tsx draws Insert.tsx over the film); the camera behind it is never seen
  { id: "S9i insert (hidden)", rows: "25a", a: 1537, b: 1583, close: true, keys: [
      k(1537, [-14.00, 1.30, 4.20], [-21.4, 0.65, 1.25], TIGHT),
      k(1583, [-14.00, 1.30, 4.20], [-21.4, 0.65, 1.25], TIGHT)],
    pushes: [] },
  { id: "S9c castle", rows: "24b-25", a: 1583, b: 1621, line: true, keys: [   // ... then cut (19th, owner O72) from the insert straight to Bek and the castle on "like a sandcastle"
      k(1583, [-18.94, 1.11, 1.48], [-21.43, 0.65, 1.25], TIGHT),
      k(1621, [-19.05, 1.1, 1.5], [-21.45, 0.65, 1.25], TIGHT)],
    pushes: [[1600, 0.15]] },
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
      k(1882, [-19.6, 1.12, 1.6], [-21.55, 0.85, 0.85], TIGHT),   // C10 O27: the swing 0.2 m to +x so Bek is not cut by the edge for 22 f   // O66 F5: the swing to the jug spread over 1882-1922 (was 4.5 deg/f, donkey near the lens)
      k(1922, [-18.6, 1.15, -1.9], [-21.9, 1.0, -0.3]),
      k(1942, [-20.95, 1.13, -3.4], [-21.9, 0.9, -0.9]),
      k(2022, [-21.0, 1.14, -3.6], [-22.0, 0.9, -0.9])],
    pushes: [[1844, 0.14], [1880, 0.13], [1945, 0.14], [2018, 0.15]] },
];
/** C10 owner Q1 "A": the wet half of the mechanism insert (Insert.tsx, offset 58) covers the film at f1537-1583, then the castle shot resumes (cut 19) */
export const INSERT8: [number, number] = [1537, 1583];
export const inInsert = (F: number) => F >= INSERT8[0] && F < INSERT8[1];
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
  const hiY = Fs >= 960 && Fs < 1094 ? 1.55 : 1.23;   // O63 owner waiver: the mound close f960-1094 may rise to 1.55 m
  pos = [pos[0], Math.min(hiY, Math.max(1.0, pos[1])), pos[2]];   // CHECK-CAMHEIGHT band 0.99-1.24 m elsewhere (a push or a Hermite overshoot never leaves it)
  return { pos, target: tgt, fov: Math.min(BASE, Math.max(TIGHT, fov)), roll: 0 };
}
/** fix round 2026-12-24 F8 (owner): three snap zooms, story-clock frames (times given in the old cut x 30). In 0.3 s (ease-out),
 *  hold 0.7 s, back 0.3 s, all on the VIDEO clock (x 1.12 on the story clock); about 3x (the view angle's tangent / 3) onto the
 *  character's head. The 3D scene is drawn again at the narrow angle, so the characters stay sharp (no picture scaling). */
const SPD = 1.12, ZIN = 0.3 * 30 * SPD, ZHOLD = 0.7 * 30 * SPD, ZOUT = 0.3 * 30 * SPD;
export const ZOOMS = [
  { id: "z1 tamu eyes", who: "tamu", at: 180, len: ZIN + ZHOLD + ZOUT, up: 0.1, k: 3 },    // 0:06.0 Tamu's surprised eyes
  { id: "z2 bek smirk", who: "bek", at: 519, len: ZIN + ZHOLD + ZOUT, up: -0.55, k: 3 },   // review: aimed at the mouth (the smirk), so it sits above the caption line     // 0:17.3 the doubter's smirk
  { id: "z3 haru flex", who: "haru", at: 759, len: ZIN + ZHOLD + ZOUT, up: 0.2, arm: 0.3, side: "R", k: 1.8 },   // review: aimed between the face and the raised fist the camera sees, so the flex is in frame   // Haru's face is painted high on his head    // 0:25.3 Haru's flex
];
const easeOut = (t: number) => 1 - (1 - t) ** 3, easeInOut = (t: number) => t * t * (3 - 2 * t);
export const zoomAt = (Fs: number) => {
  for (const z of ZOOMS) { const u = Fs - z.at; if (u < 0 || u > z.len) continue;
    // the zoom stays inside its shot: when the shot ends sooner (Haru's flex, cut at f800), the hold is shortened so it is back by the cut
    const end = shotAt(z.at).b, hold = Math.max(0, Math.min(ZHOLD, end - z.at - ZIN - ZOUT - 0.5));
    if (u > ZIN + hold + ZOUT || Fs >= end) continue;
    const e = u < ZIN ? easeOut(u / ZIN) : u < ZIN + hold ? 1 : 1 - easeInOut((u - ZIN - hold) / ZOUT);
    const L = (ZH as any)[z.id] as { f: number; head: number[]; chin: number[] }[] | undefined; if (!L || !L.length) return null;
    const i = Math.max(0, Math.min(L.length - 2, Math.floor(Fs) - L[0].f)), t = Math.max(0, Math.min(1, Fs - L[i].f));
    const P = (k: string) => (L[i] as any)[k].map((v: number, d: number) => v + ((L[i + 1] as any)[k][d] - v) * t) as number[];
    const h = P("head"), c = P("chin"), r = Math.hypot(h[0] - c[0], h[1] - c[1], h[2] - c[2]);
    let face = [h[0], h[1] + z.up * r, h[2]] as V3;
    if ((z as any).arm) { const hr = P("handR"), hl = P("handL"), hand = (z as any).side === "L" ? hl : (z as any).side === "R" ? hr : hr[1] > hl[1] ? hr : hl, a = (z as any).arm;   // the raised fist (side: the one the camera sees)
      face = face.map((v, d) => v + (hand[d] - v) * a) as V3; }   // the head ball's centre, a touch up: the eyes sit there (stills fr1: the chin mid-point aimed too low)
    return { e, face, r, z }; }
  return null;
};
/** the film camera on the VIDEO clock (F may be fractional: the 1.12x film) */
export const filmCam = (F: number): Shot => {
  const Fs = storyF(F), s = storyCam(Fs), Z = zoomAt(Fs);
  if (!Z || Z.e <= 0) return s;
  // 3x (the owner's number) onto the eyes: these are already close shots, so at 3x the face fills the frame (an eye-level snap zoom)
  const t0 = Math.tan((s.fov * Math.PI) / 360), kMax = (Z.z as any).k ?? 3;
  const tgt = s.target.map((v, d) => v + (Z.face[d] - v) * Z.e) as V3, k = 1 + (kMax - 1) * Z.e;
  const fov = 2 * Math.atan(t0 / k) * 180 / Math.PI;
  return { ...s, target: tgt, fov };
};
