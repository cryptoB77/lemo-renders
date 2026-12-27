// Crow court · ACTING of the boy, the crow and the tiger: every pose is a pure function of the frame. Strike, then stay still (no idle wobble).
// Frames 0 to 91 are acted in full (the moving test). Later shots have their one key pose; their in-betweens belong to gate C7, Part 3.
import { TAMU2 } from "./cast/cast_dt";
import type { Face } from "./cast/kitc/skeleton";
import type { BoyPose, Drag } from "./rig/boy";
import type { CrowPose } from "./rig/crow";
import type { TigerPose } from "./rig/tiger";
import { leverPull, SLEEVE_SLIPS } from "./lever";

/** 1 = bored, glance, scream (approved). 2 = he starts on the glance and screams on frame SCREAM_2 (owner's answer 3A, 27 Dec) */
export type Version = 1 | 2;
export const SCREAM: Record<Version, number> = { 1: 16, 2: 8 };
/** the acting clock of shot 1a: version 2 enters at the glance and reaches the scream 8 frames sooner; from frame 35 both are the same */
export const actFrame = (F: number, v: Version) => (v === 1 || F >= 35 ? F : F < 8 ? 11 + (F * 5) / 8 : 16 + ((F - 8) * 19) / 27);
const k01 = (F: number, a: number, b: number) => Math.max(0, Math.min(1, (F - a) / (b - a))), sm = (t: number) => t * t * (3 - 2 * t);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
type N = number | N[] | undefined; const blend = <T,>(a: T, b: T, t: number): T => { if (typeof a === "number" && typeof b === "number") return mix(a, b, t) as T; if (Array.isArray(a) && Array.isArray(b)) return a.map((v, i) => blend(v as N, b[i] as N, t)) as T; if (a && b && typeof a === "object") { const o: Record<string, unknown> = {}; for (const k of new Set([...Object.keys(a as object), ...Object.keys(b as object)])) o[k] = blend((a as Record<string, unknown>)[k], (b as Record<string, unknown>)[k], t); return o as T; } return (t < 0.5 ? a : b) as T; };
const pose = (a: BoyPose, b: BoyPose, t: number, face?: Face): BoyPose => ({ ...blend({ ...a, face: 0 }, { ...b, face: 0 }, t), face: face ?? (t < 0.5 ? a.face : b.face) } as unknown as BoyPose);

const flat = { mouth: "line" as const, mouthScale: 1.7 };
export const FACE = {
  bored: { ...TAMU2.bored },
  /** white resting eyes, pupils down at the tiger, mouth still flat */
  glance: { ...TAMU2.rest, ...flat, mouthTilt: 0.05, eyeScale: 1.62, sep: 0.34, pupil: 0.8, glance: [-0.012, 0.062] as [number, number], brows: { ang: 0.02, height: 0.075 } },
  scream: { ...TAMU2.shock }, rest: { ...TAMU2.rest },
  worried: { ...TAMU2.rest, mouth: "wavy" as const, mouthScale: 1, brows: { ang: 0.22, height: 0.07 } },
};
const drag = (a: number, b = a, wave = 0): Drag => ({ root: a, tip: b, wave });
/** falling seat first: body tilted, legs and arms left behind above him */
const FALL_LOOSE: BoyPose = { hips: [0.34, 1.02, 0], turn: 0.14, lean: [-0.34, -0.06], bend: [0.05, 0], coat: 0.85, head: { tilt: 0.1, flare: 0.8, hatY: 0.03 },
  footR: { p: [-0.46, 1.36, 0.45], heading: 1.1, toe: -0.8 }, footL: { p: [1.32, 1.56, 0.3], heading: 1.4, toe: 0.6 }, kneePoleR: [-0.3, -0.5, 1], kneePoleL: [0.5, -0.8, 0.8],
  handR: [-1.12, 2.5, 0.1], handL: [0.98, 1.62, 0.2], elbowPoleR: [-1, -0.5, 0.2], elbowPoleL: [1, -0.5, 0.2], face: FACE.bored, tail: drag(2.2, 2.75, 0.12), cloth: { hand: "R", ...drag(-2.9, -3.0, 0.15) } };
const FALL_FLUNG: BoyPose = { ...FALL_LOOSE, hips: [0.3, 1.0, 0], lean: [-0.24, -0.02], bend: [-0.04, 0], coat: 1, head: { tilt: 0.04, flare: 1, dy: 0.06, hatY: 0.05 },
  footR: { p: [-0.62, 0.42, 0.4], heading: -1.2, toe: 0.3 }, footL: { p: [1.4, 0.98, 0.25], heading: 1.3, toe: -1.15 }, kneePoleR: [-0.8, 0.6, 0.5], kneePoleL: [0.4, 0.9, 0.5],
  handR: [-1.0, 2.75, 0.05], handL: [1.12, 2.0, 0.1], face: FACE.scream, tail: drag(2.5, 2.95, 0.16), cloth: { hand: "R", ...drag(-2.6, -3.0, 0.2) } };
