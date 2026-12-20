// Vertical (1080x1920) kit for the three trailer Shorts of "AI Bubble Explained" (ai-bubble-nov-2026).
// Re-lays out video 1's parts for 9:16. Safe zone (owner rule): text + key subjects y 154..1536, nothing below 1575,
// right edge <= 940 below mid-screen (y > 960). Smallest text 52px (~2.7% of height).
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile } from "remotion";
import { clamp, prog, S, useSec } from "../../styles/stickstory/core";
import PLAN from "./plan.json";
import { Bubble } from "../ai-bubble-nov-2026/Kit";
import { Character, Expr, Look2, usePose2, useExpr2 } from "../../styles/stickstory/rig2";

export const W = 1080, H = 1920, FPS = 30;
export const P = { ink: "#17110d", green: "#76ff3a", red: "#ff3b30", cyan: "#47d7ff", gold: "#ffc23d", violet: "#9b6bff" };
export type PlanK = "a" | "b" | "c";
export const plan = (k: PlanK) => (PLAN as any)[k] as { dur: number; cuts: number[]; events: Record<string, number>; offset: number; cue: string };
export const img = (n: string) => staticFile(`ai-bubble-nov-2026/${n}`);
export const ease = Easing.bezier(0.65, 0, 0.35, 1);
export const lerp = (s: number, ts: number[], vs: number[]) => interpolate(s, ts, vs, { ...clamp, easing: ease });
export const useSp = (t: number, cfg = { damping: 12, stiffness: 170 }) => { const { f, fps, fr } = useSec(); return f < fr(t) ? 0 : spring({ frame: f - fr(t), fps, config: cfg }); };

/** scene window [a,b) with optional camera push-in (per second, from a). Children see absolute seconds. */
export const Scene: React.FC<{ a: number; b: number; push?: number; ox?: number; oy?: number; children: React.ReactNode }> = ({ a, b, push = 0.012, ox = 540, oy = 960, children }) => {
  const { s } = useSec(); if (s < a || s >= b) return null; const z = 1 + push * (s - a);
  return <AbsoluteFill style={{ overflow: "hidden", background: "#05070b" }}><AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: `${ox}px ${oy}px` }}>{children}</AbsoluteFill></AbsoluteFill>;
};

/** full-bleed painted plate (2688x1512 / 2752x1536) covering the 9:16 frame; fx = horizontal focus 0..1 */
export const VBg: React.FC<{ n: string; fx?: number; zoom?: number; blur?: number; bright?: number; sat?: number; grade?: string; dy?: number; ar?: number }> = ({ n, fx = 0.5, zoom = 1, blur = 0, bright = 1, sat = 1, grade, dy = 0, ar = 16 / 9 }) => {
  const h = H * zoom, w = h * ar; const left = -(w - W) * fx;
  return <AbsoluteFill>
    <Img src={img(n)} style={{ position: "absolute", left, top: (H - h) / 2 + dy, width: w, height: h, filter: `blur(${blur}px) brightness(${bright}) saturate(${sat})` }} />
    {grade && <AbsoluteFill style={{ background: grade }} />}
  </AbsoluteFill>;
};
export const Dark: React.FC<{ tint?: string; grid?: boolean }> = ({ tint = "#0b1220", grid = true }) => <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 42%, ${tint} 0%, #030407 78%)` }}>
  {grid && <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(0deg, rgba(255,255,255,0.03) 0 1px, transparent 1px 72px), repeating-linear-gradient(90deg, rgba(255,255,255,0.03) 0 1px, transparent 1px 72px)" }} />}
</AbsoluteFill>;
export const Vignette: React.FC<{ o?: number }> = ({ o = 0.55 }) => <AbsoluteFill style={{ pointerEvents: "none", background: `radial-gradient(ellipse 80% 60% at 50% 48%, rgba(0,0,0,0) 50%, rgba(0,0,0,${o}) 100%)` }} />;

/** hook bar: ONE text layer (dark bar) = small plain subject line + hook (<= 6 words). Shown from frame 0 to `out`. */
export const HookBar: React.FC<{ subject: string; hook: React.ReactNode; out: number; color?: string; y?: number; size?: number }> = ({ subject, hook, out, color = P.green, y = 186, size = 92 }) => {
  const { s } = useSec(); if (s >= out) return null; const o = interpolate(s, [out - 0.12, out], [1, 0], clamp);
  return <div style={{ position: "absolute", left: 50, top: y, width: 980, opacity: o, background: "rgba(6,8,12,0.9)", borderRadius: 26, borderLeft: `14px solid ${color}`, padding: "22px 34px 28px", boxShadow: "0 20px 50px rgba(0,0,0,0.6)" }}>
    <div style={{ fontFamily: S.bold, fontWeight: 800, fontSize: 52, color: "#d9dee6", letterSpacing: 3, lineHeight: 1.1 }}>{subject}</div>
    <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: size, color: "#fff", lineHeight: 1.04, marginTop: 6, letterSpacing: -1 }}>{hook}</div>
  </div>;
};

