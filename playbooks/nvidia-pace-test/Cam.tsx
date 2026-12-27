// Camera test: Rick's Clips techniques over the finished 2D scenes. All times in seconds, on spoken words.
import React from "react";
import { AbsoluteFill, Audio, Easing, Freeze, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Finish } from "../../styles/stickstory/core";
import { Stack } from "./Video";
import { cut, wt } from "./T";

type F = [number, number, number]; // centre x, centre y, zoom
// join: how this view is entered. fade = 5-frame cross-fade, fly = travel through (motion blur), snap = fast snap-in
type V = { t: number; j: "fade" | "fly" | "snap"; a: F; b?: F; why: string };
const W: F = [960, 540, 1];
const L = (i: number, w: string, n = 1) => wt(i, w, n) - 2 / 30;

const SHOW6 = 25.6, SHOW8 = 38.65;
const HOLDS: [number, number][] = [[cut(6), SHOW6], [cut(8), SHOW8]];
/** frame of the scene stack to show: frozen on the old scene while the new one is still empty */
const content = (f: number) => { const h = HOLDS.find(([a, b]) => f >= Math.ceil(a * 30) && f < Math.ceil(b * 30)); return h ? Math.ceil(h[0] * 30) - 1 : f; };

const RICK: V[] = [
  { t: 0, j: "fade", a: W, b: [960, 500, 1.09], why: "creep in while the date is read" },
  { t: L(1, "four"), j: "snap", a: [920, 420, 1.68], b: [925, 420, 1.72], why: "4 p.m." },
  { t: L(2, "In"), j: "fly", a: [960, 535, 1.02], b: [960, 530, 1.05], why: "back to the board" },
  { t: L(2, "lost"), j: "snap", a: [962, 500, 1.48], b: [962, 500, 1.58], why: "the number starts to fall" },
  { t: L(2, "dollars"), j: "fly", a: [960, 545, 1.01], b: [970, 550, 1.03], why: "more than 2 trillion" },
  { t: cut(3), j: "fade", a: W, b: [965, 560, 1.04], why: "boardroom" },
  { t: L(3, "chip"), j: "fly", a: [1060, 540, 1.9], b: [1060, 540, 2.02], why: "the CEO" },
  { t: L(3, "CEO"), j: "fade", a: [1100, 480, 1.35], b: [1090, 500, 1.45], why: "empty chair" },
  { t: L(4, "back"), j: "snap", a: [1060, 540, 2.0], why: "he is back (hold)" },
  { t: L(4, "added"), j: "fly", a: [1150, 450, 1.25], b: [1190, 430, 1.32], why: "plus one trillion" },
  { t: L(4, "one"), j: "snap", a: [1200, 470, 1.42], b: [1205, 465, 1.48], why: "in one day" },
  { t: cut(5), j: "fade", a: W, b: [960, 540, 1.07], why: "the bubble" },
  { t: L(5, "popping"), j: "snap", a: [960, 590, 2.1], b: [960, 590, 2.25], why: "cracks" },
  { t: L(5, "Or"), j: "fly", a: W, b: [960, 545, 1.06], why: "or a panic" },
  { t: SHOW6, j: "fade", a: W, b: [960, 540, 1.08], why: "three cards" },
  { t: L(6, "three"), j: "fly", a: [890, 525, 1.11], b: [895, 525, 1.12], why: "crack one" },
  { t: L(6, "A.I"), j: "fly", a: [960, 505, 1.12], why: "crack two (hold)" },
  { t: L(6, "third"), j: "fly", a: [1025, 525, 1.11], b: [1030, 525, 1.12], why: "the third" },
  { t: L(6, "boardroom"), j: "fly", a: W, b: [960, 540, 1.05], why: "all three" },
  { t: cut(7), j: "fade", a: W, b: [960, 480, 1.22], why: "headlines" },
  { t: L(7, "answer"), j: "snap", a: [950, 430, 1.36], b: [955, 440, 1.4], why: "the answer" },
  { t: L(7, "most"), j: "fly", a: [1000, 540, 1.2], b: [1010, 550, 1.27], why: "not so fast" },
  { t: SHOW8, j: "fade", a: W, b: [960, 590, 1.15], why: "crack one title" },
  { t: cut(9), j: "fade", a: [500, 590, 1.7], b: [450, 590, 2.05], why: "fly down the data hall" },
  { t: L(9, "companies"), j: "fade", a: W, b: [960, 545, 1.05], why: "building" },
  { t: L(9, "speed"), j: "fly", a: [1470, 730, 1.9], b: [1540, 750, 2.1], why: "build speed gauge" },
  { t: cut(10), j: "fade", a: [640, 540, 1.45], why: "Amazon" },
  { t: L(10, "Alphabet"), j: "fly", a: [890, 520, 1.3], why: "Alphabet" },
  { t: L(10, "Meta"), j: "fly", a: [960, 530, 1.04], b: [960, 525, 1.07], why: "Microsoft, Meta" },
  { t: L(10, "seven"), j: "fly", a: [960, 420, 1.19], b: [960, 415, 1.24], why: "730 billion" },
  { t: L(10, "this"), j: "fly", a: W, b: [960, 520, 1.07], why: "this year" },
  { t: cut(11), j: "fade", a: [760, 540, 1.5], b: [740, 540, 1.58], why: "one day" },
  { t: L(11, "two"), j: "snap", a: W, b: [970, 535, 1.04], why: "2 billion" },
  { t: L(11, "every"), j: "snap", a: [1040, 500, 1.15], b: [1045, 495, 1.2], why: "every single day" },
];
// eased: Rick's pace up to the headlines (about 33 s), then fewer views, no snap-ins
const T0 = cut(7);
const EASED: V[] = [
  ...RICK.filter((v) => v.t < T0 - 0.01),
  { t: cut(7), j: "fade", a: W, b: [990, 500, 1.22], why: "headlines, one slow push" },
  { t: SHOW8, j: "fade", a: W, b: [960, 620, 1.18], why: "crack one title" },
  { t: cut(9), j: "fade", a: W, b: [960, 545, 1.07], why: "slow move down the data hall" },
  { t: L(9, "speed"), j: "fly", a: [1470, 730, 1.8], b: [1520, 745, 1.95], why: "gauge" },
  { t: cut(10), j: "fade", a: W, b: [960, 520, 1.1], why: "stacks" },
  { t: L(10, "seven"), j: "fly", a: [960, 420, 1.18], b: [960, 415, 1.24], why: "730 billion" },
  { t: cut(11), j: "fade", a: W, b: [900, 530, 1.1], why: "calendar" },
  { t: L(11, "every"), j: "fade", a: W, b: [960, 560, 1.08], why: "every day" },
];
export const CAM_END = cut(12);
export const PLANS = { RICK, EASED };

