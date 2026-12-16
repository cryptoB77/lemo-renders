// The Nikumaroro Theory: The Lagoon Was Empty. One continuous desk, camera glides. All timing from timeline.json (voice-aligned).
import React from "react";
import { AbsoluteFill, Audio, interpolate, staticFile, Sequence, OffthreadVideo, useCurrentFrame } from "remotion";
import { T } from "../../styles/dossier/tokens";
import { BurnFlash, clamp, FilmLayer, Gate, K, MapBase, PenPath, PlaneIcon, Roll, Stamp, TypeLabel, useProg, useSec, WorldCam, WorldDesk, WPrint, printBox, mapXY, PulseMarker, RouteLine, Arrow, easeInOut } from "../../styles/dossier/kit";
import TL from "./timeline.json";
import MAP from "../../../public/amelia/mapPacific.json";

const E: any = TL.ev;
const t = (id: string, off = 0) => E[id].t + off;
const INK = T.color.ink;

// ---------- helpers ----------
const L: React.FC<{ id: string; x: number; y: number; size?: number; red?: boolean; bar?: boolean; ctr?: boolean }> = ({ id, x, y, size = 26, red, bar = true, ctr }) => {
  size = size * 1.55; const e = E[id]; const w = e.text.length * 0.68 * size + size * 0.9;
  return <TypeLabel text={e.text} t={e.t} cps={e.cps} size={size} bar={bar} style={{ left: ctr ? x - w / 2 : x, top: y, ...(red ? { background: T.color.red, color: "#f6eee0" } : {}) }} />;
};
const Big: React.FC<{ id: string; x: number; y: number; size: number; suf?: string; color?: string }> = ({ id, x, y, size, suf = "", color = T.color.title }) => {
  const { s } = useSec(); const e = E[id]; if (s < e.t - 0.05) return null;
  const o = interpolate(s, [e.t - 0.05, e.t + 0.12], [0, 1], clamp);
  return <div style={{ position: "absolute", left: x, top: y, transform: "translateX(-50%)", fontFamily: T.font.serif, fontWeight: 700, fontSize: size, color, opacity: o, textShadow: "0 6px 30px rgba(0,0,0,0.6)", whiteSpace: "pre" }}><Roll from={e.from} to={e.to} t={e.t} t2={e.t2} />{suf}</div>;
};
const Pr: React.FC<{ id: string; src: string; a: number; w: number; x: number; y: number; r?: number; from?: [number, number, number]; drift?: number; children?: React.ReactNode }> = ({ id, src, a, w, x, y, r = 0, from, drift = 0.05, children }) => {
  const t0 = E[id].t;
  return <WPrint src={src} aspect={a} w={w} t0={t0} from={from} keys={[{ t: t0, x, y, s: 1, r }, { t: t0 + 40, x, y, s: 1 + drift, r }] as K[]}>{children}</WPrint>;
};
// pen circle in a print's local space (u,v in image fractions)
const Ci: React.FC<{ id: string; w: number; a: number; u: number; v: number; ru: number; rv: number; width?: number }> = ({ id, w, a, u, v, ru, rv, width = 6 }) => {
  const b = w * T.shape.printBorder; const cx = b + u * w, cy = b + v * w / a;
  const pts: string[] = []; for (let i = 0; i <= 50; i++) { const an = -2.2 + (i / 50) * Math.PI * 2.1; pts.push(`${(cx + Math.cos(an) * ru * w * (1 + 0.03 * Math.sin(an * 3))).toFixed(1)},${(cy + Math.sin(an) * rv * w).toFixed(1)}`); }
  return <svg width={w * 1.2} height={w / a * 1.4} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}><PenPath d={"M" + pts.join("L")} t={E[id].t} dur={E[id].dur} width={width} /></svg>;
};
const St: React.FC<{ id: string; text: string; x: number; y: number; size?: number; rot?: number }> = ({ id, text, x, y, size = 64, rot = -8 }) => <Stamp text={text} t={E[id].t} x={x} y={y} size={size} rot={rot} />;
const mp = (lon: number, lat: number): [number, number] => mapXY(MAP as any, lon, lat);


const FadeAfter: React.FC<{ t: number; len?: number; children: React.ReactNode }> = ({ t: tt, len = 0.5, children }) => { const { s } = useSec(); if (s >= tt + len) return null; return <div style={{ opacity: s < tt ? 1 : 1 - (s - tt) / len }}>{children}</div>; };
const Until: React.FC<{ t: number; children: React.ReactNode }> = ({ t: tt, children }) => { const { s } = useSec(); return s < tt ? <>{children}</> : null; };
const Card: React.FC<{ x: number; y: number; w: number; h: number; t0: number; r?: number; dim?: number; children?: React.ReactNode }> = ({ x, y, w, h, t0, r = 0, dim, children }) => {
  const { s } = useSec(); if (s < t0) return null; const p = interpolate(s, [t0, t0 + 0.35], [0, 1], clamp) * (dim ? interpolate(s, [dim, dim + 0.4], [1, 0.45], clamp) : 1);
  return <div style={{ position: "absolute", left: x, top: y, width: w, height: h, transform: `rotate(${r}deg) translateY(${(1 - p) * -60}px)`, opacity: p, background: "#e6dcc6", boxShadow: T.shape.shadow }}>{children}</div>;
};

// ---------- world layout ----------
const A = { lag: { x: 1000, y: 700, w: 1500, a: 2000 / 1498 } };
const MAPB = { x: 4200, y: 150, s: 0.62 };
const MAP2 = { x: 16000, y: 300, s: 0.62 };
const toW = (M: { x: number; y: number; s: number }, p: [number, number]): [number, number] => [M.x + p[0] * M.s, M.y + p[1] * M.s];
const HOW = mp(183.4, 0.8), NIK = mp(185.5, -4.67), LAE = mp(147.0, -6.7);
const ln = (len: number): [[number, number], [number, number]] => { const dx = Math.sin(157 * Math.PI / 180), dy = -Math.cos(157 * Math.PI / 180); return [[HOW[0] - dx * len, HOW[1] - dy * len], [HOW[0] + dx * len, HOW[1] + dy * len]]; };
const F2 = { x: 20600, y: 700 }; // second lagoon print

