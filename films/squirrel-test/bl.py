"""Small Blender helpers: meshes from numpy, node materials, scattering by instances, hair, baked movement."""
import bpy, math, numpy as np
from mathutils import Matrix, Vector, Quaternion

def link(o, coll=None): (coll or bpy.context.scene.collection).objects.link(o); return o
def mesh(name, V, F, mat=None, uv=None, attrs=None, smooth=True, coll=None):
    """V (n,3); F (m,k) with k = 3 or 4; uv per vertex (n,2); attrs: per-vertex floats or vectors."""
    V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); m, k = F.shape; me = bpy.data.meshes.new(name)
    me.vertices.add(len(V)); me.vertices.foreach_set("co", V.ravel()); me.loops.add(m * k); me.loops.foreach_set("vertex_index", F.ravel())
    me.polygons.add(m); me.polygons.foreach_set("loop_start", np.arange(m, dtype=np.int32) * k); me.polygons.foreach_set("loop_total", np.full(m, k, np.int32))
    if uv is not None: me.uv_layers.new(name="UVMap").data.foreach_set("uv", np.asarray(uv, np.float32)[F.ravel()].ravel())
    for a, v in (attrs or {}).items():
        v = np.asarray(v, np.float32); at = me.attributes.new(a, "FLOAT_VECTOR" if v.ndim == 2 else "FLOAT", "POINT"); at.data.foreach_set("vector" if v.ndim == 2 else "value", v.ravel())
    me.update(calc_edges=True)
    if smooth: me.polygons.foreach_set("use_smooth", np.ones(m, bool))
    if mat: me.materials.append(mat)
    return link(bpy.data.objects.new(name, me), coll)
def gridF(nu, nv, wrap=False):
    """Quads of an nu x nv vertex grid (index = i * nv + j); wrap joins the last j column to the first."""
    i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv if wrap else nv - 1), indexing="ij"); j2 = (j + 1) % nv
    return np.stack([i * nv + j, (i + 1) * nv + j, (i + 1) * nv + j2, i * nv + j2], -1).reshape(-1, 4)
def tube(P, R, n=12, ref=(0, 0, 1.)):
    """Tube round the centre line P (m,3) with radii R (m,) -> V, F, UV (u metres round, v metres along), ring frames."""
    P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); ref = np.asarray(ref, float)
    A = np.cross(T, ref); A /= np.linalg.norm(A, axis=1, keepdims=True) + 1e-9; B = np.cross(T, A); th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    D = A[:, None] * np.cos(th)[None, :, None] + B[:, None] * np.sin(th)[None, :, None]; V = P[:, None] + D * np.asarray(R, float)[:, None, None]
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); uv = np.stack([np.broadcast_to(th * np.mean(R), (len(P), n)), np.broadcast_to(L[:, None], (len(P), n))], -1)
    return V.reshape(-1, 3), gridF(len(P), n, True), uv.reshape(-1, 2), D.reshape(-1, 3)
def merge(parts):
    """[(V, F, UV)] -> one V, F, UV."""
    V, F, U, o = [], [], [], 0
    for v, f, u in parts: V.append(v); F.append(f + o); U.append(u); o += len(v)
    return np.concatenate(V), np.concatenate(F), np.concatenate(U)

