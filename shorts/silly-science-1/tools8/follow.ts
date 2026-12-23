// C8 helper: search a camera that FOLLOWS the lead's x (pos = [lx+px, Y, pz], tgt = [lx+tx, ty, tz]). Env: FR LEAD MUSTSEE PXS PZS TXS TYS TZS Y FOV STATUE=min share CX
import * as THREE from "three";
import { rules, boxOf, camOf } from "../c8audit";
import { nose } from "../story";
import { STATUE } from "../layout";
const E = (k: string, d?: string) => JSON.parse(process.env[k] ?? d!);
const fr: number[] = E("FR"), lead = process.env.LEAD!, must: string[] = E("MUSTSEE", "[]"), Y = Number(process.env.Y ?? 1.05), fov = Number(process.env.FOV ?? 87.7), CX: number[] = E("CX", "[0.3,0.7]");
const stMin = Number(process.env.STATUE ?? 0), out: [number, string][] = [];
import { ACTORS7 } from "../acting7";
import { drawn } from "../c8audit";
const LX: Record<number, number> = {}; for (const F of fr) { const a = ACTORS7.find((x) => x.id === lead)!; LX[F] = drawn(a, F, [0, 2, 0] as any).o.head[0]; }
for (const px of E("PXS")) for (const pz of E("PZS")) for (const tx of E("TXS")) for (const ty of E("TYS", "[1.4]")) for (const tz of E("TZS")) {
  let sc = 0, w = 0; const why: string[] = [];
  for (const F of fr) { const lx = LX[F];
    const cam = { pos: [lx + px, Y, pz], target: [lx + tx, ty, tz], fov, roll: 0 } as any, r = rules(F, cam), s = r.v.seen.find((q) => q.id === lead && q.box.front);
    if (!s || r.hidden.includes(lead)) { sc += 100; why.push(F + "lead?"); continue; }
    const hx = (s.head.x0 + s.head.x1) / 2; w += (s.head.x1 - s.head.x0) * 1080; if (hx < CX[0] || hx > CX[1]) { sc += 30; why.push("off" + hx.toFixed(2)); }
    for (const o of r.v.seen) if (o.id !== lead && o.box.front && o.dist < s.dist) { const ox = Math.min(o.head.x1, s.head.x1) - Math.max(o.head.x0, s.head.x0), oy = Math.min(o.head.y1, s.head.y1) - Math.max(o.head.y0, s.head.y0);
      const bx = Math.min(o.box.x1, s.head.x1) - Math.max(o.box.x0, s.head.x0), by = Math.min(o.box.y1, s.head.y1) - Math.max(o.box.y0, s.head.y0);
      if ((ox > 0 && oy > 0) || (bx > 0.3 * (s.head.x1 - s.head.x0) && by > 0)) { sc += 15; why.push("ovl:" + o.id); } }
    const hy = (s.head.y0 + s.head.y1) / 2; if (hy > 0.6) { sc += 10; why.push("hy" + hy.toFixed(2)); }
    const big = Math.max(...r.v.seen.filter((o) => o.box.front && !r.hidden.includes(o.id)).map((o) => o.head.x1 - o.head.x0)); if (s.head.x1 - s.head.x0 < Number(process.env.NB ?? 0.85) * big) { sc += 10; why.push("notbig"); }
    for (const m of must) { const q = r.v.seen.find((o) => o.id === m && o.box.front); if (!q || r.hidden.includes(m) || q.head.x0 < 0 || q.head.x1 > 1) { sc += 8; why.push("m:" + m); } }
    if (stMin > 0) { const c = camOf(F, cam), sx = STATUE.at[0] + nose(F) - nose(0), pts: any[] = []; for (const x of [-1.1, 1.1]) for (const z of [-0.7, 0.7]) for (const y of [0.5, 5.5]) pts.push([sx + x, y, STATUE.at[1] + z]);
      const b = boxOf(c, pts), sh = b.front ? Math.max(0, Math.min(1, b.x1) - Math.max(0, b.x0)) * Math.max(0, Math.min(1, b.y1) - Math.max(0, b.y0)) : 0; if (sh < stMin) { sc += 20; why.push("st" + sh.toFixed(2)); } }
    sc += 25 * (r.cut.length + r.backs.length + r.band.length + r.lcBad.length + r.bigProp.length); if (r.cut.length + r.lcBad.length + r.bigProp.length) why.push(`cut${r.cut} lc${r.lcBad.map((x: string) => x.split(" ")[0])} big${r.bigProp}`); if (r.near < 0.8) { sc += 50; why.push("near"); } }
  sc -= w / fr.length / 10; out.push([sc, `${sc.toFixed(1)} p(${px},${pz}) t(${tx},${ty},${tz}) leadW${(w / fr.length).toFixed(0)} ${why.slice(0, 7).join(" ")}`]);
}
out.sort((a, b) => a[0] - b[0]); console.log(out.slice(0, Number(process.env.TOP ?? 8)).map((o) => o[1]).join("\n"));
