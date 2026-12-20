// silly-science-1 · THE DONKEY (new: the kit has no animals). Same card language as the kit's people:
//   ink stick legs of the kit's stroke weight with a dark ball hoof (the hand ball), a painted body that turns with the heading,
//   a HEAD THAT ALWAYS FACES THE CAMERA with two flat half-moon eyes (sheet §1 "it never turns"), ears and tail as ink-edged shapes.
// The pose is a pure function of the frame (acting.ts); this file only draws it. Units: D (the characters' group).
import * as THREE from "three";
import { paintMat, inkMat, INK, HAND_INK, stripesTex } from "../../kit/character/paint";
import { DIM, type V3 } from "../../kit/character/skeleton";
import { DONKEY_STYLE as S } from "./cast";

export interface DonkeyPose {
  at: V3;                 // ground point under the middle of the body (D); y = the floor
  heading: number;        // rad, 0 = faces +z (same convention as Pose3.turn)
  /** 0 = standing, 1 = sitting on its haunches (the "it had seen enough" gag) */
  sit?: number;
  /** head: turn left/right (rad), nod (rad, + = down) */
  head?: { turn?: number; nod?: number };
  ears?: [number, number];  // rad, + = forward; 0 = up
  tail?: number;            // rad sideways swing
  /** eyes: 0 = calm half moons, 1 = rolled up (the eye-roll gag) */
  roll?: number;
  blink?: number;
  /** leg phase for a walk (rad); undefined = standing square */
  gait?: number;
}

/** sizes in D (1 D = 0.5 m): shoulder about 1.9 D = 0.95 m, body 2.3 D long */
export const DONKEY_DIM = { len: 2.3, r: 0.52, hip: 1.22, leg: 1.22, neck: 0.8, headR: 0.5, muzzle: 0.34, ear: 0.66 };   // C6: plumper body, shorter legs, bigger head (line-up still 1 read as a disc on stilts)

const geoCache = new Map<string, THREE.BufferGeometry>();
const once = (k: string, f: () => THREE.BufferGeometry) => { let g = geoCache.get(k); if (!g) { g = f(); geoCache.set(k, g); } return g; };
const matCache = new Map<string, THREE.Material>();
const mat = (k: string, f: () => THREE.Material) => { let m = matCache.get(k); if (!m) { m = f(); matCache.set(k, m); } return m; };

/** eye canvas: two half moons, or rolled-up eyes (a white ring with the pupil at the top) */
const eyeTex = (roll: number, blink: number) => {
  const c = document.createElement("canvas"); c.width = 256; c.height = 128; const g = c.getContext("2d")!;
  for (const cx of [72, 184]) {
    g.save(); g.translate(cx, 64); g.scale(1, Math.max(0.08, 1 - blink));
    if (roll > 0.5) { g.fillStyle = "#FFFDF8"; g.beginPath(); g.arc(0, 0, 30, 0, Math.PI * 2); g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke();
      g.fillStyle = INK; g.beginPath(); g.arc(0, -16, 12, 0, Math.PI * 2); g.fill(); }
    else { g.fillStyle = INK; g.beginPath(); g.ellipse(0, 6, 26, 18, 0, Math.PI, 0, false); g.closePath(); g.fill(); }
    g.restore();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
};

const stroke = (g: THREE.Group, pts: THREE.Vector3[], r: number, m: THREE.Material) => {
  const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, "centripetal"), 20, r, 8, false);
  g.add(new THREE.Mesh(geo, m));
  const ball = once("ball", () => new THREE.SphereGeometry(1, 12, 8));
  for (const p of [pts[0], pts[pts.length - 1]]) { const b = new THREE.Mesh(ball, m); b.position.copy(p); b.scale.setScalar(r); g.add(b); }
};

/** a painted ellipsoid with a back-face ink shell (the kit's outline trick) */
const blob = (g: THREE.Object3D, color: string, light: V3, pos: V3, scale: V3, ink = 0.045, map?: THREE.Texture) => {
  const ball = once("ballF", () => new THREE.SphereGeometry(1, 32, 20));
  const m = new THREE.Mesh(ball, map ? paintMat({ map, shade: [0.72, 0.62, 0.8], bright: 0.04, rim: 0.12, paint: 0.6, light })
    : mat(`p|${color}|${light}`, () => paintMat({ color, shade: [0.72, 0.62, 0.8], bright: 0.04, rim: 0.12, paint: 0.6, light })));
  m.position.set(...pos); m.scale.set(...scale); g.add(m);
  const h = new THREE.Mesh(ball, mat("inkB", () => inkMat(INK, THREE.BackSide))); h.position.set(...pos); h.scale.set(scale[0] + ink, scale[1] + ink, scale[2] + ink); g.add(h);
  return m;
};

