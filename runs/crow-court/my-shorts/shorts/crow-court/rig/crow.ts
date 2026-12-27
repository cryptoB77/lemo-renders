// Crow court · RIG, THE CROW. Drawing coordinates 900 a metre, feet at (480, 1000), looking right. Parts: tail, leg, body, wing1 + wing2 (near and
// far), head, beakUp, beakLow. The eye and the brow are drawn live, so every look works on a painted head too.
import { INK, line, shape, ik, type C2, type Joint, type P2, type Part, type Sheet } from "./puppet";
export const CROW_PPM = 900, CROW_FEET: P2 = [480, 1000];
const B = "#262d49", D = "#1a1f35", R = "#8fa6dc", S = "#171c31";
const WING1 = 215, WING2 = 235, SHOULDER: P2 = [520, 590];
const wing2 = (c: C2, top: string) => { shape(c, "M-34 -34 C40 -62 150 -58 214 -30 C246 -14 262 8 262 30 L222 26 L246 74 L190 44 L204 104 L146 56 L146 124 L90 62 L72 126 L22 60 C-20 50 -44 10 -34 -34 Z", top, { rim: R, shade: S }); for (const d of ["M60 -10 L206 -4", "M40 16 L172 30", "M20 36 L120 48"]) line(c, d, 5, "#0c0f1d"); };
const wing1 = (c: C2, top: string) => { shape(c, "M-46 -30 C10 -76 150 -70 240 -40 C262 0 244 44 214 62 L196 110 L160 66 L134 128 L100 74 L66 122 L40 66 C-20 60 -60 20 -46 -30 Z", top, { rim: R, shade: S }); line(c, "M30 10 C80 24 130 24 190 14", 5, "#0c0f1d"); };
export const CROW: Sheet = {
  tail: { box: [80, 740, 440, 1030], pivot: [390, 830], draw: (c) => { shape(c, "M330 768 L120 905 L150 930 L110 985 L205 960 L215 1002 L300 930 L420 850 Z", D, { rim: R }); line(c, "M150 930 L330 830", 5, "#0c0f1d"); line(c, "M205 960 L370 850", 5, "#0c0f1d"); line(c, "M205 960 L236 990 L262 958", 7, "#8fa6dc"); } },
  leg: { box: [400, 830, 580, 1018], pivot: [500, 860], draw: (c) => { const f = "M500 846 L494 985 M448 1002 L494 984 L542 1002 M494 984 L506 1006"; line(c, f, 21); line(c, "M500 846 L494 985 M448 1002 L494 984 L542 1002", 9, "#7b8194"); } },
  body: { box: [280, 310, 680, 915], pivot: [460, 870], draw: (c) => {
    shape(c, "M462 350 C446 470 344 540 314 660 C292 785 340 888 450 895 C566 890 626 800 612 668 C604 588 626 510 640 400 Z", B, { rim: R, shade: S });
    shape(c, "M556 446 L630 474 L602 498 L650 530 L604 544 L640 590 L588 580 L604 626 L548 588 Z", D, { ink: 6 });   // scruffy throat
    for (const d of ["M400 760 C430 790 470 800 510 796", "M430 830 C460 846 500 848 530 838"]) line(c, d, 5, "#0c0f1d"); } },
  wing1: { box: [-70, -90, 280, 145], pivot: [0, 0], draw: (c) => wing1(c, B) }, wing2: { box: [-60, -80, 285, 145], pivot: [0, 0], draw: (c) => wing2(c, B) },
  far1: { box: [-70, -90, 280, 145], pivot: [0, 0], draw: (c) => wing1(c, D) }, far2: { box: [-60, -80, 285, 145], pivot: [0, 0], draw: (c) => wing2(c, D) },
  head: { box: [420, 170, 710, 480], pivot: [548, 410], draw: (c) => { shape(c, "M450 356 C436 270 496 222 566 226 L540 190 L584 216 L590 182 L608 230 C668 240 700 292 694 350 C688 424 622 458 558 452 C496 448 458 416 450 356 Z", B, { rim: R, shade: S }); } },
  beakUp: { box: [610, 270, 870, 520], pivot: [650, 350], draw: (c) => { shape(c, "M640 288 C738 292 808 368 854 504 C804 462 744 426 630 398 C652 366 656 328 640 288 Z", "#8b909c", { rim: "#d5dae6", shade: "#6b707e" }); line(c, "M700 330 L716 340", 7); } },
  beakLow: { box: [590, 365, 830, 500], pivot: [640, 396], draw: (c) => { shape(c, "M626 386 C700 402 756 430 806 480 C744 478 680 460 614 428 Z", "#767b89", { rim: "#a9afbd", ink: 8 }); } },
};
export interface CrowPose { body?: number; head?: number; turnHead?: boolean; beak?: number; tail?: number; legs?: [number, number] | null; /** drawing coordinates the near wing's tip reaches for */ reach?: P2; /** the far wing reaches for the same point */ both?: boolean; /** order of the near wing: 45 = in front of the lever while the body stays behind it */ gripZ?: number; /** the far wing alone, raised to this point (the oath) */ oath?: P2; /** the figure mirrored in the eye: 1 = only a shape, 2 = with Haru's bare face */ mirror?: 0 | 1 | 2; /** flight: up-beat angle, both wings open */ flap?: number; look?: P2; blink?: number; mad?: number; squat?: number }
const eye = (look: P2, blink: number, mad: number): { key: string; part: Part } => { const q = (v: number) => Math.round(v * 10) / 10, [lx, ly] = [q(look[0]), q(look[1])], b = q(blink), m = q(mad); return { key: `eye${lx},${ly},${b},${m}`, part: { box: [525, 240, 690, 400], pivot: [548, 410], res: 2.5, draw: (c) => {
  const e = new Path2D(); e.ellipse(610, 324, 47, 43 * (1 - 0.85 * b), 0.1, 0, 7); c.save(); c.clip(e); c.fillStyle = "#FFF9EF"; c.fill(e); c.fillStyle = "#15100e"; const px = 616 + lx * 20, py = 330 + ly * 18; c.beginPath(); c.arc(px, py, 17, 0, 7); c.fill(); c.fillStyle = "#fff"; c.beginPath(); c.arc(px - 6, py - 7, 5.5, 0, 7); c.fill();
  c.fillStyle = "#1f2640"; c.beginPath(); c.moveTo(540, 250); c.lineTo(680, 250); c.lineTo(680, 322 + 14 * m); c.lineTo(540, 296 - 12 * m); c.fill(); c.restore(); c.lineWidth = 7; c.strokeStyle = INK; c.stroke(e); line(c, `M556 ${298 - 12 * m} L670 ${322 + 14 * m}`, 15); } } }; };

