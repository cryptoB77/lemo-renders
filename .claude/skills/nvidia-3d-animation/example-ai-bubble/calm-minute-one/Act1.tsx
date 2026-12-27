// Act 1: cold open (lines 1-7) + Crack 1 "The bill" (lines 8-24).
import React from "react";
import { AbsoluteFill, Easing, interpolate, spring } from "remotion";
import { clamp, Flash, FreezeLook, prog, S, useSec } from "../../styles/stickstory/core";
import { Counter, HandText, Particles, Shock, Sparkle, Tag } from "../../styles/stickstory/fx";
import { RingBox } from "../../styles/stickstory/fx2";
import { BillDoc, Bolt, Bubble, CardBg, DateChip, Foot, Gpu, Headline, Label, Logo, MoneyStack, Slam, Stamp } from "./Kit";
import { BoardWide, CHAIR, DataHall, eIO, Home, Jumbo, Stage, Trading } from "./Locs";
import { Columns, LineChart, NASDAQ, NI } from "./Charts";
import { cut, le, ls, wt } from "./T";

// ---------- S1 (L1-2): Wall Street, Nov 5, 4 p.m. ----------
export const S1: React.FC = () => {
  const { s } = useSec(); const tLost = wt(2, "lost"), tTr = wt(2, "trillion");
  const v = interpolate(s, [0.45, tLost, tTr + 0.4], [0, 1.15, 2.0], clamp);
  const clock = s < wt(1, "four") ? "3:59 PM" : "4:00 PM";
  return <Trading cam={[{ t: 0, x: 960, y: 540, z: 1.0 }, { t: tLost, x: 960, y: 470, z: 1.12 }, { t: cut(3), x: 960, y: 450, z: 1.2 }]} alarm={tLost} shake={[]}
    panel={<Jumbo x={470} y={200} w={980} h={520} title="TECH STOCKS · VALUE LOST TODAY">
      <div style={{ position: "absolute", left: 40, top: 92, fontFamily: S.bold, fontWeight: 900, fontSize: 40, color: "#9aa", letterSpacing: 2 }}>NOV 5 · <span style={{ color: s >= wt(1, "four") ? S.accent.red : "#ddd" }}>{clock}</span></div>
      <div style={{ position: "absolute", left: 40, top: 150, fontFamily: S.bold, fontWeight: 900, fontSize: 170, color: S.accent.red, textShadow: `0 0 40px ${S.accent.red}` }}>-${v.toFixed(2)}T</div>
      <svg width={980} height={200} style={{ position: "absolute", left: 0, top: 330 }}>
        <polyline points={Array.from({ length: 40 }, (_, i) => { const u = i / 39; const drop = u > 0.35 ? (u - 0.35) * 260 * interpolate(s, [0.45, tLost, tTr + 0.4], [0, 0.55, 1], clamp) : 0; return `${30 + u * 920},${60 + Math.sin(i * 1.7) * 8 + drop}`; }).join(" ")} fill="none" stroke={S.accent.red} strokeWidth={6} style={{ filter: `drop-shadow(0 0 8px ${S.accent.red})` }} />
      </svg>
    </Jumbo>} />;
};
export const S1o: React.FC = () => { const { s } = useSec(); return <>
  <DateChip t={0.15} mon="NOV" day="5" dow="2026" />
  <Tag x={70} y={900} text="WALL STREET" sub="4:00 P.M." t={wt(1, "Wall")} cps={18} color={S.accent.red} size={58} />
  <Slam t={wt(2, "trillion") + 0.1} x={1300} y={950} text="MORE THAN $2 TRILLION" size={70} rot={-4} />
</>; };

