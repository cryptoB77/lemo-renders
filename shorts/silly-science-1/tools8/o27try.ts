// try camera offsets on one shot: env SHOT id prefix, CANDS = JSON list of {p:[dx,dy,dz], t:[dx,dy,dz], fov?}
import { rules } from "../c8audit";
import { filmCam, SHOTS } from "../camera8";
const sh = SHOTS.find((s) => s.id.startsWith(process.env.SHOT!))!;
const cands = JSON.parse(process.env.CANDS!) as { p: number[]; t: number[]; fov?: number }[];
const named = ["tamu", "haru", "bek"];
for (const c of cands) {
  const runs: Record<string, number> = {}, cur: Record<string, number> = {}; let near = 9, back = 0, minNamedH = 9;
  for (let F = sh.a; F < sh.b; F++) {
    const b = filmCam(F), over = { pos: [b.pos[0] + c.p[0], b.pos[1] + c.p[1], b.pos[2] + c.p[2]], target: [b.target[0] + c.t[0], b.target[1] + c.t[1], b.target[2] + c.t[2]], fov: c.fov ?? b.fov, roll: 0 } as any;
    const r = rules(F, over, !!sh.close); const now = new Set(r.cut);
    for (const id of Object.keys(cur)) if (!now.has(id)) { runs[id] = Math.max(runs[id] ?? 0, cur[id]); delete cur[id]; }
    for (const id of now) cur[id] = (cur[id] ?? 0) + 1;
    near = Math.min(near, r.near); back += r.backs.length;
    for (const n of r.named) if (n.box.front && !r.hidden.includes(n.id)) minNamedH = Math.min(minNamedH, n.hPx / 19.2);
  }
  for (const id of Object.keys(cur)) runs[id] = Math.max(runs[id] ?? 0, cur[id]);
  const bad = Object.entries(runs).filter(([id, n]) => n > (named.includes(id) ? 12 : 20));
  console.log(JSON.stringify(c), "| runs", JSON.stringify(runs), "| BAD", bad.length, "| near", near.toFixed(2), "| backs", back);
}
