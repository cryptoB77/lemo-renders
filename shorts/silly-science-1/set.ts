// silly-science-1 · THE SET: dune ground, haul road, the statue on its wooden sledge, and the dressing props.
// Built once from the numbers in layout.ts (set_spec.md P1-P18). Materials are painted by code (kit/painted_wood.ts).
// NOTE: everything here touches `document` (canvas textures), so it is imported by the SCENE only, never by checks.ts.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { paintedWood, paintedStone, paintedMetal, flatPaint } from "../../kit/painted_wood";
import { SAND, ROAD, STATUE, SLEDGE, BOARD, PALMS, TUFTS, BASKETS, JUG, BOWL, REED, COLLAR, SEED, PAPYRUS, PAPYRUS_SIZE, meshHeight, WATER, SLEDGE_LOAD } from "./layout";

const rnd = (s: number) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };

// ---------------- P2 dune ground ----------------
// duneHeight / groundHeight moved to layout.ts at C6 (the cast stands on the same numbers; checks.ts reads them). Same formulas.
import { groundHeight } from "./layout";
export { duneHeight, groundHeight } from "./layout";

/** sand texture: clean base + wind ripples, one repeat = 4 m (ripple wavelength 0.42 m) */
const sandTex = (base: string, ripple: string, lines = Math.round(4 / SAND.ripple)) => {
  const W = 1024, c = document.createElement("canvas"); c.width = c.height = W; const g = c.getContext("2d")!;
  g.fillStyle = base; g.fillRect(0, 0, W, W);
  const R = rnd(SEED);
  g.strokeStyle = ripple; g.lineWidth = Math.max(5, W / 150);
  for (let i = 0; i < lines; i++) {
    const y0 = (i + 0.5) * (W / lines) + (R() - 0.5) * 6;
    g.globalAlpha = 0.42 + 0.26 * R();
    g.beginPath();
    for (let x = 0; x <= W; x += 8) g.lineTo(x, y0 + Math.sin(x * 0.019 + i * 1.3) * (W * 0.012) + Math.sin(x * 0.047 + i) * (W * 0.004));
    g.stroke();
  }
  g.globalAlpha = 1;
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
};

export const sandMaterial = () => {
  const t = sandTex("#eee3c6", "#d3c4a0");   // bright desert albedo; CB1/D4: less yellow (was #f4e0b8 / #dcc292, D3), owner yes "Yes if measured"
  t.repeat.set(SAND.size / 4.2, SAND.size / 4.2);  // 0.42 m ripples as specced; they survive now because the lines are thick
  return new THREE.MeshStandardMaterial({ map: t, roughness: 0.93, metalness: 0 });
};

export const buildGround = () => {
  const N = 220, g = new THREE.PlaneGeometry(SAND.size, SAND.size, N, N);
  g.rotateX(-Math.PI / 2);
  const p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) p.setY(i, groundHeight(p.getX(i), p.getZ(i)));
  p.needsUpdate = true; g.computeVertexNormals();
  const m = new THREE.Mesh(g, sandMaterial()); m.receiveShadow = true; m.name = "dunes";
  return m;
};

// ---------------- P1 haul road ----------------
export const buildRoad = () => {
  const t = sandTex("#cfc0a6", "#b4a68c", 4);   // the haul road is packed and damp: cooler than the dry dunes, and it breaks the orange-brown slab
  t.repeat.set(ROAD.length / 4, ROAD.width / 4);
  const m = new THREE.MeshStandardMaterial({ map: t, roughness: 0.96, metalness: 0 });
  const g = new THREE.BoxGeometry(ROAD.length, ROAD.rise, ROAD.width);
  const mesh = new THREE.Mesh(g, m); mesh.position.y = ROAD.rise / 2; mesh.receiveShadow = true; mesh.name = "road";
  return mesh;
};

