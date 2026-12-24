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
/** Water or sweat drop: round bottom, pointed top. Origin at its centre. */
export function drop(r: number, light: V3): THREE.Object3D {
  const g = new THREE.Group(), P: P2[] = [[0, -1], [0.62, -0.82], [0.86, -0.25], [0.55, 0.4], [0.2, 1.05], [0, 1.6]].map(([a, b]) => [a * r, b * r] as P2);
  g.add(new THREE.Mesh(lathe(P, 0), paintMat({ color: "#6FC4F2", shade: [0.6, 0.72, 0.9], bright: 0.1, rim: 0.2, sheen: 0.6, paint: 0.6, light })), new THREE.Mesh(lathe(P, 0.026), inkMat(INK, THREE.BackSide)));
  return g;
}
