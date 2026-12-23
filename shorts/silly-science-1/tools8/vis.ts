import { rules } from "../c8audit";
const id = process.env.ID ?? "bek", A = +(process.env.A ?? 1560), B = +(process.env.B ?? 1621); const L: string[] = [];
for (let F = A; F < B; F += 2) { const r = rules(F); L.push(`${F}:${r.hidden.includes(id) ? "H" : r.v.seen.find((s: any) => s.id === id) ? "v" : "o"}`); }
console.log(id, L.join(" "));
