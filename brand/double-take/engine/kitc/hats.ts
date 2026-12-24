// character · hats and hair: PAINTED volumes (2-3 tones with a brush edge and a light sheen patch) with a thick ink shell (sheet §7).
// Head coordinates: origin at its centre, +y up, +z the face, unit D. Built once and cloned.
import * as THREE from "three";
import { paintMat, inkMat, INK, wrapTex } from "./paint";
import type { V3 } from "./skeleton";

export type Hat =
  | { t: "straw"; color: string; band: string }
  | { t: "tricorn"; color: string; trim: string }
  // Double Take headwrap: folded cap with a rolled edge and a front knot; ends = size of the two upright ends; tail = side knot with hanging tails; bead = stone on the roll
  | { t: "headwrap"; color: string; dark: string; light: string; ends: number; vol?: number; theta?: number; tail?: number; bead?: string; rich?: boolean }
  // Double Take flame hair: big painted spikes over the hair cap (use with `hair`)
  | { t: "flame"; color: string; light: string };
/** Hair: a cap that reaches `theta` at the front (rad from the crown) with a spiky fringe and covers down to the nape at the back; `tufts` = spikes with volume; `fall` = long lock that drops over one eye. */
export interface Hair { color: string; theta: number; amp?: number; spikes?: number; tufts?: number; vol?: number; fall?: { phi: number; width: number; length: number } }

const cache = new Map<string, THREE.Object3D>();
type P2 = [number, number];
type Mod = (r: number, y: number, phi: number) => P2;

/** Solid of revolution from an (r, y) profile, from the top outwards; the seam is at the back (u = 0.5 at the front). `mod` deforms by angle. */
function lathe(profile: P2[], seg: number, mod?: Mod): THREE.BufferGeometry {
  const pos: number[] = [], uv: number[] = [], idx: number[] = [], n = profile.length, W = seg + 1;
  for (let i = 0; i < n; i++) for (let j = 0; j <= seg; j++) {
    const phi = (j / seg) * Math.PI * 2 - Math.PI; let [r, y] = profile[i]; if (mod) [r, y] = mod(r, y, phi);
    pos.push(r * Math.sin(phi), y, r * Math.cos(phi)); uv.push(j / seg, 1 - i / (n - 1));
  }
  for (let i = 0; i < n - 1; i++) for (let j = 0; j < seg; j++) { const a = i * W + j, b = a + W, c = a + 1, d = b + 1; idx.push(a, b, c, b, d, c); }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  return g;
}
/** Profile inflated outwards by T: the ink shell. */
const inflate = (p: P2[], T: number): P2[] => p.map((q, i) => {
  const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)]; let tx = b[0] - a[0], ty = b[1] - a[1]; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l;
  return [Math.max(0, q[0] - ty * T), q[1] + tx * T] as P2;
});
const painted = (color: string, light: V3, shade: [number, number, number] = [0.74, 0.6, 0.62]) => paintMat({ color, shade, bright: 0.04, rim: 0.1, sheen: 0.5, paint: 1, light, side: THREE.DoubleSide });

const STRAW: P2[] = [[0, 0.4], [0.14, 0.395], [0.27, 0.365], [0.36, 0.3], [0.415, 0.2], [0.43, 0.08], [0.44, 0.045], [0.52, 0.03], [0.66, 0.022], [0.78, 0.034], [0.83, 0.03], [0.8, 0.005], [0.66, -0.008], [0.44, 0.0], [0, 0.0]];
const TRI: P2[] = [[0, 0.25], [0.2, 0.24], [0.33, 0.19], [0.4, 0.08], [0.42, 0.01], [0.5, 0.0], [0.65, 0.0], [0.8, 0.0], [0.85, -0.012], [0.8, -0.028], [0.6, -0.03], [0.42, -0.03], [0, -0.03]];
/** Tricorn: the brim turns up on three sides (front and ±120°) and leaves three points. */
const modTri: Mod = (r, y, phi) => { const b = Math.min(1, Math.max(0, (r - 0.42) / 0.43)), l = 0.5 + 0.5 * Math.cos(3 * phi); return [r <= 0.42 ? r : 0.42 + (r - 0.42) * (1 - 0.42 * l), y + 0.34 * Math.pow(b, 1.3) * l]; };

