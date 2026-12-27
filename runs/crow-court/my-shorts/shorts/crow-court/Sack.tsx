// Crow court · THE SACK MOUTH, 15b to 16a (owner, 27 Dec, 12:12): we look out of the sack at the bright face; from 1347 a hand draws it shut,
// black on 1362 to 1364 (3 frames), then the same black circle opens onto the park. Drawn over the canvas and its cross-fade, under the captions.
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
export const SACK = { from: 1319, shut: 1347, black: [1362, 1364] as [number, number], open: 1378 };
const k01 = (F: number, a: number, b: number) => Math.max(0, Math.min(1, (F - a) / (b - a)));
/** radius of the opening in pixels of the full picture */
export const mouthR = (F: number) => F < SACK.black[0] ? 760 - 40 * k01(F, SACK.from, SACK.shut) - 720 * k01(F, SACK.shut, SACK.black[0]) ** 1.5 : F <= SACK.black[1] ? 0 : 1500 * k01(F, SACK.black[1], SACK.open) ** 1.6;
export const SackMouth: React.FC = () => { const F = useCurrentFrame(); if (F < SACK.from || F >= SACK.open) return null;
  const r = mouthR(F), inside = F < SACK.black[0], cx = inside ? 540 : 850, cy = inside ? 800 : 1120, n = 22, P: string[] = [];
  for (let i = 0; i <= n * 12; i++) { const a = (i / (n * 12)) * Math.PI * 2, q = r * (1 + (inside ? 0.035 : 0) * Math.cos(a * n)); P.push(`${i ? "L" : "M"}${(cx + q * Math.cos(a)).toFixed(1)} ${(cy + q * Math.sin(a)).toFixed(1)}`); }
  const hole = P.join(" ") + "Z", folds = Array.from({ length: n }, (_, i) => { const a = ((i + 0.5) / n) * Math.PI * 2, x = Math.cos(a), y = Math.sin(a); return `M${cx + x * (r + 26)} ${cy + y * (r + 26)} L${cx + x * (r + 420)} ${cy + y * (r + 420)}`; }).join(" ");
  const pull = k01(F, SACK.shut - 8, SACK.shut), hy = cy - r - 30 - 420 * (1 - pull);
  return <AbsoluteFill><svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <path d={`M-10 -10H1090V1930H-10Z ${hole}`} fillRule="evenodd" fill={inside ? "#0d0a10" : "#000"} />
    {inside && r > 4 && <><path d={folds} stroke="#241b22" strokeWidth={16} strokeLinecap="round" fill="none" /><path d={hole} fill="none" stroke="#22130f" strokeWidth={46} /><path d={hole} fill="none" stroke="#a88a5a" strokeWidth={28} /><path d={hole} fill="none" stroke="#d8bd88" strokeWidth={8} />
      {pull > 0 && r > 60 && <g transform={`translate(${cx + 40} ${hy}) rotate(12)`}><path d="M-78 -640 L-110 -120 L110 -120 L78 -640 Z" fill="#4a3a4a" stroke="#22130f" strokeWidth={14} /><rect x={-118} y={-190} width={236} height={62} rx={8} fill="#E2AE3A" stroke="#22130f" strokeWidth={12} /><rect x={-112} y={-128} width={224} height={52} rx={8} fill="#FFF8E8" stroke="#22130f" strokeWidth={12} /><circle cx={0} cy={-20} r={74} fill="#5E3020" stroke="#22130f" strokeWidth={14} /><path d="M-40 6 V44 M0 14 V54 M40 6 V44" stroke="#22130f" strokeWidth={12} strokeLinecap="round" /></g>}</>}
  </svg></AbsoluteFill>; };
