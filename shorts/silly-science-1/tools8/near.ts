import { rules } from "../c8audit";
const A = +(process.env.A ?? 1528), B = +(process.env.B ?? 1565); const L: string[] = [];
for (let F = A; F < B; F += 2) L.push(`${F}:${rules(F).near.toFixed(2)}`); console.log(L.join(" "));
