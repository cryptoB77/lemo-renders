// Calm camera: slow eased moves only (no snap-ins, no whips), cross-fades between scenes, labels fixed on screen.
import React from "react";
import { AbsoluteFill, Audio, Easing, Freeze, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Finish } from "../../styles/stickstory/core";
import { StackC, StackO } from "./Video";
import { cut, wt } from "./T";

type F = [number, number, number];
type K = [number, F]; // time, framing: the camera eases from key to key
const W: F = [960, 540, 1];
export const CAM_END = cut(12);
const SHOW6 = 25.6, SHOW8 = 38.65;
// one list per scene: [scene start on screen, keys]
const SCENES: [number, K[]][] = [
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
const ease = Easing.bezier(0.45, 0, 0.55, 1);
const at = (keys: K[], s: number): F => {
  let i = 0; while (i + 2 < keys.length && s >= keys[i + 1][0]) i++;
  const [t0, a] = keys[i], [t1, b] = keys[i + 1];
  const p = interpolate(s, [t0, t1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  const z = a[2] + (b[2] - a[2]) * p;
  const x = a[0] + (b[0] - a[0]) * p, y = a[1] + (b[1] - a[1]) * p;
  return [Math.min(1920 - 960 / z, Math.max(960 / z, x)), Math.min(1080 - 540 / z, Math.max(540 / z, y)), z];
};
const Layer: React.FC<{ c: F; frame: number; opacity: number }> = ({ c: [x, y, z], frame, opacity }) => (
  <AbsoluteFill style={{ opacity, background: "#000" }}>
    <Freeze frame={frame}>
      <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(${960 - x * z}px, ${540 - y * z}px) scale(${z})` }}><StackC /></AbsoluteFill>
      <StackO />
    </Freeze>
  </AbsoluteFill>
);
export const Calm: React.FC = () => {
  const f = useCurrentFrame(), s = f / 30, FADE = 8;
  let i = 0; while (i + 1 < SCENES.length && f >= Math.ceil(SCENES[i + 1][0] * 30)) i++;
  const start = Math.ceil(SCENES[i][0] * 30), k = f - start;
  // while the next scene is still empty, keep the last picture of this one
  const boundary = [cut(3), cut(5), cut(6), cut(7), cut(8), cut(9), cut(10), cut(11)];
  const end = i + 1 < SCENES.length ? boundary[i] : 1e9;
  const frame = Math.min(f, Math.ceil(end * 30) - 1);
  const fading = i > 0 && k < FADE;
  const prevFrame = Math.ceil(boundary[i - 1] * 30) - 1;
  return <AbsoluteFill style={{ background: "#000" }}>
    {fading && <Layer c={at(SCENES[i - 1][1], prevFrame / 30)} frame={prevFrame} opacity={1} />}
    <Layer c={at(SCENES[i][1], s)} frame={frame} opacity={fading ? (k + 1) / (FADE + 1) : 1} />
    <Finish />
    <Audio src={staticFile("ai-bubble-nov-2026/mix.wav")} />
  </AbsoluteFill>;
};
