"""fix round F7: mean HSV saturation (0-255) of a video's frames every 3 s, and the share of clipped sky pixels (any channel 255, top 30 %).
python3 -I tools8/sat_measure.py VIDEO [ffmpeg -vf filter]"""
import sys, subprocess, numpy as np
from PIL import Image
src = sys.argv[1]; vf = (sys.argv[2] + ",") if len(sys.argv) > 2 else ""
W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"{vf}fps=1/3,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
n = W * H * 3; S = []; clip = []
for i in range(len(raw) // n):
    a = np.frombuffer(raw[i*n:(i+1)*n], np.uint8).reshape(H, W, 3)
    hsv = np.asarray(Image.fromarray(a).convert("HSV")); S.append(hsv[..., 1].mean())
    top = a[: int(H * 0.3)]; clip.append((top.max(axis=2) >= 254).mean() * 100)
print(f"frames {len(S)}  mean saturation {np.mean(S):.1f} (min {min(S):.0f}, max {max(S):.0f})  clipped sky pixels {np.mean(clip):.2f} % (max {max(clip):.2f} %)")
