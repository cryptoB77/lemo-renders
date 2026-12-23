// silly-science-1 · C7 THE PROPS IN MOTION: built every frame from the pure states (acting7.ts, story.ts, ropes7.ts), world metres.
//   const g = buildProps7(F, camD); W.root.add(g); ... disposeProps7(g)
import * as THREE from "three";
import { ropeMat } from "../../kit/rope";
import { flatPaint } from "../../kit/painted_wood";
import { paintedMetal } from "../../kit/painted_wood";
import { buildJug, buildBowl, sandMaterial } from "./set";
import { ROAD, REED, JUG, floorY, GLIDE_STAKES, GLIDE_JARS } from "./layout";
import * as S from "./story";
import { jug, jugLip, jugBase, bowl, reed, scroll, collar, flag, sweat, soupAt } from "./acting7";
import { thickRope, thinRope } from "./ropes7";
import type { V3 } from "../../kit/character/skeleton";

type M3 = [number, number, number];
const v = (p: M3) => new THREE.Vector3(...p);
const overMat = (m: THREE.Material) => { m.transparent = true; m.depthWrite = true; return m; };
let MATS: Record<string, THREE.Material> | null = null;
const mats = () => MATS ??= {
  thick: ropeMat("#c9a46a", { pitch: 0.9 }), thin: ropeMat("#d8b878", { pitch: 0.9 }),
  water: new THREE.MeshStandardMaterial({ color: "#7fc4dc", roughness: 0.15, transparent: true, opacity: 0.8 }),
  reed: overMat(flatPaint("#8fae55", 0.8)), reedWet: overMat(flatPaint("#6b5534", 0.6)), rod: flatPaint("#7a5232", 0.8),
  paper: new THREE.MeshStandardMaterial({ color: "#efe2c2", roughness: 0.9, side: THREE.DoubleSide }), ink: new THREE.MeshBasicMaterial({ color: "#4a293b" }),
  gold: paintedMetal("#d8a93a", { metal: 0.55, rough: 0.34 }), stick: flatPaint("#6b4a2e", 0.8),
  pennant: new THREE.MeshStandardMaterial({ color: "#ffd84a", emissive: "#6a5200", emissiveIntensity: 0.35, roughness: 0.7, side: THREE.DoubleSide }),   // O70 owner: lighter and brighter (was dark red on the red-striped blanket)
  wetSand: new THREE.MeshStandardMaterial({ color: "#8a6a3e", roughness: 0.5 }), sand: sandMaterial(),
  soup: new THREE.MeshStandardMaterial({ color: "#7a5a34", roughness: 0.18, metalness: 0.05 }),
  strip: new THREE.MeshStandardMaterial({ color: "#8a6a3e", roughness: 0.42, transparent: true, opacity: 0.55, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }),   // O66 F6: no edge flicker against the sand at grazing angles
  sweat: new THREE.MeshStandardMaterial({ color: "#8fd3f0", roughness: 0.1, transparent: true, opacity: 0.9 }),
  puff: new THREE.MeshBasicMaterial({ color: "#f0d9ab", transparent: true, opacity: 0.5, depthWrite: false }),
};
/** the jug and bowl meshes are expensive (painted stone): built once, re-placed every frame */
let JUG_MESH: THREE.Group | null = null, BOWL_MESH: THREE.Group | null = null, MARKERS: THREE.Group | null = null;
/** O71 owner Q3: the sand wave in grainy sand like the mound (same texture recipe), ridged and heaped against the runner front.
 *  Built once (unit half-dome: x = depth, y = height, z = half width; +x is the runner side), scaled per frame; never disposed per frame. */
