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
def dust(n=16000, seed=90):
    """Dust in the light: tiny pale motes in the air round the run, each its own size, bright only where the sun reaches them."""
    import numpy as np, track
    from bl import Mat, mesh, scatter
    from world import p3
    g = np.random.default_rng(seed); a = np.linspace(0, 2 * np.pi, 7)[:-1]; V = np.array([(0, 0, 1.)] + [(np.cos(t), np.sin(t), 0) for t in a] + [(0, 0, -1.)]); F = np.array([(0, i + 1, (i + 1) % 6 + 1, (i + 1) % 6 + 1) for i in range(6)] + [(7, (i + 1) % 6 + 1, i + 1, i + 1) for i in range(6)])
    m = Mat("dust"); d = m.n("ShaderNodeBsdfDiffuse", {"Color": (1., .93, .80, 1)}); mat = m.out(m.n("ShaderNodeMixShader", {0: .5, 1: d, 2: m.n("ShaderNodeBsdfTranslucent", {"Color": (1., .9, .75, 1)})})); proto = mesh("mote", V, F, mat)
    P = p3(g.uniform(-.4, 7., n), g.uniform(-2.2, 2.2, n), g.uniform(.02, 2.6, n)); E = track.eye(np.linspace(0, 8, 400)); P = P[np.sqrt(((P[:, None] - E[None]) ** 2).sum(2)).min(1) > .22]; k = len(P)
    o = scatter("dust", [proto], P, g.uniform(0, 6.28, (k, 3)), g.uniform(.0003, .0008, k) * np.where(g.random(k) < .08, 1.6, 1.), np.zeros(k, int)); o.visible_shadow = False; return o
def bib():
    """The squirrel's own pale chest, lit by the low sun, throws a soft warm light on whatever its hands hold. After extras.belly of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md)."""
    d = bpy.data.lights.new("bib", "AREA"); d.shape = "ELLIPSE"; d.size, d.size_y = .070, .090; d.color = (1., .86, .68); d.energy = 0; o = link(bpy.data.objects.new("bib", d)); o.visible_camera = False; o.cycles.use_motion_blur = False
    get = bpy.data.objects.get; held = [q for q in map(get, ("acorn", "claws_L", "claws_R", "skin_L", "skin_R", "fur_hand_L", "fur_hand_R", "fur_fore_L", "fur_fore_R")) if q]          # it lights hands, forearms and nut, not the chest it stands for
    for key, obs in (("receiver_collection", held), ("blocker_collection", held[:1])):
        c = bpy.data.collections.new("bib_" + key[:4]); setattr(o.light_linking, key, c); [c.objects.link(q) for q in obs]
def chest_light():
    """The same pale chest seen from the branch: in the run it hangs just above the moss and throws a little sunlight down into the squirrel's own shadow, so that the shade there stays green instead of going black. It adds light to the branch only and takes none away."""
    moss = [q for q in map(bpy.data.objects.get, ("moss_limb", "limb", "limb_fallen", "moss")) if q]
    if not moss: return
    d = bpy.data.lights.new("chest", "AREA"); d.shape = "ELLIPSE"; d.size, d.size_y = .050, .070; d.color = (1., .88, .70); d.energy = 0; o = link(bpy.data.objects.new("chest", d)); o.visible_camera = o.visible_glossy = False; o.cycles.use_motion_blur = False
    c = bpy.data.collections.new("chest_lit"); o.light_linking.receiver_collection = c; [c.objects.link(q) for q in moss]
CHEST = .020
def den_light():
    """Daylight that falls through the mouth of the hollow onto its walls and floor: the few light bounces we can afford would leave the room too black."""
    den = [q for q in bpy.data.objects if q.name in ("den", "den_cup", "den_crumbs", "den_shreds", "den_leaves")]
    if not den: return
    d = bpy.data.lights.new("den_light", "AREA"); d.shape = "ELLIPSE"; d.size, d.size_y = .115, .135; d.color = (1., .90, .76); d.energy = 0; o = link(bpy.data.objects.new("den_light", d)); o.visible_camera = False; o.location = (.425, 0, 1.528); o.rotation_euler = (0, math.radians(90), 0)
    c = bpy.data.collections.new("den_lit"); o.light_linking.receiver_collection = c; [c.objects.link(q) for q in den]
def bib_at(t):
    """Its strength (sun x slope x white fur) and place at time t: weak while the chest is over the branch, full when it sits up."""
    import numpy as np, track; from world import ss; from mathutils import Matrix, Vector
    den = bpy.data.objects.get("den_light"); o = bpy.data.objects.get("bib")
    if den: den.data.energy = .235 * float(1 - ss(1.5, 1.9, t))
    if not o: return
    e, q = track.eye(np.array([t]))[0], track.eye(np.array([t - .03, t + .03])); f = q[1] - q[0]; f[2] = 0; w = min(1., float(np.linalg.norm(f)) / .02); f = f / (np.linalg.norm(f) + 1e-9) * w + np.array([1., 0, 0]) * (1 - w); f /= np.linalg.norm(f); a = float(track.turn(t)); f = np.array([f[0] * np.cos(a) - f[1] * np.sin(a), f[0] * np.sin(a) + f[1] * np.cos(a), 0])
    c = bpy.data.objects.get("chest")
    if c: c.data.energy = CHEST * float(ss(1.8, 2.4, t) * (1 - .5 * ss(track.T_TIP - .2, track.T_TIP + .1, t)) * (1 - ss(4.96, 5.12, t))); c.matrix_world = Matrix.Translation(Vector(e - f * .006 - np.array([0, 0, .012]))) @ Vector((-.30 * f[0], -.30 * f[1], 1.)).to_track_quat("Z", "Y").to_matrix().to_4x4()
    o.data.energy = .040 * float(.15 + .40 * ss(1.4, 2.3, t) + .45 * ss(track.T_LAND, track.T_LAND + .5, t) + 1.5 * ss(6.9, 7.35, t)); low = float(ss(track.T_LAND - .05, track.T_LAND + .1, t) * (1 - ss(7.05, 7.4, t)))        # bent over the leaves, it is the throat that shines on the backs of the hands
    o.matrix_world = Matrix.Translation(Vector(e - f * .014 - np.array([0, 0, .060 - .030 * low]))) @ Vector((-f[0], -f[1], -.22 + .90 * low)).to_track_quat("Z", "Y").to_matrix().to_4x4()
def morning():
    """Step 4: a low, warm sun from the front left, a soft blue sky for the shade, and mist that turns the sun into shafts."""
    _world(.25, SUN_EL); _sun(17., (1., .72, .43), 1.3); mist(); dust(); bib(); chest_light(); den_light(); bpy.context.scene.view_settings.exposure = 1.36
