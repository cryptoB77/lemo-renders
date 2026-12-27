// EXAMPLE shots.ts (test film, 34 s): the shape every Short's shots.ts has. Camera and people are pure functions of the frame,
// the SAME ones the scene renders. FAULT=<name> (node only) plants a fault so the checker can be proven.
import type { Film, Shot, Person } from "../../checkers/shot_check";
import type { V3, CamFrame } from "../../checkers/camera_check";

const FAULT = typeof process !== "undefined" ? process.env?.FAULT ?? "" : "";
export const FRAMES = 1020, FOV = 80;
const lerp = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const inOut = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2), out3 = (t: number) => 1 - Math.pow(1 - t, 3);

type K = "hook" | "pull" | "ins" | "two" | "low" | "trav" | "snap" | "ots" | "bird" | "react" | "arc" | "twist";
const ORDER: K[] = ["hook", "pull", "ins", "two", "low", "trav", "snap", "ots", "bird", "react", "arc", "low", "ins", "ots", "trav", "bird", "twist"];
const TYPE: Record<K, string> = { hook: "hook_mcu", pull: "wide_reveal", ins: "insert_cu", two: "two_shot", low: "low_angle", trav: "env_move", snap: "reaction_cu", ots: "over_shoulder", bird: "birds_eye", react: "reaction_cu", arc: "two_shot", twist: "hook_mcu" };
const FOCUS: V3 = [0.5, 0.9, -0.3];
/** start, end, target of each kind of framing */
const CAM: Record<K, [V3, V3, V3]> = {
  hook: [[0, 1.1, 1.65], [0, 1.1, 1.52], [0, 1.1, 0]], pull: [[0, 1.2, 2.2], [0, 1.5, 4.6], [0, 1.1, 0]], ins: [[0.5, 1.15, 0.65], [0.5, 1.12, 0.57], FOCUS],
  two: [[-0.3, 1.1, 3.0], [0.2, 1.1, 2.7], [0, 1.1, 0]], low: [[0.6, 0.55, 2.2], [0.4, 0.55, 1.95], [0, 1.15, 0]], trav: [[-2.6, 1.1, 3.0], [2.6, 1.1, 3.0], [-2.6, 1.1, 0]],
  snap: [[0, 1.45, 3.6], [0, 1.45, 0.82], [0, 1.45, 0]], ots: [[-0.55, 1.15, 2.0], [-0.5, 1.15, 1.85], [0, 1.1, 0]], bird: [[1.5, 4.4, 3.0], [-1.5, 4.0, 2.8], [0, 0.6, 0]],
  react: [[0, 1.4, 0.95], [0, 1.4, 0.84], [0, 1.4, 0]], arc: [[-1.3, 1.1, 2.6], [1.3, 1.1, 2.6], [0, 1.1, 0]], twist: [[0, 1.1, 1.75], [0, 1.1, 1.45], [0, 1.1, 0]],
};
const start = (i: number) => (i === 0 ? 0 : i === 1 ? 36 : i * 60);
const WHY = ["the bare claim needs a face on frame zero", "the second line opens the whole courtyard", "the object he talks about fills frame", "both of them answer each other here",
  "the judge looms over him now", "we fly past the bench to the gate", "her face flips on that one word", "seen from behind the man accused", "the layout of the line up matters",
  "nobody moves while that sinks in", "we circle the wig to size it", "power shifts so we look up", "the clue sits small on the ledger", "the accuser stares down the bird",
  "the thief slips out through the doorway", "from above the whole crowd turns", "the last line lands and tilts"];
