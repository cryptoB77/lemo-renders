// Trailer Short A (family WHAT): "NVIDIA CEO: OUT, THEN BACK". Voice = the clock (words.json), cuts on cue C0 hits (plan.json).
import React from "react";
import { AbsoluteFill, Freeze, Img, interpolate } from "remotion";
import { clamp, prog, S, useSec } from "../../styles/stickstory/core";
import { BOARD, JENSEN, MoneyStack } from "../ai-bubble-nov-2026/Kit";
import { NVDA } from "../ai-bubble-nov-2026/Charts";
import { Bust, Chip, CountUp, CutFlash, Dark, Door, HookBar, img, lerp, EndCard, LoopBack, Note, P, plan, Scene, useSp, VBg, VChart, Vignette, VSlam, VStamp } from "./VKit";

const PL = plan("a"); const C = PL.cuts; const E = PL.events; export const DUR_A = PL.dur;
const nv = NVDA.map((p) => p.v); const I12 = NVDA.findIndex((p) => p.d === "Nov 12"); const I20 = NVDA.findIndex((p) => p.d === "Nov 20"), I23 = NVDA.findIndex((p) => p.d === "Nov 23");
const Logo: React.FC<{ x: number; y: number; h: number; o?: number }> = ({ x, y, h, o = 1 }) => <Img src={img("logo_nvidia_ondark.png")} style={{ position: "absolute", left: x, top: y, height: h, width: "auto", opacity: o }} />;
const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>{children}</svg>;
const Table: React.FC<{ y: number }> = ({ y }) => <Svg>
  <defs><linearGradient id="tbA" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#1d2326" /><stop offset="14%" stopColor="#0c1012" /><stop offset="100%" stopColor="#050607" /></linearGradient></defs>
  <path d={`M-60,${y} L1140,${y} L1200,1960 L-120,1960 Z`} fill="url(#tbA)" />
  <rect x={-60} y={y - 4} width={1200} height={7} fill="#5cff8a" opacity={0.6} style={{ filter: "drop-shadow(0 0 10px #5cff8a)" }} /></Svg>;

/** frame-0 payoff picture: Jensen walking back into the boardroom, board standing, +$952B on the +31% line */
const Payoff: React.FC = () => {
  const { s } = useSec(); const walk = lerp(s, [0, 1.6], [0, 1]);
  return <>
    <VBg n="bg_boardroom.jpg" fx={0.62} zoom={1.05} bright={0.62} />
    <AbsoluteFill style={{ background: "linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0) 35%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.65))" }} />
    {/* chart card with the +31% jump and the counter */}
    <VChart data={nv.slice(I12, I23 + 1)} reach={[[0, I20 - I12 + 1], [1.2, I23 - I12]]} x={50} y={500} w={980} h={370} lo={48} hi={74} color={P.green} mark={{ i: I23 - I12, t: 1.2, color: P.green }}>
      <Logo x={30} y={24} h={74} />
    </VChart>
    <Note t={0} x={700} y={516} text="Illustrative" size={46} />
    <CountUp t0={0} t1={0.35} from={952} to={952} prefix="+$" suffix="B" y={975} x={400} size={160} color={P.green} />
    {/* door + Jensen walking in, board standing to greet */}
    <Door x={770} y={1090} w={290} h={420} open={1} />
    <Svg>
      <Bust id="a0b1" L={BOARD(2)} x={150} y={1330} R={80} pose={[{ t: 0, p: "idle" }]} expr={[{ t: 0, e: "happy" }]} clipY={1500} rim="#6fe39a" />
      <Bust id="a0b2" L={BOARD(0)} x={360} y={1345} R={76} pose={[{ t: 0, p: "idle" }, { t: 0.9, p: "point" }]} expr={[{ t: 0, e: "neutral" }, { t: 0.8, e: "happy" }]} clipY={1500} rim="#6fe39a" />
      <Bust id="a0j" L={JENSEN} x={lerp(s, [0, 1.6], [790, 610])} y={1290} R={90} pose={[{ t: 0, p: "idle" }]} expr={[{ t: 0, e: "smirk" }]} clipY={1500} bob={walk < 1 ? 6 : 0} />
    </Svg>
    <Table y={1500} />
  </>;
};