/** the eye in the macro shots: a wide pupil like a dark window, and in it the thief: robe with a gold edge, sack on the shoulder, no headwrap */
const mirrorEye = (k: 1 | 2): { key: string; part: Part } => ({ key: `mirror${k}`, part: { box: [525, 240, 690, 400], pivot: [548, 410], res: 9, draw: (c) => {
  const e = new Path2D(); e.ellipse(610, 324, 47, 43, 0.1, 0, 7); c.save(); c.clip(e); c.fillStyle = "#FFF9EF"; c.fill(e); const cx = 613, cy = 327, r = 36, w = new Path2D(); w.arc(cx, cy, r, 0, 7); c.save(); c.clip(w);
  const q = c.createRadialGradient(cx + 4, cy - 2, 2, cx, cy, r); q.addColorStop(0, "#ffd58a"); q.addColorStop(0.55, "#d98a3c"); q.addColorStop(1, "#3a2148"); c.fillStyle = q; c.fill(w);
  const f = (d: string, col: string) => { c.fillStyle = col; c.fill(new Path2D(d)); }, K = "#15101c";
  c.translate(603, 307); c.scale(0.84, 0.84); c.translate(-611, -295);   // the whole figure stays below the brow
  f("M616 312 C628 292 656 298 658 322 C660 344 640 352 626 342 C617 335 613 322 616 312 Z", K); f("M619 314 C629 297 652 302 654 322 C655 340 639 347 628 338 C620 332 616 322 619 314 Z", "#c79a5c"); line(c, "M630 312 C640 316 646 324 646 332", 2, "#8d6a3a");   // the sack
  f("M610 314 C598 316 592 332 586 366 L640 366 C634 334 626 316 614 314 Z", K); line(c, "M611 317 C609 332 607 348 606 366", 1.6, "#E2AE3A"); line(c, "M615 317 C617 332 619 348 621 366", 1.6, "#E2AE3A"); line(c, "M624 330 C628 326 626 321 618 321", 5, K);   // robe, arm holding the sack
  c.beginPath(); c.arc(611, 306, 10.5, 0, 7); c.fillStyle = k === 2 ? "#C98552" : K; c.fill(); if (k === 2) { c.lineWidth = 1.4; c.strokeStyle = INK; c.stroke(); for (const s of [-1, 1]) { c.fillStyle = "#fff"; c.beginPath(); c.ellipse(611 + s * 3.6, 303.5, 2.5, 2.9, 0, 0, 7); c.fill(); c.fillStyle = "#15100e"; c.beginPath(); c.arc(611 + s * 3.4, 304, 1.3, 0, 7); c.fill(); } line(c, "M611 309.4 C607 307 604 309 601.5 312 M611 309.4 C615 307 618 309 620.5 312", 2.2); }
  c.restore(); c.fillStyle = "#fff"; c.beginPath(); c.arc(cx - 20, cy - 20, 6, 0, 7); c.fill(); c.fillStyle = "#1f2640"; c.beginPath(); c.moveTo(540, 250); c.lineTo(680, 250); c.lineTo(680, 304); c.lineTo(540, 284); c.fill(); c.restore(); c.lineWidth = 7; c.strokeStyle = INK; c.stroke(e); line(c, "M556 286 L670 306", 13); } } });

