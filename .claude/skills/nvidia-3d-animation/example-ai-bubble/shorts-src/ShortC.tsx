// Trailer Short C (family HOW): "$2 BILLION. EVERY DAY." Voice = the clock, cuts/events from plan.json (cue A1).
import React from "react";
import { AbsoluteFill, Freeze, Img, interpolate } from "remotion";
import { clamp, prog, S, useSec } from "../../styles/stickstory/core";
import { Gpu, MoneyStack } from "../ai-bubble-nov-2026/Kit";
import { Chip, CountUp, CutFlash, Dark, HookBar, img, lerp, EndCard, LoopBack, Note, P, plan, Scene, useSp, VBg, Vignette, VSlam, VStamp } from "./VKit";

const PL = plan("c"); const C = PL.cuts; const E = PL.events; export const DUR_C = PL.dur;
const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>{children}</svg>;
const HOOK = <>$2 BILLION.<br />EVERY DAY.</>;
const MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"];
const dateOf = (d: number) => { const ml = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; let m = 0; while (d > ml[m]) { d -= ml[m]; m = (m + 1) % 12; } return [MON[m], d] as const; };

/** tear-off calendar: one page at a time, a new day every `per` s, each adding a brick of cash to a growing pile */
const Calendar: React.FC<{ t0: number; per?: number; y?: number }> = ({ t0, per = 0.32, y = 640 }) => {
  const { s } = useSec(); const k = Math.max(0, Math.floor((s - t0) / per)); const u = s < t0 ? 0 : ((s - t0) / per) % 1;
  const [m, d] = dateOf(k + 1);
  const Page: React.FC<{ mm: string; dd: number }> = ({ mm, dd }) => <div style={{ position: "absolute", inset: 0, borderRadius: 24, overflow: "hidden", background: "#f6f3ec", border: "6px solid #111" }}>
    <div style={{ background: P.green, color: "#071006", fontFamily: S.bold, fontWeight: 900, fontSize: 64, textAlign: "center", padding: "8px 0", letterSpacing: 4 }}>{mm}</div>
    <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 230, textAlign: "center", color: P.ink, lineHeight: 1.1 }}>{dd}</div></div>;
  const pile = Math.min(14, k + 4);
  // fix round 1: ONE page at a time. Each new day is a hard cut with a small punch; no flying semi-transparent page.
  const punch = s >= t0 ? 1 + 0.05 * Math.exp(-u * per * 18) : 1;
  return <>
    <Svg>{Array.from({ length: pile }, (_, i) => <g key={i} transform={`translate(${540 + ((i * 97) % 5 - 2) * 70},${1440 - Math.floor(i / 5) * 42}) rotate(${((i * 37) % 9) - 4})`}><MoneyStack w={210} n={2} /></g>)}
      {/* the day's brick of cash drops onto the pile BELOW the PLANNED / DAY label, so nothing ever crosses it */}
      {s >= t0 && <g transform={`translate(${540 + 40 * u},${1350 + 90 * u * u}) rotate(${u * 18})`}><MoneyStack w={210} n={2} /></g>}</Svg>
    <div style={{ position: "absolute", left: 300, top: y, width: 480, height: 430, transform: `scale(${punch})` }}>
      <Page mm={m} dd={d} />
      <div style={{ position: "absolute", left: 40, top: -30, width: 400, height: 40, display: "flex", justifyContent: "space-around" }}>{[0, 1, 2, 3].map((i) => <div key={i} style={{ width: 26, height: 52, borderRadius: 13, background: "#9aa1aa", border: "4px solid #111" }} />)}</div>
    </div>
  </>;
};
const Payoff: React.FC = () => <>
  <Dark tint="#10261a" />
  <Calendar t0={0.0} y={640} />
  <CountUp t0={0.2} t1={2.9} from={0} to={2000000000} prefix="$" y={1200} size={80} color={P.green} label="PLANNED / DAY" />
</>;

const LOGOS: { n: string; h: number; ev: string; name: string }[] = [
  { n: "logo_amazon_ondark.png", h: 110, ev: "amazon", name: "AMAZON" }, { n: "logo_google_g.svg", h: 100, ev: "alphabet", name: "ALPHABET" },
  { n: "logo_microsoft_ondark.png", h: 60, ev: "microsoft", name: "MICROSOFT" }, { n: "logo_meta_ondark.png", h: 52, ev: "meta", name: "META" }];
