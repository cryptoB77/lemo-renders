// Crow court · THE PLACE AS NUMBERS. Metres, y up. The audience side is +z, the back wall is -z. One court, one lane behind its gate,
// and four small places far away on the x axis (store room, park, print world), each drawn only when it is on screen.
import type { V3 } from "../../checkers/camera_check";
export const WIDTH = 1080, HEIGHT = 1920, FPS = 30, FRAMES = 1914, D_SCALE = 0.5;
/** true standing heights (m): 3.245 D x size x 0.5 for the approved cast; the hat is not counted */
export const H = { tamu: 1.5, haru: 2.11, bek: 1.72, king: 1.75, cook: 1.7, crow: 0.86, tiger: 1.2, /* code look: on its hind feet on the floor of a 1 m pit, as drawn: face 0.1 m above the rim */ folk: 1.5, researcher: 1.65 };

// ---- the dock and its pit (centre of the court) ----
export const PIT = { half: 0.55, depth: 1.0, doorT: 0.06 }, DOCK = { r: 1.02, bars: 20, barH: 1.5 };
export const TIGER_FEET: V3 = [0.02, -0.93, 0.0];              // it rears up on its hind legs in the pit
/** code look: the pit is turned 45 degrees, one corner towards the camera; its half diagonal */
export const PIT_R = PIT.half * Math.SQRT2;
/** and turned a little further, so that corner looks at the hook camera */
export const PIT_YAW = (15 * Math.PI) / 180;
export const pitP = (x: number, z: number): [number, number] => [x * Math.cos(PIT_YAW) + z * Math.sin(PIT_YAW), -x * Math.sin(PIT_YAW) + z * Math.cos(PIT_YAW)];
// ---- left of the dock: witness stand and chair ----
export const POST = { at: [-1.19, -0.85] as [number, number], w: 0.5, h: 1.0, /** code look, frames 0-91: the post stands as tall as in the target */ hook: 1.95 }, LEVER_KNOB: V3 = [-0.7, 2.15, -0.8];
/** where the lever turns (painted with the crow) */
export const LEVER_BASE: V3 = [-1.12, 1.42, -0.56];
export const CHAIR: V3 = [-1.99, 0, -0.7];
// ---- right of the dock: cushion pillar, sack, dungeon door ----
export const PILLAR = { at: [1.72, 0.55] as [number, number], h: 1.12 }, CUSHION: V3 = [1.72, 1.22, 0.55], SACK: V3 = [2.2, 0, 0.98], SIGN: V3 = [0.44, 4.12, -2.2];
export const DUNGEON = { at: [4.9, 0, -2.2] as V3, yaw: -Math.atan2(0.9, 0.43), w: 1.7, h: 2.9 };   // yaw: the door looks at the dock
export const DOOR_N: V3 = [-0.902, 0, 0.431], MAT: V3 = [4.05, 0.03, -1.79];
// ---- the high bench (behind the dock) ----
export const BENCH = { x0: -0.55, x1: 3.35, z0: -2.2, z1: -4.3, h: 5.2, floor: 4.05 };
export const HARU_AT: V3 = [1.4, BENCH.floor, -3.1], BOOK: V3 = [1.4, 5.75, -2.55], PORTRAIT: V3 = [0.42, 5.78, -3.8];
// ---- walls, balcony, gate, spectators, rail ----
export const WALL = { left: -8, right: 6.2, back: -9, front: 9.5, h: 5.6 }, GATE = { x: -2.2, w: 2.3, h: 3.3 };
export const BALCONY = { x0: 4.35, x1: 6.2, z0: -0.9, z1: 2.1, y: 3.9 }, KING_BALC: V3 = [4.9, 3.9, 0.45], COOK_BALC: V3 = [5.5, 3.9, 1.05];
export const FOLK: V3[] = [-7.2, -6.2, -5.2, -4.2].flatMap((x, i): V3[] => [[x, 0.25, -3.5], [x + 0.45, 0.95, -4.6 - 0.02 * i]]);
export const RAIL = { z: 2.9, x0: 1.05, x1: 4.75, h: 1.0 };
// ---- other places ----
export const STORE = 40, PARK = -60, PRINT = 100;
/** the lane: everything of frame 0 that comes back in the last frame, moved by LOOP */
export const LOOP: V3 = [-1.2, 0.35, -19];
export const BOX = { x: POST.at[0] + LOOP[0], z: POST.at[1] + LOOP[2] - 0.22, h: POST.h + LOOP[1], w: 0.96, d: 0.95 };
export const BOARD = { w: 1.1, h: 1.96, at: [PRINT, 1.3, 0] as V3 };
export const TALLY: V3 = [PARK, 0.8, 12];
/** the crow stands near the front edge of the lid, exactly where the post was */
export const LID: V3 = [BOX.x, BOX.h, BOX.z + 0.22];
