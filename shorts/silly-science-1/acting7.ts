// silly-science-1 · C7 THE ACTING: every character and every hand-held prop, as PURE functions of the (story) frame.
// Units: D in the characters' group (world.ts `chars`, y = 0 on the road top); props in world metres.
// Hand contacts are computed from the OBJECT (jug, bowl, reed, scroll, rope): the object is placed first, the hands go on it,
// converted through the kit's size scaling (build.ts scales a character by k about (hips.x, ys, hips.z)).
import * as THREE from "three";
import { local, DIM, solvePose, type Pose3, type V3, type Face, type Foot } from "./kitc/skeleton";
import { blinkAt, talk, swingFoot, stepWalk, type Word, type StepPlan } from "./kitc/motion";
import type { Style3 } from "./kitc/build";
import { TAMU, HARU, BEK, CREW, type CastMember } from "./cast";
import { stance, CAM_FIX, groundD, floorD } from "./acting";
import { TAMU_AT, HARU_AT, BEK_AT, HAUL, ROAD, D_SCALE, m2D, JUG, BOWL, BOWL_AT, REED, floorY, CREW_AT } from "./layout";
import type { DonkeyPose } from "./donkey";
import { donkeyHead } from "./donkey";
import * as S from "./story";

const { ramp, mix } = S;
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
type XZ = [number, number];
type M3 = [number, number, number];
const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
const sub = (a: V3, b: V3): V3 => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const sc = (a: V3, k: number): V3 => [a[0] * k, a[1] * k, a[2] * k];
const lerp3 = (a: V3, b: V3, t: number): V3 => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
const norm = (a: V3): V3 => { const n = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / n, a[1] / n, a[2] / n]; };
const towards = (p: XZ, q: XZ) => Math.atan2(q[0] - p[0], q[1] - p[1]);
/** K1 card rule: the kit draws NO face from behind, so a turn towards a partner is cheated towards the loop camera's side (-z, CAM_T)
 *  by w along the shortest arc. Used where two characters face each other (finale) so both faces stay readable. */
const CAM_T = Math.PI + 0.2;
const cheat = (t: number, w = 0.6) => { const d = Math.atan2(Math.sin(CAM_T - t), Math.cos(CAM_T - t)); return t + d * w; };
const dl = (turn: number, right: number, up: number, front: number): V3 => local([0, 0, 0], turn, right, up, front);
/** C7 round 2: turn between two headings the SHORT way (a plain mix spun Haru 4.5 rad in 8 frames at f598-606) */
const mixAng = (a: number, b: number, t: number) => a + Math.atan2(Math.sin(b - a), Math.cos(b - a)) * t;
/** world metres -> the characters' group (D) and back */
export const toD = (m: M3): V3 => [m[0] / D_SCALE, (m[1] - ROAD.rise) / D_SCALE, m[2] / D_SCALE];
export const toM = (d: V3): M3 => [d[0] * D_SCALE, d[1] * D_SCALE + ROAD.rise, d[2] * D_SCALE];
const CAMD = toD(CAM_FIX as M3);
const TOCAM = new THREE.Vector3(0, 0, 1);
const HAUL_TURN = Math.atan2(HAUL.dir, 0);     // facing -x (the temple)
const BACK_TURN = Math.atan2(1, 0);            // facing +x (the sledge)

// ---------- size scaling (the kit scales the built character by k about (hips.x, ys, hips.z)) ----------
export const pivotOf = (p: Pose3, k: number): V3 => {
  if (k === 1) return p.hips;
  const jt = solvePose(p, TOCAM), ys = Math.min(jt.ankleR.y, jt.ankleL.y, jt.toeR.y, jt.toeL.y) - DIM.stroke * 1.1;
  return [p.hips[0], ys, p.hips[2]];
};
/** a point the DRAWN character must reach (D, group space) -> the pose-space target that the scaling carries there */
const unscale = (w: V3, pv: V3, k: number): V3 => (k === 1 ? w : add(pv, sc(sub(w, pv), 1 / k)));
/** hands on world targets (metres): converted for the size scaling */
/** checks.ts reads the last contact points handsTo was given (reset it before a pose call); the render ignores it */
export const HAND_TARGETS: { R: M3 | null; L: M3 | null } = { R: null, L: null };
function handsTo(p: Pose3, k: number, R?: M3 | null, L?: M3 | null, keepSides = false) {
  if (!R && !L) return p; const pv = pivotOf(p, k);
  if (R && L && !keepSides) { const rt = [-Math.cos(p.turn), Math.sin(p.turn)]; if ((L[0] - R[0]) * rt[0] + (L[2] - R[2]) * rt[1] > 0) { const t = R; R = L; L = t; } }   // each hand takes the point on its own side
  HAND_TARGETS.R = R ?? null; HAND_TARGETS.L = L ?? null;
  // C7 checks round 1: a target beyond the arm (1.12 D) left the hand up to 69 cm short. The body now goes to the object:
  // the hips move towards it (crouch for a low one), at most 0.55 D sideways and 0.95 D down; the planted feet stay where they are drawn.
  const h0 = p.hips, ARM = (DIM.upperArm + DIM.forearm) * 0.97, NEAR = 0.45;
  const offR = R ? null : sub(p.handR, h0), offL = L ? null : sub(p.handL, h0);   // C7 round 2: a FREE hand moves with the body (it was left behind in the air)
  for (let it = 0; it < 10; it++) {
    const pv2 = pivotOf(p, k), tR = R ? unscale(toD(R), pv2, k) : null, tL = L ? unscale(toD(L), pv2, k) : null;
    if (tR) p.handR = tR; if (tL) p.handL = tL;
    const jt = solvePose(p, TOCAM); let mv: V3 = [0, 0, 0], ex = 0;
    for (const [sh, t] of [[jt.shoulderR, tR], [jt.shoulderL, tL]] as [THREE.Vector3, V3 | null][]) {
      if (!t) continue; const d: V3 = [t[0] - sh.x, t[1] - sh.y, t[2] - sh.z], len = Math.hypot(...d), e = len - ARM, en = len - NEAR;
      if (e > ex) { ex = e; mv = sc(d, e / len); }
      else if (en < 0 && -en > ex) { ex = -en; const q = en / Math.max(len, 1e-3); mv = [d[0] * q, Math.max(0, d[1] * q), d[2] * q]; } }   // away sideways, or up; never down   // C7 round 2: a hand folded onto its shoulder flips the elbow: the body steps back from it
    if (ex <= 0.004) break;
    const nh: V3 = [p.hips[0] + mv[0], Math.min(h0[1], p.hips[1] + mv[1]), p.hips[2] + mv[2]];
    const dx = nh[0] - h0[0], dz = nh[2] - h0[2], dh = Math.hypot(dx, dz), cap = dh > 0.85 ? 0.85 / dh : 1;
    const hips: V3 = [h0[0] + dx * cap, Math.max(h0[1] - 1.1, nh[1]), h0[2] + dz * cap];
    if (k !== 1) { const keep = (ft: Foot): Foot => ({ ...ft, p: [hips[0] + (p.hips[0] + (ft.p[0] - p.hips[0]) * k - hips[0]) / k, ft.p[1], hips[2] + (p.hips[2] + (ft.p[2] - p.hips[2]) * k - hips[2]) / k] }); p.footR = keep(p.footR); p.footL = keep(p.footL); }
    p.hips = hips;
  }
  if (offR) p.handR = add(p.hips, offR); if (offL) p.handL = add(p.hips, offL);
  return p;
}
/** planted feet that must stay where they are put while the hips move (walks): their x/z undone for the scaling */
function feetTo(p: Pose3, k: number) {
  if (k === 1) return p; const h = p.hips, f = (ft: Foot): Foot => ({ ...ft, p: [h[0] + (ft.p[0] - h[0]) / k, ft.p[1], h[2] + (ft.p[2] - h[2]) / k] });
  p.footR = f(p.footR); p.footL = f(p.footL); return p;
}
/** the drawn (scaled) position of a pose-space point, metres */
export const drawnM = (p: Pose3, k: number, v: V3): M3 => toM(k === 1 ? v : add(pivotOf(p, k), sc(sub(v, pivotOf(p, k)), k)));
/** the drawn head centre (metres) */
export const headM = (p: Pose3, k: number): M3 => { const jt = solvePose(p, TOCAM); return drawnM(p, k, [jt.head.x, jt.head.y, jt.head.z]); };

// ---------- faces ----------
const W = (t: string, f0: number, f1: number): Word => ({ t, f0, f1 });
const BEK_WORDS: Word[] = [W("water", 508, 512), W("in", 512, 518), W("the", 518, 522), W("desert", 522, 530), W("are", 542, 545), W("we", 545, 548), W("making", 548, 556), W("soup", 556, 566)];
const HARU_WORDS: Word[] = [W("more", 626, 632), W("men", 632, 641), W("and", 655, 659), W("then", 659, 668), W("even", 668, 681), W("more", 681, 691), W("men", 691, 699), W("thats", 709, 720), W("engineering", 720, 729)];
const speak = (face: Face, f: number, words: Word[]): Face => { const t = talk(f, words); return t.talking ? { ...face, mouth: "talk", talk: t.mouth } : face; };
const blinks = (seed: number) => Array.from({ length: 26 }, (_, i) => Math.round(-20 + i * 82 + ((seed * 37 + i * 53) % 41)));
const TONGUE: Face["talk"] = { w: 0.17, h: 0.13, tongue: 1 };
const LAUGH = (f: Face): Face => ({ ...f, eyes: "arc", mouth: "laugh", mouthOpen: 1, brows: { ang: 0.2, height: 0.06 } });
const GASP = (f: Face): Face => ({ ...f, eyes: "O", mouth: "o", mouthOpen: 1, lid: 0 });
const STRAIN = (f: Face): Face => ({ ...f, eyes: "line", lid: 0.5, mouth: "wavy", mouthTilt: 0, brows: { ang: -0.5, height: -0.07 } });   // C7 review 1 fault 6: teeth read as a grin   // chevron eyes read as laughing (C7 test still)
const DIZZY = (f: Face): Face => ({ ...f, eyes: "ring", mouth: "wavy", brows: null });   // the sheet's "X eyes": the kit has no X, ring = dizzy (C7 note)
const DEAD = (f: Face): Face => ({ ...f, eyes: "line", mouth: "line", brows: { ang: 0, height: 0 } });
const HAPPY = (f: Face): Face => ({ ...f, eyes: "arc", mouth: "smile" });

export interface Fall { ang: number; dir: XZ; pivot: V3 }
export interface Actor7 { id: string; k: number; style: (F: number) => Style3; pose: (F: number, camD?: V3) => Pose3; at: (F: number) => XZ; fall?: (F: number) => Fall | null }