const PileCard: React.FC<{ i: number; x: number; y: number }> = ({ i, x, y }) => {
  const { s } = useSec(); const L = LOGOS[i]; const t = E[L.ev]; const sp = useSp(t); if (s < t - 0.02) return null; const g = prog(s, t, 1.2);
  return <div style={{ position: "absolute", left: x - 200, top: y, width: 400, height: 340, borderRadius: 28, background: "rgba(8,14,10,0.9)", border: `4px solid ${P.green}88`, transform: `scale(${0.6 + 0.4 * sp})`, opacity: Math.min(1, sp * 1.5) }}>
    <div style={{ position: "absolute", left: 0, top: 24, width: "100%", display: "flex", justifyContent: "center" }}><Img src={img(L.n)} style={{ height: L.h, width: "auto" }} /></div>
    <div style={{ position: "absolute", left: 0, top: 150, width: "100%", textAlign: "center", fontFamily: S.bold, fontWeight: 900, fontSize: 52, color: "#fff" }}>{L.name}</div>
    <svg width={400} height={340} style={{ position: "absolute", left: 0, top: 0 }}>{[0, 1, 2].map((k) => <g key={k} transform={`translate(${100 + k * 100},310)`}><MoneyStack w={90} n={1 + Math.round(g * 4)} /></g>)}</svg>
  </div>;
};