export function buildDonkey(p: DonkeyPose, env: { cam: V3; light: V3 }): THREE.Group {
  const D = DONKEY_DIM, root = new THREE.Group(), sit = p.sit ?? 0;
  root.position.set(...p.at); root.rotation.y = p.heading;         // body frame: +z = forward (the face end), +x = its left
  const body = new THREE.Group(); root.add(body);
  // sitting: the body pitches back about its hind hip (rump down, chest up)
  const hipZ = -D.len / 2 + 0.25;
  body.position.set(0, 0, hipZ); body.rotation.x = -0.62 * sit; body.translateZ(-hipZ); body.position.y -= 0.55 * sit;
  const ink = mat("ink", () => inkMat(INK)), hoof = mat("hoof", () => inkMat(HAND_INK));
  // torso: a long bean; belly lighter (a second, lower blob); the striped blanket on the back
  blob(body, S.body, env.light, [0, D.hip + 0.05, 0], [D.r, D.r * 1.08, D.len / 2]);
  blob(body, S.belly, env.light, [0, D.hip - 0.12, 0.05], [D.r * 0.82, D.r * 0.6, D.len / 2 * 0.82], 0.0);
  const bl = blob(body, S.blanketA, env.light, [0, D.hip + 0.1, 0.05], [D.r * 1.07, D.r * 1.08, 0.58], 0.04,
    stripesTex(S.blanketA, S.blanketB, 0.6));
  bl.rotation.y = Math.PI / 2;                                    // stripes run across the back
  // legs: four ink sticks from the body to a ball hoof, knees slightly bent; a walk swings them in diagonal pairs
  const legs: [number, number, number][] = [[0.24, D.len / 2 - 0.35, 0], [-0.24, D.len / 2 - 0.35, Math.PI], [0.24, -D.len / 2 + 0.3, Math.PI], [-0.24, -D.len / 2 + 0.3, 0]];
  legs.forEach(([x, z, ph], i) => {
    const sw = p.gait === undefined ? 0 : 0.28 * Math.sin(p.gait + ph), lift = p.gait === undefined ? 0 : 0.12 * Math.max(0, Math.sin(p.gait + ph));
    const hind = i >= 2, fold = hind ? sit : 0;
    const top = new THREE.Vector3(x, D.hip - 0.2, z), foot = new THREE.Vector3(x * 1.1, 0.08 + lift, z + sw + (hind ? 0.55 * fold : 0));
    if (hind && fold > 0) foot.y = 0.08;                          // folded hind legs stay on the ground
    const knee = top.clone().lerp(foot, 0.5).add(new THREE.Vector3(0, 0, hind ? -0.1 - 0.35 * fold : 0.08));
    const L = new THREE.Group(); body.add(L);
    // legs are drawn in ROOT space so the hooves stay on the floor while the body pitches
    const inv = new THREE.Matrix4().makeRotationX(0.62 * sit);
    const pts = hind && fold > 0 ? [top, knee, foot] : [top, knee, foot].map((v) => v.clone().applyMatrix4(inv).add(new THREE.Vector3(0, 0.55 * sit * 0, 0)));
    stroke(L, pts, DIM.stroke * 1.9, ink);
    const h = new THREE.Mesh(once("ball", () => new THREE.SphereGeometry(1, 12, 8)), hoof); h.position.copy(pts[2]); h.scale.set(0.12, 0.09, 0.15); L.add(h);
  });
  // tail: an ink stroke from the rump with a dark tuft
  const tw = p.tail ?? 0, t0 = new THREE.Vector3(0, D.hip + 0.12, -D.len / 2 + 0.02), t1 = new THREE.Vector3(0.25 * Math.sin(tw), D.hip - 0.35, -D.len / 2 - 0.22), t2 = new THREE.Vector3(0.45 * Math.sin(tw), D.hip - 0.75, -D.len / 2 - 0.2);
  stroke(body, [t0, t1, t2], DIM.stroke, ink);
  blob(body, S.mane, env.light, [t2.x, t2.y - 0.06, t2.z], [0.09, 0.15, 0.09], 0.02);
  // neck: a short bean up and forward; mane along its top
  const neckBase = new THREE.Vector3(0, D.hip + 0.15, D.len / 2 - 0.25), headC = new THREE.Vector3(0, D.hip + 0.78 - 0.15 * Math.sin(p.head?.nod ?? 0), D.len / 2 + 0.38);
  const neck = new THREE.Mesh(once("ballF", () => new THREE.SphereGeometry(1, 32, 20)), mat(`p|${S.body}|${env.light}`, () => paintMat({ color: S.body, shade: [0.72, 0.62, 0.8], bright: 0.04, rim: 0.12, paint: 0.6, light: env.light })));
  const mid = neckBase.clone().lerp(headC, 0.5); neck.position.copy(mid); neck.scale.set(0.24, neckBase.distanceTo(headC) / 2 + 0.05, 0.26);
  neck.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), headC.clone().sub(neckBase).normalize()); body.add(neck);
  const neckInk = new THREE.Mesh(neck.geometry, mat("inkB", () => inkMat(INK, THREE.BackSide))); neckInk.position.copy(neck.position); neckInk.quaternion.copy(neck.quaternion);
  neckInk.scale.set(neck.scale.x + 0.045, neck.scale.y + 0.02, neck.scale.z + 0.045); body.add(neckInk);
  for (let i = 0; i < 5; i++) { const q = neckBase.clone().lerp(headC, 0.15 + i * 0.17); blob(body, S.mane, env.light, [0, q.y + 0.2, q.z - 0.1], [0.06, 0.12, 0.07], 0.015); }

  // HEAD: faces the camera always. Built in a camera-facing frame at the head centre (world -> root -> body done by three).
  root.updateMatrixWorld(true);
  const headW = body.localToWorld(headC.clone());   // in the characters' group space when root has a parent; fixed up in placeHead
  const head = new THREE.Group(); head.name = "donkey-head"; head.userData.local = headC.clone(); body.add(head); head.position.copy(headC);
  const cam = new THREE.Vector3(...env.cam);
  head.userData.face = (worldInv: THREE.Matrix4) => void worldInv;
  // orient: the head group's +z points at the camera (computed in body space from the camera given in group space)
  const camLocal = body.worldToLocal(cam.clone());   // root has no parent yet: world = group space
  const toCam = camLocal.clone().sub(headC).normalize();
  head.quaternion.setFromRotationMatrix(new THREE.Matrix4().lookAt(new THREE.Vector3(), toCam.clone().negate(), new THREE.Vector3(0, 1, 0)));
  head.rotateY(0.25 * (p.head?.turn ?? 0));
  void headW;
  blob(head, S.body, env.light, [0, 0, 0], [D.headR, D.headR * 1.05, D.headR * 0.95]);
  blob(head, S.muzzle, env.light, [0, -0.3, 0.12], [D.muzzle, D.muzzle * 0.78, D.muzzle * 0.8], 0.04);
  for (const s of [-1, 1]) {   // nostrils: two short ink dashes
    const n = new THREE.Mesh(once("ball", () => new THREE.SphereGeometry(1, 12, 8)), ink); n.position.set(0.1 * s, -0.33, 0.37); n.scale.set(0.035, 0.022, 0.02); head.add(n);
  }
  // ears: long ellipsoids from the top of the head, inner pink; + angle tips them forward
  ([[-1, p.ears?.[0] ?? 0.1], [1, p.ears?.[1] ?? -0.15]] as [number, number][]).forEach(([s, a]) => {
    const e = new THREE.Group(); e.position.set(0.2 * s, D.headR * 0.8, -0.04); e.rotation.set(-a, 0, -0.28 * s); head.add(e);
    blob(e, S.ear, env.light, [0, D.ear / 2, 0], [0.12, D.ear / 2, 0.06]);
    blob(e, S.earIn, env.light, [0, D.ear / 2, 0.04], [0.06, D.ear / 2 * 0.7, 0.03], 0.0);
  });
  // eyes: a flat camera-facing plane in front of the face (no depth test fight: renderOrder like the kit's face layer)
  const et = eyeTex(p.roll ?? 0, p.blink ?? 0);
  const eyes = new THREE.Mesh(once("eyePlane", () => new THREE.PlaneGeometry(0.72, 0.36)), new THREE.MeshBasicMaterial({ map: et, transparent: true, toneMapped: false, depthWrite: false }));
  eyes.position.set(0, 0.08, D.headR * 0.97); eyes.renderOrder = 5; head.add(eyes);
  root.userData.dispose = () => { et.dispose(); (eyes.material as THREE.Material).dispose(); };
  root.name = "donkey";
  return root;
}

export function disposeDonkey(g: THREE.Object3D) {
  (g.userData.dispose as (() => void) | undefined)?.();
  g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && m.geometry && !(Array.from(geoCache.values()) as THREE.BufferGeometry[]).includes(m.geometry)) m.geometry.dispose(); });
}
