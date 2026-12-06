# Render one slice of one Shadow Box opener (page + styles fetched at run time from the private repo; nothing stored here).
# usage: python3 sb_slice.py WORKDIR STYLE_INDEX SECONDS FPS SHARDS INDEX SAMPLES OUT.mp4
import sys, os, base64, time, json, subprocess, http.server, threading, socketserver
from playwright.sync_api import sync_playwright
work, sty, seconds, fps, shards, idx, samples, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
total = round(seconds * fps); a, b = idx * total // shards, (idx + 1) * total // shards
print(f'style {sty} slice {idx}/{shards}: frames {a}..{b - 1} of {total}', flush=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *x, **k): super().__init__(*x, directory=work, **k)
    def log_message(self, *x): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
tmp = out + '.tmp.mp4'
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-bf', '0', '-pix_fmt', 'yuv420p', '-an', tmp], stdin=subprocess.PIPE)
logs = []; s = time.time()
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': 1920, 'height': 1080})
    pg.on('pageerror', lambda e: logs.append(str(e)))
    pg.goto(f'http://127.0.0.1:{port}/sb.html'); pg.wait_for_function('window.ready===true', timeout=120000)
    pg.evaluate(f'go({sty},{samples})')
    for k in range(a, b):
        d = pg.evaluate(f'shot({k / fps},{samples})')
        ff.stdin.write(base64.b64decode(d.split(',')[1]))
        n = k - a + 1
        if n in (1, 3) or n % 5 == 0: print(f'  {n}/{b - a}, {round((time.time() - s) / n, 1)} s/frame', flush=True)
    br.close()
ff.stdin.close(); rc = ff.wait()
if rc != 0: sys.exit('ffmpeg failed')
os.replace(tmp, out)
json.dump({'style': sty, 'index': idx, 'frames': b - a, 'errors': logs[:5]}, open(out + '.json', 'w')); print('done', b - a, 'frames', round(time.time() - s), 's, errors', logs[:3])
