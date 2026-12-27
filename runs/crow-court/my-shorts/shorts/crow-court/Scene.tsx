// Crow court · THE SCENE: camera (shots.ts), world (world.ts), figures. Everything is a pure function of the frame, so any frame renders alone.
import React, { useEffect, useLayoutEffect, useMemo, useState } from "react";
import { continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { camera as camAt } from "./shots";
import type { CamFrame } from "../../checkers/camera_check";
import { mountWorld } from "./world";
import { figures } from "./figures";
import { loadPainted } from "./rig/puppet";
import { PAINTED } from "./rig/painted";
import type { Version } from "./acting";

/** only for the swap test: every part replaced by a test picture */
const SWAP = ["boy/head", "boy/headwrap", "boy/tail", "boy/tunic", "boy/sash", "boy/pouch", "crow/tail", "crow/leg", "crow/body", "crow/wing1", "crow/wing2", "crow/head", "crow/beakUp", "crow/beakLow", "crow/far1", "crow/far2", "tiger/throat", "tiger/body", "tiger/head", "tiger/jaw", "tiger/earNear", "tiger/earFar", "tiger/paw", "tiger/foreleg"];
export const Scene: React.FC<{ cast: "flat" | "set" | "swap"; /** acting version of shot 1a */ version?: Version; /** still of the set: state of the world at another frame, own camera */ at?: number; view?: CamFrame }> = ({ cast, at, view, version = 1 }) => {
  const now = useCurrentFrame(), F = at ?? now;
  const { camera, scene, gl, advance, invalidate } = useThree(), cam = camera as THREE.PerspectiveCamera;
  const W = useMemo(() => mountWorld(scene, gl, staticFile), [scene, gl]);
  const [handle] = useState(() => delayRender("skies, fonts and textures", { timeoutInMilliseconds: 110000 }));
  const [ready, setReady] = useState(false);
  useEffect(() => { (async () => { try { await W.load(); await loadPainted(cast === "swap" ? SWAP : PAINTED, staticFile); } catch (e) { console.error(e); } setReady(true); })(); }, [W]);
  const c = view ?? camAt(F), p = new THREE.Vector3(...c.pos), t = new THREE.Vector3(...c.target);
  cam.position.copy(p); cam.up.set(0, 1, 0).applyAxisAngle(t.clone().sub(p).normalize(), THREE.MathUtils.degToRad(c.roll ?? 0)); cam.lookAt(t);
  cam.fov = c.fov; cam.near = 0.02; cam.far = 2500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  if (ready) W.update(F, cam);
  // the still is taken only after a pass with everything loaded AND placed for this frame
  useEffect(() => { if (!ready) return; let on = true; (async () => { await W.frame(F); if (!on) return; advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); return () => { on = false; }; }, [ready, F, W, handle, advance]);
  useLayoutEffect(() => {
    if (!ready) return;
    const g = cast === "set" ? null : figures(F, cam, version); if (g) scene.add(g.group);
    invalidate(); return () => { if (g) { scene.remove(g.group); g.dispose(); } };
  });
  return null;
};
