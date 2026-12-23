# Smoke test for render-blender.yml: a gold cube turning, lit, Cycles. Contract: scene.py A B OUTDIR W H SAMPLES
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'blender'))
import bpy, studio as st
A, B, OUT, W, H, SPP = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
st.reset()
st.world((0.03, 0.04, 0.08, 1), 1.0)
st.floor()
gold = st.material('gold', (1.0, 0.72, 0.3, 1), metallic=1.0, roughness=0.25)
c = st.box('cube', (0, 0, 1), (1.2, 1.2, 1.2), gold)
st.area_light((4, -4, 6), energy=1500, size=3)
st.area_light((-5, -2, 3), energy=400, size=4, color=(0.6, 0.7, 1.0))
st.camera((0, -7, 3), (0, 0, 1), 50)
st.engine('CYCLES', W, H, SPP, 30)
st.spin(c, frames=48, turns=0.5)
bpy.context.scene.cycles.device = 'CPU'
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
for f in range(A, B):
    sc.frame_set(f + 1)
    sc.render.filepath = os.path.join(OUT, 'f%04d.png' % f)
    bpy.ops.render.render(write_still=True)
    print('frame', f, 'done', flush=True)
