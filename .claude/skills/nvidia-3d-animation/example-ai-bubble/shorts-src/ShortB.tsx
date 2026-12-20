// Trailer Short B (family WHY): "ONE ELECTION. $2 TRILLION GONE". Voice = the clock, cuts/events from plan.json (cue B0).
import React from "react";
import { AbsoluteFill, Freeze, interpolate } from "remotion";
import { clamp, prog, S, useSec } from "../../styles/stickstory/core";
import { BillDoc, Bolt, BOARD } from "../ai-bubble-nov-2026/Kit";
import { NASDAQ } from "../ai-bubble-nov-2026/Charts";
import { Bust, Chip, CountUp, CutFlash, Dark, HookBar, lerp, EndCard, LoopBack, Note, P, plan, Scene, useSp, VBg, VChart, Vignette, VSlam, VStamp } from "./VKit";

const PL = plan("b"); const C = PL.cuts; const E = PL.events; export const DUR_B = PL.dur;
const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>{children}</svg>;
const nq = NASDAQ.map((p) => p.v); const I4 = NASDAQ.findIndex((p) => p.d === "Nov 4"), I5 = NASDAQ.findIndex((p) => p.d === "Nov 5"), I0 = NASDAQ.findIndex((p) => p.d === "Oct 6");
const HOOK = <>ONE ELECTION.<br />$2 TRILLION GONE</>;

/** kitchen fridge with the power bill pinned by a magnet; amount ticks up */
const Fridge: React.FC<{ t0: number; t1: number }> = ({ t0, t1 }) => {
  const { s } = useSec(); const amt = Math.round(interpolate(s, [t0, t1], [142, 219], { ...clamp }));
  return <>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, #2a2f38 0%, #0b0d11 80%)" }} />
    <div style={{ position: "absolute", left: 110, top: 500, width: 780, height: 960, borderRadius: 44, background: "linear-gradient(100deg,#f2f4f6 0%,#d9dde2 60%,#c3c8cf 100%)", border: "8px solid #0d0f12", boxShadow: "0 40px 90px rgba(0,0,0,0.7), inset -30px 0 60px rgba(0,0,0,0.12)" }}>
      <div style={{ position: "absolute", left: 0, top: 300, width: "100%", height: 8, background: "#9aa1aa" }} />
      <div style={{ position: "absolute", left: 40, top: 70, width: 28, height: 190, borderRadius: 14, background: "linear-gradient(#e9edf2,#8c949e)", boxShadow: "2px 4px 8px rgba(0,0,0,0.35)" }} />
      <div style={{ position: "absolute", left: 40, top: 360, width: 28, height: 260, borderRadius: 14, background: "linear-gradient(#e9edf2,#8c949e)", boxShadow: "2px 4px 8px rgba(0,0,0,0.35)" }} />
    </div>
    <Svg>
      <circle cx={200} cy={580} r={34} fill={P.red} stroke={P.ink} strokeWidth={6} /><circle cx={770} cy={620} r={30} fill={P.gold} stroke={P.ink} strokeWidth={6} /><rect x={720} y={1370} width={90} height={50} rx={12} fill={P.cyan} stroke={P.ink} strokeWidth={6} />
      <g transform={`translate(500,${940}) rotate(${-3 + Math.sin(s * 2) * 0.6})`}><BillDoc w={560} amount={`$${amt}`} red={amt > 175 ? 1 : 0} title="EXAMPLE BILL" /></g>
      <circle cx={240} cy={590} r={34} fill={P.green} stroke={P.ink} strokeWidth={7} /><circle cx={230} cy={580} r={10} fill="#fff" opacity={0.7} />
    </Svg>
  </>;
};
const Payoff: React.FC = () => <>
  <Fridge t0={0} t1={2.4} />
  <CountUp t0={0} t1={0.35} from={2.0} to={2.0} dec={1} prefix="−$" suffix="T" x={500} y={1330} size={170} color={P.red} />
</>;

