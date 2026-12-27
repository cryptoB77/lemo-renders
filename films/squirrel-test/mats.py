"""Materials. No image files: bark comes from a sheet painted at set-up (barkart.py), everything else is a procedural node texture."""
from bl import Mat
import barkart
MOSS_A, MOSS_B = (.030, .060, .010), (.150, .200, .030)

def bark(name="bark", moss=.0, damp=0.):
    """Oak bark from the mesh UVs (u metres round, v metres along): painted ridges and plates, then weather on top. moss: 0..1 moss on upward faces."""
    m = Mat(name); uv = m.n("ShaderNodeUVMap"); ob = m.coord(); ci, hi, top = barkart.sheets(); st = m.mapping(uv, (1 / barkart.SX, 1 / barkart.SY, 1)); fine = m.noise(m.mapping(uv, (1, .3, 1)), 260., 5, .65); big = m.noise(ob, 2.2, 4, .6)
    hgt = m.n("ShaderNodeSeparateColor", {0: m.n("ShaderNodeTexImage", {0: st}, image=hi, interpolation="Cubic")}); crack = m.step(hgt, .16, .42); col = m.n("ShaderNodeTexImage", {0: st}, image=ci)
    col = m.mix(m.math("MULTIPLY", m.step(big, .40, .66), .8), col, m.n("ShaderNodeHueSaturation", {"Color": col, "Value": 1.42, "Saturation": .85}))                      # no two sides of a trunk are the same: broad paler zones break up the repeat
    wp = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeNewGeometry", None, "Position")}, 2); run = m.noise(m.mapping(uv, (1, .045, 1)), 34., 4, .6); col = m.mix(m.math("MULTIPLY", m.step(run, .52, .70), .55), col, (.026, .020, .015, 1))             # dirt: dark wet streaks down the bark
    foot = m.math("MULTIPLY", m.step(wp, 2.2, .1), m.step(m.noise(ob, 3.1, 4, .6), .40, .62)); foot = m.math("MAXIMUM", foot, m.math("MULTIPLY", m.math("MULTIPLY", m.step(wp, 9., 1.), .9), m.step(m.math("ADD", m.noise(m.mapping(ob, (1, 1, .35)), 1.7, 3, .6), m.math("MULTIPLY", m.noise(ob, 9., 3, .6), .25)), .60, .74))); col = m.mix(m.math("MULTIPLY", foot, .75), col, m.mix(fine, (.030, .046, .014, 1), (.095, .120, .036, 1)))                                         # green film near the ground
    if damp: col = m.mix(damp, col, m.mix(fine, (.022, .017, .011, 1), (.062, .052, .028, 1)))                      # damp, dark wood under the moss: no pale patch
    dot = m.voro(ob, 16., "F1", Randomness=1.); col = m.mix(m.math("MULTIPLY", m.math("MULTIPLY", m.math("LESS_THAN", dot, .11), m.step(big, .35, .55)), 1. - damp), col, m.mix(m.noise(ob, 60., 2, .5), (.21, .23, .17, 1), (.34, .30, .12, 1)))                              # lichen dots, grey and yellow
    col = m.mix(m.math("MULTIPLY", m.step(m.noise(ob, 140., 3, .7), .58, .76), .5), col, (.020, .015, .012, 1))                                                                                                           # fine dirt
    grit = m.noise(m.mapping(uv, (1, .5, 1)), 900., 4, .7); nor = m.bump(m.math("ADD", hgt, m.math("ADD", m.math("MULTIPLY", fine, .07), m.math("MULTIPLY", grit, .03))), top, 1.)
    if moss:
        up = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeNewGeometry", None, "Normal")}, 2); mn = m.noise(ob, 7., 5, .6)
        k = m.math("MULTIPLY", m.step(m.math("ADD", m.math("MULTIPLY", up, .6), m.math("ADD", mn, m.math("MULTIPLY", m.noise(ob, 1.3, 2, .5), .5))), 1.42 - .34 * moss, 1.56 - .34 * moss), m.math("ADD", m.math("MULTIPLY", crack, .5), .5))
        under = damp > 0; col = m.mix(k, col, m.mix(m.noise(ob, 90., 3, .6), (.010, .017, .004, 1) if under else (*MOSS_A, 1), (.034, .052, .010, 1) if under else (*MOSS_B, 1)));      # where real moss stands on it the wood is deep green: a gap between two cushions reads as shade, not as a pale patch
        rough = m.math("ADD", m.math("MULTIPLY", k, .25), .62)
    else: rough = .72
    p = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": rough, "Normal": nor, "Specular IOR Level": .06}); return m.out(p)                      # hardly any clear shine: under a sun this low it paints a white stripe down every trunk

def soil():
    m = Mat("soil"); ob = m.coord(); a = m.noise(ob, 3., 6, .6); b = m.noise(ob, 60., 5, .7); c = m.voro(ob, 180., "F1")
    col = m.mix(a, (.012, .008, .005, 1), (.070, .046, .028, 1)); col = m.mix(m.math("MULTIPLY", b, .5), col, (.10, .07, .045, 1)); big = m.noise(ob, .45, 4, .6)
    col = m.mix(m.ramp(big, [(.42, (0, 0, 0)), (.62, (.7, .7, .7))]), col, (.105, .082, .055, 1)); col = m.mix(m.ramp(m.noise(ob, .8, 5, .65), [(.56, (0, 0, 0)), (.70, (.75, .75, .75))]), col, m.mix(b, (*MOSS_A, 1), (.085, .120, .022, 1)))
    nor = m.bump(m.math("ADD", m.math("MULTIPLY", b, .6), m.math("MULTIPLY", c, .4)), .006, 1.)
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .92, "Normal": nor, "Specular IOR Level": .15}))

def rock():
    """Weathered stone: brown-grey, cracked, with patches of grey-green and ochre lichen, green film where moss grows on it."""
    m = Mat("rock"); ob = m.coord(); a = m.noise(ob, 4., 8, .6); b = m.noise(ob, 45., 6, .65); up = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeNewGeometry", None, "Normal")}, 2)
    col = m.ramp(a, [(.28, (.046, .040, .033)), (.52, (.120, .104, .084)), (.74, (.225, .200, .160))]); col = m.mix(m.math("MULTIPLY", b, .45), col, (.060, .052, .040, 1)); crack = m.step(m.voro(m.n("ShaderNodeVectorMath", {0: ob, 1: m.n("ShaderNodeTexNoise", {"Vector": ob, "Scale": 5., "Detail": 4.}, 1)}, operation="ADD"), 5., "DISTANCE_TO_EDGE"), .030, .004); col = m.mix(m.math("MULTIPLY", crack, .8), col, (.018, .015, .012, 1))
    spot = m.math("ADD", m.voro(ob, 11., "F1"), m.math("MULTIPLY", b, .35)); lich = m.math("MULTIPLY", m.step(spot, .46, .36), m.step(m.noise(ob, 2.6, 3, .5), .42, .56)); col = m.mix(m.math("MULTIPLY", lich, .85), col, m.mix(m.step(m.noise(ob, 3.7, 2, .5), .46, .60), (.150, .175, .105, 1), (.270, .185, .055, 1)))
    k = m.step(m.math("ADD", up, m.math("MULTIPLY", b, .7)), .62, 1.02); col = m.mix(k, col, m.mix(b, (*MOSS_A, 1), (*MOSS_B, 1))); nor = m.bump(m.math("ADD", m.math("ADD", a, m.math("MULTIPLY", b, .3)), m.math("MULTIPLY", crack, -.35)), .012, .9)
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .8, "Normal": nor}))