// ================= the jug (Tamu's, then Haru's) =================
/** jug state: belly centre C (m), axis up (unit, the spout end), who holds it. JUG.height 0.34: base = C - up*0.15, lip = C + up*0.19 */
export interface JugState { C: M3; up: M3; holder: "tamu" | "haru"; stream: number }
const tilt = (th: number, dir: XZ): M3 => [dir[0] * Math.sin(th), Math.cos(th), dir[1] * Math.sin(th)];
export const jugLip = (j: JugState): M3 => add(j.C, sc(j.up, 0.19)) as M3;
export const jugBase = (j: JugState): M3 => sub(j.C, sc(j.up, 0.15)) as M3;
/** the two hand points on the jug's belly: on either side, across the axis and the holder's facing */
const jugHands = (j: JugState, facing: XZ): [M3, M3] => {
  const side = norm([-facing[1], 0, facing[0]]), r = JUG.belly + 0.03;
  return [add(j.C, sc(side, -r)) as M3, add(j.C, sc(side, r)) as M3];
};
const TAMU_IN = TAMU_AT;    // Tamu's opening mark
/** C7 review 1 fault 1: the mound grows over his mark (up to 52 cm deep). As the collar flies he takes two side-steps OUT,
 *  across the near haul rope (z 0.88, 27 cm up), to (-2.75, 1.25): clear of the full mound (|z| <= 0.70 + his 0.17 body). */
const TAMU_SIDE: XZ = [-2.75, 1.25];
const TAMU_SIDESTEP: StepPlan = (() => { const a: XZ = [m2D(TAMU_IN[0]), m2D(TAMU_IN[1])], b: XZ = [m2D(TAMU_SIDE[0]), m2D(TAMU_SIDE[1])], L = Math.hypot(b[0] - a[0], b[1] - a[1]);
  return { f0: 800, origin: a, heading: Math.atan2(b[0] - a[0], b[1] - a[1]), L: L - 0.14, width: 0.17, steps: 2, height: 1.21, drop: 0.05 }; })();
const SIDE_END = 800 + 2 * 10.6;
const tamuInAt = (F: number): XZ => (F < 800 ? TAMU_IN : F >= SIDE_END ? TAMU_SIDE : (() => { const h = stepWalk(TAMU_SIDESTEP, F).hips; return [h[0] * D_SCALE, h[2] * D_SCALE] as XZ; })());
const POUR_DIR: XZ = [-1, 0];
export function jug(F: number, camD: V3 = CAMD): JugState {
  // rows 1-4 at the opening mark (pre-roll F < 0 = the 8 frames before frame 0: lifting it to pour)
  if (F < S.W1[0]) {
    const chest: M3 = [TAMU_IN[0] - 0.22, 0.86, TAMU_IN[1]], pour: M3 = [TAMU_IN[0] - 0.42, 0.8, TAMU_IN[1] - 0.05];
    if (F < 176) {
      const tip = 1 /* O70 owner: tipped and pouring in the pre-roll too (f2022-2029 = story f-8..-1), so the loop has no pop */, shake   /* C8 owner: tipped by f0 */ = F > 50 && F < 62 ? 0.14 * Math.sin((F - 50) * 1.6) : 0;
      const th = mix(0.25, 1.75, tip) - 0.15 * ramp(F, 62, 80) + shake;
      return { C: lerp3(chest, pour, tip) as M3, up: tilt(th, POUR_DIR), holder: "tamu", stream: F >= -8 && F < 50 ? 1 - ramp(F, 40, 50) : 0 };   // C8 owner: the stream from f0; O70: also in the pre-roll f2022-2029
    }
    // row 4: down to the belly, up to the mouth (lip AT the mouth, 0 gap), lick, down; then at his right hip
    const belly: M3 = [TAMU_IN[0] - 0.2, 0.6, TAMU_IN[1] + 0.05];
    if (F < 246) {
      const toMouth = ramp(F, 182, 205) * (1 - ramp(F, 226, 246));   // C7 round 2 fixes: 20 f down (the profile jug made a 24 cm elbow step in 14 f)   // C7 round 2: 16 f up (elbow step 21 cm at 11 f)
      // C7 review 1 fault 3: the jug sat upside down ON his cap. Now its body is beside his face (his right, a little above and in
      // front), tipped so the lip meets the drawn mouth: a jug drained to the last drop, read in profile.
      const mouth = tamuMouth(F, camD), rt: M3 = [-Math.cos(TAMU_TURN), 0, Math.sin(TAMU_TURN)], tc = norm([camD[0] * D_SCALE - mouth[0], 0, camD[2] * D_SCALE - mouth[2]]) as M3;
      // C7 round 2 must-fix 3: the body lies BESIDE the face on screen (across the camera ray, on his right), the base a little higher than
      // the lip (tipped to drink), so the jug reads in profile with its rim on the mouth (it was along the ray: seen from its foot)
      const sx: M3 = [-tc[2], 0, tc[0]], side: M3 = sx[0] * rt[0] + sx[2] * rt[2] >= 0 ? sx : [-sx[0], 0, -sx[2]];
      const body: M3 = add(add(mouth, sc(side, 0.2)), [0, 0.1, 0]) as M3, up = norm(sub(mouth, body)) as M3;
      const atMouth: M3 = sub(mouth, sc(up, 0.19)) as M3;
      const C = lerp3(belly, atMouth, toMouth) as M3, th = mix(0.25, 0, toMouth);
      const u0 = tilt(th, POUR_DIR), U = norm(lerp3(u0, up, toMouth)) as M3;
      return { C: lerp3(lerp3(pour, belly, ramp(F, 176, 192)) as M3, C, ramp(F, 190, 196)) as M3, up: norm(lerp3(tilt(mix(1.6, 0.25, ramp(F, 176, 192)), POUR_DIR), U, ramp(F, 176, 204))) as M3, holder: "tamu", stream: 0 };   // O66 F3: the tilt switch blended over f176-204, fully on the mouth by f205 (was one step at f190, 14 deg)
    }
    if (F < 262) { const e = ramp(F, 246, 262); return { C: lerp3(belly, hipJug(F), e) as M3, up: norm(lerp3(tilt(0.25, POUR_DIR), [0, 1, 0], e)) as M3, holder: "tamu", stream: 0 }; }   // eased (C7 review 1)
    return { C: hipJug(F), up: [0, 1, 0], holder: "tamu", stream: 0 };
  }
  // W1 .. W2: in Tamu's LEFT hand (the right takes the rope); row 27: both hands, over-poured at his side (+z)
  if (F < S.W2[0]) {
    const t = tamuSpot(F);
    if (F < 1352) { const hm = toM(stepWalk(TAMU_WALK, F).hips); return { C: [hm[0] + 0.05, 0.5, hm[2] + 0.27], up: [0, 1, 0], holder: "tamu", stream: 0 }; }   // C7 checks: follows the walk (it waited at the end mark: 29 cm miss)
    // C7 stills: from F 1352 the jug follows Tamu's real hips (the line gait), not the moving mark
    const hm = F >= 1384 ? toM(linePose(0, F, TAMU.size, TAMU.face, t).hips) : ([t[0], 0, t[1]] as M3), bx = hm[0], bz = hm[2];
    if (F < 1752) return { C: [bx + 0.05, 0.5, bz + 0.27], up: [0, 1, 0], holder: "tamu", stream: 0 };
    // row 27 (C7 stills): staged on the CAMERA side. He turns to the camera (tamuPose), swings the jug round his -x side
    // (an arc, never through his body) to his front and over-pours there: the stream and the soup are in view from -z.
    const lift = ramp(F, 1752, 1762) * (1 - ramp(F, 1798, 1808)), side: XZ = [0, -1];
    const C0: M3 = [bx + 0.05, 0.5, bz + 0.27], C1: M3 = [bx - 0.3, 0.78, bz - 0.35], arcX = -0.3 * Math.sin(Math.PI * lift);
    const C = lerp3(C0, C1, lift) as M3;
    return { C: [C[0] + arcX, C[1], C[2]], up: tilt(mix(0, 1.9, lift), side), holder: "tamu", stream: F >= 1762 && F < 1798 ? 1 : 0 };
  }
  // after W2: Haru carries it in both hands (row 30), offers it, tips it for the donkey (row 31)
  const h = haruSpot(F), d = donkeyPose7(F), mz = donkeyHead(d, camD).muzzle, mzM = toM(mz);
  const carry: M3 = [h[0] + 0.32, 0.72, h[1]];
  const offer = ramp(F, 1952, 1972), drink = ramp(F, 1995, 2005);
  const lipAt: M3 = [mzM[0] - 0.04, mzM[1] - 0.02, mzM[2]], up = tilt(mix(0.3, 1.05, drink), [1, 0]);
  const Coffer = sub(lipAt, sc(up, 0.19)) as M3;
  return { C: lerp3(carry, Coffer, offer) as M3, up: offer > 0 ? norm(lerp3([0, 1, 0], up, offer)) as M3 : [0, 1, 0], holder: "haru", stream: 0 };
}
/** at his right hip: the right hand round the jug's neck (0.1 m over the belly centre) */
const hipJug = (F: number): M3 => { const p = tamuBase(F), h = drawnM(p, TAMU.size, local(p.hips, TAMU_TURN, 0.46, -0.2 + 0.02 * Math.sin(F * 0.09), 0.14)); return [h[0], h[1] - 0.1, h[2]]; };

// ================= TAMU =================
const TAMU_TURN = towards(TAMU_AT, [CAM_FIX[0], CAM_FIX[2]]) + 0.15;
const TAMU_W1: XZ = [-6.55, 1.0];
const TAMU_WALK: StepPlan = (() => {
  const a: XZ = [m2D(TAMU_W1[0]), m2D(TAMU_W1[1])], b = S.lineSpot(0).map(m2D) as XZ, L = Math.hypot(b[0] - a[0], b[1] - a[1]);
  return { f0: 1313, origin: a, heading: Math.atan2(b[0] - a[0], b[1] - a[1]), L: (L - 0.14) / 2, width: 0.17, steps: 3, height: 1.21, drop: 0.08 };
})();
/** Tamu's place (m) at story frame F */
export function tamuSpot(F: number): XZ {
  if (F < S.W1[0]) return tamuInAt(F);
  if (F < S.W2[0]) { const l = S.lineSpot(0); return F < 1313 ? TAMU_W1 : [l[0] + S.haulX(F), l[1]]; }
  return S.TAMU_FINAL;
}
/** the DRAWN mouth: the face layer puts the mouth 0.158 x 1.05 D under the head centre (paint.ts 317, build.ts 326), seen from the camera;
 *  the point is taken 0.24 m in front of the head centre towards the camera (in front of the face, where a jug lip would touch) */
