// Charts for ai-bubble-nov-2026: tilted glass line chart + cash columns on a glossy floor.
import React from "react";
import { AbsoluteFill, Easing, interpolate } from "remotion";
import { clamp, prog, S, useSec } from "../../styles/stickstory/core";
import { Particles } from "../../styles/stickstory/fx";
import { Box3D, RingBox, Standee } from "../../styles/stickstory/fx2";
import { Logo } from "./Kit";

// ---------- illustrative index paths (shape follows reported moves; no axis values shown) ----------
// Nasdaq: Sep 2 .. Nov 30 (index = trading-day slot)
export const NASDAQ: { d: string; v: number }[] = [
  ["Sep 2", 88], ["", 89], ["", 88.5], ["", 90], ["", 91], ["", 90.4], ["", 92], ["", 93], ["", 92.4], ["", 94], ["", 95], ["", 94.2], ["", 96], ["", 96.6], ["", 95.8], ["", 97.4], ["", 98], ["", 97.2], ["", 98.6], ["", 99.2], ["Oct 6", 100],
  ["", 99.1], ["", 98.4], ["", 99], ["", 97.2], ["", 97.9], ["", 96], ["", 96.8], ["", 94.6], ["", 95.4], ["", 93.4], ["", 94.6], ["", 92.4], ["", 93.6], ["Oct 31", 92],
  ["Nov 3", 92.2], ["Nov 4", 92.5], ["Nov 5", 87.5], ["", 88.4], ["", 87.8], ["", 88.9], ["", 88.2], ["", 89], ["Nov 13", 88.5], ["Nov 16", 86.3], ["Nov 17", 86.9], ["", 85.4], ["", 84.6], ["Nov 20", 82], ["Nov 23", 84.5], ["", 85.6], ["", 86.9], ["Nov 27", 87.5], ["Nov 30", 87.6],
].map(([d, v]) => ({ d: d as string, v: v as number }));
export const NI = (d: string) => NASDAQ.findIndex((p) => p.d === d);
// NVIDIA: Oct 1 .. Nov 27 (illustrative)
export const NVDA: { d: string; v: number }[] = [
  ["Oct 1", 86], ["", 88], ["", 87], ["", 90], ["", 92], ["", 91], ["", 94], ["", 95], ["", 93.5], ["", 96], ["", 97], ["", 96], ["", 98.5], ["", 97], ["", 99], ["Oct 29", 100], ["", 97], ["", 95.5],
  ["Nov 4", 94], ["Nov 5", 87], ["", 86], ["Nov 9", 82], ["", 81], ["", 80], ["Nov 12", 70], ["", 68], ["Nov 16", 64], ["Nov 17", 66], ["", 63], ["", 59], ["Nov 20", 52], ["Nov 23", 68], ["", 66], ["", 64.5], ["Nov 27", 63.5],
].map(([d, v]) => ({ d: d as string, v: v as number }));
export const VI = (d: string) => NVDA.findIndex((p) => p.d === d);

