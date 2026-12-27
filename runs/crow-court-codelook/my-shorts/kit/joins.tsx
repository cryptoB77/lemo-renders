// JOINS (2026-12-27, measured on Rick's Clips): a new framing arrives on a 5-frame cross-fade; a "travel" gets motion blur.
// Wrap ONLY the 3D canvas (never the captions):  <Joined shots={SHOTS}><ThreeCanvas .../></Joined>
import React from "react";
import { AbsoluteFill, Freeze, useCurrentFrame } from "remotion";
type S = { a: number; b: number; join: string; fade?: number; move?: string };
export function blendAt(shots: S[], f: number): { other: number; w: number } | null {
  for (let i = 1; i < shots.length; i++) { const s = shots[i]; if (s.join !== "fade") continue;
    const n = s.fade ?? 5, a = s.a - Math.floor(n / 2);
    if (f >= a && f < a + n) { const t = (f - a + 1) / (n + 1); return f < s.a ? { other: s.a, w: t } : { other: s.a - 1, w: 1 - t }; } }
  return null;
}
export const Joined: React.FC<{ shots: S[]; children: React.ReactNode }> = ({ shots, children }) => {
  const F = useCurrentFrame(), j = blendAt(shots, F), s = shots.find((x) => F >= x.a && F < x.b);
  const blur = !j && s?.move === "travel" && F > s.a + 1 ? [F - 0.66, F - 0.33] : [];
  return (
    <AbsoluteFill>
      <AbsoluteFill>{children}</AbsoluteFill>
      {blur.map((g, k) => (<AbsoluteFill key={k} style={{ opacity: 1 / (k + 2) }}><Freeze frame={g}>{children}</Freeze></AbsoluteFill>))}
      {j && (<AbsoluteFill style={{ opacity: j.w }}><Freeze frame={j.other}>{children}</Freeze></AbsoluteFill>)}
    </AbsoluteFill>
  );
};