const clampC = ([x, y, z]: F): F => [Math.min(1920 - 960 / z, Math.max(960 / z, x)), Math.min(1080 - 540 / z, Math.max(540 / z, y)), z];
const lerp = (a: F, b: F, p: number): F => [a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p, a[2] + (b[2] - a[2]) * p];
const drift = (p: V[], i: number, s: number): F => {
  const v = p[i], end = p[i + 1]?.t ?? CAM_END;
  return lerp(v.a, v.b ?? v.a, Math.min(1.06, Math.max(0, (s - v.t) / (end - v.t))));
};
const FLY = 14 / 30, SNAP = 6 / 30, FADE = 5;
const ease = Easing.bezier(0.55, 0, 0.2, 1), out = Easing.bezier(0.1, 0.8, 0.2, 1);
const sameScene = (a: number, b: number) => [3, 5, 6, 7, 8, 9, 10, 11].every((l) => !(cut(l) > a + 0.01 && cut(l) <= b + 0.01));
/** camera of view i at time s, including the travel into it */
const cam = (p: V[], i: number, s: number): F => {
  const v = p[i], base = drift(p, i, s);
  if (i === 0 || v.j === "fade" || !sameScene(p[i - 1].t, v.t)) return clampC(base);
  const d = v.j === "fly" ? FLY : SNAP;
  if (s >= v.t + d) return clampC(base);
  const q = Math.max(0, (s - v.t) / d);
  return clampC(lerp(drift(p, i - 1, v.t), base, v.j === "fly" ? ease(q) : out(q)));
};
const Framed: React.FC<{ c: F; opacity?: number; freeze?: number }> = ({ c: [x, y, z], opacity = 1, freeze }) => {
  const el = <AbsoluteFill style={{ transformOrigin: "0 0", transform: `translate(${960 - x * z}px, ${540 - y * z}px) scale(${z})`, opacity }}><Stack /></AbsoluteFill>;
  return freeze === undefined ? el : <Freeze frame={freeze}>{el}</Freeze>;
};
const Shown: React.FC<{ c: F; opacity?: number; freeze?: number }> = ({ c, opacity, freeze }) => {
  const f = useCurrentFrame(), g = freeze ?? content(f);
  return <Framed c={c} opacity={opacity} freeze={g === f ? undefined : g} />;
};
export const CamCut: React.FC<{ plan: "RICK" | "EASED" }> = ({ plan }) => {
  const f = useCurrentFrame(), s = f / 30, p = PLANS[plan];
  let i = 0; while (i + 1 < p.length && s >= p[i + 1].t - 1e-6) i++;
  const v = p[i], start = Math.ceil(v.t * 30 - 1e-6), k = f - start;
  const newScene = i > 0 && !sameScene(p[i - 1].t, v.t);
  const fading = i > 0 && (v.j === "fade" || newScene) && k < FADE;
  const c = cam(p, i, s), prev = i > 0 ? cam(p, i, s - 1 / 30) : c;
  const speed = Math.hypot((c[0] - prev[0]) * c[2], (c[1] - prev[1]) * c[2], (c[2] - prev[2]) * 960);
  const moving = !fading && speed > 14; // px per frame: blur only fast travel
  const samples = Math.min(26, Math.max(6, Math.ceil(speed / 3.5))); // enough copies that the smear does not look doubled
  return <AbsoluteFill style={{ background: "#000" }}>
    {fading && <Framed c={clampC(drift(p, i - 1, s))} freeze={newScene ? content(start - 1) : undefined} />}
    <Shown c={c} opacity={fading ? (k + 1) / (FADE + 1) : 1} />
    {moving && Array.from({ length: samples - 1 }, (_, n) => <Shown key={n} c={cam(p, i, s - ((n + 1) * 0.8) / samples / 30)} opacity={1 / (n + 2)} />)}
    <Finish />
    <Audio src={staticFile("ai-bubble-nov-2026/mix.wav")} />
  </AbsoluteFill>;
};
