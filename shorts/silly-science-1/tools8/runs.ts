// C8 helper: per-frame problem list for a frame range. Env: A B
import { rules } from "../c8audit";
import { shotAt } from "../camera8";
import { storyF } from "../story";
const A = Number(process.env.A ?? 0), B = Number(process.env.B ?? 2030), out: string[] = [];
for (let F = A; F < B; F += Number(process.env.STEP ?? 3)) { const r = rules(F); const s = [...r.cut.map((c: string) => "cut:" + c), ...r.lcBad.map((c: string) => "lc:" + c), ...r.bigProp.map((c: string) => "big:" + c), ...r.backs.map((c: string) => "back:" + c), ...r.band.map((c: string) => "band:" + c)];
  if (s.length) out.push(`f${F} ${shotAt(storyF(F)).id}: ${s.join(" ")}`); }
console.log(out.join("\n"));
