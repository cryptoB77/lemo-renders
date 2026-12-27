// Crow court · SMALL ACTING PARTS of the owner's 12:12 list: Haru's sleeve on the lever, the claw between the shut doors, benches that point,
// the tiger's tail leaving through the gate. Flat look, same ink as the cast.
import * as THREE from "three";
import { cv } from "../textures";
import { INK, ribbon } from "./puppet";
import { furTex } from "./tiger";
import { BENCH } from "../layout";
import { SLEEVE_SLIPS } from "../lever";
const V = THREE.Vector3; type Kill = (() => void)[];
const tex = new Map<string, THREE.Texture>();
const pic = (k: string, w: number, h: number, draw: (c: CanvasRenderingContext2D) => void) => { let t = tex.get(k); if (!t) { const [e, c] = cv(w, h); draw(c); t = new THREE.CanvasTexture(e); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; tex.set(k, t); } return t; };
const card = (t: THREE.Texture) => new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.35, toneMapped: false, side: THREE.DoubleSide });
const put = (g: THREE.Group, kill: Kill, m: THREE.Mesh, order: number) => { m.renderOrder = order; g.add(m); kill.push(() => { m.geometry.dispose(); (m.material as THREE.Material).dispose(); }); };
const k01 = (F: number, a: number, b: number) => Math.max(0, Math.min(1, (F - a) / (b - a)));

