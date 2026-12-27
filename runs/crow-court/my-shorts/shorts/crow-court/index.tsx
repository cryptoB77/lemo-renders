// Crow court · THE FILM: the 3D canvas (camera and people come from shots.ts / stage.ts, the same functions the checker reads), wrapped in the
// joins; the captions and the one ask stay outside it. CrowCourt = with words, CrowCourtNoCaptions = the clean picture for the flaw scan.
import React from "react";
import { AbsoluteFill, Composition, registerRoot } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { Joined } from "../../kit/joins";
import { SHOTS, FRAMES } from "./shots";
import { WIDTH, HEIGHT } from "./layout";
import { SetViews, SET_VIEWS } from "./SetViews";
import { Scene } from "./Scene";
import { Captions, Ask } from "./Captions";
import { SackMouth } from "./Sack";
import { RigSheet } from "./rig/RigSheet";
import type { Version } from "./acting";

export type FilmProps = { captions?: boolean; /** "set" = the empty court for the set still; "boxes" = plain stand-ins for camera checks */ cast?: "flat" | "set" | "swap"; /** acting of shot 1a: 1 = bored, glance, scream; 2 = starts on the glance */ version?: Version };
export const CrowCourt: React.FC<FilmProps> = ({ captions = true, cast = "flat", version = 1 }) => (
  <AbsoluteFill style={{ backgroundColor: "#94D5FB" }}>
    <Joined shots={SHOTS}>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 80, near: 0.02, far: 2500 }}>
        <Scene cast={cast} version={version} />
      </ThreeCanvas>
    </Joined>
    <SackMouth />
    {captions && <><Captions /><Ask /></>}
  </AbsoluteFill>
);
const size = { durationInFrames: FRAMES, fps: 30, width: WIDTH, height: HEIGHT };
registerRoot(() => (<>
  <Composition id="CrowCourt" component={CrowCourt} {...size} defaultProps={{ captions: true, cast: "flat" as const }} />
  <Composition id="CrowCourtNoCaptions" component={CrowCourt} {...size} defaultProps={{ captions: false, cast: "flat" as const }} />
  {/* version 2 of the moving test (owner, 27 Dec, answer 3A): starts on the glance */}
  <Composition id="CrowCourtV2" component={CrowCourt} {...size} defaultProps={{ captions: true, cast: "flat" as const, version: 2 as const }} />
  {/* stills for checking the rig: poses side by side, the parts guide, the painted-part swap */}
  <Composition id="RigSheet" component={RigSheet} {...size} width={2160} height={1920} durationInFrames={3} />
  <Composition id="SwapTest" component={CrowCourt} {...size} defaultProps={{ captions: false, cast: "swap" as const }} />
  {/* stills of the empty set only (gate C4), never rendered as a clip */}
  <Composition id="SetViews" component={SetViews} {...size} durationInFrames={SET_VIEWS.length} />
</>));
