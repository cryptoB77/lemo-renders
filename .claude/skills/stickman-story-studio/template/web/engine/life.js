// Idle life and big-action helpers (master prompt step 10, motion rules 3 and 5). World applies idle() to EVERY character.
// A person with {still: true} is left alone (a corpse, a statue, a painting): the gate lists them for the reviewer.
const hh = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const LID = [0.5, 1, 1, 0.5];
/** eyelid 0 open .. 1 shut: a 4-frame blink every 0.7-2.4 s */
export const blinkAt = (f, seed) => {
  let s = Math.round(-60 * hh(seed, 9));
  for (let n = 0; s <= f && n < 2000; n++) { const k = f - s; if (k >= 0 && k < 4) return LID[k]; s += Math.round(22 + 50 * hh(seed * 31 + n, 13)); }
  return 0;
};
/** breathing bob (metres) + small sway (radians of card roll) */
export const idle = (f, seed) => ({ dy: 0.006 * Math.sin(f * 0.21 + seed * 1.7), roll: 0.010 * Math.sin(f * 0.11 + seed * 2.3) });
/** one person with idle life applied (walkers and sitters keep their own height) */
export const alive = (P, f) => {
  if (P.still) return P;
  const seed = P.seed ?? 1, i = idle(f, seed);
  const opts = P.opts?.blink === undefined ? { ...P.opts, blink: blinkAt(f, seed * 7) } : P.opts;
  return { ...P, opts, y: P.y + (P.side || P.noBob ? 0 : i.dy), roll: (P.roll ?? 0) + (P.side ? 0 : i.roll) };
};
/** big action: 0..1 progress with wind-up (goes backwards first), overshoot, settle. Multiply your move by it. */
export const act = (f, f0, dur = 12) => {
  const t = (f - f0) / dur, W = 0.35;
  if (t <= -W) return 0;
  if (t < 0) return -0.15 * Math.sin((Math.PI / 2) * ((t + W) / W));      // wind-up
  if (t < 1) { const u = t * t * (3 - 2 * t); return -0.15 + 1.27 * u; }  // action, to 1.12
  if (t < 1.6) { const u = (t - 1) / 0.6; return 1.12 - 0.12 * u * u * (3 - 2 * u); } // settle
  return 1;
};
/** stamps and seals: a 2-frame dip (multiply your drop by it); add a dust puff fx and a thump at the same frame */
export const stampDip = (f, f0) => (f === f0 ? 1 : f === f0 + 1 ? 0.5 : 0);
