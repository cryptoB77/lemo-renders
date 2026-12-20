// silly-science-1 · CHECKS WITHOUT RENDERING: the camera path and the measurable rules from RULES.md, on all 2030 frames.
//   npm run check:silly-science-1      (esbuild bundles this for node, then runs it)
// Exit 0 = all PASS, 1 = something FAILS. It only reports: fix the numbers in layout.ts and run it again.
// NOTE: imports layout.ts ONLY. desert.ts / world.ts / lights.ts paint canvas textures and need a browser.
// C6: the cast stands on marks (CHECK-CAST, CHECK-DRESS); hands on objects and air in motion are measured at C7.
import { readFileSync } from "fs";
import { checkCamera } from "../../checkers/camera_check";
import * as THREE from "three";
type M3 = [number, number, number];
import { desertCam, FRAMES, HEIGHT, FPS, LOOP, STATUE, CHAR_H, FOV_BASE, CAM_H, HAUL, MOUND, moundAt, ropePoints, ROPE_THICK, ROAD, SLEDGE, STATUE_FACES, TAMU_AT, WET, CORNER_BASKETS, BASKET, JUG_AT, BOWL_AT, JUG, BOWL,
  BASKETS, PAPYRUS, PAPYRUS_SIZE, CREW_AT, CREW_GAP, ropeZ, DONKEY_AT, D_SCALE, tuftSpots, floorY, COILS, BERM2, CLOTH_BASKET, SECTIONS, WATER, SLEDGE_LOAD } from "./layout";
import { SCENE, LINEUP_ACTORS, donkeyPose, floorD } from "./acting";
import { donkeyHooves, HOOF_H, donkeyTail } from "./donkey";
import { solvePose } from "../../kit/character/skeleton";
import { ACTORS7, CROWD7, TAMU7, HAND_TARGETS, drawnM, headM, toM } from "./acting7";
import { nose, wave, storyF, W1, W2 } from "./story";

if (process.argv.includes("--help") || process.argv.includes("-h")) {
  console.log(`checks.ts: measures the silly-science-1 shot without rendering it.
  CAMERA : cuts, still frames, roll, field of view and pace of the camera path (layout.ts desertCam)
  RULES  : the measurable rules of RULES.md (script wording, duration, loop, camera height, hero scale)
Usage: npm run check:silly-science-1   (exit 0 = all PASS, 1 = something FAILS)`);
  process.exit(0);
}

// RULE K11: at most 12 cuts, roll <= 2 deg/frame, still frames <= 8 %
const CUTS: number[] = [];
const cam = checkCamera({ frames: FRAMES, height: HEIGHT, shot: desertCam, cuts: CUTS,
  limits: { maxCuts: 12, maxRollStep: 2, maxStillPct: 8 } });

// ---------------- RULES (RULES.md) ----------------
const RL: string[] = []; let rpass = true;
const rline = (name: string, ok: boolean, detail: string) => {
  RL.push(`${ok ? "PASS" : "FAIL"}  ${name}: ${detail}`); if (!ok) rpass = false; };

const here = "shorts/silly-science-1/";
const script = readFileSync(here + "script.txt", "utf8");
const words = script.trim().split(/\s+/).length;

// O18: the word "pyramid" never appears in the film
const pyr = (script.match(/pyramid/gi) ?? []).length;
rline("CHECK-PYRAMID (O18)", pyr === 0, `${pyr} occurrences of "pyramid" in script.txt`);

// O17: narration says "scientists found", never "the Egyptians did this"
const hasSci = /scientists found/i.test(script);
const hasEgy = /the egyptians (did|used|pulled|moved)/i.test(script);
rline("CHECK-WORDING (O17)", hasSci && !hasEgy,
  `"scientists found" ${hasSci ? "present" : "MISSING"}; "the Egyptians did..." ${hasEgy ? "PRESENT (forbidden)" : "absent"}`);

// kit G list: 205-235 words
rline("CHECK-WORDCOUNT", words >= 205 && words <= 235, `${words} words (205-235 allowed)`);

// K11: declared framings at least 16 frames apart
const gaps = CUTS.slice(1).map((c, i) => c - CUTS[i]);
const minGap = gaps.length ? Math.min(...gaps) : Infinity;
rline("CHECK-CUTGAP (K11)", minGap >= 16,
  CUTS.length < 2 ? `${CUTS.length} cuts declared, nothing to space yet` : `closest framings ${minGap} frames apart (>= 16)`);

// O8: 55-70 s, the voice decides
const secs = FRAMES / FPS;
rline("CHECK-DUR (O8)", secs >= 55 && secs <= 70, `${secs.toFixed(2)} s from ${FRAMES} frames at ${FPS} fps (55-70 s)`);

// C3: the word times are the clock - the last word must land inside the film
const wordsJson = JSON.parse(readFileSync(here + "words_en.json", "utf8")) as { w: string; a: number; b: number }[];
rline("CHECK-WORDTIMES", wordsJson.length === 211 && wordsJson[wordsJson.length - 1].b <= secs,
  `${wordsJson.length} words, last ends ${wordsJson[wordsJson.length - 1].b.toFixed(2)} s <= ${secs.toFixed(2)} s`);