const CAM: K[] = [
  { t: 0, x: 1000, y: 690, z: 0.8 }, { t: t("h_circ", -0.2), x: 1000, y: 690, z: 0.8 }, { t: t("h_circ", 0.9), x: 1040, y: 830, z: 1.3 },
  { t: t("h_oct", -0.1), x: 1040, y: 830, z: 1.3 }, { t: t("h_oct", 1.0), x: 2450, y: 650, z: 0.95 },
  { t: t("h_how", -0.4), x: 2450, y: 700, z: 0.95 }, { t: t("h_how", 0.9), x: 2500, y: 1000, z: 0.8 },
  { t: t("f_date", -0.2), x: 2500, y: 1000, z: 0.8 }, { t: t("f_date", 1.2), x: 5390, y: 760, z: 0.78, r: 0.8 },
  { t: t("f_bul", -0.3), x: 5390, y: 760, z: 0.78, r: 0 }, { t: t("f_bul", 1.0), x: 6450, y: 1000, z: 0.8, r: -1 },
  { t: t("i_ship", -0.2), x: 6450, y: 1000, z: 0.8 }, { t: t("i_ship", 1.2), x: 8700, y: 560, z: 0.92, r: 0 },
  { t: t("i_wave", -0.2), x: 8700, y: 560, z: 0.92 }, { t: t("i_wave", 1.0), x: 8650, y: 1350, z: 0.95, r: 1 },
  { t: t("i_log", -0.3), x: 8650, y: 1350, z: 0.95 }, { t: t("i_log", 1.1), x: 9800, y: 700, z: 0.85, r: 0 },
  { t: t("i_radio", -0.2), x: 9800, y: 700, z: 0.85 }, { t: t("i_radio", 1.0), x: 9950, y: 1450, z: 0.92, r: -1 },
  { t: t("i_c2", 1.2), x: 9980, y: 1480, z: 1.15 },
  { t: t("i_s1", -0.2), x: 9980, y: 1480, z: 1.15 }, { t: t("i_s1", 1.0), x: 8800, y: 2250, z: 0.95, r: 0 },
  { t: t("i_hold", -0.3), x: 8800, y: 2250, z: 0.95 }, { t: t("i_hold", 1.2), x: 10150, y: 1805, z: 0.69, r: 1 },
  { t: t("o_nav", -0.4), x: 10150, y: 1805, z: 0.69, r: 1 }, { t: t("o_nav", 1.2), x: 13300, y: 650, z: 0.88, r: 0 },
  { t: t("o_log", -0.3), x: 13300, y: 650, z: 0.88 }, { t: t("o_log", 1.1), x: 14250, y: 1000, z: 0.75, r: 1 },
  { t: t("o_q", -1.6), x: 14250, y: 1000, z: 0.75 }, { t: t("o_q", -0.3), x: 14500, y: 1000, z: 0.9 }, { t: t("o_q", 0.8), x: 14700, y: 1500, z: 1.0, r: 0 },
  { t: t("t_line", -0.3), x: 14700, y: 1500, z: 1.0 }, { t: t("t_line", 1.4), x: 17200, y: 900, z: 0.72, r: 0 },
  { t: t("t_tighar", -0.2), x: 17200, y: 900, z: 0.72 }, { t: t("t_tighar", 1.0), x: 18400, y: 1100, z: 0.78, r: -0.8 },
  { t: t("t_c1", -0.3), x: 18400, y: 1100, z: 0.78 }, { t: t("t_c1", 1.3), x: 16350, y: 2225, z: 1.28, r: 0.4 },
  { t: t("t_c2", -0.3), x: 16350, y: 2225, z: 1.28 }, { t: t("t_c2", 1.0), x: 17600, y: 2300, z: 0.9, r: 0 },
  { t: t("t_c4", -0.3), x: 17600, y: 2300, z: 0.9 }, { t: t("t_c4", 1.1), x: 19250, y: 2450, z: 0.82, r: -0.8 },
  { t: t("t_77", -0.4), x: 19250, y: 2450, z: 0.82 }, { t: t("t_77", 1.2), x: 19100, y: 3170, z: 0.82, r: 0 },
  { t: t("t_prob", -0.3), x: 19100, y: 3170, z: 0.82 }, { t: t("t_prob", 1.2), x: 17300, y: 3550, z: 0.88, r: 1 },
  { t: t("l_back", -0.3), x: 17300, y: 3550, z: 0.88 }, { t: t("l_back", 2.2), x: 20700, y: 780, z: 0.78, r: 0 },
  { t: t("l_pet", 0), x: 20700, y: 780, z: 0.78 }, { t: t("l_mag", 0.3), x: 20750, y: 850, z: 1.05, r: 0 },
  { t: t("l_res", 0.5), x: 20750, y: 850, z: 1.05 }, { t: t("l_trees", 1.5), x: 20800, y: 860, z: 0.9 },
  { t: t("v_q", -0.3), x: 20800, y: 860, z: 0.9 }, { t: t("v_q", 1.6), x: 21200, y: 1000, z: 0.55, r: 0 },
  { t: t("v_coch", -0.2), x: 21200, y: 1000, z: 0.55 }, { t: t("v_coch", 1.4), x: 22800, y: 1750, z: 0.85, r: 0.8 },
  { t: t("v_line", -0.5), x: 22800, y: 1750, z: 0.85 }, { t: t("v_line", 2.0), x: 17000, y: 880, z: 0.8, r: 0 },
  { t: t("v_two", 0), x: 17000, y: 880, z: 0.8 }, { t: t("v_two", 1.6), x: 17400, y: 880, z: 0.7 },
  { t: t("e_a", -0.4), x: 17400, y: 880, z: 0.7 }, { t: t("e_a", 1.6), x: 24200, y: 1280, z: 0.95, r: 0 },
  { t: t("e_s1", 0), x: 24200, y: 1280, z: 0.95 }, { t: t("e_ask", -0.2), x: 24200, y: 1280, z: 0.95 }, { t: t("e_next", 0), x: 24600, y: 1300, z: 0.9 },
  { t: TL.duration, x: 24600, y: 1300, z: 0.95 },
];

// ---------- VV stills: zoom into a framed print from the spine, then back (no cut away) ----------
type VVd = { id: string; src: string; a: number; w: number; x: number; y: number; r: number; tA: number; tB: number; from: [number, number, number] };
const VVS: VVd[] = [
  { id: "boat", src: "amelia/vv_boat.jpg", a: 1.7778, w: 700, x: 3350, y: 1500, r: -1.6, tA: 11.5, tB: 14.6, from: [500, 150, 9] },
  { id: "shallows", src: "amelia/vv_shallows.jpg", a: 1.7778, w: 640, x: 2640, y: 1580, r: 1.4, tA: 16.6, tB: 19.8, from: [-500, 200, -9] },
  { id: "radio", src: "amelia/vv_radio.jpg", a: 1.7778, w: 560, x: 3560, y: 760, r: 1.2, tA: 25.9, tB: 29.0, from: [500, -150, 9] },
  { id: "radiohand", src: "amelia/vv_radiohand.jpg", a: 3.0, w: 900, x: 19000, y: 1800, r: -1.0, tA: 243.0, tB: 247.8, from: [-500, 100, -9], hide: 248.6 },
  { id: "chart", src: "amelia/vv_chart.jpg", a: 1.7778, w: 640, x: 20700, y: 3150, r: 1.5, tA: 304.0, tB: 308.8, from: [500, 100, 9] },
  { id: "scatter", src: "amelia/vv_scatter.jpg", a: 1.7778, w: 640, x: 20900, y: 3800, r: -1.3, tA: 326.2, tB: 331.4, from: [500, 100, 9] },
];
const camAt = (keys: K[], s: number): K => { const g = (p: "x" | "y" | "z" | "r", d = 0) => interpolate(s, keys.map((k) => k.t), keys.map((k) => k[p] ?? d), { ...clamp, easing: easeInOut }); return { t: s, x: g("x"), y: g("y"), z: g("z", 1), r: g("r") }; };
const withDetours = (base: K[]): K[] => {
  let ks = base.slice();
  for (const v of VVS) {
    const back = v.tB + 1.0; const a0 = camAt(ks, v.tA); const b0 = camAt(ks, back);
    const z = 1650 / (v.w * 1.09);
    ks = ks.filter((k) => k.t <= v.tA || k.t >= back);
    ks.push(a0, { t: v.tA + 0.85, x: v.x, y: v.y, z, r: -v.r * 0.4 }, { t: v.tB, x: v.x, y: v.y, z: z * 1.04, r: -v.r * 0.4 }, b0);
    ks.sort((p, q) => p.t - q.t);
  }
  return ks;
};
const CAMV = withDetours(CAM);
const VVPrints: React.FC = () => <>{VVS.map((v) => <FadeAfter key={v.id} t={(v as { hide?: number }).hide ?? 1e9}><WPrint key={v.id} src={v.src} aspect={v.a} w={v.w} t0={v.tA - 0.15} from={v.from} keys={[{ t: v.tA, x: v.x, y: v.y, s: 1, r: v.r }, { t: v.tA + 60, x: v.x, y: v.y, s: 1.04, r: v.r }] as K[]}><div style={{ position: "absolute", left: v.w * T.shape.printBorder + 14, top: v.w / v.a + v.w * T.shape.printBorder - 46, fontFamily: T.font.mono, fontWeight: 700, fontSize: 24, color: "#efe6d2", background: "rgba(0,0,0,0.72)", padding: "4px 12px", whiteSpace: "pre" }}>{v.id === "chart" ? "ILLUSTRATION, NOT JANTZ'S DATA" : "ILLUSTRATION"}</div></WPrint></FadeAfter>)}</>;