// ---------- S2 (L3-4): the CEO leaves the head chair... and comes back ----------
export const S2: React.FC = () => {
  const { s } = useSec(); const tGone = wt(3, "CEO"), tBack = wt(4, "back");
  const jen = (x: number) => x < tGone ? 1 : x < tBack ? interpolate(x, [tGone, tGone + 0.35], [1, 0], clamp) : interpolate(x, [tBack, tBack + 0.35], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
  return <BoardWide cam={[{ t: cut(3), x: 1100, y: 520, z: 1.05 }, { t: tGone - 0.6, x: 1200, y: 520, z: 1.22 }, { t: tBack, x: 1220, y: 520, z: 1.3 }, { t: cut(5), x: 1230, y: 520, z: 1.34 }]}
    jensen={jen} expr={[{ t: 0, e: "focused" }, { t: tBack, e: "laugh" }, { t: tBack + 1.2, e: "happy" }]} pose={[{ t: 0, p: "deskRest" }, { t: tBack + 0.1, p: "shrug", stiff: 200 }, { t: tBack + 1.4, p: "deskRest" }]}
    over={<svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>{s < tBack && <RingBox {...CHAIR} t={tGone + 0.45} pad={6} sw={5} />}</svg>} />;
};
export const S2o: React.FC = () => { const { s } = useSec(); const tGone = wt(3, "CEO"), tBack = wt(4, "back"); return <>
  <Tag x={70} y={900} text="THE WORLD'S MOST VALUABLE CHIPMAKER" sub="ITS CEO'S CHAIR" t={wt(3, "most")} cps={26} color={S.accent.green} size={50} />
  <Label t={tGone + 0.6} x={1250} y={250} text="EMPTY?!" size={56} color="#fff" out={tBack - 0.1} />
  <Slam t={wt(4, "trillion")} x={1380} y={300} text="+ ALMOST $1T" color={S.accent.green} size={110} rot={-6} />
  <Label t={wt(4, "one")} x={1380} y={380} text="IN ONE DAY" size={48} color={S.accent.green} align="center" />
</>; };

// ---------- S3 (L5): the AI bubble ----------
export const S3: React.FC = () => {
  const { s } = useSec(); const tPop = wt(5, "popping"), tPan = wt(5, "panic");
  const cr = interpolate(s, [tPop, tPop + 0.8], [0, 0.55], clamp); const z = interpolate(s, [cut(5), cut(6)], [0.92, 1.08], clamp);
  return <AbsoluteFill><CardBg tint="#0b1530" />
    <svg width={1920} height={1080} style={{ position: "absolute" }}><Particles w={1920} h={1080} n={70} color="rgba(71,215,255,0.35)" seed="b3" rise={30} />
      <g transform={`translate(960,560) scale(${z}) translate(-960,-560)`}><Bubble id="b3" x={960} y={560} r={330} cracks={cr} wob={s > tPan ? 2.5 : 0.6} /></g>
      <Sparkle x={1180} y={330} t={tPop} size={60} /></svg>
    <HandText x={960} y={110} text="Is the AI bubble popping?" t={wt(5, "So")} wps={4} size={76} align="center" />
    {s > tPan - 0.1 && <HandText x={960} y={930} text="...or just a very expensive panic?" t={wt(5, "Or")} wps={4.5} size={56} align="center" color={S.accent.gold} />}
  </AbsoluteFill>;
};

// ---------- S4 (L6): three cracks, the third is the boardroom door ----------
export const Door: React.FC<{ open: number; w?: number }> = ({ open, w = 170 }) => { const h = w * 1.9;
  return <g><rect x={-w / 2 - 14} y={-h - 14} width={w + 28} height={h + 14} fill="#2a2018" stroke={S.ink} strokeWidth={6} />
    <rect x={-w / 2} y={-h} width={w} height={h} fill="#fff4c2" opacity={open} style={{ filter: "blur(2px)" }} />
    <g transform={`translate(${-w / 2},0) scale(${Math.cos(open * 1.1)},1)`}><rect x={0} y={-h} width={w} height={h} fill="#5a3a24" stroke={S.ink} strokeWidth={5} />
      <rect x={w * 0.14} y={-h * 0.9} width={w * 0.72} height={h * 0.36} rx={6} fill="none" stroke="#3a2416" strokeWidth={5} /><rect x={w * 0.14} y={-h * 0.46} width={w * 0.72} height={h * 0.36} rx={6} fill="none" stroke="#3a2416" strokeWidth={5} />
      <circle cx={w * 0.84} cy={-h * 0.48} r={8} fill="#e9b949" stroke={S.ink} strokeWidth={3} /></g></g>; };
export const Ballot: React.FC = () => <g><rect x={-90} y={-70} width={180} height={150} rx={10} fill="#e9eef8" stroke={S.ink} strokeWidth={6} /><rect x={-60} y={-74} width={120} height={14} rx={4} fill={S.ink} />
  <g transform="translate(0,-90) rotate(-8)"><rect x={-50} y={-60} width={100} height={70} fill="#fff" stroke={S.ink} strokeWidth={5} /><path d="M-30,-28 l14,16 l30,-34" stroke={S.accent.green} strokeWidth={9} fill="none" strokeLinecap="round" /></g>
  <text x={0} y={30} textAnchor="middle" fontFamily={S.bold} fontWeight={900} fontSize={36} fill="#2a63d4">VOTE</text></g>;
export const S4: React.FC = () => {
  const { s } = useSec(); const t1 = Math.min(wt(6, "three"), cut(6) + 0.25), tB = wt(6, "boardroom");
  const cards = [{ x: 400, lab: "1 · THE BILL", t: t1 }, { x: 960, lab: "2 · THE VOTE", t: t1 + 0.25 }, { x: 1520, lab: "3 · THE BOARDROOM", t: t1 + 0.5 }];
  const zx = interpolate(s, [tB - 0.5, tB + 0.3], [960, 960], { ...clamp, easing: eIO }); const zz = interpolate(s, [tB - 0.5, tB + 0.3], [1, 1], { ...clamp, easing: eIO });
  return <AbsoluteFill><CardBg />
    <div style={{ position: "absolute", inset: 0, transformOrigin: "0 0", transform: `translate(960px,540px) scale(${zz}) translate(${-zx}px,-540px)` }}>
      <svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>
        {cards.map((c, i) => { const p = prog(s, c.t, 0.5, Easing.out(Easing.back(1.5))); if (p <= 0) return null;
          const tc = [wt(6, "three"), wt(6, "A.I"), wt(6, "third")][i]; const hi = prog(s, tc, 0.35) * (i < 2 ? 1 - prog(s, [wt(6, "A.I"), wt(6, "third")][i], 0.35) : 1);
          return <g key={i} transform={`translate(${c.x},540) scale(${p * (1 + 0.09 * hi)})`} opacity={s < wt(6, "three") ? 1 : 0.55 + 0.45 * hi}>
            <rect x={-230} y={-290} width={460} height={580} rx={28} fill="none" stroke={[S.accent.red, S.accent.cyan, S.accent.green][i]} strokeWidth={10} opacity={hi} />
            <rect x={-230} y={-290} width={460} height={580} rx={28} fill="rgba(255,255,255,0.04)" stroke={i === 2 && s > tB ? S.accent.green : "rgba(255,255,255,0.25)"} strokeWidth={4} />
            <g transform="translate(0,-10)">{i === 0 ? <g transform="scale(0.85)"><g transform={`scale(${1 + 0.12 * hi})`}><BillDoc w={230} amount="$730B" title="THE BILL" red={1} /></g></g> : i === 1 ? <g transform={`translate(0,${40 - 46 * Math.sin(Math.PI * prog(s, tc, 0.7))})`}><Ballot /></g> : <g transform="translate(0,170)"><Door open={0.35 * prog(s, wt(6, "inside"), 0.5) + 0.65 * prog(s, tB + 0.1, 0.6)} /></g>}</g>
            <text x={0} y={250} textAnchor="middle" fontFamily={S.hand} fontWeight={700} fontSize={40} fill="#fff">{c.lab}</text>
            {/* crack line across the card */}
            <path d="M-230,-120 L-120,-90 L-60,-140 L40,-60 L120,-110 L230,-70" stroke="#fff" strokeWidth={3} fill="none" opacity={0.3 * p} />
          </g>; })}
        <RingBox x={1520 - 105} y={540 + 160 - 340} w={210} h={350} t={tB + 0.15} pad={4} color={S.accent.green} sw={6} />
      </svg>
    </div>
  </AbsoluteFill>;
};

// ---------- S5 (L7): headlines vs the answer ----------
export const S5: React.FC = () => {
  const { s } = useSec(); const t0 = ls(7);
  return <AbsoluteFill><CardBg tint="#1a0d0d" />
    <Headline t={t0 + 0.05} outlet="HEADLINE" text="Is this the end of the AI boom?" y={330} w={1280} />
    <Headline t={t0 + 0.6} outlet="HEADLINE" text="AI bubble finally bursts?" y={500} w={1180} color="#c2185b" />
    <Headline t={t0 + 1.15} outlet="HEADLINE" text="Trillions gone. Panic on Wall Street" y={670} w={1340} color="#e65100" />
    <Stamp t={wt(7, "headlines")} x={1180} y={870} text="NOT SO FAST" size={120} color={S.accent.green} rot={-10} />
  </AbsoluteFill>;
};

// ---------- crack title cards (L8, L25, L41) ----------
export const CrackTitle: React.FC<{ n: number; title: string; t: number; t2: number; color: string; icon: React.ReactNode }> = ({ n, title, t, t2, color, icon }) => {
  const { s } = useSec(); const p = prog(s, t, 0.5, Easing.out(Easing.back(1.4))); const crack = prog(s, t + 0.35, 0.35);
  const zoom = interpolate(s, [t, t2], [1, 1.08], clamp);
  return <AbsoluteFill><CardBg tint="#101018" />
    <div style={{ position: "absolute", inset: 0, transform: `scale(${zoom})` }}>
      <svg width={1920} height={1080} style={{ position: "absolute" }}>
        <Particles w={1920} h={1080} n={50} color={`${color}66`} seed={`ct${n}`} rise={30} />
        <g transform={`translate(960,330) scale(${p})`}>{icon}</g>
        {/* shattered glass crack across the screen */}
        <g opacity={crack} stroke="#fff" strokeWidth={3} fill="none" style={{ filter: "drop-shadow(0 0 6px #fff)" }}>
          <path d={`M0,${600} L${380 * crack},640 L520,590 L720,660 L900,610 L1100,690 L1300,620 L1500,670 L1920,610`} strokeDasharray="2000" strokeDashoffset={2000 * (1 - crack)} />
          <path d="M720,660 L690,760 M1100,690 L1150,800 M520,590 L470,500 M1500,670 L1560,560" opacity={crack} />
        </g>
        <Shock x={960} y={620} t={t + 0.35} r={900} color={color} />
      </svg>
      <div style={{ position: "absolute", left: 0, top: 560, width: 1920, textAlign: "center", fontFamily: S.hand, fontWeight: 700, fontSize: 64, color, opacity: p, letterSpacing: 4 }}>CRACK #{n}</div>
      <div style={{ position: "absolute", left: 0, top: 650, width: 1920, textAlign: "center", fontFamily: S.bold, fontWeight: 900, fontSize: 170, color: "#fff", opacity: p, transform: `scale(${0.7 + 0.3 * p})`, WebkitTextStroke: "8px #000", paintOrder: "stroke fill", textShadow: `0 0 50px ${color}` }}>{title}</div>
    </div>
    <Flash t={t + 0.35} d={0.3} max={0.12} />
  </AbsoluteFill>;
};
export const S6: React.FC = () => <CrackTitle n={1} title="THE BILL" t={ls(8)} t2={cut(9)} color={S.accent.gold} icon={<g transform="scale(0.75)"><BillDoc w={260} amount="$$$" title="THE BILL" red={1} /></g>} />;

// ---------- S7 (L9): the AI race, data centers built at record speed ----------
export const S7: React.FC = () => {
  const { s } = useSec(); const tS = wt(9, "speed"); const needle = interpolate(s, [ls(9) + 0.5, tS + 0.4], [-80, 78], { ...clamp, easing: Easing.out(Easing.back(1.4)) }) + (s > tS ? Math.sin(s * 30) * 3 : 0);
  const built = [wt(9, "building"), wt(9, "data"), wt(9, "centers"), wt(9, "speed"), wt(9, "world")];
  return <DataHall cam={[{ t: cut(9), x: 960, y: 540, z: 1.0 }, { t: cut(10), x: 960, y: 520, z: 1.13 }]} over={<>
    {built.map((t, i) => { const p = prog(s, t, 0.3, Easing.out(Easing.back(1.8))); return p > 0 ? <svg key={i} width={90} height={110} style={{ position: "absolute", left: 1290 + i * 84, top: 430, transform: `scale(${p})`, filter: "drop-shadow(0 8px 14px rgba(0,0,0,0.6))" }}><rect x={8} y={8} width={66} height={94} rx={8} fill="#0b1a2e" stroke="#47d7ff" strokeWidth={4} />{[0, 1, 2, 3].map((r) => <rect key={r} x={18} y={20 + r * 20} width={46} height={9} rx={3} fill={Math.sin(s * 5 + i + r) > 0 ? "#5cff8a" : "#47d7ff"} />)}</svg> : null; })}
    <div style={{ position: "absolute", left: 1290, top: 560, width: 420, height: 300, borderRadius: 24, background: "rgba(6,12,24,0.85)", border: "3px solid rgba(71,215,255,0.5)", boxShadow: "0 20px 50px rgba(0,0,0,0.6)", opacity: prog(s, ls(9) + 0.3, 0.4) }}>
      <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 26, color: S.accent.cyan, padding: "16px 24px", letterSpacing: 2 }}>BUILD SPEED</div>
      <svg width={420} height={240} style={{ position: "absolute", top: 40 }}><path d="M70,190 A140,140 0 0 1 350,190" stroke="#24324a" strokeWidth={26} fill="none" /><path d="M70,190 A140,140 0 0 1 350,190" stroke="url(#gg)" strokeWidth={26} fill="none" />
        <defs><linearGradient id="gg"><stop offset="0%" stopColor="#47d7ff" /><stop offset="60%" stopColor="#ffc23d" /><stop offset="100%" stopColor="#ff3b30" /></linearGradient></defs>
        <g transform={`translate(210,190) rotate(${needle})`}><path d="M-8,0 L0,-128 L8,0 Z" fill="#fff" stroke="#000" strokeWidth={3} /></g><circle cx={210} cy={190} r={14} fill="#fff" stroke="#000" strokeWidth={4} />
        <text x={340} y={230} textAnchor="end" fontFamily={S.hand} fontWeight={700} fontSize={40} fill={S.accent.red} opacity={s > tS ? 1 : 0}>NEVER SEEN</text></svg>
    </div></>} />;
};
export const S7o: React.FC = () => <Tag x={70} y={900} text="THE AI RACE" sub="DATA CENTERS, EVERYWHERE" t={wt(9, "race")} cps={18} color={S.accent.cyan} size={58} />;

