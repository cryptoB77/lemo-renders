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

export type FilmProps = { captions?: boolean; /** "set" = the empty court for the set still; "boxes" = plain stand-ins for camera checks */ cast?: "flat" | "set" };
export const CrowCourt: React.FC<FilmProps> = ({ captions = true, cast = "flat" }) => (
  <AbsoluteFill style={{ backgroundColor: "#94D5FB" }}>
    <Joined shots={SHOTS}>
      <ThreeCanvas width={WIDTH} height={HEIGHT} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 80, near: 0.02, far: 2500 }}>
        <Scene cast={cast} />
      </ThreeCanvas>
    </Joined>
    {captions && <><Captions /><Ask /></>}
  </AbsoluteFill>
);
const size = { durationInFrames: FRAMES, fps: 30, width: WIDTH, height: HEIGHT };
registerRoot(() => (<>
  <Composition id="CrowCourt" component={CrowCourt} {...size} defaultProps={{ captions: true, cast: "flat" as const }} />
  <Composition id="CrowCourtNoCaptions" component={CrowCourt} {...size} defaultProps={{ captions: false, cast: "flat" as const }} />
  {/* stills of the empty set only (gate C4), never rendered as a clip */}
  <Composition id="SetViews" component={SetViews} {...size} durationInFrames={SET_VIEWS.length} />
</>));
