// Crow court · THE CAMERA of all 44 shots, as a pure function of the frame (the scene uses this same function).
// Every framing is written as: aim point, az (deg, 0 = from the audience side, + = from the right), el (deg, + = from above),
// size (m of picture height at the aim point), fov, roll. "prev" = start exactly where the shot before ended (one unbroken move).
import * as THREE from "three";
import type { Film, Shot, Person } from "../../checkers/shot_check";
import type { V3, CamFrame } from "../../checkers/camera_check";
import { people as everyone } from "./stage";
import { FRAMES, HARU_AT, BOOK, PORTRAIT, CUSHION, SACK, CHAIR, MAT, KING_BALC, STORE, PARK, BOARD, TALLY, BOX, LID, LOOP } from "./layout";
import LIST from "./plan/shot-list.json";
import WORDS from "./plan/words_en.json";

export { FRAMES, everyone };
type Row = { id: string; a: number; b: number; join: string; type: string; why: string; beat: string; light: string; light_why: string; move: string; push: number[]; hold: { from: number; to: number; why: string } | null; twist: boolean };
const rows = LIST as unknown as Row[];
export const ID = (id: string) => rows.findIndex((r) => r.id === id);
/** the point of the key object of every insert */
const EYE: V3 = [0.2, 2.2, -0.04], CROWN: V3 = [1.4, 6.26, -3.1];
const FOCUS: Record<string, V3> = { "2a": CUSHION, "3a": [SACK[0], 0.4, SACK[2]], "4b": [CHAIR[0], 0.6, CHAIR[2]], "5b": PORTRAIT, "7b": BOOK, "11b": MAT, "13a": EYE, "13c": CROWN, "17": BOARD.at };
export const SHOTS: Shot[] = rows.map((r) => ({ a: r.a, b: r.b, type: r.type, why: r.why, beat: r.beat, light: r.light, join: r.join as Shot["join"], push: r.push,
  ...(r.light_why ? { light_why: r.light_why } : {}), ...(r.move ? { move: r.move } : {}), ...(r.hold ? { hold: r.hold } : {}), ...(r.twist ? { twist: true } : {}), ...(FOCUS[r.id] ? { focus: FOCUS[r.id] } : {}) }));
export const shotAt = (F: number) => { const i = rows.findIndex((r) => F < r.b); return i < 0 ? rows.length - 1 : i; };

type S = { tg: V3; az: number; el: number; size: number; fov: number; roll: number };
const s = (tg: V3, az: number, el: number, size: number, fov = 82, roll = 0): S => ({ tg, az, el, size, fov, roll });
const R = Math.PI / 180, distOf = (q: S) => q.size / (2 * Math.tan((q.fov * R) / 2));
const toCam = (q: S): CamFrame => { const d = distOf(q), a = q.az * R, e = q.el * R;
  return { pos: [q.tg[0] + d * Math.sin(a) * Math.cos(e), q.tg[1] + d * Math.sin(e), q.tg[2] + d * Math.cos(a) * Math.cos(e)], target: q.tg, fov: q.fov, roll: q.roll }; };
const toS = (c: CamFrame): S => { const v = c.pos.map((p, i) => p - c.target[i]), d = Math.hypot(...v);
  return { tg: c.target, az: Math.atan2(v[0], v[2]) / R, el: Math.asin(v[1] / d) / R, size: 2 * d * Math.tan((c.fov * R) / 2), fov: c.fov, roll: c.roll ?? 0 }; };
const near = (a: number, b: number) => b + 360 * Math.round((a - b) / 360);
const mixS = (a: S, b: S, t: number, ts = t): S => { const m = (x: number, y: number) => x + (y - x) * t;
  return { tg: [m(a.tg[0], b.tg[0]), m(a.tg[1], b.tg[1]), m(a.tg[2], b.tg[2])], az: m(a.az, near(a.az, b.az)), el: m(a.el, b.el), size: a.size * Math.pow(b.size / a.size, ts), fov: m(a.fov, b.fov), roll: m(a.roll, b.roll) }; };
type Ease = (t: number) => number;
const lin: Ease = (t) => t, io: Ease = (t) => t * t * (3 - 2 * t), soft: Ease = (t) => 0.5 * t + 0.5 * io(t), out3: Ease = (t) => 1 - (1 - t) ** 3, out2: Ease = (t) => 1 - (1 - t) ** 2;
/** keys: [frame, framing, ease INTO this key]. The first key may be "prev". pose = pos + target given directly (long flights) */
type Key = [number, S | "prev", Ease?, Ease?];   // 4th: its own ease for the size, so a push can sit on a steady size
const P = (pos: V3, target: V3, fov = 84, roll = 0): S => toS({ pos, target, fov, roll });

