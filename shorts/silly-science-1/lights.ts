// silly-science-1 · THE LIGHT: ONE preset only - exterior late afternoon, sun low behind camera-left.
// set_spec.md section 3. The owner's cast notes said "noon"; the production sheet and the script's sunset
// deadline said low sun. Late afternoon was chosen and flagged at C4. look_and_light.md allows one preset
// per time of day, and this film has exactly one, so there is no blend machinery here.
import * as THREE from "three";
import { palette, mountLight, paintedSky, setSky, type Light } from "../../kit/light";

export type Hour = "lateAfternoon";

/** what the character system reads every frame (kit/character/paint applySiteLight) */
export type CharacterLight = { key: { dir: [number, number, number]; color: string; strength: number };
  shadow: string; shadowStrength: number; shadowLength: number; color: string; ambient: string };

export const PRESET = {
  hdr: "sky/kloppenheim_06_puresky_2k.hdr",
  /** sun low behind camera-left, 20 deg elevation (set_spec 3) */
  sun: [-0.62, 0.34, 0.71] as [number, number, number],
  strength: 1.25 * 4.5,           // strong warm key: contrast must come from bright SUNLIT sand, not from a lifted fill
  fill: 0.42 * 2.45,              // shadow side depth now comes from env, not from starving the fill
  warm: "#fff6e4",                // CB1/D4: near-white warm key (was #ffd9a0): the yellow key alone put lit sand at b* +31 whatever the albedo, so no shadow could sit in the +2..+12 band
  soft: 1.7,
  skyCol: "#d0a49a",              // CB1/D4: rose fill from above = the colour of every up-facing shadow (was blue #86aed6: grey-blue shadows, a* -5.7)
  groundCol: "#966660",           // CB1/D4: plum-rose bounce = the statue's shade faces (was #6e4a62: statue shade b* +4, separation +35)
  env: 0.16, bg: 1.0, blur: 0,   // the HDRI was filling the shadows and flattening L90-L50
  fog: [38, 210] as [number, number],   // far dunes must lighten, not go dark
  fogColor: "#dfe7f0",            // haze lightens AND cools the far dunes
  painted: { top: "#7fb2dc", hor: "#ffe6c6", halo: 0.55 },  // lighter, less saturated: the deep blue cost L50 and blew C90
  /** coloured shadows, never grey: look_and_light 4 day value */
  character: { shadow: "#4a293b", strength: 0.5, length: 1.7, color: "#fff0dc", ambient: "#a9bedd" },
  expo: 1.0,
} as const;

export type Lights = { light: Light; load: (url: string) => Promise<void>; frame: () => { sun: THREE.Vector3; sunCol: THREE.Color; character: CharacterLight } };

export const mountLights = (scene: THREE.Scene, gl: THREE.WebGLRenderer): Lights => {
  const P = palette("#efe2c4", "#2f7f96", "#ffb050");           // white, steel = the teal jug, accent = warm
  P.shadow = new THREE.Color(PRESET.character.shadow);          // #4a293b plum: the set shadows, not just the cast
  const light = mountLight(scene, gl, P, { sun: PRESET.sun, strength: PRESET.strength, fill: PRESET.fill,
    warm: PRESET.warm, soft: PRESET.soft, map: 4096, skyCol: PRESET.skyCol, groundCol: PRESET.groundCol });
  scene.fog = new THREE.Fog(new THREE.Color(PRESET.fogColor), PRESET.fog[0], PRESET.fog[1]);

  // painted sky over the HDRI: gradient + a low warm halo (set_spec 3)
  const PP = palette("#efe2c4", "#2f7f96", "#ffb050");
  PP.skyTop = new THREE.Color(PRESET.painted.top); PP.horizon = new THREE.Color(PRESET.painted.hor);
  const paint = paintedSky(scene, PP, light.sunDir, { halo: PRESET.painted.halo });
  paint.renderOrder = -9;

  return {
    light,
    load: async (url: string) => {
      await setSky(scene, gl, url, new THREE.Vector3(...PRESET.sun).normalize(), { env: PRESET.env, bg: PRESET.bg, blur: PRESET.blur, envCap: 3 });
    },
    frame: () => {
      const sun = new THREE.Vector3(...PRESET.sun).normalize();
      const sunCol = light.sun.color.clone();
      const character: CharacterLight = {
        key: { dir: [sun.x, sun.y, sun.z], color: `#${sunCol.getHexString()}`, strength: light.sun.intensity },
        shadow: PRESET.character.shadow, shadowStrength: PRESET.character.strength,
        shadowLength: PRESET.character.length, color: PRESET.character.color, ambient: PRESET.character.ambient,
      };
      return { sun, sunCol, character };
    },
  };
};

export const skyUrl = (sf: (p: string) => string) => sf(PRESET.hdr);