/** row of small houses; lit = 0..1 window light */
const Houses: React.FC<{ y: number; lit: number; t: number }> = ({ y, lit, t }) => {
  const { s } = useSec();
  return <Svg>{Array.from({ length: 5 }, (_, i) => { const x = 110 + i * 180; const g = prog(s, t + i * 0.08, 0.4); const hh = 150 + (i % 2) * 30;
    return <g key={i} transform={`translate(${x},${y + (1 - g) * 120})`} opacity={g}>
      <path d={`M-70,0 L-70,${-hh} L0,${-hh - 70} L70,${-hh} L70,0 Z`} fill={["#3a4660", "#4a3d5c", "#35524a", "#5a4636", "#3d4a66"][i]} stroke={P.ink} strokeWidth={6} />
      <rect x={-40} y={-hh + 30} width={34} height={34} fill={`rgba(255,210,120,${0.15 + 0.85 * lit})`} stroke={P.ink} strokeWidth={4} />
      <rect x={8} y={-hh + 30} width={34} height={34} fill={`rgba(255,210,120,${0.15 + 0.85 * lit})`} stroke={P.ink} strokeWidth={4} />
      <rect x={-18} y={-60} width={36} height={60} fill="#2a1d14" stroke={P.ink} strokeWidth={4} />
    </g>; })}</Svg>;
};