/** big slam text with stroke (spring in) */
export const VSlam: React.FC<{ t: number; x?: number; y: number; text: React.ReactNode; color?: string; size?: number; rot?: number; out?: number }> = ({ t, x = 540, y, text, color = P.red, size = 150, rot = -3, out }) => {
  const { s } = useSec(); const sp = useSp(t, { damping: 10, stiffness: 230 }); if (s < t || (out !== undefined && s > out + 0.2)) return null;
  const o = out !== undefined ? interpolate(s, [out, out + 0.2], [1, 0], clamp) : 1;
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${0.35 + 0.65 * sp})`, opacity: o, fontFamily: S.bold, fontWeight: 900, fontSize: size, lineHeight: 1, color, whiteSpace: "nowrap", WebkitTextStroke: `${Math.round(size / 13)}px #050505`, paintOrder: "stroke fill", textShadow: `0 ${size * 0.07}px 0 #000, 0 0 ${size * 0.4}px ${color}77` }}>{text}</div>;
};

/** shotcraft-style count-up hero number: rolls from..to between t0..t1 (ease-out), punches + flashes on landing; re-skinned to channel palette */
export const CountUp: React.FC<{ t0: number; t1: number; from: number; to: number; prefix?: string; suffix?: string; dec?: number; color?: string; size?: number; x?: number; y: number; label?: string; labelColor?: string; out?: number; sep?: boolean }> =
  ({ t0, t1, from, to, prefix = "", suffix = "", dec = 0, color = P.green, size = 190, x = 540, y, label, labelColor = "#e7ecf3", out, sep = true }) => {
  const { s } = useSec(); if (s < t0 - 0.2 || (out !== undefined && s > out + 0.25)) return null;
  const v = interpolate(s, [t0, t1], [from, to], { ...clamp, easing: Easing.out(Easing.cubic) });
  const txt = v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec, useGrouping: sep });
  const punch = s >= t1 ? 1 + 0.16 * Math.exp(-(s - t1) * 9) * Math.cos((s - t1) * 30) : 1;
  const fl = s >= t1 ? Math.exp(-(s - t1) * 6) : 0; const o = Math.min(prog(s, t0 - 0.2, 0.2), out !== undefined ? interpolate(s, [out, out + 0.25], [1, 0], clamp) : 1);
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${punch})`, opacity: o, textAlign: "center" }}>
    <div style={{ position: "absolute", left: "50%", top: "50%", width: 900, height: 900, transform: "translate(-50%,-55%)", background: `radial-gradient(circle, ${color}${Math.round(40 + 90 * fl).toString(16).padStart(2, "0")} 0%, ${color}00 55%)`, pointerEvents: "none" }} />
    <div style={{ position: "relative", fontFamily: S.bold, fontWeight: 900, fontSize: size, lineHeight: 1, color, whiteSpace: "nowrap", fontVariantNumeric: "tabular-nums", WebkitTextStroke: `${Math.round(size / 16)}px #050505`, paintOrder: "stroke fill", textShadow: `0 ${size * 0.06}px 0 #000, 0 0 ${size * 0.3}px ${color}aa` }}>{prefix}{txt}{suffix}</div>
    {label && <div style={{ position: "relative", marginTop: 10, fontFamily: S.bold, fontWeight: 900, fontSize: 60, color: labelColor, letterSpacing: 4, whiteSpace: "nowrap", textShadow: "0 4px 12px #000" }}>{label}</div>}
  </div>;
};