/** Double Take: flat strip of cloth along a curve (tapered, soft section). `face` = the side it shows; extra > 0 = ink shell. */
export function clothGeo(pts: V3[], w: (t: number) => number, th: number, face: THREE.Vector3, extra = 0): THREE.BufferGeometry {
  const cv = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p))), N = 26, M = 18, pos: number[] = [], uv: number[] = [], idx: number[] = [];
  for (let i = 0; i <= N; i++) {
    const t = i / N, c = cv.getPoint(t), T = cv.getTangent(t).normalize(), F = face.clone().addScaledVector(T, -face.dot(T)).normalize(), S = new THREE.Vector3().crossVectors(T, F), end = i === 0 || i === N ? 0 : 1;
    if (extra && !end) c.addScaledVector(T, i ? extra * 1.3 : -extra);
    const a = Math.max(0.002, w(t)) + extra, b = th * (0.55 + 0.45 * Math.sin(Math.PI * t)) + extra;
    for (let j = 0; j <= M; j++) { const f = (j / M) * Math.PI * 2, q = c.clone().addScaledVector(S, Math.cos(f) * a * end).addScaledVector(F, Math.sin(f) * b * end); pos.push(q.x, q.y, q.z); uv.push(j / M, t); }
  }
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) { const a = i * (M + 1) + j, b = a + M + 1; idx.push(a, b, a + 1, a + 1, b, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
/** Double Take: cloth strip + ink shell + one crease. */
export function clothStrip(pts: V3[], w: (t: number) => number, th: number, face: THREE.Vector3, color: string, crease: string, light: V3): THREE.Group {
  const g = new THREE.Group(), cv = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)));
  g.add(new THREE.Mesh(clothGeo(pts, w, th, face), paintMat({ color, shade: [0.72, 0.54, 0.56], bright: 0.02, rim: 0.05, sheen: 0.1, paint: 1, light, side: THREE.DoubleSide })), new THREE.Mesh(clothGeo(pts, w, th, face, 0.03), inkMat(INK, THREE.BackSide)));
  for (const [o, t1] of [[-0.42, 0.5], [0.1, 0.66], [0.5, 0.42]]) {   // three gathers fanning out of the knot, of different lengths (one centred line read as a leaf)
    const line: THREE.Vector3[] = []; for (let i = 0; i <= 10; i++) { const t = 0.1 + ((t1 - 0.1) * i) / 10, T = cv.getTangent(t).normalize(), F = face.clone().addScaledVector(T, -face.dot(T)).normalize(), S = new THREE.Vector3().crossVectors(T, F); line.push(cv.getPoint(t).addScaledVector(S, o * w(t)).addScaledVector(F, Math.sqrt(1 - o * o) * th * (0.55 + 0.45 * Math.sin(Math.PI * t)) + 0.001)); }
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(line), 20, 0.0085, 6), inkMat(crease)));
  } return g;
}
export const blobPair = (p: V3, r: V3, color: string, light: V3, ink = 0.03): THREE.Group => {
  const g = new THREE.Group(), s = new THREE.SphereGeometry(1, 28, 20), a = new THREE.Mesh(s, painted(color, light)), b = new THREE.Mesh(s, inkMat(INK, THREE.BackSide)); a.scale.set(...r); b.scale.set(r[0] + ink, r[1] + ink, r[2] + ink); g.add(a, b); g.position.set(...p); return g;
};
/** Same, with a flat ink disc behind it: for knobs sitting ON the clothes, where the bean would hide most of the outline and leave a hairline ring. */
export const knobPair = (p: V3, r: V3, color: string, light: V3, ink = 0.03): THREE.Group => {
  const g = blobPair(p, r, color, light, ink), d = new THREE.Mesh(new THREE.CircleGeometry(1, 40), inkMat(INK, THREE.DoubleSide)); d.scale.set(r[0] + ink, r[1] + ink, 1); g.add(d); return g;
};
/** flare 0 = resting ends and tails, 1 = blown straight up / out (shock). */
function headwrap(o: Extract<Hat, { t: "headwrap" }>, light: V3, flare: number): THREE.Group {
  const g = new THREE.Group(), vol = o.vol ?? 0.05, R = 0.54 - vol, RY = 0.47, th = o.theta ?? 1.1, lim = (phi: number) => th + 0.12 * backness(phi), inner = inkMat(INK, THREE.BackSide);
  g.add(new THREE.Mesh(capGeo(R, RY, lim, { vol, seg: 120 }), paintMat({ map: wrapTex(o.color, o.dark, o.light, !!o.rich), shade: [0.72, 0.56, 0.62], bright: 0.04, rim: 0.1, sheen: 0.4, paint: 1, light, side: THREE.DoubleSide })),
    new THREE.Mesh(capGeo(R, RY, lim, { vol, seg: 120, extra: 0.042, more: 0.03, low: [1.5, 1.8, 0.008] }), inner));
  const roll = (radius: number) => edgeGeo(R, RY, () => th - 0.03, { radius, vol, extra: 0, n: 200 });
  g.add(new THREE.Mesh(roll(0.034), paintMat({ color: o.light, shade: [0.74, 0.56, 0.56], bright: 0.03, rim: 0.06, sheen: 0.12, paint: 1, light })), new THREE.Mesh(roll(0.056), inner));
  const F = new THREE.Vector3(0, 0, 1), kn: V3 = [0.02, 0.42 + vol * 0.8, 0.36], e = o.ends, up = flare;
  for (const sg of [-1, 1]) {   // the two upright ends: never mirror twins
    const l = e * (sg < 0 ? 0.74 : 1), out = (0.36 - 0.1 * up) * l, h = (0.44 + 0.2 * up) * l;
    g.add(clothStrip([[kn[0] + sg * 0.03, kn[1] - 0.01, 0.25], [kn[0] + sg * (0.03 + out * 0.42), kn[1] + h * 0.36, 0.24], [kn[0] + sg * (0.03 + out * 0.86), kn[1] + h * 0.72, 0.22], [kn[0] + sg * (0.03 + out * 1.12), kn[1] + h, 0.2]],
      (t) => 0.15 * Math.sqrt(e) * Math.pow(Math.sin(Math.PI * Math.min(1, 0.12 + 0.88 * Math.pow(t, 1.25))), 0.75), 0.045, F, o.color, o.dark, light));
  }
  g.add(blobPair(kn, [0.105, 0.088, 0.085], o.color, light)); for (const d of [-0.035, 0.035]) g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[d * 0.9, 0.05], [d * 1.5, 0], [d * 0.9, -0.05]].map(([a, b]) => new THREE.Vector3(kn[0] + a, kn[1] + b, kn[2] + 0.074))), 12, 0.008, 6), inkMat(o.dark)));
  if (o.tail) {   // side knot (image right) and two hanging tails
    const y = RY * Math.cos(th) - 0.02, k: V3 = [0.485, y, 0.28], L = o.tail;
    for (const [dx, dy, w] of [[0.36, -0.2, 0.085], [0.14, -0.4, 0.075]]) {
      const ex = dx * L + 0.12 * flare, ey = dy * L + 0.62 * flare * L * (dx > 0.2 ? 0.95 : 0.8);
      g.add(clothStrip([k, [k[0] + ex * 0.4, k[1] + ey * 0.22 + 0.02, 0.1], [k[0] + ex * 0.78, k[1] + ey * 0.62, 0.08], [k[0] + ex, k[1] + ey, 0.06]], (t) => w * Math.pow(Math.sin(Math.PI * Math.min(1, 0.2 + 0.8 * t)), 0.8), 0.035, F, o.color, o.dark, light));
    }
    g.add(blobPair(k, [0.07, 0.075, 0.07], o.color, light));
  }
  if (o.bead) { const q = capPoint(R, RY, th - 0.05, 0, 0.085, vol); g.add(blobPair([q[0], q[1], q[2]], [0.052, 0.046, 0.03], o.bead, light, 0.022)); }
  g.rotation.x = -0.1; g.position.y = 0.012; return g;
}

