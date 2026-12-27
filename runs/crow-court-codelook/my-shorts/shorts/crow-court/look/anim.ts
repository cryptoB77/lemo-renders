// Code look · THE ACTING, frames 0-91. Every joint has a list of targets (what the actor WANTS) and a spring (what the body DOES): so each part starts
// late, overshoots a little and settles, the hand after the forearm after the upper arm. Cloth is a chain of points with weight and air. All springs
// are worked out once from frame -30, then read by time, so any frame renders alone.
import { lerp, clamp, rot, add, n1, type P2 } from "./painter";
import { joints, type BoyPose } from "./boy";
import type { TigerPose, PawPose } from "./tiger";
import type { CrowPose } from "./crow";
export const SUB = 4, T0 = -30, T1 = 93, N = (T1 - T0) * SUB + 1;
type K = [number, number, number?];   // frame, value, frames taken to get there (default 2)
const target = (k: K[], t: number) => { let v = k[0][1]; for (let i = 1; i < k.length; i++) { const [f, x, d = 2] = k[i]; if (t <= f - d) break; const u = clamp((t - f + d) / d); v = lerp(v, x, u * u * (3 - 2 * u)); } return v; };
const sample = (a: Float32Array, t: number) => { const x = clamp((t - T0) * SUB, 0, N - 1), i = Math.min(N - 2, Math.floor(x)); return a[i] + (a[i + 1] - a[i]) * (x - i); };
/** spring track: hz = how quick the part is, z = damping (1 = no overshoot), add = extra motion on top of the target */
const track = (k: K[], hz: number, z: number, extra?: (t: number) => number, kick: [number, number][] = []) => { const o = new Float32Array(N), w = (2 * Math.PI * hz) / 30, h = 1 / SUB; let x = target(k, T0) + (extra?.(T0) ?? 0), v = 0; for (let i = 0; i < N; i++) { const t = T0 + i * h, g = target(k, t) + (extra?.(t) ?? 0); for (const [f, a] of kick) if (Math.abs(t - f) < h / 2) v += a; for (let s = 0; s < 3; s++) { v += (w * w * (g - x) - 2 * z * w * v) * (h / 3); x += v * (h / 3); } o[i] = x; } return (t: number) => sample(o, t); };
const pulse = (t: number, a: number, b: number, r = 2) => clamp((t - a) / r) * clamp((b - t) / r);
const osc = (t: number, per: number, ph = 0) => Math.sin(((t / per) + ph) * Math.PI * 2);

// =============== TAMU ===============
/** hips in metres above the paving, on the picture plane x (world). Three staged falls, one per shot */
/** the boy falls a little in front of the pit's middle, so he is the biggest thing in the picture */
export const BOY_Z = 0.3;
export const boyHip = (t: number): P2 => {
  if (t < 34.99) { const a = t <= 11 ? 0.80 - 0.0052 * t : 0.743 - 0.004 * (t - 11) * clamp((16 - t) / 5, 0.3, 1), wind = 0.035 * clamp((t - 12) / 3) * clamp((17.2 - t) / 1.2), d = clamp((t - 16) / 18); return [0.44 - 0.08 * clamp((t - 16) / 18), a - wind + 0.05 * pulse(t, 15.4, 19, 1.4) - 0.34 * Math.pow(d, 1.8)]; }
  if (t < 60.99) { const d = clamp((t - 35) / 26); return [0.12, 2.0 - 0.95 * Math.pow(d, 1.6)]; }
  const d = clamp((t - 61) / 23); if (t < 84) return [0.1 + 0.04 * d, 1.36 - 1.2 * Math.pow(d, 1.9)];
  const u = t - 84; return [0.14 + 0.012 * Math.min(u, 7), 0.16 + (u < 1.4 ? -0.02 * Math.sin((u / 1.4) * Math.PI) : 0.36 * Math.sin(Math.PI * clamp((u - 1.4) / 8.4)))]; };
