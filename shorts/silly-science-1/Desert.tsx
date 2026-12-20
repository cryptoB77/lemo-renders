// silly-science-1 · THE SHOT. C4 renders the SET only: no characters yet (they arrive at C6), no captions on the set still.
//   npx remotion still shorts/silly-science-1/index.ts DesertSet out/set_540.png --frame=0 --scale=0.5 --gl=angle
// Order inside a frame: place the camera -> light and living elements with that camera -> (C6: the characters).
import React, { useEffect, useLayoutEffect, useMemo, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "../../kit/character/build";
import { addSkeletonOverlay } from "../../kit/character/debug";
import { mountWorld } from "./world";
import { desertCam, LINEUP, MARKS_VIEW } from "./layout";
import { SCENE, LINEUP_ACTORS, DONKEY_SCENE, LINEUP_DONKEY, donkeyPose, type Actor } from "./acting";
import { buildDonkey, disposeDonkey } from "./donkey";

export type DesertProps = { captions?: boolean; debug?: "none" | "keyoff" | "mask";
  /** C6: false = the set only (the approved C5 still, byte-identical); true = the cast on their marks */ cast?: boolean;
  /** C6 character stills: the line-up row and its own square-on camera */ lineup?: boolean; skeleton?: boolean;
  /** C6 placement still: the scene cast seen from high above every mark */ marks?: boolean };
// debug is a MEASUREMENT aid only (CB1): "keyoff" = sun off, every surface as it looks in shadow; "mask" = flat ids (sand red, statue green)

type InnerProps = { debug: NonNullable<DesertProps["debug"]>; cast: boolean; lineup: boolean; skeleton: boolean; marks: boolean };
const Inner: React.FC<InnerProps> = ({ debug, cast, lineup, skeleton, marks }) => {
  const F = useCurrentFrame();
  const { camera, scene, gl, advance } = useThree(), cam = camera as THREE.PerspectiveCamera;
  const W = useMemo(() => mountWorld(scene, gl, cast), [scene, gl, cast]);
  const [handle] = useState(() => delayRender("sky and textures"));
  useEffect(() => { (async () => { try { await W.load(); } catch (e) { console.error(e); }
    advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); }, [W, handle, advance]);

  const s = lineup ? { pos: LINEUP.cam, target: LINEUP.target, fov: LINEUP.fov, roll: 0 }
    : marks ? { pos: MARKS_VIEW.cam, target: MARKS_VIEW.target, fov: MARKS_VIEW.fov, roll: 0 } : desertCam(F);
  const cp = new THREE.Vector3(...s.pos), tp = new THREE.Vector3(...s.target);
  const fwd = tp.clone().sub(cp).normalize();
  const up = new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll));
  cam.position.copy(cp); cam.up.copy(up); cam.lookAt(tp);
  cam.fov = s.fov; cam.near = 0.05; cam.far = 2500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();

  const e = W.update(F, cam);
  if (debug !== "none") W.debugMode(debug);

  // C6 the characters: camera and key light in the group's space (D), one build per frame (pure function of the frame)
  const actors: Actor[] = !cast ? [] : lineup ? LINEUP_ACTORS : SCENE;
  const don = !cast ? null : lineup ? LINEUP_DONKEY : DONKEY_SCENE;
  const camD = W.chars.worldToLocal(cam.position.clone()), qInv = W.chars.getWorldQuaternion(new THREE.Quaternion()).invert();
  const keyD = new THREE.Vector3(...e.character.key.dir).applyQuaternion(qInv);
  const env = (ground: number): Env => ({ cam: [camD.x, camD.y, camD.z], light: [keyD.x, keyD.y, keyD.z], ground,
    shadow: e.character.shadow, shadowStrength: e.character.shadowStrength, shadowLength: e.character.shadowLength });
  useLayoutEffect(() => {
    if (!cast) return;
    const gs = actors.map((a) => { const g = buildCharacter(a.pose(F), a.style, env(a.ground)); if (skeleton) addSkeletonOverlay(g); return g; });
    const d = don ? buildDonkey(donkeyPose(F, don.at, don.heading), env(0)) : null;
    gs.forEach((g) => W.chars.add(g)); if (d) W.chars.add(d);
    W.siteLight(W.chars, e);
    return () => { gs.forEach((g) => { W.chars.remove(g); disposeCharacter(g); }); if (d) { W.chars.remove(d); disposeDonkey(d); } };
  });
  return null;
};

export const Desert: React.FC<DesertProps> = ({ debug = "none", cast = false, lineup = false, skeleton = false, marks = false }) => {
  const { width, height } = useVideoConfig();
  return (
  <AbsoluteFill style={{ backgroundColor: "#cfe3f2" }}>
    <ThreeCanvas width={width} height={height} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 50, near: 0.05, far: 2500 }}>
      <Inner debug={debug} cast={cast} lineup={lineup} skeleton={skeleton} marks={marks} />
    </ThreeCanvas>
    {/* very soft vignette, corner/centre ~0.95 (look_and_light 4) */}
    {debug === "none" &&
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 82% 72% at 50% 48%, rgba(0,0,0,0) 64%, rgba(74,41,59,0.17) 100%)", pointerEvents: "none" }} />}
  </AbsoluteFill>
  );
};