export const tamuMouth = (F: number, camD: V3): M3 => {
  // C7 round 2 must-fix 3: the face layer slides the features sideways by the head's angle to the camera (kit build.ts 313-319); the old
  // point ignored it (60 px off in the 1080 render). Now: the DRAWN mouth, and in front of the head on the ray to the camera. The kit draws the
  // face layer 0.5 m x size in front of the head centre (depthWrite off): a jug nearer than that was painted over by the face, and pushing
  // the jug out to it pulled the body forward (the hands reach). So props7 draws the jug after the face (transparent pass, renderOrder 6).
  const md = drawnMouth(tamuBase(F), TAMU.size, camD), c = toM(camD), d = norm([c[0] - md[0], c[1] - md[1], c[2] - md[2]]);
  return add(md, sc(d, 0.26)) as M3;   // 0.26 m: in front of the head ball; props7 draws the jug AFTER the face layer (renderOrder 6)   // +0.07: the neck tip in front of the face layer (+0.12 and +0.2 lifted his foot: the hands pulled the body up)
};
/** where the kit's face layer draws the mouth (metres): head + slide along the face's x + 0.158 x 1.05 D down its y, then the size scaling */
export const drawnMouth = (p: Pose3, k: number, camD: V3): M3 => {
  const cam = new THREE.Vector3(...camD), j0 = solvePose(p, TOCAM), h0 = cam.clone().sub(j0.head);
  const jt = solvePose(p, new THREE.Vector3(h0.x, 0, h0.z).normalize()), tc = cam.clone().sub(jt.head).normalize();
  const headTurn = p.head?.turn ?? p.turn; let rel = headTurn - Math.atan2(tc.x, tc.z); rel = Math.atan2(Math.sin(rel), Math.cos(rel));
  const a = Math.abs(rel), sg = Math.sign(rel), G60 = Math.PI / 3, G90 = Math.PI / 2;
  const slide = a <= G60 ? 0.5 * Math.sin(a) : a <= G90 ? 0.433 + 0.42 * ((a - G60) / (G90 - G60)) : 0.853 + 0.17 * ((a - G90) / (Math.PI / 4));
  const yf = jt.headAxis.clone().addScaledVector(tc, -jt.headAxis.dot(tc)).normalize(), xf = new THREE.Vector3().crossVectors(yf, tc);
  const m = jt.head.clone().addScaledVector(xf, (sg * slide) / 2).addScaledVector(yf, -0.158 * 1.05);
  return drawnM(p, k, [m.x, m.y, m.z]);
};
function tamuBase(F: number): Pose3 {
  const face = { ...TAMU.face, blink: blinkAt(F, blinks(3)) };
  if (F >= 800 && F < SIDE_END) {                                                         // the side-step (body keeps facing the camera)
    const w = stepWalk(TAMU_SIDESTEP, F), t = TAMU_TURN;
    // C7 round 2: the step sat on y = 0, but the sand here is higher than the road (a foot 2.1 cm in at f800): each foot and the
    // hips are lifted by the drawn ground under them
    const gy = (q: V3) => groundD([q[0] * D_SCALE, q[2] * D_SCALE]);
    w.footR = { ...w.footR, p: [w.footR.p[0], w.footR.p[1] + gy(w.footR.p), w.footR.p[2]] }; w.footL = { ...w.footL, p: [w.footL.p[0], w.footL.p[1] + gy(w.footL.p), w.footL.p[2]] };
    w.hips = [w.hips[0], w.hips[1] + gy(w.hips), w.hips[2]];
    const p: Pose3 = { hips: w.hips, turn: t, footR: { ...w.footR, heading: t, toe: Math.max(0, w.footR.toe ?? 0) }, footL: { ...w.footL, heading: t, toe: Math.max(0, w.footL.toe ?? 0) }, lean: [0, 0], face,
      handR: local(w.hips, t, 0.36, 0.55, 0.3), handL: local(w.hips, t, -0.42, 0.3, 0.12),
      elbowPoleR: dl(t, 1, -0.2, -0.3), elbowPoleL: dl(t, -1, -0.2, -0.3), kneePoleR: dl(t, 0.2, 0, 1), kneePoleL: dl(t, -0.2, 0, 1) };
    return feetTo(p, TAMU.size);
  }
  return stance({ at: tamuInAt(F), turn: TAMU_TURN, weight: 1, open: 0.08, handR: [0.36, 0.55, 0.3], handL: [-0.42, 0.3, 0.12],
    elbowR: dl(TAMU_TURN, 1, -0.2, -0.3), elbowL: dl(TAMU_TURN, -1, -0.2, -0.3), face });
}
const tamuFace = (F: number): Face => {
  let f: Face = { ...TAMU.face, blink: blinkAt(F, blinks(3)) };
  if (F < 80) f = { ...f, eyes: "moon", lid: 0.5 };                                    // row 1: calm, eyes half shut
  if (F >= 166 && F < 192) f = { ...f, eyes: "ring", mouth: "o", blink: 0 };            // row 3: ring eyes at the patch
  if (F >= 207 && F < 217) f = { ...f, mouth: "talk", talk: TONGUE, blink: 0 };         // row 4: the tongue face, a 10 f hold
  if (F >= 380 && F < 448) f = DEAD(f);                                                  // row 6: deadpan in the middle
  if (F >= 1190 && F < 1290) f = DEAD(f);                                                // row 20: deadpan at the fall
  if (F >= 1440 && F < 1453) f = { ...f, wink: 1, mouth: "smile", blink: 0 };       // row 23: the wink. O56 one-eye wink; O64 owner: moved into the push-in after "glided" (was f1398-1410)
  if (F >= 1790 && F < 1812) f = GASP(f);                                                // row 27: too much
  return f;
}
export const TAMU7: Actor7 = { id: "tamu", k: TAMU.size, style: () => TAMU.style, at: tamuSpot, pose: tamuPose };
function tamuPose(F: number, camD: V3 = CAMD): Pose3 {
  const k = TAMU.size, face = tamuFace(F), J = jug(F, camD);
  if (F < S.W1[0]) {
    const p = tamuBase(F); p.face = face;
    const look = F >= 140 && F < 200 ? 0.2 : 0;                                         // row 3: stares down at the patch
    p.head = { tilt: look, dy: 0.01 * Math.sin(F * 0.07) };
    p.hips = add(p.hips, [0, 0.02 * Math.sin(F * 0.09), 0]);                            // breathing
    const fac: XZ = [Math.sin(TAMU_TURN), Math.cos(TAMU_TURN)];
    if (F < 264) {   // C7 round 2 fixes: at the mouth the profile jug is held from BELOW (right hand at the base end, left under the belly), blended
      // from the upright grip with the sides fixed (the free side-swap rule traded the hands mid-lift: a 25 cm elbow step)
      let [hr, hl] = jugHands(J, [-1, 0]); const rtv = [-Math.cos(p.turn), Math.sin(p.turn)]; if ((hl[0] - hr[0]) * rtv[0] + (hl[2] - hr[2]) * rtv[1] > 0) [hr, hl] = [hl, hr];
      const tm = ramp(F, 182, 205) * (1 - ramp(F, 226, 246));
      if (tm > 0) { const u = J.up, dn: M3 = [0, -1, 0], du = dn[0] * u[0] + dn[1] * u[1] + dn[2] * u[2], n = norm([dn[0] - u[0] * du, dn[1] - u[1] * du, dn[2] - u[2] * du]) as M3, r = JUG.belly + 0.02;
        const R = add(add(J.C, sc(u, -0.1)), sc(n, r)) as M3, L = add(add(J.C, sc(u, 0.05)), sc(n, r)) as M3; hr = lerp3(hr, R, tm) as M3; hl = lerp3(hl, L, tm) as M3; }
      return handsTo(p, k, hr, hl, true); }
    p.handL = local(p.hips, TAMU_TURN, -0.42, 0.3 + 0.02 * Math.sin(F * 0.06), 0.12);
    void fac; return handsTo(p, k, add(J.C, [0, 0.1, 0]) as M3, null);                  // right hand round the neck of the jug at his hip
  }
  if (F < S.W2[0]) {
    let p: Pose3; const t = tamuSpot(F);
    if (F < 1352) {                                                                       // row 22: walk 2 of 3 to the rope, then turn to the temple
      const w = stepWalk(TAMU_WALK, F), turn = mixAng(TAMU_WALK.heading, HAUL_TURN, ramp(F, 1343, 1352));
      p = { hips: w.hips, turn, footR: w.footR, footL: w.footL, handR: local(w.hips, turn, 0.45, 0.32, 0.12 - 0.25 * w.forwardR), handL: local(w.hips, turn, -0.45, 0.32, 0.12),
        elbowPoleR: dl(turn, 1, -0.3, -0.4), elbowPoleL: dl(turn, -1, -0.3, -0.4), kneePoleR: dl(turn, 0.2, 0, 1), kneePoleL: dl(turn, -0.2, 0, 1), face, lean: [0, 0] };
      feetTo(p, k);
    } else {
      p = linePose(0, F, k, face, t);
      const tp = ramp(F, 1744, 1752) * (1 - ramp(F, 1808, 1816));                       // row 27: turns to the camera for the over-pour
      if (tp > 0) p.turn = cheat(p.turn, 0.85 * tp);
    }
    return handsTo(p, k, F >= S.thinGrab(0) && F < S.STOP + 2 ? thinHand(0, F) : F < 1752 ? null : jugHands(J, [0, 1])[1], jugHands(J, [0, 1])[0]);
  }
  // after W2: the bowl (row 28: Tamu's hands -> Bek's hands at f1842), then easy
  const p = stance({ at: S.TAMU_FINAL, turn: cheat(towards(S.TAMU_FINAL, S.BEK_SPOT)), weight: 1, open: 0.08, handR: [0.42, 0.3, 0.12], handL: [-0.42, 0.3, 0.12], face });
  p.hips = add(p.hips, [0, 0.02 * Math.sin(F * 0.09), 0]);
  const b = bowl(F); if (b.holder === "tamu") return handsTo(p, k, ...bowlHands(b, p.turn));
  return p;
}

// ================= the bowl (row 28) =================
export interface BowlState { C: M3; holder: "ground" | "tamu" | "bek" }
export function bowl(F: number): BowlState {
  if (F < S.W2[0]) return { C: [BOWL_AT[0], ROAD.rise + BOWL.height / 2, BOWL_AT[1]], holder: "ground" };
  const mid: M3 = [(S.TAMU_FINAL[0] + S.BEK_SPOT[0]) / 2, 0.74, (S.TAMU_FINAL[1] + S.BEK_SPOT[1]) / 2];
  const tam: M3 = [S.TAMU_FINAL[0] + 0.22, 0.7, S.TAMU_FINAL[1] + 0.3], bek: M3 = [S.BEK_SPOT[0] - 0.05, 0.68, S.BEK_SPOT[1] - 0.32];
  if (F < 1842) return { C: lerp3(tam, mid, ramp(F, 1830, 1842)) as M3, holder: "tamu" };
  return { C: lerp3(mid, bek, ramp(F, 1844, 1856)) as M3, holder: "bek" };
}
const bowlHands = (b: BowlState, turn: number): [M3, M3] => {
  const side: M3 = [-Math.cos(turn), 0, Math.sin(turn)], r = BOWL.radius + 0.015;
  return [add(b.C, sc(side, -r)) as M3, add(b.C, sc(side, r)) as M3];
};