// ---------------- P3 the statue (hero object) ----------------
/** a seated invented figure: no crown, no deity mark, no cartouche, no inscription */
export const buildStatue = () => {
  const stone = paintedStone({ base: "#e4d4c2" /* CB1/D4: less yellow (was #e0cba4, D3) */, cracks: 5, metres: 2.2, seed: SEED, rough: 0.88 });
  const B = new Builder(), H = STATUE.height;
  const plinth = 0.42 * H / 5.1;
  B.box(STATUE.base[0], plinth, STATUE.base[1], stone, 0, plinth / 2, 0, 0.04);                    // plinth
  B.at([0, plinth, 0], [0, 0, 0], 1, () => {
    B.box(1.46, 1.16, 1.86, stone, -0.46, 0.62, 0, 0.13);                                          // thighs: WIDER than the torso and well forward = a lap
    B.box(1.52, 0.16, 1.94, stone, -0.46, 1.22, 0, 0.05);                                          // seat edge: the lip that says "sitting"
    B.box(0.60, 0.92, 1.44, stone, -0.86, 0.46, 0, 0.14);                                          // shins dropping from the knees
    B.box(0.96, 0.30, 1.50, stone, -1.02, 0.15, 0, 0.08);                                          // feet, forward on the plinth
    B.box(0.30, 1.46, 0.30, stone, -0.26, 1.76, 0.78, 0.12);                                       // left arm, a gap of air between it and the torso
    B.box(0.30, 1.46, 0.30, stone, -0.26, 1.76, -0.78, 0.12);                                      // right arm, a gap of air between it and the torso
    // reviewer S3: the WHOLE statue was tilted BACKWARDS (sign) about its base, so the plinth floated at the front and sank
    // at the back. Now only the upper body leans FORWARD (towards -x, the way it travels) about the hip; lap and plinth stay flat.
    B.at([0.30, 1.30, 0], [0, 0, STATUE.lean], 1, () => {
      B.box(1.06, 1.94, 1.24, stone, 0.00, 0.97, 0, 0.13);                                           // torso: NARROWER than the lap; now reaches the seat lip (it stopped 18 cm above it)
      B.box(1.04, 0.28, 1.46, stone, -0.10, 2.02, 0, 0.09);                                           // shoulders, wider than the head
      B.cyl(0.26, 0.30, stone, -0.08, 2.26, 0);                                                       // neck
      B.box(0.70, 0.82, 0.74, stone, -0.08, 2.74, 0, 0.18);                                           // head
      B.box(0.62, 0.22, 0.70, stone, -0.08, 3.10, 0, 0.09);                                           // headcloth band: NARROWER than the head, so it is not a lintel
      B.box(0.22, 0.92, 0.20, stone, -0.18, 2.66, 0.44, 0.07);                                        // headcloth lappet, left (clear of the head)
      B.box(0.22, 0.92, 0.20, stone, -0.18, 2.66, -0.44, 0.07);                                       // headcloth lappet, right
      // A FACE. Without it the head is a blank cube and the whole statue reads as a stack.
      B.box(0.10, 0.09, 0.56, stone, -0.41, 2.87, 0, 0.03);                                          // brow ridge
      B.box(0.14, 0.26, 0.13, stone, -0.43, 2.70, 0, 0.04);                                          // nose
      B.box(0.07, 0.10, 0.15, stone, -0.41, 2.77, 0.17, 0.02);                                       // eye socket, left
      B.box(0.07, 0.10, 0.15, stone, -0.41, 2.77, -0.17, 0.02);                                      // eye socket, right
      B.box(0.09, 0.06, 0.26, stone, -0.42, 2.56, 0, 0.02);                                          // mouth line
      B.box(0.16, 0.20, 0.34, stone, -0.36, 2.44, 0, 0.05);                                          // chin / jaw
      B.box(0.18, 0.40, 0.16, stone, -0.38, 2.18, 0, 0.05);                                          // simple chin block
    });
  });
  const g = B.done(); g.name = "statue";
  g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  return g;
};

// ---------------- P4 the sledge ----------------
export const buildSledge = () => {
  const wood = paintedWood({ base: "#9a6b3f", width: 0.26, len: 1.6, metres: 2.0, grain: 0.5, variation: 0.08, nails: true, knots: 2, seed: SEED });
  const B = new Builder(), L = SLEDGE.length, Wd = SLEDGE.width, run = SLEDGE.runner;
  for (const zz of [-Wd / 2 + 0.18, Wd / 2 - 0.18]) B.box(L, run, 0.30, wood, 0, run / 2, zz, 0.05);      // runners
  for (let i = 0; i < SLEDGE.beams; i++) {                                                                 // cross beams
    const x = -L / 2 + 0.42 + i * ((L - 0.84) / (SLEDGE.beams - 1));
    B.box(0.26, SLEDGE.deck, Wd, wood, x, run + SLEDGE.deck / 2, 0, 0.03);
  }
  B.box(L * 0.52, 0.10, Wd * 0.86, wood, 0.1, run + SLEDGE.deck, 0, 0.03);                                 // the pad the statue sits on
  const g = B.done(); g.name = "sledge";
  g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  return g;
};

