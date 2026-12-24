// silly-science-1 · THE DONKEY (new: the kit has no animals). Same card language as the kit's people:
//   ink stick legs of the kit's stroke weight with a dark ball hoof (the hand ball), a painted body that turns with the heading,
//   a HEAD THAT ALWAYS FACES THE CAMERA with two flat half-moon eyes (sheet §1 "it never turns"), ears and tail as ink-edged shapes.
// The pose is a pure function of the frame (acting.ts); this file only draws it. Units: D (the characters' group).
import * as THREE from "three";
import { paintMat, inkMat, INK, HAND_INK, stripesTex, blobTex } from "./kitc/paint";
import { DIM, type V3 } from "./kitc/skeleton";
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
// fix round 2026-12-24: keys carry the per-frame light, so the cache is kept to the newest 120 and the oldest are disposed (the leak that killed long renders)
const mat = (k: string, f: () => THREE.Material) => { let m = matCache.get(k);
  if (m) { matCache.delete(k); matCache.set(k, m); return m; }
  m = f(); matCache.set(k, m); while (matCache.size > 120) { const k0 = matCache.keys().next().value as string; matCache.get(k0)!.dispose(); matCache.delete(k0); } return m; };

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

/** hoof half-height (D): the hoof ball's bottom = its centre minus this */
export const HOOF_H = 0.09;
/** the four legs in ROOT space (D): top under the body, foot = hoof centre exactly HOOF_H + 2 mm over the floor under it.
 *  floor(xD, zD) is the floor height in the characters' group space (D). Pure: the checks call it too. Order: FL, FR, HL, HR. */
export function donkeyHooves(p: DonkeyPose, floor?: (x: number, z: number) => number) {
  const D = DONKEY_DIM, c = Math.cos(p.heading), s = Math.sin(p.heading), sit = p.sit ?? 0;
  // a little stagger front/back and near/far, so in profile four legs read (round 1: the pairs coincided and it read two-legged)
  const legs: [number, number, number][] = [[0.26, D.len / 2 - 0.3, 0], [-0.22, D.len / 2 - 0.46, Math.PI], [0.24, -D.len / 2 + 0.38, Math.PI], [-0.2, -D.len / 2 + 0.24, 0]];
  return legs.map(([x, z, ph], i) => {
    const hind = i >= 2, top = sitXf(sit, [x, D.hip - 0.2, z]);   // C7: the leg tops ride with the sitting body (they ignored it at C6)
    // sitting: the front hooves step back under the raised chest, the hind hooves tuck forward under the haunch
    const zs = mix0(z, top[2] + (hind ? 0.42 : 0.18), sit);
    const sw = p.gait === undefined ? 0 : 0.28 * Math.sin(p.gait + ph), lift = p.gait === undefined ? 0 : 0.12 * Math.max(0, Math.sin(p.gait + ph));
    const fx = x * 1.1, fz = zs + sw, gx = p.at[0] + fx * c + fz * s, gz = p.at[2] - fx * s + fz * c;   // root -> group (rotation.y = heading)
    const fy = (floor ? floor(gx, gz) : p.at[1]) - p.at[1] + HOOF_H + 0.004 + lift;   // 0.004 D = 2 mm air under the hoof
    return { top, foot: [fx, fy, fz] as V3, world: [gx, fy + p.at[1], gz] as V3, hind };
  });
}
const mix0 = (a: number, b: number, t: number) => a + (b - a) * t;
/** C7: the sit transform of the body (the same as buildDonkey: pitch back about the hind hip, then drop), body -> root space (D) */
export const SIT_PITCH = 0.62, SIT_DROP = 0.42;
export function sitXf(sit: number, v: V3): V3 {
  const hipZ = -DONKEY_DIM.len / 2 + 0.25, a = -SIT_PITCH * sit, y = v[1], z = v[2] - hipZ;
  return [v[0], y * Math.cos(a) - z * Math.sin(a) - SIT_DROP * sit, y * Math.sin(a) + z * Math.cos(a) + hipZ];
}
/** C7: the head centre and the muzzle tip in the characters' group space (D). The head always faces the camera (camD, group space),
 *  so the muzzle tip is the head centre + 0.3 D down + 0.36 D towards the camera (buildDonkey: muzzle blob at (0, -0.3, 0.12) r 0.34). */
