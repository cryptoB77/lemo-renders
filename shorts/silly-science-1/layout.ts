// silly-science-1 · LAYOUT: everything about WHERE and WHEN, as plain numbers and pure functions (no three.js, no browser).
// The scene reads it to place things; checks.ts reads the SAME numbers to measure the shot without rendering it.
// Units: metres. x = along the haul road, y = up from the sand, z = across the road.
// HAUL DIRECTION (CB2, 2026-12-20): the temple is at -x. The sledge travels towards -x: the statue faces -x, the ropes
// leave the runner noses towards -x, Tamu pours at the nose (-x) and the sand mountain piles up ahead of the nose (-x).
// Characters work in D (head width): 1 D = D_SCALE m. Every number here comes from set_spec.md.

export const FPS = 30, FRAMES = 2030, WIDTH = 1080, HEIGHT = 1920;
/** 1 D = 0.5 m: a standing character is ~3.3 D = 1.65 m */
export const D_SCALE = 0.5;
export const m2D = (m: number) => m / D_SCALE;
export const CHAR_H = 1.65;

// ---------- the place (set_spec.md section 1-2) ----------
export const SEED = 1408;
/** P1 road bed: packed sand strip down the middle of the dunes */
export const ROAD = { width: 3.4, rise: 0.06, length: 120 };
/** P2 dune ground */
export const SAND = { size: 400, ripple: 0.42, ridges: 5 };
/** P3 the statue (hero object): seated figure, 3.1 x a character */
export const STATUE = { height: 5.1, base: [2.2, 1.4] as [number, number], lean: 14 * Math.PI / 180, at: [0, 0] as [number, number] };
/** P4 the sledge under the statue */
export const SLEDGE = { length: 4.6, width: 2.0, runner: 0.26, beams: 7, deck: 0.18 };
/** P5/P6 the two haul ropes */
export const ROPE_THICK = { length: 22, radius: 0.055, sag: 0.06 };
export const ROPE_THIN = { length: 18, radius: 0.028, sag: 0.04 };
/** P7 Tamu's jug (teal: anti-sepia) */
export const JUG = { height: 0.34, belly: 0.13 };
/** P8 Bek's bowl */
export const BOWL = { radius: 0.16, height: 0.09 };
/** P9 Bek's reed */
export const REED = { length: 1.3, radius: 0.012 };
/** P10 Haru's gold collar */
export const COLLAR = { radius: 0.26, rings: 5 };
/** P11 milestone board: BLANK, no lettering (deviation D2) */
export const BOARD = { board: [1.2, 0.5] as [number, number], post: 1.7, at: [26, 6.2] as [number, number] };
/** P12 the two palms */
export const PALMS: { at: [number, number]; height: number; fronds: number }[] = [
  { at: [34, -9.5], height: 4.2, fronds: 7 },
  { at: [41, -12.0], height: 3.6, fronds: 7 },
];
/** P13 reed tufts in the foreground layer */
export const TUFTS = 14;
/** P14 baskets */
export const BASKETS: [number, number][] = [[-3.4, 2.2], [-3.9, 2.6], [-2.9, 2.9], [5.2, -2.6], [5.8, -2.2]];
/** the statue's face is built at local -x (set.ts: brow, nose, eyes at x -0.11..-0.13): it faces -x */
export const STATUE_FACES = -1;
/** the haul: dir -1 = towards -x (the temple). nose = x of the sledge's leading end. */
export const HAUL = { dir: -1 as const, nose: -SLEDGE.length / 2 };
/** P14: the three baskets of the foreground dense corner. The third moved from z -1.06 to -1.45: the haul rope ran 3 cm
 *  INSIDE its rim (C5 reviewer M1). CHECK-PROPS keeps >= 4 cm of air between every rope and every prop. */
export const CORNER_BASKETS: [number, number][] = [[-3.03, -3.37], [-2.36, -3.42], [-3.81, -1.45]];
export const BASKET = { radius: 0.22, height: 0.26 };
/** P7/P8 where the jug and the bowl stand until the cast picks them up (= Tamu's mark +0.42/-0.3, Bek's mark -0.5/+0.25) */
export const JUG_AT: [number, number] = [-2.48, 0.2];
export const BOWL_AT: [number, number] = [-1.9, -1.85];
/** P17 the sand mountain that grows in front of the sledge (26-38 s = f780-1140). Its back edge stays `gap` m ahead of
 *  the nose, it is never taller than `height` (set_spec P17: 0-1.35 m) and never wider than the gap between the ropes. */
