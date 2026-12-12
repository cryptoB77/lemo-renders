# Offline test only: serves synthetic Terrarium elevation tiles (no network, no real data).
import http.server, io, math, re, sys
import numpy as np
from PIL import Image

def elev(lon, lat):
    # smooth fake canyon-ish terrain, 0..2500 m
    x, y = lon * 40.0, lat * 40.0
    v = (np.sin(x * 1.3) * np.cos(y * 1.1) + 0.6 * np.sin(x * 3.1 + y * 2.3) + 0.3 * np.cos(x * 7.7 - y * 6.1))
    return 1200 + 700 * v

def tile(z, x, y):
    n = 2 ** z
    px = (x + (np.arange(256) + 0.5) / 256) / n
    py = (y + (np.arange(256) + 0.5) / 256) / n
    lon = px * 360.0 - 180.0
    lat = np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * py))))
    LON, LAT = np.meshgrid(lon, lat)
    e = elev(LON, LAT) + 32768.0
    r = np.floor(e / 256.0); g = np.floor(e % 256.0); b = np.floor((e - np.floor(e)) * 256.0)
    return Image.fromarray(np.stack([r, g, b], -1).astype(np.uint8), 'RGB')

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        m = re.match(r'^/(\d+)/(\d+)/(\d+)\.png', self.path)
        if not m:
            self.send_response(404); self.end_headers(); return
        z, x, y = map(int, m.groups())
        buf = io.BytesIO(); tile(z, x, y).save(buf, 'PNG')
        self.send_response(200)
        self.send_header('Content-Type', 'image/png'); self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers(); self.wfile.write(buf.getvalue())
    def log_message(self, f, *a): print(f % a, flush=True)

http.server.ThreadingHTTPServer(('127.0.0.1', 8099), H).serve_forever()