const pedal = (a: number, per: number, ph: number) => (t: number) => a * osc(t, per, ph) * (pulse(t, 23, 35.5, 3) * 0.95 + pulse(t, 35.5, 72, 1) + pulse(t, 76, 84, 2) * 0.6);
const flut = (a: number, per: number, ph: number) => (t: number) => a * osc(t, per, ph) * clamp((12 - t) / 3);
const both = (...f: ((t: number) => number)[]) => (t: number) => f.reduce((s, g) => s + g(t), 0);
const shiver = (a: number, s: number) => (t: number) => a * n1(t * 0.9, s) * pulse(t, 17, 40, 2);
const TR = {
  rot: track([[-6, -0.3], [12, -0.2, 3], [15, 0.0, 2], [17, 0.1, 1.2], [30, -0.06, 8], [36, 0.12, 1], [58, -0.12, 14], [62, 0.1, 1], [74, -0.06, 8], [84, -0.14, 4], [86, -0.2, 1], [90, 0.02, 3]], 5, 0.55, flut(0.035, 22, 0.1)),
  sq: track([[-6, 1], [12.4, 1.03, 1], [15.2, 0.8, 2.4], [16.4, 1.15, 1], [19, 1.02, 2], [60, 1.05, 4], [82, 1.12, 5], [84.1, 1.12, 1], [85, 0.58, 0.9], [87, 1.14, 1.4], [90, 1, 2]], 9, 0.5),
  bend: track([[-6, 0.12], [15, -0.18, 3], [16.6, 0.2, 1.2], [24, -0.08, 5], [32, 0.14, 5], [40, -0.12, 5], [50, 0.12, 6], [60, -0.1, 6], [70, 0.1, 6], [84, -0.05, 4], [86, 0.2, 1], [90, 0.02, 3]], 4.4, 0.5),
  turn: track([[-6, 0.05], [12.5, -0.1, 2], [16.5, 0.12, 1.4], [40, -0.1, 8], [66, 0.12, 4], [80, -0.12, 3]], 4, 0.7),
  hr: track([[-6, 0.17], [12.6, -0.06, 1.8], [15.3, -0.02, 2], [16.6, -0.13, 1], [22, 0.05, 4], [35, 0.0, 6], [48, 0.12, 6], [62, -0.02, 2], [79, -0.16, 2.4], [84.4, 0.04, 1], [85.4, 0.2, 1], [89, -0.1, 3]], 5, 0.42, both(flut(0.02, 26, 0.5), shiver(0.04, 3))),
  hx: track([[-6, 6], [13, -5, 2], [16.6, 4, 1], [24, 0, 4]], 5, 0.5),
  hy: track([[-6, 6], [12.8, 9, 1.6], [15.3, 26, 2.2], [16.5, -20, 1], [20, -3, 2], [83, -4, 3], [85, 34, 1], [87, -14, 1.6], [90, 0, 2]], 7, 0.42),
  hs: track([[-6, 1], [15.3, 0.9, 2], [16.5, 1.12, 1], [20, 1.02, 2], [84.2, 1.05, 1], [85.2, 0.8, 1], [87, 1.08, 2], [90, 1, 2]], 9, 0.5),
  aL0: track([[-6, -128], [13, -118, 2], [15.3, -62, 2.2], [16.7, -152, 1.1], [21, -132, 3], [36, -120, 2], [83, -128, 3], [85.4, -98, 1.2], [88, -60, 3]], 5.2, 0.46, both(flut(7, 24, 0), pedal(30, 9, 0))),
  aL1: track([[-6, -168], [13.6, -160, 2], [15.6, -168, 2.2], [17.2, -176, 1.2], [21.6, -142, 3], [36, -146, 2], [83.6, -158, 3], [86, -60, 1.6], [89, -8, 3]], 3.8, 0.36, both(flut(13, 24, -0.12), pedal(36, 9, -0.17))),
  aR0: track([[-6, 122], [13, 112, 2], [15.3, 60, 2.2], [16.9, 150, 1.1], [21, 134, 3], [36, 122, 2], [83, 130, 3], [85.6, 100, 1.2], [88, 62, 3]], 5.2, 0.46, both(flut(-6, 24, 0.3), pedal(30, 9, 0.45))),
  aR1: track([[-6, 158], [13.6, 160, 2], [15.6, 166, 2.2], [17.4, 178, 1.2], [21.6, 142, 3], [36, 146, 2], [83.6, 158, 3], [86.2, 64, 1.6], [89, 10, 3]], 3.8, 0.36, both(flut(-12, 24, 0.18), pedal(36, 9, 0.28))),
  lL0: track([[-6, -98], [13.4, -106, 2.4], [15.4, -112, 2], [16.8, -58, 1.2], [21, -74, 3], [29.6, -104, 1.6], [33, -84, 3], [36, -96, 2], [61, -100, 1], [83, -112, 4], [85, -84, 1], [87, -70, 2]], 5, 0.45, both(flut(4, 24, 0.4), pedal(34, 7.5, 0))),
  lL1: track([[-6, -52], [13.8, -30, 2.4], [15.6, 34, 2], [17.4, -84, 1.4], [21.6, -52, 3], [30, 8, 1.8], [33.4, -30, 3], [36, -40, 2], [61, -50, 1], [83.4, -80, 4], [85.6, -100, 1.2], [88.4, -58, 3]], 3.6, 0.34, both(flut(11, 24, 0.26), pedal(44, 7.5, -0.2))),
  lR0: track([[-6, 74], [13.4, 84, 2.4], [15.4, 100, 2], [17, 50, 1.2], [21, 66, 3], [29.8, 100, 1.6], [33, 78, 3], [36, 92, 2], [61, 98, 1], [83, 110, 4], [85, 84, 1], [87.2, 70, 2]], 5, 0.45, both(flut(-5, 24, 0.1), pedal(34, 7.5, 0.5))),
  lR1: track([[-6, 22], [13.8, 10, 2.4], [15.6, -36, 2], [17.6, 88, 1.4], [21.6, 40, 3], [30.2, -10, 1.8], [33.4, 26, 3], [36, 36, 2], [61, 48, 1], [83.4, 78, 4], [85.8, 100, 1.2], [88.6, 58, 3]], 3.6, 0.34, both(flut(-12, 24, -0.05), pedal(44, 7.5, 0.3))),
  fL: track([[-6, -120], [15.8, -40, 2], [18, -128, 1.6], [24, -100, 4], [36, -60, 2], [84, -90, 4], [86, -170, 1.4], [90, -130, 3]], 3, 0.3, both(flut(14, 24, 0.12), pedal(30, 7.5, -0.35))),
  fR: track([[-6, 58], [15.8, 20, 2], [18, 128, 1.6], [24, 96, 4], [36, 60, 2], [84, 90, 4], [86.2, 170, 1.4], [90, 130, 3]], 3, 0.3, both(flut(-14, 24, -0.2), pedal(30, 7.5, 0.15))),
  hat: track([[-6, 0], [15.4, -3, 1.6], [16.8, 34, 1], [20, 0, 2.4], [84.4, 0, 1], [85, -6, 0.8], [87.4, 26, 1.6], [90, 0, 2]], 5, 0.34),
  open: track([[-6, 0.6], [15.8, 0.6, 1], [16.6, 1.24, 0.8], [20, 1.0, 2], [83, 1.12, 3]], 9, 0.5, (t) => 0.07 * osc(t, 3.3) * pulse(t, 19, 84, 2)),
  eye: track([[-6, 0.5], [11.4, 1.15, 0.7], [13, 0.9, 1], [16.4, 1.3, 0.7], [20, 1.02, 2]], 9, 0.45),
  brow: track([[-6, 0], [11.6, 1.0, 0.8], [14.6, 0.2, 2], [16.6, 1.5, 0.8], [20, 1.0, 2], [85, -0.4, 1], [88, 0.9, 2]], 8, 0.5),
  lx: track([[-6, 0], [12.6, -0.12, 1], [16.6, 0, 1], [36, -0.1, 2], [78, -0.95, 1.4], [84, 0, 1], [88.4, -0.95, 1.4]], 9, 0.8),
  ly: track([[-6, 0], [11, 0, 1], [12.8, 1.0, 1.1], [16.4, 0.75, 1], [22, 0.95, 2], [78, -0.5, 1.4], [84, 0.2, 1], [88.4, -0.55, 1.4]], 9, 0.8),
  pouch: track([[-6, 0.1], [15.4, -0.2, 2], [17, 0.9, 1.2], [22, 0.2, 3], [84, 0.7, 4], [86, -0.5, 1.4], [91, 0, 3]], 2.8, 0.22),
};
const bare = (t: number): BoyPose => ({ rot: TR.rot(t), sq: TR.sq(t), bend: TR.bend(t), turn: TR.turn(t), head: { r: TR.hr(t), x: TR.hx(t), y: TR.hy(t), sq: TR.hs(t) }, aL: [TR.aL0(t), TR.aL1(t)], aR: [TR.aR0(t), TR.aR1(t)], lL: [TR.lL0(t), TR.lL1(t)], lR: [TR.lR0(t), TR.lR1(t)], fL: TR.fL(t), fR: TR.fR(t),
  face: t < 11 ? "bored" : t < 15.6 ? "glance" : t < 84 ? "scream" : t < 86.6 ? "ouch" : "worry", look: [TR.lx(t), TR.ly(t)], open: clamp(TR.open(t), 0.2, 1.4), eye: clamp(TR.eye(t), 0.2, 1.4), brow: TR.brow(t), blink: t >= 84 && t < 86.2 ? 0.86 : 0, hat: Math.max(-4, TR.hat(t)), tail: [], bow: [0, 0], sash: [], sash2: [], pouch: TR.pouch(t) });

