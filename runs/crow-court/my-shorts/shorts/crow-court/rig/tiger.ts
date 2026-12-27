// Crow court · RIG, THE TIGER. Drawing coordinates 800 a metre. Parts: body, head, jaw, earNear, earFar, paw. The eye is drawn live; the front legs are code-drawn
// curves of striped fur from the shoulders to the paws (owner's note, 27 Dec: visible front legs joined to the paws).
import * as THREE from "three";
import { INK, line, shape, buildPuppet, cardMat, paintedTex, partCanvas, type Joint, type P2, type Part, type Sheet } from "./puppet";
import { cv } from "../textures";
export const TIGER_PPM = 800;
const O = "#F0862A", OD = "#CE6518", W = "#FFF3DF", WD = "#E9CFAE", R = "#FFD48A", HEAD: P2 = [352, 452];
export const TIGER: Sheet = {
  body: { box: [90, 480, 860, 1240], pivot: HEAD, draw: (c) => {
    shape(c, "M170 520 C110 700 96 900 104 1230 L846 1230 C832 900 760 680 690 520 Z", O, { rim: R, shade: OD }); shape(c, "M460 560 C500 700 520 900 516 1226 L700 1226 C716 900 690 690 652 548 Z", W, { ink: 0 });
    c.save(); c.clip(new Path2D("M170 520 C110 700 96 900 104 1230 L846 1230 C832 900 760 680 690 520 Z")); for (const y of [660, 770, 880, 990]) { shape(c, `M124 ${y} C220 ${y - 6} 300 ${y + 14} 380 ${y + 50} C290 ${y + 44} 210 ${y + 40} 118 ${y + 38} Z`, INK, { ink: 0 }); shape(c, `M${790 + (y - 660) * 0.12} ${y} C740 ${y + 4} 720 ${y + 18} 700 ${y + 40} C740 ${y + 40} 770 ${y + 40} ${860 + (y - 660) * 0.12} ${y + 36} L${860} ${y} Z`, INK, { ink: 0 }); } c.restore(); } },
  earFar: { box: [-190, -330, -20, -150], pivot: [-80, -190], draw: (c) => { shape(c, "M-130 -168 C-190 -270 -120 -320 -36 -228 Z", O, { rim: R }); } },
  earNear: { box: [-250, -245, -60, -20], pivot: [-120, -90], draw: (c) => { shape(c, "M-150 -40 C-250 -150 -190 -230 -86 -150 Z", O, { rim: R }); shape(c, "M-150 -78 C-196 -146 -166 -180 -118 -138 Z", "#F6B6A6", { ink: 5 }); } },
  throat: { box: [-80, 20, 350, 330], pivot: [-10, 190], draw: (c) => { shape(c, "M40 60 C130 40 190 60 240 100 L320 226 L240 300 L20 262 Z", "#6e1420"); shape(c, "M90 150 C160 130 250 170 316 246 C270 290 160 280 90 230 Z", "#E8697A", { ink: 6 }); line(c, "M120 186 C190 190 250 220 290 256", 5, "#b23f55"); } },
  jaw: { box: [-110, 120, 400, 390], pivot: [-10, 190], draw: (c) => {
    shape(c, "M10 210 C110 262 210 292 300 226 C352 214 372 262 340 300 C270 372 90 376 -40 292 C-100 250 -84 160 -20 140 C10 150 10 190 10 210 Z", W, { rim: "#ffffff", shade: WD });
    for (const [x, y, s, a] of [[306, 226, 62, -0.1], [240, 262, 34, 0], [196, 270, 30, 0.05]]) { c.save(); c.translate(x, y); c.rotate(a); shape(c, `M${-s * 0.32} 8 L0 ${-s} L${s * 0.32} 8 Z`, "#FFFDF4", { ink: 6 }); c.restore(); } line(c, "M322 306 C312 322 296 334 280 340", 6, "#b89a78"); } },
  head: { box: [-250, -235, 410, 300], pivot: [0, 0], draw: (c) => {
    shape(c, "M-214 10 C-222 -120 -120 -214 10 -210 C80 -206 130 -178 176 -160 C260 -168 356 -150 372 -84 C384 -30 340 6 280 14 C210 24 140 30 96 74 C70 150 40 230 -40 280 C-150 250 -210 130 -214 10 Z", O, { rim: R, shade: OD });
    shape(c, "M150 -90 C230 -110 330 -110 364 -70 C376 -20 334 4 280 12 C210 22 150 26 104 62 C96 10 110 -60 150 -90 Z", W, { ink: 0 });
    shape(c, "M-30 60 C40 30 90 50 96 80 C76 150 40 230 -40 280 L-66 236 L-52 214 L-92 190 L-70 164 L-96 128 Z", W, { ink: 0 }); line(c, "M364 -62 C376 -20 334 4 280 12 C210 22 140 28 96 74 C70 150 40 230 -40 280", 9);
    shape(c, "M310 -146 C350 -150 384 -122 380 -84 C362 -70 322 -84 306 -110 Z", "#D9596A", { ink: 7 });
    for (const [x, y, s] of [[300, 2, 74], [226, 14, 34], [176, 24, 28]]) shape(c, `M${x - s * 0.3} ${y - 6} L${x + 4} ${y + s} L${x + s * 0.3} ${y - 8} Z`, "#FFFDF4", { ink: 6 });
    for (const d of ["M-20 -206 C-6 -170 6 -150 30 -132 C24 -160 24 -186 30 -206 Z", "M60 -198 C66 -172 76 -156 96 -144 C94 -166 98 -180 104 -188 Z", "M-212 40 C-160 40 -120 52 -96 74 C-130 78 -170 80 -206 84 Z", "M-196 120 C-150 112 -116 118 -92 134 C-120 146 -150 156 -176 166 Z", "M-120 220 C-90 196 -66 188 -44 190 C-56 212 -72 236 -82 252 Z"]) shape(c, d, INK, { ink: 0 });
    for (const [x, y] of [[210, -40], [240, -20], [216, -6]]) { c.beginPath(); c.arc(x, y, 5, 0, 7); c.fillStyle = INK; c.fill(); } } },
  paw: { box: [10, 10, 410, 300], pivot: [200, 90], draw: (c) => { shape(c, "M44 250 C10 150 70 40 200 40 C330 40 390 150 356 250 C330 276 300 270 280 256 C256 280 226 280 200 260 C174 280 144 280 120 256 C100 270 70 276 44 250 Z", O, { rim: R, shade: OD }); line(c, "M122 176 L120 254 M200 170 L200 258 M278 176 L280 254", 8); for (const x of [82, 160, 240, 318]) shape(c, `M${x - 15} 240 L${x + 2} 292 L${x + 15} 240 Z`, "#FFFDF4", { ink: 6 }); shape(c, "M150 46 C166 76 174 92 178 116 C194 92 200 68 206 44 Z", INK, { ink: 0 }); shape(c, "M250 54 C256 80 262 94 268 112 C284 96 292 84 300 74 Z", INK, { ink: 0 }); } },
};
const eye = (look: P2, blink: number): { key: string; part: Part } => { const q = (v: number) => Math.round(v * 10) / 10, [a, b] = [q(look[0]), q(look[1])], k = q(blink); return { key: `eye${a},${b},${k}`, part: { box: [-20, -160, 150, 0], pivot: [0, 0], res: 2, draw: (c) => {
  const e = new Path2D(); e.ellipse(64, -72, 58, 50 * (1 - 0.88 * k), 0.2, 0, 7); c.save(); c.clip(e); c.fillStyle = "#FFF9EF"; c.fill(e); const x = 70 + 16 * a, y = -76 + 14 * b; c.beginPath(); c.arc(x, y, 36, 0, 7); c.fillStyle = "#FFC629"; c.fill(); c.beginPath(); c.ellipse(x + 6 * a, y + 6 * b, 13, 17, 0, 0, 7); c.fillStyle = "#15100e"; c.fill(); c.beginPath(); c.arc(x - 8, y - 14, 7, 0, 7); c.fillStyle = "#fff"; c.fill(); c.restore(); c.lineWidth = 9; c.strokeStyle = INK; c.stroke(e); line(c, "M4 -122 C40 -140 90 -134 124 -110", 15); } } }; };

