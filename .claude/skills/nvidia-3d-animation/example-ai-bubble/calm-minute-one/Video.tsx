// "AI Bubble Explained: The Month AI Lost $2 Trillion" (ai-bubble-nov-2026). Voice is the clock (timing.json).
import React from "react";
import { AbsoluteFill, Audio, interpolate, staticFile } from "remotion";
import { clamp, Finish, Shot, Tr, useSec } from "../../styles/stickstory/core";
import * as A1 from "./Act1";
import * as A2 from "./Act2";
import * as A3 from "./Act3";
import * as A4 from "./Act4";
import { cut, DUR } from "./T";
export { DUR };
type Sc = { id: string; a: number; b: number; C: React.FC; O?: React.FC; inTr?: Tr; outTr?: Tr; dir?: 1 | -1 };
// scene table: [first line, component, overlay, transition in]
const TABLE: [number, React.FC, React.FC | undefined, Tr][] = [
  [1, A1.S1, A1.S1o, "cut"], [3, A1.S2, A1.S2o, "whip"], [5, A1.S3, undefined, "zoom"], [6, A1.S4, undefined, "whip"], [7, A1.S5, undefined, "cut"],
  [8, A1.S6, undefined, "zoom"], [9, A1.S7, A1.S7o, "zoom"], [10, A1.S8, A1.S8o, "whip"], [11, A1.S9, undefined, "whip"], [12, A1.S10, undefined, "whip"],
  [13, A1.S11, undefined, "zoom"], [15, A1.S12, undefined, "whip"], [16, A1.S13, undefined, "whip"], [17, A1.S14, undefined, "whip"], [18, A1.S15, A1.S15o, "whip"],
  [19, A1.S16, undefined, "whip"], [20, A1.S17, A1.S17o, "zoom"], [23, A1.S18, undefined, "whip"], [24, A1.S19, undefined, "whip"],
  // Act 2
  [25, A2.V1, undefined, "zoom"], [26, A2.V2, A2.V2o, "whip"], [27, A2.V3, undefined, "whip"], [28, A2.V4, undefined, "whip"], [29, A2.V5, undefined, "zoom"],
  [30, A2.V6, A2.V6o, "whip"], [31, A2.V7, undefined, "whip"], [32, A2.V8, A2.V8o, "zoom"], [33, A2.V9, A2.V9o, "whip"], [35, A2.V10, undefined, "whip"],
  [36, A2.V11, undefined, "whip"], [38, A2.V12, undefined, "whip"], [39, A2.V13, A2.V13o, "cut"], [40, A2.V14, undefined, "zoom"],
  // Act 3
  [41, A3.W1, undefined, "cut"], [42, A3.W2, A3.W2o, "whip"], [43, A3.W3, undefined, "whip"], [44, A3.W4, undefined, "cut"], [45, A3.W5, A3.W5o, "whip"],
  [46, A3.W6, undefined, "whip"], [47, A3.W7, undefined, "whip"], [49, A3.W8, undefined, "whip"], [50, A3.W9, undefined, "whip"], [51, A3.W10, undefined, "whip"],
  [53, A3.W11, undefined, "cut"], [54, A3.W12, undefined, "whip"], [56, A3.W13, undefined, "zoom"], [59, A3.W14, undefined, "zoom"], [60, A3.W15, A3.W15o, "whip"],
  [62, A3.W16, undefined, "whip"], [63, A3.W17, A3.W17o, "whip"], [66, A3.W18, undefined, "whip"],
  // Act 4
  [67, A4.X1, undefined, "zoom"], [69, A4.X2, undefined, "whip"], [70, A4.X3, undefined, "whip"], [71, A4.X4, A4.X4o, "whip"], [72, A4.X5, undefined, "whip"],
  [75, A4.X6, undefined, "zoom"], [76, A4.X7, A4.X7o, "whip"], [77, A4.X8, A4.X8o, "whip"], [78, A4.X9, A4.X9o, "whip"], [79, A4.X10, undefined, "whip"], [80, A4.X11, undefined, "zoom"],
];
export const SCENES: Sc[] = TABLE.map(([l, C, O, inTr], i) => ({ id: `s${i}`, a: cut(l), b: i + 1 < TABLE.length ? cut(TABLE[i + 1][0]) : DUR, C, O, inTr, dir: (i % 2 ? -1 : 1) as 1 | -1 }));
SCENES.forEach((sc, i) => { sc.outTr = SCENES[i + 1]?.inTr ?? "cut"; });
export const AiBubble: React.FC = () => {
  const { s } = useSec(); const end = interpolate(s, [DUR - 0.5, DUR], [0, 1], clamp);
  return <AbsoluteFill style={{ background: "#000" }}>
    {SCENES.map((sc) => <Shot key={sc.id} id={sc.id} a={sc.a} b={sc.b} inTr={sc.inTr} outTr={sc.outTr} dir={sc.dir}><sc.C />{sc.O && <sc.O />}</Shot>)}
    <Finish />
    <AbsoluteFill style={{ background: "#000", opacity: end }} />
    <Audio src={staticFile("ai-bubble-nov-2026/mix.wav")} />
  </AbsoluteFill>;
};

/** scene stack without transitions or sound: the camera test adds its own joins */
export const Stack: React.FC = () => <AbsoluteFill style={{ background: "#000" }}>
  {SCENES.map((sc) => <Shot key={sc.id} id={sc.id} a={sc.a} b={sc.b}><sc.C />{sc.O && <sc.O />}</Shot>)}
</AbsoluteFill>;
/** scenes only (the camera moves these) and overlays only (labels stay fixed on screen) */
export const StackC: React.FC = () => <AbsoluteFill style={{ background: "#000" }}>
  {SCENES.map((sc) => <Shot key={sc.id} id={sc.id} a={sc.a} b={sc.b}><sc.C /></Shot>)}
</AbsoluteFill>;
export const StackO: React.FC = () => <AbsoluteFill>
  {SCENES.map((sc) => sc.O ? <Shot key={sc.id} id={sc.id} a={sc.a} b={sc.b}><sc.O /></Shot> : null)}
</AbsoluteFill>;
