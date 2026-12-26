// Frame-by-frame renderer: window.renderFrame(f) poses the world for frame f, runs the post chain
// (ink -> lens blur pre/main -> bloom + neutral tone map + grade) and resolves when the canvas holds frame f.
import * as THREE from "three";
import { EffectComposer, RenderPass, EffectPass, BloomEffect, ToneMappingEffect, ToneMappingMode, BlendFunction } from "postprocessing";
import { World } from "./world.js";
import { alive } from "./life.js";
import { InkPass, noInkFallback } from "./ink.js";
import { LensBlur } from "./lensblur.js";
import { GradeEffect, GRADES, GRADE_STRENGTH, gradeFor } from "./grade.js";

const qs = new URLSearchParams(location.search);
const W = +(qs.get("w") || 1080), H = +(qs.get("h") || 1920);
const story = await import(qs.get("story") || "../story.js");
const renderer = new THREE.WebGLRenderer({ antialias: false, stencil: false, preserveDrawingBuffer: true, powerPreference: "high-performance" });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(40, W / H, 0.1, 1500);
const world = new World(story);
scene.add(world.root);
const composer = new EffectComposer(renderer, { multisampling: 4, frameBufferType: THREE.HalfFloatType });
const ink = new InkPass(scene, cam);
const lens = new LensBlur({ maxCoC: 24, nearScale: 1.2 });
const bloom = new BloomEffect({ blendFunction: BlendFunction.ADD, intensity: 0.5, luminanceThreshold: 1.0, luminanceSmoothing: 0.2, mipmapBlur: true, levels: 6, radius: 0.6 });
const tone = new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL });
const grade = new GradeEffect(GRADES.day, GRADE_STRENGTH.day);
composer.addPass(new RenderPass(scene, cam));
composer.addPass(ink);
composer.addPass(new EffectPass(cam, lens.pre));
composer.addPass(new EffectPass(cam, lens.main));
composer.addPass(new EffectPass(cam, bloom, tone, grade));
composer.setSize(W, H);
const fwd = new THREE.Vector3(), fpt = new THREE.Vector3();

window.TOTAL = story.TOTAL;
window.renderFrame = async (f) => {
  const { S, focus } = world.update(f, cam, scene);
  draw(S, focus);
  // full-frame overlays drawn on top in 2D (white flash, vignette)
  return { flash: S.flash || 0, shake: S.shake || 0 };
};
function draw(S, focus) {
  noInkFallback(world.root);
  cam.getWorldDirection(fwd);
  if (S.focus) fpt.set(...S.focus); else fpt.copy(focus);
  lens.focus = Math.max(0.3, fpt.sub(cam.position).dot(fwd));
  lens.cInf = S.dof ?? 0.004;
  gradeFor(grade, S.light);
  composer.render();
}
// ---- used by gate.mjs: what the film really does, frame by frame ----
window.shots = () => (story.SHOTS || []).map((s) => ({ a: s.a, b: s.b, set: s.set ?? "", twist: !!s.twist, type: s.type ?? "", beat: s.beat ?? "", move: s.move ?? "", why: s.why ?? "", push: s.push ?? [], hold: s.hold ?? null, focus: s.focus ?? null, events: s.events ?? [] }));
const ray = new THREE.Raycaster(); ray.layers.set(0);
const solid = () => { const out = []; scene.traverseVisible((m) => { if (m.isMesh && m.layers.isEnabled(0) && m.material && !m.material.transparent && m.material.side !== THREE.BackSide) out.push(m); }); return out; };
const hit = (a, b, list, margin = 0.25) => { const d = b.clone().sub(a), l = d.length(); if (l < 1e-6) return false; ray.set(a, d.normalize()); ray.far = l - margin; return ray.far > 0 && ray.intersectObjects(list, false).length > 0; };
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
window.inspect = (f, deep) => {
  const { S } = world.update(f, cam, scene), c = S.cam; scene.updateMatrixWorld(true);
  const list = deep ? solid() : null;
  const at = (x, y, z) => { const v = V3(x, y, z).project(cam); return [(v.x + 1) / 2, (1 - v.y) / 2, v.z]; };
  return { cam: { pos: c.pos, look: c.look, fov: c.fov, roll: c.roll || 0 }, light: S.light, flash: S.flash || 0, shake: S.shake || 0, outdoor: S.sky !== false,
    people: (S.people || []).map((P0) => { const P = alive(P0, f), o = { ...P.opts }; delete o.light;
      const h = 1.75 * (P.scale ?? 1), head = at(P.x, P.y + h * 0.88, P.z), foot = at(P.x, P.y, P.z), top = at(P.x, P.y + h, P.z);
      const inFrame = head[2] < 1 && head[0] > 0 && head[0] < 1 && head[1] > 0 && head[1] < 1;
      return { id: String(P.okey), x: P.x, y: P.y, z: P.z, yaw: P.yaw ?? 0, roll: P.roll ?? 0, side: !!P.side, mirror: !!P.mirror, still: !!P.still, opts: o,
        screen: { h: Math.abs(foot[1] - top[1]), x: head[0], y: head[1], inFrame, dist: cam.position.distanceTo(V3(P.x, P.y + h / 2, P.z)), blocked: deep && inFrame ? hit(cam.position.clone(), V3(P.x, P.y + h * 0.88, P.z), list) : false } }; }) };
};
/** did the camera pass through a solid object between frames a and b */
window.pathHit = (a, b) => { world.update(a, cam, scene); const p = cam.position.clone(); world.update(b, cam, scene); scene.updateMatrixWorld(true); return hit(cam.position.clone(), p, solid(), 0) || hit(p, cam.position.clone(), solid(), 0); };
window.scenery = () => { const n = {}; scene.traverse((m) => { const k = m.userData.scenery; if (k) n[k] = (n[k] || 0) + 1; }); return n; };
/** frame f seen through the camera of frame camF with NO people and NO clouds: only the set and effects can change */
window.background = (f, camF) => {
  const held = story.frame(camF, world).cam;
  world.probe = { cam: held, noPeople: true };
  world.update(camF, cam, scene);            // freeze the sun on the held camera
  const { S, focus } = world.update(f, cam, scene);
  draw(S, focus); world.probe = null;
  const c = document.createElement("canvas"); c.width = 135; c.height = 240;
  const g = c.getContext("2d"); g.drawImage(renderer.domElement, 0, 0, 135, 240);
  return Array.from(g.getImageData(0, 0, 135, 240).data.filter((_, i) => i % 4 === 1));
};
window.ready = true;