/** pill chip (date / source / tag) */
export const Chip: React.FC<{ t: number; x: number; y: number; text: React.ReactNode; color?: string; bg?: string; size?: number; out?: number; center?: boolean }> = ({ t, x, y, text, color = "#fff", bg = "rgba(8,10,14,0.88)", size = 56, out, center }) => {
  const { s } = useSec(); const sp = useSp(t); if (s < t || (out !== undefined && s > out + 0.2)) return null;
  const o = Math.min(1, sp * 1.4) * (out !== undefined ? interpolate(s, [out, out + 0.2], [1, 0], clamp) : 1);
  return <div style={{ position: "absolute", left: x, top: y, transform: `${center ? "translateX(-50%) " : ""}scale(${0.7 + 0.3 * sp})`, transformOrigin: center ? "50% 50%" : "0 50%", opacity: o, background: bg, border: `4px solid ${color}`, borderRadius: 999, padding: `${size * 0.16}px ${size * 0.5}px`, fontFamily: S.bold, fontWeight: 900, fontSize: size, color, whiteSpace: "nowrap", lineHeight: 1.1, boxShadow: "0 12px 30px rgba(0,0,0,0.55)" }}>{text}</div>;
};

/** small always-on footnote (sources / disclaimer), dark pill for contrast */
export const Note: React.FC<{ t?: number; out?: number; x?: number; y: number; text: string; size?: number; color?: string; maxW?: number }> = ({ t = 0, out, x = 60, y, text, size = 52, color = "#e8ebf0", maxW = 880 }) => {
  const { s } = useSec(); if (s < t || (out !== undefined && s >= out)) return null;
  return <div style={{ position: "absolute", left: x, top: y, maxWidth: maxW, opacity: prog(s, t, 0.25), background: "rgba(6,8,12,0.86)", borderRadius: 14, padding: "6px 18px", fontFamily: S.bold, fontWeight: 800, fontSize: size, color, lineHeight: 1.15 }}>{text}</div>;
};

