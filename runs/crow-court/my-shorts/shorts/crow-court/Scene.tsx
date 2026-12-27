// Crow court · THE SCENE: camera (shots.ts), world (world.ts), figures. Everything is a pure function of the frame, so any frame renders alone.
import React, { useEffect, useLayoutEffect, useMemo, useState } from "react";
import { continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { camera as camAt } from "./shots";
import { mountWorld } from "./world";
import { standIns } from "./figures";

export const Scene: React.FC<{ cast: "flat" | "set" }> = ({ cast }) => {
  const F = useCurrentFrame();
  const { camera, scene, gl, advance, invalidate } = useThree(), cam = camera as THREE.PerspectiveCamera;
  const W = useMemo(() => mountWorld(scene, gl, staticFile), [scene, gl]);
  const [handle] = useState(() => delayRender("skies, fonts and textures", { timeoutInMilliseconds: 110000 }));
  const [ready, setReady] = useState(false);
  useEffect(() => { (async () => { try { await W.load(); } catch (e) { console.error(e); } setReady(true); advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); }, [W, handle, advance]);
  const c = camAt(F), p = new THREE.Vector3(...c.pos), t = new THREE.Vector3(...c.target);
  cam.position.copy(p); cam.up.set(0, 1, 0).applyAxisAngle(t.clone().sub(p).normalize(), THREE.MathUtils.degToRad(c.roll ?? 0)); cam.lookAt(t);
  cam.fov = c.fov; cam.near = 0.02; cam.far = 2500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  if (ready) W.update(F, cam);
  useLayoutEffect(() => {
    if (!ready) return;
    const g = cast === "set" ? null : standIns(F, cam, W.figureLight(F)); if (g) scene.add(g.group);
    invalidate(); return () => { if (g) { scene.remove(g.group); g.dispose(); } };
  });
  return null;
};
