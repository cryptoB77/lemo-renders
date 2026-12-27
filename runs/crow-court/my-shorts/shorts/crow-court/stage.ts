// Crow court · WHO STANDS WHERE on every frame: true feet, true heights. The scene hangs its figures on these same points.
// A figure with folded legs (Haru kneeling in the box) gets the feet it would stand on, so that 0.88 h is where its real head is.
import type { Person } from "../../checkers/shot_check";
import type { V3 } from "../../checkers/camera_check";
import { actFrame, type Version } from "./acting";
import { bump } from "./lever";
export * from "./lever";
import { H, TIGER_FEET, POST, HARU_AT, KING_BALC, COOK_BALC, FOLK, RAIL, STORE, PARK, LOOP, BOX, LID } from "./layout";

export type Place = "court" | "store" | "park" | "tally" | "print" | "lane";
export const placeAt = (F: number): Place => (F >= 269 && F < 353 ? "store" : F >= 1305 && F < 1363 ? "store" : F >= 1363 && F < 1450 ? "park" : F >= 1450 && F < 1506 ? "tally" : F >= 1506 && F < 1663 ? "print" : F >= 1744 ? "lane" : "court");
const k01 = (F: number, a: number, b: number) => Math.max(0, Math.min(1, (F - a) / (b - a)));
const mix = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const sm = (t: number) => t * t * (3 - 2 * t);
const at = (id: string, p: V3, h: number): Person => ({ id, x: p[0], y: p[1], z: p[2], h });
export const FLOOR_DOCK = 0.05;   // the closed doors stand 5 cm proud of the paving

/** Tamu's fall: bored drift, the hang of the glance, the drop; 1b restages it from higher up; the doors catch him on 2.8 s */
export const tamuFall = (frame: number, v: Version = 1) => { const F = actFrame(frame, v); return F <= 10 ? 0.62 - 0.1 * sm(k01(F, 0, 10)) : F < 16 ? 0.52 - 0.02 * k01(F, 10, 15) : F < 35 ? 0.5 - 0.36 * k01(F, 15, 34) ** 1.6
  : F < 61 ? 1.35 - 0.6 * k01(F, 35, 60) ** 1.5 : F < 86 ? 0.75 - 0.22 * k01(F, 61, 78) - 0.48 * k01(F, 78, 86) ** 1.8 : F < 92 ? FLOOR_DOCK + 0.18 * Math.sin(Math.PI * k01(F, 86, 91)) : FLOOR_DOCK + PLANK * bump(F); };
/** how high the boards lift under his feet on a bump */
export const PLANK = 0.08;
/** where the crow stands (feet) */
export const CROW_POST: V3 = [POST.at[0], POST.h, POST.at[1]];
export const crowAt = (F: number): V3 => {
  if (F < 742) return CROW_POST;
  const head: V3 = [0.06, FLOOR_DOCK + H.tamu, 0], rail = (x: number): V3 => [x, RAIL.h, RAIL.z];
  if (F < 758) { const t = k01(F, 742, 754); return mix(CROW_POST, rail(1.35), sm(t)).map((v, i) => v + (i === 1 ? 1.4 * Math.sin(Math.PI * t) : 0)) as V3; }
  if (F < 900) return rail(F < 786 ? 1.35 + 0.55 * k01(F, 758, 784) : F < 832 ? 1.9 + 2.0 * k01(F, 788, 826) : 3.9 - 0.5 * sm(k01(F, 834, 848)));
  if (F < 1180) { const t = k01(F, 904, 934); return mix(rail(3.4), head, sm(t)).map((v, i) => v + (i === 1 ? 1.0 * Math.sin(Math.PI * t) : 0)) as V3; }
  if (F < 1231) { const t = k01(F, 1180, 1200); return F < 1200 ? mix(head, [HARU_AT[0], HARU_AT[1] + H.haru + 0.3, HARU_AT[2]], sm(t)) : mix([1.4, 6.5, -3.1], [-1.6, 5.2, 0.4], k01(F, 1200, 1230)); }
  if (F < 1663) return [0, 0, 2.6];
  return F < 1744 ? [0, FLOOR_DOCK + 1.5, 1.0] : mix([BOX.x + 1.2, BOX.h + 2.0, BOX.z + 1.5], LID, sm(k01(F, 1806, 1823)));
};
/** Haru runs through the gate and down the lane, then dives into the box */
export const haruRun = (F: number): V3 => F < 1770 ? mix([-2.2, 0, -10], [BOX.x + 0.2, 0, BOX.z + 3.2], k01(F, 1712, 1769)) : mix([BOX.x + 0.2, 0, BOX.z + 1.6], [BOX.x, -0.62, BOX.z], sm(k01(F, 1772, 1788)));

