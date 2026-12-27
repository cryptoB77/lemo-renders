// Double Take · extra hand props in the kit's way: lathe volumes with the kit's paint and an ink shell.
import * as THREE from "three";
import { paintMat, inkMat, INK } from "./paint";
import type { V3 } from "./skeleton";
const cache = new Map<string, THREE.Object3D>();
type P2 = [number, number];
function lathe(p: P2[], extra: number) {
  const cv = new THREE.CatmullRomCurve3(p.map(([a, b]) => new THREE.Vector3(a, b, 0)), false, "centripetal"), pts: THREE.Vector2[] = [];
  for (let i = 0; i <= 60; i++) { const q = cv.getPoint(i / 60), t = cv.getTangent(i / 60); pts.push(new THREE.Vector2(Math.max(0, q.x + t.y * extra), q.y - t.x * extra)); }
  return new THREE.LatheGeometry(pts, 48);
}
function jugTex(rich: boolean) {
  const W = 1024, H = 512, c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d")!;
  x.fillStyle = "#2C7FD2"; x.fillRect(0, 0, W, H); const Y = (v: number) => H * (1 - v), L = 9;
  const band = (a: number, b: number, col: string) => { x.fillStyle = col; x.fillRect(0, Y(b), W, Y(a) - Y(b)); x.fillStyle = INK; x.fillRect(0, Y(b) - L / 2, W, L); x.fillRect(0, Y(a) - L / 2, W, L); };
  band(0.36, 0.6, "#FBE9C8"); x.strokeStyle = "#E4572E"; x.lineWidth = 17; x.lineJoin = "round"; x.beginPath(); for (let i = -4; i <= 260; i++) x.lineTo((W * i) / 256, Y(0.48 + 0.055 * Math.sin((i / 256) * Math.PI * 2 * 7))); x.stroke();
  if (rich) { x.fillStyle = "#F2B92E"; for (let i = 0; i < 16; i++) { x.beginPath(); x.arc((W * (i + 0.5)) / 16, Y(0.67), 11, 0, 7); x.fill(); } band(0.16, 0.21, "#F2B92E"); }
  const t = new THREE.CanvasTexture(c); t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8; return t;
}
/** Water jug with a rope bail. Origin = top of the bail, where the ball hand rests; the jug hangs below (0.78 D). */
export function jug(light: V3, rich: boolean): THREE.Object3D {
  const k = `jug|${rich}|${light}`, y = cache.get(k); if (y) return y.clone();
  const g = new THREE.Group(), b = new THREE.Group(), P: P2[] = [[0, 0], [0.12, 0], [0.2, 0.06], [0.255, 0.2], [0.23, 0.34], [0.14, 0.44], [0.11, 0.49], [0.15, 0.55]], inner = inkMat(INK, THREE.BackSide);
  b.add(new THREE.Mesh(lathe(P, 0), paintMat({ map: jugTex(rich), shade: [0.58, 0.55, 0.78], bright: 0.07, rim: 0.12, sheen: 0.45, paint: 1, light })), new THREE.Mesh(lathe(P, 0.034), inner));
  const lip = new THREE.Mesh(new THREE.TorusGeometry(0.145, 0.03, 10, 40).rotateX(Math.PI / 2), paintMat({ color: "#4C9BE6", shade: [0.6, 0.6, 0.8], bright: 0.06, rim: 0.1, light })), lipI = new THREE.Mesh(new THREE.TorusGeometry(0.145, 0.055, 10, 40).rotateX(Math.PI / 2), inner);
  const hole = new THREE.Mesh(new THREE.CircleGeometry(0.13, 30).rotateX(-Math.PI / 2), inkMat("#173A66", THREE.DoubleSide)); lip.position.y = lipI.position.y = 0.55; hole.position.y = 0.556; b.add(lip, lipI, hole);
  b.position.y = -0.78; g.add(b);
  const cv = new THREE.CatmullRomCurve3([[-0.15, -0.25], [-0.13, -0.1], [0, 0], [0.13, -0.1], [0.15, -0.25]].map(([a, c]) => new THREE.Vector3(a, c, 0)));
  g.add(new THREE.Mesh(new THREE.TubeGeometry(cv, 30, 0.02, 8), paintMat({ color: "#D8A75E", shade: [0.7, 0.6, 0.62], light })), new THREE.Mesh(new THREE.TubeGeometry(cv, 30, 0.04, 8), inner));
  cache.set(k, g); return g.clone();
}
/** Small gourd bottle hanging from its cork (origin). */
export function gourd(color: string, light: V3): THREE.Object3D {
  const k = `gourd|${color}|${light}`, y = cache.get(k); if (y) return y.clone();
  const g = new THREE.Group(), P: P2[] = [[0, -0.36], [0.08, -0.35], [0.125, -0.26], [0.1, -0.18], [0.058, -0.135], [0.07, -0.09], [0.045, -0.04], [0.03, 0]];
  g.add(new THREE.Mesh(lathe(P, 0), paintMat({ color, shade: [0.72, 0.56, 0.6], bright: 0.07, rim: 0.12, sheen: 0.45, paint: 1, light })), new THREE.Mesh(lathe(P, 0.028), inkMat(INK, THREE.BackSide)));
  const c = new THREE.Mesh(new THREE.CylinderGeometry(0.036, 0.036, 0.05, 16), inkMat("#5A3219")); c.position.y = 0.015; g.add(c);
  cache.set(k, g); return g.clone();
}
const tube = (g: THREE.Object3D, r0: number, r1: number, len: number, y: number, mat: THREE.Material, T = 0.03, rotZ = 0) => { const o = new THREE.Group(); o.add(new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, len, 28), mat), new THREE.Mesh(new THREE.CylinderGeometry(r1 + T, r0 + T, len + 2 * T, 28), inkMat(INK, THREE.BackSide))); o.position.y = y; o.rotation.z = rotZ; g.add(o); return o; };
/** Building plan: a thick roll, a short open sheet and a thin roll at its end, so it reads as a scroll in black too. The ball hand holds the thick roll at the origin. */
export function scroll(light: V3): THREE.Object3D {
  const k = `scroll|${light}`, y = cache.get(k); if (y) return y.clone();
  const g = new THREE.Group(), p = (color: string) => paintMat({ color, shade: [0.74, 0.62, 0.66], bright: 0.04, rim: 0.08, paint: 0.7, light });
  tube(g, 0.072, 0.072, 0.62, 0.12, p("#F6E2B8")); for (const s of [-0.21, 0.45]) tube(g, 0.09, 0.09, 0.05, s, p("#D8432F")); tube(g, 0.036, 0.036, 0.6, 0.12, p("#E9CD95")).position.x = 0.3;
  const box = (w: number, h: number, x: number, yy: number, z: number, m: THREE.Material) => { const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); o.position.set(x, yy, z); g.add(o); };
  box(0.26, 0.5, 0.17, 0.12, 0.03, p("#FFF1D2")); box(0.26, 0.56, 0.17, 0.12, 0.024, inkMat(INK, THREE.DoubleSide));
  for (const [w, h, x, yy] of [[0.12, 0.014, 0.175, 0.28], [0.12, 0.014, 0.175, 0.1], [0.014, 0.19, 0.12, 0.19], [0.014, 0.19, 0.23, 0.19], [0.12, 0.012, 0.175, 0.02], [0.08, 0.012, 0.155, -0.04]]) box(w, h, x, yy, 0.034, inkMat("#2B64CF"));
  cache.set(k, g); return g.clone();
}
/** Long wooden mallet. Origin = top of the handle, where the ball hand rests; the head is at the bottom (−1.34 D). */
export function mallet(light: V3): THREE.Object3D {
  const k = `mallet|${light}`, y = cache.get(k); if (y) return y.clone();
  const g = new THREE.Group(), p = (color: string) => paintMat({ color, shade: [0.7, 0.58, 0.64], bright: 0.05, rim: 0.1, sheen: 0.25, paint: 1, light });
  tube(g, 0.036, 0.036, 1.2, -0.6, p("#D9A05C")); const h = tube(g, 0.15, 0.15, 0.46, -1.24, p("#A8652F"), 0.034, Math.PI / 2);
  for (const s of [-0.17, 0.17]) { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.156, 0.156, 0.045, 28), p("#E9A62F")); b.position.y = s; h.add(b); for (const e of [-0.026, 0.026]) { const l = new THREE.Mesh(new THREE.TorusGeometry(0.154, 0.007, 6, 40).rotateX(Math.PI / 2), inkMat(INK)); l.position.y = s + e; h.add(l); } }
  cache.set(k, g); return g.clone();
}
/** Steam puff: three round lobes with one shared ink outline. */
export function puff(r: number, light: V3): THREE.Object3D {
  const g = new THREE.Group(), s = new THREE.SphereGeometry(1, 24, 18), m = paintMat({ color: "#FFFDF8", shade: [0.82, 0.82, 0.94], bright: 0.02, rim: 0, light }), i = inkMat(INK, THREE.BackSide);
  for (const [x, y, q] of [[0, 0, 1], [0.95, 0.25, 0.78], [0.75, -0.5, 0.62], [-0.8, -0.1, 0.55]]) for (const [mt, e] of [[m, 0], [i, 0.026]] as const) { const o = new THREE.Mesh(s, mt); o.position.set(x * r, y * r, 0); o.scale.setScalar(q * r + e); g.add(o); }
  return g;
}
/** Four-point sparkle, flat to the camera. */
export function sparkle(r: number): THREE.Object3D {
  const f = (q: number) => { const s = new THREE.Shape(); s.moveTo(0, q); for (let i = 0; i < 4; i++) { const a = Math.PI / 2 - ((i + 1) * Math.PI) / 2; s.quadraticCurveTo(0.12 * q * Math.cos(a + Math.PI / 4), 0.12 * q * Math.sin(a + Math.PI / 4), q * Math.cos(a), q * Math.sin(a)); } return new THREE.ShapeGeometry(s, 10); };
  const g = new THREE.Group(), a = new THREE.Mesh(f(r), inkMat("#FFD23F", THREE.DoubleSide)), b = new THREE.Mesh(f(r * 1.42 + 0.02), inkMat(INK, THREE.DoubleSide)); b.position.z = -0.01; g.add(a, b); return g;
}
/** Water or sweat drop: round bottom, pointed top. Origin at its centre. */
export function drop(r: number, light: V3): THREE.Object3D {
  const g = new THREE.Group(), P: P2[] = [[0, -1], [0.62, -0.82], [0.86, -0.25], [0.55, 0.4], [0.2, 1.05], [0, 1.6]].map(([a, b]) => [a * r, b * r] as P2);
  g.add(new THREE.Mesh(lathe(P, 0), paintMat({ color: "#6FC4F2", shade: [0.6, 0.72, 0.9], bright: 0.1, rim: 0.2, sheen: 0.6, paint: 0.6, light })), new THREE.Mesh(lathe(P, 0.026), inkMat(INK, THREE.BackSide)));
  return g;
}