export const ShortA: React.FC = () => {
  const { s } = useSec();
  return <AbsoluteFill style={{ background: "#05070b" }}>
    {/* 1 HOOK / payoff (frame 0), push-in 4%/s */}
    <Scene a={0} b={C[1]} push={0.04}><Payoff /></Scene>

    {/* 2 "Eleven days later, he was back." door closed -> day counter -> door opens */}
    <Scene a={C[1]} b={C[2]} push={0.02}>
      <Dark tint="#141a12" />
      <CountUp t0={C[1] + 0.1} t1={E.days} from={1} to={11} prefix="DAY " y={290} size={150} color={P.gold} />
      <Door x={540} y={560} w={560} h={840} open={lerp(s, [E.days - 0.05, E.days + 0.45], [0, 1])}
        inside={<svg width={560} height={820}><Bust id="a2j" L={JENSEN} x={280} y={520} R={120} expr={[{ t: 0, e: "smirk" }]} clipY={900} o={prog(s, E.days, 0.3)} /></svg>} />
      <Chip t={C[1] + 0.15} x={540} y={430} center text="NOV 12 · OUT" color={P.red} out={E.days - 0.1} />
      <Chip t={E.days} x={540} y={430} center text="NOV 23 · BACK" color={P.green} />
    </Scene>

    {/* 3 "On Monday, November twenty-third, the board reversed itself." */}
    <Scene a={C[2]} b={C[3]} push={0.015}>
      <VBg n="bg_boardroom.jpg" fx={0.45} zoom={1.15} blur={6} bright={0.5} sat={0.8} />
      <div style={{ position: "absolute", left: 340, top: 230, width: 400, borderRadius: 26, overflow: "hidden", background: "#f6f3ec", border: "5px solid #111", boxShadow: "0 20px 50px rgba(0,0,0,0.6)", transform: `rotateX(${(1 - useSp(C[2])) * -80}deg)`, transformOrigin: "50% 0" }}>
        <div style={{ background: P.green, color: "#071006", fontFamily: S.bold, fontWeight: 900, fontSize: 58, textAlign: "center", padding: "6px 0", letterSpacing: 3 }}>MON · NOV</div>
        <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 190, textAlign: "center", color: P.ink, lineHeight: 1.05 }}>23</div>
      </div>
      <Svg>
        {[{ x: 230, i: 1 }, { x: 520, i: 3 }, { x: 810, i: 4 }].map((m, k) =>
          <Bust key={k} id={`a3b${k}`} L={BOARD(m.i)} x={m.x} y={1170} R={98} pose={[{ t: 0, p: "deskRest" }, { t: E.reversed + k * 0.08, p: k === 1 ? "point" : "shrug" }]} expr={[{ t: 0, e: "neutral" }, { t: E.reversed, e: k === 1 ? "focused" : "neutral" }]} clipY={1420} rim="#6fe39a" />)}
      </Svg>
      <Table y={1420} />
      <VStamp t={E.reversed} y={700} text="REVERSED" color={P.green} size={130} />
    </Scene>

    {/* 4 "Huang was back." */}
    <Scene a={C[3]} b={C[4]} push={0.03} oy={1000}>
      <VBg n="bg_boardroom.jpg" fx={0.66} zoom={1.25} blur={3} bright={0.55} />
      <div style={{ position: "absolute", left: 140, top: 160, width: 800, height: 1400, background: "linear-gradient(rgba(255,250,230,0.32), rgba(255,250,230,0) 85%)", clipPath: "polygon(38% 0, 62% 0, 100% 100%, 0 100%)", mixBlendMode: "screen", filter: "blur(12px)" }} />
      <Svg><Bust id="a4j" L={JENSEN} x={540} y={1060} R={175} pose={[{ t: 0, p: "idle" }]} expr={[{ t: 0, e: "smirk" }, { t: C[3] + 0.6, e: "happy" }]} clipY={1440} /></Svg>
      <Table y={1440} />
      <Chip t={C[3] + 0.12} x={540} y={300} center text="JENSEN HUANG · CEO AGAIN" color={P.green} size={62} />
    </Scene>

    {/* 5 board statement (paraphrased) over the Capitol */}
    <Scene a={C[4]} b={C[5]} push={0.012}>
      <VBg n="bg_capitol.jpg" fx={0.5} zoom={1.05} blur={2} bright={lerp(s, [E.usgov, E.usgov + 0.6], [0.4, 0.7])} sat={0.85} grade="linear-gradient(rgba(10,10,40,0.35), rgba(5,5,20,0.55))" />
      <Quote t={C[4] + 0.05} />
      <Chip t={E.usgov} x={500} y={1010} center text="SENIOR U.S. GOVERNMENT" color={P.cyan} size={50} />
      <VStamp t={E.norisk} x={480} y={1220} text="BOARD: NO RISK" color={P.green} size={84} rot={-6} />
    </Scene>

    {/* 6 "NVIDIA stock jumped thirty-one percent that day." */}
    <Scene a={C[5]} b={C[6]} push={0.015}>
      <Dark tint="#0d1a0d" />
      <Logo x={290} y={200} h={150} />
      <VChart data={nv} reach={[[C[5], 2], [E.pct - 0.25, I20], [E.pct + 0.15, I23]]} x={50} y={400} w={870} h={900} lo={45} hi={102} title="NVIDIA STOCK" color={P.green} mark={{ i: I23, t: E.pct, color: P.gold }} />
      <VSlam t={E.pct} x={380} y={1080} text="+31%" color={P.green} size={190} />
      <Chip t={E.pct + 0.9} x={540} y={1325} center text="NOV 23 · ONE DAY" color={P.gold} />
      <Note t={C[5] + 0.3} x={90} y={1210} text="Illustrative path" />
    </Scene>

    {/* 7 "About $952B in value, added in a single session." */}
    <Scene a={C[6]} b={C[7]} push={0.015}>
      <Dark tint="#0e2412" />
      <Svg>{Array.from({ length: 9 }, (_, i) => { const g = prog(s, C[6] + 0.1 + i * 0.12, 0.6); const x = 130 + (i % 5) * 175, y = 1330 - Math.floor(i / 5) * 60;
        return <g key={i} transform={`translate(${x},${y + (1 - g) * 300}) scale(${0.6 + 0.4 * g})`} opacity={g}><MoneyStack w={180} n={3 + Math.round(g * (6 + (i % 4)))} /></g>; })}</Svg>
      <Chip t={C[6] + 0.08} x={540} y={250} center text="ABOUT" color="#fff" size={64} />
      <CountUp t0={E.c952a} t1={E.c952b} from={0} to={952} prefix="+$" suffix="B" y={560} size={196} color={P.green} label="IN VALUE" />
      <Chip t={E.session} x={540} y={830} center text="IN A SINGLE SESSION" color={P.gold} size={62} />
      <Note t={C[6] + 0.4} y={960} text="Sources: CNBC, CNN · Nov 23" />
    </Scene>

    {/* 8 recap: lost its founder, lost a fortune, got its founder back */}
    <Scene a={C[7]} b={C[8]} push={0.01}>
      <Dark tint="#151018" />
      <VSlam t={C[7] + 0.05} y={300} text="IN 11 DAYS" color={P.gold} size={120} rot={-2} />
      <Recap ph={C[7] + 0.25} t={E.lost1} y={430} color={P.red} text="LOST ITS FOUNDER" icon="chair" />
      <Recap ph={C[7] + 0.4} t={E.lost2} y={750} color={P.red} text="LOST A FORTUNE" icon="down" />
      <Recap ph={C[7] + 0.55} t={E.gotback} y={1070} color={P.green} text="GOT HIM BACK" icon="jensen" />
    </Scene>

    {/* 9 close: the door shuts; the bigger question = the SEC report */}
    <Scene a={C[8]} b={PL.dur + 1} push={0.02}>
      <Dark tint="#10141a" />
      <Door x={540} y={470} w={600} h={860} open={lerp(s, [C[8], C[8] + 0.45], [0.85, 0])} />
      <div style={{ position: "absolute", left: 240, top: 1322, width: 600, height: 18, background: "linear-gradient(90deg, rgba(255,220,150,0), rgba(255,220,150,0.8), rgba(255,220,150,0))", filter: "blur(4px)", opacity: prog(s, C[8] + 0.5, 0.4) }} />
      <VSlam t={C[8] + 0.9} y={300} text="WHAT HIT THE STOCK?" color="#fff" size={64} rot={0} />
      <VStamp t={E.sec} y={900} text="THE SEC REPORT" color={P.gold} size={84} rot={-4} />
      {/* fix round 1 review: the SEC note is fully on screen before "SEC" is said (fades in from "about", 34.24 s) and stays inside x 940 */}
      <Note t={E.sec - 0.49} y={1250} x={60} text="Reuters, Nov 20: report of an SEC inquiry. An inquiry is not a finding of wrongdoing." size={40} maxW={820} />
      {/* the new close's number, on "twelve" (36.61 s): research.md, NVIDIA about -12 % on Nov 20 */}
      <Chip t={36.6} x={540} y={1080} center text="−12% · NOV 20" color={P.red} size={64} />
    </Scene>

    <CutFlash t={C[1]} /><CutFlash t={C[3]} max={0.35} /><CutFlash t={C[5]} max={0.35} /><CutFlash t={C[8]} max={0.25} />
    {/* always-on small disclaimer (after the hook layer) */}
    <HookBar subject="NVIDIA" hook={<>NVIDIA CEO:<br />OUT, THEN BACK</>} out={C[1]} />
    <Vignette o={0.35} />
    <EndCard t={E.card} dur={PL.dur} />
    <LoopBack dur={PL.dur}><Freeze frame={0}><AbsoluteFill style={{ background: "#05070b" }}><Payoff /><HookBar subject="NVIDIA" hook={<>NVIDIA CEO:<br />OUT, THEN BACK</>} out={C[1]} /><Vignette o={0.35} /></AbsoluteFill></Freeze></LoopBack>
  </AbsoluteFill>;
};