export const ShortC: React.FC = () => {
  const { s } = useSec(); const spBill = useSp(E.bill), spProfit = useSp(E.profit);
  return <AbsoluteFill style={{ background: "#05070b" }}>
    {/* 1 HOOK / payoff (frame 0): calendar pages fly off, each dropping a brick of cash */}
    <Scene a={0} b={C[1]} push={0.04}><Payoff /></Scene>

    {/* 2 Amazon, Alphabet, Microsoft, Meta -> about $730B this year */}
    <Scene a={C[1]} b={C[2]} push={0.012}>
      <Dark tint="#0f2416" />
      <Chip t={C[1] + 0.05} x={540} y={200} center text="BIG TECH · 2026" color={P.green} size={58} />
      <CountUp t0={E.c730a} t1={E.c730b} from={0} to={730} prefix="~$" suffix="B" y={390} size={170} color={P.gold} />
      <Chip t={E.year} x={540} y={500} center text="THIS YEAR ALONE" color="#fff" size={58} />
      <PileCard i={0} x={280} y={615} /><PileCard i={1} x={710} y={615} /><PileCard i={2} x={280} y={975} /><PileCard i={3} x={710} y={975} />
      <Note t={C[1] + 0.3} y={1350} text="Q3 guidance: AI Weekly, Averin, Tech Insider" size={52} />
    </Scene>

    {/* 3 $2B every single day for a whole year: 365-day grid fills */}
    <Scene a={C[2]} b={C[3]} push={0.012}>
      <Dark tint="#0f2416" />
      <Chip t={C[2] + 0.05} x={540} y={200} center text="TO PICTURE THAT" color="#fff" size={58} />
      <VSlam t={C[2] + 1.9} y={420} text="$2B / DAY" color={P.green} size={150} rot={-2} />
      <Svg>{Array.from({ length: 365 }, (_, i) => { const c = i % 19, r = Math.floor(i / 19); const on = s >= C[2] + 0.4 + (i / 365) * (E.dayb - C[2] - 0.4);
        return <rect key={i} x={70 + c * 45} y={580 + r * 34} width={40} height={27} rx={5} fill={on ? P.green : "rgba(255,255,255,0.08)"} opacity={on ? 0.95 : 1} style={on ? { filter: `drop-shadow(0 0 4px ${P.green})` } : undefined} />; })}</Svg>
      <CountUp t0={C[2] + 0.4} t1={E.dayb} from={1} to={365} prefix="DAY " y={1340} size={120} color={P.gold} />
    </Scene>

    {/* 4 up roughly 77% from last year */}
    <Scene a={C[3]} b={C[4]} push={0.015}>
      <Dark tint="#0f2416" />
      <VSlam t={E.pct} y={360} text="+77%" color={P.green} size={200} />
      <Svg>{[{ x: 330, v: 1, lab: "2025", c: "#7f8a96", t: C[3] + 0.05 }, { x: 750, v: 1.77, lab: "2026", c: P.green, t: E.pct - 0.25 }].map((b, i) => { const g = prog(s, b.t, 0.7); const h = 430 * b.v * g;
        return <g key={i}><rect x={b.x - 130} y={1320 - h} width={260} height={h} rx={14} fill={b.c} stroke={P.ink} strokeWidth={6} style={{ filter: i ? `drop-shadow(0 0 20px ${P.green})` : undefined }} />
          <text x={b.x} y={1400} textAnchor="middle" fontFamily={S.bold} fontWeight={900} fontSize={64} fill="#fff">{b.lab}</text></g>; })}</Svg>
      <Chip t={E.pct + 0.6} x={540} y={520} center text="ROUGHLY" color="#fff" size={56} />
    </Scene>

    {/* 5 the money buys one thing: chips. Mostly NVIDIA chips. */}
    <Scene a={C[4]} b={C[5]} push={0.015}>
      <Dark tint="#0d1a0d" />
      <Chip t={C[4] + 0.6} x={540} y={220} center text="IT BUYS ONE THING" color="#fff" size={58} />
      <Svg>
        <g opacity={1 - prog(s, E.chips - 0.1, 0.4)}>{Array.from({ length: 12 }, (_, i) => <g key={i} transform={`translate(${260 + (i % 4) * 185},${1380 - Math.floor(i / 4) * 150})`}><MoneyStack w={230} n={5} /></g>)}</g>
        {Array.from({ length: 5 }, (_, i) => { const g = prog(s, E.chips - 0.05 + i * 0.12, 0.35); return g > 0 ? <g key={i} transform={`translate(540,${1270 - i * 112 - (1 - g) * 200})`} opacity={g}><Gpu w={380} label="AI GPU" /></g> : null; })}
      </Svg>
      <VSlam t={E.chips} x={540} y={420} text="CHIPS" color={P.green} size={170} />
      {s >= E.nvidia && <div style={{ position: "absolute", left: 0, width: 1080, top: 540, display: "flex", justifyContent: "center", opacity: prog(s, E.nvidia, 0.25) }}><Img src={img("logo_nvidia_ondark.png")} style={{ height: 150, width: "auto" }} /></div>}
    </Scene>

    {/* 6 each chip: tens of thousands of dollars; a big data center needs hundreds of thousands */}
    <Scene a={C[5]} b={C[6]} push={0.012}>
      <VBg n="bg_datahall.jpg" zoom={1} blur={3} bright={lerp(s, [E.many - 1.2, E.many - 0.4], [0.35, 0.6])} />
      <Svg><g transform={`translate(540,${lerp(s, [E.many - 1.15, E.many - 0.55], [700, 400])}) scale(${lerp(s, [E.many - 1.15, E.many - 0.55], [1, 0.55])})`}><Gpu w={640} label="AI CHIP" /></g>
        {s >= E.many - 0.95 && Array.from({ length: 60 }, (_, i) => { const c = i % 6, r = Math.floor(i / 6); const g = prog(s, E.many - 0.95 + i * 0.03, 0.25);
          return <g key={i} transform={`translate(${140 + c * 140},${640 + r * 78}) scale(${g})`}><Gpu w={130} label="" /></g>; })}</Svg>
      <Chip t={E.tag} x={510} y={1010} center text="TENS OF THOUSANDS OF $" color={P.gold} size={50} out={E.many - 1.1} />
      <VSlam t={E.many + 0.3} y={265} text="× 100,000s" color={P.gold} size={130} rot={0} />
    </Scene>

    {/* 7 close: the bill arrives years before the profits; that gap cracked in November */}
    <Scene a={C[6]} b={PL.dur + 1} push={0.015}>
      <Dark tint="#1a1012" />
      <Svg>
        <line x1={120} y1={1050} x2={900} y2={1050} stroke="rgba(255,255,255,0.3)" strokeWidth={8} strokeLinecap="round" />
        {s >= E.bill && <g transform={`translate(220,1050) scale(${spBill})`}><circle r={40} fill={P.red} stroke={P.ink} strokeWidth={7} /></g>}
        {s >= E.profit && <g transform={`translate(800,1050) scale(${spProfit})`}><circle r={40} fill={P.green} stroke={P.ink} strokeWidth={7} /></g>}
        {s >= E.profit && <path d={`M270,1050 L${270 + 480 * prog(s, E.profit, 0.6)},1050`} stroke={P.gold} strokeWidth={10} strokeDasharray="22 18" />}
        {s >= E.crack && <path d="M520,790 L485,910 L550,990 L495,1100 L560,1210 L510,1320" stroke={P.red} strokeWidth={14} fill="none" strokeLinejoin="bevel" strokeDasharray={800} strokeDashoffset={800 * (1 - prog(s, E.crack, 0.25))} style={{ filter: `drop-shadow(0 0 12px ${P.red})` }} />}
      </Svg>
      <Chip t={E.bill} x={220} y={890} center text="BILL" color={P.red} size={60} />
      <Chip t={E.profit} x={750} y={890} center text="PROFIT" color={P.green} size={56} />
      <Chip t={E.profit + 0.3} x={520} y={1130} center text="YEARS" color={P.gold} size={60} />
      <Chip t={C[6] + 0.1} x={540} y={300} center text="NOW" color="#fff" size={58} out={E.crack - 0.1} />
      <VStamp t={E.crack} y={540} text="CRACKED" color={P.red} size={120} rot={-6} />
      <Chip t={E.crack + 0.4} x={520} y={1330} center text="NOVEMBER 2026" color={P.red} size={60} />
    </Scene>

    <CutFlash t={C[1]} /><CutFlash t={C[4]} max={0.3} /><CutFlash t={E.crack} d={0.18} max={0.3} color="255,80,60" />
    <HookBar subject="BIG TECH" hook={HOOK} out={C[1]} />
    <Vignette o={0.35} />
    <EndCard t={E.card} dur={PL.dur} />
    <LoopBack dur={PL.dur}><Freeze frame={0}><AbsoluteFill style={{ background: "#05070b" }}><Payoff /><HookBar subject="BIG TECH" hook={HOOK} out={C[1]} /><Vignette o={0.35} /></AbsoluteFill></Freeze></LoopBack>
  </AbsoluteFill>;
};
