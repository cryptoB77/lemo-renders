// Double Take · Tamu as data: OLD (exactly the Short's data), A (rich) and B (richer), on the SAME card construction.
import type { Style3 } from "./kitc/build";
import type { Face } from "./kitc/skeleton";
export const OLD: { style: Style3; face: Face } = {
  style: { stripeA: "#0E857F", stripeB: "#F5ECE8", bandana: "#D9962B", dots: "#D9962B", skin: "#FFFBF5", skinShade: [0.86, 0.8, 0.93], size: 0.92, width: 0.92,
    clothes: [{ t: "plain", color: "#0E857F" }, { t: "band", s0: 0, s1: 0.3, color: "#8A5A2B" }, { t: "band", s0: 0.3, s1: 0.37, color: "#D9962B" }] },
  face: { eyes: "O", mouth: "smile", eyesY: 0.02, brows: { ang: 0.05, height: 0.02 } },
};
const GOLD = "#E9A62F", GOLD_D = "#A9641C", GOLD_L = "#FFC759";
const COMMON = { stripeA: "#0E857F", stripeB: "#F5ECE8", bandana: GOLD, dots: GOLD, skin: "#E0A06B", skinShade: [0.8, 0.66, 0.74] as [number, number, number], hand: "#743D28", size: 0.92, width: 0.92, seed: 4 };
export const A: Style3 = { ...COMMON,
  hat: { t: "headwrap", color: GOLD, dark: GOLD_D, light: GOLD_L, ends: 0.85, vol: 0.1, theta: 1.06 },
  clothes: [{ t: "plain", color: "#0E8C85" }, { t: "folds", color: "#0A6964", list: [[-0.75, 0.52, -0.35, 0.72, 0.022], [0.8, 0.5, 0.45, 0.66, 0.02]] },
    { t: "vneck", s0: 0.79, a: 0.72, inner: "#FBE9C8", trim: GOLD, w: 0.055 },
    { t: "band", s0: 0, s1: 0.3, color: "#8F5A2C" }, { t: "patch", ang: 0.62, s: 0.17, w: 0.15, h: 0.12, rot: 0.12, color: "#C98242", stitch: "#FBE9C8" }, { t: "band", s0: 0.3, s1: 0.42, color: GOLD }, { t: "wave", s: 0.51, amp: 0.018, n: 11, w: 0.026, color: "#A6EBDD" }],
  sashKnot: { color: GOLD, dark: GOLD_D, ang: -0.95, s: 0.36, size: 1 }, jugR: { scale: 0.92 } };
export const B: Style3 = { ...COMMON,
  hat: { t: "headwrap", color: GOLD, dark: GOLD_D, light: GOLD_L, ends: 1.12, vol: 0.14, theta: 1.06, tail: 1, rich: true },
  clothes: [{ t: "plain", color: "#0E8C85" }, { t: "folds", color: "#0A6964", list: [[-0.95, 0.6, -0.6, 0.78, 0.022], [0.95, 0.66, 0.6, 0.8, 0.02]] },
    { t: "vneck", s0: 0.78, a: 0.72, inner: "#FBE9C8", trim: GOLD, w: 0.055 }, { t: "band", s0: 0.42, s1: 0.56, color: "#0A6964" }, { t: "gems", s: 0.49, n: 13, r: 0.04, color: GOLD_L },
    { t: "strap", a0: -1.0, s0: 1.1, a1: 0.72, s1: 0.36, w: 0.085, color: "#9A5B2E", stitch: "#FBE9C8" },
    { t: "band", s0: 0, s1: 0.28, color: "#8F5A2C" }, { t: "band", s0: 0.28, s1: 0.42, color: GOLD }, { t: "folds", color: GOLD_D, list: [[0.1, 0.36, 0.95, 0.33, 0.012], [-1.4, 0.34, -0.7, 0.37, 0.012]] }, { t: "pouch", ang: 0.62, s: 0.27, w: 0.25, h: 0.24, color: "#B4692F", flap: "#9A5B2E", button: GOLD_L }],
  sashKnot: { color: GOLD, dark: GOLD_D, ang: -0.95, s: 0.35, size: 1.2 }, bangles: GOLD_L, jugR: { rich: true, scale: 1.05 } };
/** faces: same drawing language as the kit (half-moons at rest, O O when shocked); k = how much bigger */
const base = (k: number) => ({ eyeScale: k, browScale: 1 + (k - 1) * 0.9, browThick: 1.45, sep: 0.285 + 0.12 * (k - 1), eyeWhite: "#FFF9EF", teethColor: "#FFF9EF" });
export const FACES = (k: number): Record<"rest" | "bored" | "shock", Face> => ({
  rest: { ...base(k), eyes: "moon", lid: 0.92, mouth: "smile", mouthScale: 1.25, mouthY: 0.045, eyesY: 0.012, brows: { ang: 0.14, height: 0.045 } },
  bored: { ...base(k), eyes: "moon", lid: 0.36, glance: [0.03, 0], mouth: "line", mouthScale: 1.7, mouthTilt: 0.14, mouthY: 0.035, eyesY: 0.02, brows: { ang: -0.1, height: -0.005 } },
  shock: { ...base(k), eyes: "O", eyeScale: 1.42 + 0.25 * k, browScale: 1.25, browThick: 1.8, sep: 0.35, pupil: 0.4, mouth: "gasp", mouthOpen: 1.02, mouthScale: 1.12, mouthY: 0.085, eyesY: -0.008, brows: { ang: 0.16, height: 0.115 } },
});
/** step 1c: four resting-eye options on B; brows relaxed, warm smile, everything else as approved */
const calm = { ...base(1.42), mouth: "smile" as const, mouthScale: 1.35, mouthY: 0.05, eyesY: 0.015 };
export const EYES: Face[] = [
  { ...calm, eyes: "O", eyeScale: 1.25, sep: 0.3, pupil: 1.05, brows: { ang: 0.12, height: 0.075 } },
  { ...calm, eyes: "moon", lid: 0.92, eyeScale: 0.85, sep: 0.3, brows: { ang: 0.14, height: 0.045 } },
  { ...calm, eyes: "bead", eyeScale: 1.05, sep: 0.28, brows: { ang: 0.12, height: 0.03 } },
  { ...calm, eyes: "O", eyeScale: 1.25, sep: 0.3, pupil: 1.05, upperLid: 0.24, lidColor: "#C98856", brows: { ang: 0.12, height: 0.08 } },
];