// ---------------- dressing ----------------
/** P11 milestone board - BLANK (deviation D2: no on-screen text) */
export const buildBoard = () => {
  const wood = paintedWood({ base: "#a9794a", width: 0.2, metres: 1.4, grain: 0.4, seed: SEED + 3 });
  const B = new Builder();
  B.cyl(0.055, BOARD.post, wood, 0, BOARD.post / 2, 0);
  B.box(BOARD.board[0], BOARD.board[1], 0.06, wood, 0, BOARD.post, 0, 0.02);
  const g = B.done(); g.name = "board"; g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) m.castShadow = true; });
  return g;
};

export const buildPalm = (height: number, fronds: number, seed: number) => {
  const trunk = flatPaint("#7d5a3a", 0.85), leaf = flatPaint("#5f8a46", 0.7);
  const B = new Builder(), R = rnd(seed);
  const segs = 7;
  for (let i = 0; i < segs; i++) {
    const y = (i / segs) * height, lean = 0.05 * i;
    B.cyl(0.13 - 0.055 * (i / segs), height / segs + 0.02, trunk, lean * 0.3, y + height / segs / 2, 0, [0, 0, lean * 0.04]);
  }
  B.at([0.35, height, 0], [0, 0, 0], 1, () => {
    for (let i = 0; i < fronds; i++) {
      const a = (i / fronds) * Math.PI * 2 + R() * 0.3, droop = 0.55 + 0.25 * R();
      B.box(1.95, 0.05, 0.42, leaf, Math.cos(a) * 0.95, -droop * 0.42, Math.sin(a) * 0.95, 0.03, [0, -a, -droop]);
    }
  });
  const g = B.done(); g.name = "palm"; g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) m.castShadow = true; });
  return g;
};

/** P13 reed tufts: repeated pieces with variation (+-5 % value, +-3 deg hue) from the fixed seed */
export const buildTufts = () => {
  const G = new THREE.Group(); G.name = "tufts";
  const R = rnd(SEED + 11);
  for (let i = 0; i < TUFTS; i++) {
    const c = new THREE.Color("#7f9b4e");
    const hsl = { h: 0, s: 0, l: 0 }; c.getHSL(hsl);
    c.setHSL(hsl.h + (R() - 0.5) * (3 / 360), hsl.s, hsl.l * (1 + (R() - 0.5) * 0.10));
    const B = new Builder(), m = flatPaint(`#${c.getHexString()}`, 0.8), h = 0.3 + R() * 0.4, blades = 6 + Math.floor(R() * 4);
    for (let b = 0; b < blades; b++) { const a = (b / blades) * Math.PI * 2, t = 0.22 + 0.3 * R();
      B.box(0.035, h, 0.02, m, Math.cos(a) * 0.05, h / 2, Math.sin(a) * 0.05, 0, [t * Math.sin(a), 0, -t * Math.cos(a)]); }
    const g = B.done();
    const side = R() < 0.5 ? -1 : 1;
    if (i < 3) g.position.set(-2.98 + R() * 0.9, 0, -4.41 + R() * 0.9);
    else if (i < 5) g.position.set(-4.52 + R() * 0.8, 0, -2.25 + R() * 0.35);   // off the road, OUTSIDE the rope V (C5 round-2 S-A: they stood between the ropes, one rope ran through the blades)
    else g.position.set(-7 + R() * 16, 0, side * (ROAD.width * 0.5 + 0.5 + R() * 2.4));
    g.position.y = groundHeight(g.position.x, g.position.z);
    g.rotation.y = R() * Math.PI * 2; g.scale.setScalar(1.25 + R() * 0.45);
    G.add(g);
  }
  return G;
};

export const buildBaskets = () => {
  const wood = paintedWood({ base: "#b07c42", width: 0.07, metres: 0.7, grain: 0.9, variation: 0.12, seed: SEED + 5 });
  const G = new THREE.Group(); G.name = "baskets"; const R = rnd(SEED + 7);
  for (const [x, z] of BASKETS) {
    const B = new Builder();
    B.cyl(0.22, 0.26, wood, 0, 0.13, 0, [0, 0, 0], 14, 0.19);
    B.cyl(0.235, 0.035, wood, 0, 0.26, 0, [0, 0, 0], 14);
    const g = B.done(); g.position.set(x, groundHeight(x, z), z); g.rotation.y = R() * Math.PI * 2;
    g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    G.add(g);
  }
  return G;
};

