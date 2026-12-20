// silly-science-1 · THE SHOT. C4 renders the SET only: no characters yet (they arrive at C6), no captions on the set still.
//   npx remotion still shorts/silly-science-1/index.ts DesertSet out/set_540.png --frame=0 --scale=0.5 --gl=angle
// Order inside a frame: place the camera -> light and living elements with that camera -> (C6: the characters).
import React, { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { mountWorld } from "./world";
import { desertCam, WIDTH, HEIGHT } from "./layout";

export type DesertProps = { captions?: boolean; debug?: "none" | "keyoff" | "mask" };
// debug is a MEASUREMENT aid only (CB1): "keyoff" = sun off, every surface as it looks in shadow; "mask" = flat ids (sand red, statue green)

const Inner: React.FC<{ debug: NonNullable<DesertProps["debug"]> }> = ({ debug }) => {
  const F = useCurrentFrame();
  const { camera, scene, gl, advance } = useThree(), cam = camera as THREE.PerspectiveCamera;
  const W = useMemo(() => mountWorld(scene, gl), [scene, gl]);
  const [handle] = useState(() => delayRender("sky and textures"));
  useEffect(() => { (async () => { try { await W.load(); } catch (e) { console.error(e); }
    advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); }, [W, handle, advance]);

  const s = desertCam(F);
  const cp = new THREE.Vector3(...s.pos), tp = new THREE.Vector3(...s.target);
  const fwd = tp.clone().sub(cp).normalize();
  const up = new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll));
  cam.position.copy(cp); cam.up.copy(up); cam.lookAt(tp);
  cam.fov = s.fov; cam.near = 0.05; cam.far = 2500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();

  W.update(F, cam);
  if (debug !== "none") W.debugMode(debug);
  return null;
};

export const Desert: React.FC<DesertProps> = ({ debug = "none" }) => (
  <AbsoluteFill style={{ backgroundColor: "#cfe3f2" }}>
    <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 50, near: 0.05, far: 2500 }}>
      <Inner debug={debug} />
    </ThreeCanvas>
    {/* very soft vignette, corner/centre ~0.95 (look_and_light 4) */}
    {debug === "none" &&
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 82% 72% at 50% 48%, rgba(0,0,0,0) 64%, rgba(74,41,59,0.17) 100%)", pointerEvents: "none" }} />}
  </AbsoluteFill>
);