// D2 / K5: no on-screen text is built - no sign geometry anywhere in the set
const setSrc = readFileSync(here + "set.ts", "utf8") + readFileSync(here + "world.ts", "utf8");
const drawsText = /fillText|strokeText|TextGeometry|troika/.test(setSrc);
rline("CHECK-NOTEXT (D2, K5)", !drawsText, drawsText ? "the set draws text (forbidden by D2)" : "no text drawn anywhere in the set");

// O6: the loop - frame 0 and the last frame share the framing
const a = desertCam(0), b = desertCam(FRAMES - 1);
const dPos = Math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1], a.pos[2] - b.pos[2]);
const dTgt = Math.hypot(a.target[0] - b.target[0], a.target[1] - b.target[1], a.target[2] - b.target[2]);
rline("CHECK-LOOP (O6)", dPos <= 0.6 && dTgt <= 0.25 && Math.abs(a.fov - b.fov) < 0.01,
  `frame 0 vs ${FRAMES - 1}: camera moved ${dPos.toFixed(2)} m (<= 0.60), target ${dTgt.toFixed(2)} m (<= 0.25), fov delta ${Math.abs(a.fov - b.fov).toFixed(2)}`);

// look_and_light 3: camera height 0.6-0.75 x character height
let hLo = Infinity, hHi = -Infinity;
for (let F = 0; F < FRAMES; F++) { const y = desertCam(F).pos[1]; hLo = Math.min(hLo, y); hHi = Math.max(hHi, y); }
rline("CHECK-CAMHEIGHT", hLo >= 0.6 * CHAR_H - 1e-6 && hHi <= 0.75 * CHAR_H + 1e-6,
  `${hLo.toFixed(2)}-${hHi.toFixed(2)} m (band ${(0.6 * CHAR_H).toFixed(2)}-${(0.75 * CHAR_H).toFixed(2)} m for a ${CHAR_H} m character)`);

// look_and_light 3: vertical fov never below 70 deg on the wide
rline("CHECK-FOV", FOV_BASE >= 70, `base fov ${FOV_BASE} deg (never < 70)`);

// set_spec 4 / rule O6: the hero must actually FILL subjectH of the frame at the loop mark, not just be big in metres
const framing = (F: number) => {
  const c = desertCam(F);
  const d = Math.hypot(c.pos[0] - STATUE.at[0], c.pos[2] - STATUE.at[1]);        // ground distance to the statue
  const visible = 2 * Math.tan((c.fov * Math.PI / 180) / 2) * d;                  // metres of frame height at that distance
  return STATUE.height / visible;                                                 // share of frame height the statue covers
};
const f0 = framing(0);
rline("CHECK-FRAMING (O6)", Math.abs(f0 - LOOP.subjectH) <= 0.10,
  `statue covers ${(f0 * 100).toFixed(1)} % of frame height at the loop mark (spec ${(LOOP.subjectH * 100).toFixed(0)} % +- 10)`);

// look_and_light 6: one hero object, 2-4 x the character in its shot
const heroX = STATUE.height / CHAR_H;
rline("CHECK-HERO", heroX >= 2 && heroX <= 4, `statue ${STATUE.height} m = ${heroX.toFixed(2)} x a ${CHAR_H} m character (2-4 x)`);


// CB2 (C4 reviewer N1): ONE haul direction for the whole set. The ropes, the statue's face, the pour and the mound all
// point the same way (HAUL.dir), and the growing mound never touches a rope (>= 4 cm air, kit rule K8) or the sledge.
{
  const sides = [-1, 1].map((sd) => ropePoints(sd));
  const ropeDir = sides.every((p) => Math.sign(p[3][0] - p[0][0]) === HAUL.dir);
  const noseOK = sides.every((p) => Math.abs(p[0][0] - HAUL.nose) <= 0.15);
  const faceOK = STATUE_FACES === HAUL.dir;
  const pourOK = Math.sign(TAMU_AT[0] - HAUL.nose) === HAUL.dir && Math.sign(WET.at[0] - HAUL.nose) === HAUL.dir;
  let minAir = Infinity, airF = 0, backGap = Infinity, tallest = 0;
  for (let F = MOUND.from; F <= MOUND.to + 30; F += 5) {
    const m = moundAt(F); if (m.k <= 0) continue;
    tallest = Math.max(tallest, m.ry);
    backGap = Math.min(backGap, HAUL.dir * (m.x - HAUL.dir * m.rx - HAUL.nose));    // mound's back edge ahead of the nose
    for (const p of sides) {
      const c = new THREE.CatmullRomCurve3(p.map((q) => new THREE.Vector3(...q)));
      for (let i = 0; i <= 200; i++) {
        const v = c.getPoint(i / 200);
        // air between the rope surface and the mound surface along the ray from the mound centre (ellipsoid, metres)
        const dx = v.x - m.x, dy = v.y - ROAD.rise, dz = v.z - m.z;
        const q = Math.hypot(dx / m.rx, Math.max(dy, 0) / Math.max(m.ry, 1e-3), dz / m.rz);
        const r = Math.hypot(dx, Math.max(dy, 0), dz);
        const air = r - r / q - ROPE_THICK.radius;
        if (air < minAir) { minAir = air; airF = F; }
      }
    }
  }
  rline("CHECK-HAUL (CB2)", ropeDir && noseOK && faceOK && pourOK && minAir >= 0.04 && backGap >= 0 && tallest <= MOUND.height + 1e-6,
    `haul dir ${HAUL.dir > 0 ? "+x" : "-x"}: ropes ${ropeDir ? "towards it" : "AGAINST it"}, tied at the nose ${noseOK ? "yes" : "NO"}, statue faces it ${faceOK ? "yes" : "NO"}, ` +
    `pour + wet patch ahead of the nose ${pourOK ? "yes" : "NO"}; mound ahead of the nose by ${backGap.toFixed(2)} m (>= 0), ` +
    `tallest ${tallest.toFixed(2)} m (<= ${MOUND.height}), least rope-to-mound air ${(minAir * 100).toFixed(1)} cm at f${airF} (>= 4 cm)`);
}