export const MOUND = { from: 780, to: 1140, height: 1.35, rx: [0.5, 1.5] as [number, number], rz: [0.4, 0.7] as [number, number], gap: 0.05 };
/** the mound at frame F: centre x, half-length rx (along x), height ry, half-width rz. Pure function of F. */
export const moundAt = (F: number) => {
  const k = Math.min(1, Math.max(0, (F - MOUND.from) / (MOUND.to - MOUND.from)));
  const rx = MOUND.rx[0] + (MOUND.rx[1] - MOUND.rx[0]) * k, rz = MOUND.rz[0] + (MOUND.rz[1] - MOUND.rz[0]) * k;
  return { k, x: HAUL.nose + HAUL.dir * (MOUND.gap + rx), z: 0, rx, ry: k * MOUND.height, rz };
};
/** P5 the two thick haul ropes: tied to the two runner noses, splayed into a V towards the haulers (so the mound
 *  piles up BETWEEN them). Four control points of a Catmull-Rom curve, in world metres. side = -1 | +1. */
export const ropePoints = (side: number): [number, number, number][] => {
  const zA = side * (SLEDGE.width / 2 - 0.18), zB = zA * 2.1;          // runner centre line -> splayed 2.1x at the far end
  const a: [number, number, number] = [HAUL.nose - HAUL.dir * 0.1, ROAD.rise + SLEDGE.runner * 0.7, zA];
  const b: [number, number, number] = [HAUL.dir * ROPE_THICK.length * 0.62, ROAD.rise + 0.86, zB];
  const lerp = (t: number, y: number): [number, number, number] => [a[0] + (b[0] - a[0]) * t, y, a[2] + (b[2] - a[2]) * t];
  return [a, lerp(0.33, ROAD.rise + 0.30), lerp(0.66, ROAD.rise + 0.26), b];
};
/** P18 the wet patch Tamu pours: AHEAD of the runner noses (CB2), its back edge 0.05 m in front of the nose */
export const WET = { size: [1.8, 2.4] as [number, number], at: [-SLEDGE.length / 2 - 0.05 - 0.9, 0.4] as [number, number] };

// ---------- the ground (moved here from set.ts at C6, same formulas) ----------
/** THREE.MathUtils.smoothstep, written out so this file stays free of three.js */
const smoothstep = (x: number, min: number, max: number) => { if (x <= min) return 0; if (x >= max) return 1; const t = (x - min) / (max - min); return t * t * (3 - 2 * t); };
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
  smoothstep(Math.abs(z), ROAD.width * 0.5 + 0.8, ROAD.width * 0.5 + 9.0);
export const groundHeight = (x: number, z: number) => duneHeight(x, z) * corridor(x, z);
/** C6 (reviewer round 1, MUST 1): the sand that is DRAWN. set.ts buildGround is a 220 x 220 PlaneGeometry over SAND.size,
 *  rotated flat, its vertices lifted to groundHeight: between vertices the surface is two flat triangles per 1.82 m cell, so it
 *  sits above the formula near the road. This replays that triangulation exactly (three.js PlaneGeometry: faces a-b-d, b-c-d). */
export const GROUND_N = 220;
export const meshHeight = (x: number, z: number) => {
  const seg = SAND.size / GROUND_N, h = SAND.size / 2;
  const fx = (x + h) / seg, fz = (z + h) / seg, ix = Math.floor(fx), iz = Math.floor(fz), u = fx - ix, v = fz - iz;
  const X = (i: number) => -h + i * seg, Z = (j: number) => -h + j * seg;
  const ya = groundHeight(X(ix), Z(iz)), yb = groundHeight(X(ix), Z(iz + 1)), yc = groundHeight(X(ix + 1), Z(iz + 1)), yd = groundHeight(X(ix + 1), Z(iz));
  return u + v <= 1 ? ya + (yb - ya) * v + (yd - ya) * u : yc + (yd - yc) * (1 - v) + (yb - yc) * (1 - u);
};
/** the height a foot stands on at (x, z): the road top on the road, the DRAWN sand off it (metres) */
export const onRoad = (x: number, z: number) => Math.abs(z) <= ROAD.width / 2 && Math.abs(x) <= ROAD.length / 2;
export const floorY = (x: number, z: number) => onRoad(x, z) ? ROAD.rise : meshHeight(x, z);
/** rope coils lying on the ground (world.ts draws them from this list): centre x, z, outer radius */
export const COILS: [number, number, number][] = [[-5.2, 1.1, 0.44], [-3.22, -3.77, 0.46], [-2.52, -3.27, 0.32]];
/** the sand berm on the road (world.ts berm2): centre, half-axes along its own x / z, rotation.y */
export const BERM2 = { at: [-6.07, -0.6] as [number, number], half: [1.5, 1.0] as [number, number], rotY: -0.7 };

