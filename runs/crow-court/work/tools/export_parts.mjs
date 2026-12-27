// run from my-shorts: node ../work/tools/export_parts.mjs  -> work/parts-guide/<figure>/<part>.png, one sheet per figure, parts.json
import { execFileSync } from "node:child_process"; import { mkdirSync, writeFileSync } from "node:fs"; import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
execFileSync("npx", ["esbuild", "shorts/crow-court/rig/guide.ts", "--bundle", "--outfile=out/guide.js", "--log-level=error", "--alias:three=./node_modules/three/build/three.module.js"]);
const b = await chromium.launch(), p = await b.newPage(); await p.addScriptTag({ path: "out/guide.js" }); const G = await p.evaluate(() => window.GUIDE()); await b.close();
const O = "../work/parts-guide", J = {};
for (const f of G) { mkdirSync(`${O}/${f.figure}`, { recursive: true }); J[f.figure] = { px_per_metre: f.ppm, parts: {} }; for (const q of f.parts) { writeFileSync(`${O}/${f.figure}/${q.name}.png`, Buffer.from(q.png.split(",")[1], "base64")); J[f.figure].parts[q.name] = { size: [q.w, q.h], pivot: q.pivot }; }
  execFileSync("montage", [...f.parts.flatMap((q) => ["-label", `${q.name}`, `${O}/${f.figure}/${q.name}.png`]), "-background", "#EDEDED", "-geometry", "+24+18", "-tile", "4x", "-pointsize", "26", `${O}/${f.figure}-sheet.png`]); }
writeFileSync(`${O}/parts.json`, JSON.stringify(J, null, 1)); console.log(Object.entries(J).map(([k, v]) => k + " " + Object.keys(v.parts).length).join(", "));
