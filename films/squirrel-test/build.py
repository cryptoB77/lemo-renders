"""Squirrel test film (Prompt 2): 8 seconds, 240 frames. Contract: setup(W, H, SAMPLES) once, then frame(f) for f = 0..239.
EYES_STAGE = 1..5 shows the build after each step of the prompt (ground and big shapes, plants, paws, light and mist, camera movement)."""
import bpy, os, sys, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
STAGE = int(os.environ.get("EYES_STAGE", "8"))        # 1-5: Prompt 2 steps; 6: Prompt 3 fixes; 7: Prompt 4 imperfection; 8: Prompt 5 animal camera
from mathutils import Vector
import track
from bl import link

import camera

def setup(w, h, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; r = s.render; c = s.cycles
    r.engine = "CYCLES"; c.device = "CPU"; c.samples = samples; s["base_samples"] = samples; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"
    c.max_bounces = 8; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 12; c.volume_bounces = 1; c.sample_clamp_indirect = 8; c.caustics_reflective = c.caustics_refractive = False
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.fps = track.FPS; r.use_persistent_data = True; r.image_settings.file_format = "PNG"
    s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"; s.frame_start, s.frame_end = 0, track.NF - 1
    import shapes, light; shapes.build()
    if STAGE >= 2: import plants; plants.build()
    if STAGE >= 3: import paws; paws.build()
    light.morning() if STAGE >= 4 else light.plain(STAGE >= 2)
    cd = bpy.data.cameras.new("eye"); cam = link(bpy.data.objects.new("eye", cd)); s.camera = cam; cd.type = "PANO"; cd.panorama_type = "FISHEYE_EQUISOLID"; cd.fisheye_lens = 17.; cd.fisheye_fov = math.radians(180)
    cd.sensor_width = 36; cd.sensor_fit = "AUTO"; cd.clip_start = .004; cd.clip_end = 600; cd.dof.use_dof = STAGE >= 8; cd.dof.aperture_fstop = 36        # Cycles sizes a fisheye's opening from the 50 mm default lens: f/36 is a 1.4 mm pupil
    if STAGE >= 5: camera.WIDE, camera.WIDE2 = (10., 8.) if w > h else (5. * (STAGE >= 8), 0.); camera.bake(cam, STAGE >= 8)
    if STAGE >= 8: import air, post; air.build(); post.build()
    if STAGE >= 8: r.use_motion_blur = True; r.motion_blur_shutter = .42; r.motion_blur_position = "CENTER"

def frame(f):
    s = bpy.context.scene; s.frame_set(f); t = f / track.FPS; cam = s.camera
    s.cycles.seed = f
    if STAGE >= 3: import paws; paws.pose(f)
    if STAGE >= 4: import light; light.bib_at(t)
    if STAGE >= 8: s.render.motion_blur_shutter = camera.shutter(t); s.cycles.samples = round(s["base_samples"] * camera.care(t))
    if STAGE >= 5: cam.data.dof.focus_distance = float(camera.focus(t)); return
    e = track.eye(t)[0]; g = track.gaze(t)[0]; cam.location = e; cam.rotation_euler = (Vector(g) - Vector(e)).to_track_quat("-Z", "Y").to_euler(); cam.data.dof.focus_distance = float(track.focus(t)[0])
    s.cycles.seed = f