// ---------- scenes ----------
const Hook: React.FC = () => {
  const { w, a } = A.lag; const { s } = useSec();
  const yOp = interpolate(s, [E.h_year.t - 0.05, E.h_year.t + 0.12], [0, 1], clamp);
  return <>
    <div style={{ position: "absolute", left: 250, top: -150, fontFamily: T.font.serif, fontWeight: 700, fontSize: 150, color: T.color.title, opacity: yOp, textShadow: "0 6px 30px rgba(0,0,0,0.6)" }}><Roll from={E.h_year.from} to={E.h_year.to} t={E.h_year.t} t2={E.h_year.t2} /><span style={{ color: T.color.red }}>.</span></div>
    <Pr id="h_lag" src="amelia/p_lagoon.jpg" a={a} w={w} x={A.lag.x} y={A.lag.y} r={-1.4} from={[-500, 80, -9]}>
      <Ci id="h_circ" w={w} a={a} u={0.53} v={0.66} ru={0.2} rv={0.16} />
      <L id="h_lab" x={-30} y={-52} size={26} />
      <L id="h_ear" x={-30} y={w / a + 120} size={26} />
    </Pr>
    <Big id="h_17" x={2500} y={420} size={120} suf=" SEARCHERS" />
    <St id="h_nothing" text="NOTHING FOUND" x={2500} y={640} size={64} />
    <L id="h_bel" x={2000} y={820} size={30} />
    <L id="h_how" x={2000} y={960} size={26} red />
    <L id="h_p1" x={2000} y={1090} size={26} /><L id="h_p2" x={2000} y={1190} size={26} /><L id="h_p3" x={2000} y={1290} size={26} />
  </>;
};

const PacMap: React.FC<{ M: { x: number; y: number; s: number }; second?: boolean }> = ({ M, second }) => {
  const { s: sec } = useSec(); const showNik = second && sec >= E.t_gard.t - 0.3;
  const LB = { fill: "rgba(239,230,210,0.95)", stroke: "rgba(0,0,0,0.6)", strokeWidth: 7, paintOrder: "stroke" } as const;
  const sv = (
    <>
      <circle cx={LAE[0]} cy={LAE[1]} r={24} fill={INK} /><circle cx={HOW[0]} cy={HOW[1]} r={24} fill={INK} />
      <text x={LAE[0] + 30} y={LAE[1] + 52} fontFamily={T.font.serif} fontSize={72} {...LB}>Lae</text>
      <text x={HOW[0] + 36} y={HOW[1] - 30} fontFamily={T.font.serif} fontSize={72} {...LB}>Howland</text>
      {showNik && <><circle cx={NIK[0]} cy={NIK[1]} r={26} fill={T.color.red} /><text x={NIK[0] + 36} y={NIK[1] + 14} fontFamily={T.font.serif} fontSize={72} {...LB}>Nikumaroro</text></>}
      {!second && <>
        <RouteLine d={`M${LAE[0]},${LAE[1]} Q${(LAE[0] + HOW[0]) / 2},${LAE[1] - 330} ${HOW[0]},${HOW[1]}`} t={E.f_route.t} dur={E.f_route.dur} width={20} />
        <PlaneIcon a={[LAE[0], LAE[1]]} b={[HOW[0], HOW[1]]} t={E.f_route.t} t2={E.f_route.t + E.f_route.dur} size={230} />
        <PulseMarker x={HOW[0]} y={HOW[1]} t={E.f_how.t} r={26} />
      </>}
    </>);
  return <MapBase map={MAP as any} x={M.x} y={M.y} s={M.s} svg={sv} grid={5}>{null}</MapBase>;
};

const Flight: React.FC = () => <>
  <PacMap M={MAPB} />
  <L id="f_date" x={4200} y={-70} size={30} />
  <Pr id="f_cock" src="amelia/p_cockpit_hi.jpg" a={1.39} w={520} x={4800} y={1240} r={-2.5} from={[-400, 200, -10]} />
  <L id="f_cockL" x={4560} y={1450} size={22} />
  <Pr id="f_grp" src="amelia/p_group_hi.jpg" a={1.259} w={480} x={5700} y={1260} r={2.2} from={[500, 200, 10]} />
  <L id="f_noon" x={5300} y={1440} size={20} />
  <Big id="f_miles" x={5500} y={-40} size={80} suf=" MILES" />
  <L id="f_miL" x={5100} y={90} size={22} />
  <L id="f_bulL" x={5950} y={590} size={20} />
  <L id="f_how" x={5950} y={470} size={20} />
  <Pr id="f_bul" src="amelia/p_bulletin_hi.jpg" a={0.7661} w={520} x={7050} y={650} r={3} from={[500, -100, 12]} />
  <St id="f_target" text="A TARGET" x={6900} y={1000} size={44} rot={-8} />
  <Pr id="f_hphoto" src="amelia/p_howland_hi.jpg" a={1.2422} w={620} x={7000} y={1500} r={-2} from={[500, 200, -9]} />
  <L id="f_air" x={6650} y={1790} size={22} />
</>;

const Itasca: React.FC = () => {
  const { s } = useSec(); const wv = useProg(E.i_wave.t, E.i_wave.dur);
  let d = ""; for (let i = 0; i <= 120; i++) { const u = i / 120; if (u > wv) break; const amp = 12 + 170 * u * u; d += (i ? "L" : "M") + (8300 + u * 800) + "," + (1450 + Math.sin(u * 60) * amp).toFixed(1); }
  return <>
    <FadeAfter t={E.i_log.t}><Pr id="i_ship" src="amelia/p_ship_hi.jpg" a={1.0774} w={620} x={8500} y={520} r={-2} from={[-500, 100, -10]} />
    <L id="i_shipL" x={8190} y={830} size={24} />
    <L id="i_job" x={8160} y={910} size={22} /></FadeAfter>
    <Until t={E.i_hold.t - 0.5}><svg width={1000} height={400} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}><path d={d} fill="none" stroke={T.color.red} strokeWidth={5} /></svg></Until>
    <Until t={E.i_hold.t - 0.5}><L id="i_str" x={8300} y={1690} size={22} /><L id="i_deck" x={8300} y={1760} size={20} /></Until>
    <Until t={E.i_hold.t - 1}><St id="i_not" text="NOT THERE" x={9300} y={1600} size={60} rot={-6} /></Until>
    <Pr id="i_log" src="amelia/p_decklog_hi.jpg" a={1.5} w={900} x={9900} y={560} r={1.4} from={[500, -100, 9]}>
      <Ci id="i_c1" w={900} a={1.5} u={0.45} v={0.55} ru={0.28} rv={0.1} />
    </Pr>
    <Until t={E.i_hold.t - 1}><L id="i_742" x={9450} y={1030} size={34} /><L id="i_close" x={9450} y={1100} size={22} /><L id="i_gas" x={9450} y={1160} size={22} red /></Until>
    <Pr id="i_radio" src="amelia/p_radio_hi.jpg" a={1.5359} w={1000} x={10150} y={1620} r={-1.2} from={[500, 150, -9]}>
      <Ci id="i_c2" w={1000} a={1.6408} u={0.55} v={0.38} ru={0.34} rv={0.07} width={7} />
    </Pr>
    <L id="i_844" x={9640} y={1990} size={34} />
    <Big id="i_157" x={10050} y={2040} size={80} /><Big id="i_337" x={10420} y={2040} size={80} />
    <St id="i_last" text="LAST HEARD" x={10900} y={1450} size={50} rot={-7} />
    <Until t={E.i_hold.t - 0.5}><L id="i_s1" x={8300} y={2150} size={26} /><L id="i_s2" x={8300} y={2330} size={26} red /></Until>
    <L id="i_hold" x={10150} y={2400} size={60} ctr red />
  </>;
};