/** cloth: a chain hung on a moving, turning root. Units: figure units; y down. rest = direction of the cloth in the root's own frame */
const UM = 1.5 / 540;   // metres in one unit of Tamu
type Root = { p: P2; a: number };
const chain = (root: (t: number) => Root, rest: P2[], o: { stiff: number; drag: number; g: number; wind: (t: number, i: number) => P2 }) => { const n = rest.length, L = rest.map((p, i) => (i ? Math.hypot(p[0] - rest[i - 1][0], p[1] - rest[i - 1][1]) : 0)), out = Array.from({ length: n }, () => [new Float32Array(N), new Float32Array(N)]), h = 1 / SUB; let r = root(T0), P = rest.map((p) => add(r.p, rot([p[0] - rest[0][0], p[1] - rest[0][1]], r.a))), V: P2[] = rest.map(() => [0, 0]);
  for (let s = 0; s < N; s++) { const t = T0 + s * h; let q = root(t); const dx = q.p[0] - r.p[0], dy = q.p[1] - r.p[1]; if (Math.hypot(dx, dy) > 90) P = P.map((p) => [p[0] + dx, p[1] + dy]);   // a new shot: move the whole cloth along, keep its motion
    r = q; const old = P.map((p) => [...p] as P2); P[0] = [...r.p]; for (let i = 1; i < n; i++) { const w = o.wind(t, i), d = 1 - Math.exp(-o.drag * h); V[i] = [V[i][0] + (w[0] - V[i][0]) * d, V[i][1] + (w[1] - V[i][1]) * d + o.g * h]; P[i] = [P[i][0] + V[i][0] * h, P[i][1] + V[i][1] * h];
      const e = rot([rest[i][0] - rest[i - 1][0], rest[i][1] - rest[i - 1][1]], r.a), k = 1 - Math.exp((-o.stiff * h) / (1 + 0.6 * (i - 1))); P[i] = [lerp(P[i][0], P[i - 1][0] + e[0], k), lerp(P[i][1], P[i - 1][1] + e[1], k)]; }
    for (let it = 0; it < 3; it++) for (let i = 1; i < n; i++) { const vx = P[i][0] - P[i - 1][0], vy = P[i][1] - P[i - 1][1], l = Math.hypot(vx, vy) || 1; P[i] = [P[i - 1][0] + (vx / l) * L[i], P[i - 1][1] + (vy / l) * L[i]]; }
    for (let i = 1; i < n; i++) V[i] = [clamp((P[i][0] - old[i][0]) / h, -60, 60), clamp((P[i][1] - old[i][1]) / h, -60, 60)]; if (s === 0) V = V.map(() => [0, 0]);
    for (let i = 0; i < n; i++) { const b = rot([P[i][0] - r.p[0], P[i][1] - r.p[1]], -r.a); out[i][0][s] = b[0] + rest[0][0]; out[i][1][s] = b[1] + rest[0][1]; } }
  return (t: number): P2[] => out.map(([x, y]) => [sample(x, t), sample(y, t)]); };
