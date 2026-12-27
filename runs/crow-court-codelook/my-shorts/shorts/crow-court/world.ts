// Crow court · THE WORLD: sky, sun, places, and the state of every moving part of the set on each frame.
import * as THREE from "three";
import { mountLight, palette } from "../../kit/light";
import { INK } from "../../kit/ink";
import { buildCourt, wave } from "./court";
import { buildPlaces } from "./places";
import { placeAt, type Place } from "./stage";
import { BENCH, BOOK, DUNGEON, DOCK, DOOR_N } from "./layout";
import { cv } from "./textures";
import { painted } from "./look/set";

const k01 = (F: number, a: number, b: number) => Math.max(0, Math.min(1, (F - a) / (b - a))), sm = (t: number) => t * t * (3 - 2 * t);
/** opening of the trapdoor in degrees: upright from frame 0, they start to fall in 1b and slam on 84 (2.8 s); the front one is open again in 19a only if the shot needs it */
export const doorDeg = (F: number) => (F < 40 ? 118 - 5 * k01(F, 0, 40) : F < 84 ? 113 * (1 - k01(F, 44, 84) ** 2.3) : F < 90 ? 2.2 * Math.exp(-(F - 84) * 0.5) * Math.abs(Math.sin((F - 84) * 1.3)) : 0);
export const barsUp = (F: number) => (F < 84 ? 0 : F < 93 ? Math.min(1, 1.12 * Math.sin((k01(F, 84, 91) * Math.PI) / 2)) - 0.12 * k01(F, 91, 93) * 0 : 1);
/** dungeon door in degrees: shut, open in 2c, almost shut again, wider in 11b */
export const dungeonDeg = (F: number) => (F < 177 ? 0 : F < 992 ? 78 * sm(k01(F, 178, 200)) : 78 + 34 * sm(k01(F, 1024, 1046)));
/** torch-gold light from the dungeon (0-1): 2c, 11a, 11b */
export const gold = (F: number) => (F >= 177 && F < 229 ? sm(k01(F, 178, 198)) : F >= 992 && F < 1065 ? 0.35 + 0.65 * sm(k01(F, 992, 1004)) : 0);

type Pre = { sun: [number, number, number]; col: string; k: number; sky: string; ground: string; fill: number; bounce: number; env: number; ink: string };
const DAY: Pre = { sun: [-0.52, 0.8, -0.5], col: "#fff0cf", k: 4.1, sky: "#a99cff", ground: "#dfa6a8", fill: 1.45, bounce: 0.62, env: 0.16, ink: "#3b1a14" };
const PRE: Record<Place, Pre> = { court: DAY, lane: DAY, park: { ...DAY, sun: [-0.72, 0.62, -0.05], k: 4.6, bounce: 0.3 }, tally: { ...DAY, sun: [-0.4, 0.85, 0.35], bounce: 0.6 }, print: DAY,
  store: { sun: [-0.5, 0.75, 0.4], col: "#9db8ee", k: 1.0, sky: "#5f83cc", ground: "#6d86bd", fill: 1.2, bounce: 0.04, env: 0.05, ink: "#0b0d26" } };
export type FigureLight = { dir: [number, number, number]; color: string; ambient: string; shadow: string; strength: number };

