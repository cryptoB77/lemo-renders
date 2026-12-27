// Code look · THE PAINTER: every figure is painted again on each frame with plain canvas strokes. No picture files, no models.
// A form = base colour, big soft shade away from the sun, soft light towards it, brush grain that sticks to the form, a thin warm sun edge, then
// an ink line of uneven thickness. Light is given in screen space, so a turning arm stays lit from the same side.
export type P2 = [number, number];
export type Ctx = CanvasRenderingContext2D;
export const TAU = Math.PI * 2;
export const clamp = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const lp = (a: P2, b: P2, t: number): P2 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
export const smooth = (t: number) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const rng = (s: number) => { s = Math.floor(s * 7919) % 2147483646 + 1; return () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; };
export const rot = (p: P2, a: number): P2 => [p[0] * Math.cos(a) - p[1] * Math.sin(a), p[0] * Math.sin(a) + p[1] * Math.cos(a)];
export const add = (a: P2, b: P2): P2 => [a[0] + b[0], a[1] + b[1]];
export const mul = (a: P2, k: number): P2 => [a[0] * k, a[1] * k];
export const dist = (a: P2, b: P2) => Math.hypot(a[0] - b[0], a[1] - b[1]);
/** smooth 1D noise, stable for a seed */
const h1 = (n: number) => { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); };
export const n1 = (x: number, seed = 0) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(h1(i + seed * 57.3), h1(i + 1 + seed * 57.3), u) * 2 - 1; };
export const hex = (c: string): [number, number, number] => { const v = parseInt(c.slice(1), 16); return [(v >> 16) & 255, (v >> 8) & 255, v & 255]; };
export const mixc = (a: string, b: string, t: number) => { const A = hex(a), B = hex(b); return "#" + A.map((v, i) => Math.round(lerp(v, B[i], clamp(t))).toString(16).padStart(2, "0")).join(""); };
export const rgba = (c: string, a: number) => { const v = hex(c); return `rgba(${v[0]},${v[1]},${v[2]},${a})`; };

/** smooth curve through points (centripetal enough for our shapes); a point may carry a third value: 1 = sharp corner */
export const spline = (pts: (P2 | [number, number, number])[], closed = true, seg = 9): P2[] => {
  const n = pts.length, out: P2[] = [], at = (i: number) => (closed ? pts[(i + n) % n] : pts[Math.max(0, Math.min(n - 1, i))]);
  for (let i = 0; i < (closed ? n : n - 1); i++) { const p0 = at(i - 1), p1 = at(i), p2 = at(i + 1), p3 = at(i + 2), c1 = (p1 as number[])[2] ? 0 : 1, c2 = (p2 as number[])[2] ? 0 : 1;
    const m1: P2 = [c1 * (p2[0] - p0[0]) * 0.5, c1 * (p2[1] - p0[1]) * 0.5], m2: P2 = [c2 * (p3[0] - p1[0]) * 0.5, c2 * (p3[1] - p1[1]) * 0.5];
    for (let k = 0; k < seg; k++) { const t = k / seg, t2 = t * t, t3 = t2 * t, a = 2 * t3 - 3 * t2 + 1, b = t3 - 2 * t2 + t, c = -2 * t3 + 3 * t2, d = t3 - t2;
      out.push([a * p1[0] + b * m1[0] + c * p2[0] + d * m2[0], a * p1[1] + b * m1[1] + c * p2[1] + d * m2[1]]); } }
  if (!closed) out.push([pts[n - 1][0], pts[n - 1][1]]);
  return out; };
