"""Local still: python still.py FRAME W H SAMPLES OUT.png   (EYES_STAGE picks the build step)"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, build
f, w, h, spp, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
t0 = time.time(); build.setup(w, h, spp); t1 = time.time()
for i, o in enumerate(out.split(",")):
    if i: bpy.context.scene.render.resolution_x, bpy.context.scene.render.resolution_y = h, w
    build.frame(f); bpy.context.scene.render.filepath = os.path.abspath(o); bpy.ops.render.render(write_still=True)
print("TIMING setup %.0f s, render %.0f s for %d picture(s)" % (t1 - t0, time.time() - t1, i + 1))
