// Crow court · RIG, THE BOY. The approved cast engine draws him; this file adds what the film needs: a headwrap tail and a cloth that trail
// behind the movement, and the swap: a painted head, headwrap, tail, tunic, sash or pouch takes the place of the flat one on the same joints.
// Eyes, brows and mouth stay drawn by the engine; arms and legs stay its curves.
import * as THREE from "three";
import { TAMU2 } from "../cast/cast_dt";
import { buildCharacter, disposeCharacter } from "../cast/kitc/build";
import { clothStrip, blobPair } from "../cast/kitc/hats";
import { applySiteLight } from "../cast/kitc/paint";
import type { Joints, Pose3, V3 } from "../cast/kitc/skeleton";
import { cardMat, paintedTex, ribbon } from "./puppet";

/** drag of a loose cloth: direction it streams in at its root and at its tip (rad, 0 = hangs down, + = towards screen right, PI = straight up) */
export interface Drag { root: number; tip: number; wave?: number }
export interface BoyPose extends Pose3 { tail: Drag; cloth?: Drag & { hand: "R" | "L" } | null }
const S = TAMU2.style, HAT = S.hat as Extract<NonNullable<typeof S.hat>, { t: "headwrap" }>, GOLD = HAT.color, GOLD_D = HAT.dark;
/** the approved style without the jug (his gold polishing cloth takes its place) and without the engine's own tail (ours trails) */
export const BOY_STYLE: typeof S = { ...S, jugR: undefined, hat: { ...HAT, tail: 0 } };

/** points of a cloth that leaves k and bends from the root direction to the tip direction */
const stream = (k: THREE.Vector3, right: THREE.Vector3, up: THREE.Vector3, d: Drag, len: number, off = 0): V3[] => { const p = k.clone(), out: V3[] = [[p.x, p.y, p.z]], n = 5; for (let i = 1; i <= n; i++) { const t = i / n, a = d.root + (d.tip - d.root) * Math.pow(t, 0.8) + off + (d.wave ?? 0) * Math.sin(t * 5.2 + off * 6); p.addScaledVector(right, (Math.sin(a) * len) / n).addScaledVector(up, (-Math.cos(a) * len) / n); out.push([p.x, p.y, p.z]); } return out; };

/** sizes in D (head width = 1) of the painted parts' boxes; pivot = fraction of the box, x from the left, y from the top. The parts guide prints them. */
export const BOY_PARTS = {
  head: { w: 1.2, h: 1.12, pivot: [0.5, 0.5] }, headwrap: { w: 1.5, h: 1.15, pivot: [0.5, 0.78] }, tail: { w: 0.42, h: 1.3, pivot: [0.5, 0.04] },
  tunic: { w: 1.1, h: 1.36, pivot: [0.5, 0.95] }, sash: { w: 0.42, h: 0.75, pivot: [0.5, 0.06] }, pouch: { w: 0.42, h: 0.42, pivot: [0.5, 0.1] },
} as const;