// ---------- S8 (L10) / S10 (L12) / S18 (L23): Big Tech's 2026 bill as cash columns ----------
const COLS = (t: number) => [{ logo: "amazon" as const, v: 220, t, ghost: 124 }, { logo: "google" as const, v: 200, t: t + 0.35, ghost: 113 }, { logo: "microsoft" as const, v: 180, t: t + 0.7, ghost: 101 }, { logo: "meta" as const, v: 137, t: t + 1.05, ghost: 77 }];
export const S8: React.FC = () => { const { s } = useSec(); const t0 = wt(10, "Amazon");
  return <Columns cols={COLS(t0)} tilt={[[cut(10), 62], [cut(11), 54]]} zoom={[[cut(10), 0.74], [cut(11), 0.8]]}>
    <div style={{ position: "absolute", left: 960, top: 40, transform: "translateX(-50%)", textAlign: "center", opacity: prog(s, wt(10, "seven"), 0.2) }}>
      <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 120, color: S.accent.green, WebkitTextStroke: "8px #031", paintOrder: "stroke fill", textShadow: `0 0 50px ${S.accent.green}` }}><Counter from={0} to={730} t={wt(10, "seven")} t2={wt(10, "dollars") + 0.2} prefix="$" suffix="B" /></div>
      <div style={{ fontFamily: S.hand, fontWeight: 700, fontSize: 38, color: "#fff", marginTop: -6 }}>about this much, planned for 2026</div></div>
  </Columns>; };