const hipU = (t: number): P2 => { const h = boyHip(t); return [h[0] / UM, -h[1] / UM]; };
const bodyRoot = (loc: (q: BoyPose) => P2) => (t: number): Root => { const q = bare(t); return { p: add(hipU(t), rot(loc(q), q.rot)), a: q.rot }; };
const headRoot = (loc: P2) => (t: number): Root => { const q = bare(t), J = joints(q); return { p: add(hipU(t), rot(add(J.head, rot([loc[0], loc[1] - (q.hat ?? 0)], q.head.r)), q.rot)), a: q.rot + q.head.r }; };
/** air rushing up past him while he falls, with slow gusts; none once he sits on the doors */
const up = (k: number, s: number) => (t: number, i: number): P2 => { const f = t < 84 ? 1 : clamp((86 - t) / 2); return [k * (0.36 * n1(t * 0.13 + i * 0.35, s) + 0.62) * f, -k * (0.62 + 0.3 * n1(t * 0.19 - i * 0.5, s + 4)) * f]; };
const tailR: P2[] = [[80, -31], [108, -52], [138, -76], [170, -94], [204, -104], [240, -106]];
const cTail = chain(headRoot(tailR[0]), tailR, { stiff: 0.05, drag: 0.32, g: 0.9, wind: up(15, 2) });
const knot = (q: BoyPose) => joints(q).knot; const sR: P2[] = [[0, 0], [-26, -20], [-50, -46], [-66, -76]], sR2: P2[] = [[0, 0], [-28, 0], [-56, -6], [-82, -22]];
const cSash = chain(bodyRoot(knot), sR, { stiff: 0.08, drag: 0.34, g: 1.0, wind: (t, i) => { const w = up(13, 5)(t, i); return [-w[0], w[1]]; } }), cSash2 = chain(bodyRoot(knot), sR2, { stiff: 0.08, drag: 0.3, g: 1.2, wind: (t, i) => { const w = up(10, 8)(t, i); return [-w[0], w[1]]; } });
const bowL = track([[-6, 0], [15.4, 0.24, 2], [17, -0.5, 1.2], [21, 0, 3], [85, 0.45, 1], [87.6, -0.4, 1.8], [91, 0, 3]], 3.4, 0.2, (t) => 0.05 * osc(t, 13)), bowR = track([[-6, 0], [15.6, -0.24, 2], [17.4, 0.5, 1.2], [21.6, 0, 3], [85.2, -0.45, 1], [88, 0.4, 1.8], [91, 0, 3]], 3.1, 0.2, (t) => 0.05 * osc(t, 15, 0.3));
export const boyPose = (t: number): BoyPose => { const q = bare(t), kn = knot(q), T = cTail(t), S = cSash(t).slice(1).map((p) => add(p, kn)), S2 = cSash2(t).slice(1).map((p) => add(p, kn)); return { ...q, tail: T.slice(1).map((p) => [p[0], p[1] - (q.hat ?? 0)] as P2), bow: [bowL(t), bowR(t)], sash: S, sash2: S2 }; };