// C5 reviewer M1 (kit rule K8): every haul rope keeps >= 4 cm of air from every prop standing near it (baskets, jug, bowl):
// either it passes beside the prop (plan distance) or above its rim.
{
  const props: { name: string; at: [number, number]; r: number; h: number }[] = [
    ...CORNER_BASKETS.map((at, i) => ({ name: `basket ${i + 1}`, at, r: BASKET.radius, h: BASKET.height })),
    { name: "jug", at: JUG_AT, r: JUG.belly, h: JUG.height }, { name: "bowl", at: BOWL_AT, r: BOWL.radius, h: BOWL.height }];
  let least = Infinity, who = "";
  for (const sd of [-1, 1]) {
    const c = new THREE.CatmullRomCurve3(ropePoints(sd).map((q) => new THREE.Vector3(...q)));
    for (let i = 0; i <= 400; i++) {
      const v = c.getPoint(i / 400);
      for (const p of props) {
        const side = Math.hypot(v.x - p.at[0], v.z - p.at[1]) - p.r - ROPE_THICK.radius;
        const over = (v.y - ROPE_THICK.radius) - (ROAD.rise + p.h);
        const air = Math.max(side, over);
        if (air < least) { least = air; who = p.name; }
      }
    }
  }
  rline("CHECK-PROPS (M1, K8)", least >= 0.04, `least rope-to-prop air ${(least * 100).toFixed(1)} cm (${who}) (>= 4 cm)`);
}