export const ell = (x: number, y: number, rx: number, ry = rx, a = 0, n = 40): P2[] => Array.from({ length: n }, (_, i) => { const t = (i / n) * TAU, p = rot([Math.cos(t) * rx, Math.sin(t) * ry], a); return [x + p[0], y + p[1]] as P2; });
/** a limb or ribbon: centre line + half width along it */
export const tube = (line: P2[], w: (t: number) => number, cap = 5): P2[] => { const L: P2[] = [], R: P2[] = [], n = line.length;
  const nr = (i: number): P2 => { const a = line[Math.max(0, i - 1)], b = line[Math.min(n - 1, i + 1)], l = dist(a, b) || 1; return [-(b[1] - a[1]) / l, (b[0] - a[0]) / l]; };
  for (let i = 0; i < n; i++) { const q = nr(i), k = w(i / (n - 1)); L.push([line[i][0] + q[0] * k, line[i][1] + q[1] * k]); R.push([line[i][0] - q[0] * k, line[i][1] - q[1] * k]); }
  const end = (i: number, s: number): P2[] => { const q = nr(i), k = w(i ? 1 : 0); if (k < 1) return []; const d: P2 = [q[1], -q[0]], o: P2[] = []; for (let j = 1; j < cap; j++) { const a = (j / cap) * Math.PI; o.push([line[i][0] + (q[0] * Math.cos(a) + d[0] * Math.sin(a)) * k * s, line[i][1] + (q[1] * Math.cos(a) + d[1] * Math.sin(a)) * k * s]); } return o; };
  return [...L, ...end(n - 1, 1), ...R.reverse(), ...end(0, -1)]; };
export const trace = (c: Ctx | Path2D, p: P2[], closed = true) => { c.moveTo(p[0][0], p[0][1]); for (let i = 1; i < p.length; i++) c.lineTo(p[i][0], p[i][1]); if (closed) c.closePath(); };

/** tile of dry brush strokes, mid grey: laid over forms with soft-light so only light and dark change, never the hue */
let grain: HTMLCanvasElement | null = null, dab: HTMLCanvasElement | null = null;
export const grainTile = () => { if (grain) return grain; const S = 512, c = document.createElement("canvas"); c.width = c.height = S; const g = c.getContext("2d")!, R = rng(11); g.fillStyle = "#808080"; g.fillRect(0, 0, S, S); g.lineCap = "round";
  for (let i = 0; i < 1500; i++) { const x = R() * S, y = R() * S, l = 26 + 90 * R(), a = -0.5 + 0.7 * (R() - 0.5) + 0.8 * Math.sin(x * 0.012) * Math.sin(y * 0.0123), w = 2 + 11 * R() * R(), v = R() > 0.5 ? 255 : 0;
    g.strokeStyle = `rgba(${v},${v},${v},${0.035 + 0.06 * R()})`; for (let b = 0; b < 4; b++) { g.lineWidth = Math.max(0.7, w / 4 * (0.5 + R())); const o = (b - 1.5) * w / 3.4; for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { const X = x + dx, Y = y + dy; if (X < -120 || Y < -120 || X > S + 120 || Y > S + 120) continue; g.beginPath(); g.moveTo(X - o * Math.sin(a), Y + o * Math.cos(a)); g.quadraticCurveTo(X + l * 0.5 * Math.cos(a) - o * Math.sin(a), Y + l * 0.5 * Math.sin(a) + o * Math.cos(a) - l * 0.06, X + l * Math.cos(a) - o * Math.sin(a), Y + l * Math.sin(a) + o * Math.cos(a)); g.stroke(); } } }
  grain = c; return c; };
export const dabTile = () => { if (dab) return dab; const S = 256, c = document.createElement("canvas"); c.width = c.height = S; const g = c.getContext("2d")!, R = rng(5); g.fillStyle = "#808080"; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 900; i++) { const x = R() * S, y = R() * S, r = 1 + 7 * R() * R(), v = R() > 0.5 ? 255 : 0; g.fillStyle = `rgba(${v},${v},${v},${0.05 + 0.05 * R()})`; for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { g.beginPath(); g.ellipse(x + dx, y + dy, r * 1.6, r, 0.6, 0, TAU); g.fill(); } } dab = c; return c; };