export const S10: React.FC = () => { const { s } = useSec(); const t0 = ls(12);
  return <Columns cols={COLS(-9)} ghostT={wt(12, "last") - 0.2} tilt={[[cut(12), 54], [cut(13), 48]]} zoom={[[cut(12), 0.8], [cut(13), 0.86]]}>
    <Slam t={wt(12, "seventy")} x={960} y={190} text="+77%" color={S.accent.green} size={190} rot={-4} />
    <Label t={wt(12, "last")} x={960} y={300} text="vs. last year" size={52} align="center" />
  </Columns>; };
export const S18: React.FC = () => { const { s } = useSec(); const tR = wt(23, "raised");
  return <Columns cols={COLS(-9)} grow2={tR} tilt={[[cut(23), 52], [cut(24), 46]]} zoom={[[cut(23), 0.78], [cut(24), 0.84]]}>
    <Tag x={70} y={70} text="Q3 EARNINGS" sub="LATE OCTOBER" t={wt(23, "earnings")} cps={18} color={S.accent.gold} size={40} />
    <Slam t={tR + 0.2} x={1400} y={210} text="EVEN HIGHER" color={S.accent.gold} size={100} rot={-6} />
  </Columns>; };

export const S8o: React.FC = () => { const { s } = useSec(); return <div style={{ position: "absolute", left: 70, bottom: 28, fontFamily: S.bold, fontWeight: 800, fontSize: 28, color: "rgba(255,255,255,0.85)", textShadow: "0 2px 6px #000", opacity: prog(s, wt(10, "Amazon") + 1, 0.4) }}>2026 capital-spending plans (approx., from Q3 2026 earnings guidance). Column heights approximate.</div>; };