// ---------------- the cool props (anti-sepia, set_spec 7) ----------------
/** P7 Tamu's jug: TEAL glaze */
export const buildJug = () => {
  const clay = paintedStone({ base: "#2f7f96", cracks: 6, metres: 0.5, seed: SEED + 2, rough: 0.55 });
  const B = new Builder();
  B.cyl(JUG.belly * 0.55, 0.06, clay, 0, 0.03, 0, [0, 0, 0], 14, JUG.belly * 0.8);
  B.cyl(JUG.belly, JUG.height * 0.52, clay, 0, JUG.height * 0.32, 0, [0, 0, 0], 16, JUG.belly * 0.92);
  B.cyl(JUG.belly * 0.42, JUG.height * 0.3, clay, 0, JUG.height * 0.76, 0, [0, 0, 0], 14, JUG.belly * 0.55);
  const g = B.done(); g.name = "jug"; g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) m.castShadow = true; });
  return g;
};
/** P8 Bek's bowl: BLUE */
export const buildBowl = () => {
  const clay = paintedStone({ base: "#3a8ea6", cracks: 4, metres: 0.4, seed: SEED + 4, rough: 0.5 });
  const B = new Builder();
  B.cyl(BOWL.radius, BOWL.height, clay, 0, BOWL.height / 2, 0, [0, 0, 0], 18, BOWL.radius * 0.66);
  const g = B.done(); g.name = "bowl"; g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) m.castShadow = true; });
  return g;
};
/** P9 Bek's reed, P10 Haru's collar (kept as set pieces so C6 can hand them to the cast) */
export const buildReed = () => { const B = new Builder(); B.cyl(REED.radius, REED.length, flatPaint("#8fae55", 0.8), 0, REED.length / 2, 0); const g = B.done(); g.name = "reed"; return g; };
export const buildCollar = () => {
  const gold = paintedMetal("#d8a93a", { metal: 0.55, rough: 0.34 }); const B = new Builder();
  for (let i = 0; i < COLLAR.rings; i++) B.cyl(COLLAR.radius - i * 0.03, 0.022, gold, 0, i * 0.028, 0, [0, 0, 0], 22, COLLAR.radius - i * 0.03 - 0.012);
  const g = B.done(); g.name = "collar"; return g;
};

// ---------- C6 set dressing (anti-sepia, additive) ----------
/** leek bunch for a basket: long green leaves standing out of the basket's TOP (the basket is drawn as a closed drum, so its top
 *  is the load: the leaves start 1 cm above it, never through it; round 1 had them through the lid). y = 0 is the basket's floor. */
export const LEEK_BASE = 0.26 + 0.0175 + 0.01;   // drum top 0.26, rim disc centred on it (half 0.0175), + 1 cm
export const buildLeeks = (seed: number) => {
  const R = rnd(seed), B = new Builder(), dark = flatPaint("#3f8f3a", 0.8), light = flatPaint("#7dbb55", 0.8), bulb = flatPaint("#f1ecd8", 0.8);
  for (let i = 0; i < 16; i++) { const a = (i / 16) * Math.PI * 2 + R() * 0.3, r = 0.03 + R() * 0.1, h = 0.42 + R() * 0.26, t = 0.14 + R() * 0.24;
    const tilt: [number, number, number] = [t * Math.sin(a), R() * 3, -t * Math.cos(a)];
    B.box(0.026, h, 0.01, i % 3 ? dark : light, Math.cos(a) * r, LEEK_BASE + h / 2, Math.sin(a) * r, 0, tilt);
    if (i % 4 === 0) B.cyl(0.022, 0.05, bulb, Math.cos(a) * r, LEEK_BASE + 0.025, Math.sin(a) * r, tilt, 8); }   // white leek stems at the base
  const g = B.done(); g.name = "leeks"; return g;
};
/** a folded blue linen cloth laid over a basket's top (C6 dressing, cool counter-colour): a shallow drum 4 cm proud of the rim
 *  radius, its skirt hanging 9 cm down the sides. y = 0 is the basket's floor. */