// ================= the thin rope line (rows 22-27) =================
/** where hauler i's rope hand holds the thin rope (m): on the rope line z = 0, 0.25 m ahead of his hips, at THIN_H */
export const thinHand = (i: number, F: number): M3 => {
  const l = S.lineSpot(i), g0 = S.thinGrab(i), rel = S.STOP + (i === 0 ? 2 : 12), gY = ROAD.rise + S.THIN_R;
  return [l[0] + S.haulX(F) - 0.25, S.mix(gY, S.THIN_H, S.ramp(F, g0, g0 + 6) * (1 - S.ramp(F, rel, rel + 6))), 0];
};
/** is hauler i holding the thin rope at F */
export const thinHeld = (i: number, F: number) => S.inW1(F) && !S.inW2(F) && F >= S.thinGrab(i) && F < S.STOP + (i === 0 ? 2 : 12);
const STRIDE = 1.1;   // D per step of the gliding walkers
/** planted-foot gait by DISTANCE (the walkers keep pace with the sledge, feet never slide): pure in the frame */
function glideFeet(spot0: XZ, F: number): { hips: V3; footR: Foot; footL: Foot; swing: number } {
  // step k moves the right foot when k is even (from (k-1) strides to k+1), the left when k is odd; the other foot is planted at k strides
  const d = m2D(S.travelled(F) - S.travelled(1384)), t = Math.max(0, d) / STRIDE, kq = Math.floor(t);
  let q = t - kq; if (F >= S.STOP) q = q + (1 - q) * ramp(F, S.STOP, S.STOP + 6);   // the last step lands after the stop: no foot left in the air
  const o: XZ = [m2D(spot0[0]), m2D(spot0[1])];
  const at = (s: number, side: number): XZ => [o[0] - s, o[1] - side * 0.17];        // heading -x: the character's right is -z
  const moving = kq % 2 === 0 ? 1 : -1;
  const footOf = (side: number): Foot => side === moving
    ? swingFoot(q, at(Math.max(0, kq - 1) * STRIDE, side), at((kq + 1) * STRIDE, side), HAUL_TURN, HAUL_TURN, 0.3)
    : swingFoot(0, at(kq * STRIDE, side), at(kq * STRIDE, side), HAUL_TURN, HAUL_TURN, 0);
  const walking = F >= 1384 && F < S.STOP + 6 ? 1 : 0;
  // C7 checks: the hips ran a full stride ahead of the planted foot and the leg could not reach the floor (lower foot 4-9 cm up).
  // Now the hips pass OVER the planted foot mid-step (lead 0.5 stride, eased in over the first step) and sit a little lower.
  const lead = 0.5 * Math.min(1, t), low = F >= 1384 ? 1 : 0, hips: V3 = [o[0] - (kq + q - lead) * STRIDE, 1.21 - 0.09 * low - walking * 0.04 * Math.pow(Math.cos(Math.PI * q), 2), o[1]];
  return { hips, footR: footOf(1), footL: footOf(-1), swing: walking * Math.sin(Math.PI * (kq + q)) };
}
/** a hauler on the thin rope (after W1): stands, takes the rope, walks with the glide, stands easy after the stop */
function linePose(i: number, F: number, k: number, face: Face, _t: XZ): Pose3 {
  const spot = S.lineSpot(i), spot0: XZ = [spot[0] + S.haulX(1384), spot[1]];
  if (F < 1384) {
    const p = stance({ at: spot0, turn: HAUL_TURN, weight: 1, open: 0.08, handR: [0.42, 0.3, 0.12], handL: [-0.42, 0.3, 0.12], face });
    p.hips = add(p.hips, [0, 0.02 * Math.sin(F * 0.09 + i), 0.035 * Math.sin(F * 0.07 + i)]); p.head = { tilt: 0.07 * Math.sin(F * 0.13 + i), dy: 0 }; return p;   // + a head sway (O35: Tamu froze 25 f on the rope)   // breathing + a weight shift while they wait (O35)
  }
  const g = glideFeet(spot0, F), turn = HAUL_TURN, sw = 0.25 * g.swing;
  const p: Pose3 = { hips: g.hips, turn, footR: g.footR, footL: g.footL, lean: [0, 0], head: { tilt: 0.05 * Math.sin(F * 0.11 + i) },
    handR: local(g.hips, turn, 0.45, 0.32, 0.12 - sw), handL: local(g.hips, turn, -0.45, 0.32, 0.12 + sw),
    elbowPoleR: dl(turn, 1, -0.3, -0.4), elbowPoleL: dl(turn, -1, -0.3, -0.4), kneePoleR: dl(turn, 0.2, 0, 1), kneePoleL: dl(turn, -0.2, 0, 1), face };
  return feetTo(p, k);
}

// ================= the crowd on the thick ropes (rows 1-21), then the thin-rope line =================
/** the thick rope's pull line height (m) at x for side s: from the runner-nose tie up to the hands, along the haulers */
export const firstHandX = (side: number) => Math.max(...S.THICK_SLOTS.filter((s) => s.side === side).map((s) => s.at[0])) - 0.35;
export const lastHandX = (side: number) => Math.min(...S.THICK_SLOTS.filter((s) => s.side === side).map((s) => s.at[0])) - 0.35;
export const pullY = (side: number, x: number) => {
  const { a } = S.ropeEnds(side), x1 = firstHandX(side), x2 = lastHandX(side);
  if (x >= x1) return mix(a[1], S.PULL_H, clamp((a[0] - x) / (a[0] - x1)));
  if (x >= x2) return S.PULL_H - 0.015 * Math.sin(Math.PI * clamp((x1 - x) / 1.6 % 1));   // a little sag between holders
  return mix(S.PULL_H, ROAD.rise + S.ROPE_R, clamp((x2 - x) / 0.9));
};
/** how far the haulers' hips rock back (D) when they heave (in phase, row 15-16) */
const heave = (F: number) => (F < S.B.pulled ? 0 : (F < S.B.mountain ? 0.05 : 0.08) * Math.sin(2 * Math.PI * (F - S.B.pulled) / 24) * (1 - ramp(F, 1132, 1134)));
const grabK = (F: number) => ramp(F, 858, 872) * (F < S.B.snapped ? 1 : 0);
const pullK = (F: number) => ramp(F, 872, S.B.pulled + 4);
/** the two hands' points on the thick rope for slot s (m): front hand 0.35 m ahead of the hips, back hand 0.12 m */
export const ropeHands = (slot: S.Slot, F: number): [M3, M3] => {
  const rock = -m2D(0) + heave(F) * D_SCALE, x0 = slot.at[0] + 0.07 * pullK(F) + rock;
  const P = (x: number): M3 => [x, pullY(slot.side, x), S.lineZ(x, slot.side)];
  return [P(x0 - 0.12), P(x0 - 0.35)];
};
/** fall timing: a wave, the named six first (order by x), the twenty after */
const fallStart = (slot: S.Slot) => S.B.fell + (slot.extra ? 2 + Math.round(slot.j * 1.3) : Math.round((-4.2 - slot.at[0]) * 1.2));
/** the fall direction: straight back (+x), the middle and back haulers a little outward so nobody lands on anybody */
const FALL_YAW: Record<string, number> = { crew1: 0, crew2: 0.55, crew3: 1.0, crew4: 0, crew5: 0.6, crew6: 1.05 };
export function fallOf(slot: S.Slot, F: number, k: number): Fall | null {
  if (F < S.B.snapped || S.inW1(F)) return null;
  const ph = slot.j * 0.9 + slot.side, t0 = fallStart(slot);
  const teeter = (f: number) => 0.2 + 0.1 * Math.sin((f - S.B.snapped) * 0.42 + ph);
  let ang: number;
  if (F < t0) ang = teeter(F) * ramp(F, S.B.snapped, S.B.snapped + 5);
  else if (F < t0 + 4) ang = mix(teeter(t0), 1.48, (F - t0) / 4);   // 4 frames, 17-20 deg a frame (sheet row 20)
  else ang = 1.48 + 0.03 * Math.sin((F - t0) * 0.5) * Math.exp(-(F - t0 - 4) / 6);
  const yaw = slot.extra ? 0.25 : FALL_YAW[slot.id] ?? 0, dir: XZ = [Math.cos(yaw), slot.side * Math.sin(yaw)];
  const bounce = F >= t0 + 4 ? 0.05 * Math.abs(Math.sin((F - t0 - 4) * 0.6)) * Math.exp(-(F - t0 - 4) / 5) : 0;
  const g = groundD(slot.at), P = [m2D(slot.at[0]), m2D(slot.at[1])];
  return { ang, dir, pivot: [P[0], g + 0.4 * k + bounce, P[1]] };
}
function crowdStyle(slot: S.Slot): Style3 { return slot.extra ? EXTRA_STYLES[slot.design] : CREW[slot.design].style; }
/** the twenty background haulers: three designs reused at a distance (sheet N-crowd), cool tunics */
const EXTRA_STYLES: Style3[] = [
  { ...CREW[0].style, size: 0.98, clothes: [{ t: "plain", color: "#2F7FA8" }, { t: "band", s0: 0, s1: 0.3, color: "#7A4A2A" }] },
  { ...CREW[3].style, size: 1.0, clothes: [{ t: "plain", color: "#3E8E5A" }, { t: "band", s0: 0, s1: 0.3, color: "#8E3A2E" }] },
  { ...CREW[1].style, size: 1.02, clothes: [{ t: "plain", color: "#5B5FB0" }, { t: "band", s0: 0, s1: 0.3, color: "#9A6A2A" }] },   // fix round F6: coloured lower garments (were white)
];
const EXTRA_FACES: Face[] = [{ eyes: "moon", lid: 0.45, mouth: "smile", eyesY: 0.02 }, { eyes: "O", mouth: "line", eyesY: 0.02 }, { eyes: "arc", mouth: "smirk", eyesY: 0.02 }];
function crowdActor(slot: S.Slot, order: number): Actor7 {
  const st = crowdStyle(slot), k = st.size ?? 1, base = slot.extra ? EXTRA_FACES[slot.design] : CREW[slot.design].face, li = S.lineIndex(slot.id);
  const toCam = towards(slot.at, [CAM_FIX[0], CAM_FIX[2]]);
  let dd = toCam - HAUL_TURN; while (dd > Math.PI) dd -= 2 * Math.PI; while (dd < -Math.PI) dd += 2 * Math.PI;
  const turn0 = HAUL_TURN + dd * 0.5, seed = order + 5, notGasp = slot.id === "crew6";
  const face = (F: number): Face => {
    let f: Face = { ...base, blink: blinkAt(F, blinks(seed)) };
    const g0 = S.B.gasped - 3 + 2.5 * order;
    if (!notGasp && F >= g0 && F < g0 + 34) f = GASP(f);                                // row 2: a chain reaction; crew6 does not react (the joke)
    if (notGasp && F >= 104 && F < 150) f = { ...f, eyes: "moon", lid: 0.6, mouth: "smirk" };
    if (F >= 386 && F < 446) f = LAUGH(f);                                               // row 6: they LAUGH (O31)
    if (F >= 798 && F < 833) f = GASP(f);
    if (F >= 872 && F < S.B.snapped) f = STRAIN(f);                                      // rows 15-16
    if (F >= S.B.snapped && !S.inW1(F)) f = F < fallStart(slot) + 4 ? { ...GASP(f), eyes: "ring" } : DIZZY(f);
    if (S.inW1(F)) f = F >= 1384 && F < S.STOP ? HAPPY(f) : { ...base, blink: blinkAt(F, blinks(seed)) };   // row 23: relaxed against row 15's strain
    return f;
  };
  const at = (F: number): XZ => (S.inW1(F) ? [S.lineSpot(li)[0] + S.haulX(F), S.lineSpot(li)[1]] : slot.at);
  const pose = (F: number): Pose3 => {
    const fc = face(F);
    if (S.inW1(F)) {
      const p = linePose(li, F, k, fc, at(F));
      // row 26: one waves at the camera with his free right hand (C7 round 2 must-fix 4: the wave sat after the rope return and never ran)
      const wv = slot.id === "crew3" ? ramp(F, 1680, 1686) * (1 - ramp(F, 1716, 1722)) : 0;
      if (wv > 0) { p.handR = lerp3(p.handR, local(p.hips, p.turn, 0.3, 2.2, 1.15 + 0.12 * Math.sin(F * 0.6)), wv); p.elbowPoleR = dl(p.turn, 1, 0.2, -0.2); }
      if (thinHeld(li, F)) return handsTo(p, k, null, thinHand(li, F));                  // one hand on the rope, relaxed (rows 23, 26)
      return p;
    }
    const gas = !notGasp ? ramp(F, S.B.gasped - 3 + 2.5 * order, S.B.gasped + 2.5 * order) * (1 - ramp(F, S.B.gasped + 22 + 2.5 * order, S.B.gasped + 36 + 2.5 * order)) : 0;
    const laugh = ramp(F, 384, 392) * (1 - ramp(F, 438, 448)), ph = order * 1.7;
    const pk = pullK(F) * (F < S.B.snapped ? 1 : 0), rockD = heave(F);
    const p = stance({ at: slot.at, turn: turn0, weight: 1, open: 0.08, lean: [HAUL.dir * 0.06 * (1 - pk) + 0.17 * pk + 0.12 * gas + rockD * 1.5, 0],
      handR: [0.4, 0.42, 0.25], handL: [-0.4, 0.42, 0.25], elbowR: dl(turn0, 1, -0.2, -0.3), elbowL: dl(turn0, -1, -0.2, -0.3), face: fc });
    const shuffle = F >= 655 && F < 705 ? 0.05 * Math.sin((F - 655) * 0.35 + ph) * ramp(F, 655, 662) * (1 - ramp(F, 695, 705)) : 0;
    p.hips = add(p.hips, [0.14 * pk + rockD + 0.08 * gas, -0.08 * pk + 0.05 * laugh * Math.sin(F * 1.1 + ph) + 0.02 * Math.sin(F * 0.09 + ph), shuffle]);
    p.head = { tilt: 0.12 * laugh * Math.sin(F * 1.1 + ph + 0.5), dy: 0 };
    p.handR = local(p.hips, turn0, 0.4, 0.42, 0.25); p.handL = local(p.hips, turn0, -0.4, 0.42, 0.25);
    if (gas > 0) { p.handR = lerp3(p.handR, local(p.hips, turn0, 0.16, 0.95, 0.3), gas); p.handL = lerp3(p.handL, local(p.hips, turn0, -0.16, 0.95, 0.3), gas); }
    { const q = ramp(F, 374, 381) * (1 - ramp(F, 450, 457));                              // C7 round 2: the pointing arm lay on the default elbow pole
      if (q > 0) p.elbowPoleR = lerp3(p.elbowPoleR ?? dl(turn0, 1, -0.3, -0.4), dl(turn0, 0.3, -0.3, 1), q); }   // (flip at f394): elbow forward, set while the arm rests
    if (laugh > 0) {                                                                       // point at Tamu with the right hand
      const tm = toD([TAMU_AT[0], 1.0, TAMU_AT[1]]), dir = norm([tm[0] - p.hips[0], 0, tm[2] - p.hips[2]]);
      p.handR = lerp3(p.handR, add(add(p.hips, sc(dir, 0.95)), [0, 0.85, 0]), laugh); p.handL = lerp3(p.handL, local(p.hips, turn0, -0.2, 0.7, 0.25), laugh);
    }
    if (F >= S.B.snapped) {                                                                // the windmill: hands let go and circle
      const w = (F - S.B.snapped) * 0.62 + ph, e = 1 - ramp(F, fallStart(slot) + 4, fallStart(slot) + 12);
      p.handR = local(p.hips, turn0, 0.55, mix(0.6, 1.25 + 0.55 * Math.sin(w), e), 0.45 * Math.cos(w) * e);
      p.handL = local(p.hips, turn0, -0.55, mix(0.6, 1.25 + 0.55 * Math.sin(w + Math.PI), e), 0.45 * Math.cos(w + Math.PI) * e);
      p.elbowPoleR = dl(turn0, 0.2, -0.3, -1); p.elbowPoleL = dl(turn0, -0.2, -0.3, -1);                  // C7 round 2: windmill elbows point back (no flip as the circle ends)
      const lie = ramp(F, fallStart(slot) + 4, fallStart(slot) + 8);                       // lying: breathing + a twitch (never frozen, O35)
      p.head = { tilt: 0.06 * Math.sin(F * 0.21 + ph) * lie, dy: 0 };
      if (lie > 0) { p.footR = { ...p.footR, heading: p.footR.heading + 0.25 * Math.sin(F * 0.33 + ph) * lie }; p.hips = add(p.hips, [0, 0.025 * Math.sin(F * 0.17 + ph) * lie, 0]); }
      return p;
    }
    const g = grabK(F);
    if (g >= 1) { const [r, l] = ropeHands(slot, F); return handsTo(p, k, r, l, true); }  // C7 review 1 item 8: the reach rule on the thick rope too
    if (g > 0) { const [r, l] = ropeHands(slot, F), pv = pivotOf(p, k); p.handR = lerp3(p.handR, unscale(toD(r), pv, k), g); p.handL = lerp3(p.handL, unscale(toD(l), pv, k), g); }
    return p;
  };
  return { id: slot.id, k, style: () => st, at, pose, fall: (F) => fallOf(slot, F, k) };
}
export const CROWD7: Actor7[] = S.THICK_SLOTS.map((s, i) => crowdActor(s, i));

