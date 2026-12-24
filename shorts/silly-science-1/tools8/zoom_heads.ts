// fix round 2026-12-24 F8: the head centre (world m) of the zoomed character at every story frame of each snap zoom, from the drawn
// skeleton (c8audit.drawn) seen from the base camera. Written to zoom8.json, read by camera8.ts (the film camera never imports c8audit).
//   npx esbuild shorts/silly-science-1/tools8/zoom_heads.ts --bundle --platform=node --outfile=out/zh.cjs && node out/zh.cjs
import * as fs from "fs";
import { drawn } from "../c8audit";
import { actorsAt, toD } from "../acting7";
import { storyCam, ZOOMS } from "../camera8";
const out: Record<string, { f: number; head: number[]; chin: number[] }[]> = {};
for (const z of ZOOMS) {
  out[z.id] = [];
  for (let f = Math.floor(z.at) - 1; f <= Math.ceil(z.at + z.len) + 1; f++) {
    const a = actorsAt(f).find((x) => x.id === z.who)!, cp = storyCam(f).pos as any, { o } = drawn(a as any, f, toD(cp) as any);
    out[z.id].push({ f, head: o.head.map((v: number) => +v.toFixed(4)), chin: o.chin.map((v: number) => +v.toFixed(4)), handR: o.handR.map((v: number) => +v.toFixed(4)), handL: o.handL.map((v: number) => +v.toFixed(4)) } as any);
  }
}
fs.writeFileSync("shorts/silly-science-1/zoom8.json", JSON.stringify(out, null, 0));
console.log(Object.entries(out).map(([k, v]) => `${k}: ${v.length} frames, head ${v[0].head.join(",")}`).join("\n"));
