// "The Man With a Window in His Stomach": original 61 s short. Sets A (Mackinac trading post, lake, fort),
// B (post interior / surgery), C (keyword board), D (cemetery). One world, posed per frame from SHOTS.
import * as THREE from "three";
import { Batch, lam, prop, boxGeo, quad, V } from "./engine/kit.js";
import { grassHD, planksHD, beamHD, stoneHD, roofHD, waterFar, rep, ctex } from "./engine/paint.js";
import { Pen, fxBurst, fxPuff, fxStars, fxSweat, fxNote } from "./engine/toon.js";
import { twoTone } from "./engine/shade.js";

export const FPS = 30, TOTAL = 1836;
const clamp01 = (x) => Math.max(0, Math.min(1, x));
const glide = (u) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
const hh = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const q = (v, n = 30) => Math.round(v * n) / n;

// ---------------- cast ----------------
const O = {
  alexis: { jacket: "#3f78c0", pants: "#6a4a32", boots: "#3a2a22", hat: "cap", cap: "#d2402f", sash: "#d2402f", buttons: "#f1efe6" },
  alexisOld: { jacket: "#6d8fb3", pants: "#5a4a3a", boots: "#3a2a22", hat: "cap", cap: "#9e4a3e", moustache: "#ececec", sash: "#a8453a", buttons: "#f1efe6" },
  beau: { jacket: "#2c3f66", pants: "#2c3f66", boots: "#22202a", hat: "cap", cap: "#26324d", buttons: "#e8c45a", moustache: "#4a3020", build: "stout" },
  beauCiv: { jacket: "#5a4636", pants: "#3b3f52", boots: "#22202a", hat: "tophat", buttons: "#cfc6b0", moustache: "#6a6a6a", build: "stout" },
  trader: { jacket: "#7a8f3a", pants: "#5a4630", boots: "#3a2a22", hat: "hair", hair: "#3d2314", belt: "#e0a33a", rifle: true },
  trader2: { jacket: "#b4683a", pants: "#4a3f35", boots: "#3a2a22", hat: "cap", cap: "#3d5f8f", buttons: "#e8dcc0" },
  wife: { jacket: "#b85f8f", pants: "#3b3f52", boots: "#4a3426", hat: "bonnet", dress: "#b85f8f" },
  doc1: { jacket: "#2f2f3a", pants: "#2a2a30", boots: "#1a1a20", hat: "tophat", buttons: "#bdbdbd", moustache: "#3a2a20" },
  doc2: { jacket: "#3a2f45", pants: "#2a2a30", boots: "#1a1a20", hat: "tophat", buttons: "#bdbdbd" },
  son: { jacket: "#c9873a", pants: "#4a3f35", boots: "#3a2a22", hat: "hair", hair: "#5a3b2a", build: "kid" },
  mourner: { jacket: "#2d2a3a", pants: "#2a2a30", boots: "#1a1a20", hat: "bonnet", dress: "#2d2a3a" },
};
const LID = [0.5, 1, 1, 0.5];
const blinkAt = (f, i) => {
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 600; n++) { const k = f - s; if (k >= 0 && k < 4) return LID[k]; s += Math.round(22 + 50 * hh(i * 31 + n, 13)); }
  return 0;
};
/** a character: id picks outfit + seed; every person breathes (bob) and blinks */
const who = { alexis: 3, alexisOld: 3, beau: 5, beauCiv: 5, trader: 2, trader2: 6, wife: 4, doc1: 7, doc2: 1, son: 2, mourner: 6 };
const P = (f, id, x, z, opts = {}, extra = {}) => {
  const seed = who[id] ?? 1, y = extra.y ?? 0;
  const bob = extra.noBob ? 0 : 0.008 * Math.sin(f * 0.21 + seed * 1.7);
  const o = { mode: "stand", ...opts, blink: opts.blink ?? blinkAt(f, seed * 7) };
  return { o: O[id], okey: id, x, y: y + bob, z, seed, opts: o, ...extra };
};
const walker = (f, id, x, z, dist, opts = {}, extra = {}) => P(f, id, x, z, { mode: "march", phase: dist / 1.6, stride: 1, ...opts }, { side: true, noBob: true, ...extra });

// ---------------- painted cards ----------------
const textCard = (lines, { w = 1024, h = 512, bg = null, fg = "#ffffff", font = 150, red = null, tally = 0 } = {}) => (p) => {
  const g = p.g;
  if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.lineWidth = 14; g.strokeStyle = "#1d1320"; g.strokeRect(7, 7, w - 14, h - 14); }
  g.textAlign = "center"; g.textBaseline = "middle";
  lines.forEach((t, i) => {
    const fs = i === 0 ? font : font * 0.45, y = h / 2 + (i - (lines.length - 1) / 2) * font * 0.85;
    g.font = `900 ${fs}px "DejaVu Sans", Arial, sans-serif`;
    g.lineWidth = fs * 0.12; g.strokeStyle = "#140c18"; g.strokeText(t, w / 2, y); g.fillStyle = fg; g.fillText(t, w / 2, y);
  });
  if (tally) { g.strokeStyle = "#ffffff"; g.lineWidth = 9; g.lineCap = "round";
    for (let i = 0; i < tally; i++) { const gx = 120 + Math.floor(i / 5) * 150, k = i % 5;
      g.beginPath(); if (k < 4) { g.moveTo(gx + k * 24, h - 130); g.lineTo(gx + k * 24 + 4, h - 50); } else { g.moveTo(gx - 14, h - 60); g.lineTo(gx + 100, h - 120); } g.stroke(); } }
  if (red) { g.strokeStyle = red; g.lineWidth = 16; g.lineJoin = "round"; g.beginPath(); g.moveTo(140, h - 120); g.lineTo(300, h - 160); g.lineTo(460, h - 110); g.lineTo(640, h - 140); g.stroke(); }
};
const xMark = (p) => { for (const [a, b] of [[[60, 60], [440, 440]], [[440, 60], [60, 440]]]) { p.stroke([a, b], 78, "#ffffff"); p.stroke([a, b], 56, "#d42f2f"); } };
const fxBubble = (p) => { p.ell(64, 64, 50, 50, "rgba(214,236,170,0.85)", 7); p.ell(46, 44, 12, 9, "#ffffff", 0); };
const fxFlame = (k) => (p) => { p.ell(64, 120 - k * 4, 30, 70 + k * 8, "#ffb43a", 6); p.ell(64, 140, 15, 36, "#fff2a0", 0); };
const fxMoney = (p) => { p.ell(80, 80, 60, 60, "#f0c341", 8); p.g.font = "900 70px DejaVu Sans"; p.g.textAlign = "center"; p.g.textBaseline = "middle"; p.g.fillStyle = "#8a5a10"; p.g.fillText("$", 80, 84); };
const fxLetter = (p) => { p.poly([[10, 20], [190, 20], [190, 130], [10, 130]], "#f4ecd6", 7); p.stroke([[10, 20], [100, 85], [190, 20]], 6); };
const fxMeat = (p) => { p.ell(100, 70, 80, 55, "#c0473f", 8); p.ell(78, 58, 22, 14, "#f3c9bd", 0); };
const fxLeaf = (p) => { p.ell(40, 40, 30, 16, "#d98a2c", 5, 0, 360, 30); };
const fxDocWindow = (p) => { // carved little window on the tombstone: frame + cross bars + shutters closed
  p.poly([[40, 30], [216, 30], [216, 226], [40, 226]], "#8d8e96", 9); p.poly([[58, 48], [198, 48], [198, 208], [58, 208]], "#5d5e68", 6);
  p.stroke([[128, 48], [128, 208]], 9); p.stroke([[58, 128], [198, 128]], 9); };

