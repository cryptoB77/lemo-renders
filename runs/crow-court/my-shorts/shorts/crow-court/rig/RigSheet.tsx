// Crow court · RIG SHEET: stills only. Frame 0 = the boy's poses, 1 = the crow's and the tiger's, 2 = the same with the joints marked (debug view).
import React, { useLayoutEffect, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildBoy, type BoyPose } from "./boy";
import { buildPuppet } from "./puppet";
import { CROW, CROW_PPM, crowJoints, type CrowPose } from "./crow";
import { TIGER, TIGER_PPM, tigerJoints } from "./tiger";
import { boyPose, FACE } from "../acting";
const Stage: React.FC<{ page: number }> = ({ page }) => {
  const { scene, camera, advance } = useThree(), [h] = useState(() => delayRender("rig sheet"));
  useLayoutEffect(() => {
    const cam = camera as THREE.PerspectiveCamera; cam.position.set(0, 0, 30); cam.fov = 2 * THREE.MathUtils.radToDeg(Math.atan(4 / 30)); cam.near = 1; cam.far = 100; cam.lookAt(0, 0, 0); cam.updateProjectionMatrix();
    const cell = (i: number, n: number): [number, number] => [-4.5 + (9 / n) * ((i % n) + 0.5), i < n ? 0.35 : -3.65];
    if (page === 0) {
      const S: BoyPose[] = [boyPose(0), boyPose(12), boyPose(16), boyPose(25), boyPose(80), boyPose(84), boyPose(120), { ...boyPose(1000), face: FACE.rest }];
      S.forEach((p, i) => { const [x, y] = cell(i, 4), b = buildBoy(p, { cam: [-x, 2 - y, 30], light: [-0.42, 0.6, 0.68], color: "#fff0dc", ambient: "#ffffff" }); b.group.position.set(x, y, 0); scene.add(b.group); });
    } else {
      const C: CrowPose[] = [{ reach: [840, 560], head: 0.06, look: [0.5, 0.6] }, { reach: [900, 700], body: 0.07, look: [0.6, 0.3], mad: 0.7 }, {}, { beak: 1, mad: 1, head: -0.2 }, { squat: 1, legs: null, mad: 0.2 }, { flap: 1, legs: [0.4, 0.3], body: -0.2 }, { flap: -1, legs: [0.4, 0.3], body: -0.2, beak: 1 }, { turnHead: true }];
      C.forEach((p, i) => { const q = buildPuppet("crow", CROW, crowJoints(p), CROW_PPM); q.group.position.set(-4.5 + 1.8 * ((i % 5) + 0.45), i < 5 ? 1.7 : -0.6, 0); q.group.scale.setScalar(1.75); scene.add(q.group); if (page === 2) mark(q.group, scene); });
      [{ jaw: 1 }, { jaw: 0.4 }, { jaw: 0, blink: 1, ears: 0.35 }].forEach((p, i) => { const q = buildPuppet("tiger", TIGER, tigerJoints(p), TIGER_PPM); q.group.position.set(-3.6 + 2.9 * i, -2.5, 0); q.group.scale.setScalar(1.6); scene.add(q.group); if (page === 2) mark(q.group, scene); });
    }
    advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(h); });
  }, []); // eslint-disable-line
  return null;
};
const mark = (g: THREE.Group, scene: THREE.Scene) => { g.updateMatrixWorld(true); const pts: [THREE.Vector3, THREE.Vector3 | null][] = []; g.traverse((o) => { if ((o as THREE.Group).isGroup) { const p = o.getWorldPosition(new THREE.Vector3()), q = o !== g && o.parent ? o.parent.getWorldPosition(new THREE.Vector3()) : null; pts.push([p, q]); } }); for (const [p, q] of pts) { const m = new THREE.Mesh(new THREE.CircleGeometry(0.045, 16), new THREE.MeshBasicMaterial({ color: "#ff00a8", depthTest: false, transparent: true, toneMapped: false })); m.renderOrder = 50; m.position.copy(p); m.position.z += 0.2; scene.add(m); if (q) { const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints([p, q]), new THREE.LineBasicMaterial({ color: "#ff00a8", depthTest: false, transparent: true, toneMapped: false })); l.renderOrder = 49; scene.add(l); } } };
export const RigSheet: React.FC = () => <AbsoluteFill style={{ backgroundColor: "#B9DCEB" }}><ThreeCanvas width={2160} height={1920} gl={{ antialias: true }}><Stage page={useCurrentFrame()} /></ThreeCanvas></AbsoluteFill>;