export type Form = { c: string; sh?: string; hi?: string; /** soft shade width and strength */ sw?: number; sa?: number; hw?: number; ha?: number; /** sun edge */ rim?: number; rimC?: string; ra?: number; /** warm light bounced from the paving */ bounce?: number; tex?: number; texS?: number; ink?: number; inkC?: string; inside?: (c: Ctx) => void; seed?: number; a?: number };
export const INKC = "#26120f";
const OFF = 6000;
export class Pen {
  c: Ctx; /** direction TO the sun on screen */ L: P2; k = 1; rimScale = 1;
  constructor(c: Ctx, L: P2 = [-0.62, -0.78]) { this.c = c; this.L = L; c.lineJoin = c.lineCap = "round"; }
  /** device pixels per unit now */
  s() { const m = this.c.getTransform(); return Math.hypot(m.a, m.b); }
  at(x: number, y: number, a: number, sx: number, sy: number, fn: () => void) { this.c.save(); this.c.translate(x, y); this.c.rotate(a); this.c.scale(sx, sy); fn(); this.c.restore(); }
  /** soft colour creeping in from the edge of a form (call inside its clip). dx, dy = screen direction in units */
  edge(p: P2[], col: string, a: number, blur: number, dx: number, dy: number, op: GlobalCompositeOperation = "source-over") { const c = this.c, k = this.s(), m = c.getTransform(); c.save(); c.globalCompositeOperation = op; c.globalAlpha *= a; c.shadowColor = col; c.shadowBlur = blur * k; c.shadowOffsetX = OFF + dx * k; c.shadowOffsetY = dy * k; c.setTransform(m.a, m.b, m.c, m.d, m.e - OFF, m.f);
    let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const q of p) { x0 = Math.min(x0, q[0]); x1 = Math.max(x1, q[0]); y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); } const b = blur * 2.5 + Math.abs(dx) + Math.abs(dy) + 20; c.fillStyle = "#000"; c.beginPath(); c.moveTo(x0 - b, y0 - b); c.lineTo(x1 + b, y0 - b); c.lineTo(x1 + b, y1 + b); c.lineTo(x0 - b, y1 + b); c.closePath(); trace(c, p); c.fill("evenodd"); c.restore(); }
  /** soft patch of colour (call inside a clip) */
  glow(x: number, y: number, rx: number, ry: number, col: string, a: number, op: GlobalCompositeOperation = "source-over", ang = 0) { const c = this.c; c.save(); c.globalCompositeOperation = op; c.globalAlpha *= a; c.translate(x, y); c.rotate(ang); c.scale(rx, ry); const g = c.createRadialGradient(0, 0, 0, 0, 0, 1); g.addColorStop(0, rgba(col, 1)); g.addColorStop(0.5, rgba(col, 0.55)); g.addColorStop(1, rgba(col, 0)); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 1, 0, TAU); c.fill(); c.restore(); }
  grainOver(a: number, s = 1, tile = grainTile()) { const c = this.c, k = this.s(); c.save(); c.globalCompositeOperation = "soft-light"; c.globalAlpha *= a; c.scale(s, s); const p = c.createPattern(tile, "repeat")!; c.fillStyle = p; const r = 3000 / s; c.fillRect(-r, -r, 2 * r, 2 * r); void k; c.restore(); }
  form(p: P2[], o: Form) { const c = this.c, L = this.L; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const q of p) { x0 = Math.min(x0, q[0]); x1 = Math.max(x1, q[0]); y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); }
    const size = Math.min(x1 - x0, y1 - y0), sw = o.sw ?? size * 0.42, hw = o.hw ?? size * 0.3, sh = o.sh ?? mixc(o.c, "#3a1430", 0.55), hi = o.hi ?? mixc(o.c, "#fff0c0", 0.55);
    c.save(); if (o.a !== undefined) c.globalAlpha *= o.a; c.beginPath(); trace(c, p); c.fillStyle = o.c; c.fill(); c.save(); c.clip();
    this.edge(p, hi, o.ha ?? 0.75, hw, -L[0] * hw * 0.42, -L[1] * hw * 0.42);
    this.edge(p, sh, o.sa ?? 0.95, sw, L[0] * sw * 0.42, L[1] * sw * 0.42);
    if (o.inside) o.inside(c);
    if (o.tex !== 0) this.grainOver(o.tex ?? 0.5, o.texS ?? 0.5);
    if (o.bounce) this.edge(p, "#ff9a4a", o.bounce, size * 0.14, L[0] * size * 0.045, L[1] * size * 0.07, "screen");
    if (o.rim !== 0) { const r = (o.rim ?? 3.2) * this.rimScale; this.edge(p, o.rimC ?? "#ffe9ae", o.ra ?? 0.9, r * 1.1, -L[0] * r, -L[1] * r); }
    c.restore(); if (o.ink !== 0) this.ink(p, true, o.ink ?? 4, o.inkC, o.seed ?? 1); c.restore(); }
  /** ink line: thicker on the shadow side, thinner in the sun, with a slow uneven swell */
  ink(p: P2[], closed = true, w = 4, col = INKC, seed = 1, taper = false) { const c = this.c, n = p.length, L = this.L, m = c.getTransform(), mk = Math.hypot(m.a, m.b) || 1, T = (v: P2): P2 => [(m.a * v[0] + m.c * v[1]) / mk, (m.b * v[0] + m.d * v[1]) / mk]; let area = 0; if (closed) for (let i = 0; i < n; i++) { const a = p[i], b = p[(i + 1) % n]; area += a[0] * b[1] - b[0] * a[1]; }
    c.save(); c.strokeStyle = col; c.lineCap = "round"; let d = 0; const tot = closed ? n : n - 1; for (let i = 0; i < tot; i++) { const a = p[i], b = p[(i + 1) % n], l = dist(a, b); d += l; const v = T([(b[1] - a[1]) / (l || 1), -(b[0] - a[0]) / (l || 1)]), s = closed ? Math.sign(area) : 0, face = (v[0] * L[0] + v[1] * L[1]) * s; let k = 0.92 - 0.38 * face + 0.3 * n1(d / (w * 9), seed); if (taper) { const t = i / tot; k *= 0.25 + 0.95 * Math.sin(Math.PI * clamp(0.06 + 0.9 * t)); } c.lineWidth = Math.max(0.4, w * k); c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); } c.restore(); }
  /** one tapered brush stroke */
  stroke(p: P2[], w: number, col: string, a = 1, op: GlobalCompositeOperation = "source-over", t0 = 0.1, t1 = 0.05) { const c = this.c, q = tube(p, (t) => w * 0.5 * Math.min(1, lerp(t0, 1, Math.min(1, t * 3)), lerp(t1, 1, Math.min(1, (1 - t) * 2.4))), 3); c.save(); c.globalAlpha *= a; c.globalCompositeOperation = op; c.fillStyle = col; c.beginPath(); trace(c, q); c.fill(); c.restore(); }
  clip(p: P2[], fn: () => void) { this.c.save(); this.c.beginPath(); trace(this.c, p); this.c.clip(); fn(); this.c.restore(); }
  blur(px: number, fn: () => void) { const c = this.c, f = c.filter; c.filter = `blur(${Math.max(0.01, px * this.s()).toFixed(2)}px)`; fn(); c.filter = f; }
}
/** two-bone reach: where the elbow goes */
export const elbow = (a: P2, b: P2, l1: number, l2: number, side: number): P2 => { const d = Math.min(l1 + l2 - 0.01, Math.max(Math.abs(l1 - l2) + 0.01, dist(a, b))), k = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - k * k)), u: P2 = [(b[0] - a[0]) / (dist(a, b) || 1), (b[1] - a[1]) / (dist(a, b) || 1)]; return [a[0] + u[0] * k - u[1] * h * side, a[1] + u[1] * k + u[0] * h * side]; };
