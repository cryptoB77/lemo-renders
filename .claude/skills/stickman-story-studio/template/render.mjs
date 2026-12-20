// node render.mjs <outdir> "<frames>" [--w 1080 --h 1920 --workers 2 --story ../story.js]
// frames: "0-1949" or "5,40,90". Writes <outdir>/f_00000.jpg. RESUME=1 skips frames already on disk.
import { createRequire } from "module"; const { chromium } = createRequire(import.meta.url)("playwright");
import http from "http"; import fs from "fs"; import path from "path";
const args = process.argv.slice(2), out = args[0], spec = args[1];
const opt = (k, d) => { const i = args.indexOf("--" + k); return i > 0 ? args[i + 1] : d; };
const W = +opt("w", 1080), H = +opt("h", 1920), WORKERS = +opt("workers", 2), STORY = opt("story", "../story.js");
let frames = [];
for (const part of spec.split(",")) { const [a, b] = part.split("-").map(Number); if (b === undefined) frames.push(a); else for (let f = a; f <= b; f++) frames.push(f); }
fs.mkdirSync(out, { recursive: true });
if (process.env.RESUME) frames = frames.filter((f) => !fs.existsSync(path.join(out, `f_${String(f).padStart(5, "0")}.jpg`)));
const root = path.resolve("web"), types = { ".js": "text/javascript", ".html": "text/html", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg" };
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); }).listen(0);
const port = srv.address().port;
const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
let next = 0, done = 0; const t0 = Date.now();
const worker = async (id) => {
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  page.on("pageerror", (e) => console.log(`[w${id}] ERR`, e.message)); page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") console.log(`[w${id}]`, m.text()); });
  await page.goto(`http://localhost:${port}/index.html?w=${W}&h=${H}&story=${encodeURIComponent(STORY)}`);
  await page.waitForFunction("window.ready === true", { timeout: 180000 });
  await page.evaluate(() => { const d = document.createElement("div"); d.id = "flash"; d.style.cssText = "position:fixed;inset:0;background:#fff;opacity:0;pointer-events:none"; document.body.appendChild(d);
    const v = document.createElement("div"); v.style.cssText = "position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse 80% 70% at 50% 48%, rgba(0,0,0,0) 60%, rgba(20,10,30,0.32) 100%)"; document.body.appendChild(v); });
  while (next < frames.length) {
    const f = frames[next++];
    const r = await page.evaluate(async (f) => { const o = await window.renderFrame(f); document.getElementById("flash").style.opacity = o.flash; return o; }, f);
    await page.screenshot({ path: path.join(out, `f_${String(f).padStart(5, "0")}.jpg`), type: "jpeg", quality: 94 });
    done++;
    if (done % 25 === 0 || done === frames.length) { const s = (Date.now() - t0) / 1000; console.log(`${done}/${frames.length} frames, ${(s / done).toFixed(2)} s/frame, eta ${((frames.length - done) * s / done / 60).toFixed(1)} min`); }
  }
  await page.close();
};
await Promise.all(Array.from({ length: Math.min(WORKERS, frames.length) }, (_, i) => worker(i)));
await browser.close(); srv.close();