// ================= BOSS HARU =================
const HARU_TURN = Math.PI + 0.05;   // C7: faces -z (the loop camera's side) so his speech reads from both the -z and the +x side of the statue
const HARU_NOCOLLAR: Style3 = { ...HARU.style, clothes: (HARU.style.clothes ?? []).filter((c) => !(c.t === "band" && (c as { color?: string }).color === "#F2B92E")) };
const D2 = (p: XZ): XZ => [m2D(p[0]), m2D(p[1])];
const stepPlan = (from: XZ, to: XZ, f0: number, steps: number): StepPlan => {
  const a = D2(from), b = D2(to), L = Math.hypot(b[0] - a[0], b[1] - a[1]);
  return { f0, origin: a, heading: Math.atan2(b[0] - a[0], b[1] - a[1]), L: (L - 0.14) / Math.max(1, steps - 1), width: 0.17, steps, height: 1.21, drop: 0.06 };
};
const HARU_W10 = stepPlan(S.HARU_STEP.from, S.HARU_STEP.to, S.HARU_STEP.f0, 2);
const HARU_W30 = stepPlan(S.HARU_FROM, S.HARU_TO, 1910, 3);
export function haruSpot(F: number): XZ {
  if (F < S.W2[0]) return F < S.HARU_STEP.f0 + 22 ? (F < S.HARU_STEP.f0 ? S.HARU_STEP.from : lerpXZ(S.HARU_STEP.from, S.HARU_STEP.to, ramp(F, S.HARU_STEP.f0, S.HARU_STEP.f0 + 22))) : S.HARU_STEP.to;
  return F < 1910 ? S.HARU_FROM : lerpXZ(S.HARU_FROM, S.HARU_TO, ramp(F, 1910, 1944));
}
const lerpXZ = (a: XZ, b: XZ, t: number): XZ => [mix(a[0], b[0], t), mix(a[1], b[1], t)];
/** the scroll Haru holds (rows 5): two rods (m) and how far it is open */
export interface ScrollState { a: M3; b: M3; open: number }
export function scroll(F: number): ScrollState {
  const h = F < S.HARU_STEP.f0 ? S.HARU_STEP.from : haruSpot(F), open = ramp(F, 280, 292) * (1 - ramp(F, 368, 380));
  const c: M3 = [h[0] - 0.42, 0.98 + 0.03 * Math.sin(Math.PI * ramp(F, 309, 315)), h[1] - 0.16], half = mix(0.03, 0.26, open);
  // C7 review 1 fault 4: rolled, it is TUCKED in his belt at his front-left (it read as a brown peg behind him), and his hands are free
  const t = HARU_TURN, lf: M3 = [Math.cos(t), 0, -Math.sin(t)], fr: M3 = [Math.sin(t), 0, Math.cos(t)];
  const hip: M3 = add(add([h[0], 0.66, h[1]], sc(lf, 0.2)), sc(fr, 0.22)) as M3;
  const k = ramp(F, 272, 282) * (1 - ramp(F, 378, 390));
  const ca = lerp3(hip, c, k) as M3;
  return { a: [ca[0], ca[1], ca[2] - half], b: [ca[0], ca[1], ca[2] + half], open };
}
const haruFace = (F: number): Face => {
  let f: Face = { ...HARU.face, blink: blinkAt(F, blinks(11)) };
  if (F >= 430 && F < 447) f = { ...f, lid: 0.7, brows: { ang: -0.3, height: -0.03 } };   // row 6: the glare, AFTER the laugh
  if (F >= 585 && F < 745) f = { ...f, eyes: "moon", lid: 0.35, mouth: "smile" };        // proud
  f = speak(f, F, HARU_WORDS);
  if (F >= 751 && F < 797) f = STRAIN(f);
  if (F >= 797 && F < 835) f = GASP(f);                                                    // "O O"
  if (F >= 1240 && F < 1290) f = DEAD(f);                                                  // row 21 blank
  if (F >= 1910) f = { ...f, eyes: "moon", lid: 0.55, mouth: "wavy", brows: { ang: 0.15, height: 0.02 } };   // sheepish
  return f;
};
export const HARU7: Actor7 = { id: "haru", k: HARU.size, style: (F) => (F >= S.B.flew ? HARU_NOCOLLAR : HARU.style), at: haruSpot, pose: haruPose };
function haruPose(F: number, camD: V3 = CAMD): Pose3 {
  const k = HARU.size, face = haruFace(F);
  if (F >= S.W2[0]) {                                                                       // row 30-31
    const walking = F >= 1910 && F < 1946, w = stepWalk(HARU_W30, F), turn = cheat(HARU_W30.heading, 0.4);   // half towards the camera, half towards the donkey he serves
    const p: Pose3 = F < 1910 ? stance({ at: S.HARU_FROM, turn, weight: 1, open: 0.08, handR: [0.4, 0.5, 0.3], handL: [-0.4, 0.5, 0.3], face })
      : { hips: w.hips, turn, footR: w.footR, footL: w.footL, lean: [0, 0.04 * w.env], handR: [0, 0, 0], handL: [0, 0, 0], face,
        elbowPoleR: dl(turn, 1, -0.3, -0.4), elbowPoleL: dl(turn, -1, -0.3, -0.4), kneePoleR: dl(turn, 0.2, 0, 1), kneePoleL: dl(turn, -0.2, 0, 1) };
    if (F >= 1910) { feetTo(p, k); void walking; } else p.hips = add(p.hips, [0.03 * Math.sin(F * 0.06), 0.02 * Math.sin(F * 0.09), 0]);   // breathing + a weight shift while he waits (O35)
    const J = jug(F, camD); return handsTo(p, k, ...jugHands(J, [1, 0]));
  }
  let p: Pose3, turn = HARU_TURN;
  if (F >= S.HARU_STEP.f0 && F < S.HARU_STEP.f0 + 22) {                                     // row 10: one step forward (walk 1 of 3)
    const w = stepWalk(HARU_W10, F); turn = cheat(mixAng(HARU_W10.heading, HARU_TURN, ramp(F, S.HARU_STEP.f0 + 12, S.HARU_STEP.f0 + 22)), 0.55);   // C7 round 2 K1: walking, his face still to the camera
    p = { hips: w.hips, turn, footR: w.footR, footL: w.footL, lean: [0, 0], handR: [0, 0, 0], handL: [0, 0, 0], face,
      elbowPoleR: dl(turn, 1, -0.2, -0.3), elbowPoleL: dl(turn, -1, -0.2, -0.3), kneePoleR: dl(turn, 0.2, 0, 1), kneePoleL: dl(turn, -0.2, 0, 1) };
    feetTo(p, k);
  } else { p = stance({ at: haruSpot(F), turn, weight: 1, open: 0.14, handR: [0.5, 0.55, 0.05], handL: [-0.5, 0.55, 0.05], face,
    elbowR: dl(turn, 1, -0.2, -0.3), elbowL: dl(turn, -1, -0.2, -0.3) }); p.hips = add(p.hips, [0.03 * Math.sin(F * 0.05), 0.02 * Math.sin(F * 0.09 + 1), 0]); }   // breathing + weight shift (O35)
  p.face = face;
  const breathe = 0.012 * Math.sin(F * 0.05);
  const flex = ramp(F, 751, 756) * (1 - ramp(F, 799, 812)), shake = F >= 764 && F < 797 ? 0.03 * Math.sin(F * 2.1) : 0;
  p.hips = add(p.hips, [0, breathe - 0.08 * flex + shake, 0]);
  p.lean = [0, -0.05 * ramp(F, 700, 712) * (1 - ramp(F, 729, 740))];
  p.head = { tilt: -0.18 * ramp(F, 709, 716) * (1 - ramp(F, 729, 740)), dy: 0 };
  let hR = local(p.hips, turn, 0.5, 0.55, 0.05), hL = local(p.hips, turn, -0.5, 0.55, 0.05);          // hands on hips
  const fin = ramp(F, 624, 630) * (1 - ramp(F, 644, 652)), wide = ramp(F, 655, 664) * (1 - ramp(F, 700, 708)), sky = ramp(F, 706, 714) * (1 - ramp(F, 733, 742));
  hR = lerp3(hR, local(p.hips, turn, 1.0, 1.65, 0.55), fin);                              // C7 round 2 must-fix 2: beside the head, not behind it
  hR = lerp3(hR, local(p.hips, turn, 0.95, 1.55, 0.2), wide); hL = lerp3(hL, local(p.hips, turn, -0.95, 1.55, 0.2), wide);
  hR = lerp3(hR, local(p.hips, turn, 0.95, 2.15, 0.5), sky);
  // row 14: the double-biceps flex (wind-up 5 f, hold 8 f, flex); the collar pops at "flew"
  hR = lerp3(hR, local(p.hips, turn, 0.62, 1.55, -0.05), flex); hL = lerp3(hL, local(p.hips, turn, -0.62, 1.55, -0.05), flex);
  p.handR = hR; p.handL = hL;
  // C7 round 2: hands on hips lie along the default elbow pole (out-down-back) and the elbows flipped as he turned: akimbo poles
  // (out-up-back) at rest, the flex poles (out-up) whenever an arm is raised; blended, never switched
  const up = Math.max(fin, wide, sky, flex);
  p.elbowPoleR = lerp3(dl(turn, 1, 0.5, -0.8), dl(turn, 1, 0.2, -0.2), up); p.elbowPoleL = lerp3(dl(turn, -1, 0.5, -0.8), dl(turn, -1, 0.2, -0.2), up);
  // row 5: the scroll in both hands (rolled at his left hip before and after)
  const sc0 = scroll(F), k5 = ramp(F, 272, 282) * (1 - ramp(F, 378, 390));
  if (k5 > 0) return handsTo(p, k, sc0.b, sc0.a);
  const take = ramp(F, 262, 272) * (1 - ramp(F, 390, 400));                                  // the left hand takes it from the belt and puts it back
  if (take > 0) return handsTo(p, k, null, lerp3(drawnM(p, k, p.handL), sc0.a, take) as M3);
  return p;                                                                                  // both arms free: rows 10-14 act with two hands
}
/** the sweat drop (row 21): slides down Haru's temple */
export function sweat(F: number, camD: V3 = CAMD): { pos: M3; k: number } | null {
  if (F < 1244 || F >= 1290) return null;
  const p = haruPose(F), h = headM(p, HARU.size), t = ramp(F, 1252, 1288), c = toM(camD);
  // C7 review 1 fault 5 / round 2: on the temple on the CAMERA side (the card face is drawn towards the camera), a little to his left
  const tc = norm([c[0] - h[0], 0, c[2] - h[2]]) as M3, rt: M3 = [-tc[2], 0, tc[0]];
  // C7 round 2 must-fix 1: the drop sat 0.26 m from the head centre, inside the drawn head. Now 0.45 m towards the camera (in front of the
  // face layer) at the temple edge, 1.8 x bigger (props7 draws it)
  return { pos: add(add([h[0], h[1] + 0.16 - 0.2 * t, h[2]], sc(tc, 0.45)), sc(rt, 0.2)) as M3, k: ramp(F, 1244, 1252) };
}

