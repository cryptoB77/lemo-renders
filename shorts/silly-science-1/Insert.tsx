// silly-science-1 · C10 style pick row 2 (O4, O5): the mechanism cutaway, built as a STANDALONE clip first.
// Flat animated SVG (the animated-svg look, drawn here in React SVG so it renders in the same Remotion pipeline), textless (D2),
// desert palette with the film's ink outline. 120 frames = 4 s (O4: 4 s maximum).
//   f0-12    a cross-section under the sledge (blue deck + wooden runner, as in the film); hard cut in and out (C10 review)
//   f12-52   DRY: loose grains roll; the runner shoves them into a growing heap (the wave) and judders
//   f52-64   water drops fall into the sand
//   f64-104  WET: water bridges form between grains, the grains lock into a firm flat bed, the runner glides
//   f104-120 hold, iris out
import React from "react";
import { AbsoluteFill, useCurrentFrame, interpolate, Easing } from "remotion";

const W = 1080, H = 1920, INK = "#3a2418";
const SAND = "#ecd09a", SAND_D = "#c9a467", WATER = "#3d9ad8", WOOD = "#9a6334", DECK = "#2f6fb8";
const clamp = (x: number) => Math.min(1, Math.max(0, x));
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
const rnd = (i: number) => { const v = Math.sin(i * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };

const R = 62, TOP = 980;                       // grain radius, top of the sand bed (y)
const GRAINS = (() => { const g: { x: number; y: number; i: number }[] = []; let i = 0;
  for (let row = 0; row < 9; row++) for (let col = -1; col < 11; col++) {
    g.push({ x: col * R * 1.98 + (row % 2) * R + (rnd(i) - 0.5) * 22, y: TOP + row * R * 1.72 + (rnd(i + 99) - 0.5) * 16, i }); i++; }
  return g; })();

export const MechanismInsert: React.FC<{ offset?: number; at?: number }> = ({ offset = 0, at }) => {
  const cf = useCurrentFrame(), F = (at ?? cf) + offset;   // at: the insert frame given by the film (fix round F4: the 1.12x film samples it at fractional frames)   // offset 58: the wet half only (C10 review option)
  const dry = 1 - ease(F, 58, 76), wet = ease(F, 64, 92);
  // runner: dry 12-52 shoves right-to-left slowly with a judder; wet 64-104 glides fast
  const judder = F < 56 ? 7 * Math.sin(F * 1.9) * clamp((F - 12) / 8) : 0;
  const runX = F < 56 ? interpolate(F, [12, 56], [700, 560], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) + judder
    : interpolate(F, [56, 66, 104], [560, 560, 40], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.quad) });
  const runY = TOP - 110 + (F < 56 ? 26 * clamp((F - 12) / 30) : 26 * (1 - wet));   // dry: it sinks a little; wet: it rides on top
  const heap = clamp((F - 14) / 38) * dry;      // the wave in front of the runner (dry only)
  const iris = 1;   // C10 review: no iris (hard cuts in and out)

  const grains = GRAINS.map((g) => {
    const front = runX - g.x;                     // > 0: in front of the runner (it moves -x)
    let dx = 0, dy = 0;
    if (g.y < TOP + R * 4) {                      // the top rows can move
      const nearFront = Math.exp(-((front - 110) ** 2) / (2 * 150 ** 2));
      dy -= heap * 330 * nearFront * (1 - (g.y - TOP) / (R * 4.2));     // piled up in front
      dx -= heap * 70 * nearFront;
      if (front < 0 && front > -760) dy += 18 * heap;                    // pressed down under the runner
      dx += dry * 10 * Math.sin(F * 0.7 + g.i) * clamp((F - 12) / 10);    // loose grains roll
    }
    const lock = wet * 0.85;                      // wet: back to a neat packed bed
    return { x: g.x + dx * (1 - lock), y: g.y + dy * (1 - lock), i: g.i };
  });

  const bridges: React.ReactNode[] = [];
  if (wet > 0.01) for (let a = 0; a < grains.length; a++) for (let b = a + 1; b < grains.length; b++) {
    const p = grains[a], q = grains[b], d = Math.hypot(p.x - q.x, p.y - q.y);
    if (d > R * 2.25 || p.y > TOP + R * 7) continue;
    const t = clamp(wet * 1.6 - rnd(a * 31 + b) * 0.6); if (t <= 0) continue;
    const mx = (p.x + q.x) / 2, my = (p.y + q.y) / 2, ux = (q.x - p.x) / d, uy = (q.y - p.y) / d, nx = -uy, ny = ux, w = R * 0.62 * t, pinch = w * 0.42;
    const A = [p.x + ux * R * 0.7, p.y + uy * R * 0.7], B = [q.x - ux * R * 0.7, q.y - uy * R * 0.7];
    bridges.push(<path key={`${a}-${b}`} d={`M ${A[0] + nx * w} ${A[1] + ny * w} Q ${mx + nx * pinch} ${my + ny * pinch} ${B[0] + nx * w} ${B[1] + ny * w}
      L ${B[0] - nx * w} ${B[1] - ny * w} Q ${mx - nx * pinch} ${my - ny * pinch} ${A[0] - nx * w} ${A[1] - ny * w} Z`} fill={WATER} opacity={0.9} />);
  }
  const drops = [0, 1, 2, 3, 4].map((k) => { const t0 = 52 + k * 2.2, y = interpolate(F, [t0, t0 + 10], [380, TOP - 30], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.quad) });
    const on = F >= t0 && F < t0 + 11, x = 90 + k * 95;   // C10 review: the drops fall in front of the runner, not on the deck
    return on ? <path key={k} transform={`translate(${x}, ${y}) scale(2.4)`} d="M 0 -46 C 20 -14 34 0 0 6 C -34 0 -20 -14 0 -46 Z" fill={WATER} stroke={INK} strokeWidth={3} /> : null; });
  const speed = F > 70 && F < 104 ? [0, 1, 2].map((k) => <line key={k} x1={runX + 790} y1={runY - 60 + k * 50} x2={runX + 1000 + k * 40} y2={runY - 60 + k * 50} stroke={INK} strokeWidth={7} strokeLinecap="round" opacity={0.55} />) : null;

  return (
    <AbsoluteFill style={{ background: "#1c1410" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#7fb6e0" /><stop offset="1" stopColor="#f4dcae" /></linearGradient>
          <clipPath id="iris"><circle cx={W / 2} cy={H * 0.52} r={1150 * iris} /></clipPath>
        </defs>
        <g clipPath="url(#iris)">
          <rect width={W} height={H} fill="url(#sky)" />
          <rect y={TOP - 20} width={W} height={H - TOP + 20} fill={SAND_D} />
          {grains.map((g) => <circle key={g.i} cx={g.x} cy={g.y} r={R} fill={wet > 0.5 ? "#d8b47a" : SAND} stroke={INK} strokeWidth={7} />)}
          {bridges}
          {drops}
          {/* the sledge: blue deck on a wooden runner (as in the film) */}
          <g transform={`translate(${runX}, ${runY}) scale(1.65)`}>
            <rect x={0} y={-120} width={460} height={70} rx={12} fill={DECK} stroke={INK} strokeWidth={7} />
            <path d="M -40 40 Q -40 -10 20 -10 L 470 -10 L 470 40 Z" fill={WOOD} stroke={INK} strokeWidth={7} />
            <rect x={60} y={-50} width={40} height={40} fill={WOOD} stroke={INK} strokeWidth={6} />
            <rect x={360} y={-50} width={40} height={40} fill={WOOD} stroke={INK} strokeWidth={6} />
          </g>
          {speed}
        </g>
      </svg>
    </AbsoluteFill>
  );
};
