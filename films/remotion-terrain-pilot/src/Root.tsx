import React from 'react';
import {Composition} from 'remotion';
import {TerrainFlyover, TerrainProps} from './TerrainFlyover';

// 1080x1920 Short, 30 fps, 10 s. TILE_BASE is overridden by --props for the offline test.
const defaults: TerrainProps = {
  tileUrl: 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',
  title: 'GRAND CANYON',
  subtitle: 'HOW DEEP IS IT, REALLY?',
};

export const Root: React.FC = () => (
  <Composition
    id="TerrainFlyover"
    component={TerrainFlyover}
    durationInFrames={300}
    fps={30}
    width={1080}
    height={1920}
    defaultProps={defaults}
  />
);