class Mat:
    """Node material written as nested calls: m.n(type, {input: value or socket}, prop=...) returns the first output."""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
    def node(s, kind, ins=None, **props):
        n = s.t.nodes.new(kind)
        for k, v in props.items(): setattr(n, k, v)
        for k, v in (ins or {}).items():
            i = n.inputs[k]
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
            else: i.default_value = v
        return n
    def n(s, kind, ins=None, out=0, **props): return s.node(kind, ins, **props).outputs[out]
    def math(s, op, a, b=.5, c=0.): return s.n("ShaderNodeMath", {0: a, 1: b, 2: c}, operation=op)
    def mix(s, f, a, b, mode="MIX"): return s.n("ShaderNodeMix", {0: f, 6: a, 7: b}, 2, data_type="RGBA", blend_type=mode)
    def ramp(s, f, stops, interp="LINEAR"):
        n = s.node("ShaderNodeValToRGB", {0: f}); e = n.color_ramp.elements; n.color_ramp.interpolation = interp
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = (*c, 1) if len(c) == 3 else c
        return n.outputs[0]
    def step(s, x, a, b): return s.n("ShaderNodeMapRange", {"Value": x, "From Min": a, "From Max": b}, interpolation_type="SMOOTHSTEP")
    def noise(s, vec, scale, detail=6, rough=.55, out=0, **kw): return s.n("ShaderNodeTexNoise", {"Vector": vec, "Scale": scale, "Detail": detail, "Roughness": rough, **kw}, out)
    def voro(s, vec, scale, feature="F1", out=0, **kw): return s.n("ShaderNodeTexVoronoi", {"Vector": vec, "Scale": scale, **kw}, out, feature=feature)
    def mapping(s, vec, scale=(1, 1, 1), loc=(0, 0, 0)): return s.n("ShaderNodeMapping", {"Vector": vec, "Scale": scale, "Location": loc})
    def bump(s, h, dist, strength=1., normal=None): return s.n("ShaderNodeBump", {"Height": h, "Distance": dist, "Strength": strength, **({"Normal": normal} if normal else {})})
    def attr(s, name, out="Fac"): return s.n("ShaderNodeAttribute", None, out, attribute_name=name)
    def coord(s, out="Object"): return s.n("ShaderNodeTexCoord", None, out)
    def out(s, surf, vol=None):
        o = s.node("ShaderNodeOutputMaterial", {"Surface": surf})
        if vol: s.t.links.new(vol, o.inputs["Volume"])
        return s.m

