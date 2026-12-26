"""The camera's own look, done by Blender's compositor on every frame: some of the real light noise back over the denoised picture (no painted look), a soft glow round the brightest sky, a trace of colour fringe at the edges.
Same aims as render.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md); built with our own nodes. Nothing gets darker."""
import bpy
def build(grain=.16, glow=.10, fringe=.006):
    s = bpy.context.scene; s.view_layers[0].cycles.denoising_store_passes = True; t = bpy.data.node_groups.new("post", "CompositorNodeTree"); t.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor"); N, L = t.nodes.new, t.links.new
    def mix(f, a, b, kind="MIX"):
        n = N("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = kind; n.clamp_result = False; n.inputs[0].default_value = f; L(a, n.inputs[6]); 
        if isinstance(b, tuple): n.inputs[7].default_value = b
        else: L(b, n.inputs[7])
        return n.outputs[2]
    r = N("CompositorNodeRLayers"); clean, noisy = r.outputs["Image"], r.outputs["Noisy Image"]
    roof = mix(1., mix(1., clean, (1.9, 1.9, 1.9, 1), "MULTIPLY"), (.03, .03, .03, 1), "ADD"); noisy = mix(1., noisy, roof, "DARKEN")                     # no single white sparks
    x = mix(grain, clean, noisy); g = N("CompositorNodeGlare"); g.inputs["Type"].default_value = "Bloom"; g.inputs["Quality"].default_value = "High"; g.inputs["Threshold"].default_value = 1.6; g.inputs["Smoothness"].default_value = .4; g.inputs["Strength"].default_value = glow; g.inputs["Size"].default_value = .55; L(x, g.inputs["Image"])
    d = N("CompositorNodeLensdist"); d.inputs["Dispersion"].default_value = fringe; d.inputs["Fit"].default_value = True; L(g.outputs["Image"], d.inputs["Image"]); o = N("NodeGroupOutput"); L(d.outputs[0], o.inputs[0]); s.compositing_node_group = t; s.render.use_compositing = True; s.render.compositor_device = "CPU"      # no graphics card on the free runners