const Official: React.FC = () => <>
  <Pr id="o_nav" src="amelia/p_navycover_hi.jpg" a={0.7771} w={520} x={12600} y={640} r={-2.2} from={[-500, 100, -9]} />
  <L id="o_L" x={12350} y={1000} size={24} red />
  <L id="o_1" x={13050} y={320} size={30} /><L id="o_2" x={13050} y={440} size={30} /><L id="o_3" x={13050} y={560} size={30} /><L id="o_4" x={13050} y={680} size={30} />
  <St id="o_lost" text="PRESUMED LOST" x={13700} y={960} size={52} rot={-6} />
  <FadeAfter t={E.o_q.t - 1.0} len={0.6}><Pr id="o_log" src="amelia/p_itascacover_hi.jpg" a={0.6857} w={520} x={14400} y={780} r={2} from={[500, 100, 9]} />
  <L id="o_logL" x={14130} y={1160} size={24} red />
  <Big id="o_20" x={15050} y={420} size={100} suf=" HOURS" />
  <L id="o_ar" x={14800} y={1000} size={24} /></FadeAfter>
</>;

const PigBar: React.FC = () => { const p = useProg(E.t_pigbar.t, E.t_pigbar.dur); return <div style={{ position: "absolute", left: 16900, top: 3830, width: 800, height: 44, border: `4px solid ${T.color.title}`, boxSizing: "content-box" }}><div style={{ width: 800 * (1 - p), height: 44, background: T.color.red }} /><div style={{ position: "absolute", top: 56, left: 0, fontFamily: T.font.mono, fontWeight: 700, fontSize: 30, color: T.color.title }}>DAY 0</div><div style={{ position: "absolute", top: 56, right: 0, fontFamily: T.font.mono, fontWeight: 700, fontSize: 30, color: T.color.title }}>14</div></div>; };
const Tally: React.FC = () => { const p = useProg(E.v_tally.t, E.v_tally.dur, (x) => x); const n = Math.floor(p * 15 + 0.001);
  return <svg width={700} height={260} style={{ position: "absolute", left: 23250, top: 1560, overflow: "visible" }}>{Array.from({ length: n }, (_, i) => { const g = Math.floor(i / 5), k = i % 5, x0 = g * 200; return k < 4 ? <line key={i} x1={x0 + k * 36} y1={20} x2={x0 + k * 36} y2={170} stroke={T.color.title} strokeWidth={9} strokeLinecap="round" /> : <line key={i} x1={x0 - 14} y1={150} x2={x0 + 130} y2={40} stroke={T.color.red} strokeWidth={9} strokeLinecap="round" />; })}</svg>; };
const People: React.FC = () => { const { s } = useSec(); return <svg width={1700} height={200} style={{ position: "absolute", left: 21900, top: 330, overflow: "visible" }}>{Array.from({ length: 17 }, (_, i) => { const on = s >= E.l_17.t + i * 0.1; return on ? <g key={i} transform={`translate(${i * 96},0)`}><circle cx={30} cy={34} r={22} fill={T.color.title} /><path d="M0,100 Q30,40 60,100 Z" fill={T.color.title} /></g> : null; })}</svg>; };
const YearBar: React.FC = () => { const { s } = useSec(); const p = interpolate(s, [E.t_77.t, E.t_jantz.t + 1], [0, 1], clamp); const on = s >= E.t_77.t - 0.2; if (!on) return null;
  const yrs = [1941, 1960, 1980, 2000, 2018]; const X0 = 0, W = 1000;
  return <svg width={1200} height={150} style={{ position: "absolute", left: 18300, top: 2800, overflow: "visible" }}>
    <line x1={X0} y1={60} x2={X0 + W} y2={60} stroke={T.color.title} strokeWidth={5} />
    {yrs.map((y, i) => { const x = X0 + (i / 4) * W; return <g key={y}><line x1={x} y1={42} x2={x} y2={78} stroke={T.color.title} strokeWidth={5} /><text x={x} y={125} textAnchor="middle" fontFamily={T.font.mono} fontWeight={700} fontSize={30} fill={T.color.title}>{y}</text></g>; })}
    <line x1={X0} y1={60} x2={X0 + W * p} y2={60} stroke={T.color.red} strokeWidth={12} strokeLinecap="round" />
    <circle cx={X0 + W * p} cy={60} r={18} fill={T.color.red} />
  </svg>; };
const RadarSweep: React.FC = () => { const { s } = useSec(); const t0 = E.v_q.t, t1 = E.v_coch.t; if (s < t0 || s > t1 + 0.5) return null;
  const op = interpolate(s, [t0, t0 + 0.5, t1 - 0.5, t1 + 0.5], [0, 1, 1, 0], clamp); const ang = (s - t0) * 100; const cx = 20555, cy = 779, R = 430;
  const pts = [[-200, -120], [150, 190], [-90, 230], [260, -60], [-300, 90], [40, -260]];
  return <svg width={1000} height={1000} style={{ position: "absolute", left: cx - 500, top: cy - 500, opacity: op, overflow: "visible" }}>
    {[0.35, 0.7, 1].map((k) => <circle key={k} cx={500} cy={500} r={R * k} fill="none" stroke="rgba(239,230,210,0.55)" strokeWidth={3} />)}
    <line x1={500 - R} y1={500} x2={500 + R} y2={500} stroke="rgba(239,230,210,0.35)" strokeWidth={2} /><line x1={500} y1={500 - R} x2={500} y2={500 + R} stroke="rgba(239,230,210,0.35)" strokeWidth={2} />
    <g transform={`rotate(${ang} 500 500)`}><line x1={500} y1={500} x2={500 + R} y2={500} stroke="rgba(239,230,210,0.95)" strokeWidth={6} /><path d={`M500,500 L${500 + R},500 A${R},${R} 0 0 0 ${500 + R * Math.cos(-0.5)},${500 + R * Math.sin(-0.5)} Z`} fill="rgba(239,230,210,0.16)" /></g>
    {pts.map(([x, y], i) => { const a = (Math.atan2(y, x) * 180 / Math.PI + 360) % 360; const since = (((ang - a) % 360) + 360) % 360; const lit = Math.max(0, 1 - since / 120); return <circle key={i} cx={500 + x} cy={500 + y} r={10} fill={T.color.red} opacity={lit} />; })}
  </svg>; };
const Brackets: React.FC = () => { const { s } = useSec(); const p = useProg(E.v_q.t, 0.6); if (s < E.v_q.t || s > E.v_coch.t + 0.5) return null;
  const x0 = 19783, y0 = 38, W = 1635, Hh = 1325, L = 120; const c = "rgba(239,230,210,0.9)"; const lat = (4.66 + Math.floor((s - E.v_q.t) * 7) % 10 * 0.001).toFixed(3), lon = (174.5 + Math.floor((s - E.v_q.t) * 11) % 10 * 0.001).toFixed(3);
  return <div style={{ position: "absolute", left: 0, top: 0, opacity: p }}>
    <svg width={1} height={1} style={{ overflow: "visible", position: "absolute", left: x0, top: y0 }}>
      {[[0, 0, 1, 1], [W, 0, -1, 1], [0, Hh, 1, -1], [W, Hh, -1, -1]].map(([x, y, dx, dy], i) => <path key={i} d={`M${x},${y + dy * L} L${x},${y} L${x + dx * L},${y}`} fill="none" stroke={c} strokeWidth={8} />)}
    </svg>
    <div style={{ position: "absolute", left: x0 + 20, top: y0 + Hh - 60, fontFamily: T.font.mono, fontWeight: 700, fontSize: 34, color: "#efe6d2", background: "rgba(0,0,0,0.6)", padding: "4px 12px" }}>{lat}°S  {lon}°W  SENTINEL-2</div>
  </div>; };
const Checklist: React.FC = () => { const { s } = useSec(); const items = ["BONES", "JAR", "RADIO", "NAV FLIGHT"]; if (s < E.v_un.t || s > E.v_coch.t + 1.0) return null;
  return <div style={{ position: "absolute", left: 21600, top: 700 }}>{items.map((w, i) => { const t0 = E.v_un.t + 1.0 + i * 1.6; const p = interpolate(s, [t0, t0 + 0.3], [0, 1], clamp); return <div key={w} style={{ display: "flex", alignItems: "center", gap: 24, margin: "0 0 18px", opacity: p, fontFamily: T.font.mono, fontWeight: 700, fontSize: 60, color: "#efe6d2" }}><div style={{ width: 56, height: 56, border: `6px solid ${T.color.red}`, boxSizing: "border-box" }} />{w}<span style={{ color: T.color.red, fontSize: 38 }}>NOT TESTED</span></div>; })}</div>; };
