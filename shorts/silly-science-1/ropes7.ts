// silly-science-1 · C7 THE ROPES, as pure polylines in world metres (the shot draws tubes through them; checks.ts measures them).
// Thick ropes (P5): the C6 rest shape -> lifted into the haulers' hands (rows 15-16) -> snapped in the middle (row 19) -> lying.
// Thin rope (P6): from W1, tied to the runner nose, lying on the road -> taken by the line (row 22) -> carried in the glide -> dropped.
// Every point is draped: never under the road, the sand, the mound or the wave.
import { ROAD, floorY } from "./layout";
import * as S from "./story";
import { pullY, thinHand, thinHeld } from "./acting7";

type M3 = [number, number, number];
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const drape = (F: number, x: number, y: number, z: number, r: number) =>
  Math.max(y, floorY(x, z) + r + 0.004, ROAD.rise + S.moundSurface(F, x, z) + r, ROAD.rise + S.waveSurface(F, x, z) + r);
const samples = (x0: number, x1: number, n: number) => Array.from({ length: n + 1 }, (_, i) => x0 + (x1 - x0) * i / n);

/** the rest shape of the thick rope incl. its far tail lying on the sand (C6 shape up to its last control point) */
const restAt = (side: number, x: number) => {
  const { b } = S.ropeEnds(side);
  if (x >= b[0]) return S.restY(side, x);
  return S.mix(b[1], ROAD.rise + S.ROPE_R, clamp((b[0] - x) / 1.0));
};
export function thickRope(side: number, F: number): M3[][] {
  const { a } = S.ropeEnds(side), r = S.ROPE_R, endX = S.THICK_END_X;
  const g = S.ramp(F, 858, 872);
  const P = (x: number, y: number, dx = 0): M3 => { const z = S.lineZ(x, side); return [x + dx, drape(F, x + dx, y, z, r), z]; };
  if (F < S.B.snapped) return [samples(a[0], endX, 120).map((x) => P(x, S.mix(restAt(side, x), pullY(side, x), g)))];
  const whip = S.ramp(F, S.B.snapped, S.B.snapped + 6), fallA = S.ramp(F, S.B.snapped, S.B.snapped + 10), fallB = S.ramp(F, S.B.snapped + 1, S.B.snapped + 16);
  const hx = S.haulX(F);
  // the sledge's piece: tied at the runner nose, its cut end whips back, it drops and is dragged along by the glide
  const xe = S.SNAP_X + 0.55 * whip;
  const sled = samples(a[0], xe, 16).map((x) => P(x, S.mix(pullY(side, x), 0, fallA), hx));
  if (S.inW1(F)) {   // the haulers' piece, laid straight along the verge in W1 (out of the haul path and the thin-rope lanes)
    const z = side * 1.42;
    return [sled, samples(-3.6, endX, 60).map((x): M3 => [x, floorY(x, z) + r + 0.004, z])];
  }
  const xs = S.SNAP_X - 0.7 * whip;
  return [sled, samples(xs, endX, 100).map((x) => P(x, S.mix(pullY(side, x), 0, fallB)))];
}

/** the thin rope after W1: supports = the runner-nose tie, each hauler's hand (held) or the road under it, the far end */
export function thinRope(F: number): M3[] | null {
  if (!S.inW1(F)) return null;
  const r = S.THIN_R, n = S.nose(F), sup: [number, number][] = [[n, ROAD.rise + 0.18]];
  S.LINE_ORDER.forEach((id, i) => {
    const h = thinHand(i, F); void thinHeld; sup.push([h[0], F >= S.thinGrab(i) && !S.inW2(F) ? h[1] : ROAD.rise + r]);
  });
  sup.push([S.THIN_END(F), ROAD.rise + r]);
  sup.sort((p, q) => q[0] - p[0]);
  const yAt = (x: number) => { for (let i = 1; i < sup.length; i++) { const [x0, y0] = sup[i - 1], [x1, y1] = sup[i]; if (x <= x0 && x >= x1) return S.mix(y0, y1, (x0 - x) / (x0 - x1 || 1)); } return ROAD.rise + r; };
  return samples(n, S.THIN_END(F), 220).map((x): M3 => [x, drape(F, x, yAt(x), 0, r), 0]);
}