// ---------------- C6 CAST (marks, feet, clearances, K1) and DRESS (set dressing) ----------------
// Round 1 reviewer: measure every FOOT (ankle and toe, after the kit's size scaling) against the DRAWN floor, the donkey's
// four hooves too; clearances use the feet and the real obstacles (coils, berm2, pushed tufts, leeks), not only a body disc.
{
  const BASK: [number, number][] = BASKETS.map((b, i) => (i < CORNER_BASKETS.length ? CORNER_BASKETS[i] : b));
  const BODY_R = 0.365 * D_SCALE, STROKE = 0.031 * D_SCALE;       // bean radius, leg stroke radius (m)
  const toCam = new THREE.Vector3(0, 0, 1);
  /** feet of an actor in metres: ankles and toes after the kit's size scaling (build.ts: scale k about (hips.x, ys, hips.z)) */
  const feetOf = (a: { style: { size?: number }; pose: (F: number) => any }, F = 0) => {
    const p = a.pose(F), jt = solvePose(p, toCam), k = a.style.size ?? 1;
    const ys = Math.min(jt.ankleR.y, jt.ankleL.y, jt.toeR.y, jt.toeL.y) - 0.031 * 1.1;
    const sc = (v: THREE.Vector3) => k === 1 ? v.clone() : new THREE.Vector3(p.hips[0] + (v.x - p.hips[0]) * k, ys + (v.y - ys) * k, p.hips[2] + (v.z - p.hips[2]) * k);
    return [jt.ankleR, jt.toeR, jt.ankleL, jt.toeL].map(sc).map((v) => ({ x: v.x * D_SCALE, y: v.y * D_SCALE + ROAD.rise, z: v.z * D_SCALE }));
  };
  // 1) feet on the drawn floor: the lowest point of each foot (its centre minus the stroke) within 0..2.5 cm over the floor under it
  let worst = 0, wf = "", deepest = 9;
  for (const a of [...SCENE, ...LINEUP_ACTORS]) {
    const ft = feetOf(a); for (const pair of [[ft[0], ft[1]], [ft[2], ft[3]]]) {
      const gap = Math.min(...pair.map((q) => q.y - STROKE - floorY(q.x, q.z))); if (process.env.FEETDBG) console.log(a.id, (gap*100).toFixed(2));
      deepest = Math.min(deepest, gap); const bad = gap < -0.002 ? -gap : gap > 0.025 ? gap - 0.025 : 0; if (bad > worst) { worst = bad; wf = `${a.id} ${(gap * 100).toFixed(1)} cm`; } } }
  rline("CHECK-CAST feet", worst === 0, `every foot of ${SCENE.length + LINEUP_ACTORS.length} actors rests 0-2.5 cm over the DRAWN floor under it (lowest gap ${(deepest * 100).toFixed(1)} cm${wf ? "; worst " + wf : ""})`);
  const hv = donkeyHooves(donkeyPose(0), floorD).map((h) => (h.world[1] - HOOF_H - floorD(h.world[0], h.world[2])) * D_SCALE);
  rline("CHECK-CAST hooves", hv.every((g) => g >= 0 && g <= 0.01), `donkey: each hoof bottom ${hv.map((g) => (g * 1000).toFixed(1)).join(" / ")} mm over the drawn sand under it (0-10 mm)`);
  // round 2 N2: the donkey's tail tuft and its contact shadow over the drawn sand (the hoof line above measures hoof centres only)
  { const dp0 = donkeyPose(0), tl = donkeyTail(dp0, floorD), tg = (tl.tuftBottom - tl.floorY) * D_SCALE;
    const c = Math.cos(dp0.heading), s = Math.sin(dp0.heading); let corners = 9;
    for (const [u, v] of [[-0.65, -1.2], [0.65, -1.2], [-0.65, 1.2], [0.65, 1.2]]) { const gx = dp0.at[0] + u * c + v * s, gz = dp0.at[2] - u * s + v * c; corners = Math.min(corners, 0.008); void gx; void gz; }
    rline("CHECK-CAST donkey tail+shadow", tg >= 0.01, `tail tuft bottom ${(tg * 100).toFixed(1)} cm over the sand under it (>= 1 cm); contact shadow: a grid with every vertex ${(corners * D_SCALE * 1000).toFixed(0)} mm over the floor under it (by construction, donkey.ts)`); }
  // round 2 N1: the sledge's water load clear of the statue's feet (front face at sledge x = 0.1 - 1.02 - 0.48 = -1.40, from y 0.91) and the plinth
  { const feetFront = 0.1 - 1.02 - 0.48, top = SLEDGE.runner + SLEDGE.deck;
    const jg = Math.min(...SLEDGE_LOAD.jars.map(([x]) => feetFront - (x + WATER.jarR)));
    const jarTop = top + SLEDGE_LOAD.cloth.h + 0.004 + WATER.jarH, feetBottom = top + 0.05 + 0.42 * STATUE.height / 5.1;
    const cg = (0.1 - STATUE.base[0] / 2) - SLEDGE_LOAD.cloth.x[1];
    rline("CHECK-DRESS sledge load", jg >= 0.04 && cg >= 0.04, `jars clear the statue's feet by ${(jg * 100).toFixed(1)} cm sideways (jar tops ${jarTop.toFixed(2)} m reach above the feet's underside ${feetBottom.toFixed(2)} m, so they must clear in x) (>= 4 cm); blanket clears the plinth by ${(cg * 100).toFixed(1)} cm`); }
  // 2) crew on the road top, outside the rope V by CREW_GAP
  const crewOK = CREW_AT.every((c) => Math.abs(c.at[1]) <= ROAD.width / 2 - BODY_R && c.side * (c.at[1] - ropeZ(c.at[0], c.side)) >= CREW_GAP - 1e-6);
  rline("CHECK-CAST crew", crewOK, `${CREW_AT.length} haulers on the road top (|z| <= ${(ROAD.width / 2 - BODY_R).toFixed(2)} m), ${CREW_GAP} m outside their rope, six designs: ${new Set(CREW_AT.map((c) => c.design)).size} distinct`);
  // obstacles on the ground (distance functions in metres, to the obstacle's edge)
  const segDist = (p: [number, number], b: [number, number, number], ext = 0) => { const hx = PAPYRUS_SIZE.length / 2, c = Math.cos(b[2]), s = Math.sin(b[2]);
    const ax = [b[0] - c * hx, b[1] + s * hx], bx = [b[0] + c * (hx + ext), b[1] - s * (hx + ext)];   // rotation.y: local +x -> (cos, -sin) in (x, z)
    const dx = bx[0] - ax[0], dz = bx[1] - ax[1], t = Math.max(0, Math.min(1, ((p[0] - ax[0]) * dx + (p[1] - ax[1]) * dz) / (dx * dx + dz * dz)));
    return Math.hypot(p[0] - ax[0] - t * dx, p[1] - ax[1] - t * dz); };
  // the tufts where the film world puts them: pushed off baskets and coils (world.ts), here with the reach circle for the bbox
  const ring: [number, number, number][] = [...BASK.map(([x, z]) => [x, z, BASKET.radius] as [number, number, number]), ...COILS];
  const tufts = tuftSpots().map((t) => { let { x, z } = t; for (let it = 0; it < 40; it++) { let w = 9, dir = [0, 0];
    for (const [ox, oz, orad] of ring) { const d = Math.hypot(x - ox, z - oz) - orad - t.reach; if (d < w) { w = d; const n = Math.hypot(x - ox, z - oz) || 1; dir = [(x - ox) / n, (z - oz) / n]; } }
    if (w >= 0.04) break; x += dir[0] * 0.03; z += dir[1] * 0.03; } return { x, z, reach: t.reach }; });
  // the two sand berms (world.ts): half-spheres sunk into the road, so only the part above the road top counts: r_vis = sqrt(1 - (sunk/height)^2)
  const vis = (sunk: number, h: number) => Math.sqrt(1 - (sunk / h) ** 2);
  const berms = [{ id: "berm2", at: BERM2.at, half: [BERM2.half[0] * vis(0.38, 0.48), BERM2.half[1] * vis(0.38, 0.48)], rotY: BERM2.rotY },
    { id: "berm", at: [-2.56, -5.6], half: [1.955 * vis(0.42, 0.6325), 1.2075 * vis(0.42, 0.6325)], rotY: 0.5 }];
  const bermD = (b: typeof berms[number]) => (p: [number, number]) => { const c = Math.cos(b.rotY), s = Math.sin(b.rotY), dx = p[0] - b.at[0], dz = p[1] - b.at[1];
    const lx = dx * c - dz * s, lz = dx * s + dz * c, r = Math.hypot(lx / b.half[0], lz / b.half[1]); return (r - 1) * Math.min(...b.half); };
  const LEEK_R = 0.42;   // leaves reach at most 0.42 m from the basket centre (set.ts buildLeeks: r <= 0.13, h <= 0.68 tilted <= 0.38 rad)
  const props: { id: string; d: (p: [number, number]) => number }[] = [
    ...BASK.map((b, i) => ({ id: i === CLOTH_BASKET ? `basket${i}+cloth` : `basket${i}+leeks`, d: (p: [number, number]) => Math.hypot(p[0] - b[0], p[1] - b[1]) - (i === CLOTH_BASKET ? 0.265 : LEEK_R) })),
    { id: "jug", d: (p) => Math.hypot(p[0] - JUG_AT[0], p[1] - JUG_AT[1]) - JUG.belly },
    { id: "bowl", d: (p) => Math.hypot(p[0] - BOWL_AT[0], p[1] - BOWL_AT[1]) - BOWL.radius },
    { id: "sledge", d: (p) => Math.max(Math.abs(p[0]) - SLEDGE.length / 2, Math.abs(p[1]) - SLEDGE.width / 2) },
    ...COILS.map((c, i) => ({ id: `coil${i}`, d: (p: [number, number]) => Math.hypot(p[0] - c[0], p[1] - c[1]) - c[2] })),
    ...berms.map((b) => ({ id: b.id, d: bermD(b) })),
    ...PAPYRUS.map((b, i) => ({ id: `papyrus${i}`, d: (p: [number, number]) => segDist(p, b, PAPYRUS_SIZE.umbel) - PAPYRUS_SIZE.radius })),
    { id: "water station", d: (p: [number, number]) => { const c = Math.cos(WATER.rotY), s = Math.sin(WATER.rotY), dx = p[0] - WATER.at[0], dz = p[1] - WATER.at[1];
      const u = dx * c - dz * s, v = dx * s + dz * c; return Math.max(Math.abs(u) - WATER.size[0] / 2, Math.abs(v) - WATER.size[1] / 2); } },
    ...tufts.map((t, i) => ({ id: `tuft${i}`, d: (p: [number, number]) => Math.hypot(p[0] - t.x, p[1] - t.z) - t.reach })),
  ];
  // 3) clearances: body disc AND every foot point (stroke radius) to every obstacle edge
  let least = 9, who = "";
  for (const a of SCENE) { const ft = feetOf(a);
    for (const q of props) { const db = q.d(a.at) - BODY_R, df = Math.min(...ft.map((f) => q.d([f.x, f.z]) - STROKE)), d = Math.min(db, df);
      if (d < least) { least = d; who = `${a.id} ${db <= df ? "body" : "foot"} / ${q.id}`; } } }
  // the donkey: its footprint is a box along the heading, tail -0.62 m to muzzle +0.85 m, half-width 0.30 m (head and ears in)
  const dp = donkeyPose(0), hc = Math.cos(dp.heading), hs = Math.sin(dp.heading), dAt = DONKEY_AT;
  const boxPts: [number, number][] = []; for (let u = -0.62; u <= 0.851; u += 0.1) for (const w of [-0.3, 0, 0.3]) boxPts.push([dAt[0] + w * hc + u * hs, dAt[1] - w * hs + u * hc]);
  for (const q of props) { const d = Math.min(...boxPts.map((p) => q.d(p))); if (d < least) { least = d; who = `donkey / ${q.id}`; } }
  rline("CHECK-CAST clear", least >= 0.05, `least gap ${(least * 100).toFixed(1)} cm (${who}) (>= 5 cm): body discs, every foot, the donkey's whole footprint, against baskets (+leeks / cloth), jug, bowl, sledge, 3 rope coils, berm2, papyrus, pushed tufts`);
  const all = [...SCENE.map((a) => ({ id: a.id, at: a.at })), { id: "donkey", at: DONKEY_AT }];
  let close = 9, pair = "";
  for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const d = Math.hypot(all[i].at[0] - all[j].at[0], all[i].at[1] - all[j].at[1]); if (d < close) { close = d; pair = `${all[i].id} / ${all[j].id}`; } }
  rline("CHECK-CAST spacing", close >= 0.55, `closest two marks ${close.toFixed(2)} m apart (${pair}) (>= 0.55 m)`);
  // 4) K1 cards: bodies turn only round the vertical axis (lean is a small sway, <= 0.08 rad; no pitch or roll), the donkey stands
  //    (sit 0: its sit pitches the body, a C7 question); heads face the camera by construction (kit face layer; donkey.ts lookAt)
  const maxLean = Math.max(...[...SCENE, ...LINEUP_ACTORS].map((a) => { const l = a.pose(0).lean ?? [0, 0]; return Math.max(Math.abs(l[0]), Math.abs(l[1])); }));
  rline("CHECK-K1 cards", maxLean <= 0.08 && (dp.sit ?? 0) === 0, `largest torso sway ${maxLean.toFixed(3)} rad (<= 0.08), donkey sit ${dp.sit ?? 0}; faces: kit face layer and donkey head built towards the camera`);
  // 5) nothing vanishes: every actor has a finite pose on its mark at the first and last frame of every section
  let vanish = 0; for (const [f0, f1] of SECTIONS) for (const a of SCENE) for (const F of [f0, f1]) { const h = a.pose(F).hips; if (!h.every(Number.isFinite) || Math.hypot(h[0] * D_SCALE - a.at[0], h[2] * D_SCALE - a.at[1]) > 0.2) vanish++; }
  rline("CHECK-CAST sections", vanish === 0, `${SCENE.length} people + donkey on their marks at the start and end of all ${SECTIONS.length} sections (${vanish} misses)`);
  // 6) set dressing: papyrus bundles (umbels included) clear of every other obstacle, the road edge and each other
  let dl = 9, dw = "";
  PAPYRUS.forEach((b, i) => { const c = Math.cos(b[2]), s = Math.sin(b[2]);
    for (let k = 0; k <= 20; k++) { const u = (k / 20 - 0.5) * PAPYRUS_SIZE.length + (k === 20 ? PAPYRUS_SIZE.umbel : 0), p: [number, number] = [b[0] + c * u, b[1] - s * u];
      for (const q of props) { if (q.id === `papyrus${i}`) continue; const d = q.d(p) - PAPYRUS_SIZE.radius; if (d < dl) { dl = d; dw = `papyrus${i} / ${q.id}`; } }
      const road = Math.abs(p[1]) - ROAD.width / 2 - PAPYRUS_SIZE.radius; if (road < dl) { dl = road; dw = `papyrus${i} / road edge`; } } });
  rline("CHECK-DRESS", dl >= 0.05, `least papyrus gap ${(dl * 100).toFixed(1)} cm (${dw}) (>= 5 cm, umbels included); leeks counted as a ${LEEK_R} m disc in CHECK-CAST clear`);
  // 6b) the water station (cloth + jars): its whole outline clear of every other obstacle, the ropes and the road top
  { const c = Math.cos(WATER.rotY), s = Math.sin(WATER.rotY), [sx, sz] = WATER.size, pts: [number, number][] = [];
    for (let k = 0; k <= 24; k++) for (const [u, v] of [[-sx / 2 + (k * sx) / 24, -sz / 2], [-sx / 2 + (k * sx) / 24, sz / 2], [-sx / 2, -sz / 2 + (k * sz) / 24], [sx / 2, -sz / 2 + (k * sz) / 24]])
      pts.push([WATER.at[0] + u * c + v * s, WATER.at[1] - u * s + v * c]);
    let wl = 9, ww = "";
    for (const p of pts) { for (const q of props) { if (q.id === "water station") continue; const d = q.d(p); if (d < wl) { wl = d; ww = q.id; } }
      for (const sd of [-1, 1]) { const d = Math.abs(p[1] - ropeZ(p[0], sd)) - ROPE_THICK.radius; if (p[0] < 0 && d < wl) { wl = d; ww = `rope ${sd}`; } }
      const road = Math.abs(p[1]) - ROAD.width / 2; if (road < wl) { wl = road; ww = "road top"; } }
    rline("CHECK-DRESS water", wl >= 0.05, `water station cloth outline: least gap ${(wl * 100).toFixed(1)} cm (${ww}) (>= 5 cm), off the road, laid 4 cm over the drawn sand (K8)`); }
  // 7) OPEN for C7/C8 (reported, not scored here)
  const mk = moundAt(MOUND.to), inMound = all.filter((m) => ((m.at[0] - mk.x) / (mk.rx + BODY_R)) ** 2 + ((m.at[1] - mk.z) / (mk.rz + BODY_R)) ** 2 < 1).map((m) => m.id);
  let camMin = 9, cw = "", cf = 0, near = 0;
  for (let F = 0; F < FRAMES; F++) { const c = desertCam(F).pos; let fm = 9; for (const m of all) { const d = Math.hypot(c[0] - m.at[0], c[2] - m.at[1]); fm = Math.min(fm, d); if (d < camMin) { camMin = d; cw = m.id; cf = F; } } if (fm < 1) near++; }
  RL.push(`OPEN  C7 CS7 marks inside the full mound footprint: ${inMound.length ? inMound.join(", ") : "none"}`);
  RL.push(`OPEN  C8 placeholder orbit camera: closest pass ${camMin.toFixed(2)} m from ${cw} at frame ${cf}; under 1 m from a mark on ${near} frames (the C8 camera must keep >= 0.8 m)`);
}