const Quote: React.FC<{ t: number }> = ({ t }) => {
  const { s } = useSec(); const sp = useSp(t, { damping: 14, stiffness: 140 }); if (s < t) return null;
  const words = "Heard from senior levels of the U.S. government … confident his return posed no national security risk.".split(" "); const n = Math.floor((s - t - 0.1) * 4.2) + 1;
  return <div style={{ position: "absolute", left: 60, top: 230, width: 960, transform: `translateY(${(1 - sp) * 120}px)`, opacity: Math.min(1, sp * 1.5), background: "linear-gradient(170deg,#fbf8f1,#ece6d8)", borderRadius: 18, padding: "50px 54px 40px 70px", boxShadow: "0 30px 60px rgba(0,0,0,0.6)", borderLeft: `16px solid ${P.green}` }}>
    <div style={{ fontFamily: S.hand, fontWeight: 700, fontSize: 70, color: P.ink, lineHeight: 1.18 }}>{words.map((wd, i) => <span key={i} style={{ opacity: i < n ? 1 : 0 }}>{wd} </span>)}</div>
    <div style={{ marginTop: 22, fontFamily: S.bold, fontWeight: 900, fontSize: 52, color: "#3a332c" }}>— NVIDIA board, Nov 23, paraphrased</div>
  </div>;
};