export function makeHat(o: Hat, light: V3, flare = 0): THREE.Object3D {
  if (o.t === "flame") {
    const kh = JSON.stringify([o, light, flare]), yh = cache.get(kh); if (yh) return yh.clone(); const g = new THREE.Group(), F = new THREE.Vector3(0, 0, 1);
    // angle from vertical (+ = image right), length, half-width, depth; uneven on purpose; the outer ones sit behind
    for (const [a, len, w, z] of [[-1.2, 0.3, 0.1, -0.46], [1.2, 0.32, 0.105, -0.46], [-0.76, 0.42, 0.13, -0.44], [0.86, 0.46, 0.13, -0.44], [-0.32, 0.55, 0.145, 0.08], [0.46, 0.6, 0.145, 0.1], [0.06, 0.68, 0.15, 0.16]]) {
      const l = len * (1 + 0.28 * flare), b = a * (1 - 0.18 * flare), bx = Math.sin(a) * 0.4, by = Math.cos(a) * 0.36, bend = (1 - flare) * (a < -0.6 ? -0.05 : 0.16), dx = Math.sin(b), dy = Math.cos(b);
      g.add(clothStrip([[bx - dx * 0.1, by - dy * 0.1, z], [bx + dx * l * 0.35, by + dy * l * 0.35, z], [bx + dx * l * 0.7 + bend * 0.3, by + dy * l * 0.72, z], [bx + dx * l + bend, by + dy * l, z]], (t) => w * Math.pow(1 - t, 0.72) * (t < 0.12 ? 0.8 + 1.6 * t : 1), 0.07, F, o.color, o.light, light));
    }
    cache.set(kh, g); return g.clone();
  }
  if (o.t === "headwrap") { const kh = JSON.stringify([o, light, flare]), yh = cache.get(kh); if (yh) return yh.clone(); const gh = headwrap(o, light, flare); cache.set(kh, gh); return gh.clone(); }
  const k = JSON.stringify([o, light]); const y = cache.get(k); if (y) return y.clone();
  const g = new THREE.Group(), inner = inkMat(INK, THREE.BackSide), ink = inkMat(INK);
  if (o.t === "straw") {
    g.add(new THREE.Mesh(lathe(STRAW, 56), painted(o.color, light, [0.8, 0.62, 0.5])), new THREE.Mesh(lathe(inflate(STRAW, 0.04), 56), inner));
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.428, 0.445, 0.11, 48, 1, true), painted(o.band, light)); band.position.y = 0.13; g.add(band);
    for (const [yy, rr] of [[0.185, 0.426], [0.075, 0.448]]) { const a = new THREE.Mesh(new THREE.TorusGeometry(rr, 0.012, 6, 56).rotateX(Math.PI / 2), ink); a.position.y = yy; g.add(a); }
    g.position.y = 0.235; g.rotation.x = -0.13;
  } else {
    g.add(new THREE.Mesh(lathe(TRI, 72, modTri), painted(o.color, light, [0.66, 0.6, 0.78])), new THREE.Mesh(lathe(inflate(TRI, 0.04), 72, modTri), inner));
    const pts: THREE.Vector3[] = [];
    for (let i = 0; i < 72; i++) { const phi = (i / 72) * Math.PI * 2, [r, yy] = modTri(0.845, -0.006, phi); pts.push(new THREE.Vector3(r * Math.sin(phi), yy, r * Math.cos(phi))); }
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 144, 0.026, 6, true), painted(o.trim, light, [0.8, 0.62, 0.45])));
    g.position.y = 0.225; g.rotation.x = -0.1;
  }
  cache.set(k, g); return g.clone();
}

