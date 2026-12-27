// Crow court · code look · THE SCENE: camera (shots.ts), 3D court (world.ts), painted figures (look/figures2d.ts), painted finish (look/post.ts).
// Everything is a pure function of the frame, so any frame renders alone.
import React, { useEffect, useMemo, useState } from "react";
import { continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import { useFrame, useThree } from "@react-three/fiber";
import * as THREE from "three";
import { camera as camAt } from "./shots";
import type { CamFrame } from "../../checkers/camera_check";
import { mountWorld } from "./world";
import { mountPost } from "./look/post";
import { mountFigures } from "./look/figures2d";
import { POST } from "./layout";

const set = (cam: THREE.PerspectiveCamera, c: CamFrame) => { const p = new THREE.Vector3(...c.pos), t = new THREE.Vector3(...c.target); cam.position.copy(p); cam.up.set(0, 1, 0).applyAxisAngle(t.clone().sub(p).normalize(), THREE.MathUtils.degToRad(c.roll ?? 0)); cam.lookAt(t); cam.fov = c.fov; cam.near = 0.1; cam.far = 400; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); cam.matrixWorldInverse.copy(cam.matrixWorld).invert(); return cam; };
export const Scene: React.FC<{ cast: "flat" | "set"; at?: number; view?: CamFrame }> = ({ cast, at, view }) => {
  const now = useCurrentFrame(), F = at ?? now;
  const { camera, scene, gl, advance } = useThree(), cam = camera as THREE.PerspectiveCamera;
  const W = useMemo(() => mountWorld(scene, gl, staticFile), [scene, gl]);
  const L = useMemo(() => { const p = mountPost(gl); return { p, f: mountFigures(p.W, p.H) }; }, [gl]);
  const [handle] = useState(() => delayRender("set, fonts and textures", { timeoutInMilliseconds: 110000 }));
  const [ready, setReady] = useState(false);
  useEffect(() => { (async () => { try { await W.load(); } catch (e) { console.error(e); } setReady(true); })(); }, [W]);
  // a camera for any moment inside the frame, so the blur follows the camera too
  const free = useMemo(() => new THREE.PerspectiveCamera(80, 9 / 16, 0.1, 400), []);
  const camOf = (f: number) => { if (view) return set(free, view); const a = Math.floor(f), k = f - a, A = camAt(a); if (k < 1e-4) return set(free, A); const B = camAt(Math.min(a + 1, 91)), m = (x: number, y: number) => x + (y - x) * k; return set(free, { pos: A.pos.map((v, i) => m(v, B.pos[i])) as CamFrame["pos"], target: A.target.map((v, i) => m(v, B.target[i])) as CamFrame["target"], fov: m(A.fov, B.fov), roll: m(A.roll ?? 0, B.roll ?? 0) }); };
  const done = useMemo(() => ({ F: -1 }), []);
  const paint = () => { if (!ready || done.F === F) return; done.F = F; set(cam, view ?? camAt(F)); cam.aspect = 9 / 16; cam.updateProjectionMatrix(); W.update(F, cam); L.f.draw(F, (f) => camOf(f));
    if (cast === "set") L.f.layers.forEach((l) => l.canvas.getContext("2d")!.clearRect(0, 0, l.canvas.width, l.canvas.height));
    const wide = F >= 35 && F < 61, hit = F >= 84 ? Math.exp(-(F - 84) * 0.42) : 0, clack = F < 8 ? Math.exp(-F * 0.7) * 0.35 : 0, sh = hit + clack;
    L.p.render(scene, cam, L.f.layers, { t: F / 30, sun: new THREE.Vector3(-0.62, 0.62, -0.6), shadowDir: new THREE.Vector3(0.42, -0.42, -0.8), focus: wide ? [12, 34] : [4.6, 13], near: wide ? 0.6 : 1.25, beam: wide ? 0.8 : 1, beamAt: new THREE.Vector3(POST.at[0] - 0.2, 3.6, -1.4), beamA: 0.62, shake: [0.0045 * sh * Math.sin(F * 2.6), 0.0075 * sh * Math.cos(F * 3.1)] }); };
  useFrame(() => paint(), 1);
  useEffect(() => { if (!ready) return; let on = true; (async () => { await W.frame(F); if (!on) return; requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); return () => { on = false; }; }, [ready, F, W, handle, advance]);
  return null;
};
