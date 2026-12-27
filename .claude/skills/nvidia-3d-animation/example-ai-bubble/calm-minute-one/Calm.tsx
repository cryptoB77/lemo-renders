// Minute one of video 1 with the calm camera (the worked example for calm.tsx).
import React from "react";
import { Audio, staticFile } from "remotion";
import { CalmFilm, CalmScene, Key, Framing } from "../../styles/stickstory/calm";
import { SCENES as ALL } from "./Video";
import { cut, wt } from "./T";

const W: Framing = [960, 540, 1];
export const CAM_END = cut(12);
const SHOW6 = 25.6, SHOW8 = 38.65;
// one list per scene: [scene start on screen, keys]
const PLAN: [number, Key[]][] = [
  [0, [[0, W], [wt(1, "four"), [960, 525, 1.03]], [wt(1, "four") + 1.6, [962, 505, 1.09]], [cut(3), [962, 500, 1.12]]]],
  [cut(3), [[cut(3), W], [cut(5), [960, 540, 1.04]]]],
  [cut(5), [[cut(5), W], [cut(6), [960, 540, 1.03]]]],
  [SHOW6, [[SHOW6, W], [cut(7), [960, 540, 1.03]]]],
  [cut(7), [[cut(7), W], [cut(8), [960, 535, 1.07]]]],
  [SHOW8, [[SHOW8, W], [cut(9), [960, 540, 1.04]]]],
  [cut(9), [[cut(9), W], [cut(10), [960, 540, 1.02]]]],
  [cut(10), [[cut(10), [900, 540, 1.1]], [wt(10, "seven"), [1020, 540, 1.1]], [wt(10, "seven") + 1.2, W], [cut(11), [960, 540, 1.03]]]],
  [cut(11), [[cut(11), [900, 540, 1.1]], [wt(11, "two"), [900, 540, 1.12]], [wt(11, "two") + 1.2, W], [CAM_END, [960, 540, 1.04]]]],
];
const CUTS = [0, cut(3), cut(5), cut(6), cut(7), cut(8), cut(9), cut(10), cut(11)];
const scenes: CalmScene[] = PLAN.map(([show, keys], i) => { const sc = ALL.find((x) => Math.abs(x.a - CUTS[i]) < 1e-6)!; return { a: CUTS[i], show, keys, C: sc.C, O: sc.O }; });
export const Calm: React.FC = () => <CalmFilm scenes={scenes} end={CAM_END}><Audio src={staticFile("ai-bubble-nov-2026/mix.wav")} /></CalmFilm>;