// ================= BEK =================
const BEK_TURN = towards(BEK_AT, [CAM_FIX[0], CAM_FIX[2]]) + 0.25;
export function bekSpot(F: number): XZ { return S.inW1(F) ? S.BEK_SPOT : BEK_AT; }
/** the reed (m): a = the tip (lower end), b = the top end; he holds it 0.25 m from the top */
export interface ReedState { a: M3; b: M3 }
const reedFrom = (tip: M3, dir: M3): ReedState => ({ a: tip, b: add(tip, sc(norm(dir), REED.length)) as M3 });
export function reed(F: number, camD: V3 = CAMD): ReedState {
  const at = bekSpot(F), fy = floorY(at[0], at[1]);
  if (!S.inW1(F)) {
    // a staff: tip on the sand at his right, leaning in
    const staffTip: M3 = [at[0] + 0.05, fy, at[1] + 0.32], staff = reedFrom(staffTip, [0.02, 1, -0.08]);
    const stir = ramp(F, 446, 452) * (1 - ramp(F, 492, 500));                              // row 7: big circular stirs, tip IN the sand (0 gap)
    if (stir > 0) { const w = (F - 446) * 0.42, tip: M3 = [at[0] - 0.5 + 0.13 * Math.cos(w), floorY(at[0] - 0.5, at[1]), at[1] + 0.12 * Math.sin(w)];
      const r = reedFrom(tip, [0.34 - 0.1 * Math.cos(w), 0.92, -0.1 * Math.sin(w)]); return lerpReed(staff, r, stir); }
    const pt = ramp(F, 506, 512) * (1 - ramp(F, 532, 540));                                // row 8: points it at Tamu
    if (pt > 0) { const d = norm([TAMU_AT[0] - at[0], 0.15, TAMU_AT[1] - at[1]]); const hand: M3 = [at[0] - 0.05, 0.78, at[1] + 0.25]; return lerpReed(staff, { a: add(hand, sc(d, REED.length - 0.25)) as M3, b: sub(hand, sc(d, 0.25)) as M3 }, pt); }
    const taste = ramp(F, 540, 548) * (1 - ramp(F, 566, 574));                             // row 9: tastes the tip
    if (taste > 0) { const m = bekMouth(F, camD), d = bekTasteDir(F, camD); return lerpReed(staff, { a: m, b: add(m, sc(d, REED.length)) as M3 }, taste); }   // C7 round 2 must-fix 5
    return staff;
  }
  const staffTip: M3 = [at[0] + 0.32, fy, at[1] + 0.05], staff = reedFrom(staffTip, [-0.08, 1, 0.02]);
  const dip = ramp(F, 1770, 1784) * (S.inW2(F) ? 0 : 1);                                    // row 27: into the soup (0 gap at the puddle)
  if (dip > 0) {                                                                           // the tip on the puddle's edge nearest Bek, the reed leaning back to his hands
    const so = soupAt(), dx = at[0] - so[0], dz = at[1] - so[1], dd = Math.hypot(dx, dz), tip: M3 = [so[0] + dx / dd * 0.3, ROAD.rise + 0.014, so[1] + dz / dd * 0.3];
    return lerpReed(staff, reedFrom(tip, [dx / dd * 0.9, 0.42, dz / dd * 0.9]), dip); }
  if (S.inW2(F) && F < 1829) {   // C8 owner: the soup insert (f1810-1828 only; inW2 is true for the rest of the film) shows the reed stirring the puddle (the tip circles IN the water, the reed leans up out of frame)
    const so = soupAt(), w = (F - S.W2[0]) * 0.55, tip: M3 = [so[0] + 0.14 * Math.cos(w), ROAD.rise + 0.012, so[1] + 0.12 * Math.sin(w)];
    return reedFrom(tip, [0.55 - 0.12 * Math.cos(w), 0.8, 0.35 - 0.12 * Math.sin(w)]); }
  if (S.inW2(F)) { const g: M3 = [at[0] + 0.15, ROAD.rise + REED.radius + 0.004, at[1] + 0.25]; return { a: g, b: add(g, [REED.length * 0.98, 0, -0.2]) as M3 }; }   // laid on the road for the bowl
  return staff;
}
const lerpReed = (a: ReedState, b: ReedState, t: number): ReedState => ({ a: lerp3(a.a, b.a, t) as M3, b: lerp3(a.b, b.b, t) as M3 });
const reedGrip = (r: ReedState): M3 => add(r.b, sc(norm(sub(r.a, r.b)), 0.25)) as M3;
/** Bek's DRAWN mouth (his standing pose with the breathing sway), 0.12 m in front of it towards the camera (camD in D) */
const bekStand = (F: number): Pose3 => { const p = bekBase(F); p.hips = add(p.hips, [0.03 * Math.sin(F * 0.055 + 1), 0.02 * Math.sin(F * 0.09 + 2), 0.025 * Math.sin(F * 0.08)]); return p; };
const bekMouth = (F: number, camD: V3): M3 => { const md = drawnMouth(bekStand(F), BEK.size, camD), c = toM(camD), d = norm([c[0] - md[0], c[1] - md[1], c[2] - md[2]]); return add(md, sc(d, 0.2)) as M3; };   // in front of the head ball; props7 draws the reed AFTER the face layer   // in front of the face layer (0.5 m x size), else the face paints over the tip
/** the tasting reed runs from the mouth out to his right, a little towards the camera, and down (in front of the body, never behind it) */
const bekTasteDir = (F: number, camD: V3): M3 => { const p = bekStand(F), r = local([0, 0, 0], p.turn, 1, 0, 0), h = headM(p, BEK.size), c = toM(camD), tc = norm([c[0] - h[0], 0, c[2] - h[2]]);
  return norm([r[0] * 0.6 + tc[0] * 0.35, -0.72, r[2] * 0.6 + tc[2] * 0.35]) as M3; };
