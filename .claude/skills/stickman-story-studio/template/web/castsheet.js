// Cast sheet story module: renders every character of a video with the SAME engine and outfits as the film.
// Input: web/cast.json  { "id": { "outfit": {jacket,pants,boots,hat,...}, "seed": 3 }, ... }
// Frames: per character, 10 frames: 0 front, 1 walk-left, 2 walk-right, 3-6 face close-ups (neutral, stern, shock, grin), 7-9 spare (same as 0).
// Render:  node render.mjs out/cast "0-<10*N-1>" --w 720 --h 720 --story ../castsheet.js ; then python3 castsheet.py
import * as THREE from "three";
import { lam } from "./engine/kit.js";
export const FPS = 30;
const CAST = await (await fetch("/cast.json")).json();
const IDS = Object.keys(CAST);
export const TOTAL = Math.max(10, IDS.length * 10) + 1; // last frame = line-up of the whole cast
const hh = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
export const build = (root, world) => {
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60).rotateX(-Math.PI / 2), lam("castFloor", () => ({ color: "#f4f1e8" })));
  floor.receiveShadow = true; root.add(floor);
};
const K = (f, pos, look, fov, roll = 0) => ({ f, pos, look, fov, roll });
const VIEWS = [
  { name: "front", cam: [0, 1.1, 3.7], look: [0, 0.95, 0], fov: 34, o: { mode: "stand", expr: "smile_closed" } },
  { name: "side-left", cam: [0, 1.1, 3.7], look: [0, 0.95, 0], fov: 34, o: { mode: "march", phase: 0.25, stride: 1, expr: "neutral", facing: -1 }, extra: { side: true, noBob: true } },
  { name: "side-right", cam: [0, 1.1, 3.7], look: [0, 0.95, 0], fov: 34, o: { mode: "march", phase: 0.75, stride: 1, expr: "neutral", facing: 1 }, extra: { side: true, noBob: true, mirror: true } },
  { name: "neutral", cam: [0, 1.62, 1.5], look: [0, 1.5, 0], fov: 30, o: { mode: "stand", expr: "neutral" } },
  { name: "stern", cam: [0, 1.62, 1.5], look: [0, 1.5, 0], fov: 30, o: { mode: "stand", expr: "stern" } },
  { name: "shock", cam: [0, 1.62, 1.5], look: [0, 1.5, 0], fov: 30, o: { mode: "stand", expr: "shock" } },
  { name: "grin", cam: [0, 1.62, 1.5], look: [0, 1.5, 0], fov: 30, o: { mode: "stand", expr: "grin" } },
];
export const frame = (f, world) => {
  const ci = Math.min(IDS.length - 1, Math.floor(f / 10)), vi = Math.min(VIEWS.length - 1, f % 10 < VIEWS.length ? f % 10 : 0);
  if (f >= IDS.length * 10) {
    const n = IDS.length, ppl = IDS.map((k, i) => ({ o: CAST[k].outfit, okey: k, x: (i - (n - 1) / 2) * 0.78, y: 0, z: 0, seed: CAST[k].seed ?? 1, scale: CAST[k].scale ?? 1, opts: { blink: 0, mode: "stand", expr: "smile_closed" } }));
    return { light: "day", sunKey: 999, sunAz: 150, sunEl: 40, dof: 40, sky: false, bg: "#f4f1e8", cam: { pos: [0, 1.15, 10.5], look: [0, 0.95, 0], fov: 34, roll: 0 }, people: ppl, fx: [], flash: 0 };
  }
  const id = IDS[ci], v = VIEWS[vi], c = CAST[id], seed = c.seed ?? 1, sc = c.scale ?? 1;
  // close-up camera follows the build and the hat: kids sit lower, tall hats (shako) need more room
  let cam = v.cam, look = v.look, fixedCam = false;
  if (vi >= 3) {
    if (c.outfit.build === "kid") { cam = [0, 1.22 * sc, 1.4 * sc]; look = [0, 1.1 * sc, 0]; fixedCam = true; }
    else if (c.outfit.hat === "shako" || c.outfit.hat === "tophat") { cam = [0, 1.72, 2.1]; look = [0, 1.6, 0]; }
  }
  if (!fixedCam) { cam = [cam[0], cam[1] * sc, cam[2] * (vi >= 3 ? sc : Math.max(1, sc) * ((c.outfit.hat === "tophat" || c.outfit.hat === "shako") ? 1.12 : 1))]; look = [look[0], look[1] * sc, look[2]]; }
  const person = { o: c.outfit, okey: id, x: 0, y: 0, z: 0, seed, scale: sc, opts: { blink: 0, ...v.o }, ...(v.extra || {}) };
  return {
    light: "day", sunKey: ci * 10 + vi, sunAz: 150, sunEl: 40, dof: 40, sky: false, bg: "#f4f1e8",
    cam: { pos: cam, look, fov: v.fov, roll: 0 }, people: [person], fx: [], flash: 0,
  };
};