// ---------- S9 (L11): $2 billion, every single day ----------
export const S9: React.FC = () => {
  const { s, f, fps, fr } = useSec(); const t0 = ls(11), t2 = le(11); const day = Math.max(1, Math.min(365, Math.floor(interpolate(s, [wt(11, "every"), t2], [1, 365], { ...clamp, easing: Easing.in(Easing.quad) }))));
  const flip = (s * (s > wt(11, "every") ? 9 : 2)) % 1;
  return <AbsoluteFill><CardBg tint="#0c1a10" />
    <svg width={1920} height={1080} style={{ position: "absolute" }}><Particles w={1920} h={1080} n={50} color="rgba(118,255,58,0.35)" seed="cal" rise={30} />
      {/* calendar */}
      <g transform="translate(620,560)">
        <rect x={-240} y={-260} width={480} height={520} rx={26} fill="#f6f3ec" stroke={S.ink} strokeWidth={8} />
        <rect x={-240} y={-260} width={480} height={110} rx={26} fill={S.accent.red} stroke={S.ink} strokeWidth={8} />
        <text x={0} y={-185} textAnchor="middle" fontFamily={S.bold} fontWeight={900} fontSize={54} fill="#fff">2026</text>
        <text x={0} y={60} textAnchor="middle" fontFamily={S.bold} fontWeight={900} fontSize={190} fill={S.ink}>{day}</text>
        <text x={0} y={180} textAnchor="middle" fontFamily={S.hand} fontWeight={700} fontSize={46} fill="#777">DAY</text>
        <g transform={`translate(0,-45) scale(1,${Math.cos(flip * Math.PI)})`} opacity={0.9}><rect x={-236} y={0} width={472} height={100} fill="#ece7da" stroke={S.ink} strokeWidth={4} /></g>
        {[-170, -60, 60, 170].map((x) => <rect key={x} x={x - 10} y={-280} width={20} height={56} rx={8} fill="#555" stroke={S.ink} strokeWidth={4} />)}
      </g>
      {/* money stacks pile up: one bundle per day */}
      {Array.from({ length: 18 }, (_, i) => { const tt = t0 + 0.4 + i * 0.28; if (s < tt) return null; const u = Math.min(1, (s - tt) / 0.45); const col = i % 3, row = Math.floor(i / 3);
        const x = 1180 + col * 230, yEnd = 900 - row * 62; const y = interpolate(u, [0, 1], [-120, yEnd], { easing: Easing.in(Easing.quad) });
        return <g key={i} transform={`translate(${x},${y}) rotate(${u < 1 ? (i % 2 ? 8 : -8) * (1 - u) : 0})`}><MoneyStack w={200} n={2} /></g>; })}
    </svg>
    <Slam t={wt(11, "two")} x={1410} y={170} text="$2B / DAY" color={S.accent.green} size={130} rot={-5} />
  </AbsoluteFill>;
};

// ---------- S11 (L13-14): chips, mostly NVIDIA's ----------
export const S11: React.FC = () => {
  const { s, f, fps, fr } = useSec(); const tC = wt(13, "chips"), tN = wt(13, "Nvidia"), tT = wt(14, "tens"), tH = wt(14, "hundreds");
  const sp = f >= fr(ls(13) + 0.15) ? spring({ frame: f - fr(ls(13) + 0.15), fps, config: { damping: 11, stiffness: 110 } }) : 0;
  const grid = prog(s, tH, 0.9); const zoomOut = interpolate(s, [tH - 0.2, tH + 1.2], [1, 0.42], { ...clamp, easing: eIO });
  return <AbsoluteFill><CardBg tint="#0b1f12" />
    <svg width={1920} height={1080} style={{ position: "absolute" }}><Particles w={1920} h={1080} n={60} color="rgba(118,255,58,0.4)" seed="chip" rise={50} /><Shock x={960} y={560} t={tC + 0.05} r={900} /></svg>
    <div style={{ position: "absolute", left: 960, top: 560, transform: `scale(${zoomOut})` }}>
      {grid > 0 && Array.from({ length: 48 }, (_, i) => { const cx = (i % 8) - 3.5, cy = Math.floor(i / 8) - 2.5; if (cx === -0.5 && cy === -0.5) return null; const d = Math.hypot(cx, cy); const p = Math.max(0, Math.min(1, grid * 4 - d * 0.5));
        return p > 0 ? <svg key={i} width={400} height={300} style={{ position: "absolute", left: cx * 420 - 200 + 210, top: cy * 300 - 150 + 150, overflow: "visible", opacity: p, transform: `scale(${p})` }}><g transform="translate(200,150)"><Gpu w={340} glow={0.6} /></g></svg> : null; })}
      {sp > 0 && <div style={{ position: "absolute", left: 0, top: 0, perspective: 1200 }}><div style={{ transform: `rotateY(${(1 - sp) * 540}deg) scale(${0.85 + 0.15 * sp})`, transformStyle: "preserve-3d" }}>
        <svg width={600} height={500} style={{ position: "absolute", left: -300, top: -250, overflow: "visible" }}><g transform="translate(300,250)"><Gpu w={640} glow={1 + 0.3 * Math.sin(s * 6)} /></g></svg></div></div>}
    </div>
    {s > tN && s < tH && <div style={{ position: "absolute", left: 960, top: 200, transform: `translateX(-50%) scale(${prog(s, tN, 0.3, Easing.out(Easing.back(2)))})` }}><Logo n="nvidia" h={110} /></div>}
    {s > tT && s < tH + 0.2 && <div style={{ position: "absolute", left: 1330, top: 640, transform: `rotate(8deg) scale(${prog(s, tT, 0.3, Easing.out(Easing.back(2)))})`, background: "#ffe08a", border: "6px solid #000", borderRadius: 14, padding: "14px 30px", boxShadow: "0 16px 40px rgba(0,0,0,0.6)" }}>
      <div style={{ fontFamily: S.hand, fontWeight: 700, fontSize: 32, color: "#333" }}>ONE CHIP</div><div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 64, color: S.ink }}>$$,$$$</div><div style={{ fontFamily: S.hand, fontWeight: 700, fontSize: 28, color: "#333" }}>tens of thousands</div></div>}
    <Slam t={tH + 0.3} x={960} y={540} text="× HUNDREDS OF THOUSANDS" color={S.accent.green} size={92} rot={-3} />
    <Tag x={70} y={900} text="AI CHIPS" sub="THE MONEY GOES HERE" t={tC} cps={18} color={S.accent.green} size={40} />
  </AbsoluteFill>;
};

