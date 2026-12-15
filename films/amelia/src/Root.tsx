import React from "react";
import { Composition } from "remotion";
import { AmeliaWorld } from "./videos/amelia/World";
import TLA from "./videos/amelia/timeline.json";
// VIDEO-REGISTRY: Claude adds one <Composition> per video below (id = slug in PascalCase, duration from timeline.json).
export const Root: React.FC = () => <>
  <Composition id="Amelia" component={AmeliaWorld} width={1920} height={1080} fps={30} durationInFrames={Math.round(TLA.duration * 30)} />
</>;