// =============== TIGER ===============
const TG = {
  r: track([[-6, 0.02], [14, 0.06, 3], [17, -0.08, 1.4], [22, 0.09, 3], [24.6, -0.13, 1.4], [30, 0.03, 2], [40, 0.05, 4], [50, -0.05, 5], [64, 0.02, 2], [68, -0.18, 2], [74, 0.1, 4]], 4.2, 0.5, (t) => 0.012 * osc(t, 20)),
  y: track([[-6, 0], [14, 10, 3], [17, 16, 1.4], [20, 6, 3], [22.6, 40, 2.4], [25, -64, 1.8], [29, -22, 2], [33, 0, 4], [44, 30, 3], [47, -40, 2], [54, 0, 4], [65, 0, 1], [68, 26, 2], [82, 420, 12]], 5, 0.5, (t) => 3 * osc(t, 24)),
  x: track([[-6, 0], [22, -12, 3], [25, 14, 2], [30, 4, 3], [68, -14, 2], [74, 0, 4]], 4, 0.6),
  jaw: track([[-6, 0.82], [14.5, 0.62, 3], [16.8, 0.98, 1.2], [21, 0.7, 3], [23, 0.55, 2], [25, 1.16, 1.4], [28.4, 1.1, 1], [29.4, 0.12, 0.9], [32, 0.7, 2], [44, 0.6, 2], [47, 1.1, 1.6], [50.6, 0.15, 1], [54, 0.8, 2], [67, 0.8, 1], [69, 0.35, 2], [80, 0.25, 3]], 8, 0.5),
  ear: track([[-6, 0], [16.8, 1, 1], [21, 0.1, 3], [24, 0.8, 2], [32, 0, 3], [67, 1.1, 2]], 5, 0.4),
  lx: track([[-6, 0.62], [68, -0.3, 1.4], [74, 0.5, 2]], 9, 0.8), ly: track([[-6, -0.75], [25, -0.6, 2], [30, -0.85, 2]], 9, 0.8),
  lid: track([[-6, 0.16], [14, 0.3, 2], [16.6, 0, 1], [22, 0.34, 3], [25, 0.05, 1], [29.2, 0.6, 0.8], [31, 0.1, 1.4], [67, 0, 1.2]], 9, 0.8),
  sq: track([[-6, 1], [16.8, 0.94, 1.2], [20, 1, 2], [22.8, 0.88, 2], [25, 1.12, 1.6], [29.4, 0.94, 1], [32, 1, 2], [68, 0.92, 2], [72, 1, 3]], 7, 0.45),
  tongue: track([[-6, 0.3], [25, 0.8, 1.6], [29.4, 0, 1], [33, 0.4, 3]], 4, 0.3), snarl: track([[-6, 0.5], [22, 0.9, 2], [29.6, 1, 1], [34, 0.5, 3]], 6, 0.7),
  pL: track([[-6, 0], [17.4, 0.4, 1.2], [21, 0, 2], [23.2, 1, 2], [26, -0.1, 2], [70, 1, 3]], 6, 0.5), pR: track([[-6, 0], [17.8, 0.4, 1.2], [21, 0, 2], [23.8, 1, 2], [26.6, -0.1, 2], [71, 1, 3]], 6, 0.5),
  claw: track([[-6, 0.8], [17, 1.3, 1], [22, 0.9, 3], [24, 1.5, 1.6], [30, 1, 3], [70, 1.6, 2]], 7, 0.6),
  away: track([[-6, 0], [70, 0, 1], [80, 1, 7]], 5, 0.8) };