export const buildBoy = (pose: BoyPose, env: { cam: V3; light: V3; color: string; ambient: string; ground?: number; shadow?: number; night?: boolean }) => {
  const has = (k: keyof typeof BOY_PARTS) => paintedTex("boy", k), style = { ...BOY_STYLE, ...(has("sash") ? { sashKnot: undefined } : {}) };
  const ch = buildCharacter(pose, style, { cam: env.cam, light: env.light, ground: env.ground ?? 0, shadowStrength: env.shadow ?? 0 }), J = ch.userData.joints as Joints, toCam = ch.userData.toCam as THREE.Vector3, kc = ch.userData.kc as number, headAt = ch.userData.headAt as THREE.Vector3;
  const kill: (() => void)[] = [], up = new THREE.Vector3(0, 1, 0).addScaledVector(toCam, -toCam.y).normalize(), right = new THREE.Vector3().crossVectors(up, toCam).normalize();
  const free = (o: THREE.Object3D) => { o.traverse((m) => { const q = m as THREE.Mesh; if (q.isMesh) kill.push(() => { q.geometry.dispose(); (q.material as THREE.Material).dispose(); }); }); };
  const hy = J.headAxis.clone().addScaledVector(toCam, -J.headAxis.dot(toCam)).normalize(), hx = new THREE.Vector3().crossVectors(hy, toCam);
  // the headwrap is a card like the head: it faces the camera from any height, so a low camera never looks into its hollow side
  { const h = ch.getObjectByName("head")!, az = (pose.head?.turn ?? pose.turn) - Math.atan2(toCam.x, toCam.z); h.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(hx, hy, toCam)).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), az)); }
  const near = new THREE.Vector3(...env.cam).distanceTo(headAt), at1 = (off: number) => 1 - off / near;   // a card moved towards the camera shrinks by this, so it keeps its size in the picture
  // knot at the side of the headwrap (image right) and its two tails
  const knot = headAt.clone().addScaledVector(hx, 0.485 * kc).addScaledVector(hy, (0.19 + (pose.head?.hatY ?? 0)) * kc).addScaledVector(toCam, 0.2);
  if (has("tail")) { const pts = stream(knot, right, up, pose.tail, 1.2).map((p) => new THREE.Vector3(...p)), r = ribbon(pts, () => BOY_PARTS.tail.w / 2, toCam, cardMat(has("tail")!)); r.renderOrder = 4; ch.add(r); free(r); }
  else { for (const [len, off, w] of [[1.0, 0.16, 0.105], [0.78, -0.2, 0.09]]) { const o = clothStrip(stream(knot, right, up, pose.tail, len, off), (t) => w * Math.pow(Math.sin(Math.PI * Math.min(1, 0.22 + 0.74 * t)), 0.8), 0.03, toCam, GOLD, GOLD_D, env.light); ch.add(o); free(o); } ch.add(blobPair([knot.x, knot.y, knot.z], [0.075, 0.08, 0.07], GOLD, env.light)); }
  if (pose.cloth) { const h = pose.cloth.hand === "R" ? J.handR : J.handL, o = clothStrip(stream(h.clone().addScaledVector(toCam, 0.05), right, up, pose.cloth, 0.62), (t) => 0.07 + 0.13 * t, 0.024, toCam, "#F6C544", "#C98A1C", env.light); ch.add(o); free(o); }
  // thin sun edge on his upper left (style guide); painted parts bring their own
  const glow = () => new THREE.MeshBasicMaterial({ color: env.night ? "#9fb4f5" : "#FFE3AE", transparent: true, opacity: 0.85, toneMapped: false, side: THREE.DoubleSide, depthWrite: false });
  if (!has("head")) { const m = new THREE.Mesh(new THREE.RingGeometry(0.448, 0.474, 40, 1, 2.75, 1.0), glow()); m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(hx, hy, toCam)); m.scale.set(kc * at1(0.51), kc * 0.93 * at1(0.51), 1); m.position.copy(headAt).addScaledVector(toCam, 0.51); m.renderOrder = 4; ch.add(m); free(m); }
  if (!has("tunic")) { const q = [0.3, 0.5, 0.7, 0.9].map((s) => { const f = J.spine(s / 1.28), l = new THREE.Vector3().crossVectors(f.tan, toCam).normalize(); return f.p.clone().addScaledVector(l, -(0.355 - 0.075 * s) * (style.width ?? 1) * 0.93).addScaledVector(toCam, 0.3); }), r = ribbon(q, (t) => 0.014 * Math.sin(Math.PI * (0.08 + 0.84 * t)), toCam, glow()); r.renderOrder = 3.3; ch.add(r); free(r); }
  // ---- painted parts, same joints ----
  const card = (k: keyof typeof BOY_PARTS, at: THREE.Vector3, x: THREE.Vector3, y: THREE.Vector3, s: number, order: number) => { const b = BOY_PARTS[k], m = new THREE.Mesh(new THREE.PlaneGeometry(b.w * s, b.h * s), cardMat(has(k)!)); m.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, toCam)); m.position.copy(at).addScaledVector(x, (0.5 - b.pivot[0]) * b.w * s).addScaledVector(y, (b.pivot[1] - 0.5) * b.h * s); m.renderOrder = order; ch.add(m); free(m); };
  const hide = (n: string) => ch.traverse((o) => { if (o.name === n) o.visible = false; });
  if (has("tunic")) { hide("torso"); const q = [-0.05, 0.3, 0.62, 0.95, 1.31].map((s) => J.spine(s / 1.28).p.clone().addScaledVector(toCam, 0.02)); q[0] = J.spine(0).p.clone().addScaledVector(J.spine(0).tan, -0.05); const r = ribbon(q, () => BOY_PARTS.tunic.w / 2, toCam, cardMat(has("tunic")!)); r.renderOrder = 3.2; ch.add(r); free(r); }
  if (has("head")) { hide("headball"); card("head", headAt.clone().addScaledVector(toCam, 0.5), hx, hy, kc * at1(0.5), 4.2); }
  if (has("headwrap")) { hide("headwrap"); card("headwrap", headAt.clone().addScaledVector(toCam, 0.53).addScaledVector(hy, (0.17 + (pose.head?.hatY ?? 0)) * kc * at1(0.53)), hx, hy, kc * at1(0.53), 4.3); }
  const bean = (s: number, a: number) => { const f = J.spine(s / 1.28), e1 = J.front.clone().addScaledVector(f.tan, -J.front.dot(f.tan)).normalize(), e2 = new THREE.Vector3().crossVectors(f.tan, e1); return f.p.clone().addScaledVector(e1, Math.cos(a) * 0.38).addScaledVector(e2, Math.sin(a) * 0.38); };
  if (has("sash")) { const f = pose.coat ?? 0, d: Drag = { root: -0.2 - 1.6 * Math.abs(f), tip: -0.1 - 2.4 * Math.abs(f) }, r = ribbon(stream(bean(0.35, -0.95).addScaledVector(toCam, 0.05), right, up, d, 0.6).map((p) => new THREE.Vector3(...p)), () => BOY_PARTS.sash.w / 2, toCam, cardMat(has("sash")!)); r.renderOrder = 3.4; ch.add(r); free(r); }
  if (has("pouch")) { const t = J.spine(0.3).tan, y = t.clone().addScaledVector(toCam, -t.dot(toCam)).normalize(); card("pouch", bean(0.42, 0.62).addScaledVector(toCam, 0.06), new THREE.Vector3().crossVectors(y, toCam), y, 1, 3.5); }
  applySiteLight(ch, { color: env.color, ambient: env.ambient });
  return { group: ch, joints: J, dispose: () => { disposeCharacter(ch); kill.forEach((f) => f()); } };
};