export const bekTaste = (F: number) => ramp(F, 540, 548) * (1 - ramp(F, 566, 574));
function bekBase(F: number): Pose3 {
  const at = bekSpot(F), turn = S.inW1(F) ? cheat(towards(at, S.CASTLE.at), 0.6) : BEK_TURN;
  return stance({ at, turn, weight: 1, open: 0.16, lean: [0, -0.04], handR: [0.42, 0.3, 0.12], handL: [-0.42, 0.3, 0.12],
    elbowR: dl(turn, 1, -0.2, -0.3), elbowL: dl(turn, -1, -0.2, -0.3), face: { ...BEK.face, blink: blinkAt(F, blinks(17)) } });
}
const bekFace = (F: number): Face => {
  let f: Face = { ...BEK.face, blink: blinkAt(F, blinks(17)) };
  if (F >= S.B.gasped && F < 150) f = GASP(f);
  if (F >= 345 && F < 372) f = { ...f, eyes: "moon", lid: 0.3, mouth: "wavy" };            // hungry
  if (F >= 386 && F < 446) f = LAUGH(f);
  f = speak(f, F, BEK_WORDS);
  if (F >= 1395 && F < 1445) f = GASP(f);                                                    // the glide
  if (F >= 1596 && F < 1612) f = GASP(f);                                                    // row 25 surprised
  if (F >= 1796 && F < 1812) f = GASP(f);                                                    // row 27 "O O"
  if (F >= S.W2[0]) f = { ...BEK.face, eyes: "moon", lid: 0.6, mouth: "line", blink: Math.max(blinkAt(F, blinks(17)), F >= 1868 && F < 1884 ? Math.sin(Math.PI * (F - 1868) / 16) : 0) };   // rows 28-29: deadpan, one slow blink
  return f;
};
export const BEK7: Actor7 = { id: "bek", k: BEK.size, style: () => BEK.style, at: bekSpot, pose: bekPose };
function bekPose(F: number, camD: V3 = CAMD): Pose3 {
  const k = BEK.size, p = bekBase(F); p.face = bekFace(F);
  const laugh = ramp(F, 384, 392) * (1 - ramp(F, 438, 448));
  p.hips = add(p.hips, [0.03 * Math.sin(F * 0.055 + 1), 0.02 * Math.sin(F * 0.09 + 2) + 0.05 * laugh * Math.sin(F * 1.05), 0.025 * Math.sin(F * 0.08)]);   // breathing + weight shift (O35)
  const pat = S.inW1(F) && !S.inW2(F) ? ramp(F, 1556, 1568) * (1 - ramp(F, 1600, 1610)) : 0;   // C7 round 2: reaches it as it rises (5 cm short while it was a 9 cm lump)
  if (pat > 0) { p.hips = add(p.hips, [0, -0.32 * pat, 0]); p.bend = [0.12 * pat * Math.sin(p.turn), 0.12 * pat * Math.cos(p.turn)]; p.lean = [0.26 * pat * Math.sin(p.turn), 0.26 * pat * Math.cos(p.turn)]; }   // C7 round 2: leans in to the low castle (the hand stopped 5 cm short)
  p.handR = local(p.hips, p.turn, 0.42, 0.3, 0.12); p.handL = local(p.hips, p.turn, -0.42, 0.3, 0.12);
  const belly = ramp(F, 345, 352) * (1 - ramp(F, 368, 376));
  if (belly > 0) p.handL = lerp3(p.handL, local(p.hips, p.turn, -0.1 + 0.1 * Math.cos(F * 0.5), 0.55 + 0.08 * Math.sin(F * 0.5), 0.42), belly);
  if (laugh > 0) { const tm = toD([TAMU_AT[0], 1.0, TAMU_AT[1]]), dir = norm([tm[0] - p.hips[0], 0, tm[2] - p.hips[2]]); p.handL = lerp3(p.handL, add(add(p.hips, sc(dir, 0.9)), [0, 0.8, 0]), laugh); }
  const b = bowl(F);
  if (b.holder === "bek") return handsTo(p, k, ...bowlHands(b, p.turn));
  const r = reed(F, camD);
  if (pat > 0) {                                                                             // row 25: the left hand pats the castle top, the right keeps the reed
    const c = S.CASTLE, top: M3 = [c.at[0], floorY(c.at[0], c.at[1]) + c.h * S.castle(F).k + 0.03 * Math.abs(Math.sin(F * 0.5)), c.at[1]];
    return handsTo(p, k, reedGrip(r), lerp3(drawnM(p, k, p.handL), top, pat) as M3, true);   // C7 round 2: fixed sides (the swap rule traded the hands at f1557)
  }
  if (S.inW2(F)) { p.handR = local(p.hips, p.turn, 0.3, 0.55, 0.3); p.handL = local(p.hips, p.turn, -0.3, 0.55, 0.3); return p; }   // ready for the bowl
  const tk = bekTaste(F);                                                                   // row 9: the hand slides up the reed to 0.3 m from the tip (further, the reach pulled his body and the mouth off the tip)
  return handsTo(p, k, tk > 0 ? lerp3(reedGrip(r), add(r.a, sc(norm(sub(r.b, r.a)), 0.3)), tk) as M3 : reedGrip(r), null);
}

// ================= the donkey =================
const DK_HEAD_C7 = Math.PI;               // rows 1-30: faces -z (C8 R1: its new mark on the open -z side)
export function donkeyPose7(F: number): DonkeyPose {
  const fin = S.inW2(F), at = fin ? S.DONKEY_FINAL : S.DONKEY_C7, heading = fin ? -Math.PI / 2 : DK_HEAD_C7, y0 = groundD(at);
  const hit = F >= S.B.hit && F < 870, sit = fin ? 0 : ramp(F, 1099, 1112);
  const ears: [number, number] = hit ? [-0.7, -0.75] : [0.12 + 0.08 * Math.sin(F * 0.05), -0.18 + 0.1 * Math.sin(F * 0.037 + 1)];
  const jolt = F >= S.B.hit && F < S.B.hit + 8 ? -0.25 * Math.sin(Math.PI * (F - S.B.hit) / 8) : 0;
  const drink = fin ? ramp(F, 1996, 2006) : 0;
  const roll = F >= 525 && F < 547 ? Math.sin(Math.PI * (F - 525) / 22) : F >= 821 && F < 834 ? Math.sin(Math.PI * (F - 821) / 13) : 0;   // row 8 (+3 f); C8 owner: again in its own close-up after the stare
  let blink = blinkAt(F, blinks(7)); if (F >= 816 && F < 822) blink = 0.45;                  // the flat stare (C8: 6 f, then the eye-roll f821-833)
  if (sit > 0.5 && !fin) blink = Math.max(blink, 0.35); if (drink > 0.5) blink = 0.6;
  return { at: [m2D(at[0]), y0, m2D(at[1])], heading, sit, ears, tail: 0.25 * Math.sin(F * 0.09), roll,
    head: { turn: 0.2 * Math.sin(F * 0.013), nod: 0.04 * Math.sin(F * 0.07) + jolt + 0.55 * drink + 0.02 * Math.sin(F * 0.4) * drink }, blink };
}
/** the collar: on Haru's shoulders (part of his style) until "flew", an arc to the donkey's head ("hit" +-1 f), then round its neck */
export function collar(F: number, camD: V3 = CAMD): { C: M3; up: M3 } | null {
  if (F < S.B.flew || S.inW2(F)) return null;
  const d = donkeyPose7(F), hd = toM(donkeyHead(d, camD).head);
  const neck: M3 = [hd[0], hd[1] - 0.24, hd[2] + 0.18];
  if (F < S.B.hit) { const hp = haruPose(S.B.flew), sh = headM(hp, HARU.size), a: M3 = [sh[0], sh[1] - 0.45, sh[2]];
    // O66 F1: it was off screen until the last frame (one-frame flash in the donkey close-up). Now it reaches an entry point inside the
    // close-up's frame (up and to the side of the donkey's head) at f807 and is seen flying the last 8 frames down onto the head
    const E: M3 = [hd[0] + 0.75, hd[1] + 0.85, hd[2] - 0.1], tgt: M3 = [hd[0], hd[1] + 0.22, hd[2]], mid = 807;
    if (F < mid) { const t = (F - S.B.flew) / (mid - S.B.flew); return { C: S.arc(a, E, t, 1.2), up: norm([Math.sin(t * 6), 1, Math.cos(t * 5)]) as M3 }; }
    const t = (F - mid) / (S.B.hit - mid); return { C: S.arc(E, tgt, t, 0.25), up: norm([0.35 * (1 - t), 1, 0.25 * (1 - t)]) as M3 }; }
  if (F < S.B.hit + 5) {   // O70 owner: slides down the SIDE of the head (camera side) onto the neck over 4 frames, never behind the head
    const t = (F - S.B.hit) / 5, cam = toM(camD), tc = norm([cam[0] - hd[0], 0, cam[2] - hd[2]]) as M3, sd: M3 = [-tc[2], 0, tc[0]];
    const top: M3 = [hd[0], hd[1] + 0.22, hd[2]], side: M3 = [hd[0] + sd[0] * 0.34 - tc[0] * 0.04, hd[1] - 0.06, hd[2] + sd[2] * 0.34 - tc[2] * 0.04];
    const q = (a: number, b: number, c: number) => (1 - t) * (1 - t) * a + 2 * (1 - t) * t * b + t * t * c;
    return { C: [q(top[0], side[0], neck[0]), q(top[1], side[1], neck[1]), q(top[2], side[2], neck[2])], up: norm([sd[0] * 0.6 * (1 - t), 1, sd[2] * 0.6 * (1 - t)]) as M3 }; }
  return { C: neck, up: [0.15, 1, 0] };
}
/** the tiny plain flag (no emblem): in the donkey's mouth, tossed onto the mound top ("top" +-1 f), knocked off by the glide */
export function flag(F: number, camD: V3 = CAMD): { base: M3; up: M3 } | null {
  if (S.inW2(F)) return null;
  const d = donkeyPose7(F), mz = toM(donkeyHead(d, camD).muzzle);
  const mAt = S.mound(S.B.top), top: M3 = [mAt.x, ROAD.rise + mAt.ry, 0];
  if (F < 1062) return { base: [mz[0] + 0.09, mz[1] - 0.05, mz[2]], up: norm([1, 0.3, -0.15]) as M3 };   // O67 F8: out of the mouth corner, sideways, clear of the face
  if (F < S.B.top) { const t = (F - 1062) / (S.B.top - 1062); return { base: S.arc([mz[0], mz[1], mz[2]], top, t, 0.8), up: norm([Math.sin(t * 6), 1, 0]) as M3 }; }
  const knock = 1409, mm = S.mound(F);
  if (F < knock) return { base: [top[0], ROAD.rise + mm.ry - 0.02, 0], up: [0, 1, 0] };
  const land: M3 = [-4.6, ROAD.rise + 0.012, 2.05];
  if (F < knock + 14) { const t = (F - knock) / 14; return { base: S.arc([top[0], ROAD.rise + 0.05, 0], land, t, 0.9), up: norm([Math.cos(t * 5), Math.sin(t * 5), 0.3]) as M3 }; }
  return { base: land, up: [0.99, 0.0, 0.12] };   // lying flat on the sand
}