/** painted sky: warm at the horizon, clear blue #94D5FB, deeper on top, big soft clouds that drift, a glow round the sun. Colours are written as they look on screen */
const skyDome = () => { const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { uS: { value: new THREE.Vector3(-0.5, 0.8, -0.5) }, uT: { value: 0 } },
  vertexShader: "varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); gl_Position.z = gl_Position.w; }",
  fragmentShader: `uniform vec3 uS; uniform float uT; varying vec3 vD;
  float hs(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float ns(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(hs(i), hs(i+vec2(1,0)), f.x), mix(hs(i+vec2(0,1)), hs(i+vec2(1,1)), f.x), f.y); }
  float fb(vec2 p){ float v = 0.0, a = 0.5; for (int i = 0; i < 4; i++) { v += a*ns(p); p = p*2.02 + 7.1; a *= 0.5; } return v; }
  void main(){ vec3 d = normalize(vD); float h = max(d.y, 0.0); vec3 c = mix(vec3(0.985, 0.945, 0.82), vec3(0.64, 0.86, 0.985), smoothstep(0.0, 0.2, h)); c = mix(c, vec3(0.45, 0.755, 0.965), smoothstep(0.2, 0.75, h));
    vec2 uv = d.xz / (max(d.y, 0.0) + 0.42) * 2.1 + vec2(uT * 0.004 + 5.1, 1.2); float n = fb(uv + 2.7), e = fb(uv * 3.1 + 9.0); float m = smoothstep(0.5, 0.6, n + 0.1 * (e - 0.5)) * smoothstep(0.02, 0.12, d.y);
    float up = fb(uv + 2.7 - normalize(d.xz + 1e-4) * 0.13); vec3 cl = mix(vec3(0.80, 0.89, 0.97), vec3(1.0, 0.985, 0.94), smoothstep(-0.02, 0.09, n - up + 0.03)); c = mix(c, cl, m * 0.92);
    float s = max(dot(d, normalize(uS)), 0.0); c = mix(c, vec3(1.0, 0.965, 0.83), 0.26 * pow(s, 14.0)); gl_FragColor = vec4(c, 1.0); }` });
  const o = new THREE.Mesh(new THREE.SphereGeometry(900, 48, 24), m); o.frustumCulled = false; o.renderOrder = -10; return o; };
/** soft shafts of sun (additive planes) with the slant of the real sun */
const shaftTex = () => { const [c, g] = cv(128, 512), im = g.createImageData(128, 512); for (let y = 0; y < 512; y++) for (let x = 0; x < 128; x++) { const u = x / 127, v = y / 511, a = Math.pow(Math.sin(Math.PI * u), 1.6) * Math.pow(Math.sin(Math.PI * Math.min(1, v * 1.05)), 0.8) * (0.8 + 0.2 * Math.sin(u * 23)); const i = (y * 128 + x) * 4; im.data[i] = 255; im.data[i + 1] = 226; im.data[i + 2] = 160; im.data[i + 3] = 255 * a; } g.putImageData(im, 0, 0); return new THREE.CanvasTexture(c); };

