// silly-science-1 · C7 PREVIEW CAMERA, for the C7 stills ONLY (composition DesertActing). It is NOT the C8 camera: C8 designs
// the real moves, cuts and framings (O25-O29, O32). Each block frames the beat of its sentence so the acting can be judged.
import type { Shot } from "./layout";
import * as S from "./story";
import { CASTLE, SOUP, BEK_SPOT, HARU_TO, TAMU_STOP } from "./story";

type M3 = [number, number, number];
/** [from frame, target (m), yaw (rad, camera direction FROM the target, 0 = +z... use -z side = the loop camera's side), distance, height above target, fov] */
const at = (t: M3, yaw: number, dist: number, h: number, fov = 50): Shot => ({ pos: [t[0] + Math.sin(yaw) * dist, t[1] + h, t[2] + Math.cos(yaw) * dist], target: t, fov, roll: 0 });
const SIDE = Math.PI + 0.35;   // from the -z side, a little towards +x... (the loop camera's side of the road)
export function previewCam(Fs: number): Shot {
  const n = S.nose(Fs);
  if (Fs < 250) return at([-3.2, 0.75, 0.3], SIDE - 0.25, 3.4, 0.35);                     // rows 1-4 Tamu and the patch
  if (Fs < 378) return at([1.2, 2.1, 0.4], SIDE + 0.2, 9.5, 0.4);                         // row 5 statue + Haru + scroll
  if (Fs < 447) return at([-4.4, 0.85, -0.1], SIDE - 0.05, 5.6, 0.7, 55);                  // row 6 the laugh: crew + Bek big enough to read
  if (Fs < 580) return at([-1.7, 0.8, -0.9], SIDE - 0.25, 3.6, 0.35);                      // rows 7-9 Bek (and Tamu behind)
  if (Fs < 745) return at([2.6, 1.3, 1.3], Math.PI - 0.45, 4.2, -0.45, 55);              // rows 10-13 Haru, low angle, from +x (clear of the statue)
  if (Fs < 803) return at([1.4, 1.6, 1.6], Math.PI - 0.55, 6.5, 0.3, 55);                 // row 14 the throw (Haru)
  if (Fs < 833) return at([-3.6, 0.9, 2.55], SIDE - 0.45, 3.4, 2.4, 50);   // high: over the crew's heads                 // row 14 the hit (donkey)
  if (Fs < 1290) return at([-6.2, 0.9, 0.0], SIDE, 10.0, 2.2, 55);                        // rows 15-21 the haul, the snap, the fall
  if (Fs < 1313) return at([0.0, 3.6, 0.0], SIDE - 0.6, 3.0, 0.0, 45);                    // W1: the statue's face (hidden window)
  if (Fs < 1384) return at([-6.0, 0.8, 0.4], SIDE, 4.5, 0.6);                             // row 22 the thin rope
  if (Fs < 1457) return { pos: [-6.0, 2.6, -12.0], target: [n + 0.3, 1.5, 0], fov: 55, roll: 0 };   // row 23 the glide: a fixed camera pans with the sledge, the set passes
  if (Fs < 1547) return at([n - 0.4, 0.35, 0], SIDE + 0.5, 3.2, 0.25, 50);                // row 24 the wave, low
  if (Fs < 1621) return at([(CASTLE.at[0] + BEK_SPOT[0]) / 2, 0.6, (CASTLE.at[1] + BEK_SPOT[1]) / 2], SIDE - 0.15, 3.0, 3.0);   // high: over the walking line   // row 25 Bek's castle
  if (Fs < 1727) return at([n - 6, 1.0, 0], SIDE, 7.5, 1.4, 55);                          // row 26 the line
  if (Fs < 1810) return at([SOUP.at[0] + 0.3, 0.6, SOUP.at[1] + 0.2], SIDE - 0.1, 3.6, 0.6);   // row 27: Tamu turned to the camera, the pour in front   // row 27 the soup
  if (Fs < 1828) return at([SOUP.at[0], 0.1, SOUP.at[1]], SIDE, 1.4, 0.6);                // W2: the soup close (hidden window)
  if (Fs < 1900) return at([TAMU_STOP[0] + 0.7, 0.85, 0.8], Math.PI - 0.5, 3.8, 2.0);   // from +x, high: over the donkey     // rows 28-29 Tamu, Bek and the bowl
  return at([HARU_TO[0] + 0.8, 0.75, HARU_TO[1]], SIDE - 0.2, 4.4, 0.4, 55);           // rows 30-31 Haru, the jug, the donkey
}