// ---------- S12 (L15): hungry for electricity; remember that ----------
export const S12: React.FC = () => {
  const { s } = useSec(); const tE = wt(15, "electricity"), tR = wt(15, "Remember"), fz = s >= tR && s < tR + 1.0;
  const needle = interpolate(s, [tE - 0.4, tE + 0.5], [-70, 66], { ...clamp, easing: Easing.out(Easing.back(1.3)) }) + (s > tE ? Math.sin(s * 40) * 2.5 : 0);
  const M = { x: 1300, y: 300, w: 440, h: 420 };
  return <div style={{ position: "absolute", inset: 0, filter: fz ? "saturate(0.6) contrast(1.05)" : undefined }}>
    <DataHall cam={[{ t: cut(15), x: 900, y: 560, z: 1.18 }, { t: tE, x: 1080, y: 520, z: 1.1 }, { t: tR, x: 1500, y: 510, z: 1.55 }, { t: cut(16), x: 1505, y: 510, z: 1.6 }]} hot={tE - 0.3} over={<>
      <svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>
        {[[520, 360], [430, 640], [1500, 820]].map(([x, y], i) => s > tE + i * 0.15 ? <g key={i} transform={`translate(${x},${y}) scale(${0.7 + 0.1 * Math.sin(s * 20 + i)})`} opacity={0.6 + 0.4 * Math.sin(s * 25 + i)}><Bolt s={0.9} /></g> : null)}
      </svg>
      <div style={{ position: "absolute", left: M.x, top: M.y, width: M.w, height: M.h, borderRadius: 26, background: "linear-gradient(170deg,#1b1f26,#0b0d11)", border: "6px solid #000", boxShadow: "0 30px 60px rgba(0,0,0,0.7)" }}>
        <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 30, color: S.accent.gold, padding: "18px 26px", letterSpacing: 3 }}>⚡ POWER DRAW</div>
        <svg width={440} height={300} style={{ position: "absolute", top: 70 }}><path d="M70,230 A150,150 0 0 1 370,230" stroke="#2a2f3a" strokeWidth={30} fill="none" /><path d="M70,230 A150,150 0 0 1 370,230" stroke="url(#pw)" strokeWidth={30} fill="none" />
          <defs><linearGradient id="pw"><stop offset="0%" stopColor="#76ff3a" /><stop offset="55%" stopColor="#ffc23d" /><stop offset="100%" stopColor="#ff3b30" /></linearGradient></defs>
          <g transform={`translate(220,230) rotate(${needle})`}><path d="M-9,0 L0,-140 L9,0 Z" fill="#fff" stroke="#000" strokeWidth={3} /></g><circle cx={220} cy={230} r={16} fill="#fff" stroke="#000" strokeWidth={4} /></svg>
        <div style={{ position: "absolute", left: 0, bottom: 22, width: "100%", textAlign: "center", fontFamily: S.bold, fontWeight: 900, fontSize: 46, color: s > tE ? S.accent.red : "#8a8", textShadow: s > tE ? `0 0 20px ${S.accent.red}` : undefined }}>{s > tE ? "MAX" : "OK"}</div>
      </div>
      <svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}><RingBox x={M.x} y={M.y} w={M.w} h={M.h} t={tR + 0.05} pad={10} color={S.accent.gold} /></svg>
    </>} />
    <FreezeLook t={tR} t2={tR + 1.0} />
    {fz && <Label t={tR + 0.15} x={960} y={140} text="REMEMBER THIS" size={70} color={S.accent.gold} align="center" />}
    <Tag x={70} y={900} text="HUNGRY FOR POWER" t={wt(15, "hungry")} cps={20} color={S.accent.gold} size={42} />
  </div>;
};

