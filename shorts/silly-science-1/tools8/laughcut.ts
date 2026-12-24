import { rules } from "../c8audit";
for (const F of [380, 400, 420, 445]) { const r = rules(F);
  console.log(F, "cut:", r.cut.join(","), "|", r.v.seen.filter((s) => s.head.x1 > 0.85 || s.head.x0 < 0.15).map((s) => `${s.id} h=${(s.hPx / 19.2).toFixed(0)}% head x ${s.head.x0.toFixed(2)}-${s.head.x1.toFixed(2)} y ${s.head.y0.toFixed(2)}-${s.head.y1.toFixed(2)} front=${s.box.front} box x ${s.box.x0.toFixed(2)}-${s.box.x1.toFixed(2)}`).join(" ; ")); }