/** stamp slam (REVERSED / NO RISK / WIPED OUT) */
export const VStamp: React.FC<{ t: number; x?: number; y: number; text: string; color?: string; size?: number; rot?: number; out?: number }> = ({ t, x = 540, y, text, color = P.red, size = 120, rot = -10, out }) => {
  const { s } = useSec(); if (s < t || (out !== undefined && s > out + 0.2)) return null;
  const sc = interpolate(s, [t, t + 0.1, t + 0.2], [2.3, 0.94, 1], clamp); const o = interpolate(s, [t, t + 0.08], [0, 1], clamp) * (out !== undefined ? interpolate(s, [out, out + 0.2], [1, 0], clamp) : 1);
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${sc})`, opacity: o, border: `${size * 0.09}px solid ${color}`, borderRadius: size * 0.16, padding: `${size * 0.04}px ${size * 0.26}px`, fontFamily: S.bold, fontWeight: 900, fontSize: size, color, whiteSpace: "nowrap", textShadow: `0 0 18px ${color}88`, boxShadow: `0 0 30px ${color}55, inset 0 0 20px ${color}33`, background: "rgba(10,10,12,0.72)" }}>{text}</div>;
};

/** quick white flash on a cut */
export const CutFlash: React.FC<{ t: number; d?: number; max?: number; color?: string }> = ({ t, d = 0.22, max = 0.55, color = "255,255,255" }) => {
  const { s } = useSec(); const o = interpolate(s, [t, t + d], [max, 0], clamp); if (s < t || o <= 0) return null;
  return <AbsoluteFill style={{ background: `rgba(${color},${o})`, pointerEvents: "none" }} />;
};

/** vertical line chart card: data path drawn up to `reach` (index over time) */
export const VChart: React.FC<{ data: number[]; reach: [number, number][]; x: number; y: number; w: number; h: number; color?: string; lo?: number; hi?: number; title?: string; children?: React.ReactNode; mark?: { i: number; t: number; color: string } }> =
  ({ data, reach, x, y, w, h, color = P.green, lo, hi, title, children, mark }) => {
  const { s } = useSec(); const r = interpolate(s, reach.map((k) => k[0]), reach.map((k) => k[1]), { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const vmin = lo ?? Math.min(...data) - 3, vmax = hi ?? Math.max(...data) + 3;
  const px = (i: number) => 40 + (i / (data.length - 1)) * (w - 80), py = (v: number) => 90 + (h - 140) * (1 - (v - vmin) / (vmax - vmin));
  const n = Math.floor(r); const fr = r - n; const pts: [number, number][] = [];
  for (let i = 0; i <= Math.min(n, data.length - 1); i++) pts.push([px(i), py(data[i])]);
  if (n < data.length - 1) pts.push([px(n + fr), py(data[n] + (data[n + 1] - data[n]) * fr)]);
  const d = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + "," + p[1].toFixed(1)).join(""); const last = pts[pts.length - 1];
  return <div style={{ position: "absolute", left: x, top: y, width: w, height: h, borderRadius: 30, background: "linear-gradient(170deg, rgba(14,22,30,0.92), rgba(4,7,10,0.92))", border: "4px solid rgba(255,255,255,0.12)", boxShadow: `0 30px 70px rgba(0,0,0,0.6), 0 0 60px ${color}22`, overflow: "hidden" }}>
    {title && <div style={{ position: "absolute", left: 34, top: 18, fontFamily: S.bold, fontWeight: 900, fontSize: 52, color: "#e6ebf2", letterSpacing: 2 }}>{title}</div>}
    <svg width={w} height={h} style={{ position: "absolute", left: 0, top: 0 }}>
      {[0.25, 0.5, 0.75].map((u, i) => <line key={i} x1={30} x2={w - 30} y1={90 + (h - 140) * u} y2={90 + (h - 140) * u} stroke="rgba(255,255,255,0.07)" strokeWidth={2} />)}
      {pts.length > 1 && <><path d={d} stroke={color} strokeWidth={22} fill="none" opacity={0.18} strokeLinejoin="round" strokeLinecap="round" />
        <path d={d} stroke={color} strokeWidth={9} fill="none" strokeLinejoin="round" strokeLinecap="round" style={{ filter: `drop-shadow(0 0 10px ${color})` }} />
        <circle cx={last[0]} cy={last[1]} r={16} fill="#fff" stroke={color} strokeWidth={6} /></>}
      {mark && s >= mark.t && <circle cx={px(mark.i)} cy={py(data[mark.i])} r={46 + 10 * Math.sin(s * 8)} fill="none" stroke={mark.color} strokeWidth={7} opacity={prog(s, mark.t, 0.2)} />}
    </svg>
    {children}
  </div>;
};

/** boardroom door (glass + steel, NVIDIA-green edge light). open 0..1 swings the leaf inward */
export const Door: React.FC<{ x: number; y: number; w?: number; h?: number; open: number; glow?: string; inside?: React.ReactNode }> = ({ x, y, w = 520, h = 980, open, glow = P.green, inside }) =>
  <div style={{ position: "absolute", left: x - w / 2, top: y, width: w, height: h, perspective: 1600 }}>
    <div style={{ position: "absolute", inset: -26, borderRadius: 18, background: "linear-gradient(#20252b,#0c0f12)", border: "6px solid #050607", boxShadow: `0 0 0 4px ${glow}55, 0 0 60px ${glow}33` }} />
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", background: "radial-gradient(ellipse at 50% 40%, #fff6dc 0%, #ffcf8a 30%, #3a2a12 85%)" }}>{inside}</div>
    <div style={{ position: "absolute", inset: 0, transformOrigin: "0% 50%", transform: `rotateY(${-open * 78}deg)`, background: "linear-gradient(100deg,#2a3038 0%,#171b20 55%,#0d1013 100%)", border: "5px solid #050607", boxShadow: "inset 0 0 40px rgba(0,0,0,0.6)" }}>
      <div style={{ position: "absolute", left: "12%", top: "6%", width: "76%", height: "40%", border: "4px solid #3a424c", borderRadius: 8, background: "linear-gradient(160deg, rgba(120,140,160,0.25), rgba(20,25,30,0.4))" }} />
      <div style={{ position: "absolute", left: "12%", top: "52%", width: "76%", height: "40%", border: "4px solid #3a424c", borderRadius: 8 }} />
      <div style={{ position: "absolute", right: "8%", top: "48%", width: 26, height: 120, borderRadius: 13, background: "linear-gradient(#e9edf2,#8c949e)", boxShadow: "0 4px 10px #000" }} />
      <div style={{ position: "absolute", right: 0, top: 0, width: 8, height: "100%", background: glow, opacity: 0.7, boxShadow: `0 0 20px ${glow}` }} />
    </div>
  </div>;

/** loop-back: in the last `d` seconds, fade to the frame-0 picture so the last frame == frame 0 */
/** END CARD (fix round 1): names the long being promoted, appears at the first word of the spoken pointer, stays to the end.
 * Plain text only: no button shapes, no arrows, so it never reads as a clickable element. */
export const EndCard: React.FC<{ t: number; dur: number }> = ({ t, dur }) => {
  const { s } = useSec(); if (s < t - 0.01) return null;
  const o = interpolate(s, [t, t + 0.18], [0, 1], clamp); const k = interpolate(s, [t, dur], [1, 1.04], clamp);
  const up = (d: number) => interpolate(s, [t + d, t + d + 0.3], [26, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const fo = (d: number) => interpolate(s, [t + d, t + d + 0.25], [0, 1], clamp);
  return <AbsoluteFill style={{ opacity: o, background: `radial-gradient(ellipse at 50% 40%, #2a1e16 0%, ${P.ink} 62%)` }}>
    <AbsoluteFill style={{ transform: `scale(${k})`, transformOrigin: "50% 42%" }}>
      <div style={{ position: "absolute", left: 140, width: 800, top: 470, textAlign: "center" }}>
        <div style={{ opacity: fo(0.05), transform: `translateY(${up(0.05)}px)`, fontFamily: S.bold, fontWeight: 800, fontSize: 46, letterSpacing: 8, color: P.green }}>8-MINUTE EXPLAINER</div>
        <div style={{ width: 120, height: 6, background: P.green, margin: "26px auto 34px", opacity: fo(0.1) }} />
        <div style={{ opacity: fo(0.15), transform: `translateY(${up(0.15)}px)`, fontFamily: "Anton", fontSize: 128, lineHeight: 1.05, color: "#fff", textShadow: "0 8px 0 #000" }}>AI BUBBLE<br />EXPLAINED:</div>
        <div style={{ opacity: fo(0.3), transform: `translateY(${up(0.3)}px)`, marginTop: 30, fontFamily: S.bold, fontWeight: 800, fontSize: 68, lineHeight: 1.15, color: P.gold }}>What Really Happened<br />in November</div>
      </div>
      {/* the long's own cracked AI bubble as a picture anchor (not a button) */}
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, opacity: fo(0.4) }}><Bubble id="endcard" x={540} y={1300} r={150} cracks={3} wob={1} /></svg>
    </AbsoluteFill>
  </AbsoluteFill>;
};

