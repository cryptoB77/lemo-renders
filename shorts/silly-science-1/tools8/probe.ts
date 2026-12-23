// C8 helper: what a candidate camera sees. Env: CAM=[[px,py,pz],[tx,ty,tz],fov] FR=[frames]  (or CAM unset = film camera)
import { rules, PROPS, boxOf, camOf } from "../c8audit";
import { nose } from "../story";
import { STATUE } from "../layout";
const fr: number[] = JSON.parse(process.env.FR!), cam = process.env.CAM ? JSON.parse(process.env.CAM) : null;
for (const F of fr) {
  const over = cam ? { pos: cam[0], target: cam[1], fov: cam[2] ?? 87.7, roll: 0 } : undefined;
  const r = rules(F, over as any), v = r.v;
  const row = v.seen.filter((s) => s.box.front).map((s) => { const hx = (s.head.x0 + s.head.x1) / 2, hy = (s.head.y0 + s.head.y1) / 2;
    return `${s.id}${r.hidden.includes(s.id) ? "(HID)" : ""} x${(hx * 100).toFixed(0)} y${(hy * 100).toFixed(0)} w${((s.head.x1 - s.head.x0) * 1080).toFixed(0)} f${(s.facing ?? 1).toFixed(2)} d${s.dist.toFixed(1)}`; });
  console.log(`F${F} cut[${r.cut}] band[${r.band}] backs[${r.backs}] lc[${r.lcBad}] big[${r.bigProp}] near${r.near.toFixed(2)}\n  ` + row.join("\n  "));
  { const c = camOf(F, over as any), sx = STATUE.at[0] + nose(v.Fs) - nose(0), pts: any[] = []; for (const x of [-1.1, 1.1]) for (const z of [-0.7, 0.7]) for (const y of [0.5, 5.5]) pts.push([sx + x, y, STATUE.at[1] + z]);
    const b = boxOf(c, pts); console.log(`  statue box x ${(b.x0*100).toFixed(0)}-${(b.x1*100).toFixed(0)} y ${(b.y0*100).toFixed(0)}-${(b.y1*100).toFixed(0)} front ${b.front}`); }
  if (process.env.PROPS) for (const p of v.props) console.log(`  prop ${p.id} x${((p.box.x0 + p.box.x1) * 50).toFixed(0)} y${((p.box.y0 + p.box.y1) * 50).toFixed(0)} y0 ${(p.box.y0 * 100).toFixed(0)} y1 ${(p.box.y1 * 100).toFixed(0)}`);
}