export const tigerPose = (t: number): TigerPose => ({ r: TG.r(t), x: TG.x(t), y: TG.y(t), jaw: Math.max(0.02, TG.jaw(t)), ear: TG.ear(t), look: [TG.lx(t), TG.ly(t)], lid: clamp(TG.lid(t)), sq: TG.sq(t), tongue: clamp(TG.tongue(t), 0, 1), snarl: clamp(TG.snarl(t), 0, 1.2), neck: 0 });
export const pawPose = (t: number, side: -1 | 1): PawPose => { const p = side < 0 ? TG.pL(t) : TG.pR(t), a = TG.away(t); return { x: 0, y: -4 * p + a * 260, r: (side < 0 ? -1 : 1) * (0.05 * p) + 0.02 * osc(t, 26, side * 0.2), press: clamp(p, -0.3, 1.2), claw: clamp(TG.claw(t), 0.2, 1.7) }; };

// =============== CROW ===============
/** the lever: 0 = pulled right down; it rings after the pull on frame 0, and springs back when the wing lets go */
export const lever = track([[-30, 0.0], [-3, -0.16, 1], [-0.4, 0.1, 1.6], [2, 0, 2], [68.5, 0, 1], [70.5, -0.95, 1.8], [74, -0.8, 3]], 6, 0.17);
const CR = {
  lean: track([[-6, 0.02], [-1, 0.09, 2], [4, 0.03, 4], [17.4, -0.13, 1.4], [26, 0.09, 6], [36, 0.05, 4], [67, 0.08, 3], [74, -0.14, 4], [77.4, 0.17, 2], [81, 0.1, 3], [84.8, 0.02, 1], [88, 0.11, 3]], 4.4, 0.45),
  sq: track([[-6, 1], [0, 0.95, 1], [4, 1, 3], [16.6, 0.93, 0.8], [18.4, 1.07, 1.4], [23, 1, 3], [74, 0.93, 3], [77, 1.07, 1.6], [81, 1, 3], [84.6, 0.9, 1], [87, 1.04, 1.6], [90, 1, 2]], 7, 0.4),
  hx: track([[-6, 0], [17.4, -12, 1.4], [27, 9, 6], [70, 6, 2], [74, -8, 3], [77.6, 12, 2]], 4.6, 0.5), hy: track([[-6, 0], [0.6, 6, 1], [5, 0, 3], [17, -9, 1.2], [27, 8, 6], [74, -5, 3], [77.6, 5, 2], [85, 9, 1], [88, 3, 2]], 4.6, 0.45),
  hr: track([[-6, 0.06], [17.6, -0.17, 1.4], [27, 0.17, 6], [66, 0.17, 1], [74, -0.08, 3], [78, 0.11, 2]], 4.2, 0.45),
  lid: track([[-6, 0.44], [5, 1.0, 2.4], [7.6, 1.0, 1], [10, 0.46, 2.6], [16.8, 0.12, 0.8], [21, 0.5, 3], [48, 0.5, 1], [50, 1, 1.6], [53, 0.48, 2], [73, 0.62, 3], [77.4, 0.34, 1.4], [84.8, 0.9, 0.8], [87, 0.42, 1.6]], 9, 0.85),
  lidR: track([[-6, 0.44], [5, 1.0, 2.4], [7.6, 1.0, 1], [10, 0.46, 2.6], [16.8, 0.96, 0.8], [23, 0.9, 2], [28, 0.52, 3], [48, 0.5, 1], [50, 1, 1.6], [53, 0.48, 2], [73, 0.62, 3], [77.4, 0.4, 1.4], [84.8, 0.95, 0.8], [87, 0.46, 1.6]], 9, 0.85),
  lx: track([[-6, 0.62], [70, 0.62, 1]], 8, 0.8), ly: track([[-6, 0.46], [20, 0.62, 2]], 8, 0.8), beak: track([[-6, 0], [16.8, 0.22, 1], [22, 0, 3], [77, 0.0, 1]], 7, 0.6),
  ruff: track([[-6, 0], [16.9, 1.1, 1], [27, 0.12, 6], [40, 0, 4], [78, 0.4, 1.6], [83, 0, 3], [84.9, 0.9, 1], [91, 0.1, 4]], 6, 0.34),
  tail: track([[-6, 0], [0.6, 0.16, 1], [6, 0, 4], [17.4, -0.26, 1.4], [25, 0.04, 5], [74, 0.12, 3], [78, -0.24, 2], [84, 0, 4], [85.4, -0.2, 1], [90, 0, 3]], 3.2, 0.25, (t) => 0.02 * osc(t, 31)),
  wing: track([[-6, 0], [17.4, -0.13, 1.4], [25, 0, 5], [74, 0.08, 3], [78, -0.12, 2], [83, 0, 3]], 4, 0.35),
  grip: track([[-6, 1], [68, 1, 1], [71, 0.12, 2], [76, 0.2, 2], [78, 0, 1]], 6, 0.6),
  /** 0 = on the knob, 1 = drawn back to the chest, 2 = pointing straight at him */
  hand: track([[-6, 0], [68.4, 0, 1], [74, 1, 4.6], [77.6, 2.0, 2.2]], 5.4, 0.42), brow: track([[-6, 0], [17, 0.9, 1], [24, 0, 4], [77.6, -0.4, 2], [85, 0.7, 1], [89, 0, 3]], 7, 0.6) };