// ---------- cast marks (m) ----------
export const TAMU_AT: [number, number] = [-2.9, 0.5];
export const HARU_AT: [number, number] = [3.1, 1.3];   // C6 round 1: on the road top (off it his feet sank 4-6 cm into the drawn sand)
export const BEK_AT: [number, number] = [-1.3, -1.42];   // C6 round 1: on the road top, beside the sledge (off it a toe sank into the sand)
export const DONKEY_AT: [number, number] = [3.3, -3.6];   // C6: clear of basket 3 and of reed tufts 5 and 10 (the donkey first stood in tuft 10)
/** C6: where the seeded reed tufts stand (set.ts buildTufts draws them; this replays the SAME random stream, call for call,
 *  so the checks can measure them without a browser). reach = the blades' horizontal reach in metres. */
export const tuftSpots = () => {
  let sd = SEED + 11; const R = () => { sd = (sd * 16807) % 2147483647; return (sd - 1) / 2147483646; };
  const out: { x: number; z: number; reach: number }[] = [];
  for (let i = 0; i < TUFTS; i++) {
    R(); R(); const h = 0.3 + R() * 0.4, blades = 6 + Math.floor(R() * 4); let tmax = 0;
    for (let b = 0; b < blades; b++) tmax = Math.max(tmax, 0.22 + 0.3 * R());
    const side = R() < 0.5 ? -1 : 1; let x: number, z: number;
    if (i < 3) { x = -2.98 + R() * 0.9; z = -4.41 + R() * 0.9; }
    else if (i < 5) { x = -4.52 + R() * 0.8; z = -2.25 + R() * 0.35; }
    else { x = -7 + R() * 16; z = side * (ROAD.width * 0.5 + 0.5 + R() * 2.4); }
    R(); const sc = 1.25 + R() * 0.45;
    out.push({ x, z, reach: (0.05 + h * Math.sin(tmax) + 0.02) * sc });
  }
  return out;
};
/** C6 set dressing for the anti-sepia target (lower 60 %: orange-brown <= 80 %, green >= 8 %), additive only, nothing approved moves:
 *  papyrus bundles lying on the sand (fresh-cut, green) and leek bunches in every basket (the crew's rations). [x, z, rotY] */
export const PAPYRUS: [number, number, number][] = [[-0.1, -2.3, 0], [1.9, -2.4, -0.18], [0.0, 2.7, 0.1]];   // C6 trials: bundles at (-2.75, -2.6) and (-1.05, -3.45) lay on reed tufts 3 and 9 (CHECK-DRESS): removed; the corner is full
export const PAPYRUS_SIZE = { length: 1.6, radius: 0.18, umbel: 0.03 };   // umbel: the heads reach 3 cm past the stalks' end (+x)
/** basket index (BASKETS order, the first three moved to CORNER_BASKETS) that wears the blue cloth instead of leeks */
export const CLOTH_BASKET = 2;
/** C6 round 2 (gated colour metric, look_and_light section 1): the crew's WATER STATION, a blue linen cloth spread on the sand with two
 *  blue-glazed water jars, beside the road where the loop camera's lower frame looks (f0 / f1000 / f2000). Story prop: the water Tamu pours.
 *  at = centre (m), size = cloth x / z (m) in its own frame, rotY; jars = [x, z] on the cloth, radius 0.15 m, height 0.42 m. */
export const WATER = { at: [-2.91, -2.33] as [number, number], size: [0.8, 1.05] as [number, number], rotY: 0.0,
  jars: [[0.06, -0.26], [-0.08, 0.24]] as [number, number][], jarR: 0.15, jarH: 0.42 };
/** C6 round 2: the sledge's own water load (frame 1000 looks at the sledge front): on the front cross beams, sledge-local x (beams at
 *  -1.88 and -1.25, top y = runner + deck = 0.44): a folded blue blanket laid across both front beams (x -2.0..-1.16, 6 cm clear of the
 *  plinth at -1.10), two jars standing on it. Moves with the sledge (C7). */
export const SLEDGE_LOAD = { cloth: { x: [-2.0, -1.16] as [number, number], z: [-0.7, 0.4] as [number, number], h: 0.07 }, jars: [[-1.74, -0.36], [-1.62, 0.14]] as [number, number][] };   // C6 round 2 N1: the rear jar was at -1.42, its lip 1.9 cm into the statue's feet
/** C6 crew marks: three haulers on each rope, 0.30 m OUTSIDE the rope V (body edge 6.5 cm off the rope) (so the mound between the ropes never covers a foot),
 *  every mark on the road top (|z| <= ROAD.width/2). design = index into cast.ts CREW (six designs, one each). +z row clears the rope coil at (-5.2, 1.1). */