/** closed mouth: fur and the lip line over the last of the gap */
const LIPS = { key: "lips", part: { box: [0, -40, 360, 220], pivot: [0, 0], draw: (c: CanvasRenderingContext2D) => { shape(c, "M60 60 L300 -10 L320 26 C250 70 190 110 140 150 L40 170 Z", W, { ink: 0 }); } } as Part };
export interface TigerPose { head?: number; jaw?: number; ears?: number; look?: P2; blink?: number }
export const tigerJoints = (p: TigerPose): Joint => { const shut = 1 - (p.jaw ?? 1); return { at: HEAD, kids: [{ part: "body", z: -3 }, { at: HEAD, origin: [0, 0], rot: -0.64 + (p.head ?? 0), kids: [{ part: "earFar", rot: p.ears ?? 0, z: 1 }, { part: "throat", rot: -0.3 * shut, at: [-10 + 20 * shut, 190 - 50 * shut], scale: [1 - 2 * Math.max(0, shut - 0.7), 1 - 2 * Math.max(0, shut - 0.7)], z: 2 }, { part: "jaw", rot: -0.52 * shut, at: [-10 - 8 * shut, 190 - 84 * shut], z: 3 }, shut > 0.8 && { live: LIPS, z: 3.5 }, { part: "head", z: 4 }, { part: "earNear", rot: p.ears ?? 0, z: 5 }, { live: eye(p.look ?? [0.6, -0.7], p.blink ?? 0), z: 6 }] }] }; };