const Dots: React.FC = () => {
  const { s } = useSec();
  const p = useProg(E.t_500.t, 1.6); const n = Math.round(500 * p);
  const ring = interpolate(s, [E.t_99.t, E.t_99.t + 0.7], [0, 1], clamp);
  const hx = (497 % 40) * 22 + 10, hy = Math.floor(497 / 40) * 22 + 10;
  return <svg width={900} height={520} style={{ position: "absolute", left: 18300, top: 3190, overflow: "visible" }}>
    {Array.from({ length: n }, (_, i) => { const c = i % 40, r = Math.floor(i / 40); const hot = i === 497; return <circle key={i} cx={c * 22 + 10} cy={r * 22 + 10} r={hot ? 9 : 6} fill={hot ? T.color.red : "rgba(239,230,210,0.5)"} />; })}
    {n >= 498 && ring > 0 ? <circle cx={hx} cy={hy} r={9 + 30 * (1 - ring)} fill="none" stroke={T.color.red} strokeWidth={4} opacity={ring} /> : null}
    {n >= 498 && ring > 0 ? <text x={hx - 6} y={hy + 56} textAnchor="end" fontFamily={T.font.mono} fontWeight={700} fontSize={22} fill={T.color.red} opacity={ring}>ISLAND BONES</text> : null}
  </svg>;
};

const Theory: React.FC = () => {
  const [a, b] = ln(1500);
  const sv = (
    <>
      <RouteLine d={`M${a[0]},${a[1]} L${b[0]},${b[1]}`} t={E.t_route.t} dur={E.t_route.dur} width={18} />
    </>);
  return <>
    <PacMap M={MAP2} second />
    <svg width={4000} height={2400} style={{ position: "absolute", left: MAP2.x, top: MAP2.y, overflow: "visible", transform: `scale(${MAP2.s})`, transformOrigin: "0 0" }}>{sv}</svg>
    <L id="t_line" x={16050} y={260} size={34} />
    <Until t={E.v_line.t - 1}><Big id="t_400" x={17130} y={340} size={90} suf=" MILES" color="#efe6d2" />
    <L id="t_gard" x={16930} y={949} size={22} /></Until>
    <Until t={E.v_line.t - 1}><L id="t_tighar" x={18700} y={1300} size={34} red /><L id="t_claim" x={18200} y={1440} size={22} /></Until>
    <FadeAfter t={E.t_c2.t + 0.6}>
    <Pr id="t_c1" src="amelia/p_navymsg_hi.jpg" a={0.7778} w={480} x={16300} y={2150} r={-2} from={[-500, 100, -10]} />
    <L id="t_c1" x={16000} y={2490} size={22} /><L id="t_c1b" x={16000} y={2560} size={20} red /><St id="t_c1n" text="NO PEOPLE FOUND" x={16790} y={2400} size={38} rot={-8} /><TypeLabel text="NAVY MESSAGE," t={E.t_c1.t + 1.0} cps={26} size={31} bar style={{ left: 16560, top: 1930 }} /><TypeLabel text="12 JULY 1937:" t={E.t_c1.t + 2.6} cps={26} size={31} bar style={{ left: 16560, top: 1986 }} /><TypeLabel text="ABOUT SEARCHING" t={E.t_c1.t + 4.2} cps={26} size={31} bar style={{ left: 16560, top: 2042 }} /><TypeLabel text="GILBERT ISLAND." t={E.t_c1.t + 5.800000000000001} cps={26} size={31} bar style={{ left: 16560, top: 2098 }} /><TypeLabel text="NOT THE" t={E.t_c1.t + 7.4} cps={26} size={31} bar style={{ left: 16560, top: 2154 }} /><TypeLabel text="FLIGHT REPORT." t={E.t_c1.t + 9.0} cps={26} size={31} bar style={{ left: 16560, top: 2210 }} />
    </FadeAfter>
    <L id="t_c2" x={17200} y={2150} size={26} />
    <L id="t_c3" x={17200} y={2300} size={26} />
    <L id="t_c4" x={18800} y={2150} size={44} ctr red />
    <Big id="t_1940" x={18800} y={2250} size={120} />
    <Signals /><BoneIcons /><Atoll />
    <L id="t_13" x={18950} y={2400} size={30} />
    <L id="t_gal" x={18300} y={2480} size={22} /><L id="t_doc" x={18300} y={2570} size={22} />
    <Card x={19250} y={2080} w={760} h={440} t0={E.t_doc.t} r={1.5}>
      <div style={{ position: "absolute", left: 30, top: 24, fontFamily: T.font.mono, fontWeight: 700, fontSize: 30, color: INK }}>SUMMARY OF THE 1941 REPORTS</div>
      <TypeLabel text={E.t_m1.text} t={E.t_m1.t} cps={E.t_m1.cps} size={26} bar={false} style={{ left: 30, top: 120 }} />
      <TypeLabel text={E.t_m2.text} t={E.t_m2.t} cps={E.t_m2.cps} size={26} bar={false} style={{ left: 30, top: 200 }} />
      <TypeLabel text={E.t_m3.text} t={E.t_m3.t} cps={E.t_m3.cps} size={26} bar={false} style={{ left: 30, top: 280 }} />
    </Card>
    <St id="t_lost" text="BONES LOST" x={19900} y={2800} size={56} rot={-7} />
    <L id="t_paper" x={18300} y={2680} size={24} />
    <Big id="t_77" x={19450} y={2950} size={90} suf=" YEARS" />
    <L id="t_jantz" x={18500} y={3110} size={24} />
    <YearBar />
    <Until t={314.5}><Dots />
    <Big id="t_500" x={18750} y={3640} size={46} suf=" SKELETONS" />
    <Big id="t_99" x={19850} y={3300} size={140} suf="%" color={T.color.red} />
    <L id="t_head" x={19450} y={3500} size={22} /></Until><L id="t_sim" x={19450} y={3580} size={22} red /><L id="t_gone" x={19450} y={3660} size={22} />
    <L id="t_prob" x={17250} y={3250} size={30} red />
    <Big id="t_2007" x={17500} y={3350} size={100} />
    <L id="t_pig" x={16900} y={3550} size={24} /><L id="t_crab" x={16900} y={3640} size={24} />
    <L id="t_idea" x={16900} y={3740} size={26} red />
    <PigBar />
  </>;
};

const Lagoon2: React.FC = () => {
  const { s } = useSec(); const { w, a } = A.lag;
  const mag = useProg(E.l_mag.t, 5.5), son = useProg(E.l_son.t, 4.5);
  const b = w * T.shape.printBorder; const H = w / a;
  const fade = interpolate(s, [E.l_res.t, E.l_res.t + 0.4], [0, 1], clamp);
  return <>
    <Pr id="l_back" src="amelia/p_lagoon.jpg" a={a} w={w} x={F2.x} y={F2.y} r={1.1} from={[800, 80, 9]}>
      <svg width={w + 2 * b} height={H + 3 * b} style={{ position: "absolute", left: 0, top: 0 }}>
        {Array.from({ length: 9 }, (_, i) => <line key={i} x1={b + 0.36 * w} y1={b + (0.50 + i * 0.035) * H} x2={b + (0.36 + 0.34 * mag) * w} y2={b + (0.50 + i * 0.035) * H} stroke={T.color.red} strokeWidth={4} opacity={0.85} />)}
        {Array.from({ length: 6 }, (_, i) => <line key={`s${i}`} x1={b + (0.40 + i * 0.05) * w} y1={b + 0.82 * H} x2={b + (0.40 + i * 0.05) * w} y2={b + (0.82 - 0.30 * son) * H} stroke="rgba(239,230,210,0.9)" strokeWidth={4} />)}
        <circle cx={b + 0.47 * w} cy={b + 0.60 * H} r={50} fill="none" stroke={T.color.red} strokeWidth={6} opacity={fade} />
      </svg>
      <L id="l_tar" x={-30} y={-52} size={26} />
    </Pr>
    <L id="l_fa" x={19900} y={110} size={26} />
    <Big id="l_16k" x={19900} y={210} size={60} suf=" FT" /><L id="l_rock" x={19700} y={300} size={22} red />
    <Until t={E.v_q.t}><L id="l_shal" x={21500} y={1400} size={24} /></Until>
    <Big id="l_17" x={22600} y={150} size={90} suf=" PEOPLE" />
    <L id="l_pet" x={21900} y={500} size={22} /><L id="l_12" x={21900} y={580} size={22} /><People />
    <L id="l_mag" x={19900} y={1450} size={24} /><L id="l_son" x={19900} y={1540} size={24} />
    <St id="l_res" text="NOTHING" x={21050} y={800} size={72} rot={-8} />
    <L id="l_trees" x={19900} y={1640} size={22} red />
  </>;
};


