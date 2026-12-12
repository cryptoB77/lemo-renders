// Pre-pass (runs in CI, reads the same Terrarium tiles the map uses):
// 1) finds the river (lowest ground in a box around Phantom Ranch) and uses Yavapai Point as the rim start,
// 2) writes src/path.json (camera start/end/bearing), 3) writes src/elev.json = depth below the rim at the
//    camera's ground point on every frame (deepest point reached so far, smoothed, metres).
// Usage: node scripts/elev.mjs [tileUrlTemplate]
import fs from 'node:fs';
import {PNG} from 'pngjs';
import {progress} from '../src/camPath.mjs';
const TOTAL = 300, Z = 11;
const url = process.argv[2] || 'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png';
const cache = new Map();
async function tile(x, y) {
  const k = `${x}/${y}`;
  if (!cache.has(k)) {
    const u = url.replace('{z}', Z).replace('{x}', x).replace('{y}', y);
    const r = await fetch(u);
    if (!r.ok) throw new Error(`tile ${u} -> ${r.status}`);
    cache.set(k, PNG.sync.read(Buffer.from(await r.arrayBuffer())));
  }
  return cache.get(k);
}
async function ground(lon, lat) {
  const n = 2 ** Z;
  const fx = ((lon + 180) / 360) * n;
  const fy = ((1 - Math.log(Math.tan(lat * Math.PI / 180) + 1 / Math.cos(lat * Math.PI / 180)) / Math.PI) / 2) * n;
  const tx = Math.floor(fx), ty = Math.floor(fy);
  const img = await tile(tx, ty);
  const px = Math.min(255, Math.floor((fx - tx) * 256)), py = Math.min(255, Math.floor((fy - ty) * 256));
  const i = (py * 256 + px) * 4;
  return img.data[i] * 256 + img.data[i + 1] + img.data[i + 2] / 256 - 32768;
}
// rim start: Yavapai Point (South Rim). river end: lowest ground in a box around Phantom Ranch.
const start = [-112.1181, 36.0658];
let end = [-112.0956, 36.1075], low = 1e9;
for (let lo = -112.1076; lo <= -112.0836; lo += 0.0015)
  for (let la = 36.0955; la <= 36.1195; la += 0.0015) {
    const g = await ground(lo, la);
    if (g < low) { low = g; end = [lo, la]; }
  }
const bearing = (Math.atan2((end[0] - start[0]) * Math.cos(36.08 * Math.PI / 180), end[1] - start[1]) * 180 / Math.PI + 360) % 360;
fs.writeFileSync(new URL('../src/path.json', import.meta.url), JSON.stringify({start, end, bearing}));
const STEP = 5, pts = [];
for (let f = 0; f < TOTAL + STEP; f += STEP) {
  const p = progress(Math.min(f, TOTAL - 1) / (TOTAL - 1));
  pts.push(await ground(start[0] + (end[0] - start[0]) * p, start[1] + (end[1] - start[1]) * p));
}
const W = 3; // smoothing window (samples each side); edges repeat the end sample so the start is not pulled down
const sm = pts.map((_, i) => { let s = 0; for (let k = -W; k <= W; k++) s += pts[Math.min(pts.length - 1, Math.max(0, i + k))]; return s / (2 * W + 1); });
const rim = sm[0]; // depth is measured from the smoothed height at the rim start, so frame 0 reads exactly 0
let best = 0; const depth = sm.map((v) => (best = Math.max(best, rim - v)));
const out = [];
for (let f = 0; f < TOTAL; f++) { const a = Math.floor(f / STEP), b = Math.min(depth.length - 1, a + 1), w = (f % STEP) / STEP; out.push(Math.round((depth[a] * (1 - w) + depth[b] * w) * 10) / 10); }
fs.writeFileSync(new URL('../src/elev.json', import.meta.url), JSON.stringify({raw: pts.map(Math.round), cum: out, rim: Math.round(rim), river: Math.round(low)}));
console.log('path', JSON.stringify({start, end, bearing: bearing.toFixed(1)}), '| rim', rim.toFixed(0), 'm, river', low.toFixed(0), 'm, depth at end', out[TOTAL - 1]);
