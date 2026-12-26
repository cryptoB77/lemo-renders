// World building (master prompt step 10): textures and background pieces the bundled kit lacked. Additive only.
// Every OUTDOOR shot needs hills + trees + (mountains or distant houses) in view of the world; the gate counts them.
import * as THREE from "three";
import { ctex, rng } from "./paint.js";
const speck = (g, w, h, r, cols, n, a, b) => { for (let i = 0; i < n; i++) { g.fillStyle = cols[(r() * cols.length) | 0]; g.beginPath(); g.ellipse(r() * w, r() * h, a + r() * b, (a + r() * b) * 0.7, r() * 3, 0, 7); g.fill(); } };
const tex = (base, draw, seed) => ctex(512, 512, (g) => { const r = rng(seed); g.fillStyle = base; g.fillRect(0, 0, 512, 512); draw(g, r); });
export const dirt = (seed = 5) => tex("#8a6a48", (g, r) => speck(g, 512, 512, r, ["#7a5b3c", "#9c7b56", "#6d5136", "#a88a66"], 1400, 1.5, 5), seed);
export const plaster = (seed = 6, base = "#d9ccb4") => tex(base, (g, r) => { speck(g, 512, 512, r, ["rgba(255,255,255,0.10)", "rgba(120,100,70,0.08)"], 500, 6, 22); speck(g, 512, 512, r, ["rgba(90,70,50,0.25)"], 160, 0.8, 2); }, seed);
export const marble = (seed = 7, base = "#e6e1d8") => tex(base, (g, r) => { speck(g, 512, 512, r, ["rgba(140,140,160,0.07)"], 120, 14, 40); g.strokeStyle = "rgba(110,110,130,0.35)"; for (let i = 0; i < 14; i++) { let x = r() * 512, y = r() * 512; g.lineWidth = 0.6 + r() * 2; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 7; k++) { x += 20 + r() * 45; y += (r() - 0.5) * 60; g.lineTo(x, y); } g.stroke(); } }, seed);
/** box with constant texel density: `per` metres per texture repeat on every face */
export const tbox = (w, h, d, map, per = 2) => {
  const geo = new THREE.BoxGeometry(w, h, d), uv = geo.attributes.uv, dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  dims.forEach(([u, v], face) => { for (let i = face * 4; i < face * 4 + 4; i++) uv.setXY(i, uv.getX(i) * (u / per), uv.getY(i) * (v / per)); });
  const t = map.clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true;
  return new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ map: t }));
};
const mat = (c) => new THREE.MeshLambertMaterial({ color: c });
const tag = (root, m, kind) => { m.userData.scenery = kind; root.add(m); return m; };
/** half-buried sphere */
export const hill = (root, x, z, r = 14, color = "#6f8f4a") => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 20, 12), mat(color)); m.scale.y = 0.45; m.position.set(x, -r * 0.08, z); return tag(root, m, "hills"); };
/** cone with a snow cap */
export const mountain = (root, x, z, h = 40, color = "#6a7590", snow = "#eef2f8") => { const g = new THREE.Group(); const a = new THREE.Mesh(new THREE.ConeGeometry(h * 0.75, h, 9), mat(color)); a.position.y = h / 2; const b = new THREE.Mesh(new THREE.ConeGeometry(h * 0.21, h * 0.28, 9), mat(snow)); b.position.y = h * 0.865; g.add(a, b); g.position.set(x, -1, z); return tag(root, g, "mountains"); };
export const tree = (root, x, z, s = 1, color = "#4f7a3a") => { const g = new THREE.Group(); const t = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.2, 1.4, 7), mat("#6a4a30")); t.position.y = 0.7; const c = new THREE.Mesh(new THREE.IcosahedronGeometry(1.1, 1), mat(color)); c.position.y = 2.1; g.add(t, c); g.scale.setScalar(s); g.position.set(x, 0, z); return tag(root, g, "trees"); };
export const farHouse = (root, x, z, s = 1, wall = "#d8c8a8", roofC = "#9a4a38") => { const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(2.6, 1.8, 2.2), mat(wall)); b.position.y = 0.9; const r = new THREE.Mesh(new THREE.ConeGeometry(2.1, 1.2, 4), mat(roofC)); r.position.y = 2.4; r.rotation.y = Math.PI / 4; g.add(b, r); g.scale.setScalar(s); g.position.set(x, 0, z); return tag(root, g, "houses"); };