const Recap: React.FC<{ ph?: number; t: number; y: number; color: string; text: string; icon: "chair" | "down" | "jensen" }> = ({ ph, t, y, color, text, icon }) => {
  const { s } = useSec(); const sp = useSp(t);
  if (s < t - 0.02) return ph !== undefined && s >= ph ? <div style={{ position: "absolute", left: 60, top: y, width: 820, height: 280, borderRadius: 28, border: "5px dashed rgba(255,255,255,0.28)", opacity: prog(s, ph, 0.25), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: S.bold, fontWeight: 900, fontSize: 120, color: "rgba(255,255,255,0.22)" }}>?</div> : null;
  return <div style={{ position: "absolute", left: 60, top: y, width: 820, height: 280, transform: `translateX(${(1 - sp) * -700}px)`, opacity: Math.min(1, sp * 1.6), borderRadius: 28, background: "rgba(10,12,16,0.92)", border: `5px solid ${color}`, boxShadow: `0 0 40px ${color}44`, display: "flex", alignItems: "center" }}>
    <svg width={230} height={250} style={{ flex: "none" }}>
      {icon === "chair" && <g transform="translate(115,130)"><rect x={-55} y={-90} width={110} height={130} rx={24} fill="#1b1e21" stroke="#000" strokeWidth={6} /><rect x={-70} y={30} width={140} height={26} rx={10} fill="#121416" stroke="#000" strokeWidth={5} /><text x={0} y={-10} textAnchor="middle" fontFamily={S.bold} fontWeight={900} fontSize={70} fill={color}>?</text></g>}
      {icon === "down" && <g transform="translate(115,125)"><path d="M-30,-80 L30,-80 L30,10 L70,10 L0,90 L-70,10 L-30,10 Z" fill={color} stroke="#000" strokeWidth={6} /></g>}
      {icon === "jensen" && <Bust id={`rc${t}`} L={JENSEN} x={115} y={150} R={62} expr={[{ t: 0, e: "happy" }]} clipY={240} />}
    </svg>
    <div style={{ fontFamily: S.bold, fontWeight: 900, fontSize: 74, color: "#fff", lineHeight: 1.05 }}>{text}</div>
  </div>;
};