/** the crow's joints for a pose; the root stands on its feet */
export const crowJoints = (p: CrowPose): Joint => {
  const sq = (p.squat ?? 0) * 95, body = p.body ?? 0, legs = p.legs === undefined ? [0, 0] : p.legs;
  // the target is given in standing coordinates: undo the body's turn before the arm is solved
  const inBody = (t: P2): P2 => { const o: P2 = [460, 870 + sq], dx = t[0] - o[0], dy = t[1] - o[1], c = Math.cos(-body), s = Math.sin(-body); return [460 + dx * c - dy * s, 870 + dx * s + dy * c]; };
  let n1 = 1.98, n2 = -0.06, f1: number | null = null, f2 = 0;
  if (p.reach) { const r = ik(SHOULDER, inBody(p.reach), WING1, WING2, -1); n1 = r.r1; n2 = r.r2; }
  if (p.reach && p.both) { const r = ik([590, 580], inBody([p.reach[0] + 6, p.reach[1] - 34]), WING1, WING2, 1); f1 = r.r1; f2 = r.r2; }
  if (p.oath) { const r = ik([590, 580], inBody(p.oath), WING1, WING2, -1); f1 = r.r1; f2 = r.r2; }
  if (p.flap !== undefined) { n1 = -2.75 - 0.85 * p.flap; n2 = 0.3 + 0.45 * p.flap; f1 = -0.5 + 0.75 * p.flap; f2 = -0.3 - 0.45 * p.flap; }
  const head: Joint = { part: "head", rot: p.head ?? 0, z: 3, scale: p.turnHead ? [-1, 1] : undefined, kids: [{ part: "beakLow", rot: 0.62 * (p.beak ?? 0), z: 1 }, { part: "beakUp", rot: -0.16 * (p.beak ?? 0), z: 2 }, { live: p.mirror ? mirrorEye(p.mirror) : eye(p.look ?? [0.2, 0.2], p.blink ?? 0, p.mad ?? 0.4), z: 3 }] };
  return { at: CROW_FEET, kids: [
    ...(legs ? [{ part: "leg", at: [430, 860 + sq] as P2, rot: legs[0], z: 0, scale: [1, 1 - sq / 260] as P2 }, { part: "leg", at: [522, 860 + sq] as P2, rot: legs[1], z: 1, scale: [1, 1 - sq / 260] as P2 }] : []),
    { part: "body", at: [460, 870 + sq], rot: body, z: 3, kids: [{ part: "tail", rot: p.tail ?? 0, z: -1 },
      f1 !== null && { part: "far1", at: [590, 580], rot: f1, z: -2, kids: [{ part: "far2", at: [WING1, 0], rot: f2, z: 1 }] }, head,
      { part: "wing1", at: SHOULDER, rot: n1, z: p.gripZ ?? 8, scale: p.reach || p.flap !== undefined ? undefined : [1, -1], kids: [{ part: "wing2", at: [WING1, 0], rot: n2, z: 1 }] }] },
  ] };
};