/** How much "behind" an angle is: 0 at the front and the sides (|phi| ≤ 90°), 1 from ~115° to the nape. Seen from the front nothing changes. */
export function backness(phi: number): number {
  const d = Math.abs(Math.atan2(Math.sin(phi), Math.cos(phi))), x = Math.min(1, Math.max(0, (d - 1.51) / 0.45)); // starts at 86.5°: seen from behind the drop line stays on the far side of the outline
  return 1 - (1 - x) * (1 - x); // starts sharply at 90° (seen from behind no thread of skin is left on the edge) and eases into the nape
}
/** Point on the head ellipsoid; `vol` only swells the crown (it fades towards the equator so the outline does not get fatter). */
function capPoint(R: number, RY: number, theta: number, phi: number, extra: number, vol: number, low?: [number, number, number]): [number, number, number] {
  // low = [t0, t1, e]: below t0-t1 the ink shell thins down to e, so the thin outline of the head does not get fatter
  let ex = extra; if (low) { const k = Math.min(1, Math.max(0, (theta - low[0]) / (low[1] - low[0]))); ex = extra + (low[2] - extra) * k * k * (3 - 2 * k); }
  const x = Math.min(1, Math.max(0, (theta - 1.1) / 0.4)), v = vol * (1 - x * x * (3 - 2 * x)) + ex;
  return [(R + v) * Math.sin(theta) * Math.sin(phi), (RY + v) * Math.cos(theta), (R + v) * Math.sin(theta) * Math.cos(phi)];
}
export interface CapOpts { extra?: number; more?: number; seg?: number; rows?: number; phi0?: number; vTot?: number; vol?: number; low?: [number, number, number] }
/** Cap over the head from the crown down to lim(phi) (rad): used for hair and the bandana, which drop down to the nape at the back.
 *  phi = u·2π + phi0 (0 = the face); v = 1 at the top and 0 at the edge, or 1 − theta/vTot if vTot is given. */
