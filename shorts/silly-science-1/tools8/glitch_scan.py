"""fix round: find single broken frames (a tab drawing a wrong frame): a frame far from BOTH neighbours while the neighbours are close to each other.
python3 -I tools8/glitch_scan.py VIDEO  -> prints frame numbers (0-based)"""
import sys, subprocess, numpy as np
W, H = 90, 160
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
d = lambda a, b: np.abs(F[a] - F[b]).mean()
bad = [i for i in range(1, len(F) - 1) if min(d(i, i - 1), d(i, i + 1)) > 3 * max(2.0, d(i - 1, i + 1))]
print(len(F), "frames; glitch candidates:", bad)
