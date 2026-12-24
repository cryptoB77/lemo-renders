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

// ================= step 1d: the approved cast (strength B). Each member = style + a face maker =================
export interface Member { id: "tamu" | "haru" | "bek"; name: string; old: { style: Style3; face: Face }; style: Style3; flush: string; rest: Face; bored: Face; shock: Face; mouthBase: Partial<Face> }
const W_ = { eyeWhite: "#FFF9EF", teethColor: "#FFF9EF" };
const OLD_BASE = { stripeA: "#0E857F", stripeB: "#F5ECE8", bandana: "#D9962B", dots: "#D9962B", skin: "#FFFBF5", skinShade: [0.86, 0.8, 0.93] as [number, number, number] };
/** Tamu, APPROVED 25 Dec 2026: strength B, resting eyes 1 + highlight up and left in the pupil */
const tRest: Face = { ...EYES[0], glint: 1 };
export const TAMU2: Member = { id: "tamu", name: "TAMU", old: OLD, style: B, flush: "#E2613F", rest: tRest, bored: FACES(1.42).bored, shock: FACES(1.42).shock, mouthBase: {} };

const HB = { ...W_, eyes: "O" as const, eyeScale: 1.22, sep: 0.3, pupil: 1.05, glint: 1, bushy: true, browScale: 1.3, eyesY: -0.09, mouthY: 0.112 };
export const HARU2: Member = { id: "haru", name: "BOSS HARU", flush: "#D5492F",
  old: { style: { ...OLD_BASE, size: 1.3, width: 1.32, hat: null, hairs: 3, mark: { t: "mustache" }, clothes: [{ t: "plain", color: "#2F62C9" }, { t: "band", s0: 0, s1: 0.22, color: "#A8322B" }, { t: "band", s0: 0.8, s1: 1.1, color: "#F2B92E" }] },
    face: { eyes: "moon", lid: 0.42, mouth: "teeth", mouthTilt: -0.1, mouthScale: 1.05, brows: { ang: -0.14, height: 0 }, eyesY: 0.035 } },
  style: { ...COMMON, seed: 11, skin: "#C98552", skinShade: [0.78, 0.63, 0.72], hand: "#5E3020", size: 1.3, width: 1.44, hat: null, hairs: 3, hairThick: 0.021,
    clothes: [{ t: "plain", color: "#2F62C9" }, { t: "folds", color: "#234A9E", list: [[-1.15, 0.45, -0.95, 0.78, 0.02], [1.15, 0.47, 0.98, 0.74, 0.02]] }, { t: "open", s0: 0, s1: 1.2, a0: 0.52, a1: 0.4, inner: GOLD }, { t: "open", s0: 0, s1: 1.2, a0: 0.4, a1: 0.28, inner: "#FBE9C8" }, { t: "buttons", ang: 0, s0: 0.52, s1: 0.72, n: 2, r: 0.032, color: GOLD_L },
      { t: "band", s0: 0, s1: 0.24, color: "#B8382C" }, { t: "folds", color: "#8C2620", list: [[-0.5, 0.03, -0.55, 0.2, 0.014], [0.55, 0.03, 0.5, 0.2, 0.014]] }, { t: "band", s0: 0.24, s1: 0.4, color: "#7A4526" }, { t: "pouch", ang: 0.8, s: 0.24, w: 0.2, h: 0.2, color: "#A2602F", flap: "#8A4E28", button: GOLD_L }],
    collar: { kind: "jewels", color: GOLD, second: "#17A79B", s0: 0.9, s1: 1.1, flare: 0.13, point: 0.12 }, buckle: { color: GOLD_L, gem: "#17A79B", s: 0.32 }, bangles: GOLD_L, prop: { t: "scroll", hand: "L", scale: 1 } },
  rest: { ...HB, upperLid: 0.2, mustache: { scale: 1.12 }, mouth: "smile", mouthScale: 1.75, brows: { ang: -0.06, height: 0.055 } },
  bored: { ...HB, eyes: "moon", eyeScale: 1.35, lid: 0.36, glance: [0.03, 0], mustache: { scale: 1.12 }, mouth: "line", mouthScale: 2.1, mouthTilt: 0.06, brows: { ang: -0.04, height: 0.015 } },
  shock: { ...HB, glint: 0, eyeScale: 1.72, sep: 0.36, pupil: 0.4, eyesY: -0.115, mustache: { scale: 1.12, lift: 0.07 }, mouth: "gasp", mouthOpen: 0.86, mouthScale: 1.0, mouthY: 0.14, brows: { ang: 0.16, height: 0.095 } },
  mouthBase: { mustache: { scale: 1.12 } } };