// ---------- C7 review 1 fault 2: one-frame pops. A pose is eased over +-6 frames (triangle weights) ONLY where the raw pose
// jumps inside that window (see drawnJ); everywhere else the raw pose is returned, so
// contacts, planted feet and the laugh shake stay exact. Never eased across a hidden window (the re-dress) or the snap.
const EASE = 6, segOf = (F: number) => (F < S.W1[0] ? 0 : F < S.W2[0] ? 1 : 2);
const avg = (vals: unknown[], w: number[], ctr: unknown, angle = false): unknown => {
  if (typeof ctr === "number") { if (vals.some((v) => typeof v !== "number")) return ctr; let s = 0, t = 0;
    vals.forEach((v, i) => { let x = v as number; if (angle) x = ctr + Math.atan2(Math.sin(x - ctr), Math.cos(x - ctr)); s += x * w[i]; t += w[i]; }); return s / t; }
  if (Array.isArray(ctr)) { if (!vals.every((v) => Array.isArray(v) && v.length === ctr.length && v.every((q) => typeof q === "number"))) return ctr;
    const W = w.reduce((x, y) => x + y, 0); return (ctr as number[]).map((_, j) => { let acc = 0; vals.forEach((v, i) => { acc += (v as number[])[j] * w[i]; }); return acc / W; }); }
  if (ctr && typeof ctr === "object") { const o: Record<string, unknown> = {}; for (const key of Object.keys(ctr)) {
    if (key === "face" || key === "rubber") { o[key] = (ctr as any)[key]; continue; }
    o[key] = avg(vals.map((v) => (v && typeof v === "object" ? (v as any)[key] : undefined)), w, (ctr as any)[key], key === "turn" || key === "heading"); } return o; }
  return ctr;
};
/** C7 round 2: pops are found on the DRAWN joints (elbows and knees flip through their pole vectors, which the pose's own
 * numbers do not show): a joint that moves more than 0.8 of the check's limit (0.20 m, 0.30 m for legs) in one frame */
const JN = ["head", "elbowR", "elbowL", "handR", "handL", "shoulderR", "shoulderL", "kneeR", "kneeL", "ankleR", "ankleL", "toeR", "toeL"] as const;
const drawnJ = (p: Pose3, k: number): M3[] => { const jt = solvePose(p, TOCAM) as any; return JN.map((n) => drawnM(p, k, [jt[n].x, jt[n].y, jt[n].z])); };
const inWin = (F: number, f: number) => segOf(f) === segOf(F) && (F < S.B.snapped) === (f < S.B.snapped);
/** where a pop lies within +-EASE frames: "arms" (upper body only) or "legs" (feet are eased too); the checks skip contacts there */
export const EASING = new Map<string, (F: number) => boolean>();
const eased = (a: Actor7): Actor7 => {
  const raw = new Map<number, { p: Pose3; j: M3[]; jt: any }>();
  const R = (f: number) => { let v = raw.get(f); if (!v) { const p = a.pose(f), jt = solvePose(p, TOCAM); v = { p, j: drawnJ(p, a.k), jt }; raw.set(f, v); if (raw.size > 96) raw.delete(raw.keys().next().value as number); } return v; };
  const popAt = new Map<number, 0 | 1 | 2>();
  const stepPop = (f: number): 0 | 1 | 2 => { let v = popAt.get(f); if (v !== undefined) return v; v = 0;
    const A = R(f).j, B = R(f - 1).j; JN.forEach((n, i) => { const d = Math.hypot(A[i][0] - B[i][0], A[i][1] - B[i][1], A[i][2] - B[i][2]), leg = /knee|ankle|toe/.test(n);
      if (d > (leg ? 1.0 * 0.30 : 0.8 * 0.20)) v = leg ? 2 : Math.max(v!, 1) as 1 | 2; });   // C7 round 2 must-fix 6: legs trigger on REAL pops only (a walk's 23-24 cm knee step tripped 0.8 x and the averaged feet skated)
    popAt.set(f, v); return v; };
  const popNear = (F: number): 0 | 1 | 2 => { let m: 0 | 1 | 2 = 0; for (let f = F - EASE + 1; f <= F + EASE; f++) if (inWin(F, f) && inWin(F, f - 1)) { const v = stepPop(f); if (v > m) m = v; } return m; };
  EASING.set(a.id, (F) => popNear(F) > 0);
  return { ...a, pose: (F: number, camD?: V3) => {
    const kind = popNear(F); if (!kind) return a.pose(F, camD);
    const fs: number[] = [], w: number[] = [];
    for (let d = -EASE; d <= EASE; d++) { const f = F + d; if (d === 0 || !inWin(F, f)) continue; fs.push(f); w.push(EASE + 1 - Math.abs(d)); }
    const vals = fs.map((f) => (camD ? a.pose(f, camD) : R(f).p));
    const ctr = a.pose(F, camD);                           // last call: HAND_TARGETS hold the centre frame's contacts (checks.ts)
    const out = avg([...vals, ctr], [...w, EASE + 1], ctr) as Pose3;
    if (kind === 1) { out.footR = ctr.footR; out.footL = ctr.footL; }   // an arm pop: the planted feet stay exactly where they are
    else { out.footR = { ...out.footR, p: [out.footR.p[0], ctr.footR.p[1], out.footR.p[2]], toe: ctr.footR.toe }; out.footL = { ...out.footL, p: [out.footL.p[0], ctr.footL.p[1], out.footL.p[2]], toe: ctr.footL.toe }; }   // a leg pop: eased along the ground, never lifted, the toe as drawn
    return out;
  } };
};
// ================= C10 owner (2026-12-24): row 12 as planned - "the haulers behind him shuffle in (2 f apart)" =================
/** three background haulers (the N-crowd designs) who shuffle in behind Haru on "And then even more men!" (f655+) and stay through the flex (to f799).
 *  They exist only inside shot S5 (film f585-800, story = film there): before f655 they wait outside the frame, at the cut (f800) they are no longer drawn.
 *  They stand 2-3 m behind him, so they can never cover his head or raised hands; two at his right, one at his left (screen). */
export const HARU_CROWD_WIN: [number, number] = [585, 800];
const HC_CAM: XZ = [3.5, -0.3];   // shot S5's camera (camera8.ts), so their cards face it
const HC: { id: string; design: number; from: XZ; to: XZ; f0: number; show: number }[] = [
  // two shuffle in from the left edge of the frame (screen left = world +x) ...
  { id: "hc0", design: 0, from: [4.70, 4.60], to: [2.45, 4.35], f0: 642, show: 585 },
  { id: "hc2", design: 2, from: [4.50, 3.95], to: [2.15, 3.80], f0: 645, show: 585 },
  // ... and one steps out from behind Haru (hidden behind his body on the camera line until he moves: drawn from his first step).
  //   A fourth was tried and stood hidden behind Haru or behind hc1 the whole time, so it was left out.
  { id: "hc1", design: 1, from: [1.10, 3.50], to: [-0.45, 3.45], f0: 648, show: 648 },
];
function haruCrowdActor(h: (typeof HC)[number], order: number): Actor7 {
  const steps = Math.hypot(h.to[0] - h.from[0], h.to[1] - h.from[1]) > 1.5 ? 5 : 3, st = EXTRA_STYLES[h.design], k = st.size ?? 1, base = EXTRA_FACES[h.design], plan = stepPlan(h.from, h.to, h.f0, steps), seed = 40 + order;
  const end = h.f0 + steps * 11 + 2, at = (F: number): XZ => (F < h.f0 ? h.from : F >= end ? h.to : (() => { const w = stepWalk(plan, F).hips; return [w[0] * D_SCALE, w[2] * D_SCALE] as XZ; })());
  const face = (F: number): Face => { const f: Face = { ...base, blink: blinkAt(F, blinks(seed)) }; return F >= h.f0 + 20 ? HAPPY(f) : f; };
  const pose = (F: number): Pose3 => {
    const fc = face(F), tc = towards(at(F), HC_CAM);
    if (F >= h.f0 && F < end) {                                                             // the shuffle in: four short steps, the card turned half to the camera
      const w = stepWalk(plan, F), turn = mixAng(plan.heading, tc, 0.5);
      const p: Pose3 = { hips: w.hips, turn, footR: w.footR, footL: w.footL, lean: [0, 0.04 * w.env], handR: [0, 0, 0], handL: [0, 0, 0], face: fc,
        elbowPoleR: dl(turn, 1, -0.3, -0.4), elbowPoleL: dl(turn, -1, -0.3, -0.4), kneePoleR: dl(turn, 0.2, 0, 1), kneePoleL: dl(turn, -0.2, 0, 1) };
      feetTo(p, k); p.handR = local(p.hips, turn, 0.4, 0.42, 0.1); p.handL = local(p.hips, turn, -0.4, 0.42, 0.1); return p;
    }
    const p = stance({ at: at(F), turn: tc, weight: 1, open: 0.1, handR: [0.4, 0.42, 0.2], handL: [-0.4, 0.42, 0.2], face: fc,
      elbowR: dl(tc, 1, -0.2, -0.3), elbowL: dl(tc, -1, -0.2, -0.3) });
    p.hips = add(p.hips, [0.03 * Math.sin(F * 0.07 + order), 0.02 * Math.sin(F * 0.11 + order), 0]);   // breathing + a weight shift (O35)
    const cheer = ramp(F, end - 4, end + 4) * (1 - ramp(F, 740, 748)) * 0.6 + ramp(F, 751 + order, 757 + order);   // arms up with Haru: a small cheer, then fists up on the flex
    const bob = 0.06 * Math.sin(F * 0.5 + order * 1.3);
    p.handR = lerp3(local(p.hips, tc, 0.4, 0.42, 0.2), local(p.hips, tc, 0.42, 1.55 + bob, 0.15), cheer);
    p.handL = lerp3(local(p.hips, tc, -0.4, 0.42, 0.2), local(p.hips, tc, -0.42, 1.55 - bob, 0.15), cheer);
    if (cheer > 0) { p.elbowPoleR = dl(tc, 1, -0.3, -0.3); p.elbowPoleL = dl(tc, -1, -0.3, -0.3); }
    return p;
  };
  return { id: h.id, k, style: () => st, at, pose };
}
export const HARU_CROWD7: Actor7[] = HC.map((h, i) => haruCrowdActor(h, i));
const HC_SHOW = new Map(HC.map((h) => [h.id, h.show]));
/** the actors drawn at story frame Fs (the row-12 haulers only inside shot S5) */
export const actorsAt = (Fs: number): Actor7[] => (Fs >= HARU_CROWD_WIN[0] && Fs < HARU_CROWD_WIN[1] ? [...ACTORS7, ...HARU_CROWD7_E.filter((a) => Fs >= (HC_SHOW.get(a.id) ?? 0))] : ACTORS7);
export const ACTORS7_RAW: Actor7[] = [TAMU7, HARU7, BEK7, ...CROWD7];
export const ACTORS7: Actor7[] = ACTORS7_RAW.map(eased);
export const HARU_CROWD7_E: Actor7[] = HARU_CROWD7.map(eased);
void CREW_AT; void floorD; void BACK_TURN;

/** row 27: the soup puddle sits where the over-poured stream lands (the jug lip at f1790), so the stream always hits it */
let _soup: XZ | null = null;
export const soupAt = (): XZ => { if (!_soup) { const l = jugLip(jug(1790)); _soup = [l[0], l[2] - 0.04]; } return _soup; };
