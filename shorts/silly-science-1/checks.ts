// silly-science-1 · CHECKS WITHOUT RENDERING: the camera path and the measurable rules from RULES.md, on all 2030 frames.
//   npm run check:silly-science-1      (esbuild bundles this for node, then runs it)
// Exit 0 = all PASS, 1 = something FAILS. It only reports: fix the numbers in layout.ts and run it again.
// NOTE: imports layout.ts ONLY. desert.ts / world.ts / lights.ts paint canvas textures and need a browser.
// C6: the cast stands on marks (CHECK-CAST, CHECK-DRESS); hands on objects and air in motion are measured at C7.
import { readFileSync } from "fs";
import { checkCamera } from "../../checkers/camera_check";
import * as THREE from "three";
import { desertCam, FRAMES, HEIGHT, FPS, LOOP, STATUE, CHAR_H, FOV_BASE, CAM_H, HAUL, MOUND, moundAt, ropePoints, ROPE_THICK, ROAD, SLEDGE, STATUE_FACES, TAMU_AT, WET, CORNER_BASKETS, BASKET, JUG_AT, BOWL_AT, JUG, BOWL,
  BASKETS, PAPYRUS, PAPYRUS_SIZE, CREW_AT, CREW_GAP, ropeZ, DONKEY_AT, D_SCALE, m2D, tuftSpots } from "./layout";
import { SCENE, LINEUP_ACTORS, groundD, CAM_FIX } from "./acting";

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