export const buildCloth = () => {
  const B = new Builder(), blue = flatPaint("#2f62a8", 0.85), edge = flatPaint("#f1ecd8", 0.85);
  B.cyl(0.255, 0.03, blue, 0, 0.26 + 0.0175 + 0.015 + 0.002, 0, [0, 0, 0], 20);         // the top, 2 mm over the rim
  B.cyl(0.258, 0.09, blue, 0, 0.26 + 0.0175 - 0.03, 0, [0, 0, 0], 20, 0.262);             // the skirt down the sides, 2.3 cm off the rim
  B.cyl(0.263, 0.018, edge, 0, 0.26 + 0.0175 - 0.075, 0, [0, 0, 0], 20);                  // a white woven border
  const g = B.done(); g.name = "cloth"; return g;
};
/** the water station (C6 round 2): a blue linen cloth that follows the drawn sand 4 cm proud of it (K8: laid over a surface >= 4 cm),
 *  its hem dropping to 5 mm over the sand, a white woven border, and two blue-glazed jars standing on the cloth. */
export const buildWater = () => {
  const G = new THREE.Group(); G.name = "water";
  const blue = flatPaint("#2f62a8", 0.85), edge = flatPaint("#f1ecd8", 0.85);
  const [cx, cz] = WATER.at, c = Math.cos(WATER.rotY), s = Math.sin(WATER.rotY), [sx, sz] = WATER.size;
  const toW = (u: number, v: number) => [cx + u * c + v * s, cz - u * s + v * c];        // rotation.y = rotY
  const N = 12, M = 8, top = new THREE.PlaneGeometry(sx, sz, N, M), P = top.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < P.count; i++) { const u = P.getX(i), v = -P.getY(i), [x, z] = toW(u, v); P.setXYZ(i, x, meshHeight(x, z) + 0.04, z); }
  top.computeVertexNormals(); const cloth = new THREE.Mesh(top, blue); cloth.material.side = THREE.DoubleSide; cloth.receiveShadow = true; G.add(cloth);
  // hem: a strip round the edge from the top down to 5 mm over the sand, plus a white border on the top's rim
  const ring: [number, number][] = []; for (let k = 0; k < N; k++) ring.push([-sx / 2 + (k * sx) / N, -sz / 2]); for (let k = 0; k < M; k++) ring.push([sx / 2, -sz / 2 + (k * sz) / M]);
  for (let k = 0; k < N; k++) ring.push([sx / 2 - (k * sx) / N, sz / 2]); for (let k = 0; k < M; k++) ring.push([-sx / 2, sz / 2 - (k * sz) / M]);
  const hv: number[] = [], bv: number[] = [];
  ring.forEach(([u, v], k) => { const [u2, v2] = ring[(k + 1) % ring.length], [x1, z1] = toW(u, v), [x2, z2] = toW(u2, v2), h1 = meshHeight(x1, z1), h2 = meshHeight(x2, z2);
    hv.push(x1, h1 + 0.04, z1, x1, h1 + 0.005, z1, x2, h2 + 0.005, z2, x1, h1 + 0.04, z1, x2, h2 + 0.005, z2, x2, h2 + 0.04, z2);
    const [ix1, iz1] = toW(u * 0.93, v * 0.9), [ix2, iz2] = toW(u2 * 0.93, v2 * 0.9);
    bv.push(x1, h1 + 0.043, z1, ix1, meshHeight(ix1, iz1) + 0.043, iz1, ix2, meshHeight(ix2, iz2) + 0.043, iz2, x1, h1 + 0.043, z1, ix2, meshHeight(ix2, iz2) + 0.043, iz2, x2, h2 + 0.043, z2); });
  for (const [arr, m] of [[hv, blue], [bv, edge]] as const) { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(arr, 3)); g.computeVertexNormals();
    const mm = (m as THREE.Material).clone(); mm.side = THREE.DoubleSide; G.add(new THREE.Mesh(g, mm)); }
  // jars: a lathe profile (foot, belly, shoulder, neck, lip), a dark glaze band at the shoulder; base on the cloth top
  for (const [u, v] of WATER.jars) { const [x, z] = toW(u, v); G.add(buildJar(x, meshHeight(x, z) + 0.04, z)); }
  return G;
};
/** one blue-glazed water jar, base at (x, y, z): a lathe profile (foot, belly, shoulder, neck, lip) and a dark glaze band */
export const buildJar = (x: number, y: number, z: number) => {
  const G = new THREE.Group(), glaze = flatPaint("#1d78c1", 0.45), band = flatPaint("#0f3f7a", 0.5);
  const R = WATER.jarR, H = WATER.jarH, prof = [[0, 0], [R * 0.55, 0], [R * 0.85, H * 0.15], [R, H * 0.42], [R * 0.82, H * 0.7], [R * 0.42, H * 0.84], [R * 0.36, H * 0.95], [R * 0.48, H], [0, H]]
    .map(([r, y]) => new THREE.Vector2(r, y));
  const jar = new THREE.Mesh(new THREE.LatheGeometry(prof, 24), glaze); jar.position.set(x, y, z); jar.castShadow = true; G.add(jar);
  const b = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.86, R * 0.95, 0.035, 24), band); b.position.set(x, y + H * 0.64, z); G.add(b);
  return G;
};
/** the sledge's water load, in sledge-local metres (add to the sledge group): a folded blue cloth with a white border on one beam, two jars on another */
export const buildSledgeLoad = () => {
  const B = new Builder(), blue = flatPaint("#2f62a8", 0.85), edge = flatPaint("#f1ecd8", 0.85), top = SLEDGE.runner + SLEDGE.deck, c = SLEDGE_LOAD.cloth;
  const zc = (c.z[0] + c.z[1]) / 2, zl = c.z[1] - c.z[0], xc = (c.x[0] + c.x[1]) / 2, xl = c.x[1] - c.x[0];
  B.box(xl, c.h, zl, blue, xc, top + c.h / 2 + 0.002, zc, 0.02);
  B.box(xl + 0.004, 0.016, zl + 0.004, edge, xc, top + c.h * 0.5, zc, 0.004);
  // the blanket's end hangs over the front beam's face (face at x = -2.01): a flap 1.5 cm off the wood, 20 cm down, white border at its foot
  const fx = -1.88 - 0.13 - 0.015 - 0.01;
  B.box(0.02, 0.2, zl, blue, fx, top + c.h - 0.1, zc, 0.005);
  B.box(0.024, 0.016, zl + 0.004, edge, fx, top + c.h - 0.19, zc, 0.004);
  const g = B.done(); g.name = "sledgeLoad";
  for (const [x, z] of SLEDGE_LOAD.jars) g.add(buildJar(x, top + c.h + 0.004, z));
  return g;
};
/** papyrus bundles lying on the sand: a sheaf of stalks tied twice, the umbels splayed at one end. Bottom exactly on the ground. */
export const buildPapyrus = () => {
  const G = new THREE.Group(); G.name = "papyrus"; const R = rnd(SEED + 31);
  const stalk = flatPaint("#5e9a3e", 0.8), head = flatPaint("#8fbf4c", 0.75), tie = flatPaint("#b08850", 0.85);
  const { length: Lp, radius: Rp } = PAPYRUS_SIZE;
  for (const [x, z, ry] of PAPYRUS) {
    const B = new Builder();
    for (let i = 0; i < 19; i++) { const a = R() * Math.PI * 2, r = Math.sqrt(R()) * (Rp - 0.03), y = Rp + Math.sin(a) * r * 0.75;
      B.cyl(0.028, Lp * (0.92 + R() * 0.08), stalk, 0, y, Math.cos(a) * r, [0, 0, Math.PI / 2], 6);
      for (let k = 0; k < 3; k++) { const s = (k - 1) * 0.5 + (R() - 0.5) * 0.3;   // umbel: three short blades fanned at the +x end
        B.box(0.22, 0.012, 0.05, head, Lp / 2 + 0.1, y + s * 0.08, Math.cos(a) * r + s * 0.1, 0, [0, s * 0.6, s * 0.4]); } }
    for (const u of [-0.32, 0.3]) B.cyl(Rp * 0.86, 0.06, tie, u * Lp, Rp * 0.9, 0, [0, 0, Math.PI / 2], 14);
    const g = B.done();
    // laid ON the drawn sand (round 1: groundHeight put them 2.5-7 cm under it): ends and middle on meshHeight, tilted along the bundle
    const c = Math.cos(ry), s = Math.sin(ry), hx = Lp / 2, yA = meshHeight(x - c * hx, z + s * hx), yB = meshHeight(x + c * hx, z - s * hx), yM = meshHeight(x, z);
    g.position.set(x, Math.max(yM, (yA + yB) / 2) + 0.005, z); g.rotation.set(0, ry, Math.atan2(yB - yA, Lp)); G.add(g);
  }
  return G;
};