export const LoopBack: React.FC<{ dur: number; d?: number; children: React.ReactNode }> = ({ dur, d = 0.3, children }) => {
  const { s } = useSec(); const end = dur - 1 / FPS; if (s < end - d) return null; const o = interpolate(s, [end - d, end], [0, 1], clamp);
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};

// ---------------- cast busts (rig2 characters, torso clipped at clipY) ----------------
type PK = { t: number; p: string; stiff?: number }[]; type EK = { t: number; e: Expr }[];
export const Bust: React.FC<{ id: string; L: Look2; x: number; y: number; R?: number; pose?: PK; expr?: EK; clipY?: number; rim?: string; o?: number; dx?: number; bob?: number }> = ({ id, L, x, y, R = 90, pose = [{ t: 0, p: "idle" }], expr = [{ t: 0, e: "neutral" }], clipY, rim = "#9cff6e", o = 1, dx = 0, bob = 0 }) => {
  const { s } = useSec(); const { pose: p, impact } = usePose2(pose); const ex = useExpr2(expr); if (o <= 0.01) return null;
  return <g opacity={o} transform={`translate(${dx},${bob ? Math.abs(Math.sin(s * 7)) * -bob : 0})`}><Character id={id} x={x} y={y} R={R} L={L} pose={p} impact={impact} expr={ex} clipY={clipY} rim={rim} /></g>;
};
