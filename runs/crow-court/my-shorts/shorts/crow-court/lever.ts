// Crow court · THE LEVER, what it does to the doors, and who holds it. Pure functions of the frame.
import type { V3 } from "../../checkers/camera_check";
import { LEVER_AXLE, LEVER_KNOB } from "./layout";
const k01 = (F: number, a: number, b: number) => Math.max(0, Math.min(1, (F - a) / (b - a))), sm = (t: number) => t * t * (3 - 2 * t);
/** THE LEVER CLOSES THE DOORS (owner, 27 Dec, 12:12). How far the crow has hauled it, 0 to 1: two heaves in 1b, stuck against Haru's sleeve in 1c, free from 76, home on 84 */
export const SLEEVE_SLIPS = 76;
export const leverPull = (F: number) => F < 38 ? 0.05 * sm(k01(F, 17, 24)) * (1 - 0.5 * k01(F, 26, 34)) : F < 62 ? 0.025 + 0.135 * sm(k01(F, 40, 46)) + 0.16 * sm(k01(F, 52, 58)) : F < SLEEVE_SLIPS ? 0.32 + 0.05 * sm(k01(F, 63, 67)) - 0.03 * sm(k01(F, 68, 72)) : F < 84 ? 0.34 + 0.66 * k01(F, SLEEVE_SLIPS, 84) ** 1.7 : F < 86 ? 1 : 1 - 0.65 * sm(k01(F, 86, 90)) - 0.35 * sm(k01(F, 96, 106));   // the crow lets go and it springs back; the doors stay latched
export const LEVER_SWING = 0.42;   // rad, towards the crow
/** a point on the lever, k = 0 axle, 1 = knob */
export const onLever = (F: number, k: number): V3 => { const a = leverPull(F) * LEVER_SWING, x = LEVER_KNOB[0] - LEVER_AXLE[0], y = LEVER_KNOB[1] - LEVER_AXLE[1], c = Math.cos(a), s = Math.sin(a); return [LEVER_AXLE[0] + k * (x * c - y * s), LEVER_AXLE[1] + k * (x * s + y * c), LEVER_AXLE[2] + k * (LEVER_KNOB[2] - LEVER_AXLE[2])]; };
/** opening of the trapdoor in degrees: it follows the lever and nothing else; shut on 84 (2.8 s). In 2a the tiger bumps it from below */
export const bump = (F: number) => (F < 95 || F >= 113 ? 0 : Math.abs(Math.sin((Math.PI * (F - 95)) / 9)) * (F < 104 ? 1 : 0.55));
export const doorDeg = (F: number) => (F < 84 ? 106 * (1 - leverPull(F)) : 8 * bump(F));