/** 1a, the frame the film loops into: also the last framing of 20b, moved to the lane */
const HOOK0 = s([-0.05, 0.78, 0], 10, -13, 4.15, 80), HOOK1 = s([-0.03, 0.77, 0], 8.5, -13.5, 4.02, 80);
const loop = (q: S): S => ({ ...q, tg: [q.tg[0] + LOOP[0], q.tg[1] + LOOP[1], q.tg[2] + LOOP[2]] });
const hx = HARU_AT[0], hz = HARU_AT[2], kb = KING_BALC;

const PLAN: Record<string, Key[]> = {
  "1a": [[0, HOOK0], [34, HOOK1, lin]],
  "1b": [[35, s([0.0, 0.95, 0], -8, -6, 4.7, 80)], [60, s([0.35, 2.05, -1.2], -3, 1, 14.5, 88), io]],
  "1c": [[61, s([-0.42, 1.1, -0.1], 18, -14, 3.8)], [91, s([-0.45, 1.1, -0.05], 12, -13, 3.35), lin]],
  "2a": [[92, "prev"], [128, s([1.66, 1.2, 0.54], 58, 8, 1.6), out3], [149, s([1.68, 1.22, 0.54], 66, 11, 1.42), lin]],
  "2b": [[150, s([kb[0], kb[1] + 1.35, kb[2] + 0.1], -68, -8, 5.2)], [166, s([kb[0], kb[1] + 1.42, kb[2] + 0.12], -74, -5, 1.28), out3], [176, s([kb[0], kb[1] + 1.43, kb[2] + 0.12], -75, -4.5, 1.2), lin]],
  "2c": [[177, s([0.75, 1.55, -0.2], -58, -14, 4.0, 84, 0)], [228, s([0.8, 1.6, -0.25], -66, -20, 3.3, 84, 6.5), soft]],
  "3a": [[229, s([2.05, 0.52, 0.9], 2, 20, 1.7)], [268, s([2.12, 0.46, 0.94], 20, 25, 1.5), lin]],
  "3b": [[269, s([STORE + 0.2, 0.98, 0.1], -12, 1, 2.6)], [317, s([STORE + 0.24, 1.0, 0.1], 8, -1, 2.3), lin]],
  "3c": [[318, s([STORE + 0.56, 1.15, 0.3], 14, 2, 2.4)], [333, s([STORE + 0.645, 1.25, 0.31], 6, 0, 0.5), out3], [352, s([STORE + 0.65, 1.253, 0.31], 3, 0, 0.42), lin]],
  "4a": [[353, s([-1.4, 1.3, -0.52], -20, -1, 2.4)], [393, s([-1.38, 1.32, -0.52], -6, 1, 2.15), lin]],
  "4b": [[394, s([-1.56, 1.06, -0.77], 12, 6, 1.8)], [416, s([-1.6, 1.06, -0.77], 4, 8, 1.7), lin]],
  "4c": [[417, "prev"], [462, s([-3.3, 1.75, -2.6], 14, 3, 9.2, 86), io]],
  "5a": [[463, "prev"], [508, s([hx, 5.75, hz + 0.1], -32, -26, 4.6), soft, out3]],
  "5b": [[509, s([0.24, 5.78, -4.0], -8, 1, 1.75)], [573, s([0.32, 5.82, -3.95], 8, -3, 1.5), lin]],
  "6a": [[574, s([hx, 5.55, hz], 16, 1, 2.75)], [606, s([hx, 5.55, hz], 6, 2, 2.45), lin]],
  "6b": [[607, "prev"], [622, P([-0.1, 5.86, -3.1], [4.62, 5.36, -1.4], 84), io], [659, P([-0.05, 5.84, -3.05], [4.72, 5.3, -1.2], 82), lin]],
  "7a": [[660, s([hx, 5.66, hz + 0.1], -16, -26, 3.2)], [681, s([hx, 5.68, hz + 0.1], -12, -26, 3.05), lin], [685, s([hx, 5.72, hz + 0.1], -11, -26, 2.45), lin], [700, s([hx, 5.74, hz + 0.1], -7, -24, 2.35), lin]],
  "7b": [[701, "prev"], [728, s([hx, 5.8, BOOK[2]], 2, -8, 1.62), soft, out3], [741, s([hx, 5.78, BOOK[2]], 6, -3, 1.52), lin]],
  "8a": [[742, "prev"], [774, s([1.75, 1.42, 2.9], 4, 6, 2.1), io, out3], [785, s([1.98, 1.42, 2.75], 6, 4, 2.05), lin]],
  "8b": [[786, "prev"], [826, s([4.0, 1.42, 2.6], -2, 2, 2.0), soft], [831, s([4.05, 1.42, 2.6], -3, 1.5, 1.98), lin]],
  "9": [[832, "prev"], [862, s([3.3, 1.2, 2.86], 15, -33, 1.45, 76), io], [899, s([3.26, 1.22, 2.84], 17, -33.5, 1.32, 76), lin]],
  "10a": [[900, s([0.06, 1.45, 0], -8, 62, 3.4)], [946, s([0.06, 1.4, 0], 14, 70, 2.9), lin]],
  "10b": [[947, s([0.06, 1.53, 0], 9, 3, 1.44)], [991, s([0.06, 1.53, 0], 2, 1, 1.36), lin]],
  "11a": [[992, s([0.5, 2.6, -1.4], -10, 4, 14.2, 88)], [1021, s([0.6, 2.5, -1.4], -4, 6, 12.8, 88), lin]],
  "11b": [[1022, s([4.15, 0.6, -1.85], -70, 12, 1.75)], [1064, s([4.12, 0.5, -1.83], -58, 16, 1.6), lin]],
  "12a": [[1065, s([hx, 5.55, hz], -12, -2, 2.8)], [1106, s([hx, 5.56, hz], 4, -1, 2.5), lin]],
  "12b": [[1107, s([hx, 5.6, hz], 16, -6, 4.8)], [1123, s([hx, 5.74, hz], 6, 0, 1.3), out3], [1154, s([hx, 5.75, hz], 2, 1, 1.2), lin]],
  "13a": [[1155, s([0.18, 2.19, -0.03], 24, 2, 0.7)], [1178, s([0.195, 2.198, -0.04], 18, 2, 0.6), lin], [1197, s([0.75, 3.4, -1.3], 2, 11, 12.5, 86), io]],
  "13b": [[1198, "prev"], [1228, s([hx, 6.05, hz], 6, 7, 5.4, 84, 4.4), soft], [1230, s([hx, 6.06, hz], 6, 7, 5.2, 84, 4.4), lin]],
  "13c": [[1231, "prev"], [1246, s([hx, 6.02, hz], 2, 3, 1.4, 82, 0), out3], [1259, s([hx, 6.04, hz], -1, 2, 1.32, 82, 0), lin]],
  "14": [[1260, P([-0.12, 0.48, 3.8], [0.0, 1.12, 1.3], 84)], [1289, P([0.02, 0.5, 3.66], [0.02, 1.1, 1.3], 84), lin]],
  "15a": [[1290, "prev"], [1304, P([0.06, 0.62, 2.79], [0.05, 0.64, 2.6], 84), io], [1305, P([STORE + 0.02, 0.42, 1.3], [STORE, 1.2, -0.9], 84), lin], [1320, P([STORE, 0.52, 0.45], [STORE, 1.6, -0.9], 84), soft]],
  "15b": [[1321, s([STORE, 1.7, -0.9], 3, -26, 2.05)], [1362, s([STORE, 1.74, -0.9], -5, -23, 1.75), lin]],
  "16a": [[1363, s([PARK + 0.25, 0.9, 0.2], -14, 0, 3.6)], [1418, s([PARK + 0.1, 1.9, -0.6], 4, 5, 10.5, 86), io]],
  "16b": [[1419, P([PARK - 0.32, 1.42, 3.25], [PARK - 0.18, 1.42, 0], 84)], [1449, P([PARK - 0.16, 1.4, 3.1], [PARK - 0.15, 1.42, 0], 84), lin]],
  "16c": [[1450, s(TALLY, -10, 66, 2.15)], [1505, s(TALLY, 7, 76, 1.8), lin]],
  "17": [[1506, s(BOARD.at, -1.2, -0.5, 1.93)], [1549, s(BOARD.at, 0.8, 0, 1.87), lin]],
  "18a": [[1550, "prev"], [1574, s([PRINT_X(), 1.34, 0], -9, -22, 2.45), io], [1624, s([PRINT_X(), 1.36, 0], 5, -25, 2.25), lin]],
  "18b": [[1625, "prev"], [1660, s([PRINT_X(), 1.42, 0], 8, 1, 5.6, 84), io], [1662, s([PRINT_X(), 1.42, 0], 8, 1, 5.7, 84), lin]],
  "19a": [[1663, s([0.06, 1.18, 1.5], 9, 8, 3.4)], [1711, s([0.04, 1.2, 1.5], -5, 8, 3.0), lin]],
  "19b": [[1712, "prev"], [1726, P([-1.35, 2.3, 0.9], [-2.0, 1.7, -4.0], 86), io], [1744, P([-2.2, 1.7, -8.6], [-2.2, 1.35, -13], 86), lin], [1769, P([-2.5, 1.55, -13.4], [BOX.x + 0.1, 1.15, BOX.z + 1.6], 86), out2]],
  "19c": [[1770, s([BOX.x, 1.75, BOX.z + 0.3], 12, 72, 5.3)], [1809, s([BOX.x, 0.9, BOX.z + 0.2], -4, 42, 4.2), soft]],
  "20a": [[1810, s([LID[0], 1.76, LID[2]], 18, -4, 1.5)], [1846, s([LID[0] + 0.02, 1.77, LID[2]], 8, -5, 1.4), lin]],
  "20b": [[1847, "prev"], [1863, s([LID[0] + 0.1, 1.62, LID[2]], 6, -9, 1.5), io], [1893, loop(s([-0.07, 0.8, 0], 11, -12.6, 4.24, 80)), io], [1913, loop(HOOK0), lin]],
};
function PRINT_X() { return BOARD.at[0]; }

