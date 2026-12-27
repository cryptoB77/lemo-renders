// Crow court · FIGURES, first pass. Frame 0 has simple flat stand-ins: Tamu from the approved cast engine, crow and tiger as flat drawn cards.
// Every other frame still has plain boxes of the true height (camera plan). Parts are drawn by name, so the rig can take them over.
import * as THREE from "three";
import { people } from "./shots";
import { D_SCALE, LEVER_KNOB } from "./layout";
import { FLOOR_DOCK } from "./stage";
import { TAMU2 } from "./cast/cast_dt";
import { buildCharacter, disposeCharacter } from "./cast/kitc/build";
import { applySiteLight } from "./cast/kitc/paint";
import type { Pose3 } from "./cast/kitc/skeleton";
import { cv } from "./textures";

type C2 = CanvasRenderingContext2D; type P2 = [number, number];
const INK = "#22130f";
/** filled shape with a thin sun edge on the upper left and an ink outline */
const shape = (c: C2, d: string, fill: string, o: { rim?: string; ink?: number; shade?: string } = {}) => {
  const p = new Path2D(d); c.save(); c.clip(p); c.fillStyle = o.rim ?? fill; c.fill(p); if (o.shade) { c.fillStyle = o.shade; c.fill(p); }
  c.save(); c.translate(o.rim ? 9 : 0, o.rim ? 8 : 0); c.fillStyle = fill; c.fill(p); c.restore();
  c.restore(); if (o.ink !== 0) { c.strokeStyle = INK; c.lineWidth = o.ink ?? 9; c.lineJoin = "round"; c.lineCap = "round"; c.stroke(p); }
};
const drawn = (w: number, h: number, f: (c: C2) => void) => { const [k, c] = cv(w, h); f(c); return k; };
const line = (c: C2, d: string, w: number, col = INK) => { c.strokeStyle = col; c.lineWidth = w; c.lineCap = "round"; c.lineJoin = "round"; c.stroke(new Path2D(d)); };
const card = (cvs: HTMLCanvasElement, w: number, h: number) => { const t = new THREE.CanvasTexture(cvs); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.35, toneMapped: false, side: THREE.DoubleSide })); return m; };

