# Copy to films/<film>/scene.py, next to build.py. Contract of render-blender.yml: scene.py A B OUTDIR W H SAMPLES
# build.py must define setup(W, H, SAMPLES) and frame(f). Frames are drawn in batches of 50, one Blender process
# per batch; good frames already there are skipped; black or broken frames are drawn again (twice), then it fails.
import os, subprocess, sys
BATCH = 50
HERE = os.path.dirname(os.path.abspath(__file__))

def path(out, f):
    return os.path.join(out, "f%04d.png" % f)

def good(p):
    if not os.path.isfile(p) or os.path.getsize(p) == 0:
        return False
    import bpy, numpy as np
    try:
        im = bpy.data.images.load(p)
        a = np.empty(len(im.pixels), dtype=np.float32)
        im.pixels.foreach_get(a)
        bpy.data.images.remove(im)
    except RuntimeError:
        return False
    rgb = a.reshape(-1, 4)[:, :3]
    return rgb.size > 0 and float(rgb.max()) > 0.06 and float(rgb.mean()) > 0.01

def worker(args):
    sys.path.insert(0, HERE)
    import bpy, build
    out, w, h, spp = args[0], int(args[1]), int(args[2]), int(args[3])
    build.setup(w, h, spp)
    for f in map(int, args[4:]):
        tmp = os.path.join(out, "tmp_%04d.png" % f)
        build.frame(f)
        bpy.context.scene.render.filepath = tmp
        bpy.ops.render.render(write_still=True)
        os.replace(tmp, path(out, f))
        print("frame", f, "done", flush=True)

def main():
    a, b, out, w, h, spp = sys.argv[1:7]
    a, b = int(a), int(b)
    os.makedirs(out, exist_ok=True)
    for start in range(a, b, BATCH):
        frames = range(start, min(start + BATCH, b))
        for attempt in range(3):
            todo = [f for f in frames if not good(path(out, f))]
            if not todo:
                break
            for f in todo:
                if os.path.exists(path(out, f)):
                    os.remove(path(out, f))
            subprocess.run([sys.executable, os.path.abspath(__file__), "--worker", out, w, h, spp]
                           + [str(f) for f in todo], check=True)
        bad = [f for f in frames if not good(path(out, f))]
        if bad:
            sys.exit("black or broken after 3 tries: %s" % bad)
        print("batch ok", frames.start, frames.stop - 1, flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "--worker":
        worker(sys.argv[2:])
    else:
        main()
