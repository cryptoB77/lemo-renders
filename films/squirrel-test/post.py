"""The camera's own look, done by Blender's compositor on every frame: some of the real light noise back over the denoised picture (no painted look), a soft glow round the brightest sky, a gentle ceiling that keeps the sun's glow from turning into flat white, a trace of colour fringe at the edges.
Same aims as render.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md); built with our own nodes. The picture as a whole keeps its brightness; only the white of the sky becomes a warm cream."""
import bpy
def build(grain=.16, glow=.10, fringe=.006, roll=(.6, 1.0), gold=(1.30, .93, .48, 1)):
    s = bpy.context.scene; s.view_layers[0].cycles.denoising_store_passes = True; t = bpy.data.node_groups.new("post", "CompositorNodeTree"); t.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor"); N, L = t.nodes.new, t.links.new
    def mix(f, a, b, kind="MIX"):
        n = N("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = kind; n.clamp_result = False; n.inputs[0].default_value = f; L(a, n.inputs[6]); 
        if isinstance(b, tuple): n.inputs[7].default_value = b
        else: L(b, n.inputs[7])
        return n.outputs[2]
    r = N("CompositorNodeRLayers"); clean, noisy = r.outputs["Image"], r.outputs["Noisy Image"]
    roof = mix(1., mix(1., clean, (1.9, 1.9, 1.9, 1), "MULTIPLY"), (.03, .03, .03, 1), "ADD"); noisy = mix(1., noisy, roof, "DARKEN")                     # no single white sparks
    x = mix(grain, clean, noisy); g = N("CompositorNodeGlare"); g.inputs["Type"].default_value = "Bloom"; g.inputs["Quality"].default_value = "High"; g.inputs["Threshold"].default_value = 1.6; g.inputs["Smoothness"].default_value = .4; g.inputs["Strength"].default_value = glow; g.inputs["Size"].default_value = .55; L(x, g.inputs["Image"])
    d = N("CompositorNodeLensdist"); d.inputs["Dispersion"].default_value = fringe; d.inputs["Fit"].default_value = True; x = g.outputs["Image"]
    if roll:                                                                                                # the sun behind the mist: above roll[0] the light is eased in, at most roll[1] more, by one factor for all three colours, and the brightest part stays a little gold. The glow keeps its shape, everything below is untouched
        def m(op, a, b):
            n = N("ShaderNodeMath"); n.operation = op
            for i, q in enumerate((a, b)):
                if isinstance(q, (int, float)): n.inputs[i].default_value = q
                else: L(q, n.inputs[i])
            return n.outputs[0]
        bw = N("CompositorNodeRGBToBW"); L(x, bw.inputs[0]); lum = m("MAXIMUM", bw.outputs[0], 1e-4); over = m("MAXIMUM", m("SUBTRACT", lum, roll[0]), 0.); new = m("ADD", m("MINIMUM", lum, roll[0]), m("DIVIDE", over, m("ADD", m("DIVIDE", over, roll[1]), 1.))); x = mix(1., x, m("DIVIDE", new, lum), "MULTIPLY"); warm = mix(1., x, gold, "MULTIPLY"); n = N("ShaderNodeMix"); n.data_type = "RGBA"; n.clamp_result = False; L(m("DIVIDE", over, m("ADD", over, roll[1])), n.inputs[0]); L(x, n.inputs[6]); L(warm, n.inputs[7]); x = n.outputs[2]
    L(x, d.inputs["Image"]); o = N("NodeGroupOutput"); L(d.outputs[0], o.inputs[0]); s.compositing_node_group = t; s.render.use_compositing = True; s.render.compositor_device = "CPU"      # no graphics card on the free runners
