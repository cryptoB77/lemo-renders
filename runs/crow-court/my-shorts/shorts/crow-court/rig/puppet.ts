// Crow court · RIG, the card puppet. A figure is a set of loose PARTS (each drawn once, in the figure's own drawing coordinates, with a pivot)
// hung on nested joints. The pose only turns joints. A painted part with the same name, box and pivot replaces the flat one: no new animation.
import * as THREE from "three";
import { cv } from "../textures";
export type C2 = CanvasRenderingContext2D; export type P2 = [number, number];
export const INK = "#22130f";

/** filled shape with a thin sun edge on the upper left and an ink outline */
export const shape = (c: C2, d: string, fill: string, o: { rim?: string; ink?: number; shade?: string } = {}) => {
  const p = new Path2D(d); c.save(); c.clip(p); c.fillStyle = o.rim ?? fill; c.fill(p); c.save(); c.translate(o.rim ? 9 : 0, o.rim ? 8 : 0); c.fillStyle = fill; c.fill(p); c.restore();
  if (o.shade) { c.save(); const h = new Path2D(); h.rect(-4000, -4000, 8000, 8000); h.addPath(p, new DOMMatrix([1, 0, 0, 1, -22, -20])); c.clip(h, "evenodd"); c.fillStyle = o.shade; c.fill(p); c.restore(); }
  c.restore(); if (o.ink !== 0) { c.strokeStyle = INK; c.lineWidth = o.ink ?? 9; c.lineJoin = "round"; c.lineCap = "round"; c.stroke(p); }
};
export const line = (c: C2, d: string, w: number, col = INK) => { c.strokeStyle = col; c.lineWidth = w; c.lineCap = "round"; c.lineJoin = "round"; c.stroke(new Path2D(d)); };

/** box = the part's canvas in drawing coordinates [x0, y0, x1, y1]; pivot = the point it turns on and hangs from */
export interface Part { box: [number, number, number, number]; pivot: P2; draw: (c: C2) => void; res?: number }
export type Sheet = Record<string, Part>;
/** rot: rad, + = clockwise on screen. at: where the pivot sits in the parent's drawing coordinates (own pivot when missing). z: order, + = nearer */
export interface Joint { part?: string; live?: { key: string; part: Part }; rot?: number; at?: P2; /** the kids of a bare joint are drawn round this point (own `at` when missing) */ origin?: P2; scale?: P2; z?: number; kids?: (Joint | false | undefined)[] }

const texes = new Map<string, THREE.Texture>();
/** painted parts, filled by loadPainted() from public/parts/<figure>/<part>.png; empty = the whole figure stays flat */
const painted = new Map<string, THREE.Texture>();
export const paintedTex = (figure: string, part: string) => painted.get(`${figure}/${part}`);
export const loadPainted = async (list: string[], url: (p: string) => string) => { const L = new THREE.TextureLoader(); await Promise.all(list.map(async (k) => { const t = await L.loadAsync(url(`parts/${k}.png`)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; painted.set(k, t); })); };
export const partCanvas = (p: Part) => { const r = p.res ?? 1, [x0, y0, x1, y1] = p.box, [k, c] = cv(Math.round((x1 - x0) * r), Math.round((y1 - y0) * r)); c.scale(r, r); c.translate(-x0, -y0); p.draw(c); return k; };
const texOf = (key: string, p: Part) => { let t = texes.get(key); if (!t) { t = new THREE.CanvasTexture(partCanvas(p)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; texes.set(key, t); if (texes.size > 160) { const k = [...texes.keys()].find((q) => q.includes("~"))!; if (k) { texes.get(k)!.dispose(); texes.delete(k); } } } return t; };

export const cardMat = (map: THREE.Texture, tint = "#ffffff") => new THREE.MeshBasicMaterial({ map, color: tint, transparent: true, alphaTest: 0.35, toneMapped: false, side: THREE.DoubleSide });
/** builds the puppet in its own plane: origin = the root joint's `at`, x right, y up, ppm = drawing units per metre */
export const buildPuppet = (figure: string, sheet: Sheet, root: Joint, ppm: number, tint = "#ffffff") => {
  const kill: (() => void)[] = [];
  const make = (j: Joint, from: P2, zAbs: number): THREE.Group => {
    const p = j.part ? sheet[j.part] : j.live?.part, piv = p?.pivot ?? j.at ?? from, at = j.at ?? piv, g = new THREE.Group(), z = zAbs + (j.z ?? 0);
    g.name = j.part ?? j.live?.key ?? "joint"; g.position.set((at[0] - from[0]) / ppm, -(at[1] - from[1]) / ppm, (j.z ?? 0) * 0.004); g.rotation.z = -(j.rot ?? 0); if (j.scale) g.scale.set(j.scale[0], j.scale[1], 1);
    if (p) {
      const [x0, y0, x1, y1] = p.box, far = j.part?.startsWith("far") ? painted.get(`${figure}/${j.part.replace("far", "wing")}`) : undefined, t = (j.part && painted.get(`${figure}/${j.part}`)) || far || texOf(j.part ? `${figure}/${j.part}` : `${figure}~${j.live!.key}`, p), m = new THREE.Mesh(new THREE.PlaneGeometry((x1 - x0) / ppm, (y1 - y0) / ppm), cardMat(t, far && !painted.get(`${figure}/${j.part}`) ? "#8f93a8" : tint));   // the far wing is the painted near wing, darker
      m.position.set(((x0 + x1) / 2 - piv[0]) / ppm, -((y0 + y1) / 2 - piv[1]) / ppm, 0); m.renderOrder = 3 + z * 0.01; g.add(m); kill.push(() => { m.geometry.dispose(); (m.material as THREE.Material).dispose(); });
    }
    for (const k of j.kids ?? []) if (k) g.add(make(k, j.origin ?? piv, z));
    return g;
  };
  return { group: make(root, root.at ?? [0, 0], 0), dispose: () => kill.forEach((f) => f()) };
};
/** two bones in the drawing plane (y down): the angles that bring the tip to the target; bend = +1 / -1 picks the elbow side */
export const ik = (from: P2, to: P2, a: number, b: number, bend: 1 | -1) => {
  const dx = to[0] - from[0], dy = to[1] - from[1], L = Math.min(Math.max(Math.hypot(dx, dy), Math.abs(a - b) + 1), (a + b) * 0.995), base = Math.atan2(dy, dx), A = Math.acos((a * a + L * L - b * b) / (2 * a * L)), B = Math.acos((a * a + b * b - L * L) / (2 * a * b));
  return { r1: base - bend * A, r2: bend * (Math.PI - B) };   // r2 is relative to the first bone
};
/** strip of cloth or fur along points, always turned to the camera; u runs across, v along */
export const ribbon = (pts: THREE.Vector3[], half: (t: number) => number, toCam: THREE.Vector3, mat: THREE.Material, n = 24) => {
  const cvr = new THREE.CatmullRomCurve3(pts), pos: number[] = [], uv: number[] = [], idx: number[] = [], s = new THREE.Vector3();
  for (let i = 0; i <= n; i++) { const t = i / n, p = cvr.getPoint(t); s.crossVectors(cvr.getTangent(t), toCam).normalize().multiplyScalar(half(t)); pos.push(p.x - s.x, p.y - s.y, p.z - s.z, p.x + s.x, p.y + s.y, p.z + s.z); uv.push(0, 1 - t, 1, 1 - t); if (i < n) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return new THREE.Mesh(g, mat);
};
