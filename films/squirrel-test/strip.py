"""Several frames in one go, for a frame strip: python strip.py 20,60,100 W H SAMPLES OUTDIR  (writes OUTDIR/f020.png ...)."""
import sys, os, time, bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
frames = [int(a) for a in sys.argv[1].split(",")]; W, H, SPP = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); out = sys.argv[5]; t0 = time.time(); build.setup(W, H, SPP)
for f in frames:
    t1 = time.time(); build.frame(f); bpy.context.scene.render.filepath = os.path.join(out, "f%03d.png" % f); bpy.ops.render.render(write_still=True); print("FRAME %d took %.0f s" % (f, time.time() - t1), flush=True)
print("TIMING all %.0f s" % (time.time() - t0))
