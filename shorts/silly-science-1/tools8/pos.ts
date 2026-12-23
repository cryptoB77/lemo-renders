import { drawn } from "../c8audit";
import { ACTORS7 } from "../acting7";
const ids = JSON.parse(process.env.IDS!), fr = JSON.parse(process.env.FR!);
for (const F of fr) console.log(F, ids.map((id: string) => { const a = ACTORS7.find((x) => x.id === id)!; const h = drawn(a, F, [0, 2, -20]).o.head; return `${id}(${h[0].toFixed(2)},${h[2].toFixed(2)})`; }).join(" "));
