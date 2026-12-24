// Double Take · step 1d: the whole cast from the engine. Compositions: Cells (12 frames: Tamu, Haru, Bek x old, rest, bored, shock), Lineup (0 = colour, 1 = black shapes), Heads (3 x (12 mouths + 5 reactions + the resting face), transparent).
import React, { useLayoutEffect } from "react";
import { AbsoluteFill, Composition, registerRoot, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env, type Style3 } from "./kitc/build";
import { drop, puff, sparkle } from "./kitc/props_dt";
import { applySiteLight } from "./kitc/paint";
import { DIM, local, type Pose3, type V3, type Face } from "./kitc/skeleton";
import { CAST, MOUTHS, type Member } from "./cast_dt";
const L: V3 = [0.5, 0.42, 0.76], D = 17, T = 0.45, dl = (g: number, r: number, u: number, f: number): V3 => local([0, 0, 0], g, r, u, f);
/** the Short's own resting stance (acting.ts `stance`), on a flat floor */
function stance(g: number, handR: V3, handL: V3, face: Face, extra: Partial<Pose3> = {}): Pose3 {
  const c = local([0, 1.21, 0], g, 0.1, 0, 0), f: V3 = [0, 0.034, 0];
  return { hips: c, turn: g, footR: { p: local(f, g, 0.3, 0, 0), heading: g - 0.6 }, footL: { p: local(f, g, -0.44, DIM.foot * Math.sin(T), 0.22), heading: g + 0.55, toe: T }, kneePoleR: dl(g, 0.9, 0, 0.45), kneePoleL: dl(g, -0.25, 0, 1),
    handR: local(c, g, ...handR), handL: local(c, g, ...handL), elbowPoleR: dl(g, 1, -0.2, -0.3), elbowPoleL: dl(g, -1, -0.2, -0.3), face, ...extra };
}
type Look = "old" | "rest" | "bored" | "shock";
function poseOf(m: Member, k: Look): Pose3 {
  if (k === "old") return stance(0, [0.42, 0.3, 0.12], [-0.42, 0.3, 0.12], m.old.face);
  if (k === "shock") {   // a hop, everything flies up; the prop leaves the hand
    const heavy = m.id === "haru", g = -0.08, c: V3 = [0.02, heavy ? 1.34 : 1.42, 0], ar = heavy ? 1.12 : 0.98;
    const free = { tamu: { p: [-1.2, 3.83, 0.1] as V3, rot: 0.45 }, haru: { p: [0.9, 3.2, 0.2] as V3, rot: -0.28 }, bek: { p: [-1.02, 3.04, 0.1] as V3, rot: Math.PI + 0.14 } }[m.id];
    return { hips: c, turn: g, lean: [heavy ? 0.04 : 0.1, -0.05], bend: [-0.07, 0], head: { dy: 0.07, hatY: 0.035, flare: 1, tilt: 0.05 }, coat: 1,
      footR: { p: local(c, g, 0.62, -1.02, 0.1), heading: g - 1.3, toe: 0.5 }, footL: { p: local(c, g, heavy ? -0.55 : -0.42, -0.86, 0.2), heading: g + 1.3, toe: 0.75 }, kneePoleR: dl(g, 1, 0.4, 0.4), kneePoleL: dl(g, -1, 0.5, 0.5),
      handR: local(c, g, ar, 1.5, 0.2), handL: local(c, g, -ar, 1.42, 0.2), elbowPoleR: dl(g, 0.6, -1, 0), elbowPoleL: dl(g, -0.6, -1, 0), jugFree: free, face: m.shock };
  }
  const b = k === "bored", slump: Partial<Pose3> = { lean: [-0.09, 0], bend: [0.11, 0], head: { tilt: -0.2, dy: -0.05, dx: 0.05, turn: 0.5 }, jugSwing: 0.02 };
  if (m.id === "tamu") return b ? stance(0.42, [0.62, 0.3, 0.25], [-0.44, 0.4, 0.1], m.bored, slump) : stance(0, [0.72, 0.38, 0.15], [-0.47, 0.5, 0.06], m.rest, { lean: [0.03, 0], head: { tilt: -0.04 } });
  if (m.id === "haru") return b ? stance(0.36, [0.58, 0.42, 0.2], [-0.78, 0.62, 0.35], m.bored, { ...slump, propRot: -0.6 }) : stance(0, [0.6, 0.5, 0.12], [-0.92, 0.92, 0.4], m.rest, { lean: [-0.03, 0], head: { tilt: 0.03 }, propRot: -0.25, elbowPoleL: dl(0, -1, -0.9, -0.2) });
  return b ? stance(0.42, [0.72, 0.24, 0.3], [-0.42, 0.34, 0.1], m.bored, { ...slump, propRot: -0.05 }) : stance(0, [0.8, 0.22, 0.2], [-0.42, 0.46, 0.08], m.rest, { lean: [-0.09, 0], bend: [0.05, 0], head: { tilt: -0.06 }, propRot: -0.09 });
}
const EXTRA: Record<string, [number, number, number, number][]> = {   // water and sweat: x, y, size, tilt
  tamu: [[-1.02, 3.98, 0.08, -0.35], [-0.8, 3.78, 0.055, -0.8], [-1.3, 3.94, 0.045, 0.3], [-0.78, 4.02, 0.05, -0.6], [-0.56, 2.6, 0.055, 0.8], [0.68, 2.8, 0.065, -0.9]],
  haru: [[-0.95, 4.2, 0.1, 0.7], [-1.15, 3.85, 0.075, 1.0], [0.9, 3.42, 0.08, -0.8]], bek: [[-0.62, 3.3, 0.06, 0.8], [0.78, 3.05, 0.08, -0.8], [1.16, 3.3, 0.06, -0.9]] };