export const ShortB: React.FC = () => {
  const { s } = useSec();
  return <AbsoluteFill style={{ background: "#05070b" }}>
    {/* 1 HOOK / payoff (frame 0): the power bill on the fridge, -$2T */}
    <Scene a={0} b={C[1]} push={0.015}><Payoff /></Scene>

    {/* 2 "The reason is your power bill." */}
    <Scene a={C[1]} b={C[2]} push={0.03}>
      <Fridge t0={-1} t1={0} />
      <AbsoluteFill style={{ background: "rgba(0,0,0,0.45)" }} />
      <Svg><g transform={`translate(510,${950}) scale(${lerp(s, [C[1], C[1] + 0.5], [1, 1.4])})`}><BillDoc w={560} amount="$219" red={1} title="EXAMPLE BILL" /></g>
        {s > E.ringbill && <ellipse cx={629} cy={1273} rx={233} ry={101} fill="none" stroke={P.gold} strokeWidth={12} strokeDasharray={1500} strokeDashoffset={1500 * (1 - prog(s, E.ringbill, 0.35))} />}
        <g transform={`translate(200,${1380}) scale(${useSp(E.ringbill)})`}><Bolt s={1.6} /></g></Svg>
      <Chip t={C[1] + 0.1} x={540} y={250} center text="YOUR POWER BILL" color={P.gold} size={66} />
      <Note t={C[1] + 0.1} y={1452} text="Sources: NPR / FT" />
    </Scene>

    {/* 3 "On November third, Democrats won control of both houses of Congress." */}
    <Scene a={C[2]} b={C[3]} push={0.015}>
      <VBg n="bg_capitol.jpg" fx={0.5} zoom={1.05} blur={1.5} bright={0.6} sat={0.85} grade="linear-gradient(rgba(10,10,40,0.25), rgba(5,5,20,0.55))" />
      <DateCard t={C[2]} dow="TUE" mon="NOV" day="3" color={P.cyan} />
      <Chip t={E.nov3 + 0.9} x={540} y={700} center text="DEMOCRATS WIN" color="#fff" size={70} />
      <Chip t={E.house} x={540} y={1060} center text="HOUSE ✓" color={P.cyan} size={78} />
      <Chip t={E.senate} x={540} y={1240} center text="SENATE ✓" color={P.cyan} size={78} />
    </Scene>

    {/* 4 data centers eat power; towns blame them for rising bills */}
    <Scene a={C[3]} b={C[4]} push={0.012}>
      <VBg n="bg_datahall.jpg" fx={0.5} zoom={0.75} dy={-420} bright={lerp(s, [E.power, E.power + 1], [0.7, 1.15])} />
      <AbsoluteFill style={{ background: "linear-gradient(rgba(0,0,0,0) 45%, #05070b 62%)" }} />
      <Chip t={C[3] + 0.1} x={540} y={230} center text="DATA CENTERS" color={P.cyan} size={66} />
      <Svg>{s > E.power && Array.from({ length: 10 }, (_, i) => { const u = ((s - E.power) * 0.7 + i / 10) % 1; const x0 = 110 + (i % 5) * 180;
        return <g key={i} transform={`translate(${x0 + (540 - x0) * u},${1180 - 520 * u}) scale(${0.5 - 0.25 * u})`} opacity={Math.sin(u * Math.PI)}><Bolt s={1} /></g>; })}
        {Array.from({ length: 5 }, (_, i) => <path key={i} d={`M${110 + i * 180},1180 Q${(110 + i * 180 + 540) / 2},1000 540,700`} stroke="rgba(255,194,61,0.35)" strokeWidth={4} fill="none" strokeDasharray="10 12" />)}</Svg>
      <Houses y={1400} lit={lerp(s, [E.power, E.power + 1.2], [1, 0.25])} t={C[3] + 0.1} />
      <Chip t={E.towns} x={540} y={900} center text="MANY TOWNS" color="#fff" size={62} out={E.bills - 0.1} />
      <Svg>{[0, 2, 4].map((i, k) => <g key={i} transform={`translate(${110 + i * 180},${1110}) scale(${useSpB(E.bills + k * 0.1)})`}><BillDoc w={110} amount="↑" red={1} title="BILL" /></g>)}</Svg>
      <Chip t={E.bills} x={540} y={900} center text="RISING BILLS" color={P.red} size={60} />
    </Scene>

    {/* 5 investors did the math */}
    <Scene a={C[4]} b={C[5]} push={0.01}>
      <Dark tint="#0c1a14" />
      <Chip t={C[4] + 0.1} x={540} y={240} center text="INVESTORS DID THE MATH" color={P.gold} size={62} />
      <div style={{ position: "absolute", left: 90, top: 380, width: 800, height: 760, borderRadius: 30, background: "linear-gradient(160deg,#173327,#0c1d16)", border: "12px solid #5a3e24", boxShadow: "0 30px 70px rgba(0,0,0,0.7)" }} />
      <HandIn t={C[4] + 0.15} out={E.rules - 0.1} y={560} text="SO WHEN THEY WON…" />
      <MathLine t={E.rules} y={450} text="+ MORE RULES" />
      <MathLine t={E.slower} y={620} text="− SLOWER BUILDING" />
      <MathLine t={E.fewer} y={790} text="− FEWER CHIPS SOLD" />
      <div style={{ position: "absolute", left: 130, top: 975, width: 680 * prog(s, E.sell - 0.3, 0.3), height: 8, background: "#f2f2e8", borderRadius: 4 }} />
      <VStamp t={E.sell} y={1060} text="= SELL" color={P.red} size={110} rot={-6} />
      <Svg>{[{ x: 230, i: 3 }, { x: 520, i: 2 }, { x: 810, i: 0 }].map((m, k) =>
        <Bust key={k} id={`b5i${k}`} L={BOARD(m.i)} x={m.x} y={1270} R={62} pose={[{ t: 0, p: "idle" }, { t: E.sell, p: k === 1 ? "headGrab" : "recoil" }]} expr={[{ t: 0, e: "focused" }, { t: E.sell, e: "shock" }]} clipY={1395} rim="#6fe39a" />)}</Svg>
    </Scene>

    {/* 6 Nov 5: the slide turns into a rout; Nasdaq -5%+ in one day */}
    <Scene a={C[5]} b={C[6]} push={0.015}>
      <VBg n="bg_trading.jpg" fx={0.5} zoom={1.05} blur={2} bright={0.55} />
      <AbsoluteFill style={{ background: `rgba(255,30,30,${s > E.rout ? 0.1 + 0.08 * Math.sin((s - E.rout) * 9) : 0})` }} />
      <DateCard t={E.nov5} dow="THU" mon="NOV" day="5" color={P.red} y={200} />
      <VChart data={nq.slice(I0, I5 + 6)} reach={[[C[5], 0], [E.rout - 0.4, I4 - I0], [E.rout + 0.2, I5 - I0]]} x={50} y={540} w={870} h={700} lo={84} hi={102} title="NASDAQ · ILLUSTRATIVE" color={P.red} mark={{ i: I5 - I0, t: E.rout + 0.2, color: P.gold }} />
      <VStamp t={E.rout} x={700} y={700} text="ROUT" color={P.red} size={100} rot={8} />
      <VSlam t={E.pct} x={380} y={1060} text="−5%+" color={P.red} size={190} />
      <Chip t={E.pct + 1.1} x={540} y={1300} center text="IN ONE DAY" color={P.gold} size={60} />
    </Scene>

    {/* 7 between $2T and $2.5T wiped out */}
    <Scene a={C[6]} b={C[7]} push={0.012}>
      <VBg n="bg_trading.jpg" fx={0.3} zoom={1.1} blur={8} bright={0.35} />
      <CountUp t0={C[6] + 0.1} t1={E.r1 + 0.3} from={0} to={2} prefix="−$" suffix="T" y={500} size={220} color={P.red} />
      <CountUp t0={E.r2 - 0.3} t1={E.r2 + 0.4} from={2} to={2.5} dec={1} prefix="TO −$" suffix="T" y={760} size={130} color={P.red} />
      <div style={{ position: "absolute", left: 110, top: 930, width: 800, height: 40, borderRadius: 20, background: "rgba(255,255,255,0.12)" }}>
        <div style={{ width: `${80 * prog(s, C[6] + 0.1, 1.2) + 20 * prog(s, E.r2 - 0.3, 0.7)}%`, height: "100%", borderRadius: 20, background: `linear-gradient(90deg, ${P.red}, #ff7a5a)`, boxShadow: `0 0 30px ${P.red}` }} /></div>
      <VStamp t={E.wiped} x={490} y={1170} text="WIPED OUT" color={P.red} size={104} />
      <Note t={C[6] + 0.3} y={1350} text="Sources: NPR / FT · Nov 5" />
    </Scene>

    {/* 8 close: a week later, the same market lost its most famous CEO (empty stage, spotlight snaps off) */}
    <Scene a={C[7]} b={PL.dur + 1} push={0.02}>
      <VBg n="plate_AbPlateStage.png" ar={3840 / 2240} fx={0.76} zoom={1} bright={s > E.ceo ? 0.25 : 0.6} />
      {s < E.ceo && <div style={{ position: "absolute", left: 140, top: 100, width: 800, height: 1400, background: "linear-gradient(rgba(255,250,230,0.38), rgba(255,250,230,0) 88%)", clipPath: "polygon(40% 0, 60% 0, 100% 100%, 0 100%)", mixBlendMode: "screen", filter: "blur(12px)" }} />}
      <Svg><path d="M380,1200 L700,1200 L670,1470 L410,1470 Z" fill="#0c0f0d" stroke="#000" strokeWidth={7} /><rect x={370} y={1186} width={340} height={26} rx={7} fill="#1b201d" stroke="#000" strokeWidth={5} />
        <rect x={412} y={1240} width={256} height={7} fill={P.green} opacity={s > E.ceo ? 0.2 : 0.85} /></Svg>
      <Chip t={C[7] + 0.05} x={540} y={240} center text="A WEEK LATER" color={P.gold} size={66} />
      <VSlam t={E.ceo - 1.3} y={600} text={<>LOST ITS MOST<br />FAMOUS CEO</>} color="#fff" size={92} rot={0} />
    </Scene>

    <CutFlash t={C[1]} /><CutFlash t={C[5]} max={0.35} /><CutFlash t={E.ceo} d={0.15} max={0.25} />
    <HookBar subject="THE ELECTION" hook={HOOK} out={C[1]} color={P.red} size={80} />
    <Vignette o={0.35} />
    <EndCard t={E.card} dur={PL.dur} />
    <LoopBack dur={PL.dur}><Freeze frame={0}><AbsoluteFill style={{ background: "#05070b" }}><Payoff /><HookBar subject="THE ELECTION" hook={HOOK} out={C[1]} color={P.red} size={80} /><Vignette o={0.35} /></AbsoluteFill></Freeze></LoopBack>
  </AbsoluteFill>;
};
const useSpB = (t: number) => useSp(t);

