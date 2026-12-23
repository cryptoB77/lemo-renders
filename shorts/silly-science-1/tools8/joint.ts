import { drawn } from "../c8audit";
import { ACTORS7 } from "../acting7";
const a = ACTORS7.find((x) => x.id === (process.env.ID ?? "crew1"))!, F = +(process.env.F ?? 1815);
const { o } = drawn(a, F, [-45, 2, -3] as any);
console.log(Object.entries(o).map(([k, p]: any) => `${k}(${p[0].toFixed(2)},${p[1].toFixed(2)},${p[2].toFixed(2)})`).join(" "));