// ---- 4:08-4:29 fill (owner OK 2026-12-16): code-drawn signal rings (radio reports) and a skull + 13 bone icons (illustrations, not evidence) ----
const SIG_X = 17700, SIG_Y = 2630;
const Signals: React.FC = () => { const { s } = useSec(); const t0 = 247.66; if (s < t0 - 0.1) return null;
  const rings = [0, 1, 2].map((k) => { const ph = (((s - t0) / 1.8) + k / 3) % 1; return <circle key={k} cx={0} cy={0} r={40 + ph * 260} fill="none" stroke="rgba(239,230,210,0.85)" strokeWidth={4} opacity={(1 - ph) * interpolate(s, [t0 - 0.1, t0 + 0.3], [0, 1], clamp)} />; });
  const dots = Array.from({ length: 12 }, (_, i) => { const a = i * 2.4, r = 90 + (i % 4) * 50; const on = interpolate(s, [248.4 + i * 0.22, 248.6 + i * 0.22], [0, 1], clamp); const real = (i === 2 || i === 6 || i === 9) ? interpolate(s, [253.3, 253.8], [0, 1], clamp) : 0;
    return <circle key={i} cx={Math.cos(a) * r} cy={Math.sin(a) * r} r={12} fill={real > 0.5 ? T.color.red : "#efe6d2"} opacity={on} />; });
  return <FadeAfter t={255.7} len={0.5}>
    <svg width={1} height={1} style={{ position: "absolute", left: SIG_X, top: SIG_Y, overflow: "visible" }}><circle cx={0} cy={0} r={16} fill={T.color.red} />{rings}{dots}</svg>
    <TypeLabel text="DOZENS OF REPORTS" t={250.5} cps={24} size={30} bar style={{ left: SIG_X + 320, top: SIG_Y - 70 }} />
    <TypeLabel text="SKEPTICS: NOT CONVINCED" t={254.1} cps={26} size={30} bar style={{ left: SIG_X + 320, top: SIG_Y + 10 }} />
  </FadeAfter>; };
const BoneIcons: React.FC = () => { const { s } = useSec(); if (s < 260.6) return null;
  const sk = interpolate(s, [260.78, 261.1], [0, 1], clamp);
  const bones = Array.from({ length: 13 }, (_, i) => { const row = i < 7 ? 0 : 1, col = row ? i - 7 : i; const on = interpolate(s, [263.45 + i * 0.2, 263.6 + i * 0.2], [0, 1], clamp); const rot = ((i * 37) % 40) - 20;
    return <g key={i} transform={`translate(${col * 118 + (row ? 59 : 0)},${row * 95}) rotate(${rot} 45 15)`} opacity={on}><line x1={15} y1={15} x2={75} y2={15} stroke="#efe6d2" strokeWidth={10} strokeLinecap="round" />{[[12, 8], [12, 22], [78, 8], [78, 22]].map(([x, y], j) => <circle key={j} cx={x} cy={y} r={8} fill="#efe6d2" />)}</g>; });
  return <FadeAfter t={269.4} len={0.5}>
    <svg width={1} height={1} style={{ position: "absolute", left: 19420, top: 2080, overflow: "visible", transform: "scale(1.5)", transformOrigin: "0 0" }} opacity={sk}>
      <circle cx={60} cy={55} r={52} fill="rgba(239,230,210,0.14)" stroke="#efe6d2" strokeWidth={5} /><rect x={32} y={88} width={56} height={42} rx={8} fill="rgba(239,230,210,0.14)" stroke="#efe6d2" strokeWidth={5} />
      <circle cx={42} cy={58} r={13} fill="#120e0c" stroke="#efe6d2" strokeWidth={3} /><circle cx={78} cy={58} r={13} fill="#120e0c" stroke="#efe6d2" strokeWidth={3} /><path d="M60,74 L53,90 L67,90 Z" fill="#120e0c" /><line x1={46} y1={106} x2={46} y2={128} stroke="#efe6d2" strokeWidth={3} /><line x1={60} y1={106} x2={60} y2={128} stroke="#efe6d2" strokeWidth={3} /><line x1={74} y1={106} x2={74} y2={128} stroke="#efe6d2" strokeWidth={3} />
    </svg>
    <svg width={1} height={1} style={{ position: "absolute", left: 18950, top: 2620, overflow: "visible", transform: "scale(1.2)", transformOrigin: "0 0" }}>{bones}</svg>
    <div style={{ position: "absolute", left: 18990, top: 2900, whiteSpace: "nowrap", fontFamily: T.font.mono, fontWeight: 700, fontSize: 30, letterSpacing: 2, color: "#efe6d2", background: "rgba(0,0,0,0.72)", padding: "4px 12px", opacity: interpolate(s, [263.6, 264.0], [0, 1], clamp) }}>ICONS: ONE PER BONE, NOT THE REAL BONES</div>
  </FadeAfter>; };

// ---- v5 fills (owner OK 2026-12-16): Nikumaroro atoll schematic 4:17-4:29, "second problem" beat 8:04-8:08 ----
const Atoll: React.FC = () => { const { s } = useSec(); if (s < 257.3) return null;
  const d = interpolate(s, [257.5, 258.6], [0, 1], clamp); const pin = interpolate(s, [258.7, 259.0], [0, 1], clamp);
  return <FadeAfter t={269.4} len={0.5}>
    <svg width={1} height={1} style={{ position: "absolute", left: 20000, top: 2270, overflow: "visible" }}>
      <ellipse cx={0} cy={0} rx={150} ry={92} fill="none" stroke="#efe6d2" strokeWidth={9} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - d} transform="rotate(-18)" />
      <ellipse cx={0} cy={0} rx={96} ry={50} fill="rgba(239,230,210,0.10)" stroke="rgba(239,230,210,0.55)" strokeWidth={3} strokeDasharray="10 8" opacity={d} transform="rotate(-18)" />
      <circle cx={-118} cy={-62} r={15} fill={T.color.red} opacity={pin} />
    </svg>
    <TypeLabel text="NIKUMARORO, SCHEMATIC" t={258.6} cps={24} size={26} bar style={{ left: 19830, top: 2400 }} />
  </FadeAfter>; };
const Second: React.FC = () => { const { s } = useSec(); if (s < 485.2 || s > 489.2) return null;
  const pop = interpolate(s, [485.27, 485.5], [0, 1], clamp);
  return <FadeAfter t={488.6} len={0.5}>
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 880, top: 330, fontFamily: T.font.mono, fontWeight: 700, fontSize: 84, letterSpacing: 5, color: T.color.red, border: `9px solid ${T.color.red}`, padding: "8px 30px", background: "rgba(21,18,15,0.55)", transform: `rotate(-4deg) scale(${0.7 + 0.3 * pop})`, opacity: pop, transformOrigin: "0 0", whiteSpace: "nowrap" }}>SECOND PROBLEM</div>
    </AbsoluteFill>
  </FadeAfter>; };

