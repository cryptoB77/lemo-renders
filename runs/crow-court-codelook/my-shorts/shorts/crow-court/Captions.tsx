// Crow court · WORDS ON SCREEN: one word at a time (Montserrat ExtraBold, white, black outline, centred on y = 1344 = 70 %), a hard change on the
// word, held until the next word starts when the pause is short. Plus the one ask, once, small, in the upper part (frames 1685-1745).
import React, { useState } from "react";
import { AbsoluteFill, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import { words } from "./shots";

import { CAPTION_Y, ASK } from "./wording";
/** a word stays up until the next one starts, but never longer than 12 frames into a pause */
export const wordAt = (F: number) => { for (let i = words.length - 1; i >= 0; i--) if (F >= words[i].f0) { const n = words[i + 1]?.f0 ?? 1e9; return F < Math.min(n, words[i].f1 + 12) || (words[i + 1]?.f0 === words[i].f0) ? words[i] : null; } return null; };
const useFont = () => { const [ok, set] = useState(false); useState(() => { const h = delayRender("caption font"); const f = new FontFace("CapFont", `url(${staticFile("fonts/montserrat-latin-800-normal.woff2")})`, { weight: "800" });
  f.load().then((x) => { (document.fonts as unknown as { add: (f: FontFace) => void }).add(x); set(true); continueRender(h); }).catch((e) => { console.error(e); continueRender(h); }); }); return ok; };
const text: React.CSSProperties = { position: "absolute", left: 0, width: 1080, textAlign: "center", fontFamily: "CapFont", fontWeight: 800, color: "#fff", paintOrder: "stroke", lineHeight: 1, whiteSpace: "nowrap" };
export const Captions: React.FC = () => { const F = useCurrentFrame(), w = wordAt(F); useFont(); if (!w) return null;
  const t = w.t.replace(/[.,:?]$/, ""), px = Math.min(112, 960 / Math.max(6, t.length) * 1.5);
  return <AbsoluteFill><div style={{ ...text, top: CAPTION_Y - px / 2, fontSize: px, WebkitTextStroke: "16px #120c0a" }}>{t}</div></AbsoluteFill>; };
export const Ask: React.FC = () => { const F = useCurrentFrame(); if (F < ASK.from || F >= ASK.to) return null;
  return <AbsoluteFill><div style={{ ...text, top: ASK.y, fontSize: 46, WebkitTextStroke: "9px #120c0a" }}>{ASK.text}</div></AbsoluteFill>; };