const STAND: BoyPose = { hips: [0, 1.21, 0], turn: 0.12, lean: [0, 0], bend: [0.02, 0], coat: 0, head: { tilt: 0, flare: 0, dy: 0, hatY: 0 }, footR: { p: [-0.2, 0, 0.04], heading: -0.5, toe: 0 }, footL: { p: [0.22, 0, 0.06], heading: 0.6, toe: 0 }, kneePoleR: [-0.3, 0, 1], kneePoleL: [0.3, 0, 1],
  handR: [-0.52, 1.12, 0.22], handL: [0.5, 1.1, 0.22], elbowPoleR: [-1, 0.1, 0], elbowPoleL: [1, 0.1, 0], face: FACE.rest, tail: drag(0.75, 0.15), cloth: { hand: "R", ...drag(-0.1, 0) } };
const LAND: BoyPose = { ...STAND, hips: [0, 0.78, 0], bend: [0.06, 0.05], coat: 0.4, head: { tilt: 0, flare: 0.2, dy: -0.1, hatY: -0.02 }, footR: { p: [-0.42, 0, 0.1], heading: -0.9, toe: 0 }, footL: { p: [0.44, 0, 0.12], heading: 0.9, toe: 0 }, kneePoleR: [-1, 0, 0.7], kneePoleL: [1, 0, 0.7], handR: [-0.95, 1.2, 0.2], handL: [0.95, 1.2, 0.2], face: FACE.scream, tail: drag(2.3, 2.9), cloth: { hand: "R", ...drag(-2.0, -2.8) } };
const STIFF: BoyPose = { ...STAND, hips: [0, 1.24, 0], coat: 0.9, head: { tilt: 0, flare: 1, dy: 0.05, hatY: 0.05 }, footR: { p: [-0.16, -0.02, 0.05], heading: -0.6, toe: 0.7 }, footL: { p: [0.2, 0.04, 0.08], heading: 0.6, toe: 0.7 }, handR: [-0.7, 2.7, 0.1], handL: [0.7, 2.66, 0.1], face: FACE.scream, tail: drag(2.7, 3.0, 0.15), cloth: { hand: "R", ...drag(-2.8, -3.05, 0.15) } };

const TUCK: BoyPose = { ...STIFF, hips: [0, 1.12, 0], footR: { p: [-0.27, 0.62, 0.3], heading: -1.0, toe: -0.25 }, footL: { p: [0.27, 0.72, 0.3], heading: 1.0, toe: -0.25 }, kneePoleR: [-1, 0.5, 0.6], kneePoleL: [1, 0.5, 0.6] };

/** Tamu in his own space (D, feet point = people(F)) */
export const boyPose = (F: number, v: Version = 1): BoyPose => {
  const a = actFrame(F, v);
  if (a < 11) return FALL_LOOSE;
  if (a < 16) return { ...FALL_LOOSE, head: { ...FALL_LOOSE.head, tilt: 0.16, dy: -0.05, faceY: 0.03 }, face: FACE.glance };   // only the head and the eyes move
  if (F < 66) { const o = a < 18 ? 1.12 - 0.06 * (a - 16) : 1; return { ...pose(FALL_LOOSE, FALL_FLUNG, o, FACE.scream), tail: { ...FALL_FLUNG.tail, tip: mix(2.55, 2.98, k01(a, 17, 22)) } }; }   // one frame, a little too far, back; the tail comes last
  if (F < 80) return pose(FALL_FLUNG, TUCK, sm(k01(F, 64, 71)), FACE.scream);   // he pulls his feet up over the closing doors
  if (F < 86) return pose(TUCK, STIFF, sm(k01(F, 80, 85)), FACE.scream);
  if (F < 88) return LAND;
  if (F < 92) return { ...pose(LAND, STAND, sm(k01(F, 87, 91)), FACE.worried), tail: drag(mix(2.3, 0.9, k01(F, 87, 92)), mix(2.9, 1.7, k01(F, 88, 95))) };
  if (F >= 1663) return STAND;
  if (F < 104) return { ...STAND, face: FACE.worried, tail: drag(mix(0.9, 0.75, k01(F, 92, 96)), mix(1.7, 0.15, sm(k01(F, 93, 101)))) };
  if (F < 150) return { ...STAND, face: { ...FACE.rest, glance: [0.05, 0.02] }, turn: 0.5, handL: [1.02, 1.75, 0.5], cloth: { hand: "L", ...drag(0.1, 0) } };
  if (F >= 992 && F < 1155) return { ...STAND, face: FACE.worried };
  return STAND;
};

