// Double Take · step 2: the approved cast in new poses, as see-through pictures for the banners and profile pictures.
// Compositions: Sprites (1800x1800, 290 px per unit, feet line at y = 2.5 units below the middle) and Faces (1400x1400 close-ups).
import React, { useLayoutEffect } from "react";
import { Composition, registerRoot, useCurrentFrame } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env, type Style3 } from "./kitc/build";
import { mallet, scroll } from "./kitc/props_dt";
import { applySiteLight } from "./kitc/paint";
import { DIM, local, type Pose3, type V3, type Face } from "./kitc/skeleton";
import { TAMU2 as TA, HARU2 as HA, BEK2 as BE, type Member } from "./cast_dt";
const L: V3 = [0.5, 0.42, 0.76], D = 17, T = 0.45, dl = (g: number, r: number, u: number, f: number): V3 => local([0, 0, 0], g, r, u, f);
function stance(g: number, handR: V3, handL: V3, face: Face, extra: Partial<Pose3> = {}): Pose3 {
  const c = local([0, 1.21, 0], g, 0.1, 0, 0), f: V3 = [0, 0.034, 0];
  return { hips: c, turn: g, footR: { p: local(f, g, 0.3, 0, 0), heading: g - 0.6 }, footL: { p: local(f, g, -0.44, DIM.foot * Math.sin(T), 0.22), heading: g + 0.55, toe: T }, kneePoleR: dl(g, 0.9, 0, 0.45), kneePoleL: dl(g, -0.25, 0, 1),
    handR: local(c, g, ...handR), handL: local(c, g, ...handL), elbowPoleR: dl(g, 1, -0.2, -0.3), elbowPoleL: dl(g, -1, -0.2, -0.3), face, ...extra };
}
/** off the ground: hips in the air, feet given relative to the hips */
function air(g: number, handR: V3, handL: V3, footR: V3, footL: V3, face: Face, extra: Partial<Pose3> = {}): Pose3 {
  const c: V3 = [0, 1.5, 0];
  return { hips: c, turn: g, footR: { p: local(c, g, ...footR), heading: g - 1.2, toe: 0.6 }, footL: { p: local(c, g, ...footL), heading: g + 1.2, toe: 0.7 }, kneePoleR: dl(g, 1, 0.4, 0.5), kneePoleL: dl(g, -1, 0.4, 0.5), handR: local(c, g, ...handR), handL: local(c, g, ...handL), elbowPoleR: dl(g, 0.6, -1, 0), elbowPoleL: dl(g, -0.6, -1, 0), face, ...extra };
}
const fly = { flare: 1, dy: 0.05, hatY: 0.03 }, look = (f: Face, x: number, y = 0): Face => ({ ...f, glance: [x, y] });
type Cell = { m: Member; pose: Pose3; style?: Partial<Style3> } | "scroll" | "mallet";
const G = 0.42;   // turned towards image right; the bored / first look is turned the other way
export const CELLS: Cell[] = [
  /* 0 Tamu pours, gapes at the palm */ { m: TA, pose: stance(0.18, [0.5, 0.42, 0.1], [-1.3, 1.02, 0.3], look(TA.shock, 0.042, -0.01), { lean: [0.1, 0], head: { ...fly, tilt: 0.08 }, coat: 1, jugSwing: -2.1 }), style: { jugR: { rich: true, scale: 1.0, left: true } } },
  /* 1 Bek leans on the mallet, double take */ { m: BE, pose: stance(0.2, [0.78, 0.22, 0.2], [-0.14, 0.7, 0.55], look(BE.shock, 0.042, -0.01), { lean: [0.08, 0], head: { ...fly, tilt: 0.08 }, coat: 1, propRot: -0.05 }) },
  /* 2 Bek, the bored first look, turned away */ { m: BE, pose: stance(-G, [0.78, 0.22, 0.2], [-0.42, 0.46, 0.08], { ...BE.bored, glance: [-0.03, 0] }, { head: { tilt: 0.14, turn: -0.5 } }), style: { prop: undefined } },
  /* 3 Haru hangs by the collar */ { m: HA, pose: air(-0.1, [0.98, 0.25, 0.3], [-1.0, 0.45, 0.3], [1.0, -0.62, 0.2], [-0.2, -0.98, 0.2], look(HA.shock, 0.03, -0.03), { lean: [-0.08, 0], head: { ...fly, tilt: -0.1 }, coat: 1 }), style: { prop: undefined } },
  "scroll",
  /* 5 Tamu, jug in hand, double take */ { m: TA, pose: stance(0.2, [0.7, 0.5, 0.2], [-0.92, 1.35, 0.2], look(TA.shock, 0.042, 0), { lean: [0.06, 0], head: { ...fly, tilt: 0.08 }, coat: 1, footL: { p: local([0, 0.034, 0], 0.2, -0.18, DIM.foot * Math.sin(T), 0.22), heading: 0.75, toe: T }, jugSwing: 0.35 }) },
  /* 6 Tamu, bored first look */ { m: TA, pose: stance(-G, [0.5, 0.42, 0.1], [-0.47, 0.5, 0.06], { ...TA.bored, glance: [-0.03, 0] }, { head: { tilt: 0.14, turn: -0.5 } }), style: { jugR: undefined } },
  /* 7 Bek has just hit the hydrant; the grin is gone */ { m: BE, pose: stance(0.25, [0.48, 0.42, 0.1], [-0.5, 0.78, 0.45], look(BE.shock, 0.042, 0), { lean: [0.14, 0], head: { ...fly, tilt: 0.06 }, coat: 1, footL: { p: local([0, 0.034, 0], 0.25, -0.2, DIM.foot * Math.sin(T), 0.22), heading: 0.8, toe: T }, propRot: 1.42 }), style: { prop: { t: "mallet", hand: "L", scale: 0.78 } } },
  /* 8 Bek, the grin a moment earlier */ { m: BE, pose: stance(-0.1, [0.5, 0.42, 0.1], [-0.42, 0.46, 0.08], { ...BE.rest, mouth: "teeth", mouthScale: 1.1, brows: { ang: -0.2, height: 0.05 }, browsL: { ang: -0.05, height: 0.09 } }, { head: { tilt: 0.1 } }), style: { prop: undefined } },
  /* 9 Haru swept off his feet (turned on his back in the picture) */ { m: HA, pose: air(-0.1, [1.1, 0.3, 0.3], [-1.05, 1.5, 0.2], [0.75, -0.85, 0.2], [-0.62, -0.95, 0.3], look(HA.shock, -0.01, 0.012), { footR: { p: local([0, 1.5, 0], -0.1, 0.75, -0.85, 0.2), heading: -1.5, toe: 0 }, footL: { p: local([0, 1.5, 0], -0.1, -0.5, -0.95, 0.3), heading: 1.5, toe: 0 }, lean: [-0.06, 0], head: { ...fly, tilt: -0.16 }, coat: 1 }), style: { prop: undefined } },
  /* 10 Bek has just let the mallet fly, arm still out */ { m: BE, pose: stance(0.25, [0.48, 0.42, 0.1], [-1.12, 0.62, 0.3], look(BE.shock, 0.042, 0), { lean: [0.12, 0], head: { ...fly, tilt: 0.06 }, coat: 1, footL: { p: local([0, 0.034, 0], 0.25, -0.2, DIM.foot * Math.sin(T), 0.22), heading: 0.8, toe: T } }), style: { prop: undefined } },
  /* 11 Haru, hit from the side, legs and arms thrown the other way */ { m: HA, pose: air(-0.1, [0.95, 1.55, 0.2], [-1.15, 1.3, 0.2], [0.12, -1.0, 0.2], [-0.82, -0.72, 0.3], look(HA.shock, -0.035, 0.012), { footR: { p: local([0, 1.5, 0], -0.1, 0.12, -1.0, 0.2), heading: 1.5, toe: 0 }, footL: { p: local([0, 1.5, 0], -0.1, -0.82, -0.72, 0.3), heading: 1.5, toe: 0 }, lean: [-0.06, 0], head: { ...fly, tilt: -0.1 }, coat: 1 }), style: { prop: undefined } },
  "mallet",
];
/** close-ups: 0 Tamu (profile A), 1 Tamu, 2 Haru, 3 Bek looking at the splash between them */
const FACES_: { m: Member; g: number; gl: [number, number]; tilt: number }[] = [{ m: TA, g: 0, gl: [0, 0], tilt: 0.05 }, { m: TA, g: 0.12, gl: [0.02, 0.016], tilt: -0.12 }, { m: HA, g: 0, gl: [0, -0.03], tilt: 0 }, { m: BE, g: -0.12, gl: [-0.02, 0.016], tilt: 0.12 }];
const useCell = (mk: () => { c: Cell; half: number; at: V3 }) => {
  const { scene, camera, invalidate } = useThree(), cam = camera as THREE.PerspectiveCamera;
  useLayoutEffect(() => {
    const { c, half, at } = mk(), eye: V3 = [0, at[1], D]; cam.position.set(...eye); cam.fov = (2 * Math.atan(half / D) * 180) / Math.PI; cam.near = 1; cam.far = 60; cam.lookAt(...at); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const all = new THREE.Group(); let g: THREE.Group | null = null;
    if (c === "scroll") { const o = scroll(L); o.scale.setScalar(3); o.position.set(-0.4, 2.1, 0); all.add(o); }
    else if (c === "mallet") { const o = mallet(L); o.scale.setScalar(2); o.position.set(0, 3.7, 0); all.add(o); }
    else { g = buildCharacter(c.pose, { ...c.m.style, ...c.style }, { cam: eye, light: L, ground: -50, shadow: "#4a293b", shadowStrength: 0, shadowLength: 0 } as Env); all.add(g); }
    applySiteLight(all, { color: "#fff0dc", ambient: "#c3cbe2" }); scene.add(all); invalidate(); return () => { scene.remove(all); if (g) disposeCharacter(g); };
  });
  return null;
};
const SpriteScene: React.FC = () => { const F = useCurrentFrame(); return useCell(() => ({ c: CELLS[F], half: 900 / 290, at: [0, 2.5, 0] })); };
const FaceScene: React.FC = () => { const F = useCurrentFrame(); return useCell(() => { const f = FACES_[F], s = f.m.style.size ?? 1; return { c: { m: f.m, pose: stance(f.g, [0.5, 0.42, 0.12], [-0.5, 0.42, 0.12], look(f.m.shock, ...f.gl), { lean: [0, 0], head: { ...fly, tilt: f.tilt }, coat: 1 }), style: { prop: undefined, jugR: undefined } }, half: (F ? 1.7 : 1.34) * s, at: [0, (F ? 2.3 : 3.0) * s, 0] }; }); };
/** logo heads, no body: 0 shock (as approved), 1 friendly grin, 2 wide grin, 3 cheeky grin with one brow up */
const GR = { ...TA.rest, mouth: "teeth" as const, mouthTilt: 0 }, H = TA.rest.brows!.height ?? 0;
const LOGO: { f: Face; tilt: number; flare: number }[] = [{ f: TA.shock, tilt: 0.05, flare: 1 }, { f: { ...GR, mouthScale: 1.3 }, tilt: 0.04, flare: 0.35 }, { f: { ...GR, mouthScale: 1.6, upperLid: 0.12, brows: { ang: -0.06, height: H + 0.035 } }, tilt: -0.05, flare: 0.35 },
  { f: { ...GR, mouthScale: 1.3, mouthTilt: 0.14, glance: [0.03, 0], upperLid: 0.24, brows: { ang: -0.05, height: H - 0.015 }, browsL: { ang: 0.16, height: H + 0.09 } }, tilt: 0.12, flare: 0.35 }];
const LogoScene: React.FC = () => { const F = useCurrentFrame(); return useCell(() => ({ c: { m: TA, pose: stance(0, [0.5, 0.42, 0.12], [-0.5, 0.42, 0.12], LOGO[F].f, { lean: [0, 0], head: { flare: LOGO[F].flare, tilt: LOGO[F].tilt } }), style: { prop: undefined, jugR: undefined, headOnly: true } }, half: 1.34, at: [0, 3.0, 0] })); };
const wrap = (S: React.FC, n: number): React.FC => () => <ThreeCanvas width={n} height={n} gl={{ antialias: true, alpha: true }}><S /></ThreeCanvas>;
const Sprites = wrap(SpriteScene, 1800), Faces = wrap(FaceScene, 1400), Logo = wrap(LogoScene, 1400);
registerRoot(() => <><Composition id="Sprites" component={Sprites} durationInFrames={CELLS.length} fps={30} width={1800} height={1800} /><Composition id="Faces" component={Faces} durationInFrames={FACES_.length} fps={30} width={1400} height={1400} /><Composition id="Logo" component={Logo} durationInFrames={LOGO.length} fps={30} width={1400} height={1400} /></>);