// ---------- S13 (L16): the cloud, where the money should come back ----------
export const S13: React.FC = () => {
  const { s } = useSec(); const tM = wt(16, "money");
  const clouds = [{ x: 420, n: "microsoft" as const, t: wt(16, "Microsoft") }, { x: 960, n: "amazon" as const, t: wt(16, "Amazon") }, { x: 1500, n: "google" as const, t: wt(16, "Google") }];
  return <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 20%, #17305e 0%, #070d22 65%)" }}>
    <svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>
      <Particles w={1920} h={1080} n={40} color="rgba(160,200,255,0.35)" seed="cl" rise={10} />
      {clouds.map((c, i) => { const p = prog(s, c.t, 0.4, Easing.out(Easing.back(1.5))); return <g key={i} transform={`translate(${c.x},300) scale(${p})`} opacity={p}>
        {[[-110, 20, 90], [-30, -30, 120], [80, 0, 100], [150, 40, 70], [-170, 50, 60]].map(([dx, dy, r], k) => <circle key={k} cx={dx} cy={dy} r={r} fill="#e9f1ff" stroke={S.ink} strokeWidth={6} />)}
        {[[-110, 20, 90], [-30, -30, 120], [80, 0, 100], [150, 40, 70], [-170, 50, 60]].map(([dx, dy, r], k) => <circle key={"f" + k} cx={dx} cy={dy} r={r - 3} fill="#e9f1ff" />)}
        <rect x={-210} y={40} width={420} height={70} fill="#e9f1ff" /></g>; })}
      {/* compute beams down to users */}
      {clouds.map((c, i) => Array.from({ length: 4 }, (_, k) => { const tt = c.t + 0.4 + k * 0.18; if (s < tt) return null; const u = ((s - tt) * 0.9) % 1; const x = c.x - 120 + k * 80;
        return <g key={`${i}${k}`}><line x1={x} y1={390} x2={x} y2={830} stroke={S.accent.cyan} strokeWidth={3} strokeDasharray="10 14" strokeDashoffset={-s * 80} opacity={0.6} /><rect x={x - 7} y={390 + u * 440} width={14} height={14} rx={3} fill={S.accent.cyan} /></g>; }))}
      {/* users: laptops */}
      {Array.from({ length: 9 }, (_, i) => <g key={i} transform={`translate(${300 + i * 165},870)`}><rect x={-50} y={-62} width={100} height={64} rx={6} fill="#1b1e26" stroke={S.ink} strokeWidth={5} /><rect x={-42} y={-55} width={84} height={50} rx={3} fill="#2a63d4" opacity={0.8} /><rect x={-66} y={0} width={132} height={14} rx={4} fill="#3a3f4a" stroke={S.ink} strokeWidth={4} /></g>)}
      {/* money coming back up */}
      {Array.from({ length: 10 }, (_, i) => { const tt = tM + i * 0.22; if (s < tt) return null; const u = Math.min(1, (s - tt) / 1.1); const sx = 300 + (i % 9) * 165, tx = clouds[i % 3].x;
        const x = sx + (tx - sx) * u, y = 800 - u * 420 - Math.sin(u * Math.PI) * 120; return u < 1 ? <g key={i} transform={`translate(${x},${y})`}><circle r={24} fill={S.accent.gold} stroke={S.ink} strokeWidth={5} /><text y={10} textAnchor="middle" fontFamily={S.bold} fontWeight={900} fontSize={28} fill={S.ink}>$</text></g> : null; })}
    </svg>
    {clouds.map((c, i) => s > c.t + 0.2 && <div key={i} style={{ position: "absolute", left: c.x, top: 330, transform: "translate(-50%,-50%)", opacity: prog(s, c.t + 0.2, 0.3) }}><Logo n={c.n} h={c.n === "google" ? 54 : c.n === "amazon" ? 96 : 58} dark={false} /></div>)}
    <Tag x={70} y={70} text="THE CLOUD" sub="RENTING OUT THE COMPUTING POWER" t={wt(16, "rent")} cps={22} color={S.accent.cyan} size={40} />
    <Label t={tM + 0.4} x={960} y={140} text="the hoped-for payback" size={48} color={S.accent.gold} align="center" />
  </AbsoluteFill>;
};

// ---------- S14 (L17): that's how NVIDIA got so big ----------
export const S14: React.FC = () => {
  const { s } = useSec(); const t0 = ls(17); const up = prog(s, wt(17, "valuable") - 0.3, 1.2, Easing.out(Easing.cubic));
  return <Stage cam={[{ t: cut(17), x: 960, y: 560, z: 1.0 }, { t: cut(18), x: 1060, y: 540, z: 1.12 }]} pose={[{ t: 0, p: "point" }, { t: wt(17, "valuable"), p: "shrug" }]} expr={[{ t: 0, e: "happy" }, { t: wt(17, "valuable"), e: "laugh" }]}
    screen={<>
      <div style={{ position: "absolute", left: 1180, top: 60 }}><Logo n="nvidia" h={120} /></div>
      <svg width={1484} height={584} style={{ position: "absolute", left: 0, top: 0 }}>
        <polyline points={Array.from({ length: 30 }, (_, i) => `${80 + i * 22},${520 - Math.pow(i / 29, 2.2) * 330 * up - Math.sin(i) * 6}`).join(" ")} fill="none" stroke={S.accent.green} strokeWidth={8} style={{ filter: `drop-shadow(0 0 10px ${S.accent.green})` }} />
        <path d={`M${80 + 29 * 22},${520 - 330 * up} l-30,10 l18,26 Z`} fill={S.accent.green} opacity={up} />
      </svg></>}
    over={<Label t={wt(17, "most")} x={960} y={840} text="one of the most valuable companies on the planet" size={46} color="#fff" align="center" />} />;
};

// ---------- S15 (L18): Max asks: when does this pay off? ----------
export const S15: React.FC = () => {
  const { s } = useSec(); const tQ = wt(18, "question"), tP = wt(18, "pay");
  return <Home cam={[{ t: cut(18), x: 960, y: 520, z: 1.0 }, { t: tQ, x: 1200, y: 480, z: 1.22 }, { t: cut(19), x: 1210, y: 470, z: 1.28 }]}
    pose={[{ t: 0, p: "deskRest" }, { t: wt(18, "asking"), p: "holdLook" }, { t: tQ, p: "shrug", stiff: 200 }]} expr={[{ t: 0, e: "focused" }, { t: tQ, e: "worried" }]}
    tv={<div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", background: "radial-gradient(ellipse, #12233f, #05080f)" }}>
      <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 40, color: "#9fb3d9", letterSpacing: 3 }}>AI SPENDING 2026</div>
      <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 130, color: S.accent.red, textShadow: `0 0 30px ${S.accent.red}` }}>$730B</div>
      <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 54, color: "#fff", opacity: prog(s, tP, 0.3) }}>PAYOFF: <span style={{ color: S.accent.gold }}>???</span></div></div>}
    over={<svg width={1920} height={1080} style={{ position: "absolute", overflow: "visible" }}>{s > tQ && [0, 1, 2].map((i) => <text key={i} x={1640 + i * 60} y={300 - i * 40 + Math.sin(s * 4 + i) * 6} fontFamily={S.hand} fontWeight={700} fontSize={80 - i * 10} fill={S.accent.gold} stroke="#000" strokeWidth={6} paintOrder="stroke" opacity={prog(s, tQ + i * 0.15, 0.2)}>?</text>)}</svg>} />;
};
export const S15o: React.FC = () => <Tag x={70} y={70} text="OCTOBER" sub="INVESTORS START TO WORRY" t={wt(18, "October")} cps={20} color={S.accent.gold} size={40} />;

