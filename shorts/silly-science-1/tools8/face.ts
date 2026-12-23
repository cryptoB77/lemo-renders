import { drawn } from "../c8audit";
import { ACTORS7 } from "../acting7";
const id = process.env.ID ?? "bek", a = ACTORS7.find((x) => x.id === id)!, F = +(process.env.F ?? 1580);
const { o } = drawn(a, F, [0, 2, 0] as any); const h = o.head;
const out: string[] = [];
for (let deg = 0; deg < 360; deg += 30) { const r = 2.5, c = [h[0] + r * Math.cos(deg * Math.PI / 180), 1.1, h[2] + r * Math.sin(deg * Math.PI / 180)];
  const d = drawn(a, F, [c[0] / 0.5, c[1] / 0.5, c[2] / 0.5] as any); out.push(`${deg}:(${c[0].toFixed(1)},${c[2].toFixed(1)}) f=${(d as any).facing?.toFixed(2)}`); }
console.log(id, F, `head (${h[0].toFixed(2)},${h[2].toFixed(2)})`, out.join("  "));