export function donkeyHead(p: DonkeyPose, camD?: V3) {
  const D = DONKEY_DIM, c = Math.cos(p.heading), s = Math.sin(p.heading);
  const hc = sitXf(p.sit ?? 0, [0, D.hip + 0.78 - 0.15 * Math.sin(p.head?.nod ?? 0), D.len / 2 + 0.38]);
  const head: V3 = [p.at[0] + hc[0] * c + hc[2] * s, p.at[1] + hc[1], p.at[2] - hc[0] * s + hc[2] * c];
  let tc: V3 = [0, 0, 1];
  if (camD) { const dx = camD[0] - head[0], dz = camD[2] - head[2], n = Math.hypot(dx, dz) || 1; tc = [dx / n, 0, dz / n]; }
  const muzzle: V3 = [head[0] + tc[0] * 0.36, head[1] - 0.3, head[2] + tc[2] * 0.36];
  return { head, muzzle };
}

/** the donkey's contact shadow: every vertex this far (D) over the floor under it */
export const DONKEY_SHADOW_AIR = 0.008;
/** the tail's three points in body space. Round 2 N2: the tuft hung 8.4 cm under the uphill sand; now its lowest point (tuft bottom =
 *  t2.y - 0.21) is held >= 0.03 D over the floor under it. Pure, so checks.ts measures the same numbers. */
export function donkeyTail(p: DonkeyPose, floor?: (x: number, z: number) => number) {
  const D = DONKEY_DIM, tw = p.tail ?? 0, c = Math.cos(p.heading), s = Math.sin(p.heading);
  const t0 = new THREE.Vector3(0, D.hip + 0.12, -D.len / 2 + 0.02), t1 = new THREE.Vector3(0.25 * Math.sin(tw), D.hip - 0.35, -D.len / 2 - 0.22), t2 = new THREE.Vector3(0.45 * Math.sin(tw), D.hip - 0.75, -D.len / 2 - 0.2);
  const sit = p.sit ?? 0, r2 = sitXf(sit, [t2.x, t2.y, t2.z]);   // C7: the tail rides with the sitting body
  const gx = p.at[0] + r2[0] * c + r2[2] * s, gz = p.at[2] - r2[0] * s + r2[2] * c, fy = (floor ? floor(gx, gz) : p.at[1]) - p.at[1];
  const lowest = fy + 0.03 + 0.21; if (r2[1] < lowest) { const d = (lowest - r2[1]) / Math.max(0.5, Math.cos(SIT_PITCH * sit)); t2.y += d; t1.y += d * 0.5; }
  return { t0, t1, t2, tuftBottom: sitXf(sit, [t2.x, t2.y, t2.z])[1] - 0.21, floorY: fy };
}