// ---------- S16 (L19): the bill arrives years before the profits ----------
export const S16: React.FC = () => {
  const { s } = useSec(); const tB = wt(19, "bill"), tP = wt(19, "profits"); const cx = interpolate(s, [tB, tP + 0.2], [520, 1500], { ...clamp, easing: eIO });
  return <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 30%, #1b1430 0%, #07050d 70%)", perspective: 1200 }}>
    <div style={{ position: "absolute", inset: 0, transformOrigin: `${cx}px 600px`, transform: `translate(${960 - cx}px,0)` }}>
      <svg width={3000} height={1080} style={{ position: "absolute", overflow: "visible" }}>
        <path d="M200,760 L2000,760" stroke="#2a2440" strokeWidth={70} strokeLinecap="round" />
        <path d="M200,760 L2000,760" stroke="#fff" strokeWidth={6} strokeDasharray="40 40" opacity={0.4} />
        {["NOW", "2027", "2028", "2029", "2030+"].map((y, i) => <g key={y}><line x1={400 + i * 320} y1={720} x2={400 + i * 320} y2={800} stroke="#9b6bff" strokeWidth={6} /><text x={400 + i * 320} y={860} textAnchor="middle" fontFamily={S.hand} fontWeight={700} fontSize={40} fill="#cbb8ff">{y}</text></g>)}
        <g transform={`translate(420,560) scale(${prog(s, ls(19) + 0.1, 0.4, Easing.out(Easing.back(1.6)))})`}><BillDoc w={190} amount="$730B" title="THE BILL" red={1} /></g>
        <g transform={`translate(1700,600) scale(${prog(s, tP - 0.2, 0.4, Easing.out(Easing.back(1.6)))})`}><MoneyStack w={180} n={6} /><text x={0} y={-200} textAnchor="middle" fontFamily={S.hand} fontWeight={700} fontSize={110} fill={S.accent.gold} stroke="#000" strokeWidth={8} paintOrder="stroke">?</text></g>
      </svg>
      <Label t={tB} x={420} y={330} text="THE BILL: NOW" size={50} color={S.accent.red} align="center" />
      <Label t={tP} x={1700} y={300} text="THE PROFITS: YEARS LATER?" size={50} color={S.accent.green} align="center" />
    </div>
  </AbsoluteFill>;
};

// ---------- S17 (L20-22): the Nasdaq climbs to a record, then wobbles ----------
export const S17: React.FC = () => {
  const { s } = useSec(); const t6 = wt(21, "October"), tW = wt(22, "wobbling");
  return <LineChart data={NASDAQ} title="NASDAQ" sub="(illustrative path)" dates={["Sep 2", "Oct 6", "Oct 31"]} reach={[[cut(20), 0], [le(20), NI("Oct 6") - 2], [t6 + 0.3, NI("Oct 6")], [tW - 0.2, NI("Oct 6") + 3], [le(22), NI("Oct 31")]]}
    cam={[[cut(20), 1.05, 8], [t6, 1.25, NI("Oct 6"), -60], [le(22), 1.2, 28, -20]]} color={S.accent.cyan}
    marks={[{ i: NI("Oct 6"), t: t6 + 0.3, label: "ALL-TIME HIGH", color: S.accent.green, ring: true, up: true }]} />;
};
export const S17o: React.FC = () => <Tag x={70} y={900} text="OCT 6" sub="NASDAQ RECORD" t={wt(21, "October")} cps={18} color={S.accent.green} size={40} />;

// ---------- S19 (L24): Max gulps; the next shock is about votes ----------
export const S19: React.FC = () => {
  const { s } = useSec(); const tG = wt(24, "gulped"), tV = wt(24, "votes");
  return <Home cam={[{ t: cut(24), x: 1500, y: 470, z: 1.7 }, { t: tG + 0.4, x: 1490, y: 460, z: 1.85 }, { t: tV - 0.6, x: 1000, y: 470, z: 1.15 }, { t: cut(25), x: 900, y: 420, z: 1.35 }]} shake={[{ t: tG, amp: 8 }]}
    pose={[{ t: 0, p: "holdLook" }, { t: tG, p: "recoil", stiff: 250 }, { t: tG + 0.8, p: "deskRest" }, { t: tV, p: "point" }]} expr={[{ t: 0, e: "worried" }, { t: tG, e: "shock" }, { t: tV, e: "focused" }]} sweat={tG}
    tv={<div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", background: s > tV - 0.2 ? "radial-gradient(ellipse,#1a2c6b,#060a1d)" : "radial-gradient(ellipse,#2a0b0b,#090303)" }}>
      {s > tV - 0.2 ? <svg width={500} height={420} style={{ overflow: "visible" }}><g transform="translate(250,250) scale(1.4)"><Ballot /></g></svg>
        : <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 76, color: S.accent.red, textAlign: "center" }}>SPENDING<br />↑↑↑</div>}</div>}
    tvGlow={s > tV - 0.2 ? "80,120,255" : "255,60,40"} />;
};