export const people = (F: number, v: Version = 1): Person[] => {
  const place = placeAt(F), tiger = (dy = 0, L: V3 = [0, 0, 0]) => at("tiger", [TIGER_FEET[0] + L[0], TIGER_FEET[1] + L[1] + dy, TIGER_FEET[2] + L[2]], H.tiger);
  if (place === "store") return F < 353 ? [at("tamu", [STORE, 0, 0], H.tamu), at("crow", mix([STORE + 0.5, 0.15, 0.3], [STORE + 0.5, 0.5, 0.3], sm(k01(F, 285, 292))), H.crow)]
    : [at("haru", [STORE, 0, -0.9], H.haru)];
  if (place === "park") return F < 1419 ? [at("researcher", [PARK, 0, 0], H.researcher), at("crow", [PARK + 0.62, 0, 0.6], H.crow)]
    : [at("crow", [PARK - 0.55, 0.9, 2.2], H.crow), at("crow2", [PARK + 0.12, 0.9, 2.32], H.crow), at("researcher", [PARK - 0.1, 0, -0.4], H.researcher)];
  if (place === "tally" || place === "print") return [];
  if (place === "lane") return [...(F < 1797 || F >= 1853 ? [at("haru", haruRun(F), H.haru)] : [])/* shut in the box 1797-1853, then he peeps out */, ...(F >= 1806 ? [at("crow", crowAt(F), H.crow)] : []), ...(F >= 1890 ? [tiger(-1.0 * (1 - sm(k01(F, 1890, 1907))), LOOP)] : [])];
  const P: Person[] = [at("tamu", [(F >= 35 && F < 61 ? -0.21 : F >= 61 && F < 92 ? 0.02 : -0.07) + (F >= 61 && F < 92 ? 0 : 0.13 * sm(k01(F, 61, 90))), F < 114 ? tamuFall(F, v) : FLOOR_DOCK, 0], H.tamu), at("crow", crowAt(F), H.crow)];
  if (F >= 1663) return [at("tamu", [-0.42, 0, 1.6], H.tamu), at("king", [0.55, 0, 1.55], H.king), at("cook", [1.75, 0, 0.2], H.cook), at("bek", [-1.9, 0, 0.9], H.bek), ...FOLK.map((p, i) => at("folk" + i, p, H.folk)), ...(F >= 1712 ? [at("haru", haruRun(F), H.haru)] : [])];
  if (F < 84) P.push(tiger(0.3 * sm(k01(F, 36, 43)) * (1 - k01(F, 62, 72)) - 0.85 * k01(F, 70, 83)));   // it ducks as the doors come down
  const down = F >= 742, front = F >= 1231;
  P.push(at("king", front ? [0.62, 0, 1.5] : down ? [4.15, 0, 2.3] : KING_BALC, H.king), at("cook", front ? [-0.8, 0, 1.45] : down ? [1.95, 0, 2.3] : COOK_BALC, H.cook));
  P.push(at("bek", front ? [1.12, 0, 1.25] : down ? [3.05, 0, 2.3] : F >= 353 && F < 394 ? [-1.85, 0, -0.12] : [-3.4, 0, 0.9], H.bek));
  if (F >= 92) P.push(at("haru", F < 1260 ? HARU_AT : mix([-1.75, 0, -6.4], [-2.1, 0, -9.6], k01(F, 1260, 1290)), H.haru));   // before that his seat is empty: he is behind the bench, with one sleeve on the lever
  const jump = F < 150 ? 0.6 * sm(k01(F, 72, 76)) : 0;   // they jump up on the benches to point at him
  P.push(...FOLK.map((p, i) => at("folk" + i, [p[0], p[1] + jump, p[2]], H.folk)));
  return P;
};
