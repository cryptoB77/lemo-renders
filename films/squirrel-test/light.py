"""Light. plain(): flat working daylight for the build stills. morning(): step 4, the low sun, sky and mist."""
import bpy, math
from bl import link
SUN_AZ, SUN_EL = math.radians(34), math.radians(22)
def _world(strength, sun_el, tint=(1, 1, 1)):
    w = bpy.data.worlds.new("sky"); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear()
    sky = t.nodes.new("ShaderNodeTexSky"); sky.sky_type = "MULTIPLE_SCATTERING"; sky.sun_elevation = sun_el; sky.sun_rotation = math.pi / 2 - SUN_AZ; sky.sun_disc = False
    bg = t.nodes.new("ShaderNodeBackground"); bg.inputs[1].default_value = strength; o = t.nodes.new("ShaderNodeOutputWorld"); t.links.new(sky.outputs[0], bg.inputs[0]); t.links.new(bg.outputs[0], o.inputs[0]); return w
def _sun(energy, col, angle, el=SUN_EL):
    d = bpy.data.lights.new("sun", "SUN"); d.energy = energy; d.color = col; d.angle = math.radians(angle); o = link(bpy.data.objects.new("sun", d))
    o.rotation_euler = (math.pi / 2 - el, 0, SUN_AZ + math.pi / 2); return o
def plain(under_leaves=False):
    _world(.2 if under_leaves else .14, math.radians(40)); _sun(5.5 if under_leaves else 3.2, (1, .95, .88), 3., math.radians(52 if under_leaves else 38)); bpy.context.scene.view_settings.exposure = 1.7 if under_leaves else 0.

def mist(sigma=.009, low=.017, box=(-95, 105, -100, 100, -6, 34)):
    """Morning mist: thin everywhere, thicker in the first metre above the ground, uneven. It is what shows the sun's shafts."""
    from bl import Mat, mesh
    from world import ground
    import numpy as np
    x0, x1, y0, y1, z0, z1 = box; V = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float); F = np.array([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    m = Mat("mist"); ob = m.coord(); z = m.n("ShaderNodeSeparateXYZ", {0: ob}).node.outputs[2]; g0 = float(ground(4., .1)); lowk = m.math("POWER", 2.718, m.math("MULTIPLY", m.math("MAXIMUM", m.math("SUBTRACT", z, g0), 0.), -1 / 1.1))
    puff = m.noise(m.mapping(ob, (1, 1, 2.2)), .16, 3, .55); d = m.math("MULTIPLY", m.math("ADD", sigma, m.math("MULTIPLY", lowk, low)), m.math("ADD", .45, m.math("MULTIPLY", puff, 1.1)))
    v = m.node("ShaderNodeVolumePrincipled", {"Color": (.93, .95, 1., 1), "Density": d, "Anisotropy": .62}); t = m.t; out = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(v.outputs[0], out.inputs["Volume"]); mat = m.m
    o = mesh("mist", V, F, mat, None, None, smooth=False); o.visible_shadow = False; return o
def morning():
    """Step 4: a low, warm sun from the front left, a soft blue sky for the shade, and mist that turns the sun into shafts."""
    _world(.22, SUN_EL); _sun(21., (1., .74, .46), 1.6); mist(); bpy.context.scene.view_settings.exposure = 1.45