export function capGeo(R: number, RY: number, lim: (phi: number) => number, o: CapOpts = {}): THREE.BufferGeometry {
  const SEG = o.seg ?? 96, ROWS = o.rows ?? 28, W = SEG + 1, ex = o.extra ?? 0, vol = o.vol ?? 0, phi0 = o.phi0 ?? -Math.PI;
  const pos: number[] = [], nor: number[] = [], uv: number[] = [], idx: number[] = [];
  for (let i = 0; i <= ROWS; i++) for (let j = 0; j <= SEG; j++) {
    const phi = (j / SEG) * Math.PI * 2 + phi0, t = ((lim(phi) + (o.more ?? 0)) * i) / ROWS, q = capPoint(R, RY, t, phi, ex, vol, o.low);
    const n = new THREE.Vector3(q[0] / (R * R), q[1] / (RY * RY), q[2] / (R * R)).normalize();
    pos.push(q[0], q[1], q[2]); nor.push(n.x, n.y, n.z); uv.push(j / SEG, o.vTot ? 1 - t / o.vTot : 1 - i / ROWS);
  }
  for (let i = 0; i < ROWS; i++) for (let j = 0; j < SEG; j++) { const a = i * W + j, b = a + W, c = a + 1, d = b + 1; idx.push(a, b, c, b, d, c); }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  return g;
}
/** Ink line of constant thickness along the edge lim(phi) (also where the edge drops almost vertically towards the nape). */
export function edgeGeo(R: number, RY: number, lim: (phi: number) => number, o: { extra?: number; radius: number; vol?: number; n?: number }): THREE.BufferGeometry {
  const n = o.n ?? 240, pts: THREE.Vector3[] = [];
  for (let i = 0; i < n; i++) { const phi = (i / n) * Math.PI * 2 - Math.PI; pts.push(new THREE.Vector3(...capPoint(R, RY, lim(phi), phi, o.extra ?? 0, o.vol ?? 0))); }
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), n * 2, o.radius, 6, true);
}