const DateCard: React.FC<{ t: number; dow: string; mon: string; day: string; color: string; y?: number }> = ({ t, dow, mon, day, color, y = 230 }) => {
  const { s } = useSec(); const sp = useSp(t); if (s < t) return null;
  return <div style={{ position: "absolute", left: 360, top: y, width: 360, borderRadius: 26, overflow: "hidden", background: "#f6f3ec", border: "5px solid #111", boxShadow: "0 20px 50px rgba(0,0,0,0.6)", transform: `rotateX(${(1 - sp) * -80}deg)`, transformOrigin: "50% 0" }}>
    <div style={{ background: color, color: "#071006", fontFamily: S.bold, fontWeight: 900, fontSize: 56, textAlign: "center", padding: "6px 0", letterSpacing: 3 }}>{dow} · {mon}</div>
    <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 170, textAlign: "center", color: P.ink, lineHeight: 1.05 }}>{day}</div>
  </div>;
};
const MathLine: React.FC<{ t: number; y: number; text: string }> = ({ t, y, text }) => {
  const { s } = useSec(); if (s < t) return null; const n = Math.ceil((s - t) * 30);
  return <div style={{ position: "absolute", left: 130, top: y, fontFamily: S.hand, fontWeight: 700, fontSize: 72, color: "#f2f2e8", whiteSpace: "nowrap", textShadow: "0 0 6px rgba(255,255,255,0.3)" }}>{text.slice(0, n)}</div>;
};
const HandIn: React.FC<{ t: number; out: number; y: number; text: string }> = ({ t, out, y, text }) => {
  const { s } = useSec(); if (s < t || s > out) return null; const n = Math.ceil((s - t) * 22);
  return <div style={{ position: "absolute", left: 0, width: 1080, textAlign: "center", top: y, fontFamily: S.hand, fontWeight: 700, fontSize: 80, color: "#f2f2e8" }}>{text.slice(0, n)}</div>;
};