// ---------------- sets ----------------
const BX = 100, CX = -100, DZ = 100; // zone origins: B interior at x=100, C board at x=-100, D cemetery at z=+100
const dyn = {};
export const build = (root, world) => {
  const b = new Batch();
  const M = {
    grass: lam("grassM", () => ({ map: rep(grassHD(), 120, 120), color: "#bdbf92" })),
    sand: lam("sandM", () => ({ color: "#dcc38c" })),
    plank: lam("plankM", () => ({ map: rep(planksHD(), 1, 1), color: "#e8d2b4" })),
    plankDark: lam("plankDk", () => ({ map: rep(planksHD(), 1, 1), color: "#a8805e" })),
    floor: lam("floorM", () => ({ map: rep(planksHD(), 3, 3), color: "#c89a6c" })),
    beam: lam("beamM", () => ({ map: beamHD() })),
    roof: lam("roofM", () => ({ map: roofHD("#7d7f8c", true), side: THREE.DoubleSide })),
    roofR: lam("roofR", () => ({ map: roofHD("#b8644f"), side: THREE.DoubleSide })),
    white: lam("fortW", () => ({ map: stoneHD("fortW", ["#efe8da", "#e6dfd0", "#f2ecdf", "#ddd5c4"], "#b8ad9a") })),
    stone: lam("graveS", () => ({ map: stoneHD("graveS", ["#b8b6b0", "#aeaca6", "#c2c0ba", "#a6a49e"], "#8a8882") })),
    hill: lam("hillM", () => ({ map: rep(grassHD(), 30, 30), color: "#a9be82" })),
    slate: lam("slateM", () => ({ color: "#2e3538" })),
    dark: lam("darkM", () => ({ color: "#2a2228" })),
    iron: lam("ironM", () => ({ color: "#3d414c" })),
    glass: lam("glassM", () => ({ color: "#9fd0c4" })),
    red: lam("redM", () => ({ color: "#b8433f" })),
    canoe: lam("canoeM", () => ({ color: "#b07a48" })),
    win: lam("winM", () => ({ color: "#fff1c8", emissive: "#5a4a2a" })),
    millS: lam("millS", () => ({ map: stoneHD("millS"), color: "#d8d2c4" })),
    soil: lam("soilM", () => ({ color: "#6b4a34" })),
    flag: lam("flagM", () => ({ color: "#c83a3a", side: THREE.DoubleSide })),
  };
  // ground everywhere (zone B and C sit on it too, hidden by their walls)
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(1400, 1400), M.grass); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; root.add(ground);
  // ---- A: lake, beach, fort on the bluff, the post ----
  const lakeTex = null;
  const lake = new THREE.Mesh(new THREE.PlaneGeometry(1400, 700), twoTone(new THREE.MeshLambertMaterial({ color: "#3f93c4" })));
  lake.rotation.x = -Math.PI / 2; lake.position.set(0, 0.05, -24 - 350); lake.receiveShadow = true; root.add(lake); dyn.lakeTex = lakeTex;
  const beach = new THREE.Mesh(new THREE.PlaneGeometry(400, 9), M.sand); beach.rotation.x = -Math.PI / 2; beach.position.set(0, 0.02, -21); beach.receiveShadow = true; root.add(beach);
  // store: clapboard walls, grey shingle gable roof, porch, door, windows
  const sx = 0, sz = -9, sw = 10, sd = 6, sh = 3.4;
  b.add(boxGeo(V(sx - sw / 2, 0, sz - sd / 2), V(sx + sw / 2, sh, sz + sd / 2), 2.2), M.plank);
  const rh = 2.2, ov = 0.5;
  b.add(quad(V(sx - sw / 2 - ov, sh - 0.1, sz + sd / 2 + ov), V(sx + sw / 2 + ov, sh - 0.1, sz + sd / 2 + ov), V(sx + sw / 2 + ov, sh + rh, sz), V(sx - sw / 2 - ov, sh + rh, sz), 4, 2), M.roof);
  b.add(quad(V(sx + sw / 2 + ov, sh - 0.1, sz - sd / 2 - ov), V(sx - sw / 2 - ov, sh - 0.1, sz - sd / 2 - ov), V(sx - sw / 2 - ov, sh + rh, sz), V(sx + sw / 2 + ov, sh + rh, sz), 4, 2), M.roof);
  for (const s of [-1, 1]) { const g = new THREE.BufferGeometry(); const x = sx + s * sw / 2;
    g.setAttribute("position", new THREE.Float32BufferAttribute([x, sh, sz - sd / 2, x, sh, sz + sd / 2, x, sh + rh, sz], 3)); g.computeVertexNormals();
    g.setAttribute("uv", new THREE.Float32BufferAttribute([0, 0, 2, 0, 1, 1], 2)); b.add(g, M.plank); }
  b.add(boxGeo(V(sx - sw / 2 - 0.3, 0, sz + sd / 2), V(sx + sw / 2 + 0.3, 0.32, sz + sd / 2 + 2.2), 2), M.floor); // porch deck
  for (const px of [-5.1, -1.8, 1.8, 5.1]) b.add(boxGeo(V(sx + px - 0.09, 0.32, sz + sd / 2 + 2.0), V(sx + px + 0.09, 2.9, sz + sd / 2 + 2.18)), M.beam);
  b.add(quad(V(sx - sw / 2 - 0.4, 2.85, sz + sd / 2 + 2.4), V(sx + sw / 2 + 0.4, 2.85, sz + sd / 2 + 2.4), V(sx + sw / 2 + 0.4, 3.25, sz + sd / 2), V(sx - sw / 2 - 0.4, 3.25, sz + sd / 2), 4, 1), M.roof);
  b.add(boxGeo(V(sx - 0.65, 0.32, sz + sd / 2 - 0.02), V(sx + 0.65, 2.5, sz + sd / 2 + 0.04)), M.dark);
  for (const wx of [-3.2, 3.2]) { b.add(boxGeo(V(sx + wx - 0.75, 1.2, sz + sd / 2 - 0.02), V(sx + wx + 0.75, 2.4, sz + sd / 2 + 0.05)), M.win);
    b.add(boxGeo(V(sx + wx - 0.04, 1.2, sz + sd / 2 + 0.05), V(sx + wx + 0.04, 2.4, sz + sd / 2 + 0.08)), M.beam); }
  // barrels and crates on the porch, canoes on the beach
  for (const [x, z] of [[-4.2, -2.6], [-3.6, -2.1], [4.4, -2.4]]) { const c = new THREE.CylinderGeometry(0.33, 0.33, 0.85, 14); b.add(c, M.plankDark, new THREE.Matrix4().makeTranslation(sx + x, 0.32 + 0.43, sz + sd / 2 + 2 + z + 2.6 - 2)); }
  b.add(boxGeo(V(3.5, 0.32, -3.2), V(4.3, 1.0, -2.5), 0.7), M.plank);
  for (const [x, r] of [[-9, 0.2], [-6.5, -0.15], [7, 0.1]]) { const c = new THREE.CapsuleGeometry(0.42, 4.2, 4, 10); c.rotateZ(Math.PI / 2); c.scale(1, 0.55, 1);
    b.add(c, M.canoe, new THREE.Matrix4().makeRotationY(r).setPosition(x, 0.2, -19.5)); }
  // the bluff and the white fort
  const hill = new THREE.Mesh(new THREE.SphereGeometry(60, 48, 24), M.hill); hill.position.set(-45, -38, -78); hill.receiveShadow = true; root.add(hill);
  for (const [x0, x1, z0, z1] of [[-62, -28, -70, -68], [-62, -28, -86, -84], [-62, -60, -86, -68], [-30, -28, -86, -68]]) b.add(boxGeo(V(x0, 17, z0), V(x1, 21.5, z1), 3), M.white);
  b.add(boxGeo(V(-52, 17, -82), V(-40, 25, -74), 3), M.white);
  b.add(quad(V(-53, 25, -73), V(-39, 25, -73), V(-39, 28, -78), V(-53, 28, -78), 4, 2), M.roofR);
  b.add(quad(V(-39, 25, -83), V(-53, 25, -83), V(-53, 28, -78), V(-39, 28, -78), 4, 2), M.roofR);
  b.add(boxGeo(V(-35.1, 21.5, -69.1), V(-34.9, 31, -68.9)), M.beam);
  const flag = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 2, 8, 1), M.flag); flag.position.set(-33.4, 30, -69); root.add(flag); dyn.flag = flag;
  // pines and oaks around
  for (let i = 0; i < 46; i++) {
    const a = hh(i, 1), x = (a - 0.5) * 140, z = -14 - hh(i, 2) * 30, hgt = 6 + hh(i, 3) * 6;
    if (Math.abs(x) < 11 && z > -16) continue;
    prop(b, {}, hh(i, 4) < 0.65 ? "tree_cone" : "tree_oak", x, 0, z, hgt);
  }
  for (let i = 0; i < 18; i++) { const x = (hh(i, 7) - 0.5) * 120, z = 18 + hh(i, 8) * 40; if (Math.abs(x) < 14) continue; prop(b, {}, "tree_oak", x, 0, z, 6 + hh(i, 9) * 4); }
  // millstone (zone A, beside the store)
  const mb = new THREE.CylinderGeometry(1.1, 1.2, 0.55, 28); b.add(mb, M.millS, new THREE.Matrix4().makeTranslation(9, 0.275, -2));
  const top = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, 0.4, 28), M.millS); top.position.set(9, 0.75, -2); top.castShadow = true; top.receiveShadow = true; root.add(top); dyn.mill = top;
  const handle = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.7, 0.12), M.beam); handle.position.set(0.75, 0.45, 0); top.add(handle);
  b.add(boxGeo(V(8.0, 0.95, -2.3), V(8.4, 1.1, -1.9)), M.red); // a chunk of beef on the millstone
  // ---- B: interior of the post / surgery ----
  b.add(boxGeo(V(BX - 7, -0.05, -6), V(BX + 7, 0.02, 6), 3), M.floor);
  b.add(boxGeo(V(BX - 7, 0, -6.2), V(BX + 7, 3.6, -6), 2.2), M.plankDark);
  for (const s of [-1, 1]) b.add(boxGeo(V(BX + s * 7 - 0.1, 0, -6.2), V(BX + s * 7 + 0.1, 3.6, 6)), M.plankDark);
      b.add(boxGeo(V(BX + 1.3, 1.3, -6.05), V(BX + 3.1, 2.7, -5.95)), M.win); // window
  b.add(boxGeo(V(BX + 2.17, 1.3, -5.95), V(BX + 2.23, 2.7, -5.9)), M.beam); b.add(boxGeo(V(BX + 1.3, 1.97, -5.95), V(BX + 3.1, 2.03, -5.9)), M.beam);
  // shelves with jars and bottles
  for (const y of [1.3, 1.95, 2.6]) { b.add(boxGeo(V(BX - 5.5, y, -6), V(BX - 1.5, y + 0.06, -5.6)), M.beam);
    for (let i = 0; i < 7; i++) { const c = new THREE.CylinderGeometry(0.11, 0.11, 0.3 + hh(i, y) * 0.15, 10);
      b.add(c, hh(i, y * 3) < 0.5 ? M.glass : M.red, new THREE.Matrix4().makeTranslation(BX - 5.2 + i * 0.55, y + 0.2, -5.8)); } }
  b.add(boxGeo(V(BX - 6, 0, -4.8), V(BX - 3, 1.05, -4.0), 0.8), M.plank); // counter
  for (const [x, z] of [[5.8, -5.2], [5.0, -5.4], [5.9, -4.4]]) b.add(new THREE.CylinderGeometry(0.35, 0.35, 0.9, 14), M.plankDark, new THREE.Matrix4().makeTranslation(BX + x, 0.45, z));
  // surgery table + side table with candle
  b.add(boxGeo(V(BX - 1.1, 0.78, -0.45), V(BX + 1.1, 0.88, 0.45), 1), M.plank);
  for (const x of [-1, 1]) for (const z of [-0.35, 0.35]) b.add(boxGeo(V(BX + x - 0.05, 0, z - 0.05), V(BX + x + 0.05, 0.78, z + 0.05)), M.beam);
  b.add(boxGeo(V(BX + 1.6, 0.0, -1.2), V(BX + 2.4, 0.85, -0.6), 0.8), M.plank);
  b.add(new THREE.CylinderGeometry(0.06, 0.06, 0.25, 10), lam("wax", () => ({ color: "#f6efd8" })), new THREE.Matrix4().makeTranslation(BX + 2.0, 0.97, -0.9));
  // desk with letters (older Beaumont)
  b.add(boxGeo(V(BX + 3.5, 0.78, 2.0), V(BX + 5.5, 0.86, 3.0), 1), M.plank);
  for (const x of [3.6, 5.4]) for (const z of [2.1, 2.9]) b.add(boxGeo(V(BX + x - 0.05, 0, z - 0.05), V(BX + x + 0.05, 0.78, z + 0.05)), M.beam);
  // ---- C: keyword board on a wooden wall, table with vinegar pot ----
  b.add(boxGeo(V(CX - 6, 0, -1.2), V(CX + 6, 6, -1.0), 2), M.plankDark);
  b.add(boxGeo(V(CX - 1.65, 1.5, -1.0), V(CX + 1.65, 4.6, -0.94)), M.slate);
  b.add(boxGeo(V(CX - 1.8, 1.4, -1.0), V(CX + 1.8, 1.5, -0.9)), M.beam); b.add(boxGeo(V(CX - 1.8, 4.6, -1.0), V(CX + 1.8, 4.7, -0.9)), M.beam);
  b.add(boxGeo(V(CX - 6, 0.9, -1.0), V(CX + 6, 1.0, 1.6), 1), M.floor); b.add(boxGeo(V(CX - 6, 0, -0.9), V(CX + 6, 0.9, 1.5), 1), M.plankDark);
  const pot = new THREE.CylinderGeometry(0.55, 0.42, 0.7, 24, 1, true); b.add(pot, M.iron, new THREE.Matrix4().makeTranslation(CX + 1.6, 1.35, 0.4));
  const liquid = new THREE.CircleGeometry(0.52, 24); liquid.rotateX(-Math.PI / 2); b.add(liquid, lam("vin", () => ({ color: "#c9b25a" })), new THREE.Matrix4().makeTranslation(CX + 1.6, 1.62, 0.4));
  // ---- D: cemetery on a hillside, chapel, crosses, two headstones ----
  for (let i = -6; i <= 6; i++) b.add(boxGeo(V(i * 2.2 - 0.06, 0, DZ - 6.06), V(i * 2.2 + 0.06, 1.0, DZ - 5.94)), M.beam);
  b.add(boxGeo(V(-13.2, 0.75, DZ - 6.03), V(13.2, 0.85, DZ - 5.97)), M.beam);
  b.add(boxGeo(V(5, 0, DZ - 14), V(10, 4, DZ - 9), 2), M.white);
  b.add(quad(V(4.6, 4, DZ - 8.6), V(10.4, 4, DZ - 8.6), V(10.4, 6.2, DZ - 11.5), V(4.6, 6.2, DZ - 11.5), 3, 2), M.roofR);
  b.add(quad(V(10.4, 4, DZ - 14.4), V(4.6, 4, DZ - 14.4), V(4.6, 6.2, DZ - 11.5), V(10.4, 6.2, DZ - 11.5), 3, 2), M.roofR);
  b.add(boxGeo(V(7.43, 6.2, DZ - 11.57), V(7.57, 7.6, DZ - 11.43)), M.beam); b.add(boxGeo(V(7.0, 7.0, DZ - 11.55), V(8.0, 7.14, DZ - 11.45)), M.beam);
  for (let i = 0; i < 9; i++) { const x = -9 + i * 2.3, z = DZ - 3 - (i % 3) * 1.8; if (Math.abs(x) < 4.5 && z > DZ - 5) continue;
    b.add(boxGeo(V(x - 0.05, 0, z - 0.05), V(x + 0.05, 1.1, z + 0.05)), M.beam); b.add(boxGeo(V(x - 0.32, 0.72, z - 0.05), V(x + 0.32, 0.82, z + 0.05)), M.beam); }
  for (const x of [-2.2, 2.2]) { // headstones: rounded top
    const s = new THREE.Shape(); s.moveTo(-0.55, 0); s.lineTo(0.55, 0); s.lineTo(0.55, 1.05); s.absarc(0, 1.05, 0.55, 0, Math.PI, false); s.lineTo(-0.55, 0);
    const g = new THREE.ExtrudeGeometry(s, { depth: 0.22, bevelEnabled: false }); g.translate(0, 0, -0.11);
    b.add(g, M.stone, new THREE.Matrix4().makeTranslation(x, 0, DZ));
    b.add(boxGeo(V(x - 0.6, 0.0, DZ + 0.3), V(x + 0.6, 0.12, DZ + 2.2)), M.soil);
  }
  for (let i = 0; i < 22; i++) { const x = (hh(i, 21) - 0.5) * 70, z = DZ - 12 - hh(i, 22) * 26; if (Math.abs(x) < 12 && z > DZ - 16) continue; prop(b, {}, hh(i, 23) < 0.5 ? "tree_cone" : "tree_oak", x, 0, z, 6 + hh(i, 24) * 5); }
  for (const [x, z] of [[-8, DZ - 2], [11, DZ - 1], [-11.5, DZ - 7.5]]) prop(b, {}, "tree_oak", x, 0, z, 5.5);
  b.build(root);
};

