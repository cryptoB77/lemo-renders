// silly-science-1 · THE SHOT. C4 renders the SET only: no characters yet (they arrive at C6), no captions on the set still.
//   npx remotion still shorts/silly-science-1/index.ts DesertSet out/set_540.png --frame=0 --scale=0.5 --gl=angle
// Order inside a frame: place the camera -> light and living elements with that camera -> (C6: the characters).
import React, { useEffect, useLayoutEffect, useMemo, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { buildCharacter, disposeCharacter, type Env } from "./kitc/build";
import { addSkeletonOverlay } from "./kitc/debug";
import { mountWorld } from "./world";
import { desertCam, LINEUP, MARKS_VIEW, D_SCALE } from "./layout";
import { SCENE, LINEUP_ACTORS, DONKEY_SCENE, LINEUP_DONKEY, donkeyPose, floorD, type Actor } from "./acting";
import { buildDonkey, disposeDonkey } from "./donkey";
import { actorsAt, donkeyPose7, type Actor7 } from "./acting7";
import { Sequence } from "remotion";
import { MechanismInsert } from "./Insert";
import { INSERT8 } from "./camera8";
import { buildProps7, disposeProps7 } from "./props7";
import { storyF } from "./story";
import { previewCam } from "./preview";
import { filmCam } from "./camera8";
import { groundD } from "./acting";

/** the kit shifts the body's contact blob away from env.light; with the paint-light cheat it must follow the REAL key instead.
 *  Same numbers as kit/character/build.ts (0.22 D, or 0.36 D x shadowLength turned away from the light when the light is low). */
const fixBodyShadow = (g: THREE.Object3D, cheat: Env, real: Env) => {
  const dir = (l: [number, number, number]) => { const x = -l[0], z = -l[2], n = Math.hypot(x, z) || 1; return [x / n, z / n]; };
  const [cx, cz] = dir(cheat.light), [rx, rz] = dir(real.light), st = real.shadowLength ?? 1, k = st > 1 ? 0.36 * st : 0.22;
  g.children.forEach((o) => { if (o.renderOrder !== -1 || !(o as THREE.Mesh).isMesh) return;
    o.position.x += (rx - cx) * k; o.position.z += (rz - cz) * k; if (st > 1) o.rotation.y = Math.atan2(rx, rz); });
};

export type DesertProps = { captions?: boolean; debug?: "none" | "keyoff" | "mask";
  /** C6: false = the set only (the approved C5 still, byte-identical); true = the cast on their marks */ cast?: boolean;
  /** C6 character stills: the line-up row and its own square-on camera */ lineup?: boolean; skeleton?: boolean;
  /** C6 placement still: the scene cast seen from high above every mark */ marks?: boolean;
  /** C7: the animated film world (story clock, acting, props); preview = the C7 still camera (NOT the C8 camera) */ c7?: boolean; preview?: boolean;
  /** verification stills only (C7 round 2 fixes): a fixed look camera, metres; never used by the film */ look?: { pos: [number, number, number]; target: [number, number, number]; fov: number };
  /** C8: the film camera (camera8.ts filmCam), the real shot list */ film?: boolean;
  /** fix round 2026-12-24 F4: video frame n shows story-clock frame n x speed (1.12 = the film 1.12x faster, fractional frames, nothing dropped or blended) */ speed?: number };
// debug is a MEASUREMENT aid only (CB1): "keyoff" = sun off, every surface as it looks in shadow; "mask" = flat ids (sand red, statue green)

type InnerProps = { debug: NonNullable<DesertProps["debug"]>; cast: boolean; lineup: boolean; skeleton: boolean; marks: boolean; c7: boolean; preview: boolean; look?: DesertProps["look"]; film: boolean; speed: number };
const Inner: React.FC<InnerProps> = ({ debug, cast, lineup, skeleton, marks, c7, preview, look, film, speed }) => {
  const F = useCurrentFrame() * speed, Fs = c7 ? storyF(F) : F;
  const { camera, scene, gl, advance } = useThree(), cam = camera as THREE.PerspectiveCamera;
  const W = useMemo(() => mountWorld(scene, gl, cast), [scene, gl, cast]);
  const [handle] = useState(() => delayRender("sky and textures"));
  useEffect(() => { (async () => { try { await W.load(); } catch (e) { console.error(e); }
    advance(performance.now()); requestAnimationFrame(() => { advance(performance.now()); continueRender(handle); }); })(); }, [W, handle, advance]);

  const s = look ? { ...look, roll: 0 } : film ? filmCam(F) : preview ? previewCam(Fs) : lineup ? { pos: LINEUP.cam, target: LINEUP.target, fov: LINEUP.fov, roll: 0 }
    : marks ? { pos: MARKS_VIEW.cam, target: MARKS_VIEW.target, fov: MARKS_VIEW.fov, roll: 0 } : desertCam(F);
  const cp = new THREE.Vector3(...s.pos), tp = new THREE.Vector3(...s.target);
  const fwd = tp.clone().sub(cp).normalize();
  const up = new THREE.Vector3(0, 1, 0).applyAxisAngle(fwd, THREE.MathUtils.degToRad(s.roll));
  cam.position.copy(cp); cam.up.copy(up); cam.lookAt(tp);
  cam.fov = s.fov; cam.near = 0.05; cam.far = 2500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();

  const e = W.update(F, cam);
  if (c7) W.story7(Fs);
  if (debug !== "none") W.debugMode(debug);

  // C6 the characters: camera and key light in the group's space (D), one build per frame (pure function of the frame)
  const actors: Actor[] = !cast ? [] : lineup ? LINEUP_ACTORS : SCENE;
  const don = !cast ? null : lineup ? LINEUP_DONKEY : DONKEY_SCENE;
  const camD = W.chars.worldToLocal(cam.position.clone()), qInv = W.chars.getWorldQuaternion(new THREE.Quaternion()).invert();
  const keyD = new THREE.Vector3(...e.character.key.dir).applyQuaternion(qInv);
  const env = (ground: number): Env => ({ cam: [camD.x, camD.y, camD.z], light: [keyD.x, keyD.y, keyD.z], ground,
    shadow: e.character.shadow, shadowStrength: e.character.shadowStrength, shadowLength: e.character.shadowLength });
  // C6 round 1, MUST 5 (set_spec 6: the face is the brightest thing, L* 96-99): the late sun is BEHIND the cast for most of the
  // orbit, so the kit shaded every face in lilac (Tamu L* 62 at the loop frame). The characters' paint light is a cartoon cheat:
  // the key's height, swung round to the camera's side of each character (CHAR_FRONT of the way). The SET keeps the real sun,
  // and so do the contact shadows (fixBodyShadow puts the body blob back on the side away from the real sun).
  const CHAR_FRONT = 0.7;
  const charEnv = (a: { at: [number, number]; ground: number }): Env => {
    const e0 = env(a.ground), px = a.at[0] / D_SCALE, pz = a.at[1] / D_SCALE;
    const tc = new THREE.Vector2(camD.x - px, camD.z - pz).normalize(), kh = new THREE.Vector2(keyD.x, keyD.z), kl = kh.length();
    const h = kh.clone().normalize().multiplyScalar(1 - CHAR_FRONT).add(tc.multiplyScalar(CHAR_FRONT)).normalize().multiplyScalar(kl);
    const v = new THREE.Vector3(h.x, keyD.y, h.y).normalize();
    return { ...e0, light: [v.x, v.y, v.z] };
  };
  useLayoutEffect(() => {
    if (!cast) return;
    if (c7) {   // C7: the animated cast (story frame Fs), the props in motion, the falls rotated about their pivots
      const camV = new THREE.Vector3(camD.x, camD.y, camD.z), cD: [number, number, number] = [camD.x, camD.y, camD.z];
      const built: THREE.Object3D[] = [], chars: THREE.Object3D[] = [];
      actorsAt(Fs).forEach((a: Actor7) => {   // C10: the row-12 haulers join inside shot S5
        const at = a.at(Fs), base = { at, ground: groundD(at) }, ce = charEnv(base), pose = a.pose(Fs, cD), st = a.style(Fs), fl = a.fall?.(Fs);
        if (fl && fl.ang > 0.001) {
          const Dv = new THREE.Vector3(fl.dir[0], 0, fl.dir[1]), n = new THREE.Vector3(Dv.z, 0, -Dv.x).normalize();
          const q = new THREE.Quaternion().setFromAxisAngle(n, fl.ang), qi = q.clone().invert(), P = new THREE.Vector3(...fl.pivot);
          const cl = camV.clone().sub(P).applyQuaternion(qi).add(P), ll = new THREE.Vector3(...ce.light).applyQuaternion(qi);
          const g = buildCharacter(pose, st, { ...ce, cam: [cl.x, cl.y, cl.z], light: [ll.x, ll.y, ll.z] });
          if (fl.ang > 0.25) g.children.forEach((o) => { if (o.renderOrder === -1) o.visible = false; });
          const wrap = new THREE.Group(), mid = new THREE.Group(); wrap.position.copy(P); wrap.quaternion.copy(q); mid.position.copy(P).negate();
          mid.add(g); wrap.add(mid); wrap.userData.char = g; chars.push(wrap);
        } else { const g = buildCharacter(pose, st, ce); fixBodyShadow(g, ce, env(base.ground)); g.userData.char = g; chars.push(g); }
      });
      const dp = donkeyPose7(Fs), dAt: [number, number] = [dp.at[0] * D_SCALE, dp.at[2] * D_SCALE];
      const d = buildDonkey(dp, { ...charEnv({ at: dAt, ground: 0 }), floor: floorD, shadowFrom: env(0).light });
      chars.forEach((g) => W.chars.add(g)); W.chars.add(d);
      const pr = buildProps7(Fs, cD); W.root.add(pr); built.push(pr);
      W.siteLight(W.chars, e);
      return () => { chars.forEach((g) => { W.chars.remove(g); disposeCharacter(g.userData.char as THREE.Object3D); }); W.chars.remove(d); disposeDonkey(d);
        built.forEach((b) => { W.root.remove(b); disposeProps7(b); }); };
    }
    const gs = actors.map((a) => { const g = buildCharacter(a.pose(F), a.style, charEnv(a)); fixBodyShadow(g, charEnv(a), env(a.ground)); if (skeleton) addSkeletonOverlay(g); return g; });
    const d = don ? buildDonkey(donkeyPose(F, don.at, don.heading), { ...charEnv({ at: don.at, ground: 0 }), floor: floorD, shadowFrom: env(0).light }) : null;
    gs.forEach((g) => W.chars.add(g)); if (d) W.chars.add(d);
    W.siteLight(W.chars, e);
    return () => { gs.forEach((g) => { W.chars.remove(g); disposeCharacter(g); }); if (d) { W.chars.remove(d); disposeDonkey(d); } };
  });
  return null;
};

export const Desert: React.FC<DesertProps> = ({ debug = "none", cast = false, lineup = false, skeleton = false, marks = false, c7 = false, preview = false, look, film = false, speed = 1 }) => {
  const { width, height } = useVideoConfig(), Fv = useCurrentFrame() * speed;
  return (
  <AbsoluteFill style={{ backgroundColor: "#cfe3f2" }}>
    <ThreeCanvas width={width} height={height} shadows gl={{ antialias: true, stencil: false, powerPreference: "high-performance" }} camera={{ fov: 50, near: 0.05, far: 2500 }}>
      <Inner debug={debug} cast={cast} lineup={lineup} skeleton={skeleton} marks={marks} c7={c7} preview={preview} look={look} film={film} speed={speed} />
    </ThreeCanvas>
    {/* C10 owner Q1 "A": the wet half of the mechanism insert over the film at f1537-1583 (hard cuts in and out) */}
    {film && speed === 1 && <Sequence from={INSERT8[0]} durationInFrames={INSERT8[1] - INSERT8[0]} layout="none"><AbsoluteFill><MechanismInsert offset={58} /></AbsoluteFill></Sequence>}
    {film && speed !== 1 && Fv >= INSERT8[0] && Fv < INSERT8[1] && <AbsoluteFill><MechanismInsert offset={58} at={Fv - INSERT8[0]} /></AbsoluteFill>}
    {/* very soft vignette, corner/centre ~0.95 (look_and_light 4) */}
    {debug === "none" &&
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 82% 72% at 50% 48%, rgba(0,0,0,0) 64%, rgba(74,41,59,0.17) 100%)", pointerEvents: "none" }} />}
  </AbsoluteFill>
  );
};