let WAVE_MESH: THREE.Mesh | null = null;
function buildWave(): THREE.Mesh {
  const geo = new THREE.SphereGeometry(1, 64, 24, 0, Math.PI * 2, 0, Math.PI / 2), p = geo.attributes.position as THREE.BufferAttribute;
  const h = (a: number, b: number) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const heap = 0.55 + 0.75 * Math.min(1, Math.max(0, (x + 1) / 2));                            // higher against the runner (+x), sloping forward
    const ridge = 0.09 * Math.abs(Math.sin((x + 1) * Math.PI * 3.5 + 0.6 * Math.sin(z * 5))) * (0.3 + y);   // ridges across the road, wavy
    const grain = (h(Math.round(x * 14), Math.round(z * 14)) - 0.5) * 0.06;
    const k = 1 + ridge + grain; p.setXYZ(i, x * (1 + grain), y * heap * k, z * (1 + 0.5 * grain)); }
  p.needsUpdate = true; geo.computeVertexNormals();
  const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d")!;
  x.fillStyle = "#fbf2dc"; x.fillRect(0, 0, 256, 256); let sd = 11; const r = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
  for (let i = 0; i < 9000; i++) { const g = r(); x.fillStyle = g < 0.5 ? "rgba(206,182,136,0.5)" : g < 0.8 ? "rgba(255,248,226,0.7)" : "rgba(176,150,108,0.4)"; x.fillRect(r() * 256, r() * 256, 1 + r() * 1.6, 1 + r() * 1.6); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 2);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: t, roughness: 1, metalness: 0, emissive: "#6b5532", emissiveIntensity: 0.28 }));
  m.castShadow = true; m.receiveShadow = true; return m;
}
/** O39: the glide markers (static world props, built once): 5 wooden stakes with a pointed top, 2 small blue water jars */
const buildMarkers = () => {
  const g = new THREE.Group(); g.name = "glideMarkers";
  const wood = flatPaint("#7a5232", 0.8), glaze = new THREE.MeshStandardMaterial({ color: "#3f7fb0", roughness: 0.35 });
  for (const x of GLIDE_STAKES.xs) { const { r, h, z } = GLIDE_STAKES, y0 = floorY(x, z) - 0.02;
    const post = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.1, h * 0.82, 7), wood); post.position.set(x, y0 + h * 0.41, z);
    const tip = new THREE.Mesh(new THREE.ConeGeometry(r, h * 0.18, 7), wood); tip.position.set(x, y0 + h * 0.91, z);
    for (const m of [post, tip]) { m.castShadow = true; g.add(m); } }
  for (const [x, z] of GLIDE_JARS.at) { const { r, h } = GLIDE_JARS, y0 = floorY(x, z);
    const pts = [[0, 0], [r * 0.7, 0], [r, h * 0.35], [r * 0.85, h * 0.7], [r * 0.45, h * 0.86], [r * 0.5, h], [0, h]].map(([a, b]) => new THREE.Vector2(a, b));
    const j = new THREE.Mesh(new THREE.LatheGeometry(pts, 14), glaze); j.position.set(x, y0, z); j.castShadow = true; g.add(j); }
  return g;
};

const tube = (pts: M3[], r: number, m: THREE.Material, seg = 6) => {
  if (pts.length < 2) return null;
  const c = new THREE.CatmullRomCurve3(pts.map(v), false, "centripetal");
  const mesh = new THREE.Mesh(new THREE.TubeGeometry(c, Math.max(8, pts.length), r, seg, false), m); mesh.castShadow = true; mesh.userData.own = true; return mesh;
};
const orient = (o: THREE.Object3D, base: M3, up: M3) => { o.position.set(...base); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), v(up).normalize()); };
const own = <T extends THREE.Object3D>(o: T) => { o.traverse((c) => { c.userData.own = true; }); return o; };
/** C7 round 2 must-fix 3/5: hand props at the mouth are drawn AFTER the kit's face layer (it sits 0.5 m x size in front of the head with
 *  depthWrite off and renderOrder 5, so it painted over a jug or reed tip at the lips): transparent pass, opaque, renderOrder 6. They still
 *  depth-test against the head ball and bodies, so they only cover the face where they are really in front of the head. */
const overFace = <T extends THREE.Object3D>(o: T) => { o.traverse((c) => { const m = c as THREE.Mesh; if (!m.isMesh) return;
  const mat = (m.material as THREE.Material).clone(); mat.transparent = true; mat.depthWrite = true; (mat as THREE.MeshStandardMaterial).opacity = 1; m.material = mat; m.renderOrder = 6; }); return o; };