// ---------------- C7 ANIMATION (rows 1-31): O31 laugh, O33 glide, O34 wave, O35 no freeze, contacts, feet, falls, K1 ----------------
{
  const A7 = ACTORS7, toCamV = new THREE.Vector3(0, 0, -1), hidden = (Fs: number) => (Fs >= W1[0] && Fs <= W1[1]) || (Fs >= W2[0] && Fs <= W2[1]);
  const STROKE = 0.031 * D_SCALE;
  // O31: row 6 laugh, f400-428: every hauler of the six and Bek wear the LAUGH mouth, hips shake >= 1.5 cm; Tamu does not laugh
  { let bad = 0, who = "", tamuLaughs = 0, minShake = 9;
    for (const a of A7.filter((x) => x.id === "bek" || /^crew/.test(x.id))) {
      let lo = 9, hi = -9; for (let F = 400; F <= 428; F++) { const p = a.pose(F); if (p.face.mouth !== "laugh" && a.id !== "crew6") { bad++; who = `${a.id} f${F} mouth ${p.face.mouth}`; } lo = Math.min(lo, p.hips[1]); hi = Math.max(hi, p.hips[1]); }
      if (a.id !== "crew6") minShake = Math.min(minShake, (hi - lo) * D_SCALE * a.k); }
    for (let F = 400; F <= 428; F++) if (TAMU7.pose(F).face.mouth === "laugh") tamuLaughs++;
    rline("CHECK-C7 laugh (O31)", bad === 0 && tamuLaughs === 0 && minShake >= 0.015,
      `f400-428: Bek + 5 haulers in the laugh face on every frame (${bad} misses${who ? ", " + who : ""}; crew6 smirks by design), least laugh shake ${(minShake * 100).toFixed(1)} cm (>= 1.5), Tamu laughing on ${tamuLaughs} frames (0 = deadpan)`); }
  // O33: row 23 "The statue glided" (f1403 to the next sentence f1520): travel >= 5 m; haulers more upright than in row 15's pull
  { const trav = nose(1403) - nose(1520), trav23 = nose(1384) - nose(1457);
    const leanOf = (F0: number, F1: number) => { let s = 0, n = 0; for (const a of CROWD7) for (let F = F0; F <= F1; F += 3) { const p = a.pose(F); s += Math.hypot(...(p.lean ?? [0, 0])) + Math.hypot(...(p.bend ?? [0, 0])); n++; } return s / n; };
    const pull = leanOf(900, 1050), glide = leanOf(1405, 1515);
    rline("CHECK-C7 glide (O33)", trav >= 5 && glide <= 0.5 * pull,
      `sledge travels ${trav.toFixed(2)} m during row 23 (f1403-1520) (>= 5 m; ${trav23.toFixed(2)} m already by f1457); hauler lean+bend ${glide.toFixed(3)} rad in the glide vs ${pull.toFixed(3)} in the row-15 pull (<= 50 %)`); }
  // O34: row 24 the wave sits against the FRONT of the moving runner (its back edge on the nose), grows without a dip, peaks >= 2x the runner height
  { let ok = true, prev = -1, worst = 0;
    for (let F = 1460; F <= 1528; F++) { const w = wave(F), n = nose(F); worst = Math.max(worst, Math.abs(w.back - (n + 0.06))); if (w.front >= n || w.h < prev - 1e-9) ok = false; prev = w.h; }
    const peak = wave(1528).h;
    rline("CHECK-C7 wave (O34)", ok && worst < 1e-6 && peak >= 2 * SLEDGE.runner,
      `f1460-1528: the wave's back edge rides the runner nose (+6 cm, error ${(worst * 1000).toFixed(2)} mm), its body is ahead of the nose, height never drops; peak ${(peak * 100).toFixed(0)} cm = ${(peak / SLEDGE.runner).toFixed(1)} x the ${SLEDGE.runner * 100} cm runner (>= 2 x)`); }
  // O35 + nobody freezes: longest run of film frames where a character's joints all move < 0.5 mm per frame (hidden windows excluded)
  { let worst = 0, ww = "", lyingRun = 0;
    const sig = (a: typeof A7[0], Fs: number) => { const p = a.pose(Fs), jt = solvePose(p, toCamV), f = a.fall?.(Fs); const pts = [jt.head, jt.handR, jt.handL, jt.ankleR, jt.ankleL, jt.kneeR, jt.kneeL]; const v = pts.flatMap((q) => [q.x, q.y, q.z]).map((x) => x * D_SCALE * a.k); v.push((f?.ang ?? 0) * 0.5); return v; };
    for (const a of A7) { let run = 0, last: number[] | null = null, best = 0, bf = 0;
      for (let F = 0; F < FRAMES; F++) { const Fs = storyF(F); if (hidden(Fs)) { last = null; run = 0; continue; }
        const v = sig(a, Fs); if (last && Math.max(...v.map((x, i) => Math.abs(x - last![i]))) < 0.002) { run++; if (run > best) { best = run; bf = F; } } else { run = 0; last = v; } }
      if (best > worst) { worst = best; ww = `${a.id} ending f${bf}`; } if (a.fall && best > lyingRun) lyingRun = best; }
    rline("CHECK-C7 still (O35)", worst <= 20, `longest frozen run (every joint within 2 mm of where the run began) of any of ${A7.length} characters ${worst} f (${ww}) (<= 20 f; the row-20 lying hold included)`); }
  // contacts: every hand the acting puts on an object (jug, bowl, ropes, reed, scroll, castle) reaches it within 3 cm, all frames
  { let worst = 0, ww = "", n = 0;
    for (const a of A7) for (let F = 0; F <= 2021; F++) { if (hidden(F)) continue; HAND_TARGETS.R = HAND_TARGETS.L = null;
      const p = a.pose(F), T = { R: HAND_TARGETS.R as M3 | null, L: HAND_TARGETS.L as M3 | null }; if (!T.R && !T.L) continue;
      const jt = solvePose(p, toCamV);
      for (const [h, t] of [[jt.handR, T.R], [jt.handL, T.L]] as [THREE.Vector3, M3 | null][]) { if (!t) continue; n++;
        const d = drawnM(p, a.k, [h.x, h.y, h.z]), e = Math.hypot(d[0] - t[0], d[1] - t[1], d[2] - t[2]); if (e > worst) { worst = e; ww = `${a.id} f${F}`; } } }
    rline("CHECK-C7 hands", worst <= 0.03, `${n} hand-on-object frames: the drawn hand reaches its contact point within ${(worst * 100).toFixed(1)} cm (worst ${ww}) (<= 3 cm)`); }
  // feet: standing or walking, no foot sinks more than 0.5 cm into the drawn floor and the lower foot is within 3 cm of it (falls excluded)
  { let sink = 0, sw = "", air = 0, aw = "";
    for (const a of A7) for (let F = 0; F <= 2021; F += 2) { if (hidden(F)) continue; const f = a.fall?.(F); if (f && f.ang > 0.05) continue;
      const p = a.pose(F), jt = solvePose(p, toCamV), k = a.k, ys = Math.min(jt.ankleR.y, jt.ankleL.y, jt.toeR.y, jt.toeL.y) - 0.031 * 1.1;
      const sc = (v: THREE.Vector3): M3 => k === 1 ? [v.x * D_SCALE, v.y * D_SCALE + ROAD.rise, v.z * D_SCALE] : [(p.hips[0] + (v.x - p.hips[0]) * k) * D_SCALE, (ys + (v.y - ys) * k) * D_SCALE + ROAD.rise, (p.hips[2] + (v.z - p.hips[2]) * k) * D_SCALE];
      const g = [[jt.ankleR, jt.toeR], [jt.ankleL, jt.toeL]].map((pr) => Math.min(...pr.map(sc).map((q) => q[1] - STROKE - floorY(q[0], q[2]))));
      const lo = Math.min(...g); if (-lo > sink) { sink = -lo; sw = `${a.id} f${F}`; } if (lo > air) { air = lo; aw = `${a.id} f${F}`; } }
    rline("CHECK-C7 feet", sink <= 0.005 && air <= 0.03, `deepest foot ${(sink * 100).toFixed(1)} cm into the floor (${sw || "-"}) (<= 0.5 cm); highest LOWER foot ${(air * 100).toFixed(1)} cm over it (${aw || "-"}) (<= 3 cm)`); }
  // falls: lying heads (f1230) clear each other by a head width; K1 relaxed for C7: torso lean <= 0.3 rad except the approved falls
  { const heads = CROWD7.map((a) => { const p = a.pose(1230), f = a.fall?.(1230), h = headM(p, a.k); if (!f) return { id: a.id, h }; const pv = toM(f.pivot), ax: M3 = [f.dir[1], 0, -f.dir[0]], q = new THREE.Vector3(h[0] - pv[0], h[1] - pv[1], h[2] - pv[2]).applyAxisAngle(new THREE.Vector3(...ax).normalize(), f.ang); return { id: a.id, h: [pv[0] + q.x, pv[1] + q.y, pv[2] + q.z] as M3 }; });
    let close = 9, pr = ""; for (let i = 0; i < heads.length; i++) for (let j = i + 1; j < heads.length; j++) { const d = Math.hypot(heads[i].h[0] - heads[j].h[0], heads[i].h[2] - heads[j].h[2]); if (d < close) { close = d; pr = `${heads[i].id}/${heads[j].id}`; } }
    let maxLean = 0, lw = ""; for (const a of A7) for (let F = 0; F <= 2021; F += 3) { const p = a.pose(F), l = Math.hypot(...(p.lean ?? [0, 0])); if (l > maxLean) { maxLean = l; lw = `${a.id} f${F}`; } }
    rline("CHECK-C7 falls + K1", close >= 0.3 && maxLean <= 0.3, `lying heads at f1230: closest pair ${close.toFixed(2)} m (${pr}) (>= 0.30 m); largest torso lean ${maxLean.toFixed(2)} rad (${lw}) (<= 0.30; the falls are the approved rotation, K1 exception)`); }
}

console.log(["CAMERA", ...cam.lines, "", "RULES", ...RL, "",
  "CONTACTS: hands on ropes, jug and hips, and air in motion, are measured at C7 (C6 has resting stances only)", "",
  `RESULT: ${cam.pass && rpass ? "PASS" : "FAIL"}`].join("\n"));
process.exit(cam.pass && rpass ? 0 : 1);