const memo = new Map<string, S>();
const endOf = (i: number): S => { const k = "e" + i; let v = memo.get(k); if (!v) { v = toS(camera(SHOTS[i].b - 1)); memo.set(k, v); } return v; };
export const camera = (F: number): CamFrame => {
  const i = shotAt(F), r = rows[i], h = r.hold, f = h ? (F <= h.from ? F : F < h.to ? h.from : F - (h.to - h.from)) : F;
  const K = PLAN[r.id], first = K[0][1] === "prev" ? endOf(i - 1) : (K[0][1] as S);
  let q = first;
  for (let k = 1; k < K.length; k++) { const f0 = K[k - 1][0], f1 = K[k][0], b = K[k][1] as S;
    if (f <= f0) break;
    const t = Math.min(1, (f - f0) / (f1 - f0)), e = K[k][2] ?? lin; q = mixS(k === 1 ? first : (K[k - 1][1] as S), b, e(t), (K[k][3] ?? e)(t)); }
  if (r.id !== "20b") q = { ...q, az: q.az + 0.035 * (f - r.a) };   // the hand never stops: a hair of drift under every move, so no frame outside a hold is dead
  const c = toCam(q);
  for (const p of r.push) { const e0 = F - p; if (e0 <= 0 || e0 >= 10) continue; const e = e0 < 4 ? e0 / 4 : (10 - e0) / 6, kk = 1 + 0.18 * e * e * (3 - 2 * e);
    c.pos = c.target.map((v, j) => v + (c.pos[j] - v) / kk) as V3; }
  return c;
};
/** everyone who is in the picture on this frame: true feet and heights from stage.ts, without those behind the camera or wholly outside the frame */
const eye = new THREE.PerspectiveCamera();
export const people = (F: number, v: 1 | 2 = 1): Person[] => { const c = camera(F); eye.fov = c.fov; eye.aspect = 9 / 16; eye.near = 0.02; eye.far = 3000; eye.position.set(...c.pos); eye.up.set(0, 1, 0); eye.lookAt(...c.target); eye.rotateZ((c.roll ?? 0) * R); eye.updateProjectionMatrix(); eye.updateMatrixWorld();
  return everyone(F, v).filter((p) => [0, 0.25, 0.5, 0.75, 0.88, 1].some((k) => { const v = new THREE.Vector3(p.x, p.y + p.h * k, p.z), z = v.clone().applyMatrix4(eye.matrixWorldInverse).z; v.project(eye); return z < -0.05 && Math.abs(v.x) < 1.15 && Math.abs(v.y) < 1.02; })); };
export const words = (WORDS as { w: string; a: number; b: number }[]).map((w, i, A) => { const f0 = Math.round(w.a * 30); let e = i + 1; while (e < A.length && Math.round(A[e].a * 30) <= f0) e++;
  return { t: w.w, f0, f1: Math.max(Math.round(w.b * 30), w.b - w.a < 0.02 && e < A.length ? Math.round(A[e].a * 30) : 0) }; });
/** sound cues that the picture and the mix share (frame, kind); the full effect list is written at C11 */
export const cues = [{ f: 0, kind: "gavel" }, { f: 11, kind: "creak" }, { f: 40, kind: "lever_heave" }, { f: 52, kind: "lever_heave" }, { f: 76, kind: "sleeve_slip" }, { f: 84, kind: "doors_slam" }, { f: 95, kind: "door_bump" }, { f: 104, kind: "door_bump" }, { f: 1198, kind: "low_hit" }, { f: 1204, kind: "drone" }];
export const film: Film = { frames: FRAMES, camera, shots: SHOTS, people, words, cues };
