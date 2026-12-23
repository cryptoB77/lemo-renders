// C8 helper: grid-search a static camera for frames FR. Env: FR, LEAD (centred, unhidden), MUSTSEE (visible, unhidden, facing), XS ZS (pos grids), Y, TGT=[x,y,z], TDX TDZ (target offsets), FOV, CX=[lo,hi]
import { rules, boxOf, camOf } from "../c8audit";
import { nose } from "../story";
import { STATUE, moundAt } from "../layout";
import * as THREE from "three";
const E = (k: string, d?: string) => JSON.parse(process.env[k] ?? d!);
const fr: number[] = E("FR"), lead: string = process.env.LEAD!, must: string[] = E("MUSTSEE", "[]"), xs: number[] = E("XS"), zs: number[] = E("ZS"), Y = Number(process.env.Y ?? 1.2);
const T: number[] = E("TGT"), tdx: number[] = E("TDX", "[0]"), tdz: number[] = E("TDZ", "[0]"), tdy: number[] = E("TDY", "[0]"), fov = Number(process.env.FOV ?? 87.7), CX: number[] = E("CX", "[0.38,0.62]");
const out: [number, string][] = [];
for (const x of xs) for (const z of zs) for (const dx of tdx) for (const dz of tdz) for (const dy of tdy) {
  const cam = { pos: [x, Y, z], target: [T[0] + dx, T[1] + dy, T[2] + dz], fov, roll: 0 } as any; let sc = 0, w = 0; const why: string[] = [];
  for (const F of fr) { const r = rules(F, cam), s = r.v.seen.find((q) => q.id === lead && q.box.front);
    if (!s || r.hidden.includes(lead)) { sc += 100; why.push("lead?"); continue; }
    if (r.cut.length + r.backs.length + r.lcBad.length + r.bigProp.length) why.push(`c${r.cut}b${r.backs}l${r.lcBad.map((x: string) => x.split(' ')[0])}g${r.bigProp}`);
    const hx = (s.head.x0 + s.head.x1) / 2, hy = (s.head.y0 + s.head.y1) / 2; w += (s.head.x1 - s.head.x0) * 1080;
    if (hx < CX[0] || hx > CX[1]) { sc += 30; why.push("off" + hx.toFixed(2)); } if (hy > 0.6 || hy < 0.2) { sc += 20; why.push("hy" + hy.toFixed(2)); }
    for (const m of must) { const q = r.v.seen.find((o) => o.id === m && o.box.front); if (!q || r.hidden.includes(m) || q.head.x0 < 0 || q.head.x1 > 1 || (q.facing ?? 1) < 0.05) { sc += 15; why.push("m:" + m); } }
    if (process.env.STATUE) { const c = camOf(F, cam), sx = STATUE.at[0] + nose(F) - nose(0), pts: any[] = []; for (const x of [-1.1, 1.1]) for (const z of [-0.7, 0.7]) for (const y of [0.5, 5.5]) pts.push([sx + x, y, STATUE.at[1] + z]);
      const b = boxOf(c, pts); if (!b.front || b.x0 < 0 || b.x1 > 1 || b.y0 < 0.01) { sc += 40; why.push(`st${b.x0.toFixed(2)}-${b.x1.toFixed(2)},${b.y0.toFixed(2)}`); } }
    if (process.env.MOUND) { const c = camOf(F, cam), m = moundAt(F), cp = cam.pos; const pts: [string, number[]][] = [["top", [m.x, Math.max(0.2, m.ry * 0.9), 0]], ["nose", [m.x + m.rx + 0.3, 0.45, 0.6]]];
      for (const [nm, P] of pts) { const v = new THREE.Vector3(...P).project(c), x = (v.x + 1) / 2, y = (1 - v.y) / 2, d = Math.hypot(P[0] - cp[0], P[2] - cp[2]);
        const hid = v.z > 1 || x < 0.05 || x > 0.95 || y < 0.05 || y > 0.95 || r.v.seen.some((o) => o.dist < d - 0.3 && o.box.front && x > o.box.x0 && x < o.box.x1 && y > o.box.y0 && y < o.box.y1);
        if (hid) { sc += 25; why.push(nm + "?"); } } }
    sc += 25 * (r.cut.length + r.backs.length + r.band.length + r.lcBad.length + r.bigProp.length); if (r.near < 0.8) { sc += 50; why.push("near"); } }
  sc -= w / fr.length / 10; out.push([sc, `${sc.toFixed(1)} pos(${x},${Y},${z}) tgt(${(T[0] + dx).toFixed(2)},${(T[1] + dy).toFixed(2)},${(T[2] + dz).toFixed(2)}) leadW${(w / fr.length).toFixed(0)} ${why.slice(0, 8).join(" ")}`]);
}
out.sort((a, b) => a[0] - b[0]); console.log(out.slice(0, Number(process.env.TOP ?? 8)).map((o) => o[1]).join("\n"));
