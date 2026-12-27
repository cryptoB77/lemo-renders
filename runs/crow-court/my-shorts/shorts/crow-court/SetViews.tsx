// Crow court · STILLS OF THE EMPTY SET (gate C4): one frame = one view. Never rendered as a clip.
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import type { CamFrame } from "../../checkers/camera_check";
import { WIDTH, HEIGHT } from "./layout";
import { camera } from "./shots";
import { Scene } from "./Scene";
/** at = the frame whose state (doors, light) is shown; view = own camera, otherwise the film's camera of that frame */
export const SET_VIEWS: { name: string; at: number; view?: CamFrame }[] = [
  { name: "court", at: 140, view: { pos: [-1.55, 2.2, 6.7], target: [0.5, 2.6, -1.2], fov: 82, roll: 0 } },
  { name: "hook", at: 0 }, { name: "low", at: 80 }, { name: "cushion", at: 140 }, { name: "balcony", at: 151 }, { name: "dungeon", at: 215 }, { name: "exhibit", at: 250 },
  { name: "witness", at: 373 }, { name: "tiers", at: 455 }, { name: "bench", at: 500 }, { name: "gold", at: 1008 }, { name: "gate", at: 1735 }, { name: "wide", at: 60 },
  { name: "rail", at: 800 }, { name: "desk", at: 590 }, { name: "store", at: 300 }, { name: "sackview", at: 1340 }, { name: "park", at: 1375 }, { name: "tally", at: 1490 }, { name: "box", at: 1800 }, { name: "loop", at: 1908 },
  { name: "stairs", at: 700, view: { pos: [1.2, 1.9, 5.2], target: [5.4, 2.7, 2.2], fov: 78, roll: 0 } },
  { name: "portrait", at: 540 },
];
export const SetViews: React.FC = () => { const v = SET_VIEWS[useCurrentFrame()]; return <AbsoluteFill><ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 80, near: 0.02, far: 2500 }}><Scene cast="set" at={v.at} view={v.view ?? camera(v.at)} /></ThreeCanvas></AbsoluteFill>; };
