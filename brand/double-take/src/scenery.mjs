// Hand-built scenery for the banners: ink outlines, soft side shading, three depths. All drawn by code, no outside pictures.
export const INK = "#321D26";
export const rnd = (seed) => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const P = (n) => n.toFixed(1);
export const poly = (pts, close = true) => "M" + pts.map(p => p.map(P).join(" ")).join("L") + (close ? "Z" : "");
/** smooth closed or open curve through points */
export const curve = (p, close = false) => { const n = p.length, g = i => close ? p[(i + n) % n] : p[Math.max(0, Math.min(n - 1, i))]; let d = `M${P(p[0][0])} ${P(p[0][1])}`; for (let i = 0; i < (close ? n : n - 1); i++) { const [a, b, c, e] = [g(i - 1), g(i), g(i + 1), g(i + 2)]; d += `C${P(b[0] + (c[0] - a[0]) / 6)} ${P(b[1] + (c[1] - a[1]) / 6)} ${P(c[0] - (e[0] - b[0]) / 6)} ${P(c[1] - (e[1] - b[1]) / 6)} ${P(c[0])} ${P(c[1])}`; } return d + (close ? "Z" : ""); };
export const path = (d, fill, sw = 7, extra = "") => `<path d="${d}" fill="${fill}" stroke="${sw ? INK : "none"}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" ${extra}/>`;
export const line = (d, col = INK, sw = 6, extra = "") => `<path d="${d}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" ${extra}/>`;
export const lg = (id, stops, x2 = 0, y2 = 1) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a ?? 1}"/>`).join("")}</linearGradient>`;
export const rays = (cx, cy, n, r, fill, op, off = 0) => Array.from({ length: n }, (_, i) => { const a = (i / n) * Math.PI * 2 + off, w = Math.PI / n / 1.15; return `<path d="${poly([[cx, cy], [cx + r * Math.cos(a), cy + r * Math.sin(a)], [cx + r * Math.cos(a + w), cy + r * Math.sin(a + w)]])}" fill="${fill}" opacity="${op}"/>`; }).join("");
/** thick tapered tube along cubic pieces: outline, body, shade, rings */
export function tube(bez, w0, w1, col, dark, light, { rings = 0, seed = 5 } = {}) {
  const pt = [], N = 40; bez.forEach((b, k) => { for (let i = k ? 1 : 0; i <= N; i++) { const t = i / N, u = 1 - t, f = j => u * u * u * b[0][j] + 3 * u * u * t * b[1][j] + 3 * u * t * t * b[2][j] + t * t * t * b[3][j]; pt.push([f(0), f(1)]); } });
  const n = pt.length, W = i => w0 + (w1 - w0) * (i / (n - 1)), nor = i => { const a = pt[Math.max(0, i - 1)], b = pt[Math.min(n - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [-(b[1] - a[1]) / l, (b[0] - a[0]) / l]; };
  const at = (i, s) => { const m = nor(i), w = W(i) / 2; return [pt[i][0] + m[0] * w * s, pt[i][1] + m[1] * w * s]; }, idx = pt.map((_, i) => i), side = (s, r) => (r ? [...idx].reverse() : idx).map(i => at(i, s));
  let o = path(poly([...side(1), ...side(-1, true)]), col, 9) + path(poly([...side(0.94), ...side(0.3, true)]), dark, 0, 'opacity="0.55"') + path(poly([...side(-0.75), ...side(-0.45, true)]), light, 0, 'opacity="0.6"');
  if (rings) for (let k = 1; k < rings; k++) { const i = Math.round((k / rings) * (n - 1)), a = at(i, 1), b = at(i, -1), c = pt[Math.min(n - 1, i + 3)]; o += line(`M${P(a[0])} ${P(a[1])}Q${P(c[0])} ${P(c[1])} ${P(b[0])} ${P(b[1])}`, INK, 5); }
  return o;
}
/** one palm frond: drooping rib with notched leaves */
export function frond(x, y, ang, len, w, col, dark, droop = 0.5, seed = 3) {
  const r = rnd(seed), N = 9, rib = [], dx = Math.cos(ang), dy = Math.sin(ang); for (let i = 0; i <= N; i++) { const t = i / N; rib.push([x + dx * len * t, y + dy * len * t + droop * len * t * t]); }
  const nor = i => { const a = rib[Math.max(0, i - 1)], b = rib[Math.min(N, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]); return [[-(b[1] - a[1]) / l, (b[0] - a[0]) / l], [(b[0] - a[0]) / l, (b[1] - a[1]) / l]]; };
  const half = s => { const o = []; for (let i = 0; i < N; i++) { const [n, t] = nor(i), k = Math.sin(Math.PI * Math.min(1, 0.16 + (i / N) * 0.86)) * w * (0.9 + 0.25 * r()), b = rib[i]; o.push([b[0] + n[0] * s * k * 0.55, b[1] + n[1] * s * k * 0.55], [b[0] + n[0] * s * k + t[0] * len * 0.12, b[1] + n[1] * s * k + t[1] * len * 0.12]); } return o; };
  const a = half(1), b = half(-1); return path(poly([rib[0], ...a, rib[N], ...b.reverse()]), col, 7) + path(poly([rib[0], ...a, rib[N], ...[...rib].reverse()]), dark, 0, 'opacity="0.45"') + line(curve(rib), INK, 5);
}
/** water: closed blob shape with white foam line */
export const water = (d, foam = [], sw = 7) => path(d, "url(#wat)", sw) + foam.map(f => line(f, "#F2FCFF", 9, 'opacity="0.95"')).join("");
export const drop = (x, y, r, a = 0) => `<g transform="translate(${x} ${y}) rotate(${a})">${path(`M0 ${-1.7 * r}C${0.5 * r} ${-0.8 * r} ${r} ${-0.4 * r} ${r} ${0.15 * r}A${r} ${r} 0 1 1 ${-r} ${0.15 * r}C${-r} ${-0.4 * r} ${-0.5 * r} ${-0.8 * r} 0 ${-1.7 * r}Z`, "url(#wat)", 6)}<ellipse cx="${-0.35 * r}" cy="${0.15 * r}" rx="${0.2 * r}" ry="${0.34 * r}" fill="#F2FCFF"/></g>`;
/** splash or bush: n round-tipped lobes round a middle; a0..a1 = part of the circle, k = how thin the lobes are */
export function burst(cx, cy, r0, r1, n, seed = 7, a0 = 0, a1 = Math.PI * 2, k = 1.3) { const r = rnd(seed), p = [], full = a1 - a0 > 6.2, Q = 12, R = Array.from({ length: n }, () => r1 * (0.78 + 0.4 * r())); for (let i = 0; i < n; i++) for (let q = 0; q < Q; q++) { const t = q / Q, a = a0 + ((a1 - a0) * (i + t)) / n, l = Math.pow((1 - Math.cos(t * Math.PI * 2)) / 2, k); const v = r0 + (R[i] - r0) * l; p.push([cx + Math.cos(a) * v, cy + Math.sin(a) * v]); } if (!full) p.push([cx + Math.cos(a1) * r0, cy + Math.sin(a1) * r0]); return curve(p, full) + (full ? "" : "Z"); }
export const dune = (y, amp, ph, W = 2560, H = 1440) => { const p = []; for (let i = -1; i <= 9; i++) p.push([i * W / 8, y + amp * Math.sin(i * 1.15 + ph) + amp * 0.4 * Math.sin(i * 2.3 + ph)]); return curve(p) + `L${W + 400} ${H + 20}L-400 ${H + 20}Z`; };
export const ripples = (y0, y1, n, col, seed, W = 2560) => { const r = rnd(seed); let o = ""; for (let i = 0; i < n; i++) { const x = r() * W, y = y0 + (y1 - y0) * r(), l = 90 + 190 * r(); o += line(`M${P(x)} ${P(y)}q${P(l * 0.25)} -12 ${P(l * 0.5)} 0t${P(l * 0.5)} 0`, col, 5, 'opacity="0.55"'); } return o; };