const KB = { ...W_, eyes: "O" as const, eyeScale: 1.22, sep: 0.3, pupil: 1.0, glint: 1, browThick: 1.7, browScale: 1.3, eyesY: 0.02, mouthY: 0.055 };
export const BEK2: Member = { id: "bek", name: "BEK", flush: "#F0805E",
  old: { style: { ...OLD_BASE, size: 1.02, width: 0.8, hat: null, hair: { color: "#2B1E1A", theta: 0.62, spikes: 5, amp: 0.16 }, clothes: [{ t: "stripes", a: "#3E9B4F", b: "#F1EBDD" }, { t: "ribs", s0: 0.45, s1: 0.85, n: 3, color: "#2B6E3A" }, { t: "band", s0: 0, s1: 0.3, color: "#2E5E35" }] },
    face: { eyes: "moon", lid: 0.55, mouth: "smirk", mouthTilt: 0.12, brows: { ang: 0.22, height: 0.05 }, eyesY: 0.02 } },
  style: { ...COMMON, seed: 7, skin: "#F2C08F", skinShade: [0.84, 0.7, 0.76], hand: "#8F5638", bangles: "#EE6B2B", size: 1.06, width: 0.78, hair: { color: "#5B332B", theta: 0.84, spikes: 9, amp: 0.13, vol: 0.02 }, hat: { t: "flame", color: "#5B332B", light: "#A8685A" },
    clothes: [{ t: "stripes", a: "#3E9B4F", b: "#F6EBD0" }, { t: "vest", color: "#8A5230", a0: 0.46, a1: 0.42, lapel: "#A96A3C", stitch: "#F3D9A4" }, { t: "buttons", ang: 0.62, s0: 0.46, s1: 0.58, n: 2, r: 0.026, color: GOLD_L },
      { t: "band", s0: 0, s1: 0.28, color: "#2E6B3C" }, { t: "patch", ang: 0.45, s: 0.15, w: 0.14, h: 0.12, rot: 0.14, color: "#58A65E", stitch: "#F6EBD0" }, { t: "rope", s0: 0.28, s1: 0.38, color: "#DDB271", dark: "#9A6A34" }],
    collar: { kind: "dots", color: "#EE6B2B", second: "#FFE3B0", s0: 0.88, s1: 1.04, flare: 0.075, point: 0.15 }, scarfKnot: { color: "#EE6B2B", dark: "#A8400F", ang: 1.15, s: 0.95 }, prop: { t: "mallet", hand: "R", scale: 1 } },
  rest: { ...KB, upperLid: 0.23, glance: [0.012, 0], mouth: "sly", mouthScale: 1, brows: { ang: 0.02, height: 0.055 }, browsL: { ang: 0.16, height: 0.125 } },
  bored: { ...KB, eyes: "moon", eyeScale: 1.4, lid: 0.36, glance: [0.03, 0], mouth: "line", mouthScale: 1.6, mouthTilt: 0.16, brows: { ang: 0.08, height: 0.02 } },
  shock: { ...KB, glint: 0, eyeScale: 1.76, sep: 0.35, pupil: 0.4, eyesY: 0.0, mouth: "gasp", mouthOpen: 1.02, mouthScale: 1.1, mouthY: 0.09, brows: { ang: 0.18, height: 0.125 } },
  mouthBase: {} };
export const CAST: Member[] = [TAMU2, HARU2, BEK2];

/** 12 mouth shapes with the eyes that go with them */
const RAW: [string, (m: Member) => Face][] = [
  ["smile", (m) => ({ ...m.rest, mouth: "smile", mouthTilt: 0, mouthScale: 1.35 })], ["bored", (m) => m.bored], ["smirk", (m) => ({ ...m.rest, mouth: "sly", mouthTilt: 0, mouthScale: 1, upperLid: 0.2, brows: { ang: 0, height: m.rest.brows!.height }, browsL: { ang: 0.16, height: m.rest.brows!.height + 0.05 } })],
  ["grin", (m) => ({ ...m.rest, mouth: "teeth", mouthTilt: 0, mouthScale: 1 })], ["laugh", (m) => ({ ...m.rest, eyes: "arc", upperLid: 0, mouth: "laugh", mouthTilt: 0, mouthScale: 1 })], ["oh", (m) => ({ ...m.rest, upperLid: 0, mouth: "o", mouthTilt: 0, mouthScale: 1.2, mouthOpen: 1.1 })],
  ["talk", (m) => ({ ...m.rest, mouth: "talk", mouthTilt: 0, mouthScale: 1, talk: { w: 0.17, h: 0.1, teeth: 1, tongue: 1 } })], ["gasp", (m) => m.shock], ["wavy", (m) => ({ ...m.rest, upperLid: 0, mouth: "wavy", mouthTilt: 0, mouthScale: 1, brows: { ang: 0.22, height: m.rest.brows!.height } , browsL: undefined })],
  ["frown", (m) => ({ ...m.rest, upperLid: 0.16, mouth: "frown", mouthTilt: 0, mouthScale: 1, brows: { ang: 0.24, height: m.rest.brows!.height - 0.01 }, browsL: undefined })], ["grit", (m) => ({ ...m.rest, upperLid: 0.2, mouth: "grit", mouthTilt: 0, mouthScale: 1, brows: { ang: -0.24, height: m.rest.brows!.height - 0.025 }, browsL: undefined })], ["blep", (m) => ({ ...m.rest, eyes: "chevron", eyeScale: 1.15, upperLid: 0, mouth: "blep", mouthTilt: 0, mouthScale: 1 })],
];
/** under the mustache the thin mouths are drawn wider, or they disappear */
const WIDE: Record<string, number> = { smile: 1.3, sly: 1.35, wavy: 1.4, frown: 1.4, blep: 1.35, grit: 1.2 };
export const MOUTHS: [string, (m: Member) => Face][] = RAW.map(([n, f]) => [n, (m) => { const a = f(m), k = m.id === "haru" && n !== "bored" ? WIDE[a.mouth ?? ""] ?? 1 : 1; return { ...a, mouthScale: (a.mouthScale ?? 1) * k }; }]);
