// node render.mjs <outdir> "<frames>" [--w 1080 --h 1920 --workers 2 --story ../story.js]
// frames: "0-1949" or "5,40,90". Writes <outdir>/f_00000.jpg. RESUME=1 skips frames already on disk.
import { createRequire } from "module"; const { chromium } = createRequire(import.meta.url)("playwright");
import http from "http"; import fs from "fs"; import path from "path"; import { execFileSync, spawnSync } from "child_process";
import { fingerprint, sources, sha } from "./fingerprint.mjs";
const args = process.argv.slice(2), out = args[0], spec = args[1];
const opt = (k, d) => { const i = args.indexOf("--" + k); return i > 0 ? args[i + 1] : d; };
const W = +opt("w", 1080), H = +opt("h", 1920), WORKERS = +opt("workers", 2), STORY = opt("story", "../story.js");
// HALF SIZE LOCK: a full-size clip or film is refused until the half-size preview is approved.
//   node render.mjs approve out/<preview>.mp4 --quote "owner's words" [--story ../story.js]
const HALF = 960 * 540, STILLS = 5, APPROVAL = path.resolve("web", "half-approval.json");
const EXAMPLE_STORY = "341ab9808410e06e03ca2273baac7190e343685c9bae7741198337a58af8e41c"; // the throwaway self-test story
const storyFile = (s) => path.resolve("web", "engine", s);
// MOTION AND CAMERA GATE (gate.mjs): no clip of more than STILLS frames without a PASS for exactly this film.
const gatePass = (frame) => { try { const g = JSON.parse(fs.readFileSync(path.resolve("web", "gate.json"), "utf8"))[STORY]; return !!g && g.pass && (!frame || (g.frame || "tall") === frame) && g.fingerprint === fingerprint(STORY); } catch { return false; } };
const approvals = () => { try { return JSON.parse(fs.readFileSync(APPROVAL, "utf8")); } catch { return {}; } };
const refuse = (m) => { console.error("REFUSED: " + m); process.exit(2); };
if (args[0] === "approve") {
  const video = args[1], quote = opt("quote", "").trim();
  if (!video || !fs.existsSync(video)) refuse("no preview video at " + video);
  if (!quote) refuse("--quote needs the owner's own words");
  if (!gatePass()) refuse("the motion and camera gate has not passed for this film: node gate.mjs --story " + STORY);
  const review = opt("review", "");
  if (!review || !fs.existsSync(review) || !/^VERDICT:\s*PASS\b/m.test(fs.readFileSync(review, "utf8"))) refuse("--review needs the independent reviewer's report on this preview, with a line 'VERDICT: PASS' (references/sheet-reviewer-prompt.md, motion clip section)");
  if (fs.statSync(review).mtimeMs < fs.statSync(video).mtimeMs) refuse("the review is older than the preview");
  const [w, h, n] = execFileSync("ffprobe", ["-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=width,height,nb_read_packets", "-of", "csv=p=0", video]).toString().trim().split(",").map(Number);
  if (!gatePass(w > h ? "wide" : "tall")) refuse(`the gate passed for the other frame shape: node gate.mjs --story ${STORY} --w ${w * 2} --h ${h * 2}`);
  if (w * h > HALF) refuse(`the preview is ${w}x${h}, not half size`);
  const made = fs.statSync(video).mtimeMs, newer = sources(STORY).filter((f) => fs.statSync(f).mtimeMs > made);
  if (newer.length) refuse("changed after this preview was made: " + newer.slice(0, 3).map((f) => path.relative(".", f)).join(", ") + ". Render a new half-size preview.");
  const all = approvals(); all[STORY] = { fingerprint: fingerprint(STORY), frames: n, width: w, height: h, quote, date: new Date().toISOString() };
  fs.writeFileSync(APPROVAL, JSON.stringify(all, null, 1)); console.log(`APPROVED ${STORY}: ${n} frames previewed at ${w}x${h}`); process.exit(0);
}
let frames = [];
for (const part of spec.split(",")) { const [a, b] = part.split("-").map(Number); if (b === undefined) frames.push(a); else for (let f = a; f <= b; f++) frames.push(f); }
{
  const st = storyFile(STORY), film = path.basename(st) !== "castsheet.js" && !(fs.existsSync(st) && sha(fs.readFileSync(st)) === EXAMPLE_STORY);
  const uniq = [...new Set(frames)].sort((a, b) => a - b);
  let clip = 0; for (let i = 0, r = 0; i < uniq.length; i++) { r = i && uniq[i] === uniq[i - 1] + 1 ? r + 1 : 1; clip = Math.max(clip, r); }
  const shape = W > H ? "wide" : "tall";
  if (film && clip > STILLS && !gatePass(shape)) {
    const g = spawnSync(process.execPath, ["gate.mjs", "--story", STORY, "--w", String(W), "--h", String(H), ...["--no-twist", "--no-hold"].filter((a) => args.includes(a))], { stdio: "inherit" });
    if (g.status !== 0 || !gatePass(shape)) refuse("the motion and camera gate FAILED. Fix every FAIL line above, then render.");
  }
  if (W * H > HALF && film) {
    const onDisk = fs.existsSync(out) ? fs.readdirSync(out).map((n) => /^f_(\d{5})\.jpg$/.exec(n)).filter(Boolean).map((m) => +m[1]) : [];
    const want = [...new Set([...frames, ...onDisk])].sort((a, b) => a - b);
    let run = 0, longest = 0; for (let i = 0; i < want.length; i++) { run = i && want[i] === want[i - 1] + 1 ? run + 1 : 1; longest = Math.max(longest, run); }
    if (longest > STILLS) {
      const a = approvals()[STORY];
      if (!a) refuse(`${W}x${H} clip with no approved half-size preview for ${STORY}. Render at half size, get the owner's yes, then: node render.mjs approve <preview.mp4> --quote "..." --story ${STORY}`);
      if (a.fingerprint !== fingerprint(STORY)) refuse("the film changed since the approved preview. Render a new half-size preview.");
      if (frames.length > a.frames) refuse(`${frames.length} frames asked, only ${a.frames} were previewed`);
    }
  }
}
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
