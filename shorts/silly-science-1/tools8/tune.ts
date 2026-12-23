// C8 helper: shift a shot's keys (target dx,dz; optional camera dx,dz) and score the C8 rules over [A,B). Env: SHOT KEYS A B MUST MOVEP TOP
import * as THREE from "three";
import { rules, drawn, camOf } from "../c8audit";
import { ACTORS7 } from "../acting7";
import { filmCam } from "../camera8";
import { SHOTS } from "../camera8";
const sh = SHOTS.find((s) => s.id.startsWith(process.env.SHOT!))!, ks: number[] = JSON.parse(process.env.KEYS!);
const orig = sh.keys.map((k) => ({ pos: [...k.pos], tgt: [...k.tgt] }));
const A = Number(process.env.A), B = Number(process.env.B), must: string[] = JSON.parse(process.env.MUST ?? "[]"), MOVEP = process.env.MOVEP === "1";
const st = JSON.parse(process.env.STEPS ?? "[-0.6,-0.3,0,0.3,0.6]"), ps = MOVEP ? JSON.parse(process.env.PSTEPS ?? "[-0.4,0,0.4]") : [0];
const res: [number, string][] = [];
for (const dx of st) for (const dz of st) for (const px of ps) for (const pz of ps) {
  ks.forEach((i) => { const k = sh.keys[i]; k.tgt = [orig[i].tgt[0] + dx, orig[i].tgt[1], orig[i].tgt[2] + dz] as any; k.pos = [orig[i].pos[0] + px, orig[i].pos[1], orig[i].pos[2] + pz] as any; });
  let sc = 0; const why: Record<string, number> = {};
  for (let F = A; F < B; F += Number(process.env.FSTEP ?? 3)) { const r = rules(F); const add = (k: string, w: number) => { sc += w; why[k] = (why[k] ?? 0) + 1; };
    r.cut.forEach((c: string) => add("cut:" + c, 10)); r.lcBad.forEach((c: string) => add("lc:" + c.split(" ")[0], 10)); r.bigProp.forEach((c: string) => add("big:" + c, 5)); r.band.forEach((c: string) => add("band:" + c, 4)); r.backs.forEach((c: string) => add("back:" + c, 15));
    for (const m of must) if (!r.v.seen.find((s) => s.id === m) || r.hidden.includes(m)) add("miss:" + m, 20); if (r.near < 0.8) add("near", 20); }
  if (process.env.HAND) { const H = JSON.parse(process.env.HAND), a = ACTORS7.find((x) => x.id === H.id)!; let worst = 99;
    for (const [f0, f1] of H.ranges) for (let F = f0; F <= f1; F += 2) { const c = camOf(F), cp = filmCam(F).pos, { o, r } = drawn(a, F, [cp[0] / 0.5, cp[1] / 0.5, cp[2] / 0.5] as any);
      const P = (m: any) => { const v = new THREE.Vector3(...m).project(c); return [v.x * 540, v.y * 960]; }, h = P(o.head), hu = P([o.head[0], o.head[1] + r, o.head[2]]), hd = P(o[H.hand]);
      const q = Math.hypot(hd[0] - h[0], hd[1] - h[1]) / Math.hypot(hu[0] - h[0], hu[1] - h[1]); worst = Math.min(worst, q); }
    if (worst < 1.45) { sc += 50 * (1.45 - worst) * 10; why["hand"] = +worst.toFixed(2); } else why["hand"] = +worst.toFixed(2); }
  res.push([sc, `${sc} d=(${dx},${dz}) p=(${px},${pz}) ${JSON.stringify(why)}`]);
}
ks.forEach((i) => { sh.keys[i].pos = orig[i].pos as any; sh.keys[i].tgt = orig[i].tgt as any; });
res.sort((a, b) => a[0] - b[0]); console.log(res.slice(0, Number(process.env.TOP ?? 6)).map((r) => r[1]).join("\n"));