/** the point (world) the near wing's tip lies on: the lever knob */
export type Reach = "lever" | null;
export const crowPose = (F: number, id: string): CrowPose & { reachFor: Reach; mirror?: 0 | 1 | 2; reachT?: number } => {
  const p = (o: CrowPose & { reachFor?: Reach; mirror?: 0 | 1 | 2; reachT?: number } = {}) => ({ reachFor: null, look: [0.4, 0.4], mad: 0.4, ...o } as CrowPose & { reachFor: Reach; mirror?: 0 | 1 | 2; reachT?: number }), flapAt = (n: number) => Math.cos((F * Math.PI * 2) / n);
  // it saves him: leans back on the lever, both wings on the knob from 14, eyes on the boy; two heaves, stuck, then the lever gives; at 86 one wing goes up as if sworn in
  if (F < 84) { const t = F < 14 ? 0 : leverPull(F), stuck = F >= 62 && F < SLEEVE_SLIPS, shake = stuck ? 0.02 * Math.sin(F * 2.4) : 0; return p({ reachFor: "lever", gripZ: 45, both: F >= 14 && F < 80, head: 0.06 + (F < 14 ? 0 : -0.1 - 0.12 * t), body: F < 14 ? 0 : -0.1 * sm(k01(F, 14, 18)) - 0.34 * Math.max(t, 0.9 * sm(k01(F, 38, 44))) + shake, look: F < 14 ? [0.5, 0.6] : [0.7, 0], mad: F < 14 ? 0.4 : 1, beak: F < 38 ? 0 : 0.35 + (stuck ? 0.3 : 0), legs: F < 14 ? undefined : [-0.12 - 0.2 * t, -0.3 - 0.2 * t] }); }
  if (F < 110) { const u = sm(k01(F, 84, 88)); return p({ oath: [mix(700, 800, u), mix(800, 60, u)], head: -0.05, body: mix(-0.44, -0.3, u), look: [0.5, -0.2], mad: 0.2 }); }
  if (F >= 269 && F < 353) return F < 318 ? p({ flap: flapAt(12), legs: [0.5, 0.35], body: -0.3, beak: 0.7, look: [0.2, 0] }) : p({ look: [0.3, 0], mirror: 1 });
  if (F >= 353 && F < 463) return F < 394 ? p({ turnHead: true, look: [0.3, -0.2], head: -0.1 }) : F < 402 ? p({ look: [0.2, 0.2] }) : p({ turnHead: true, body: -0.8, tail: 0.35, head: 0.55, look: [0.5, 0.3] });   // it leans over to the empty chair
  if (F >= 742 && F < 756) return p({ flap: flapAt(7), legs: [0.6, 0.5], body: -0.2 });
  if (F < 832 && F >= 756) { const s = Math.sin((F * Math.PI * 2) / 12); return p({ legs: [0.42 * s, -0.42 * s], body: 0.05, head: 0.05 * Math.round(s), look: [0.7, 0] }); }
  if (F >= 832 && F < 904) return p({ turnHead: true, look: [0.6, -0.5], mad: 0.8 });
  if (F >= 904 && F < 934) return p({ flap: flapAt(9), legs: [0.4, 0.3], body: -0.15 });
  if (F >= 934 && F < 1178) return p({ squat: 1, legs: null, look: [0.4, 0.5], mad: 0.2, mirror: F >= 1155 ? 2 : 0, beak: F >= 1163 && F < 1178 ? k01(F, 1163, 1172) : 0 });
  if (F >= 1178 && F < 1231) return p({ flap: flapAt(8), legs: [-0.7, -0.9], body: 0.15, beak: 1, mad: 1 });
  if (F >= 1419 && F < 1450) return p({ beak: (F + (id === "crow2" ? 5 : 0)) % 11 < 6 ? 0.9 : 0.1, body: 0.12, mad: 0.9 });
  if (F >= 1806 && F < 1822) return p({ flap: flapAt(7), legs: [0.3, 0.2], body: -0.12 });
  if (F >= 1822 && F < 1853) return p({ head: 0.3, look: [0.3, 0.8] });
  if (F >= 1853) return p({ reachFor: "lever", gripZ: 45, reachT: F < 1857 ? 0.6 : 1, head: 0.06, look: [0.5, 0.6] });   // by 1908 the same picture as frame 0
  return p({});
};

export const tigerPose = (F: number): TigerPose & { duck: number; paws: number } => {
  if (F >= 1890) return { jaw: sm(k01(F, 1897, 1907)), look: [0.7, -0.8], duck: 0, paws: 1 - sm(k01(F, 1897, 1907)) };
  return { jaw: F < 60 ? 1 : mix(1, 0.4, sm(k01(F, 62, 74))), look: [0.7, -0.8], ears: 0.35 * k01(F, 62, 70), duck: 0, paws: sm(k01(F, 60, 72)) };
};
