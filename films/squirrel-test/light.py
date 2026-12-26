"""Light. plain(): flat working daylight for the build stills. morning(): step 4, the low sun, sky and mist."""
import bpy, math
from bl import link
SUN_AZ, SUN_EL = math.radians(34), math.radians(13)
def _world(strength, sun_el, tint=(1, 1, 1)):
    w = bpy.data.worlds.new("sky"); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear()
    sky = t.nodes.new("ShaderNodeTexSky"); sky.sky_type = "MULTIPLE_SCATTERING"; sky.sun_elevation = sun_el; sky.sun_rotation = math.pi / 2 - SUN_AZ; sky.sun_disc = False
    bg = t.nodes.new("ShaderNodeBackground"); bg.inputs[1].default_value = strength; o = t.nodes.new("ShaderNodeOutputWorld"); t.links.new(sky.outputs[0], bg.inputs[0]); t.links.new(bg.outputs[0], o.inputs[0]); return w
def _sun(energy, col, angle, el=SUN_EL):
    d = bpy.data.lights.new("sun", "SUN"); d.energy = energy; d.color = col; d.angle = math.radians(angle); o = link(bpy.data.objects.new("sun", d))
    o.rotation_euler = (math.pi / 2 - el, 0, SUN_AZ + math.pi / 2); return o
def plain():
    _world(.14, math.radians(40)); _sun(3.2, (1, .95, .88), 3., math.radians(38))
