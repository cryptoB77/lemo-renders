// Render one slice of a film's frames to an MP4 piece (no B-frames, so pieces join cleanly with -c copy).
//   node tools/shard.mjs <LIB> <film dir> <fps> <first frame> <end frame (exclusive)> <out.mp4> [WxH]
// Uses the Lemo-Opuscar library's own page loader (MIT code, cloned at run time; never committed here).
import path from 'path'; import { spawn } from 'child_process'; import { pathToFileURL } from 'url';
const [LIB, DIR, FPSs, A, B, OUT, SIZE = '1920x1080'] = process.argv.slice(2);
const FPS = +FPSs, a = +A, b = +B, [W, H] = SIZE.split('x').map(Number);
if (!LIB || !DIR || !(FPS > 0) || !(b > a) || !OUT) { console.error('usage: shard.mjs LIB DIR FPS FIRST END OUT [WxH]'); process.exit(2); }
const { openDemo, closeServer, glLost } = await import(pathToFileURL(path.join(LIB, 'core/render/page.mjs')).href);
const { browser, page } = await openDemo(DIR, { w: W, h: H, q: '' });
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-bf', '0', '-pix_fmt', 'yuv420p', '-r', String(FPS), path.resolve(OUT)],
  { stdio: ['pipe', 'inherit', 'inherit'] });
const closed = new Promise(r => ff.on('close', r));
const t0 = Date.now();
for (let f = a; f < b; f++) {
  await page.evaluate(t => window.render(t), f / FPS);
  const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if ((f - a) % 24 === 0) console.log(`frame ${f} (${f - a + 1}/${b - a})  ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  if ((f - a) % 60 === 59 && await glLost(page)) { console.error('WebGL context lost: frames would come out blank'); process.exit(1); }
}
ff.stdin.end(); const code = await closed; await browser.close(); closeServer();
const secs = (Date.now() - t0) / 1000;
console.log(`done: ${b - a} frames in ${secs.toFixed(0)} s = ${(secs / (b - a)).toFixed(2)} s per frame`);
process.exit(code === 0 ? 0 : 1);