// ---------------- shots ----------------
// cam keys: [{f, pos, look, fov, roll}] absolute frames; between keys a smootherstep glide; every hold creeps in 4 %
const K = (f, pos, look, fov = 38, roll = 0) => ({ f, pos, look, fov, roll });
const camAt = (keys, f, a, b) => {
  let c;
  if (f <= keys[0].f) c = keys[0];
  else if (f >= keys[keys.length - 1].f) c = keys[keys.length - 1];
  else for (let i = 0; i < keys.length - 1; i++) { const k0 = keys[i], k1 = keys[i + 1];
    if (f >= k0.f && f <= k1.f) { const u = glide((f - k0.f) / (k1.f - k0.f));
      c = { pos: lerp3(k0.pos, k1.pos, u), look: lerp3(k0.look, k1.look, u), fov: lerp(k0.fov, k1.fov, u), roll: lerp(k0.roll, k1.roll, u) }; break; } }
  const creep = 0.04 * clamp01((f - a) / Math.max(1, b - a));
  return { pos: lerp3(c.pos, c.look, creep), look: c.look, fov: c.fov, roll: c.roll };
};
const shake = (f, f0, amp = 0.05) => { const k = f - f0; if (k < 0 || k > 7) return [0, 0, 0]; const e = amp * (1 - k / 8); return [e * Math.sin(k * 7.1), e * Math.cos(k * 5.3), 0]; };
const deg = (d) => (d * Math.PI) / 180;
// zone-B shortcuts
const bx = (x) => BX + x, cx = (x) => CX + x;
const fx = (key, cw, ch, draw, x, y, z, w, h, more = {}) => ({ key, cw, ch, draw, x, y, z, w, h, ...more });
const sweatFx = (f, x, y, z) => fx(`sweat`, 64, 96, fxSweat, x + 0.27, y + 1.62 - ((f % 24) / 24) * 0.15, z + 0.05, 0.09, 0.135);
const starsFx = (f, x, y, z, s = 1) => fx(`stars${q((f % 30) / 30)}`, 420, 210, (p) => fxStars(p, q((f % 30) / 30)), x, y + 2.0 * s, z, 0.75 * s, 0.375 * s);
const burstFx = (u, x, y, z, w = 0.9, col) => fx(`burst${q(u)}${col || ""}`, 500, 500, (p) => fxBurst(p, q(u), col), x, y, z, w, w);
const puffFx = (u, x, y, z, w = 1) => fx(`puff${q(u)}`, 300, 300, (p) => fxPuff(p, q(u)), x, y, z, w, w, { soft: true });

