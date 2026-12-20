// silly-science-1 · THE SET: dune ground, haul road, the statue on its wooden sledge, and the dressing props.
// Built once from the numbers in layout.ts (set_spec.md P1-P18). Materials are painted by code (kit/painted_wood.ts).
// NOTE: everything here touches `document` (canvas textures), so it is imported by the SCENE only, never by checks.ts.
import * as THREE from "three";
import { Builder } from "../../kit/builder";
import { paintedWood, paintedStone, paintedMetal, flatPaint } from "../../kit/painted_wood";
import { SAND, ROAD, STATUE, SLEDGE, BOARD, PALMS, TUFTS, BASKETS, JUG, BOWL, REED, COLLAR, SEED } from "./layout";

const rnd = (s: number) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };

// ---------------- P2 dune ground ----------------
/** ridge noise: layered sine dunes, deterministic from SEED. Metres in, metres up. */
export const duneHeight = (x: number, z: number) => {
  const r = 0.0;
  return r
    + 5.40 * Math.sin(x * 0.0135 + 0.7) * Math.cos(z * 0.0102 - 0.3)
    + 2.70 * Math.sin(x * 0.0268 - 1.4) * Math.cos(z * 0.0231 + 1.1)
    + 1.25 * Math.sin(x * 0.0515 + 2.2) * Math.cos(z * 0.0442 - 0.8)
    + 0.52 * Math.sin(x * 0.1021 - 0.2) * Math.cos(z * 0.0913 + 0.4)
    + 0.21 * Math.sin(x * 0.2013 + 1.7) * Math.cos(z * 0.1807 - 1.9);
};
/** the road corridor is flattened so the sledge and the crew stand on a level surface */
const corridor = (x: number, z: number) =>
  // flat only across the road itself; the dunes rise again within 9 m of the verge so they read in frame
  THREE.MathUtils.smoothstep(Math.abs(z), ROAD.width * 0.5 + 0.8, ROAD.width * 0.5 + 9.0);
export const groundHeight = (x: number, z: number) => duneHeight(x, z) * corridor(x, z);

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
