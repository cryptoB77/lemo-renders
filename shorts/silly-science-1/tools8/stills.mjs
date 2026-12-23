// batch stills with ONE bundle: node tools8/stills.mjs <comp> <outdir> <scale> <jobs.json>
// jobs.json: [{ "frame": 210, "name": "f210", "props": {...optional extra props} }]
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { readFileSync, mkdirSync } from "node:fs";
import path from "node:path";
const [comp, outdir, scale, jobsFile] = process.argv.slice(2);
const jobs = JSON.parse(readFileSync(jobsFile, "utf8"));
mkdirSync(outdir, { recursive: true });
const t0 = Date.now();
const serveUrl = await bundle({ entryPoint: path.resolve("shorts/silly-science-1/index.ts") });
const opts = { browserExecutable: "/usr/bin/google-chrome", chromiumOptions: { gl: "angle" }, logLevel: "error" };
let last = null;
for (const j of jobs) {
  const inputProps = j.props ?? {};
  const key = JSON.stringify(inputProps);
  if (!last || last.key !== key) last = { key, c: await selectComposition({ serveUrl, id: comp, inputProps, ...opts }) };
  await renderStill({ composition: last.c, serveUrl, frame: j.frame, output: path.join(outdir, (j.name ?? "f" + j.frame) + ".png"), scale: Number(scale), inputProps, ...opts });
}
console.log(`stills: ${jobs.length} in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
