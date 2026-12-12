# Render one slice of a private stage film (scene + kit fetched at run time, never stored here) straight into an mp4.
# Portrait 1080x1920 variant: also takes the page name and writes the camera info of every frame next to the mp4.
# usage: python3 stage_slice916.py WORKDIR SCENE.js START_S SECONDS FPS SHARDS INDEX SAMPLES OUT.mp4 PAGE.html
# Frames of the whole range are split into SHARDS contiguous groups; this call renders group INDEX.
# The mp4 is written to OUT.mp4.tmp and renamed at the end (a stopped job never leaves a half file). -bf 0 so slices join cleanly.
import sys, os, base64, time, json, subprocess, http.server, threading, socketserver
from playwright.sync_api import sync_playwright
work, scene = sys.argv[1], sys.argv[2]
start, seconds, fps = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
shards, idx, samples, out, page = int(sys.argv[6]), int(sys.argv[7]), sys.argv[8], sys.argv[9], sys.argv[10]
total = round(seconds * fps)
a, b = idx * total // shards, (idx + 1) * total // shards
print(f'slice {idx}/{shards}: frames {a}..{b - 1} of {total} (t={start + a / fps:.3f}..{start + (b - 1) / fps:.3f} s)', flush=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *x, **k): super().__init__(*x, directory=work, **k)
    def log_message(self, *x): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
tmp = out + '.tmp.mp4'
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-bf', '0', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
logs = []; cams = []; t0 = time.time()
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': 540, 'height': 960})
    pg.on('pageerror', lambda e: logs.append(str(e)))
    pg.goto(f'http://127.0.0.1:{port}/{page}?style={scene}&samples={samples}')
    pg.wait_for_function('window.READY===true', timeout=900000)
    print('loaded in', round(time.time() - t0, 1), 's', flush=True)
    s = time.time()
    for k in range(a, b):
        d = pg.evaluate(f'(async()=>{{await window.seek({start + k / fps}); return document.getElementById("c").toDataURL("image/jpeg",0.95);}})()')
        ff.stdin.write(base64.b64decode(d.split(',')[1]))
        cams.append({'k': k, 't': round(start + k / fps, 4), 'cam': json.loads(pg.evaluate('JSON.stringify(window.CAMINFO||null)'))})
        n = k - a + 1
        if n in (1, 3) or n % 25 == 0: print(f'  {n}/{b - a} frames, {round((time.time() - s) / n, 1)} s/frame', flush=True)
    br.close()
ff.stdin.close(); rc = ff.wait()
if rc != 0: sys.exit('ffmpeg failed')
os.replace(tmp, out)
print('done', b - a, 'frames,', round(time.time() - s, 1), 's, page errors:', logs[:3], flush=True)
json.dump(cams, open(out + '.cam.json', 'w'))
json.dump({'index': idx, 'frames': b - a, 'seconds': round(time.time() - s, 1), 'errors': logs[:5]}, open(out + '.json', 'w'))
