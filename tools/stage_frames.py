# Render frames of a private stage film (fetched at run time, never stored here) and time each one.
# usage: python3 stage_frames.py WORKDIR SCENE.js TIMES(comma list) SAMPLES OUTDIR
import sys, os, base64, time, json, http.server, threading, socketserver
from playwright.sync_api import sync_playwright
work, scene, times, samples, out = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')], sys.argv[4], sys.argv[5]
os.makedirs(out, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=work, **k)
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
rep = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 960, 'height': 540})
    logs = []; pg.on('pageerror', lambda e: logs.append(str(e)))
    t0 = time.time(); pg.goto(f'http://127.0.0.1:{port}/page.html?style={scene}&samples={samples}')
    pg.wait_for_function('window.READY===true', timeout=600000); load = time.time() - t0
    for t in times:
        t1 = time.time()
        d = pg.evaluate(f'(async()=>{{await window.seek({t}); return document.getElementById("c").toDataURL("image/png");}})()')
        open(f'{out}/f_{t:07.2f}.png', 'wb').write(base64.b64decode(d.split(',')[1]))
        rep.append({'t': t, 's': round(time.time() - t1, 1)}); print('frame', t, rep[-1]['s'], 's', flush=True)
    b.close()
json.dump({'samples': int(samples), 'load_s': round(load, 1), 'frames': rep, 'errors': logs[:5]}, open(f'{out}/timing.json', 'w'), indent=1)
print('mean s/frame', round(sum(r['s'] for r in rep) / len(rep), 1))