// ---------------- C6 CAST (marks, feet, clearances) and DRESS (set dressing) ----------------
{
  const BASK: [number, number][] = BASKETS.map((b, i) => (i < CORNER_BASKETS.length ? CORNER_BASKETS[i] : b));
  const BODY_R = 0.365 * D_SCALE;                      // the bean's widest radius in metres (DIM.rmax)
  // 1) feet: the lowest foot point of every actor sits on its own floor (kit stance: 0.034 D above it)
  let worstFoot = 0, wf = "";
  for (const a of [...SCENE, ...LINEUP_ACTORS]) { const p = a.pose(0), y = Math.min(p.footR.p[1], p.footL.p[1]) - a.ground;
    const err = Math.abs(y - 0.034); if (err > worstFoot) { worstFoot = err; wf = a.id; } }
  rline("CHECK-CAST feet", worstFoot < 0.002, `lowest foot 0.034 D over its own floor on every mark (worst error ${worstFoot.toFixed(4)} D${wf ? ", " + wf : ""})`);
  // 2) crew on the road top, outside the rope V by CREW_GAP
  const crewOK = CREW_AT.every((c) => Math.abs(c.at[1]) <= ROAD.width / 2 - BODY_R && c.side * (c.at[1] - ropeZ(c.at[0], c.side)) >= CREW_GAP - 1e-6);
  rline("CHECK-CAST crew", crewOK, `${CREW_AT.length} haulers on the road top (|z| <= ${(ROAD.width / 2 - BODY_R).toFixed(2)} m) and ${CREW_GAP} m outside their rope`);
  // 3) clearances between marks and props (body edge to prop edge >= 10 cm; characters >= 0.55 m apart centre to centre)
  const marks: { id: string; at: [number, number] }[] = SCENE.map((a) => ({ id: a.id + "@" + a.at.map((v) => v.toFixed(1)).join(","), at: a.at }));
  const segDist = (p: [number, number], b: [number, number, number]) => { const hx = PAPYRUS_SIZE.length / 2, c = Math.cos(b[2]), s = Math.sin(b[2]);
    const ax = [b[0] - c * hx, b[1] + s * hx], bx = [b[0] + c * hx, b[1] - s * hx];   // rotation.y: local +x -> (cos, -sin) in (x, z)
    const dx = bx[0] - ax[0], dz = bx[1] - ax[1], t = Math.max(0, Math.min(1, ((p[0] - ax[0]) * dx + (p[1] - ax[1]) * dz) / (dx * dx + dz * dz)));
    return Math.hypot(p[0] - ax[0] - t * dx, p[1] - ax[1] - t * dz); };
  const props: { id: string; d: (p: [number, number]) => number }[] = [
    ...BASK.map((b, i) => ({ id: `basket${i}`, d: (p: [number, number]) => Math.hypot(p[0] - b[0], p[1] - b[1]) - BASKET.radius })),
    { id: "jug", d: (p) => Math.hypot(p[0] - JUG_AT[0], p[1] - JUG_AT[1]) - JUG.belly },
    { id: "bowl", d: (p) => Math.hypot(p[0] - BOWL_AT[0], p[1] - BOWL_AT[1]) - BOWL.radius },
    { id: "sledge", d: (p) => Math.max(Math.abs(p[0]) - SLEDGE.length / 2, Math.abs(p[1]) - SLEDGE.width / 2) },
    ...PAPYRUS.map((b, i) => ({ id: `papyrus${i}`, d: (p: [number, number]) => segDist(p, b) - PAPYRUS_SIZE.radius })),
    ...tuftSpots().map((t, i) => ({ id: `tuft${i}`, d: (p: [number, number]) => Math.hypot(p[0] - t.x, p[1] - t.z) - t.reach })),
  ];
  let least = 9, who = "";
  for (const m of [...marks, { id: "donkey", at: DONKEY_AT }]) for (const q of props) { const d = q.d(m.at) - (m.id === "donkey" ? 0.6 : BODY_R); if (d < least) { least = d; who = `${m.id} / ${q.id}`; } }
  rline("CHECK-CAST clear", least >= 0.10, `least body-to-prop gap ${(least * 100).toFixed(0)} cm (${who}) (>= 10 cm; donkey counted as a 0.6 m disc)`);
  let close = 9, pair = "";
  const all = [...marks, { id: "donkey", at: DONKEY_AT }];
  for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) { const d = Math.hypot(all[i].at[0] - all[j].at[0], all[i].at[1] - all[j].at[1]); if (d < close) { close = d; pair = `${all[i].id} / ${all[j].id}`; } }
  rline("CHECK-CAST spacing", close >= 0.55, `closest two marks ${close.toFixed(2)} m apart (${pair}) (>= 0.55 m)`);
  // 4) set dressing: papyrus bundles clear of baskets, jug, bowl, sledge, the road edge and each other (>= 10 cm), and off the rope V
  let dl = 9, dw = "";
  PAPYRUS.forEach((b, i) => { const c = Math.cos(b[2]), s = Math.sin(b[2]);
    for (let k = 0; k <= 20; k++) { const u = (k / 20 - 0.5) * PAPYRUS_SIZE.length, p: [number, number] = [b[0] + c * u, b[1] - s * u];
      for (const q of props) { if (q.id === `papyrus${i}`) continue; const d = q.d(p) - PAPYRUS_SIZE.radius; if (d < dl) { dl = d; dw = `papyrus${i} / ${q.id}`; } }
      const road = Math.abs(p[1]) - ROAD.width / 2 - PAPYRUS_SIZE.radius; if (road < dl) { dl = road; dw = `papyrus${i} / road edge`; } } });
  rline("CHECK-DRESS", dl >= 0.10, `least papyrus-bundle gap ${(dl * 100).toFixed(0)} cm (${dw}) (>= 10 cm; bundles lie off the road, so off the rope V)`);
  // 5) OPEN for C7/C8 (reported, not scored here): marks inside the mound's full footprint, and the placeholder orbit camera passing a mark
  const mk = moundAt(MOUND.to), inMound = all.filter((m) => ((m.at[0] - mk.x) / (mk.rx + BODY_R)) ** 2 + ((m.at[1] - mk.z) / (mk.rz + BODY_R)) ** 2 < 1).map((m) => m.id);
  let camMin = 9, cw = "", cf = 0;
  for (let F = 0; F < FRAMES; F++) { const c = desertCam(F).pos; for (const m of all) { const d = Math.hypot(c[0] - m.at[0], c[2] - m.at[1]); if (d < camMin) { camMin = d; cw = m.id; cf = F; } } }
  RL.push(`OPEN  C7 CS7 marks inside the full mound footprint: ${inMound.length ? inMound.join(", ") : "none"}`);
  RL.push(`OPEN  C8 placeholder orbit camera: closest pass ${camMin.toFixed(2)} m from ${cw} at frame ${cf} (the C8 camera must keep >= 0.8 m)`);
  void groundD; void CAM_FIX; void m2D;
}

console.log(["CAMERA", ...cam.lines, "", "RULES", ...RL, "",
  "CONTACTS: hands on ropes, jug and hips, and air in motion, are measured at C7 (C6 has resting stances only)", "",
  `RESULT: ${cam.pass && rpass ? "PASS" : "FAIL"}`].join("\n"));
process.exit(cam.pass && rpass ? 0 : 1);