const SH = { ground: 0, shadow: "#4a293b", shadowStrength: 0.5, shadowLength: 1.7 };
function build(m: Member, k: Look, cam: V3, over?: { style?: Partial<Style3>; face?: Face }): THREE.Group {
  const g = new THREE.Group(), p = over ? { ...stance(0, [0.5, 0.42, 0.12], [-0.5, 0.42, 0.12], m.rest), lean: [0, 0] as [number, number] } : poseOf(m, k); if (over?.face) p.face = over.face; const c = buildCharacter(p, { ...(k === "old" ? m.old.style : m.style), ...over?.style }, { cam, light: L, ...SH } as Env); g.add(c); g.userData.c = c;
  if (k === "shock" && !over) for (const [x, y, r, a] of EXTRA[m.id]) { const d = drop(r, L); d.position.set(x, y, 0.5); d.rotation.z = a; g.add(d); }
  applySiteLight(g, { color: "#fff0dc", ambient: k === "old" ? "#a9bedd" : "#c3cbe2" }); return g;
}
const useScene = (make: () => { gs: THREE.Group[]; cam: V3; at: V3; half: number }) => {
  const { scene, camera, invalidate } = useThree(), cam = camera as THREE.PerspectiveCamera;
  useLayoutEffect(() => { const { gs, cam: c, at, half } = make(); cam.position.set(...c); cam.fov = (2 * Math.atan(half / D) * 180) / Math.PI; cam.near = 1; cam.far = 60; cam.lookAt(...at); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); gs.forEach((g) => scene.add(g)); invalidate(); return () => gs.forEach((g) => { scene.remove(g); disposeCharacter(g.userData.c); }); });
  return null;
};
/** a plain painted wall and floor in the first Short's colours; the feet stand 0.88 of the half height below the middle */
const Back: React.FC<{ hot: boolean; w: number; h: number }> = ({ hot, w, h }) => {
  const y = h * 0.777, wav = (k: number) => { let d = `M0 ${k}`; for (let i = 0; i <= w / 80; i++) d += ` L${i * 80} ${k + 7 * Math.sin(i * 1.7 + k)}`; return d; }, cx = w / 2;
  return <svg width={w} height={h} style={{ position: "absolute" }}>
    <defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={hot ? "#F6B84A" : "#8FC3CF"} /><stop offset="1" stopColor={hot ? "#FBE0A0" : "#F3E2BF"} /></linearGradient><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#D9BB8C" /><stop offset="1" stopColor="#C4A273" /></linearGradient></defs>
    <rect width={w} height={h} fill="url(#w)" />
    {hot && Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * Math.PI * 2 + 0.1; return <path key={i} d={`M${cx} 560 L${cx + 1500 * Math.cos(a)} ${560 + 1500 * Math.sin(a)} L${cx + 1500 * Math.cos(a + 0.19)} ${560 + 1500 * Math.sin(a + 0.19)}Z`} fill="#FFF3CF" opacity={0.55} />; })}
    <path d={`M0 ${y} Q${w / 4} ${y - 34} ${w / 2} ${y - 6} T${w} ${y - 14} V${h} H0Z`} fill="url(#f)" />
    {[0.82, 0.887, 0.947].map((k) => <path key={k} d={wav(h * k)} stroke="#A98659" strokeWidth={4} fill="none" opacity={0.6} strokeLinejoin="round" />)}
  </svg>;
};
const LOOKS: Look[] = ["old", "rest", "bored", "shock"], HALF = { tamu: 2.33, haru: 3.0, bek: 2.62 };
const CellScene: React.FC = () => { const F = useCurrentFrame(); return useScene(() => { const m = CAST[Math.floor(F / 4)], h = HALF[m.id], cam: V3 = [0, 2.3, D]; return { gs: [build(m, LOOKS[F % 4], cam)], cam, at: [0, 0.88 * h, 0], half: h }; }); };
const Cells: React.FC = () => <AbsoluteFill><Back hot={useCurrentFrame() % 4 === 3} w={960} h={1500} /><ThreeCanvas width={960} height={1500} gl={{ antialias: true, alpha: true }}><CellScene /></ThreeCanvas></AbsoluteFill>;
const LineScene: React.FC = () => { const F = useCurrentFrame(); return useScene(() => { const cam: V3 = [0, 2.3, D]; return { cam, at: [0, 2.24, 0], half: 2.55, gs: ([[0, -2.95], [1, 0.1], [2, 3.15]] as const).map(([i, x]) => { const g = build(CAST[i], "rest", [-x, 2.3, D]); g.position.x = x; if (F) g.userData.c.children.forEach((o: THREE.Object3D) => { if (o.renderOrder < 0 || (o.renderOrder === 0 && (o as THREE.Mesh).isMesh && ((o as THREE.Mesh).material as THREE.Material).depthWrite === false)) o.visible = false; }); return g; }) }; }); };
const Lineup: React.FC = () => { const F = useCurrentFrame(); return <AbsoluteFill>{F === 0 ? <Back hot={false} w={2400} h={1350} /> : <AbsoluteFill style={{ background: "#FBE0A0" }} />}<AbsoluteFill style={{ filter: F ? "brightness(0)" : undefined }}><ThreeCanvas width={2400} height={1350} gl={{ antialias: true, alpha: true }}><LineScene /></ThreeCanvas></AbsoluteFill></AbsoluteFill>; };
/** reaction kit: 0 flush, 1 sweat, 2 steam, 3 sparkle, 4 prop swap */
function reaction(m: Member, i: number, cam: V3): THREE.Group {
  const r = m.rest, calm = { ...r, mouthTilt: 0, mouthScale: 1, browsL: undefined }, bh = r.brows!.height, s = m.style.size ?? 1, hy = (1.21 + 1.08 + 0.45) * s;
  const face: Face = [{ ...calm, upperLid: 0, mouth: "smile", mouthScale: 1.1, glance: [0.02, 0.012], brows: { ang: 0.24, height: bh } }, { ...calm, upperLid: 0, mouth: "wavy", pupil: 0.65, brows: { ang: 0.26, height: bh } }, { ...calm, upperLid: 0.24, mouth: "grit", brows: { ang: -0.28, height: bh - 0.03 } }, { ...calm, eyes: "arc", upperLid: 0, mouth: "laugh" },
    m.id === "tamu" ? { ...calm, mouth: "blep", glance: [0, -0.03] } : m.id === "haru" ? { ...calm, upperLid: 0, wink: undefined, eyes: "line", mouth: "o", mouthScale: 1.2, lens: { side: 1, color: "#F6E2B8" }, brows: { ang: 0.05, height: bh + 0.06 } } : { ...calm, eyes: "line", specs: "#A8652F", mouth: "sly", mouthScale: 1.1, brows: { ang: 0.05, height: 0.07 } }][i] as Face;
  const style: Partial<Style3> = i === 0 || i === 2 ? { skin: m.flush } : i === 4 && m.id === "tamu" ? { jugOnHead: true, hat: { ...(m.style.hat as any), ends: 0.02 } } : {};
  const g = build(m, "rest", cam, { style: { ...style, prop: undefined, jugR: undefined }, face }), add = (o: THREE.Object3D, x: number, y: number, rz = 0) => { o.position.set(x * s, hy + y * s, 0.75 * s); o.rotation.z = rz; o.scale.multiplyScalar(s); g.add(o); };
  if (i === 1) { add(drop(0.075, L), -0.56, 0.2, 0.5); add(drop(0.055, L), -0.64, -0.06, 0.8); add(drop(0.07, L), 0.62, -0.02, -0.7); }
  if (i === 2) for (const d of [-1, 1]) { const o = puff(0.085, L), b = puff(0.04, L); add(o, d * 0.8, 0.08, d < 0 ? Math.PI : 0); add(b, d * 0.6, 0.0); }
  if (i === 3) { add(sparkle(0.15), -0.68, 0.34); add(sparkle(0.09), -0.66, -0.16); add(sparkle(0.12), 0.74, 0.42); add(sparkle(0.09), 0.68, -0.24); }
  applySiteLight(g, { color: "#fff0dc", ambient: "#c3cbe2" }); return g;
}
const HeadScene: React.FC = () => { const F = useCurrentFrame(); return useScene(() => { const m = CAST[Math.floor(F / 18)], i = F % 18, s = m.style.size ?? 1, cam: V3 = [0, 2.3, D], y = 2.93 * s; return { cam, at: [0, y, 0], half: 1.06 * s, gs: [i < 12 || i === 17 ? build(m, "rest", cam, { face: i === 17 ? m.rest : MOUTHS[i][1](m), style: { prop: undefined, jugR: undefined } }) : reaction(m, i - 12, cam)] }; }); };
const Heads: React.FC = () => <ThreeCanvas width={440} height={420} gl={{ antialias: true, alpha: true }}><HeadScene /></ThreeCanvas>;
registerRoot(() => <><Composition id="Cells" component={Cells} durationInFrames={12} fps={30} width={960} height={1500} /><Composition id="Lineup" component={Lineup} durationInFrames={2} fps={30} width={2400} height={1350} /><Composition id="Heads" component={Heads} durationInFrames={54} fps={30} width={440} height={420} /></>);