/** the crow, 900 px a metre, feet at (480, 1000); knob = where its wing tip rests */
const drawCrow = (c: C2, knob: P2) => {
  const B = "#262d49", D = "#1a1f35", R = "#8fa6dc", [kx, ky] = knob;
  shape(c, "M330 780 L120 905 L150 930 L110 985 L205 960 L215 1002 L300 930 L420 850 Z", D, { rim: R });
  line(c, "M150 930 L330 830", 5, "#0c0f1d"); line(c, "M205 960 L370 850", 5, "#0c0f1d");
  for (const x of [430, 520]) { line(c, `M${x} 860 L${x - 6} 985 M${x - 44} 1000 L${x - 6} 984 L${x + 40} 1000 M${x - 6} 984 L${x + 4} 1004`, 20); line(c, `M${x} 860 L${x - 6} 985 M${x - 44} 1000 L${x - 6} 984 L${x + 40} 1000`, 9, "#6d7386"); }
  shape(c, "M455 330 C420 440 330 520 305 650 C285 780 340 890 450 895 C560 890 625 790 610 660 C602 580 640 500 655 400 Z", B, { rim: R });
  shape(c, "M560 470 L618 492 L600 516 L640 540 L604 556 L632 590 L560 575 Z", D, { ink: 5 });
  shape(c, "M330 600 C290 700 285 790 330 850 L372 800 L385 850 L425 790 L450 830 C480 740 470 640 420 590 Z", D, { rim: "#5d72ab", ink: 7 });
  shape(c, `M480 560 C560 520 660 ${ky - 90} ${kx - 60} ${ky - 58} C${kx - 10} ${ky - 72} ${kx + 44} ${ky - 40} ${kx + 52} ${ky + 20} L${kx + 40} ${ky + 92} L${kx + 18} ${ky + 40} L${kx - 2} ${ky + 104} L${kx - 18} ${ky + 42} L${kx - 52} ${ky + 88} L${kx - 62} ${ky + 26} C640 ${ky + 70} 560 720 500 690 Z`, B, { rim: R });
  c.beginPath(); c.arc(kx - 4, ky - 2, 36, 0, 7); c.fillStyle = "#D8262C"; c.fill(); c.lineWidth = 7; c.strokeStyle = INK; c.stroke(); c.beginPath(); c.arc(kx - 15, ky - 14, 9, 0, 7); c.fillStyle = "#FFD9CF"; c.fill();
  shape(c, `M${kx - 40} ${ky - 60} C${kx - 6} ${ky - 74} ${kx + 40} ${ky - 44} ${kx + 46} ${ky + 8} L${kx + 30} ${ky + 34} L${kx + 12} ${ky - 20} L${kx - 16} ${ky - 30} Z`, B, { ink: 6 });
  shape(c, "M452 350 C440 270 500 222 570 226 L560 196 L596 226 C660 236 694 290 690 350 C684 420 620 452 560 448 C500 444 460 410 452 350 Z", B, { rim: R });
  shape(c, "M650 292 C730 300 800 372 846 500 C770 452 700 432 640 414 C660 380 662 330 650 292 Z", "#8b909c", { rim: "#d5dae6" }); line(c, "M646 370 C710 384 770 420 822 474", 6);
  c.beginPath(); c.ellipse(600, 326, 44, 40, 0.1, 0, 7); c.fillStyle = "#FFF9EF"; c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke(); c.beginPath(); c.arc(618, 342, 15, 0, 7); c.fillStyle = "#15100e"; c.fill(); c.beginPath(); c.arc(612, 336, 5, 0, 7); c.fillStyle = "#fff"; c.fill();
  c.save(); c.beginPath(); c.ellipse(600, 326, 46, 42, 0.1, 0, 7); c.clip(); c.fillStyle = "#1f2640"; c.beginPath(); c.moveTo(540, 270); c.lineTo(660, 270); c.lineTo(660, 338); c.lineTo(540, 296); c.fill(); c.restore(); line(c, "M548 294 L656 336", 14);
};
/** the tiger, 800 px a metre, card 1.5 x 1.3 m: head thrown back, jaws wide open to the upper right */
const drawTiger = (c: C2) => {
  const O = "#F0862A", W = "#FFF3DF", R = "#FFD48A", at = (f: () => void) => { c.save(); c.translate(352, 452); c.rotate(-0.64); f(); c.restore(); };
  shape(c, "M150 520 C130 700 120 900 130 1040 L820 1040 C800 860 740 660 690 520 Z", O, { rim: R });
  shape(c, "M470 560 C520 700 540 900 540 1040 L760 1040 C750 860 700 660 660 540 Z", W, { ink: 0 });
  for (const y of [660, 760, 860]) shape(c, `M136 ${y} C230 ${y - 6} 300 ${y + 14} 380 ${y + 50} C290 ${y + 44} 210 ${y + 40} 134 ${y + 38} Z`, INK, { ink: 0 });
  at(() => {
    shape(c, "M-120 -170 C-190 -270 -120 -320 -40 -240 Z", O, { rim: R }); // far ear
    shape(c, "M60 60 C130 40 190 60 240 100 L330 230 L250 300 L70 250 Z", "#6e1420");                                            // the mouth
    shape(c, "M90 150 C160 130 250 170 316 246 C270 290 160 280 90 230 Z", "#E8697A", { ink: 6 }); line(c, "M120 186 C190 190 250 220 290 256", 5, "#b23f55");
    shape(c, "M20 210 C110 262 210 292 300 226 C352 214 372 262 340 300 C270 372 80 372 -40 280 Z", W, { rim: "#fff" });               // lower jaw
    for (const [x, y, s, a] of [[306, 226, 62, -0.1], [240, 262, 34, 0], [196, 270, 30, 0.05]] as [number, number, number, number][]) { c.save(); c.translate(x, y); c.rotate(a); shape(c, `M${-s * 0.32} 8 L0 ${-s} L${s * 0.32} 8 Z`, "#FFFDF4", { ink: 6 }); c.restore(); }
    shape(c, "M-214 10 C-222 -120 -120 -214 10 -210 C80 -206 130 -178 176 -160 C260 -168 356 -150 372 -84 C384 -30 340 6 280 14 C210 24 140 30 96 74 C70 150 40 230 -40 280 C-150 250 -210 130 -214 10 Z", O, { rim: R });
    shape(c, "M150 -90 C230 -110 330 -110 364 -70 C376 -20 334 4 280 12 C210 22 150 26 104 62 C96 10 110 -60 150 -90 Z", W, { ink: 0 });   // muzzle
    shape(c, "M-30 60 C40 30 90 50 96 80 C76 150 40 230 -40 280 C-90 230 -80 110 -30 60 Z", W, { ink: 0 });                                  // cheek
    line(c, "M364 -62 C376 -20 334 4 280 12 C210 22 140 28 96 74", 9);
    shape(c, "M310 -146 C350 -150 384 -122 380 -84 C362 -70 322 -84 306 -110 Z", "#D9596A", { ink: 7 });
    for (const [x, y, s] of [[300, 2, 74], [226, 14, 34], [176, 24, 28]]) shape(c, `M${x - s * 0.3} ${y - 6} L${x + 4} ${y + s} L${x + s * 0.3} ${y - 8} Z`, "#FFFDF4", { ink: 6 });
    shape(c, "M-150 -40 C-250 -150 -190 -230 -92 -150 Z", O, { rim: R }); shape(c, "M-150 -78 C-196 -146 -166 -180 -118 -138 Z", "#F6B6A6", { ink: 5 });
    for (const d of ["M-20 -206 C-6 -170 6 -150 30 -132 C24 -160 24 -186 30 -206 Z", "M60 -198 C66 -172 76 -156 96 -144 C94 -166 98 -180 104 -188 Z", "M-212 40 C-160 40 -120 52 -96 74 C-130 78 -170 80 -206 84 Z", "M-196 120 C-150 112 -116 118 -92 134 C-120 146 -150 156 -176 166 Z", "M-120 220 C-90 196 -66 188 -44 190 C-56 212 -72 236 -82 252 Z"]) shape(c, d, INK, { ink: 0 });
    c.beginPath(); c.ellipse(64, -72, 58, 50, 0.2, 0, 7); c.fillStyle = "#FFF9EF"; c.fill(); c.lineWidth = 9; c.strokeStyle = INK; c.stroke(); c.beginPath(); c.ellipse(80, -82, 36, 36, 0, 0, 7); c.fillStyle = "#FFC629"; c.fill(); c.beginPath(); c.ellipse(88, -88, 13, 17, 0, 0, 7); c.fillStyle = "#15100e"; c.fill(); c.beginPath(); c.arc(80, -98, 7, 0, 7); c.fillStyle = "#fff"; c.fill(); line(c, "M4 -122 C40 -140 90 -134 124 -110", 15);
    for (const [x, y] of [[210, -40], [240, -20], [216, -6]]) { c.beginPath(); c.arc(x, y, 5, 0, 7); c.fillStyle = INK; c.fill(); }
  });
};
const drawPaw = (c: C2) => { shape(c, "M40 230 C20 120 90 40 200 40 C320 40 380 120 360 230 Z", "#F0862A", { rim: "#FFD48A" }); for (const x of [120, 200, 280]) { shape(c, `M${x - 16} 190 L${x} 250 L${x + 16} 190 Z`, "#FFFDF4", { ink: 6 }); } line(c, "M150 100 L146 190 M250 100 L254 190", 8); shape(c, "M150 44 C170 70 176 84 178 104 C192 80 200 60 206 42 Z", INK, { ink: 0 }); shape(c, "M250 52 C258 72 262 82 268 96 C280 82 288 74 296 66 Z", INK, { ink: 0 }); };