export function buildProps7(F: number, camD: V3): THREE.Group {
  const g = new THREE.Group(), M = mats(); g.name = "props7";
  // ---- ropes ----
  for (const side of [-1, 1]) thickRope(side, F).forEach((pts) => { const t = tube(pts, S.ROPE_R, M.thick, 7); if (t) g.add(t); });
  const thin = thinRope(F); if (thin) { const t = tube(thin, S.THIN_R, M.thin, 6); if (t) g.add(t); }
  // ---- the jug and its stream ----
  const J = jug(F, camD);
  JUG_MESH ??= overFace(buildJug()); orient(JUG_MESH, jugBase(J), J.up); g.add(JUG_MESH);
  // the kit's head ball and face layer stand ~0.45 m in front of the head centre: at the lips (row 4 lick) the jug is drawn on top of them
  // (nothing stands between it and the camera then; the hands holding it go under it, as hands behind a held jug do)
  { const top = F >= 182 && F < 250;   /* O66 F2: drawn on top until the cut at f250 (it dropped behind his body at f246) */ JUG_MESH.traverse((c) => { const m = c as THREE.Mesh; if (m.isMesh) (m.material as THREE.Material).depthTest = !top; }); }
  if (J.stream > 0) {
    const lip = jugLip(J), r = F > 1700 ? 0.03 : 0.036   /* C8 owner: the opening stream 3x thicker */, gy = ROAD.rise + 0.005;
    const s = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.6, Math.max(0.01, lip[1] - gy), 8), M.water); s.userData.own = true;
    s.position.set(lip[0] + J.up[0] * 0.03, (lip[1] + gy) / 2, lip[2] + J.up[2] * 0.03); g.add(s);
  }
  if (F >= 50 && F < 62) {                                             // row 1: the last drop falls from the lip
    const lip = jugLip(J), t = (F - 50) / 12, d = new THREE.Mesh(new THREE.SphereGeometry(0.022, 10, 8), M.water); d.userData.own = true;
    d.position.set(lip[0], lip[1] - (lip[1] - ROAD.rise) * t * t, lip[2]); d.scale.set(1, 1.4, 1); g.add(d);
  }
  // ---- the bowl ----
  const b = bowl(F); BOWL_MESH ??= buildBowl(); BOWL_MESH.position.set(b.C[0], b.C[1] - 0.045, b.C[2]); BOWL_MESH.quaternion.identity(); g.add(BOWL_MESH);
  if (b.holder !== "ground") { const sp = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.012, 18), M.soup); sp.userData.own = true; sp.position.set(b.C[0], b.C[1] + 0.03, b.C[2]); g.add(sp); }   // soup in the bowl
  // ---- the reed ----
  M.reed.depthTest = !(F >= 540 && F < 574);   // row 9 taste: the reed tip at his lips is drawn on top of the head ball and face (as the jug in row 4)
  { const r = reed(F, camD), a = v(r.a), bb = v(r.b), L = a.distanceTo(bb);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(REED.radius, REED.radius, L, 6), F >= 1784 ? M.reedWet : M.reed); m.userData.own = true; m.renderOrder = 6;
    orient(m, [(r.a[0] + r.b[0]) / 2, (r.a[1] + r.b[1]) / 2, (r.a[2] + r.b[2]) / 2], [r.b[0] - r.a[0], r.b[1] - r.a[1], r.b[2] - r.a[2]]); g.add(m);
    if (F >= 1784) { const tip = new THREE.Mesh(new THREE.CylinderGeometry(REED.radius * 1.3, REED.radius * 1.3, 0.18, 6), M.reedWet); tip.userData.own = true; tip.renderOrder = 6;
      orient(tip, [r.a[0] + (r.b[0] - r.a[0]) * 0.07, r.a[1] + (r.b[1] - r.a[1]) * 0.07, r.a[2] + (r.b[2] - r.a[2]) * 0.07], [r.b[0] - r.a[0], r.b[1] - r.a[1], r.b[2] - r.a[2]]); g.add(tip); } }
  // ---- Haru's scroll (no writing: D2; an ink sun and a statue outline) ----
  { const sc = scroll(F), a = v(sc.a), bb = v(sc.b), mid = a.clone().add(bb).multiplyScalar(0.5), w = a.distanceTo(bb);
    for (const p of [a, bb]) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.34, 8), M.rod); r.userData.own = true; r.position.copy(p); g.add(r); }
    if (sc.open > 0.05) {
      const sh = new THREE.Mesh(new THREE.PlaneGeometry(w, 0.3), M.paper); sh.userData.own = true; sh.position.copy(mid);
      const cam = new THREE.Vector3(camD[0] * 0.5, camD[1] * 0.5 + ROAD.rise, camD[2] * 0.5); sh.lookAt(new THREE.Vector3(cam.x, mid.y, cam.z)); g.add(sh);
      const sun = new THREE.Mesh(new THREE.RingGeometry(0.03, 0.04, 16), M.ink); sun.userData.own = true; sun.position.set(0.06 * w, 0.06, 0.003); sh.add(sun);
      const tri = new THREE.Mesh(new THREE.RingGeometry(0.05, 0.06, 3), M.ink); tri.userData.own = true; tri.position.set(-0.08 * w, -0.04, 0.003); sh.add(tri);
    } }
  // ---- the collar (after it flies) ----
  { const c = collar(F, camD); if (c) { const t = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.03, 8, 24), M.gold); t.userData.own = true;
    t.position.set(...c.C); t.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), v(c.up).normalize()); t.castShadow = false; g.add(t); } }   // O67 F7: no ring shadow on the sand apart from the ring
  // ---- the tiny flag ----
  { const f = flag(F, camD); if (f) { const fl = new THREE.Group(); own(fl);
    const st = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.32, 6), M.stick); st.position.y = 0.16; fl.add(st);
    const pn = new THREE.Mesh(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0.32, 0), new THREE.Vector3(0.14, 0.27, 0), new THREE.Vector3(0, 0.22, 0)]), M.pennant);
    pn.geometry.computeVertexNormals(); fl.add(pn); orient(fl, f.base, f.up); own(fl); g.add(fl); } }
  // ---- the ground events ----
  const strips = S.stripOpacity(F); if (strips > 0) S.STRIPS.forEach((st) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(st.x[1] - st.x[0], st.z * 2), M.strip); m.userData.own = true; m.rotation.x = -Math.PI / 2;
    m.position.set((st.x[0] + st.x[1]) / 2, ROAD.rise + 0.011, 0); m.renderOrder = 1; m.receiveShadow = true; g.add(m); });
  const w = S.wave(F); if (w.visible) {                                 // OWNER CHANGE 4: piled against the runner front, growing
    WAVE_MESH ??= buildWave(); WAVE_MESH.scale.set(w.depth, w.h, S.WAVE.width / 2); WAVE_MESH.position.set(w.back - 0.18, ROAD.rise, 0); g.add(WAVE_MESH);   // O71: grainy, ridged, heaped
  }
  const ca = S.castle(F); if (ca.visible) {                              // row 25: Bek's wet-sand castle
    const c = S.CASTLE, y0 = floorY(c.at[0], c.at[1]), h = c.h * ca.k, cg = new THREE.Group(); own(cg);
    const body = new THREE.Mesh(new THREE.CylinderGeometry(c.r * 0.85, c.r, Math.max(0.01, h * 0.7), 14), M.wetSand); body.position.y = h * 0.35; cg.add(body);
    for (let i = 0; i < 4; i++) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.05, Math.max(0.005, h * 0.18), 0.05), M.wetSand); const a = i * Math.PI / 2;
      t.position.set(Math.cos(a) * c.r * 0.7, h * 0.79, Math.sin(a) * c.r * 0.7); cg.add(t); }
    cg.position.set(c.at[0], y0, c.at[1]); own(cg); g.add(cg);
  }
  const so = S.soup(F); if (so.r > 0.01) {                               // row 27: too much water
    const m = new THREE.Mesh(new THREE.CircleGeometry(so.r, 28), M.soup); m.userData.own = true; m.rotation.x = -Math.PI / 2;
    const sa = soupAt(); m.position.set(sa[0], ROAD.rise + 0.013, sa[1]); m.renderOrder = 2; g.add(m);
    if (so.bubbles > 0) for (let i = 0; i < 5; i++) { const ph = ((F * 0.06 + i * 0.37) % 1), bb = new THREE.Mesh(new THREE.SphereGeometry(0.025 * Math.sin(Math.PI * ph) + 0.004, 8, 6), M.soup); bb.userData.own = true;
      bb.position.set(sa[0] + 0.25 * Math.cos(i * 2.4) * so.r / S.SOUP.r, ROAD.rise + 0.015, sa[1] + 0.25 * Math.sin(i * 2.4) * so.r / S.SOUP.r); g.add(bb); }
  }
  const sw = sweat(F, camD); if (sw) { const d = new THREE.Mesh(new THREE.SphereGeometry(0.063, 12, 10), M.sweat); d.userData.own = true; d.position.set(...sw.pos); d.scale.set(sw.k, 1.5 * sw.k, sw.k); g.add(d); }
  S.PUFFS.forEach(([x, z, f0]) => { const t = (F - f0) / 14; if (t < 0 || t > 1) return;
    for (let i = 0; i < 4; i++) { const p = new THREE.Mesh(new THREE.SphereGeometry(0.12 + 0.18 * t, 10, 8), M.puff); p.userData.own = true;
      p.position.set(x + 0.3 * Math.cos(i * 1.7) * t, ROAD.rise + 0.1 + 0.25 * t, z + 0.3 * Math.sin(i * 1.7) * t); (p.material as THREE.MeshBasicMaterial).opacity = 0.5 * (1 - t); g.add(p); } });
  MARKERS ??= buildMarkers(); g.add(MARKERS);
  void JUG;
  return g;
}
export function disposeProps7(g: THREE.Object3D) {
  g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && m.userData.own && m.geometry) m.geometry.dispose(); });
  if (JUG_MESH) g.remove(JUG_MESH); if (MARKERS) g.remove(MARKERS); if (BOWL_MESH) g.remove(BOWL_MESH); if (WAVE_MESH) g.remove(WAVE_MESH);
}
