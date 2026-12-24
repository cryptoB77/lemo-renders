// C12 S1 helper (owner round 9): the flag (pole + pennant box) vs crew1's (red band) face box, per frame. Env: CAM=[[p],[t],fov] optional (a fixed candidate), FR=[...]
import { rules, boxOf, camOf } from "../c8audit";
import { flag } from "../acting7";
import { storyF } from "../story";
import { toD } from "../acting7";
const fr: number[] = JSON.parse(process.env.FR!), cam = process.env.CAM ? JSON.parse(process.env.CAM) : null;
let worst = 0;
for (const F of fr) {
  const over = cam ? { pos: cam[0], target: cam[1], fov: cam[2], roll: 0 } : undefined;
  const r = rules(F, over as any), c = camOf(F, over as any), cp = (over ?? null)?.pos;
  const f = flag(storyF(F) as any, cp ? (toD(cp) as any) : undefined);
  const rc = r.v.seen.find((s) => s.id === "crew1");
  let ov = 0, fb: any = null;
  if (f && rc) { const u = f.up, b = f.base, pts = [0, 0.11, 0.22, 0.32].map((h) => [b[0] + u[0] * h, b[1] + u[1] * h, b[2] + u[2] * h]);
    pts.push([b[0] + u[0] * 0.27 + 0.14, b[1] + u[1] * 0.27, b[2]]); fb = boxOf(c, pts as any, 0.02);
    const h = rc.head, ix = Math.max(0, Math.min(fb.x1, h.x1) - Math.max(fb.x0, h.x0)), iy = Math.max(0, Math.min(fb.y1, h.y1) - Math.max(fb.y0, h.y0));
    ov = (ix * iy) / Math.max(1e-6, (h.x1 - h.x0) * (h.y1 - h.y0)); }
  worst = Math.max(worst, ov);
  if (process.env.V) console.log(`F${F} crew1 head ${rc ? `x${(rc.head.x0*100).toFixed(0)}-${(rc.head.x1*100).toFixed(0)} y${(rc.head.y0*100).toFixed(0)}-${(rc.head.y1*100).toFixed(0)}` : "-"} flag ${fb ? `x${(fb.x0*100).toFixed(0)}-${(fb.x1*100).toFixed(0)} y${(fb.y0*100).toFixed(0)}-${(fb.y1*100).toFixed(0)}` : "-"} overlap ${(ov*100).toFixed(0)}% cut[${r.cut}] band[${r.band}]`);
}
console.log("worst flag-over-face", (worst * 100).toFixed(0) + "%");
