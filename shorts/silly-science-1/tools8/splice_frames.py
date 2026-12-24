"""fix round: replace single frames of a video with PNG stills (re-rendered at concurrency 1), re-encoding once.
python3 -I tools8/splice_frames.py IN.mp4 STILLDIR OUT.mp4   (STILLDIR holds v<frame>.png, 1080x1920)"""
import sys, os, subprocess, numpy as np
from PIL import Image
src, d, out = sys.argv[1:4]; W, H = 1080, 1920; n = W * H * 3
rep = {int(f[1:-4]): os.path.join(d, f) for f in os.listdir(d) if f.startswith("v") and f.endswith(".png")}
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
i = done = 0
while True:
    b = dec.stdout.read(n)
    if len(b) < n: break
    if i in rep: b = np.asarray(Image.open(rep[i]).convert("RGB"), np.uint8).tobytes(); done += 1
    enc.stdin.write(b); i += 1
enc.stdin.close(); enc.wait(); print(f"{i} frames, {done} replaced")