let fur: THREE.CanvasTexture | null = null;
export const furCanvas = () => { const [k, c] = cv(256, 512); c.fillStyle = O; c.fillRect(0, 0, 256, 512); for (const [y, s] of [[50, 1], [130, -1], [210, 1], [290, -1], [370, 1], [450, -1]]) shape(c, s > 0 ? `M0 ${y} C80 ${y + 4} 120 ${y + 18} 156 ${y + 40} C110 ${y + 42} 70 ${y + 40} 0 ${y + 38} Z` : `M256 ${y} C190 ${y + 4} 150 ${y + 18} 116 ${y + 38} C160 ${y + 40} 200 ${y + 38} 256 ${y + 36} Z`, INK, { ink: 0 }); return k; };
export const furTex = () => { if (!fur) { fur = new THREE.CanvasTexture(furCanvas()); fur.colorSpace = THREE.SRGBColorSpace; fur.anisotropy = 8; } return fur; };
let pawT: THREE.CanvasTexture | null = null;
/** one front leg: shoulder, elbow, wrist in metres (tiger group space); the paw card hangs on the wrist and faces the camera */
export const foreleg = (g: THREE.Group, kill: (() => void)[], a: THREE.Vector3, b: THREE.Vector3, w: THREE.Vector3, toCam: THREE.Vector3, tint: string, flip: boolean, size = 0.29) => {
  // a round leg (skin + ink shell), so it never pinches when it points at the camera
  const t = (paintedTex("tiger", "foreleg") ?? furTex()), m = new THREE.MeshBasicMaterial({ map: t, color: tint, toneMapped: false }), ink = new THREE.MeshBasicMaterial({ color: INK, side: THREE.BackSide, toneMapped: false }), e = new THREE.Vector3().addVectors(b, w).multiplyScalar(0.5).add(new THREE.Vector3(0, 0.05, 0)), curve = new THREE.CatmullRomCurve3([a, a.clone().lerp(b, 0.55).add(new THREE.Vector3(0, 0.03, -0.02)), b, e, w]), A = new THREE.TubeGeometry(curve, 40, 0.088, 20), B = new THREE.TubeGeometry(curve, 40, 0.1, 20);
  { const uv = A.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getY(i), 1 - uv.getX(i)); } g.add(new THREE.Mesh(A, m), new THREE.Mesh(B, ink)); kill.push(() => { A.dispose(); B.dispose(); m.dispose(); ink.dispose(); });
  if (!pawT) { pawT = new THREE.CanvasTexture(partCanvas(TIGER.paw)); pawT.colorSpace = THREE.SRGBColorSpace; pawT.anisotropy = 8; }
  const [x0, y0, x1, y1] = TIGER.paw.box, q = new THREE.Mesh(new THREE.PlaneGeometry(size, (size * (y1 - y0)) / (x1 - x0)), cardMat(paintedTex("tiger", "paw") ?? pawT, tint)); q.position.copy(w).addScaledVector(toCam, 0.03); q.position.y += size * (0.5 * (y1 - y0) - (y1 - TIGER.paw.pivot[1])) / (x1 - x0); q.rotation.y = Math.atan2(toCam.x, toCam.z); if (flip) q.scale.x = -1; q.renderOrder = 3.2; g.add(q); kill.push(() => { q.geometry.dispose(); (q.material as THREE.Material).dispose(); });
};
export { buildPuppet };