export type Mark = { i: number; t: number; label: string; color?: string; ring?: boolean; up?: boolean };
/** Line chart on a tilted glass slab. `reach` = [[t, idx], ...] how far the line is drawn over time. cam = [[t, zoom, focusIdx]]. */
export const LineChart: React.FC<{ data: { d: string; v: number }[]; reach: [number, number][]; title: string; sub?: string; color?: string; marks?: Mark[]; cam?: [number, number, number, number?][]; lo?: number; hi?: number; tint?: string; shake?: number[]; children?: React.ReactNode; dates?: string[]; fadeFrom?: number }> =
  ({ data, reach, title, sub, color = S.accent.cyan, marks = [], cam = [[0, 1, -1]], lo, hi, tint = "#0b1a33", shake = [], children, dates, fadeFrom }) => {
  const { s } = useSec(); const W = 1500, H = 620, X0 = 210, Y0 = 250;
  const vmin = lo ?? Math.min(...data.map((p) => p.v)) - 3, vmax = hi ?? Math.max(...data.map((p) => p.v)) + 3;
  const px = (i: number) => X0 + (i / (data.length - 1)) * W, py = (v: number) => Y0 + H - ((v - vmin) / (vmax - vmin)) * H;
  const r = interpolate(s, reach.map((k) => k[0]), reach.map((k) => k[1]), { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const n = Math.floor(r); const fr = r - n; const pts: [number, number][] = [];
  for (let i = 0; i <= Math.min(n, data.length - 1); i++) pts.push([px(i), py(data[i].v)]);
  if (n < data.length - 1 && fr > 0) pts.push([px(n + fr), py(data[n].v + (data[n + 1].v - data[n].v) * fr)]);
  const head = pts[pts.length - 1] ?? [px(0), py(data[0].v)];
  const zoom = interpolate(s, cam.map((c) => c[0]), cam.map((c) => c[1]), { ...clamp, easing: Easing.bezier(0.65, 0, 0.35, 1) });
  const fi = interpolate(s, cam.map((c) => c[0]), cam.map((c) => (c[2] < 0 ? -1 : c[2])), { ...clamp, easing: Easing.bezier(0.65, 0, 0.35, 1) });
  const fy = interpolate(s, cam.map((c) => c[0]), cam.map((c) => c[3] ?? 0), { ...clamp, easing: Easing.bezier(0.65, 0, 0.35, 1) });
  const focus = fi < 0 ? [960, 560] : [px(fi), 560 + fy];
  let sh = 0; for (const t of shake) if (s > t && s < t + 0.45) sh += Math.sin(s * 85) * 10 * (t + 0.45 - s);
  const d = pts.length > 1 ? "M" + pts.map((p) => p.join(",")).join("L") : "";
  const area = pts.length > 1 ? d + `L${head[0]},${Y0 + H}L${px(0)},${Y0 + H}Z` : "";
  const lineCol = (i: number) => (fadeFrom !== undefined && i >= fadeFrom ? S.accent.red : color);
  return <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 30%, ${tint} 0%, #04060d 70%)`, perspective: 1600, perspectiveOrigin: "50% 40%" }}>
    <svg width={1920} height={1080} style={{ position: "absolute" }}><Particles w={1920} h={1080} n={45} color="rgba(120,180,255,0.3)" seed="lc" rise={16} /></svg>
    <div style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, transformOrigin: `${focus[0]}px ${focus[1]}px`, transform: `translate(${960 - focus[0] + sh}px,${540 - focus[1]}px) scale(${zoom}) rotateX(14deg)`, transformStyle: "preserve-3d" }}>
      {/* glass slab */}
      <div style={{ position: "absolute", left: X0 - 90, top: Y0 - 150, width: W + 180, height: H + 260, borderRadius: 28, background: "linear-gradient(160deg, rgba(255,255,255,0.08), rgba(255,255,255,0.02))", border: "2px solid rgba(255,255,255,0.14)", boxShadow: "0 40px 90px rgba(0,0,0,0.6), inset 0 1px 0 rgba(255,255,255,0.2)" }} />
      <div style={{ position: "absolute", left: X0 - 40, top: Y0 - 120, fontFamily: S.bold, fontWeight: 900, fontSize: 40, color: "#fff", letterSpacing: 2 }}>{title}{sub && <span style={{ fontFamily: S.hand, fontWeight: 700, fontSize: 30, color: "rgba(255,255,255,0.6)", marginLeft: 18, letterSpacing: 0 }}>{sub}</span>}</div>
      <svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>
        <defs><linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor={color} stopOpacity="0.35" /><stop offset="100%" stopColor={color} stopOpacity="0" /></linearGradient></defs>
        {[0, 0.25, 0.5, 0.75, 1].map((u) => <line key={u} x1={X0} x2={X0 + W} y1={Y0 + H * u} y2={Y0 + H * u} stroke="rgba(255,255,255,0.07)" strokeWidth={2} />)}
        {(dates ?? data.filter((p) => p.d).map((p) => p.d)).map((lb) => { const i = data.findIndex((p) => p.d === lb); return i < 0 ? null : <g key={lb}><line x1={px(i)} x2={px(i)} y1={Y0} y2={Y0 + H} stroke="rgba(255,255,255,0.05)" strokeWidth={2} /><text x={px(i)} y={Y0 + H + 42} textAnchor="middle" fontFamily={S.hand} fontWeight={700} fontSize={28} fill="rgba(255,255,255,0.55)" opacity={r >= i - 0.5 ? 1 : 0.25}>{lb}</text></g>; })}
        {area && <path d={area} fill="url(#ar)" />}
        {pts.length > 1 && pts.slice(1).map((p, i) => <line key={i} x1={pts[i][0]} y1={pts[i][1]} x2={p[0]} y2={p[1]} stroke={lineCol(i)} strokeWidth={7} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 8px ${lineCol(i)})` }} />)}
        <circle cx={head[0]} cy={head[1]} r={12} fill="#fff" stroke={lineCol(n)} strokeWidth={5} style={{ filter: `drop-shadow(0 0 12px ${lineCol(n)})` }} />
        {marks.map((m, k) => { if (s < m.t) return null; const x = px(m.i), y = py(data[m.i].v); const c = m.color ?? S.accent.gold; const p = prog(s, m.t, 0.3);
          return <g key={k} opacity={p}><circle cx={x} cy={y} r={14} fill={c} stroke="#000" strokeWidth={4} />
            {m.ring && <RingBox x={x - 30} y={y - 30} w={60} h={60} t={m.t} pad={6} color={c} sw={6} />}
            <line x1={x} y1={y + (m.up ? -24 : 24)} x2={x} y2={y + (m.up ? -110 : 110)} stroke={c} strokeWidth={3} strokeDasharray="6 6" />
            <text x={x} y={y + (m.up ? -126 : 150)} textAnchor="middle" fontFamily={S.hand} fontWeight={700} fontSize={40} fill="#fff" stroke="#000" strokeWidth={8} paintOrder="stroke">{m.label}</text></g>; })}
      </svg>
      {children}
    </div>
  </AbsoluteFill>;
};

// ---------- cash columns (2026 capex) on a glossy floor ----------
export type Col = { logo: "amazon" | "google" | "microsoft" | "meta"; v: number; t: number; ghost?: number };
export const Columns: React.FC<{ cols: Col[]; tilt?: [number, number][]; zoom?: [number, number][]; grow2?: number; children?: React.ReactNode; ghostT?: number }> = ({ cols, tilt = [[0, 58]], zoom = [[0, 1]], grow2, children, ghostT }) => {
  const { s } = useSec(); const ti = interpolate(s, tilt.map((k) => k[0]), tilt.map((k) => k[1]), { ...clamp, easing: Easing.bezier(0.65, 0, 0.35, 1) });
  const z = interpolate(s, zoom.map((k) => k[0]), zoom.map((k) => k[1]), { ...clamp, easing: Easing.bezier(0.65, 0, 0.35, 1) });
  const extra = grow2 !== undefined ? prog(s, grow2, 0.9, Easing.out(Easing.cubic)) : 0;
  return <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 15%, #123321 0%, #06140c 50%, #020604 100%)", perspective: 1500, perspectiveOrigin: "50% 25%" }}>
    <svg width={1920} height={1080} style={{ position: "absolute" }}><Particles w={1920} h={1080} n={50} color="rgba(118,255,58,0.3)" seed="cc" rise={22} /></svg>
    <div style={{ position: "absolute", left: 0, top: 0, transformOrigin: "0 0", transformStyle: "preserve-3d", transform: `translate(960px,760px) rotateX(${ti}deg) scale(${z})` }}>
      <div style={{ position: "absolute", left: -1700, top: -900, width: 3400, height: 1800, background: "radial-gradient(ellipse at 50% 50%, rgba(118,255,58,0.18), rgba(0,0,0,0) 60%), repeating-linear-gradient(0deg, rgba(118,255,58,0.16) 0 2px, transparent 2px 110px), repeating-linear-gradient(90deg, rgba(118,255,58,0.16) 0 2px, transparent 2px 110px)" }} />
      {cols.map((c, i) => { const x = -600 + i * 400; const g = prog(s, c.t, 0.8, Easing.out(Easing.cubic)); const h = c.v * 2.2 * g * (1 + extra * 0.18);
        const gh = c.ghost !== undefined && ghostT !== undefined ? c.ghost * 2.2 * prog(s, ghostT, 0.5) : 0;
        return <div key={i} style={{ transformStyle: "preserve-3d" }}>
          <div style={{ position: "absolute", left: x - 170, top: -170, width: 340, height: 340, borderRadius: "50%", background: "radial-gradient(circle, rgba(118,255,58,0.35), rgba(0,0,0,0) 70%)", opacity: g }} />
          <Standee x={x} y={0}>{h > 2 && <Box3D w={180} dpt={180} h={h} glow="rgba(118,255,58,0.35)" front="repeating-linear-gradient(0deg, #2f8f45 0 16px, #3fb258 16px 30px, #e8e0bd 30px 33px), linear-gradient(#3fb258,#2a7a3a)" side="repeating-linear-gradient(0deg, #1f6a31 0 16px, #2b8442 16px 30px, #c9c19e 30px 33px)" top="#8fe39a">
            <div style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%", background: "linear-gradient(100deg, rgba(255,255,255,0.25) 0%, rgba(255,255,255,0) 45%)" }} /></Box3D>}
            {gh > 2 && <div style={{ position: "absolute", left: -110, top: -gh, width: 220, height: gh, border: "4px dashed rgba(255,255,255,0.65)", borderRadius: 6, background: "rgba(255,255,255,0.05)" }}><div style={{ position: "absolute", top: -48, width: "100%", textAlign: "center", fontFamily: S.hand, fontWeight: 700, fontSize: 34, color: "rgba(255,255,255,0.8)" }}>2025</div></div>}
            <div style={{ position: "absolute", left: -120, top: -h - 150, width: 240, height: 110, display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(8,14,10,0.85)", borderRadius: 16, border: "3px solid rgba(118,255,58,0.5)", opacity: g, transform: `scale(${0.6 + 0.4 * g})` }}>
              <Logo n={c.logo === "google" ? "google" : c.logo} h={c.logo === "google" ? 56 : c.logo === "amazon" ? 110 : 64} /></div>
          </Standee>
        </div>; })}
    </div>
    {children}
  </AbsoluteFill>;
};
