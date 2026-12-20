// silly-science-1 · the compositions Remotion can see. C4: the set only.
import React from "react";
import { Composition } from "remotion";
import { Desert } from "./Desert";
import { FRAMES, FPS, WIDTH, HEIGHT } from "./layout";

export const Root: React.FC = () => (
  <>
    <Composition id="DesertSet" component={Desert} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: false }} />
  </>
);
