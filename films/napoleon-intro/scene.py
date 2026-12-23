# Desk-lamp push-in on a lock of hair under a magnifier. 120 frames, 30 fps. Contract: scene.py A B OUTDIR W H SAMPLES
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.environ['MODELS'] = os.path.join(HERE, 'models'); sys.path.insert(0, HERE)
import bpy, time, scene_common as sc, look
def run(frames_by_index):
    A, B, OUT, W, H, SPP = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    p = sc.build(grey=False); look.apply(p); look.render_settings(W, H, SPP)
    os.makedirs(OUT, exist_ok=True); s = bpy.context.scene
    for i in range(A, B):
        t = time.time(); s.frame_set(frames_by_index(i)); s.render.filepath = os.path.join(OUT, 'f%04d.png' % i)
        bpy.ops.render.render(write_still=True); print('frame', i, 'scene frame', frames_by_index(i), 'took', round(time.time() - t), 's', flush=True)
if __name__ == '__main__':
    run(lambda i: i + 1)