export const SHOTS: Shot[] = ORDER.map((k, i) => {
  const a = start(i), b = i === ORDER.length - 1 ? FRAMES : start(i + 1);
  const s: Shot = { a, b, type: TYPE[k], why: WHY[i], beat: "normal", light: "day", join: "fade" };
  if (k === "snap") s.move = "snap_in"; if (k === "pull") s.move = "pull_reveal"; if (k === "trav") s.move = "travel"; if (k === "arc") s.move = "arc";
  if (i === 4) s.move = "roll_low"; if (i === 1) s.move = "pull_reveal"; 
  if (k === "ins") s.focus = FOCUS;
  if (k === "react") s.hold = { from: a + 20, to: a + 40, why: "surprise" };
  s.push = ["snap", "pull", "trav", "arc"].includes(k) ? [] : k === "react" ? [a + 44] : [a + 14];
  if (i % 2 === 0 && ["hook", "ins", "low", "ots", "bird"].includes(k) && i !== 4 && i !== 0) s.push = [a + 8, a + 32];
  if (k === "twist") { s.twist = true; s.beat = "twist"; s.light = "night"; s.push = [a + 14]; }
  return s;
});
if (FAULT === "lens") SHOTS[3].lens = "";
if (FAULT === "cuts") for (const i of [2, 3, 5, 7]) SHOTS[i].join = "cut";
if (FAULT === "fade") SHOTS[3].fade = 12;
if (FAULT === "types") SHOTS[3].type = "insert_cu";
if (FAULT === "why") SHOTS[5].why = SHOTS[4].why;
if (FAULT === "light") SHOTS[6].beat = "mystery";
if (FAULT === "hold") SHOTS[9].hold = { from: SHOTS[9].a + 10, to: SHOTS[9].a + 55, why: "surprise" };
if (FAULT === "move") SHOTS[3].move = "snap_in";

export const camera = (F: number): CamFrame => {
  let i = SHOTS.findIndex((s) => F < s.b); if (i < 0) i = SHOTS.length - 1;
  const s = SHOTS[i], k = ORDER[i], [p0, p1, tg] = CAM[k], L = s.b - s.a;
  let t = Math.max(0, F - s.a);
  if (k === "react") { const h = 20, e = 40; t = t < h ? t : t < e ? h : h + (t - e); if (FAULT === "stuck") t = 0; }
  let u = k === "snap" ? (t < 20 ? out3(t / 20) : 1) : t / (L - 1);
  if (k === "snap") u = t < 20 ? out3(t / 20) : 1 + (t - 20) * 0.0012;
  if (k === "pull") u = inOut(Math.min(1, t / (L - 1)));
  let pos = k === "snap" ? (() => { const z = (d0: number, d1: number) => d0 * Math.pow(d1 / d0, Math.min(1, u)) * (1 - Math.max(0, u - 1)); return [0, 1.45, z(3.6, 0.82)] as V3; })() : lerp(p0, p1, u);
  let target: V3 = k === "trav" ? [pos[0], tg[1], tg[2]] : tg;
  let fov = FOV; if (FAULT === "lens" && i === 3) { fov = 40; pos = [pos[0], pos[1], pos[2] * 2.3]; }
  if (FAULT === "high" && i === 0) pos = [pos[0], pos[1] + 1.2, pos[2]];
  if (FAULT === "caption" && i === 0) target = [target[0], target[1] + 0.85, target[2]];
  for (const p of s.push ?? []) { const q = F - p, e = q <= 0 || q >= 10 ? 0 : q < 4 ? q / 4 : (10 - q) / 6, kk = 1 + 0.17 * e * e * (3 - 2 * e);
    if (e) pos = target.map((v, j) => v + (pos[j] - v) / kk) as V3; }
  const roll = k === "twist" ? 4 : i === 4 ? 6 : 0;
  return { pos, target, fov, roll };
};

export const people = (F: number): Person[] => {
  let i = SHOTS.findIndex((s) => F < s.b); if (i < 0) i = SHOTS.length - 1;
  const k = ORDER[i], P = (id: string, x: number, z: number): Person => ({ id, x, y: 0, z, h: 1.65 });
  if (k === "two" || k === "arc") return [P("a", -0.45, 0), P("b", 0.45, -0.2)];
  if (k === "ots") return [P("a", -0.5, 1.0), P("b", 0.3, -0.8)];
  if (k === "ins") return [P("a", -0.9, -1.2)];
  if (k === "pull" || k === "bird" || k === "trav") return [P("a", -0.3, 0), P("b", 0.5, -0.6)];
  return [P("a", 0, 0)];
};
export const words = SHOTS.map((s) => ({ f0: FAULT === "words" ? s.a + 11 : s.a + 1 }));
const tw = SHOTS[SHOTS.length - 1].a;
export const cues = [{ f: 0, kind: "hit" }, { f: tw, kind: "low_hit" }, ...(FAULT === "drone" ? [] : [{ f: tw + 6, kind: "drone" }])];
export const film: Film = { frames: FRAMES, camera, shots: SHOTS, people, words, cues };
