# python3 insert.py <insert.mp4> <first_frame> [--frames N] [--fit cover|contain]
# Plug a Lemo-Opuscar (or any) style insert into the film: its picture replaces out/frames/f_<first>..f_<first+N-1>.jpg.
# The insert is converted to the film's own size (read from its first frame: 1080x1920 Short, 1920x1080 long) at 30 fps; N defaults to the insert's own length (never past the film's last frame).
# Originals are kept in out/frames_replaced/ so an insert can be undone (copy them back). Insert audio is ignored:
# add its sounds as cues in audio.py so one mix stays in charge. Run before finish.py.
import subprocess, sys, os, glob, shutil, tempfile
a = sys.argv[1:]; src, first = a[0], int(a[1])
opt = lambda k, d: a[a.index("--" + k) + 1] if "--" + k in a else d
fit = opt("fit", "cover")
total = len(glob.glob("out/frames/f_*.jpg"))
from PIL import Image
FW, FH = Image.open(sorted(glob.glob("out/frames/f_*.jpg"))[0]).size
vf = (f"scale={FW}:{FH}:force_original_aspect_ratio=increase,crop={FW}:{FH}" if fit == "cover"
      else f"scale={FW}:{FH}:force_original_aspect_ratio=decrease,pad={FW}:{FH}:(ow-iw)/2:(oh-ih)/2:color=black") + ",fps=30"
tmp = tempfile.mkdtemp()
subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", vf, "-q:v", "2", f"{tmp}/i_%05d.jpg"], check=True)
ins = sorted(glob.glob(f"{tmp}/i_*.jpg"))
n = min(int(opt("frames", len(ins))), len(ins), total - first)
os.makedirs("out/frames_replaced", exist_ok=True)
for k in range(n):
    dst = f"out/frames/f_{first + k:05d}.jpg"; bak = f"out/frames_replaced/f_{first + k:05d}.jpg"
    if os.path.exists(dst) and not os.path.exists(bak): shutil.copy(dst, bak)
    shutil.copy(ins[k], dst)
shutil.rmtree(tmp)
print(f"insert {os.path.basename(src)}: frames {first}-{first + n - 1} replaced ({n / 30:.2f} s, fit={fit}); originals in out/frames_replaced/")
if n < len(ins): print(f"note: insert trimmed from {len(ins)} to {n} frames")
