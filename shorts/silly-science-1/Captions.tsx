// silly-science-1 · C11 captions (K4): word by word, one white word with a black outline, centred at y = 1344, from words_en.json
// (the voice clock, head trim already applied). Rendered on a transparent canvas and laid over the picture with ffmpeg,
// so the 3D film is rendered once and the no-caption master stays as it is. The only on-screen text in the film (D2).
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import WORDS from "./words_en.json";
const FPS = 30;
const W = (WORDS as { w: string; a: number; b: number }[]).map((x, i, all) => ({
  t: x.w.replace(/[.,!?;:"“”]/g, "").toUpperCase(),
  f0: Math.round(x.a * FPS),
  // a word stays until the next one starts (short gaps), or 8 frames after it ends at a pause
  f1: i + 1 < all.length && all[i + 1].a - x.b < 0.35 ? Math.round(all[i + 1].a * FPS) : Math.round(x.b * FPS) + 8,
}));
export const wordAt = (F: number) => W.find((w) => F >= w.f0 && F < w.f1) ?? null;
export const Captions: React.FC = () => {
  const F = useCurrentFrame(), w = wordAt(F);
  if (!w) return null;
  const pop = Math.min(1, (F - w.f0) / 3), s = 0.9 + 0.1 * pop;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1344, transform: `translateY(-50%) scale(${s})`, textAlign: "center",
        fontFamily: "Arial Black, Arial, sans-serif", fontWeight: 900, fontSize: w.t.length > 9 ? 92 : 108, lineHeight: 1, color: "#ffffff",
        WebkitTextStroke: "14px #120b08", paintOrder: "stroke", letterSpacing: 1 }}>{w.t}</div>
    </AbsoluteFill>
  );
};
