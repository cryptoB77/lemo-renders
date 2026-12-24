// silly-science-1 · the compositions Remotion can see. C4: the set only; C6: the cast and the line-up.
import React from "react";
import { Composition } from "remotion";
import { Desert } from "./Desert";
import { MechanismInsert } from "./Insert";
import { Captions } from "./Captions";
import { FRAMES, FPS, WIDTH, HEIGHT } from "./layout";
/** fix round 2026-12-24 F4: the film 1.12x faster (owner; overrides O1 for this round): 2030 story frames -> 1813 video frames (60.4 s) */
export const SPEED = 1.12, FRAMES112 = Math.ceil(FRAMES / SPEED);

export const Root: React.FC = () => (
  <>
    <Composition id="DesertSet" component={Desert} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: false }} />
    {/* C6: the cast on their marks in the set (C7 animates them) and the line-up for the character stills */}
    <Composition id="DesertCast" component={Desert} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: false, cast: true }} />
    <Composition id="CastLineup" component={Desert} durationInFrames={FRAMES} fps={FPS} width={1920} height={1080} defaultProps={{ captions: false, cast: true, lineup: true }} />
    {/* C7: the animated film world seen through the C7 PREVIEW camera (stills for review only; the real camera is C8's) */}
    <Composition id="DesertActing" component={Desert} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: false, cast: true, c7: true, preview: true }} />
    <Composition id="DesertFilm" component={Desert} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: false, cast: true, c7: true, film: true }} />
    <Composition id="CastMarks" component={Desert} durationInFrames={FRAMES} fps={FPS} width={1920} height={1080} defaultProps={{ captions: false, cast: true, marks: true }} />
    {/* C10: style pick row 2, the mechanism cutaway, standalone (O4, O5) */}
    {/* C10 review option: only the wet half (insert f58-104, 47 f) */}
    <Composition id="MechanismInsertWet" component={MechanismInsert} durationInFrames={47} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ offset: 58 }} />
    <Composition id="MechanismInsert" component={MechanismInsert} durationInFrames={120} fps={FPS} width={WIDTH} height={HEIGHT} />
    {/* C11: the word-by-word captions alone, transparent, laid over the film with ffmpeg (K4) */}
    <Composition id="Captions" component={Captions} durationInFrames={FRAMES} fps={FPS} width={WIDTH} height={HEIGHT} />
    {/* fix round 2026-12-24: the 1.12x film and its captions (F4, F5) */}
    <Composition id="DesertFilm112" component={Desert} durationInFrames={FRAMES112} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ captions: false, cast: true, c7: true, film: true, speed: SPEED }} />
    <Composition id="Captions112" component={Captions} durationInFrames={FRAMES112} fps={FPS} width={WIDTH} height={HEIGHT} defaultProps={{ speed: SPEED }} />
  </>
);