export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer, url: (p: string) => string) => {
  gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.0; gl.outputColorSpace = THREE.SRGBColorSpace;
  const P = palette("#E5C58A", "#1fb3bd", "#EDB13A"), L = mountLight(scene, gl, P, { sun: DAY.sun, strength: DAY.k, warm: DAY.col, fill: DAY.fill, skyCol: DAY.sky, groundCol: DAY.ground, soft: 1.7 });
  const bounce = new THREE.DirectionalLight("#ffdfb0", DAY.bounce); bounce.position.set(0.35, 0.3, 1); scene.add(bounce, bounce.target);
  const torch = new THREE.PointLight("#ffc24e", 0, 16, 1.3); torch.position.set(DUNGEON.at[0] + DOOR_N[0] * 0.7, 1.9, DUNGEON.at[2] + DOOR_N[2] * 0.7); scene.add(torch);
  const lantern = new THREE.PointLight("#ffb045", 0, 2.7, 1.5); scene.add(lantern);
  const dome = skyDome();   // code look: the sky is painted in look/post.ts, behind everything 
  type Built = { C: ReturnType<typeof buildCourt>; Q: ReturnType<typeof buildPlaces> }; let B: Built | null = null;
  const shafts = new THREE.Group(); let curEnv: THREE.Texture | null = null;
  return {
    built: () => B,
    load: async () => {
      for (const [n, f, w] of [["CCSign", "archivo-black-latin-400-normal", "400"]] as const) { const ff = new FontFace(n, `url(${url(`fonts/${f}.woff2`)})`, { weight: w }); (document.fonts as unknown as { add: (f: FontFace) => void }).add(await ff.load()); }
      const M = painted(); B = { C: buildCourt(M), Q: buildPlaces(M, url) }; scene.add(B.C.g, B.Q.g); scene.traverse((o) => { if (o.userData.isInk) o.visible = false; });   // lines come from look/post.ts, uneven like a brush pen
      scene.background = null; void curEnv; // code look: no downloaded sky, all light is our own
      const t = shaftTex(), m = new THREE.MeshBasicMaterial({ map: t, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false, opacity: 0.1, side: THREE.DoubleSide });
      for (const [x, z, w, r] of [[-1.9, -2.6, 1.3, 0], [-0.4, -1.5, 0.8, 0.1], [2.4, -1.9, 1.1, 0], [-4.4, -5.4, 1.6, 0]]) { const q = new THREE.Mesh(new THREE.PlaneGeometry(w, 9), m); q.position.set(x, 3.6, z); q.rotation.z = -0.52 + r; q.renderOrder = 5; shafts.add(q); } shafts.userData.noInk = true; B.C.g.add(shafts);
      await B.Q.load();
    },
    update: (F: number, cam: THREE.PerspectiveCamera) => {
      if (!B) return; const { C, Q } = B, p = placeAt(F), pre = PRE[p], t = F / 30;
      C.g.visible = p === "court" || (p === "lane" && F < 1770); Q.show(p, F); dome.visible = p !== "print" && p !== "store";
      (dome.material as THREE.ShaderMaterial).uniforms.uS.value.set(...pre.sun).normalize(); (dome.material as THREE.ShaderMaterial).uniforms.uT.value = t; INK.color.set(pre.ink);
      const gd = gold(F), sun = new THREE.Vector3(...pre.sun); L.move(sun); L.sun.color.set(pre.col).lerp(new THREE.Color("#ffc87a"), gd * 0.6); L.sun.intensity = pre.k * (1 - 0.3 * gd); L.sky.color.set(pre.sky).lerp(new THREE.Color("#ffd08a"), gd * 0.3); L.sky.groundColor.set(pre.ground); L.sky.intensity = pre.fill * (1 - 0.28 * gd);
      bounce.intensity = pre.bounce * (1 - 0.3 * gd); scene.environmentIntensity = pre.env; torch.intensity = 24 * gd * (1 + 0.04 * Math.sin(F * 1.7)); 
      lantern.intensity = p === "store" ? 1.7 * (1 + 0.03 * Math.sin(F * 1.3)) : 0; lantern.position.set(...Q.lanternAt);
      L.fit(cam, p === "court" || p === "lane" ? 24 : 12, 11);
      wave(C.flags, t); shafts.visible = false;
      const a = (doorDeg(F) * Math.PI) / 180; C.doors[0].rotation.x = a; C.doors[1].rotation.x = -a;
      C.bars.position.y = -(DOCK.barH + 0.005) * (1 - barsUp(F));   // when down, only their gold knobs stick out of the rim
      C.hinge.rotation.y = (dungeonDeg(F) * Math.PI) / 180;
      C.book.position.set(BOOK[0] - 0.95, BENCH.h + 0.17, BOOK[2]); C.book.rotation.set(-Math.PI / 2 + 0.1, 0, 0.18);   // at rest it lies on the sloped desk
    },
    /** anything that has to be fetched for this frame (the print) */
    frame: async (F: number) => { if (B) await B.Q.frame(F); },
    figureLight: (F: number): FigureLight => { const p = placeAt(F), s = PRE[p].sun, n = p === "store"; return { dir: [s[0], s[1] * 0.8, Math.abs(s[2]) * 0.55], color: n ? "#c9d4f8" : "#fff2dc", ambient: n ? "#7485c4" : "#c9c4dc", shadow: n ? "#0a1026" : "#4a293b", strength: 0.5 }; },
  };
};