def scatter(name, protos, pos, eul, scl, idx, coll=None, sway=None):
    """Instances of the prototype objects on points (geometry nodes): cheap in memory, each with its own random value for the shaders.
    sway = (degrees, times a second): each one rocks in the breeze about its own foot, out of step with the others."""
    pc = bpy.data.collections.new(name + "_protos")
    for i, o in enumerate(protos):
        for c in list(o.users_collection): c.objects.unlink(o)
        o.name = "%s_%03d" % (name, i); pc.objects.link(o)
    n = len(pos); me = bpy.data.meshes.new(name); me.vertices.add(n); me.vertices.foreach_set("co", np.asarray(pos, np.float32).ravel())
    me.attributes.new("rot", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", np.asarray(eul, np.float32).ravel())
    me.attributes.new("scl", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", (np.asarray(scl, np.float32).reshape(n, -1) * np.ones((1, 3), np.float32)).ravel())
    me.attributes.new("idx", "INT", "POINT").data.foreach_set("value", np.asarray(idx, np.int32))
    o = link(bpy.data.objects.new(name, me), coll); g = bpy.data.node_groups.new(name, "GeometryNodeTree")
    g.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); g.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = g.nodes.new; gi, go, ip, ci = N("NodeGroupInput"), N("NodeGroupOutput"), N("GeometryNodeInstanceOnPoints"), N("GeometryNodeCollectionInfo")
    ci.inputs["Collection"].default_value = pc; ci.inputs["Separate Children"].default_value = True; ci.inputs["Reset Children"].default_value = True; ip.inputs["Pick Instance"].default_value = True
    def named(a, t): q = N("GeometryNodeInputNamedAttribute"); q.data_type = t; q.inputs["Name"].default_value = a; return q.outputs[0]
    L = g.links.new; L(gi.outputs[0], ip.inputs["Points"]); L(ci.outputs[0], ip.inputs["Instance"]); L(named("idx", "INT"), ip.inputs["Instance Index"])
    e2r = N("FunctionNodeEulerToRotation"); L(named("rot", "FLOAT_VECTOR"), e2r.inputs[0]); turn = e2r.outputs[0]
    if sway:
        sec = N("GeometryNodeInputSceneTime").outputs[0]; ix = N("GeometryNodeInputIndex").outputs[0]
        def M(op, a, b=None):
            q = N("ShaderNodeMath"); q.operation = op
            for k, v in enumerate((a, b)):
                if v is None: continue
                if isinstance(v, (int, float)): q.inputs[k].default_value = v
                else: L(v, q.inputs[k])
            return q.outputs[0]
        def rock(j): return M("MULTIPLY", M("ADD", M("SINE", M("ADD", M("MULTIPLY", sec, 6.2832 * sway[1] * (1 + .17 * j)), M("MULTIPLY", ix, 2.39996 + j))), M("MULTIPLY", M("SINE", M("ADD", M("MULTIPLY", sec, 6.2832 * sway[1] * 2.3), M("MULTIPLY", ix, 1.7 + j))), .45)), math.radians(sway[0]) / 1.45)
        cx = N("ShaderNodeCombineXYZ"); L(rock(0), cx.inputs[0]); L(rock(1), cx.inputs[1]); e2 = N("FunctionNodeEulerToRotation"); L(cx.outputs[0], e2.inputs[0]); rr = N("FunctionNodeRotateRotation"); rr.rotation_space = "LOCAL"; L(turn, rr.inputs[0]); L(e2.outputs[0], rr.inputs[1]); turn = rr.outputs[0]
    L(turn, ip.inputs["Rotation"]); L(named("scl", "FLOAT_VECTOR"), ip.inputs["Scale"]); L(ip.outputs[0], go.inputs[0])
    o.modifiers.new("scatter", "NODES").node_group = g; return o
def euler_zup(yaw, tilt_x=0., tilt_y=0.): return np.stack(np.broadcast_arrays(tilt_x, tilt_y, yaw), -1)
def euler_from(N, yaw):
    """XYZ euler angles (n,3) that turn local z to the normals N and spin by yaw about it."""
    N = np.asarray(N, float); out = np.zeros((len(N), 3))
    for i in range(len(N)):
        q = Vector((0, 0, 1)).rotation_difference(Vector(N[i])) @ Quaternion((0, 0, 1), float(yaw[i])); out[i] = q.to_euler("XYZ")
    return out

def drive(o, frames, loc=None, mats3=None, scale=None):
    """Bake movement as linear f-curves (frames may be fractions): location (n,3), turn as 3x3 frames (n,3,3), scale (n,3)."""
    from bpy_extras import anim_utils
    o.rotation_mode = "QUATERNION"; ad = o.animation_data_create(); act = bpy.data.actions.new(o.name); slot = act.slots.new(id_type="OBJECT", name=o.name); ad.action = act; ad.action_slot = slot
    cb = anim_utils.action_ensure_channelbag_for_slot(act, slot); ch = []
    if loc is not None: ch.append(("location", np.asarray(loc, float)))
    if mats3 is not None:
        q = np.array([Matrix(m.tolist()).to_quaternion()[:] for m in np.asarray(mats3, float)]); s = np.sign((q[1:] * q[:-1]).sum(1)); s[s == 0] = 1; q[1:] *= np.cumprod(s)[:, None]; ch.append(("rotation_quaternion", q))
    if scale is not None: ch.append(("scale", np.asarray(scale, float)))
    for path, v in ch:
        for k in range(v.shape[1]):
            fc = cb.fcurves.new(path, index=k); fc.keyframe_points.add(len(frames)); fc.keyframe_points.foreach_set("co", np.stack([frames, v[:, k]], 1).ravel())
            fc.keyframe_points.foreach_set("interpolation", np.full(len(frames), 1, np.int32)); fc.update()
def hair(name, P, radius, mat, attrs=None):
    """Hair curves from points P (n hairs, k points, 3); radius (n, k); attrs are per hair."""
    n, k = P.shape[:2]; cu = bpy.data.hair_curves.new(name); cu.add_curves([k] * n); cu.attributes["position"].data.foreach_set("vector", np.asarray(P, np.float32).ravel())
    (cu.attributes.get("radius") or cu.attributes.new("radius", "FLOAT", "POINT")).data.foreach_set("value", np.asarray(radius, np.float32).ravel())
    for a, v in (attrs or {}).items(): cu.attributes.new(a, "FLOAT", "CURVE").data.foreach_set("value", np.asarray(v, np.float32))
    cu.materials.append(mat); return link(bpy.data.objects.new(name, cu))