const Verdict: React.FC = () => {
  const a2 = ln(1000); const p = useProg(E.v_nw.t, 2.4);
  return <>
    <FadeAfter t={E.v_coch.t + 0.5}><L id="v_q" x={19850} y={1790} size={34} red />
    <L id="v_rem" x={19850} y={1900} size={34} /><L id="v_un" x={19850} y={2010} size={30} /></FadeAfter>
    <L id="v_coch" x={22300} y={1500} size={24} />
    <Big id="v_15" x={22600} y={1600} size={100} suf="+" />
    <L id="v_srch" x={22300} y={1790} size={22} /><L id="v_route" x={22300} y={1900} size={24} red /><L id="v_400" x={22300} y={1990} size={22} />
    <L id="v_line" x={17000} y={340} size={50} ctr red />
    
    <L id="v_off" x={16090} y={1180} size={24} /><L id="v_isl" x={16900} y={1300} size={24} />
    <L id="v_two" x={17200} y={1420} size={34} ctr red />
    <svg width={4000} height={2400} style={{ position: "absolute", left: MAP2.x, top: MAP2.y, overflow: "visible", transform: `scale(${MAP2.s})`, transformOrigin: "0 0" }}>
      <Arrow a={[HOW[0], HOW[1]]} c={[HOW[0] - 150, HOW[1] - 100]} b={[a2[0][0], a2[0][1]]} t={E.v_nw.t} dur={0.8} width={11} />
      <Arrow a={[HOW[0], HOW[1]]} c={[HOW[0] + 100, HOW[1] + 150]} b={[NIK[0] + 6, NIK[1] - 30]} t={E.v_se.t} dur={0.8} width={11} />
    </svg>
  </>;
};

const Glyph: React.FC<{ id: string; y: number; k: number }> = ({ id, y, k }) => { const p = useProg(E[id].t, 0.5); return <svg width={220} height={170} style={{ position: "absolute", left: 23400, top: y - 40, opacity: p }}>{k === 0 && [0, 1, 2].map((i) => <path key={i} d={`M10,${50 + i * 40} q30,-30 60,0 t60,0 t60,0`} fill="none" stroke={INK} strokeWidth={7} />)}{k === 1 && <><ellipse cx={110} cy={85} rx={90} ry={45} fill="none" stroke={INK} strokeWidth={7} />{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={60 + i * 25} cy={85} r={6} fill={T.color.red} />)}</>}{k === 2 && <text x={110} y={140} textAnchor="middle" fontFamily={T.font.serif} fontWeight={700} fontSize={170} fill={T.color.red}>?</text>}</svg>; };
const Ending: React.FC = () => <>
  <Card x={23360} y={770} w={1250} h={170} t0={E.e_a.t - 0.2} r={-0.6} dim={E.e_b.t} /><Card x={23360} y={970} w={1250} h={170} t0={E.e_b.t - 0.2} r={0.5} dim={E.e_c.t} /><Card x={23360} y={1170} w={1250} h={170} t0={E.e_c.t - 0.2} r={-0.4} dim={E.e_s1.t} />
  <Glyph id="e_a" y={800} k={0} /><Glyph id="e_b" y={1000} k={1} /><Glyph id="e_c" y={1200} k={2} />
  <L id="e_a" x={23700} y={820} size={34} /><L id="e_b" x={23700} y={1020} size={34} /><L id="e_c" x={23700} y={1220} size={34} />
  <L id="e_s1" x={23900} y={1480} size={28} red /><L id="e_s2" x={23900} y={1560} size={28} red /><L id="e_s3" x={23900} y={1640} size={28} red />
  <L id="e_ask" x={24350} y={1770} size={44} ctr />
  
</>;

const ss = (x: number) => { const c = Math.min(1, Math.max(0, x)); return c * c * (3 - 2 * c); };
const EndCard: React.FC = () => { const { s } = useSec(); const t0 = E.e_next.t; const a = ss((s - (t0 - 1.2)) / 0.6); if (a <= 0) return null;
  const typed = (txt: string, ts: number, cps: number) => txt.slice(0, Math.max(0, Math.floor((s - ts) * cps)));
  const g1 = typed("NEXT CASE", t0, 24), g2 = typed("GULF OF TONKIN", t0 + 9 / 24 + 0.1, 24); const ot = ss((s - E.e_end.t) / 0.5);
  const ctr: React.CSSProperties = { position: "absolute", left: 110, width: 1000, textAlign: "left", whiteSpace: "pre" };
  return <AbsoluteFill style={{ background: `rgba(21,18,15,${a})` }}>
    <div style={{ ...ctr, top: 300, fontFamily: T.font.mono, fontWeight: 700, fontSize: 46, color: "#e2ba5a", letterSpacing: 4 }}>{g1}</div>
    <div style={{ ...ctr, top: 380, fontFamily: T.font.serif, fontWeight: 700, fontSize: 100, color: "#f0eadc" }}>{g2}</div>
    <div style={{ ...ctr, top: 640, fontFamily: T.font.mono, fontWeight: 700, fontSize: 40, color: "#dcd8cc", opacity: ot, letterSpacing: 6 }}>THE OPEN CASE</div>
  </AbsoluteFill>; };

const PacFade: React.FC<{ children: React.ReactNode; len?: number; noOut?: boolean; noIn?: boolean }> = ({ children, len = 510, noOut, noIn }) => {
  const f = useCurrentFrame();
  const ci = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
  const i = noIn ? 1 : interpolate(f, [0, 15], [0, 1], ci);
  const o = noOut ? 1 : interpolate(f, [len - 15, len], [1, 0], ci);
  return <AbsoluteFill style={{ opacity: i * o }}>{children}</AbsoluteFill>;
};