/** bored face on loose limbs: he hangs as if this happens every Tuesday */
const hanging = (): Pose3 => ({ hips: [0, 1.21, 0], turn: 0.12, lean: [0.09, 0], bend: [0.03, 0], head: { tilt: -0.12, flare: 1, hatY: 0.05 },
  footR: { p: [-0.2, 0.0, 0.06], heading: -0.9, toe: 0.75 }, footL: { p: [0.26, 0.1, 0.1], heading: 0.9, toe: 0.85 }, kneePoleR: [-0.5, 0, 1], kneePoleL: [0.6, 0, 1],
  handR: [-0.34, 1.08, 0.26], handL: [0.6, 1.2, 0.18], elbowPoleR: [-1, 0.1, 0], elbowPoleL: [1, 0.1, 0], face: { ...TAMU2.bored } });

export const standIns = (F: number, cam: THREE.PerspectiveCamera, _light: { dir: [number, number, number] }) => {
  const group = new THREE.Group(), kill: (() => void)[] = []; if (F >= 1506 && F < 1663) return { group, dispose: () => {} };
  const at = (id: string) => people(F).find((p) => p.id === id);
  if (F < 35) {
    const b = at("tamu")!, g = new THREE.Group(), rel = cam.position.clone().sub(new THREE.Vector3(b.x, b.y, b.z)).divideScalar(D_SCALE);
    const ch = buildCharacter(hanging(), { ...TAMU2.style, jugR: undefined }, { cam: [rel.x, rel.y, rel.z], light: [-0.42, 0.6, 0.68], shadowStrength: 0 }); applySiteLight(ch, { color: "#fff0dc", ambient: "#ffffff" }); g.add(ch); g.scale.setScalar(D_SCALE); g.position.set(b.x, b.y, b.z); group.add(g); kill.push(() => disposeCharacter(ch));
    const put = (m: THREE.Mesh, x: number, y: number, z: number, yaw = 0) => { m.position.set(x, y, z); m.rotation.y = yaw; group.add(m); kill.push(() => { m.geometry.dispose(); const k = m.material as THREE.MeshBasicMaterial; k.map?.dispose(); k.dispose(); }); };
    const c = at("crow")!, yaw = Math.atan2(cam.position.x - c.x, cam.position.z - c.z), n = new THREE.Vector3(Math.sin(yaw), 0, Math.cos(yaw)), r = new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw)), o = new THREE.Vector3(c.x, c.y, c.z).addScaledVector(n, 0.2);
    const k = new THREE.Vector3(...LEVER_KNOB).sub(cam.position), t = o.clone().sub(cam.position).dot(n) / k.dot(n), hit = cam.position.clone().addScaledVector(k, t).sub(o);
    const cc = drawn(1260, 1040, (x) => drawCrow(x, [480 + hit.dot(r) * 900, 1000 - hit.y * 900])), cm = card(cc, 1.4, 1040 / 900), q = o.clone().addScaledVector(r, (630 - 480) / 900); put(cm, q.x, c.y + (1000 - 520) / 900, q.z, yaw);
    put(card(drawn(1200, 1040, (x) => drawTiger(x)), 1.5, 1.3), 0.1, 0.62 - 0.65 + 0.04, -0.12);
    // air streaks above his feet, hands and head: he is dropping, not floating
    put(card(drawn(800, 1000, (y) => { y.lineCap = "round"; for (const [x, y0, y1, w] of [[262, 10, 270, 17], [350, 0, 110, 13], [470, 0, 120, 14], [170, 250, 560, 17], [640, 400, 640, 17], [240, 640, 850, 15], [560, 640, 860, 15], [398, 660, 800, 11]]) { const q = y.createLinearGradient(0, y0, 0, y1); q.addColorStop(0, "rgba(255,255,255,0)"); q.addColorStop(1, "rgba(255,255,255,0.95)"); y.strokeStyle = q; y.lineWidth = w; y.beginPath(); y.moveTo(x, y0); y.lineTo(x, y1); y.stroke(); } }), 1.5, 1.875), b.x + 0.02, b.y + 1.12, b.z - 0.25);
    for (const x of [-0.45, 0.5]) put(card(drawn(400, 260, (y) => drawPaw(y)), 0.36, 0.234), x, FLOOR_DOCK + 0.1, 0.72);
  } else { const m = new THREE.MeshStandardMaterial({ color: "#1f8c85" }); for (const p of people(F)) { const b = new THREE.Mesh(new THREE.BoxGeometry(p.h * 0.3, p.h, 0.12), m); b.position.set(p.x, p.y + p.h / 2, p.z); group.add(b); kill.push(() => b.geometry.dispose()); } kill.push(() => m.dispose()); }
  return { group, dispose: () => kill.forEach((f) => f()) };
};
