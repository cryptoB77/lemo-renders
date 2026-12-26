// NEW CAST SHEET (r2c section 3): every named role in its NEW costume, front / three-quarter / side
// (walking) / two expressions, plus line-ups. cast.json is not read for the costume - the looks come
// from web/looks.js and are merged over the cast entry, which is the additive route the owner set.
//   node render.mjs out/castlook "0-N" --w 720 --h 720 --story ../castlook.js
import * as THREE from "three";
import { lam } from "./engine/kit.js";
import { LOOKS } from "./looks.js";
export const FPS = 30;

const CAST = await (await fetch("./cast.json")).json();

// order matters: the four roles the owner asked to be able to tell apart come first
const ROLES = ["formosus", "stephen", "cardinal", "theodore", "lawyer", "oldPope", "kingBulgaria",
               "deacon", "monk", "guard", "arnulf", "sergius", "boniface", "philip", "john",
               "spoletoDuke", "spoletoKid", "fisherman"];

const VIEWS = [
  { name: "front",   cam: [0, 1.15, 3.9],  look: [0, 0.98, 0], fov: 34, o: { mode: "stand", expr: "neutral" } },
  { name: "three-q", cam: [1.5, 1.15, 3.5], look: [0, 0.98, 0], fov: 34, o: { mode: "stand", expr: "stern" } },
  { name: "side",    cam: [0, 1.15, 3.9],  look: [0, 0.98, 0], fov: 34,
    o: { mode: "march", phase: 0.25, stride: 1, expr: "neutral", facing: 1 },
    extra: { side: true, noBob: true } },
  { name: "face",    cam: [0, 1.80, 2.1],  look: [0, 1.66, 0], fov: 30, o: { mode: "stand", expr: "shock" } },
  { name: "face2",   cam: [0, 1.80, 2.1],  look: [0, 1.66, 0], fov: 30, o: { mode: "stand", expr: "grin" } },
];
const LINEUPS = 3;                      // 18 roles, 6 to a line-up
export const TOTAL = ROLES.length * VIEWS.length + LINEUPS;

const outfit = (id) => ({ ...(CAST[id] ? CAST[id].outfit : {}), ...(LOOKS[id] || {}) });
const seedOf = (id, i) => (CAST[id] && CAST[id].seed) || (3 + i * 7);
const scaleOf = (id) => (CAST[id] && CAST[id].scale) || 1.0;

export const build = (root) => {
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(90, 90).rotateX(-Math.PI / 2),
    lam("castFloor", () => ({ color: "#f4f1e8" })));
  floor.receiveShadow = true; root.add(floor);
};

export const frame = (f) => {
  const base = ROLES.length * VIEWS.length;
  if (f >= base) {
    const g = f - base, per = Math.ceil(ROLES.length / LINEUPS);
    const group = ROLES.slice(g * per, (g + 1) * per);
    const n = group.length;
    const ppl = group.map((id, i) => ({ o: outfit(id), okey: id + "_L", x: (i - (n - 1) / 2) * 0.95,
      y: 0, z: 0, seed: seedOf(id, i), scale: scaleOf(id),
      opts: { blink: 0, mode: "stand", expr: "neutral" } }));
    return { light: "day", sunKey: 800 + g, sunAz: 150, sunEl: 40, dof: 40, sky: false,
      bg: "#f4f1e8", // 6 figures at 0.95 m span 4.75 m plus body width; at z 7.9 the square sheet sees only
      // 4.83 m, so the outer two were cut by the frame edge.
      cam: { pos: [0, 1.25, 10.9], look: [0, 1.0, 0], fov: 34, roll: 0 },
      people: ppl, fx: [], flash: 0 };
  }
  const ri = Math.floor(f / VIEWS.length), vi = f % VIEWS.length;
  const id = ROLES[ri], v = VIEWS[vi], o = outfit(id);
  // the tall headgear needs more room in the face views or the tiara and mitre are cropped, which
  // would make a drawing look like a defect
  let cam = v.cam, look = v.look;
  const sc = scaleOf(id);
  // THE FACE VIEWS MUST FOLLOW THE FIGURE, not a fixed height. Pinning the look point at y 1.66
  // rendered the two kid-scale roles with no head in frame at all: deacon (scale 0.82) came back as
  // a sliver of skull at the bottom edge and spoletoKid (0.70) as a COMPLETELY EMPTY FRAME.
  if (vi >= 3) {
    // r2e: 1.66*scale is the ADULT head height. A `kid` build is proportioned differently - the
    // reviewer measured deacon's head centre at 0.86 m (scale 0.82) and spoletoKid's at 0.73 (0.70),
    // i.e. about 1.05*scale, not 1.66. Using the adult figure put both their heads out of frame.
    const kid = (o.build || "adult") === "kid";
    const headY = (kid ? 1.05 : 1.66) * sc;
    cam = [0, headY + 0.14, 2.1 * sc];
    look = [0, headY, 0];
    // tall headgear needs the lens further back again or the tiara, mitre and galero are cropped
    if (o.hat === "tiara" || o.hat === "mitre") { cam = [0, headY + 0.29, 2.9 * sc]; look = [0, headY + 0.06, 0]; }
    if (o.hat === "galero") { cam = [0, headY + 0.22, 2.6 * sc]; look = [0, headY + 0.04, 0]; }
    if (o.hat === "tophat" || o.hat === "shako" || o.hat === "shako_tall") { cam = [0, headY + 0.34, 3.0 * sc]; look = [0, headY + 0.04, 0]; }
  } else {
    // THE FULL-BODY VIEWS were never adjusted for headgear at all, so the top of the hat was cut
    // dead flat by the frame edge on every tall-hatted role: tiara, mitre, tophat, shako, galero.
    const TALL = ["tiara", "mitre", "tophat", "shako", "shako_tall", "galero"].includes(o.hat);
    if (TALL) { cam = [v.cam[0], 1.40, v.cam[2] * 1.26]; look = [0, 1.05, 0]; }
  }
  const person = { o, okey: id, x: 0, y: 0, z: 0, seed: seedOf(id, ri), scale: scaleOf(id),
    opts: { blink: 0, ...v.o }, ...(v.extra || {}) };
  return { light: "day", sunKey: ri * 10 + vi, sunAz: 150, sunEl: 40, dof: 40, sky: false,
    bg: "#f4f1e8", cam: { pos: cam, look, fov: v.fov, roll: 0 }, people: [person], fx: [], flash: 0 };
};
