// Double Take · Tamu test: one cell per frame (0 old · 1-3 A rest, bored, shock · 4-6 B · 7-10 B with the resting-eye options 1-4). Same camera, light and floor for all, so only the character changes.
import React, { useLayoutEffect } from "react";
import { AbsoluteFill, Composition, registerRoot, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "./kitc/build";
import { drop } from "./kitc/props_dt";
import { applySiteLight } from "./kitc/paint";
import { DIM, local, type Pose3, type V3, type Face } from "./kitc/skeleton";
import { OLD, A, B, FACES, EYES } from "./cast_dt";
export const W = 960, H = 1500;
const CAM: V3 = [0, 2.3, 17], L: V3 = [0.5, 0.42, 0.76];
const T = 0.45, dl = (g: number, r: number, u: number, f: number): V3 => local([0, 0, 0], g, r, u, f);
/** the Short's own resting stance (acting.ts `stance`), on a flat floor */
function stance(g: number, handR: V3, handL: V3, face: Face, extra: Partial<Pose3> = {}): Pose3 {
  const c = local([0, 1.21, 0], g, 0.1, 0, 0), f: V3 = [0, 0.034, 0];
  return { hips: c, turn: g, footR: { p: local(f, g, 0.3, 0, 0), heading: g - 0.6 }, footL: { p: local(f, g, -0.44, DIM.foot * Math.sin(T), 0.22), heading: g + 0.55, toe: T }, kneePoleR: dl(g, 0.9, 0, 0.45), kneePoleL: dl(g, -0.25, 0, 1),
    handR: local(c, g, ...handR), handL: local(c, g, ...handL), elbowPoleR: dl(g, 1, -0.2, -0.3), elbowPoleL: dl(g, -1, -0.2, -0.3), face, ...extra };
}
function shock(face: Face, k: number): Pose3 {   // the second look: a hop, everything flies up
  const g = -0.08, c: V3 = [0.02, 1.42, 0];
  return { hips: c, turn: g, lean: [0.1, -0.05], bend: [-0.07, 0], head: { dy: 0.07, hatY: 0.035, flare: 1, tilt: 0.05 }, coat: 1,
    footR: { p: local(c, g, 0.62, -1.02, 0.1), heading: g - 1.3, toe: 0.5 }, footL: { p: local(c, g, -0.42, -0.86, 0.2), heading: g + 1.3, toe: 0.75 }, kneePoleR: dl(g, 1, 0.4, 0.4), kneePoleL: dl(g, -1, 0.5, 0.5),
    handR: local(c, g, 0.98, 1.5, 0.2), handL: local(c, g, -0.98, 1.42, 0.2), elbowPoleR: dl(g, 0.6, -1, 0), elbowPoleL: dl(g, -0.6, -1, 0), jugFree: { p: [-1.2, 3.68 + 0.1 * k, 0.1], rot: 0.45 }, face };
}
const Scene: React.FC = () => {
  const F = useCurrentFrame(), { scene, camera, invalidate } = useThree(), cam = camera as THREE.PerspectiveCamera;
  useLayoutEffect(() => {
    cam.position.set(...CAM); cam.fov = 15.6; cam.near = 1; cam.far = 60; cam.lookAt(0, 2.05, 0); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const strong = F > 3, sty = F === 0 ? OLD.style : strong ? B : A, fc = FACES(strong ? 1.42 : 1.28), m = F === 0 || F > 6 ? 0 : (F - 1) % 3;
    const env: Env = { cam: CAM, light: L, ground: 0, shadow: "#4a293b", shadowStrength: 0.5, shadowLength: 1.7 };
    const hip: V3 = [-0.47, 0.5, 0.06];
    const pose = F === 0 ? stance(0, [0.42, 0.3, 0.12], [-0.42, 0.3, 0.12], OLD.face)
      : m === 0 ? stance(0, [0.72, 0.38, 0.15], hip, F > 6 ? EYES[F - 7] : fc.rest, { lean: [0.03, 0], head: { tilt: -0.04 } })
      : m === 1 ? stance(0.42, [0.62, 0.3, 0.25], [-0.44, 0.4, 0.1], fc.bored, { lean: [-0.09, 0], bend: [0.11, 0], head: { tilt: -0.2, dy: -0.05, dx: 0.05, turn: 0.5 }, jugSwing: 0.02 })
      : shock(fc.shock, strong ? 1.5 : 1);
    const g = buildCharacter(pose, sty, env), all = new THREE.Group(); all.add(g);
    if (m === 2 && F) {
      const D: [number, number, number, number][] = [[-1.02, 3.98, 0.08, -0.35], [-0.8, 3.78, 0.055, -0.8], [-1.3, 3.94, 0.045, 0.3], [-0.56, 2.6, 0.055, 0.8], ...(strong ? [[-0.78, 4.02, 0.05, -0.6]] as [number, number, number, number][] : []), [0.68, 2.8, 0.065, -0.9]];
      for (const [x, y, r, a] of D) { const d = drop(r, L); d.position.set(x, y, 0.4); d.rotation.z = a; all.add(d); }
    }
    applySiteLight(all, { color: "#fff0dc", ambient: "#c3cbe2" }); if (F === 0) applySiteLight(all, { color: "#fff0dc", ambient: "#a9bedd" });
    scene.add(all); invalidate(); return () => { scene.remove(all); disposeCharacter(g); };
  });
  return null;
};
/** a plain painted wall and floor in the first Short's colours */
const Back: React.FC<{ hot: boolean }> = ({ hot }) => {
  const y = 1165, wav = (k: number) => { let d = `M0 ${k}`; for (let i = 0; i <= 12; i++) d += ` L${i * 80} ${k + 7 * Math.sin(i * 1.7 + k)}`; return d; };
  return <svg width={W} height={H} style={{ position: "absolute" }}>
    <defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={hot ? "#F6B84A" : "#8FC3CF"} /><stop offset="1" stopColor={hot ? "#FBE0A0" : "#F3E2BF"} /></linearGradient><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#D9BB8C" /><stop offset="1" stopColor="#C4A273" /></linearGradient></defs>
    <rect width={W} height={H} fill="url(#w)" />
    {hot && Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * Math.PI * 2 + 0.1; return <path key={i} d={`M480 560 L${480 + 1500 * Math.cos(a)} ${560 + 1500 * Math.sin(a)} L${480 + 1500 * Math.cos(a + 0.19)} ${560 + 1500 * Math.sin(a + 0.19)}Z`} fill="#FFF3CF" opacity={0.55} />; })}
    <path d={`M0 ${y} Q240 ${y - 34} 480 ${y - 6} T960 ${y - 14} V${H} H0Z`} fill="url(#f)" />
    {[1230, 1330, 1420].map((k) => <path key={k} d={wav(k)} stroke="#A98659" strokeWidth={4} fill="none" opacity={0.6} strokeLinejoin="round" />)}
  </svg>;
};
const Cell: React.FC = () => <AbsoluteFill><Back hot={[3, 6].includes(useCurrentFrame())} /><ThreeCanvas width={W} height={H} gl={{ antialias: true, alpha: true }}><Scene /></ThreeCanvas></AbsoluteFill>;
registerRoot(() => <Composition id="Tamu" component={Cell} durationInFrames={11} fps={30} width={W} height={H} />);
