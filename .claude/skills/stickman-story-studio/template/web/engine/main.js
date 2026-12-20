// Frame-by-frame renderer: window.renderFrame(f) poses the world for frame f, runs the post chain
// (ink -> lens blur pre/main -> bloom + neutral tone map + grade) and resolves when the canvas holds frame f.
import * as THREE from "three";
import { EffectComposer, RenderPass, EffectPass, BloomEffect, ToneMappingEffect, ToneMappingMode, BlendFunction } from "postprocessing";
import { World } from "./world.js";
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
  noInkFallback(world.root);
  cam.getWorldDirection(fwd);
  if (S.focus) fpt.set(...S.focus); else fpt.copy(focus);
  lens.focus = Math.max(0.3, fpt.sub(cam.position).dot(fwd));
  lens.cInf = S.dof ?? 0.004;
  gradeFor(grade, S.light);
  composer.render();
  // full-frame overlays drawn on top in 2D (white flash, vignette)
  return { flash: S.flash || 0, shake: S.shake || 0 };
};
window.ready = true;