export const ropeZ = (x: number, side: number) => {
  const [a, , , b] = ropePoints(side), t = (x - a[0]) / (b[0] - a[0]);
  return a[2] + (b[2] - a[2]) * t;
};
export const CREW_GAP = 0.30;
export const CREW_AT: { design: number; at: [number, number]; side: 1 | -1 }[] =
  ([[0, -4.2, 1], [1, -6.0, 1], [2, -7.1, 1], [3, -4.6, -1], [4, -5.45, -1], [5, -7.1, -1]] as [number, number, 1 | -1][])
    .map(([design, x, side]) => ({ design, side, at: [x, ropeZ(x, side) + side * CREW_GAP] as [number, number] }));
/** C6 sections (start frames from words_en.json sentence starts): who is on screen is decided at C8 with the real cuts;
 *  at C6 every character keeps its mark in EVERY section (nothing vanishes; C7 moves them). */
export const SECTIONS = [[0, 137], [138, 249], [250, 446], [447, 584], [585, 832], [833, 1128], [1129, 1312], [1313, 1828], [1829, 1909], [1910, 2029]] as const;
/** C6 line-up (character stills only, composition CastLineup): a row on the road on the far side of the statue, the camera square on */
export const LINEUP = { x0: 24.0, dx: -1.05, z: 0, cam: [18.7, 1.7, -9.6] as [number, number, number], target: [18.7, 0.7, 0] as [number, number, number], fov: 40 };
/** C6 placement still (composition CastMarks): a high three-quarter view over every mark, the sledge and the rope V */
export const MARKS_VIEW = { cam: [-1.5, 13.5, -13.5] as [number, number, number], target: [-2.2, 0, 0.2] as [number, number, number], fov: 42 };

// ---------- camera (set_spec.md section 4) ----------
export const FOV_BASE = 87.7, FOV_TIGHT = 74;
export const CAM_H = { low: 1.08, high: 1.22 };   // 0.65-0.74 x CHAR_H (band is 0.60-0.75)
/** the loop mark (rule O6): frame 0 and the last frame share this framing */
export const LOOP = { centre: [0.50, 0.56] as [number, number], subjectH: 0.42, speed: 2.6 };

export type Shot = { pos: [number, number, number]; target: [number, number, number]; fov: number; roll: number };

/** C4: ONE continuous moving camera on a closed arc round the statue, so frame 0 and the last frame
 *  share their framing (rule O6). Every term is a function of theta = 2*pi*u, so the path is periodic by
 *  construction: it must come back. The real shot list is cut from this at C8. */
export const desertCam = (F: number): Shot => {
  const u = F / FRAMES, th = u * Math.PI * 2;                   // F/FRAMES, not F/(FRAMES-1): f0 and fN meet
  const ang = Math.PI + 0.66 + 0.42 * Math.sin(th);             // 3/4 view: dead-on, a seated figure reads as a totem
  const rad = 5.22 + 1.15 * Math.sin(th + 1.1);                 // dolly in and out; keeps the frame alive without widening the sweep
  const y = CAM_H.low + (CAM_H.high - CAM_H.low) * (0.5 - 0.5 * Math.cos(th));
  const cx = STATUE.at[0] - 0.4, cz = STATUE.at[1];
  return {
    pos: [cx + rad * Math.cos(ang), y, cz + rad * Math.sin(ang)],
    target: [cx + 0.58 * Math.sin(th), STATUE.height * 0.38 + 0.22 * Math.sin(th + 0.7), cz + 0.48 * Math.sin(th + 2.0)],
    fov: FOV_BASE,
    roll: 0.6 * Math.sin(th),                                   // <= 2 deg, and <= 2 deg per frame
  };
};
/** O39 (owner 2026-12-20, C7 fault 7: "A: yes, stakes + jars."): roadside markers on the -z edge, the side the row-23 glide camera
 *  looks from, so the set visibly slides past while the statue glides (f1384-1457). World props: they stand there the whole film.
 *  Each is smaller than a character's head (h < 0.30 m); off the road top (|z| > ROAD.width/2); kept out of the lower-centre (O25). */
export const GLIDE_STAKES = { xs: [-5.0, -6.6, -8.2, -9.8, -11.4], z: -1.95, r: 0.035, h: 0.26 };
export const GLIDE_JARS = { at: [[-9.0, -2.08], [-10.6, -2.08]] as [number, number][], r: 0.06, h: 0.15 };   // C8: 0.24 -> 0.15 m tall, r 0.10 -> 0.06, so a passing jar stays smaller than a head on screen (O25); C8: jar 0 x -7.4 -> -9.0 (still at the road edge, z -2.08) so it does not sit in the lower-centre while the camera holds on row 22 (O25)