// ---------- split-flap year opener: 1937 flips to 2020 (screen space) ----------
const FLAP_FROM = [1, 9, 3, 7], FLAP_TO = [2, 0, 2, 0];
const flapSteps = (a: number, b: number) => ((b - a + 10) % 10);
const FlapCell: React.FC<{ from: number; to: number; t0: number; per: number }> = ({ from, to, t0, per }) => {
  const { s } = useSec(); const n = flapSteps(from, to);
  const k = Math.max(0, Math.min(n, (s - t0) / per)); const done = k >= n;
  const idx = Math.min(n - 1, Math.floor(k)); const ph = done ? 1 : k - idx;
  const cur = done ? to : (from + (n === 0 ? 0 : idx)) % 10; const nxt = done ? to : (from + idx + 1) % 10;
  const W = 200, H = 290;
  const face = (v: number, half: "t" | "b") => <div style={{ position: "absolute", left: 0, top: half === "t" ? 0 : H / 2, width: W, height: H / 2, overflow: "hidden", background: "linear-gradient(#1c1711,#120f0b)", borderRadius: half === "t" ? "14px 14px 0 0" : "0 0 14px 14px", border: "2px solid #3a2f22", boxSizing: "border-box" }}>
    <div style={{ position: "absolute", left: 0, width: W, top: half === "t" ? 0 : -H / 2, height: H, lineHeight: `${H}px`, textAlign: "center", fontFamily: T.font.serif, fontWeight: 700, fontSize: 250, color: "#efe6d2" }}>{v}</div>
  </div>;
  const moving = !done && n > 0;
  const topRot = ph < 0.5 ? -ph * 180 : -90; const botRot = ph >= 0.5 ? 90 - (ph - 0.5) * 180 : 90;
  return <div style={{ position: "relative", width: W, height: H, perspective: 900, margin: "0 9px" }}>
    {face(done ? to : nxt, "t")}{face(done ? to : cur, "b")}
    {moving && <div style={{ position: "absolute", left: 0, top: 0, width: W, height: H / 2, transformOrigin: "50% 100%", transform: `rotateX(${topRot}deg)`, backfaceVisibility: "hidden" }}>{face(cur, "t")}</div>}
    {moving && <div style={{ position: "absolute", left: 0, top: H / 2, width: W, height: H / 2, transformOrigin: "50% 0%", transform: `rotateX(${botRot}deg)`, backfaceVisibility: "hidden" }}>{face(nxt, "b")}</div>}
    <div style={{ position: "absolute", left: 0, top: H / 2 - 2, width: W, height: 4, background: "rgba(0,0,0,0.85)" }} />
  </div>;
};
const FlipIntro: React.FC = () => {
  const { s } = useSec(); if (s > 3.0) return null;
  const inO = interpolate(s, [0, 0.12], [0, 1], clamp); const out = interpolate(s, [2.1, 2.9], [1, 0], clamp);
  const sc = interpolate(s, [0, 0.9, 2.1, 2.9], [0.94, 1, 1, 1.1], clamp);
  const land = interpolate(s, [0.95, 1.2], [1.04, 1], clamp);
  return <AbsoluteFill style={{ opacity: inO * out, background: `rgba(6,5,4,${0.62 * out})`, justifyContent: "center", alignItems: "center" }}>
    <div style={{ transform: `scale(${sc * (s > 0.95 ? land : 1)})`, display: "flex", flexDirection: "column", alignItems: "center", filter: "drop-shadow(0 24px 40px rgba(0,0,0,0.7))" }}>
      <div style={{ display: "flex" }}>{FLAP_FROM.map((f, i) => <FlapCell key={i} from={f} to={FLAP_TO[i]} t0={0.05 + (i === 2 ? 0 : i === 3 ? 0.35 : 0.1)} per={i === 2 ? 0.085 : i === 3 ? 0.14 : 0.2} />)}</div>
      <div style={{ marginTop: 28, fontFamily: T.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: "#efe6d2", background: "rgba(0,0,0,0.82)", padding: "6px 18px", opacity: interpolate(s, [0.9, 1.2], [0, 1], clamp) }}>A SATELLITE PASSES OVER NIKUMARORO</div>
      <div style={{ marginTop: 14, fontFamily: T.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: "#efe6d2", background: "rgba(0,0,0,0.82)", padding: "5px 16px", opacity: interpolate(s, [1.1, 1.4], [0, 1], clamp) }}>IMAGERY SHOWN: SENTINEL-2, NOV 2025</div>
    </div>
  </AbsoluteFill>;
};
export const AmeliaWorld: React.FC = () => {
  const { s } = useSec(); const end = interpolate(s, [TL.duration - 0.8, TL.duration], [0, 1], clamp);
  return <AbsoluteFill style={{ background: T.color.desk }}>
    <Gate shakes={[E.h_nothing.t, E.i_not.t, E.i_last.t, E.o_lost.t, E.t_lost.t, E.l_res.t]}>
      <WorldCam keys={CAMV}>
        <WorldDesk w={26000} h={5000} />
        <Hook /><VVPrints /><Flight /><Itasca /><Official /><Theory /><Lagoon2 /><Verdict /><Ending />
      </WorldCam>
    </Gate>
    <FlipIntro />
    <BurnFlash t={E.f_date.t - 0.3} dur={0.5} /><BurnFlash t={E.o_nav.t - 0.3} dur={0.5} /><BurnFlash t={E.t_line.t - 0.3} dur={0.5} /><BurnFlash t={E.e_a.t - 0.3} dur={0.5} />
    <Sequence from={Math.round(37.8 * 30)} durationInFrames={510}><PacFade><OffthreadVideo src={staticFile("amelia/pacific_insert_v1.mp4")} muted /></PacFade></Sequence>
      <Sequence from={Math.round(88.8 * 30)} durationInFrames={330}><PacFade len={330}><OffthreadVideo src={staticFile("amelia/radiolog_insert_v1.mp4")} muted /></PacFade></Sequence>
<Sequence from={376 * 30} durationInFrames={1250}><PacFade noOut><OffthreadVideo src={staticFile("amelia/lagoon_insert_v3_a.mp4")} muted /></PacFade></Sequence>
<Sequence from={376 * 30 + 1250} durationInFrames={895}><PacFade noIn noOut><OffthreadVideo src={staticFile("amelia/lagoon_insert_v3_b.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(385.2 * 30)} durationInFrames={195}><PacFade len={195}><div style={{ position: "absolute", left: 96, top: 868, fontFamily: T.font.mono, fontWeight: 700, fontSize: 24, color: "#efe6d2", background: "rgba(0,0,0,0.72)", padding: "5px 14px", letterSpacing: 2 }}>ILLUSTRATIVE, NOT THE 2020 FRAME</div></PacFade></Sequence>
    <Sequence from={Math.round(405.0 * 30)} durationInFrames={165}><PacFade len={165}><div style={{ position: "absolute", left: 96, top: 868, fontFamily: T.font.mono, fontWeight: 700, fontSize: 24, color: "#efe6d2", background: "rgba(0,0,0,0.72)", padding: "5px 14px", letterSpacing: 2 }}>5.7 KM: MEASURED ON THE SENTINEL-2 PLATE</div></PacFade></Sequence>
    <Sequence from={Math.round(425.0 * 30)} durationInFrames={225}><PacFade len={225}><div style={{ position: "absolute", left: 96, top: 868, fontFamily: T.font.mono, fontWeight: 700, fontSize: 24, color: "#efe6d2", background: "rgba(0,0,0,0.72)", padding: "5px 14px", letterSpacing: 2 }}>SCHEMATIC SWEEP, NOT SURVEY TRACKS</div></PacFade></Sequence>
    <Sequence from={Math.round(447 * 30)} durationInFrames={1080}><PacFade len={1080}><OffthreadVideo src={staticFile("amelia/radar_insert_v2.mp4")} muted style={{ filter: "brightness(2.1) contrast(1.1)" }} /></PacFade></Sequence>
    <Sequence from={Math.round(295 * 30)} durationInFrames={258}><PacFade len={258}><OffthreadVideo src={staticFile("amelia/jantz_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(308.9 * 30)} durationInFrames={183}><PacFade len={183} noOut><OffthreadVideo src={staticFile("amelia/worked_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(314.5 * 30)} durationInFrames={285}><PacFade len={285} noOut><OffthreadVideo src={staticFile("amelia/skeleton_insert_v3.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(233.3 * 30)} durationInFrames={249}><PacFade len={249}><OffthreadVideo src={staticFile("amelia/jar_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(66 * 30)} durationInFrames={420}><PacFade len={420}><OffthreadVideo src={staticFile("amelia/sig_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(100 * 30)} durationInFrames={492}><PacFade len={492}><OffthreadVideo src={staticFile("amelia/conv_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(129 * 30)} durationInFrames={390}><PacFade len={390}><OffthreadVideo src={staticFile("amelia/two_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(205.2 * 30)} durationInFrames={345}><PacFade len={345}><OffthreadVideo src={staticFile("amelia/reef_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(269.2 * 30)} durationInFrames={474}><PacFade len={474}><OffthreadVideo src={staticFile("amelia/docs_insert_v2.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(483 * 30)} durationInFrames={450}><PacFade len={450}><OffthreadVideo src={staticFile("amelia/route_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(499 * 30)} durationInFrames={696}><PacFade len={696}><OffthreadVideo src={staticFile("amelia/compass_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(150 * 30)} durationInFrames={360}><PacFade len={360}><OffthreadVideo src={staticFile("amelia/fuel_insert_v2.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(166.5 * 30)} durationInFrames={393}><PacFade len={393}><OffthreadVideo src={staticFile("amelia/closed_insert_v2.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(324 * 30)} durationInFrames={231}><PacFade len={231} noIn><OffthreadVideo src={staticFile("amelia/skeleton_tail_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(331.2 * 30)} durationInFrames={429}><PacFade len={429} noOut><OffthreadVideo src={staticFile("amelia/crit_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Sequence from={Math.round(345 * 30)} durationInFrames={945}><PacFade len={945}><OffthreadVideo src={staticFile("amelia/pig_insert_v1.mp4")} muted /></PacFade></Sequence>
    <Second />
    <EndCard />
    <FilmLayer vignette={0.88} />
    <AbsoluteFill style={{ background: "#000", opacity: end }} />
  </AbsoluteFill>;
};
