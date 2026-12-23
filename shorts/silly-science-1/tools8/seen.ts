import { rules } from "../c8audit";
for (const F of JSON.parse(process.env.FR ?? "[1495]")) { const r = rules(F); console.log(F, r.v.seen.map((s: any) => `${s.id}:${(s.area ?? s.hPx ?? 0).toFixed ? (s.area ?? s.hPx).toFixed(0) : ""}`).join(" "), "| big", r.bigProp.join(","), "| lc", r.lcBad.join(",")); }
