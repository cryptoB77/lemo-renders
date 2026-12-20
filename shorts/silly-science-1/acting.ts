// silly-science-1 · THE ACTING (C6: resting stances on the marks; C7 animates them). A pose is a PURE function of the frame.
// Units: D (1 D = D_SCALE m) in the space of the characters' group (world.ts `chars`: on the road top, y = ROAD.rise).
// Feet: on the floor at the mark (floorY), never by eye. Bodies turn towards a FIXED point (the loop camera), so they don't spin with the camera.
import { local, DIM, type Pose3, type V3, type Face } from "../../kit/character/skeleton";
import { blinkAt } from "../../kit/character/motion";
import type { Style3 } from "../../kit/character/build";
import { TAMU, HARU, BEK, CREW, type CastMember } from "./cast";
import { TAMU_AT, HARU_AT, BEK_AT, DONKEY_AT, CREW_AT, LINEUP, HAUL, desertCam, floorY, ROAD, m2D, D_SCALE } from "./layout";
import type { DonkeyPose } from "./donkey";

/** the fixed point bodies turn to: the camera of the loop frame (frame 0 = the last frame, rule O6) */
export const CAM_FIX = desertCam(0).pos;
const towards = (p: [number, number], q: [number, number]) => Math.atan2(q[0] - p[0], q[1] - p[1]);
const dl = (turn: number, right: number, up: number, front: number): V3 => local([0, 0, 0], turn, right, up, front);
/** floor height under a mark, in D, relative to the group (the road top is 0) */
export const groundD = (at: [number, number]) => m2D(floorY(at[0], at[1]) - ROAD.rise);
/** the floor in the group's own space: (xD, zD) -> yD. The donkey's hooves stand on it one by one. */
export const floorD = (xD: number, zD: number) => m2D(floorY(xD * D_SCALE, zD * D_SCALE) - ROAD.rise);

// ---------- a resting stance (the kit's pattern, with the floor at the mark's real height) ----------
const FREE_TOE = 0.45, FREE_TOE_LIFT = DIM.foot * Math.sin(FREE_TOE);
type Stance = { at: [number, number]; turn: number; weight?: 1 | -1; open?: number; lean?: [number, number]; bend?: [number, number]; head?: Pose3["head"];
  handR: V3; handL: V3; elbowR?: V3; elbowL?: V3; face: Face };
export function stance(o: Stance): Pose3 {
  const P: [number, number] = [m2D(o.at[0]), m2D(o.at[1])], y0 = groundD(o.at), g = o.turn, w = o.weight ?? 1;
  const c = local([P[0], 1.21 + y0, P[1]], g, 0.1 * w, 0, 0), floor: V3 = [P[0], 0.034 + y0, P[1]];
  const support = { p: local(floor, g, 0.3 * w, 0, 0), heading: g - 0.6 * w }, free = { p: local(floor, g, -(0.36 + (o.open ?? 0)) * w, FREE_TOE_LIFT, 0.22), heading: g + 0.55 * w, toe: FREE_TOE };
  const kneeA = dl(g, 0.9 * w, 0, 0.45), kneeB = dl(g, -0.25 * w, 0, 1);
  return { hips: c, turn: g, lean: o.lean, bend: o.bend, head: o.head, footR: w > 0 ? support : free, footL: w > 0 ? free : support, kneePoleR: w > 0 ? kneeA : kneeB, kneePoleL: w > 0 ? kneeB : kneeA,
    handR: local(c, g, ...o.handR), handL: local(c, g, ...o.handL), elbowPoleR: o.elbowR, elbowPoleL: o.elbowL, face: o.face };
}

export interface Actor { id: string; style: Style3; at: [number, number]; ground: number; pose: (F: number) => Pose3 }
const blinks = (seed: number) => Array.from({ length: 24 }, (_, i) => Math.round(30 + i * 86 + ((seed * 37 + i * 53) % 41)));
const rest = (m: CastMember, at: [number, number], turnOff: number, extra: Partial<Stance> = {}, cam: [number, number, number] = CAM_FIX): Actor => {
  const turn = towards(at, [cam[0], cam[2]]) + turnOff, b = blinks(m.id.length + Math.round(at[0] * 10));
  return { id: m.id, style: m.style, at, ground: groundD(at),
    pose: (F) => stance({ at, turn, weight: 1, open: 0.08, handR: [0.42, 0.3, 0.12], handL: [-0.42, 0.3, 0.12],
      elbowR: dl(turn, 1, -0.2, -0.3), elbowL: dl(turn, -1, -0.2, -0.3), ...extra, face: { ...m.face, blink: blinkAt(F, b) } }) };
};

// ---------- the scene marks (frame-0 resting poses; the motion is C7's) ----------
/** haulers face along the haul (towards -x, HAUL.dir) turned half back to the camera, a little forward lean: ready to pull */
const HAUL_TURN = Math.atan2(HAUL.dir, 0);
const hauler = (m: CastMember, at: [number, number]): Actor => {
  const toCam = towards(at, [CAM_FIX[0], CAM_FIX[2]]);
  let d = toCam - HAUL_TURN; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
  return rest(m, at, 0, { turn: HAUL_TURN + d * 0.5, lean: [HAUL.dir * 0.06, 0], handR: [0.4, 0.42, 0.25], handL: [-0.4, 0.42, 0.25] });
};
export const SCENE: Actor[] = [
  rest(TAMU, TAMU_AT, 0.15, { handR: [0.36, 0.55, 0.3] }),
  rest(HARU, HARU_AT, -0.2, { handR: [0.5, 0.55, 0.05], handL: [-0.5, 0.55, 0.05], open: 0.14 }),   // hands on hips: the boss
  rest(BEK, BEK_AT, 0.25, { open: 0.16, lean: [0, -0.04] }),   // round 2: weight -1 lifted his free toe 5 cm (the kit stance is built for weight 1)
  ...CREW_AT.map((c) => hauler(CREW[c.design], c.at)),
];
export const DONKEY_SCENE = { at: DONKEY_AT, heading: towards(DONKEY_AT, [CAM_FIX[0], CAM_FIX[2]]) + Math.PI / 2 };

/** the donkey's pose: standing on its mark, side-on to the loop camera; ears and tail twitch (never frozen) */
export function donkeyPose(F: number, at = DONKEY_SCENE.at, heading = DONKEY_SCENE.heading): DonkeyPose {
  const y0 = groundD(at), b = blinkAt(F, blinks(7));
  return { at: [m2D(at[0]), y0, m2D(at[1])], heading, ears: [0.12 + 0.08 * Math.sin(F * 0.05), -0.18 + 0.1 * Math.sin(F * 0.037 + 1)],
    tail: 0.25 * Math.sin(F * 0.09), head: { turn: 0.2 * Math.sin(F * 0.013), nod: 0.04 * Math.sin(F * 0.07) }, blink: b };
}

// ---------- the line-up (character stills): Tamu, Bek, Haru, the four crew designs, the donkey, in a row facing the camera ----------
const LU_CAM = LINEUP.cam;
const luAt = (i: number): [number, number] => [LINEUP.x0 + i * LINEUP.dx, LINEUP.z];
export const LINEUP_ACTORS: Actor[] = [TAMU, BEK, HARU, ...CREW].map((m, i) => rest(m, luAt(i), 0, {}, LU_CAM));
export const LINEUP_DONKEY = { at: luAt(9.5) as [number, number], heading: towards(luAt(9.5), [LU_CAM[0], LU_CAM[2]]) + Math.PI / 2 };
