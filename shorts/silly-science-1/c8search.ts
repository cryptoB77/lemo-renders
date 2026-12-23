// C8 camera search (tool, not film code): for one beat, try fixed cameras round a target and score them on the C8 rules.
// SPEC env JSON: { frames:[...], tgt:[x,y,z], must:[ids fully in frame], main:"id", mainH:[lo,hi] (share of height), fov, close, dist:[lo,hi], avoidZ?:sign }
import { rules } from "./c8audit";
import { floorY } from "./layout";
const S = JSON.parse(process.env.SPEC!);
const out: { s: number; pos: number[]; note: string }[] = [];
for (let d = S.dist[0]; d <= S.dist[1] + 1e-9; d += 0.35) for (let yaw = S.yaw?.[0] ?? 0; yaw < (S.yaw?.[1] ?? 360); yaw += 8) for (const h of [1.0, 1.12, 1.24]) {
  const pos: [number, number, number] = [S.tgt[0] + Math.sin(yaw * Math.PI / 180) * d, h, S.tgt[2] + Math.cos(yaw * Math.PI / 180) * d];
  if (S.zSide && Math.sign(pos[2] - S.tgt[2]) !== S.zSide) continue;
  if (Math.abs(pos[2]) > (S.zMax ?? 4.5)) continue;
  { let bad = false; for (let t = 0; t <= 1; t += 0.1) { const x = pos[0] + (S.tgt[0] - pos[0]) * t, z = pos[2] + (S.tgt[2] - pos[2]) * t; if (floorY(x, z) > 0.25) bad = true; } if (bad) continue; }
  let score = 0; const notes: string[] = [];
  for (const F of S.frames) {
    const r = rules(F, { pos, target: S.tgt, fov: S.fov, roll: 0 }, S.close);
    const seen = new Map(r.v.seen.map((x) => [x.id, x]));
    for (const m of S.must) { const x = seen.get(m); if (!x || x.part || !x.box.front) { score += 30; notes.push(`${m}?`); } else if (r.hidden.includes(m)) { score += 20; notes.push(`${m}-hid`); } }
    score += 25 * r.lcBad.length + 12 * r.bigProp.length + 15 * r.cut.length + 8 * r.band.length; score += 40 * r.backs.length; if (r.backs.length) notes.push(...r.backs.map((b: string) => b + '-back')); if (r.lcBad.length) notes.push(...r.lcBad.map((q) => q.split(" ")[0]));
    if (r.cut.length) notes.push(...r.cut.map((q) => "cut:" + q));
    if (r.near < 0.8) { score += 40; notes.push("near"); }
    const mm = seen.get(S.main); if (mm && S.centre) { const cx = (mm.head.x0 + mm.head.x1) / 2; score += 60 * Math.max(0, Math.abs(cx - 0.5) - 0.12); }
    if (mm) { const hh = mm.hPx / 1920; if (hh < S.mainH[0]) score += 200 * (S.mainH[0] - hh); if (hh > S.mainH[1]) score += 200 * (hh - S.mainH[1]); } else { score += 60; notes.push('main?'); }
    const pr = r.v.props.filter((p) => { const q = p.box; return q.y1 > 0.55; }).length; score += 0.5 * pr;   // fewer props in the lower frame
  }
  out.push({ s: score, pos: pos.map((x) => +x.toFixed(2)), note: [...new Set(notes)].join(" ") });
}
out.sort((a, b) => a.s - b.s);
for (const o of out.slice(0, Number(process.env.TOP ?? 8))) console.log(o.s.toFixed(1), JSON.stringify(o.pos), o.note);
if (process.env.JOBS) { const L = out.slice(0, 4).map((o, i) => ({ frame: S.frames[Math.floor(S.frames.length / 2)], name: `${process.env.NAME}${i}`, props: { captions: false, cast: true, c7: true, look: { pos: o.pos, target: S.tgt, fov: S.fov } } })); require('fs').writeFileSync(process.env.JOBS, JSON.stringify(L)); }