/** black robe sleeve with a gold hem, from the bench's side door to the lever. From SLEEVE_SLIPS the hand is torn off the lever and whips back; gone by 88 */
export const sleeve = (g: THREE.Group, kill: Kill, F: number, grip: [number, number, number], cam: THREE.Vector3) => {
  const u = k01(F, SLEEVE_SLIPS, 88); if (u >= 1) return;
  const S = new V(BENCH.x0 - 0.05, 1.12, BENCH.z0 - 0.35), G = new V(...grip).add(new V(0.03, 0, 0.05)), up = Math.sin(Math.PI * Math.min(1, u * 1.25)), H = G.clone().lerp(S, u * u).add(new V(0.1 * up, 0.5 * up, 0.1 * up)), toCam = cam.clone().sub(H).normalize();
  const t = pic("sleeve", 256, 512, (c) => { c.fillStyle = INK; c.fillRect(0, 0, 256, 512); c.fillStyle = "#4a3a4a"; c.fillRect(16, 0, 224, 498); c.fillStyle = "#8a7488"; c.fillRect(16, 0, 26, 498); c.fillStyle = "#E2AE3A"; c.fillRect(214, 0, 26, 498); c.strokeStyle = "#2a1e2b"; c.lineWidth = 9; c.lineCap = "round"; for (const [x, a] of [[92, 250], [150, 160], [200, 300]]) { c.beginPath(); c.moveTo(x, a); c.quadraticCurveTo(x + 8, a + 90, x - 4, 416); c.stroke(); } c.fillStyle = INK; c.fillRect(0, 330, 256, 182); c.fillStyle = "#E2AE3A"; c.fillRect(16, 340, 224, 84); c.fillStyle = "#F6D67A"; c.fillRect(16, 340, 224, 18); c.fillStyle = "#FFF8E8"; c.fillRect(16, 434, 224, 66);   /* gold hem, then the judge's white shirt cuff */ });
  const mid = S.clone().lerp(H, 0.55).add(new V(0, -0.1 + 0.35 * up, 0)), dir = H.clone().sub(mid).normalize(), cuff = H.clone().addScaledVector(dir, -0.07);
  const hand = pic("haruhand", 128, 128, (c) => { c.fillStyle = "#5E3020"; c.strokeStyle = INK; c.lineWidth = 9; c.beginPath(); c.arc(64, 64, 46, 0, 7); c.fill(); c.stroke(); c.strokeStyle = "#8a5236"; c.lineWidth = 7; c.beginPath(); c.arc(64, 64, 32, 3.4, 4.6); c.stroke(); });
  const h = new THREE.Mesh(new THREE.PlaneGeometry(0.21, 0.21), card(hand)); h.position.copy(H).addScaledVector(toCam, 0.02); h.quaternion.setFromUnitVectors(new V(0, 0, 1), toCam); put(g, kill, h, 2.6);
  put(g, kill, ribbon([S, mid, cuff], (q) => 0.12 + 0.12 * q * q, toCam, card(t)), 2.7);
};
/** one claw tip pokes up between the two shut doors, between his feet (2a) */
export const claw = (g: THREE.Group, kill: Kill, k: number, cam: THREE.Vector3, half: number) => {
  const t = pic("claw", 256, 256, (c) => { c.lineJoin = "round"; c.strokeStyle = INK; c.lineWidth = 12; c.fillStyle = "#F0862A"; const toe = new Path2D("M40 262 C36 150 74 96 128 96 C182 96 220 150 216 262 Z"); c.fill(toe); c.stroke(toe); c.fillStyle = "#1b120f"; c.fill(new Path2D("M42 190 L104 204 L44 224 Z")); c.fill(new Path2D("M214 180 L150 196 L213 216 Z")); c.fillStyle = "#FFFDF4"; const n = new Path2D("M96 118 C100 62 120 30 158 10 C152 54 162 84 158 120 C140 134 112 134 96 118 Z"); c.fill(n); c.stroke(n); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(0.4, 0.4), card(t)); m.position.set(0, 0.05 + 0.26 * Math.min(1, k * 1.2) - 0.18, half * 0.3); m.rotation.y = Math.atan2(cam.x, cam.z - half * 0.3); put(g, kill, m, 3.4);
};
/** a stick arm of a spectator that shoots out at the boy (the bodies are boxes until Part 3) */
export const pointing = (g: THREE.Group, kill: Kill, feet: THREE.Vector3, at: THREE.Vector3, k: number) => {
  const a = feet.clone().add(new V(0.12, 1.3, 0.1)), e = a.clone().add(at.clone().sub(a).normalize().multiplyScalar(0.4 + 1.3 * k)), m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.LineCurve3(a, e), 1, 0.035, 8), new THREE.MeshBasicMaterial({ color: INK, toneMapped: false })), h = new THREE.Mesh(new THREE.SphereGeometry(0.1, 14, 10), new THREE.MeshBasicMaterial({ color: "#a8683f", toneMapped: false })); h.position.copy(e); put(g, kill, m, 0); put(g, kill, h, 0);
};
/** 19a: the big striped tail, held high above the dock's bars, sways out through the gate (1663 to 1680), swings left behind the wall and is gone by 1694: before the LOST poster */
export const tail = (g: THREE.Group, kill: Kill, F: number, gateX: number) => {
  const go = k01(F, 1666, 1682), u = k01(F, 1680, 1694), out = u * u * 2.4; if (u >= 1) return;
  const w = 0.2 * Math.sin((F - 1663) / 3.6), top = 3.9 - 1.05 * go, z = -8.5 - 1.3 * go, P = [[0.0, 0.8, 0], [0.12, 1.4, 0], [0.34 + w * 0.3, 1.4 + 0.33 * (top - 1.4), 0], [0.08 + w, 1.4 + 0.7 * (top - 1.4), 0], [0.42 + w * 1.7, top, 0]].map(([x, y]) => new V(gateX - 0.05 + x - out, y, z)), c = new THREE.CatmullRomCurve3(P), A = new THREE.TubeGeometry(c, 60, 0.26, 16), B = new THREE.TubeGeometry(c, 60, 0.31, 16), uv = A.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getY(i), 1 - uv.getX(i));
  put(g, kill, new THREE.Mesh(A, new THREE.MeshBasicMaterial({ map: furTex(), toneMapped: false })), 0); put(g, kill, new THREE.Mesh(B, new THREE.MeshBasicMaterial({ color: INK, side: THREE.BackSide, toneMapped: false })), 0);
  const q = new THREE.Mesh(new THREE.SphereGeometry(0.3, 16, 12), new THREE.MeshBasicMaterial({ color: INK, toneMapped: false })); q.position.copy(P[4]); put(g, kill, q, 0);
};