export function buildDonkey(p: DonkeyPose, env: { cam: V3; light: V3; floor?: (x: number, z: number) => number;
  /** the REAL key (towards the sun) for the contact shadow, and its colour / strength (the kit's character shadow) */
  shadowFrom?: V3; shadow?: string; shadowStrength?: number }): THREE.Group {
  const D = DONKEY_DIM, root = new THREE.Group(), sit = p.sit ?? 0, disposers: (() => void)[] = [];
  root.position.set(...p.at); root.rotation.y = p.heading;         // body frame: +z = forward (the face end), +x = its left
  const body = new THREE.Group(); root.add(body);
  // sitting: the body pitches back about its hind hip (rump down, chest up)
  const hipZ = -D.len / 2 + 0.25;
  body.position.set(0, 0, hipZ); body.rotation.x = -SIT_PITCH * sit; body.translateZ(-hipZ); body.position.y -= SIT_DROP * sit;   // C7: drop 0.55 -> 0.42 (the rump sank 7 cm into the sand)
  const ink = mat("ink", () => inkMat(INK)), hoof = mat("hoof", () => inkMat(HAND_INK));
  // torso: a long bean; belly lighter (a second, lower blob); the striped blanket on the back
  blob(body, S.body, env.light, [0, D.hip + 0.05, 0], [D.r, D.r * 1.08, D.len / 2]);
  blob(body, S.belly, env.light, [0, D.hip - 0.12, 0.05], [D.r * 0.82, D.r * 0.6, D.len / 2 * 0.82], 0.0);
  // the blanket: a cloth DRAPED over the back (an open half-tube a little wider than the body), stripes running across it,
  // with an ink edge (round 1: an ellipsoid read as a striped ball)
  const blTex = stripesTex(S.blanketA, S.blanketB, 0.6); blTex.wrapS = blTex.wrapT = THREE.RepeatWrapping;
  const drape = new THREE.CylinderGeometry(D.r * 1.12, D.r * 1.12, 0.95, 28, 1, true, -Math.PI * 0.62, Math.PI * 1.24);
  const blM = paintMat({ map: blTex, shade: [0.72, 0.62, 0.8], bright: 0.04, rim: 0.12, paint: 0.6, light: env.light, side: THREE.DoubleSide });
  // cylinder axis -> the body axis (z); theta 0 -> the top of the back
  const bl = new THREE.Mesh(drape, blM); bl.rotation.x = -Math.PI / 2; bl.position.set(0, D.hip + 0.07, 0.05); body.add(bl);
  const blInk = new THREE.Mesh(new THREE.CylinderGeometry(D.r * 1.15, D.r * 1.15, 0.97, 28, 1, true, -Math.PI * 0.63, Math.PI * 1.26), inkMat(INK, THREE.BackSide));
  blInk.rotation.copy(bl.rotation); blInk.position.copy(bl.position); body.add(blInk);
  // legs: four ink sticks from the body to a ball hoof. Each hoof stands on the DRAWN floor under it (C6 round 1: on a slope a
  // single floor put the hind hooves 13.5 cm under the sand). Legs live in ROOT space (they do not pitch with the body).
  donkeyHooves(p, env.floor).forEach((h, i) => {
    const hind = i >= 2, top = new THREE.Vector3(h.top[0], h.top[1], h.top[2]), foot = new THREE.Vector3(h.foot[0], h.foot[1], h.foot[2]);
    const knee = top.clone().lerp(foot, 0.5).add(new THREE.Vector3(0, 0, hind ? -0.1 + 0.45 * sit : 0.08));   // C7: a sitting hind leg folds
    const L = new THREE.Group(); root.add(L);
    stroke(L, [top, knee, foot], DIM.stroke * 1.9, ink);
    const hm = new THREE.Mesh(once("ball", () => new THREE.SphereGeometry(1, 12, 8)), hoof); hm.position.copy(foot); hm.scale.set(0.12, HOOF_H, 0.15); L.add(hm);
  });
  // contact shadows (K7: the donkey touches the ground like the people do): a soft blob under the body, pushed away from the
  // real sun, and a small one under each hoof, each laid on the floor under it (+4 mm, K8 for flat overlays)
  {
    const sh = once("dblob", () => new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2)), tex = blobTex();
    const sm = new THREE.MeshBasicMaterial({ map: tex, color: env.shadow ?? "#4a293b", transparent: true, opacity: env.shadowStrength ?? 0.42, depthWrite: false, toneMapped: false });
    const L0 = env.shadowFrom ?? env.light, lx = -L0[0], lz = -L0[2], ll = Math.hypot(lx, lz) || 1, c = Math.cos(p.heading), s0 = Math.sin(p.heading);
    const toLocal = (gx: number, gz: number) => { const dx = gx - p.at[0], dz = gz - p.at[2]; return [dx * c - dz * s0, dx * s0 + dz * c]; };   // group -> root
    const fl = (lx2: number, lz2: number) => { const gx = p.at[0] + lx2 * c + lz2 * s0, gz = p.at[2] - lx2 * s0 + lz2 * c; return (env.floor ? env.floor(gx, gz) : p.at[1]) - p.at[1]; };
    const [ox, oz] = toLocal(p.at[0] + (lx / ll) * 0.35, p.at[2] + (lz / ll) * 0.35);
    // round 2 N2: a flat tilted plane sank 5-6 cm under the curved sand at its corners; now a grid whose every vertex sits on the floor under it
    const bg = new THREE.PlaneGeometry(1.3, D.len * 1.05, 10, 16).rotateX(-Math.PI / 2), BP = bg.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < BP.count; i++) { const x = BP.getX(i) + ox, z = BP.getZ(i) + oz; BP.setXYZ(i, x, fl(x, z) + DONKEY_SHADOW_AIR, z); }
    bg.computeVertexNormals(); disposers.push(() => bg.dispose());
    const b = new THREE.Mesh(bg, sm); b.renderOrder = -1; root.add(b);
    donkeyHooves(p, env.floor).forEach((h) => { const m = new THREE.Mesh(sh, sm); m.position.set(h.foot[0], h.foot[1] - HOOF_H + 0.008, h.foot[2]); m.scale.set(0.34, 1, 0.4); m.renderOrder = 0; root.add(m); });
    disposers.push(() => { tex.dispose(); sm.dispose(); });
  }
  // tail: an ink stroke from the rump with a dark tuft
  const { t0, t1, t2 } = donkeyTail(p, env.floor);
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
  root.userData.dispose = () => { disposers.forEach((f) => f()); et.dispose(); (eyes.material as THREE.Material).dispose(); blTex.dispose(); blM.dispose(); drape.dispose(); blInk.geometry.dispose(); };
  root.name = "donkey";
  return root;
}

export function disposeDonkey(g: THREE.Object3D) {
  (g.userData.dispose as (() => void) | undefined)?.();
  g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && m.geometry && !(Array.from(geoCache.values()) as THREE.BufferGeometry[]).includes(m.geometry)) m.geometry.dispose(); });
}