const HAIR_R = 0.513, HAIR_RY = 0.479, HAIR_NAPE = 2.9;
/** Hair: painted cap that leaves the face free at the front (hairline at `theta`, with spikes) and covers the whole head down to the nape at the back;
 *  at 90° half the head shows hair and, with a hat, it peeks out underneath at the back. */
export function makeHair(p: Hair, light: V3): THREE.Object3D {
  const k = JSON.stringify([p, light]); const y = cache.get(k); if (y) return y.clone();
  const vol = p.vol ?? 0, g = new THREE.Group();
  const lim = (phi: number) => {
    const s = backness(phi), u = ((((phi / (2 * Math.PI)) * (p.spikes ?? 0)) % 1) + 1) % 1, zig = Math.abs(u * 2 - 1) * 2 - 1;
    let t = p.theta + (p.amp ?? 0) * zig * (1 - s);
    if (p.fall) { let d = Math.abs(phi - p.fall.phi); if (d > Math.PI) d = 2 * Math.PI - d; if (d < p.fall.width) t += p.fall.length * (0.5 + 0.5 * Math.cos((Math.PI * d) / p.fall.width)); }
    return t + (HAIR_NAPE - p.theta) * s;
  };
  // sheenBack: seen from behind, the cap's sheen is the same soft narrow patch that shows from the front (not a huge light patch on the nape)
  const mat = paintMat({ color: p.color, shade: [0.62, 0.64, 0.74], bright: 0.05, rim: 0.1, sheen: 0.45, sheenBack: 1, paint: 1, light, side: THREE.DoubleSide }), inner = inkMat(INK, THREE.BackSide);
  const spikeMat = (phi: number) => paintMat({ color: p.color, shade: [0.62, 0.64, 0.74], bright: 0.05, rim: 0.1, sheen: 0.45 * (1 - 0.6 * backness(phi)), paint: 1, light, side: THREE.DoubleSide }); // the cones do not carry the cap's u
  g.add(new THREE.Mesh(capGeo(HAIR_R, HAIR_RY, lim, { seg: 176, vol }), mat), new THREE.Mesh(capGeo(HAIR_R, HAIR_RY, lim, { seg: 176, vol, extra: 0.04, more: 0.05, low: [1.05, 1.4, 0.008] }), inner));
  g.add(new THREE.Mesh(edgeGeo(HAIR_R, HAIR_RY, (phi) => lim(phi) + 0.023, { extra: 0.004, radius: 0.0145, vol, n: 352 }), inkMat(INK))); // ink line along the hairline
  // short spikes only on the crown (top silhouette), same material as the cap
  const n = p.tufts ?? 0, cone = new THREE.ConeGeometry(0.085, 0.17, 20), coneInk = new THREE.ConeGeometry(0.12, 0.245, 20), Y = new THREE.Vector3(0, 1, 0), R = HAIR_R + vol, RY = HAIR_RY + vol;
  for (let i = 0; i < n; i++) {
    const phi = i === 0 ? 0.5 : -Math.PI + ((i - 0.5) * 2 * Math.PI) / (n - 1) + 0.25 * Math.sin(i * 2.1), theta = i === 0 ? 0.04 : 0.34;
    const q = capPoint(HAIR_R, HAIR_RY, theta, phi, 0, vol), nor = new THREE.Vector3(q[0] / R, q[1] / RY, q[2] / R).normalize(), dir = nor.clone().add(new THREE.Vector3(0, 0.4, 0)).normalize();
    const m = new THREE.Group(); m.position.set(q[0], q[1], q[2]).addScaledVector(dir, 0.045); m.quaternion.setFromUnitVectors(Y, dir); m.scale.setScalar(0.85 + (0.3 * ((i * 5) % 4)) / 3);
    const h = new THREE.Mesh(coneInk, inner); h.position.y = 0.012; m.add(new THREE.Mesh(cone, spikeMat(phi)), h); g.add(m);
  }
  cache.set(k, g); return g.clone();
}