/** base, knob and target (Tamu) are given in crow units by the stage */
export const crowPose = (t: number, base: P2, knobRest: P2, aim: P2): CrowPose => { const L = lever(t), d: P2 = [knobRest[0] - base[0], knobRest[1] - base[1]], kn = add(base, rot(d, L * 0.5)), h = CR.hand(t), lean = CR.lean(t), back: P2 = [92, -196], sh: P2 = [36, -200], a = Math.atan2(aim[1] - sh[1], aim[0] - sh[0]), pt: P2 = [sh[0] + Math.cos(a) * 158, sh[1] + Math.sin(a) * 158], on: P2 = [kn[0] + 17, kn[1] - 15], hand: P2 = h <= 1 ? [lerp(on[0], back[0], h), lerp(on[1], back[1], h) - 26 * Math.sin(Math.PI * clamp(h))] : [lerp(back[0], pt[0], h - 1), lerp(back[1], pt[1], h - 1)];
  return { lean, sq: CR.sq(t), head: { x: CR.hx(t), y: CR.hy(t), r: CR.hr(t) }, lid: clamp(CR.lid(t)), lidR: clamp(CR.lidR(t)), look: [CR.lx(t), CR.ly(t)], beak: clamp(CR.beak(t), 0, 1), ruff: clamp(CR.ruff(t), -0.2, 1.4), tail: CR.tail(t), wing: CR.wing(t), hand, grip: clamp(CR.grip(t)), knob: { base, at: kn, r: 20 }, brow: CR.brow(t), arm: [86, 88] }; };
/** how fast the picture moves at t (units per frame): decides the number of blur samples */
export const boySpeed = (t: number) => { const f = (u: number) => { const q = bare(u), J = joints(q), h = hipU(u); return [J.hL, J.hR, J.fL, J.fR, J.head].map((p) => add(h, rot(p, q.rot))); }, a = f(t), b = f(t + 0.5); return Math.max(...a.map((p, i) => 2 * Math.hypot(p[0] - b[i][0], p[1] - b[i][1]))); };
