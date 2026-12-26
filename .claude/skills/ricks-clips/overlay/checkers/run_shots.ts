// built and run by tools/render.py:  the film is injected by esbuild as "@film"
import fs from "fs";
import { film } from "@film";
import { checkShots } from "./shot_check";
const [, , name, historyFile] = process.argv;
let hist: { film: string; types: string[] }[] = [];
try { hist = JSON.parse(fs.readFileSync(historyFile, "utf8")); } catch {}
const r = checkShots(film, hist, name);
for (const l of r.fails) console.log(l);
console.log(`SHOTS: ${r.pass ? "PASS" : "FAIL"} (${film.shots.length} shots, ${r.fails.length} fail)`);
console.log("TYPES " + JSON.stringify(r.types));
process.exit(r.pass ? 0 : 1);