export const SHOTS = [
  { a: 0, b: 45, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 12,
    cam: [K(0, [bx(0.55), 1.45, 3.1], [bx(0.15), 1.3, 0], 36), K(45, [bx(0.45), 1.42, 2.6], [bx(0.15), 1.3, 0], 36)],
    people: (f) => [P(f, "beau", bx(0), 0, { expr: "grin", prop: ["hold", "meat", 0.25 + 0.05 * Math.sin(f * 0.2)] })] },
  { a: 45, b: 80, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 10,
    cam: [K(45, [bx(0.05), 1.35, 1.9], [bx(0.05), 1.2, 0], 34), K(80, [bx(0.02), 1.15, 1.55], [bx(0.02), 1.0, 0], 34)],
    people: (f) => [P(f, "alexis", bx(0), 0, { expr: "nervous", hole: clamp01((f - 48) / 10) }), P(f, "beau", bx(0.42), 0.3, { expr: "grin", facing: -1, prop: ["hold", "meat", 0.1 + 0.5 * glide((f - 52) / 24)] }, { mirror: true })] },
  { a: 80, b: 101, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 12,
    cam: [K(80, [bx(-0.3), 0.85, 1.9], [bx(0), 1.5, 0], 34, deg(3)), K(101, [bx(-0.3), 0.9, 1.65], [bx(0), 1.52, 0], 34, deg(4))],
    people: (f) => [P(f, "alexis", bx(0), 0, { expr: f < 88 ? "shock" : "nervous", hole: 1 })], fx: (f) => [sweatFx(f, bx(0), 0, 0)] },
  { a: 101, b: 126, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 10, flashAt: 120,
    cam: [K(101, [bx(-0.6), 1.9, 4.2], [bx(-0.1), 1.25, 0], 38), K(126, [bx(-0.4), 2.1, 3.8], [bx(-0.1), 1.3, 0], 38)],
    people: (f) => [P(f, "alexis", bx(-0.7), 0, { expr: "nervous", hole: 1 }), P(f, "beau", bx(0.6), 0.2, { expr: "smile_closed", prop: ["hold", "notebook", 0.6 + 0.08 * Math.sin(f * 0.9)] })],
    fx: (f) => [starsFx(f, bx(0.6), 0, 0.2)] },
  // 5 establishing: crane down from the fort side to the post
  { a: 126, b: 170, light: "day", set: "A", sunAz: 150, sunEl: 45, dof: 0,
    cam: [K(126, [10, 12, 22], [-12, 8, -55], 44), K(170, [3, 3.0, 13], [0, 1.8, -8], 40)],
    people: (f) => [walker(f, "trader2", -6 + (f - 126) * 0.04, 1.5, (f - 126) * 0.04), walker(f, "trader", 7 - (f - 126) * 0.035, 3, (f - 126) * 0.035, {}, { mirror: true })] },
  // 6 Alexis strolls right along the porch front, camera tracks
  { a: 170, b: 230, light: "day", set: "A", sunAz: 150, sunEl: 45, dof: 12,
    cam: [K(170, [-3.9, 1.5, 4.6], [-3.9, 1.2, 0], 38), K(230, [-0.6, 1.5, 4.6], [-0.6, 1.2, 0], 38)],
    people: (f) => [walker(f, "alexis", -4.2 + (f - 170) * 0.055, 0, (f - 170) * 0.055, { expr: "smile" }), P(f, "trader", 0.9, -0.6, { expr: "neutral" }, { mirror: true })] },
  // 7 musket goes off
  { a: 230, b: 290, light: "day", set: "A", sunAz: 150, sunEl: 45, dof: 12, flashAt: 236, shakeAt: 236,
    cam: [K(230, [0.9, 1.4, 4.0], [0.9, 1.15, 0], 36), K(290, [0.9, 1.25, 3.4], [0.9, 0.9, 0], 36, deg(-4))],
    people: (f) => [P(f, "alexis", 0.3, 0, f < 238 ? { expr: "smile" } : f < 252 ? { expr: "shock", mode: "stand" } : { expr: "dazed", mode: "fall" }, f >= 252 ? { y: -0.15 } : {}),
      P(f, "trader", 1.7, -0.5, { expr: f < 236 ? "whistle" : "shock" }, { mirror: true })],
    fx: (f) => [...(f >= 236 && f < 250 ? [burstFx((f - 236) / 14, 1.25, 1.45, -0.3, 0.9, "#ffcf4a")] : []), ...(f >= 236 && f < 280 ? [puffFx((f - 236) / 44, 1.15, 1.45, -0.2, 0.8)] : []), ...(f >= 255 ? [starsFx(f, 0.3, -0.75, 0)] : [])] },
  // 8 Beaumont patches him up (OTS), Alexis lies on the table
  { a: 290, b: 350, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 12,
    cam: [K(290, [bx(1.7), 1.7, 2.9], [bx(0.1), 1.25, 0], 38), K(350, [bx(1.5), 1.6, 2.5], [bx(0.1), 1.25, 0], 38)],
    people: (f) => [P(f, "alexis", bx(-0.3), 0.0, { expr: "dazed", mode: "sit", hole: 0 }, { y: 0.55, noBlob: true }),
      P(f, "beau", bx(0.75), 0.45, { expr: "stern", prop: ["hold", "letter", 0.4 + 0.3 * Math.abs(Math.sin(f * 0.25))] }, { mirror: true })] },
  // 9 bird's eye: he sits up
  { a: 350, b: 380, light: "day", set: "B", sunAz: 150, sunEl: 60, dof: 0, flashAt: 0,
    cam: [K(350, [bx(0), 3.3, 0.9], [bx(0), 0.9, 0.05], 50), K(380, [bx(0), 3.2, 1.0], [bx(0), 0.9, 0.05], 48)],
    people: (f) => [P(f, "alexis", bx(0), 0, { expr: f < 362 ? "dazed" : "relief_open", mode: "sit", hole: 0 }, { y: 0.55 + 0.25 * glide((f - 352) / 10) })] },
  // 10 insert: bandage falls, hatch still open
  { a: 380, b: 426, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 14,
    cam: [K(380, [bx(-0.1), 1.05, 1.5], [bx(-0.05), 1.0, 0], 32), K(426, [bx(-0.08), 1.02, 1.05], [bx(-0.05), 1.0, 0], 30)],
    people: (f) => [P(f, "alexis", bx(0), 0, { expr: "nervous", hole: 1 })],
    fx: (f) => (f < 404 ? [fx("bandage", 200, 120, (p) => { p.poly([[10, 20], [190, 30], [185, 100], [12, 95]], "#f4f1e8", 7); p.stroke([[30, 40], [170, 50]], 5, "#d9c9b0"); }, bx(-0.08), 1.0 - 0.6 * glide((f - 388) / 16), 0.08, 0.3, 0.18)] : []) },
  // 11 the lid opens and closes like a window
  { a: 426, b: 481, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 12,
    cam: [K(426, [bx(0.25), 1.15, 1.6], [bx(0), 1.05, 0], 34), K(481, [bx(0.2), 1.35, 1.9], [bx(0), 1.35, 0], 36)],
    people: (f) => [P(f, "alexis", bx(0), 0, { expr: f < 450 ? "nervous" : "grin", hole: 0.5 + 0.5 * Math.sin((f - 426) * 0.22) })] },
  // 12 Beaumont sees an opportunity (lamp light, roll)
  { a: 481, b: 527, light: "lamp", set: "B", sunAz: 150, sunEl: 25, dof: 14,
    cam: [K(481, [bx(1.8), 1.55, 2.4], [bx(1.6), 1.45, 0], 34, 0), K(527, [bx(1.75), 1.52, 1.7], [bx(1.6), 1.5, 0], 32, deg(4))],
    people: (f) => [P(f, "beau", bx(1.6), 0, { expr: f < 495 ? "smile" : "grin", look: -0.6 })], fx: (f) => [starsFx(f, bx(1.6), 0, 0)] },
  // 13 handyman: wide two-shot in front of the porch
  { a: 527, b: 578, light: "day", set: "A", sunAz: 150, sunEl: 45, dof: 8,
    cam: [K(527, [-1.5, 1.7, 6.0], [0.2, 1.4, -1], 40), K(578, [-0.8, 1.6, 5.4], [0.2, 1.35, -1], 40)],
    people: (f) => [P(f, "alexis", -0.6, -0.6, { expr: "neutral", prop: ["hold", "shovel", 0.35] }), P(f, "beau", 1.1, -0.4, { expr: "grin", wave: 0.6 + 0.4 * Math.sin(f * 0.15) }, { mirror: true })] },
  // 14 ties beef, bread and cabbage to strings
  { a: 578, b: 657, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 12,
    cam: [K(578, [bx(-0.6), 1.25, 2.0], [bx(-0.6), 1.05, 0], 34), K(657, [bx(0.9), 1.25, 2.0], [bx(0.9), 1.05, 0], 34)],
    people: (f) => [P(f, "beau", bx(-0.9), 0, { expr: "smile", prop: ["hold", "meat", 0.3] }), P(f, "beau", bx(0.05), 0, { expr: "smile", prop: ["hold", "bread", 0.3] }, { seed: 5 }),
      P(f, "beau", bx(1.0), 0, { expr: "grin", prop: ["hold", "cabbage", 0.3] })].filter((p, i) => f >= 578 + i * 22 || i === 0) },
  // 15 lowers them into the stomach (low two-shot)
  { a: 657, b: 729, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 10,
    cam: [K(657, [bx(0.2), 0.75, 2.6], [bx(0.1), 1.35, 0], 36), K(729, [bx(0.15), 0.8, 2.2], [bx(0.1), 1.35, 0], 36, deg(-2))],
    people: (f) => [P(f, "alexis", bx(-0.35), 0, { expr: f < 690 ? "nervous" : "pained", hole: 1 }), P(f, "beau", bx(0.55), 0.3, { expr: "grin", facing: -1, prop: ["hold", f < 690 ? "cabbage" : "meat", 0.15] }, { mirror: true })],
    fx: (f) => [sweatFx(f, bx(-0.35), 0, 0)] },
  // 16 hour by hour: lamp, candle burns down, pulls a string out
  { a: 729, b: 798, light: "lamp", set: "B", sunAz: 150, sunEl: 25, dof: 12,
    cam: [K(729, [bx(1.0), 1.5, 3.0], [bx(0.9), 1.15, -0.6], 38), K(798, [bx(1.05), 1.45, 2.6], [bx(0.9), 1.15, -0.6], 38)],
    people: (f) => [P(f, "alexis", bx(0.1), -0.2, { expr: "pained", hole: 1 }), P(f, "beau", bx(1.0), 0.2, { expr: "stern", prop: ["hold", "meat", 0.6 - 0.4 * glide((f - 740) / 40)] }, { mirror: true })],
    fx: (f) => [fx(`flame${f % 4}`, 128, 256, fxFlame(f % 4), bx(2.0), 1.18 - 0.0006 * (f - 729), -0.9, 0.08, 0.16), fx("clock", 256, 256, (p) => { p.ell(128, 128, 110, 110, "#f4ecd6", 10); }, bx(2.0), 2.4, -5.8, 0.5, 0.5),
      fx(`hand${Math.floor((f - 729) / 3) % 12}`, 256, 256, (p) => { const a = (Math.floor((f - 729) / 3) % 12) / 12 * 6.283 - 1.57; p.stroke([[128, 128], [128 + 80 * Math.cos(a), 128 + 80 * Math.sin(a)]], 12); }, bx(2.0), 2.4, -5.78, 0.5, 0.5)] },
  // 17 board: 200+ EXPERIMENTS
  { a: 798, b: 850, light: "day", set: "C", sunAz: 150, sunEl: 40, dof: 0, flashAt: 798,
    cam: [K(798, [cx(0), 2.9, 10.4], [cx(0), 2.8, -1], 40), K(850, [cx(0), 2.9, 9.2], [cx(0), 2.8, -1], 40)],
    fx: (f) => [fx(`b200_${Math.min(40, Math.floor((f - 798) * 1.2))}`, 1024, 960, textCard(["200+", "EXPERIMENTS"], { w: 1024, h: 960, font: 300, tally: Math.min(30, Math.floor((f - 798) * 1.0)) }), cx(0), 3.05, -0.88, 3.1, 2.9, { yaw: 0 })] },
  // 18 Alexis hated it
  { a: 850, b: 880, light: "day", set: "B", sunAz: 150, sunEl: 40, dof: 12, shakeAt: 856,
    cam: [K(850, [bx(-0.25), 1.55, 1.7], [bx(0), 1.45, 0], 34), K(880, [bx(-0.2), 1.55, 1.45], [bx(0), 1.47, 0], 34, deg(-3))],
    people: (f) => [P(f, "alexis", bx(0), 0, { expr: "stern", hole: 0 })], fx: (f) => (f > 856 ? [fx("grr", 300, 300, (p) => { for (let i = 0; i < 3; i++) p.stroke([[60 + i * 70, 260], [100 + i * 70, 40]], 16, "#d42f2f"); }, bx(0.35), 2.05, 0.05, 0.35, 0.35)] : []) },
  // 19 ran away to Canada: canoe over the lake (golden)
  { a: 880, b: 918, light: "golden", set: "A", sunAz: 150, sunEl: 12, dof: 0,
    cam: [K(880, [-2, 2.2, -16], [-6, 0.8, -40], 40), K(918, [-3, 2.0, -18], [-9, 0.8, -42], 40)],
    people: (f) => { const x = -4 - (f - 880) * 0.09; return [P(f, "alexis", x, -36, { expr: "grin", mode: "sit", prop: ["hold", "paddle", 0.3 + 0.3 * Math.sin(f * 0.4)] }, { y: 0.0, noBlob: true, mirror: true })]; },
    canoe: (f) => [-4 - (f - 880) * 0.09, -36],
    fx: (f) => [fx(`ring${q(((f - 880) % 20) / 20)}`, 600, 600, (p) => { const g = p.g, u = ((f - 880) % 20) / 20; g.beginPath(); g.ellipse(300, 300, 60 + 200 * u, 60 + 200 * u, 0, 0, 6.3); g.strokeStyle = "#f6fcff"; g.lineWidth = 12 * (1 - u) + 3; g.stroke(); }, -3.4 - (f - 880) * 0.09, 0.08, -36, 2, 2, { flat: true, soft: true })] },
  // 20 tracked down and paid him to come back
  { a: 918, b: 981, light: "golden", set: "A", sunAz: -150, sunEl: 12, dof: 10,
    cam: [K(918, [2.4, 1.5, 4.2], [0.3, 1.3, -0.5], 38), K(981, [1.8, 1.45, 3.6], [0.3, 1.3, -0.5], 38)],
    people: (f) => [P(f, "alexis", -0.5, -0.5, { expr: f < 950 ? "stern" : "smile" }), P(f, "beau", 0.8, -0.3, { expr: "nervous", prop: ["hold", "coin", 0.2] }, { mirror: true })],
    fx: (f) => (f > 940 ? [fx("money", 160, 160, fxMoney, lerp(0.4, -0.2, glide((f - 940) / 20)), 1.3 + 0.2 * Math.sin((f - 940) * 0.3), -0.2, 0.25, 0.25)] : []) },
  // 21 ran again: low angle, he runs past
  { a: 981, b: 1036, light: "golden", set: "A", sunAz: -150, sunEl: 12, dof: 6,
    cam: [K(981, [-2.5, 0.5, 4.5], [0, 1.3, 0], 42, deg(2)), K(1036, [-2.0, 0.55, 4.2], [1.5, 1.3, 0], 42, deg(3))],
    people: (f) => [walker(f, "alexis", -3.0 + (f - 981) * 0.12, 0.4, (f - 981) * 0.12, { expr: "laugh", stride: 1.4 }), P(f, "beau", -3.5, -1.2, { expr: "shock", wave: 0.5 + 0.5 * Math.sin(f * 0.5) })],
    fx: (f) => [puffFx(((f - 981) % 12) / 12, -3.6 + (f - 981) * 0.12, 0.2, 0.5, 0.6)] },
  // 22 begged him for the rest of his life: older Beaumont at the desk with letters
  { a: 1036, b: 1087, light: "lamp", set: "B", sunAz: 150, sunEl: 25, dof: 12, flashAt: 1036,
    cam: [K(1036, [bx(4.4), 1.55, 5.2], [bx(4.5), 1.2, 2.5], 38), K(1087, [bx(4.45), 1.5, 4.6], [bx(4.5), 1.2, 2.5], 38)],
    people: (f) => [P(f, "beauCiv", bx(4.5), 2.2, { expr: "pained", prop: ["hold", "letter", 0.55 + 0.1 * Math.sin(f * 0.6)] })],
    fx: (f) => Array.from({ length: Math.min(9, 2 + Math.floor((f - 1036) / 6)) }, (_, i) => fx("letter", 200, 150, fxLetter, bx(3.8 + (i % 3) * 0.3), 0.9 + Math.floor(i / 3) * 0.05, 2.6 + (i % 2) * 0.1, 0.3, 0.22, { flat: true, rot: hh(i, 3) - 0.5 })) },
  // 23 proved something huge (night-blue)
  { a: 1087, b: 1148, light: "night", set: "B", sunAz: 150, sunEl: 35, dof: 12,
    cam: [K(1087, [bx(-0.3), 1.35, 2.6], [bx(0), 1.45, 0], 36), K(1148, [bx(-0.25), 1.45, 1.8], [bx(0), 1.5, 0], 34, deg(-3))],
    people: (f) => [P(f, "beau", bx(0), 0, { expr: "stern", prop: ["hold", "notebook", 0.7] })], fx: (f) => [starsFx(f, bx(0), 0, 0)] },
  // 24 the millstone grinds (night)
  { a: 1148, b: 1210, light: "night", set: "A", sunAz: 150, sunEl: 35, dof: 14, mill: true,
    cam: [K(1148, [11.2, 2.4, 1.4], [9, 0.8, -2], 40), K(1210, [10.6, 2.0, 0.7], [9, 0.8, -2], 40)] },
  // 25 It doesn't: red X
  { a: 1210, b: 1226, light: "night", set: "A", sunAz: 150, sunEl: 35, dof: 14, mill: true, shakeAt: 1212,
    cam: [K(1210, [9, 3.4, 1.6], [9, 0.8, -2], 40), K(1226, [9, 3.3, 1.4], [9, 0.8, -2], 40)],
    fx: (f) => [fx("xmark", 500, 500, xMark, 9, 1.6, -1.4, 2.2 * (1 + 0.4 * (1 - glide((f - 1210) / 5))), 2.2 * (1 + 0.4 * (1 - glide((f - 1210) / 5))))] },
  // 26 ACID: board + bubbling vinegar pot
  { a: 1226, b: 1310, light: "night", set: "C", sunAz: 150, sunEl: 40, dof: 6,
    cam: [K(1226, [cx(0), 2.8, 10.4], [cx(0), 2.6, -1], 40), K(1310, [cx(0.5), 2.5, 8.8], [cx(0.4), 2.3, -0.5], 40)],
    fx: (f) => [fx("acid", 1024, 960, textCard(["ACID", "like strong", "vinegar"], { w: 1024, h: 960, font: 330, fg: "#c8f26a" }), cx(0), 3.05, -0.88, 3.1, 2.9, { yaw: 0 }),
      ...Array.from({ length: 6 }, (_, i) => { const u = ((f * 0.04 + hh(i, 4)) % 1); return fx("bubble", 128, 128, fxBubble, cx(1.6 + (hh(i, 5) - 0.5) * 0.7), 1.64 + u * 0.5, 0.4 + (hh(i, 6) - 0.5) * 0.5, 0.09 * (1 - u * 0.5), 0.09 * (1 - u * 0.5)); }),
      fx(`meatpot${q(1 - glide((f - 1240) / 60), 10)}`, 200, 140, fxMeat, cx(1.6), 1.68, 0.45, 0.4 * (1 - 0.7 * glide((f - 1240) / 60)) + 0.05, 0.28 * (1 - 0.7 * glide((f - 1240) / 60)) + 0.04)] },
  // 27 stomach juice in a jar: insert then pull back to two-shot
  { a: 1310, b: 1418, light: "lamp", set: "B", sunAz: 150, sunEl: 30, dof: 12,
    cam: [K(1310, [bx(0.72), 1.32, 1.1], [bx(0.68), 1.25, 0], 32), K(1352, [bx(0.72), 1.3, 1.0], [bx(0.68), 1.25, 0], 32), K(1395, [bx(0.3), 1.55, 3.4], [bx(0.2), 1.3, 0], 38), K(1418, [bx(0.3), 1.55, 3.2], [bx(0.2), 1.3, 0], 38)],
    people: (f) => [P(f, "beau", bx(0.4), 0.1, { expr: f < 1380 ? "smile" : "laugh", prop: ["hold", "jar", 0.45] }), P(f, "alexis", bx(-0.6), -0.1, { expr: "nervous", hole: 0 })],
    fx: (f) => [fx(`jarmeat${q(1 - glide((f - 1318) / 70), 12)}`, 200, 140, fxMeat, bx(0.68), 1.19, 0.16, 0.05 + 0.05 * (1 - glide((f - 1318) / 70)), 0.035 + 0.035 * (1 - glide((f - 1318) / 70))),
      ...(f > 1395 ? [starsFx(f, bx(0.4), 0, 0.1)] : [])] },
  // 28 father of stomach science: low hero shot, doctors applaud
  { a: 1418, b: 1480, light: "golden", set: "A", sunAz: -150, sunEl: 14, dof: 8,
    cam: [K(1418, [0.6, 0.45, 3.6], [0.2, 1.8, -0.5], 44, deg(-3)), K(1480, [0.5, 0.5, 3.1], [0.2, 1.85, -0.5], 44, deg(-4))],
    people: (f) => [P(f, "beau", 0.2, -0.5, { expr: "laugh", wave: 1 }), P(f, "doc1", -1.4, -1.6, { expr: "grin", wave: 0.5 + 0.5 * Math.sin(f * 0.9) }), P(f, "doc2", 1.7, -1.8, { expr: "smile_closed", wave: 0.5 + 0.5 * Math.sin(f * 0.9 + 1) }, { mirror: true })],
    fx: (f) => [fx("father", 1024, 300, textCard(["FATHER OF", "STOMACH SCIENCE"], { w: 1024, h: 300, font: 120, fg: "#ffe27a" }), 0.2, 3.25, -0.6, 2.6, 0.76, { yaw: Math.atan2(0.6 - 0.2, 3.6 + 0.6) }), ...(f % 20 < 10 ? [starsFx(f, 0.2, 0.3, -0.5)] : [])] },
  // 29 Now the twist: music stops, push in with roll on the empty cemetery path
  { a: 1480, b: 1505, light: "golden", set: "D", sunAz: 150, sunEl: 12, dof: 10, flashAt: 1480,
    cam: [K(1480, [0, 1.6, DZ + 9], [0, 1.1, DZ], 40, 0), K(1505, [0, 1.3, DZ + 5.0], [0, 0.9, DZ], 36, deg(5))] },
  // 30 Beaumont's headstone 1853
  { a: 1505, b: 1569, light: "golden", set: "D", sunAz: 150, sunEl: 12, dof: 12,
    cam: [K(1505, [-1.3, 1.15, DZ + 3.8], [-2.2, 0.95, DZ], 34), K(1569, [-1.5, 1.1, DZ + 3.2], [-2.2, 1.0, DZ], 34)],
    fx: (f) => [fx("stoneB", 512, 512, textCard(["W. BEAUMONT", "1785 - 1853"], { w: 512, h: 512, font: 62, fg: "#3a3a42" }), -2.2, 1.05, DZ + 0.12, 0.95, 0.95, { yaw: 0 }),
      fx(`leaf${(f >> 2) % 8}`, 80, 80, fxLeaf, -1.2 + 0.3 * Math.sin(f * 0.05), 2.0 - ((f - 1505) % 64) * 0.025, DZ + 1.2, 0.12, 0.12, { rot: f * 0.2 })] },
  // 31 he lived 27 more years: old Alexis + wife on the porch, waving
  { a: 1569, b: 1642, light: "golden", set: "A", sunAz: -150, sunEl: 15, dof: 8, flashAt: 1569,
    cam: [K(1569, [0.2, 1.6, 6.0], [0.2, 1.4, -2], 40), K(1642, [0.2, 1.55, 5.2], [0.2, 1.45, -2], 40)],
    people: (f) => [P(f, "alexisOld", -0.5, -2.8, { expr: "smile_closed", wave: 0.5 + 0.5 * Math.sin(f * 0.25) }, { y: 0.32 }), P(f, "wife", 0.8, -2.9, { expr: "smile" }, { y: 0.32, mirror: true })],
    fx: (f) => [fx("plus27", 1024, 300, textCard(["+27 YEARS"], { w: 1024, h: 300, font: 170, fg: "#ffe27a" }), 0.2, 3.3 + 0.05 * Math.sin(f * 0.2), -1.5, 2.6, 0.76, { yaw: 0 })] },
  // 32 the family guards the grave, doctors peek from behind trees
  { a: 1642, b: 1748, light: "night", set: "D", sunAz: 150, sunEl: 30, dof: 6, flashAt: 1642,
    cam: [K(1642, [5.5, 2.2, DZ + 9.5], [1.5, 1.0, DZ], 40), K(1748, [4.6, 1.9, DZ + 7.8], [1.6, 1.0, DZ], 40)],
    people: (f) => { const slink = glide((f - 1705) / 30);
      return [P(f, "son", 1.6, DZ + 1.6, { expr: "stern", prop: ["hold", "shovel", 0.3] }), P(f, "mourner", 3.0, DZ + 1.0, { expr: "stern" }, { mirror: true }),
        P(f, "alexisOld", 0.6, DZ + 0.9, { expr: "stern", prop: ["hold", "shovel", 0.4] }, { seed: 9 }),
        P(f, "doc1", -2.6 - 3 * slink, DZ - 4.5, { expr: f < 1705 ? "grin" : "nervous" }), P(f, "doc2", -1.2 - 3 * slink, DZ - 6.5, { expr: f < 1705 ? "smile" : "shock" })]; },
    fx: (f) => [sweatFx(f, -2.6 - 3 * glide((f - 1705) / 30), 0, DZ - 4.5)] },
  // 33 final: pull back from Alexis's headstone with its carved little window
  { a: 1748, b: 1836, light: "night", set: "D", sunAz: 150, sunEl: 30, dof: 10, shakeAt: 1804,
    cam: [K(1748, [2.2, 1.15, DZ + 1.6], [2.2, 1.05, DZ], 34), K(1836, [2.6, 1.6, DZ + 5.2], [2.2, 1.0, DZ], 38, deg(-2))],
    fx: (f) => [fx("stoneA", 512, 512, textCard(["ALEXIS", "ST. MARTIN", "1880"], { w: 512, h: 512, font: 96, fg: "#3a3a42" }), 2.2, 1.25, DZ + 0.12, 0.85, 0.85, { yaw: 0 }),
      fx("carvedwin", 256, 256, fxDocWindow, 2.2, 0.5, DZ + 0.12, 0.42, 0.42, { yaw: 0 })] },
];

