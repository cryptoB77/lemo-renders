// EXAMPLE scene for the test film: plain boxes, the same camera and people as shots.ts, joins wrapped around the canvas only.
import React, { useLayoutEffect } from "react";
import { AbsoluteFill, Composition, registerRoot, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { Joined } from "../../kit/joins";
import { camera, people, SHOTS, FRAMES } from "./shots";

// three.js elements as loose components: the kit's React types do not list them
const [AmbientLight, DirectionalLight, Mesh, PlaneGeometry, MeshStandardMaterial, BoxGeometry, Group, CapsuleGeometry, SphereGeometry] = ["ambientLight", "directionalLight", "mesh", "planeGeometry", "meshStandardMaterial", "boxGeometry", "group", "capsuleGeometry", "sphereGeometry"] as any[];
const Scene: React.FC = () => {
  const F = useCurrentFrame(), { camera: c, invalidate } = useThree(), cam = c as THREE.PerspectiveCamera, s = camera(F);
  useLayoutEffect(() => { cam.position.set(...s.pos); cam.up.set(0, 1, 0); cam.lookAt(...s.target); cam.rotateZ(((s.roll ?? 0) * Math.PI) / 180); cam.fov = s.fov; cam.updateProjectionMatrix(); invalidate(); });
  return (<>
    <AmbientLight intensity={1.4} /><DirectionalLight position={[3, 5, 2]} intensity={1.6} />
    <Mesh rotation={[-Math.PI / 2, 0, 0]}><PlaneGeometry args={[40, 40]} /><MeshStandardMaterial color="#c9a35a" /></Mesh>
    <Mesh position={[0.5, 0.45, -0.3]}><BoxGeometry args={[0.35, 0.9, 0.35]} /><MeshStandardMaterial color="#b33" /></Mesh>
    {people(F).map((p) => (<Group key={p.id} position={[p.x, p.y, p.z]}>
      <Mesh position={[0, 0.65, 0]}><CapsuleGeometry args={[0.24, 0.6]} /><MeshStandardMaterial color={p.id === "a" ? "#2a6fd6" : "#1d2f66"} /></Mesh>
      <Mesh position={[0, 1.4, 0]}><SphereGeometry args={[0.25, 24, 24]} /><MeshStandardMaterial color="#f3dcc0" /></Mesh></Group>))}
  </>);
};
const Demo: React.FC = () => (<AbsoluteFill style={{ background: "#9ec9ee" }}><Joined shots={SHOTS}><ThreeCanvas width={1080} height={1920} camera={{ fov: 80 }}><Scene /></ThreeCanvas></Joined></AbsoluteFill>);
registerRoot(() => <Composition id="ShotDemo" component={Demo} durationInFrames={FRAMES} fps={30} width={1080} height={1920} />);