const shotOf = (f) => { for (let i = 0; i < SHOTS.length; i++) if (f < SHOTS[i].b) return i; return SHOTS.length - 1; };
const canoe = { mesh: null };
export const frame = (f, world) => {
  const id = shotOf(f), s = SHOTS[id];
  const c = camAt(s.cam, f, s.a, s.b);
  if (s.shakeAt !== undefined) { const d = shake(f, s.shakeAt); c.pos = [c.pos[0] + d[0], c.pos[1] + d[1], c.pos[2]]; }
  // secondary motion
  
  if (dyn.flag) { const pos = dyn.flag.geometry.attributes.position; for (let i = 0; i < pos.count; i++) { const x = pos.getX(i) + 1.6; pos.setZ(i, 0.25 * x * Math.sin(f * 0.25 + x * 2.2) / 3.2); } pos.needsUpdate = true; }
  if (dyn.mill) dyn.mill.rotation.y = s.mill ? f * 0.12 : 0;
  // canoe follows Alexis in shot 19
  if (!canoe.mesh) { canoe.mesh = new THREE.Mesh(new THREE.CapsuleGeometry(0.42, 3.4, 4, 10).rotateZ(Math.PI / 2).scale(1, 0.5, 1), lam("canoeM", () => ({ color: "#b07a48" }))); canoe.mesh.castShadow = true; world.root.add(canoe.mesh); }
  canoe.mesh.visible = !!s.canoe; if (s.canoe) { const [x, z] = s.canoe(f); canoe.mesh.position.set(x, 0.12, z); }
  const flash = s.flashAt !== undefined && f >= s.flashAt && f < s.flashAt + 6 ? [1, 0.85, 0.6, 0.4, 0.2, 0.08][f - s.flashAt] : 0;
  const interior = s.set === "B";
  return {
    light: s.light, sunKey: id, sunAz: s.sunAz, sunEl: s.sunEl, dof: s.dof ?? 10,
    sky: !interior, bg: s.light === "night" ? "#1a2238" : "#3a2a24",
    fog: interior ? (s.light === "night" ? "#1a2238" : "#3a2a24") : undefined, fogNear: interior ? 12 : undefined, fogFar: interior ? 40 : undefined,
    cam: c, people: s.people ? s.people(f) : [], fx: s.fx ? s.fx(f) : [], flash,
  };
};
