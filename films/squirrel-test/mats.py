"""Materials. No image files: every pattern is a procedural node texture."""
from bl import Mat
MOSS_A, MOSS_B = (.030, .060, .010), (.150, .200, .030)

def bark(name="bark", moss=.0, hollow=False):
    """Plated oak bark from the mesh UVs (u metres round, v metres along). moss: 0..1 moss on upward faces."""
    m = Mat(name); uv = m.n("ShaderNodeUVMap"); st = m.mapping(uv, (1, .16, 1)); ob = m.coord()
    warp = m.noise(st, 9., 3, .5, out=1); st2 = m.n("ShaderNodeVectorMath", {0: st, 1: m.n("ShaderNodeVectorMath", {0: warp, "Scale": .035}, operation="SCALE")}, operation="ADD")
    edge = m.voro(st2, 58., "DISTANCE_TO_EDGE", Randomness=.9); plate = m.voro(st2, 58., "F1", out=1); fine = m.noise(m.mapping(uv, (1, .3, 1)), 260., 5, .65); big = m.noise(ob, 2.2, 4, .6)
    crack = m.ramp(m.math("ADD", edge, m.math("MULTIPLY", fine, .10)), [(.05, (0, 0, 0)), (.22, (1, 1, 1))]); tone = m.math("ADD", m.math("MULTIPLY", m.n("ShaderNodeSeparateColor", {0: plate}), .45), m.math("MULTIPLY", fine, .55))
    col = m.ramp(tone, [(.15, (.050, .038, .030)), (.5, (.135, .110, .088)), (.85, (.250, .225, .190))]); col = m.mix(m.math("ADD", m.math("MULTIPLY", crack, .80), .12), (.016, .011, .008, 1), col)
    col = m.mix(m.ramp(big, [(.60, (0, 0, 0)), (.74, (.6, .6, .6))]), col, m.mix(fine, (.12, .14, .10, 1), (.24, .26, .19, 1)))                      # pale lichen
    grit = m.noise(m.mapping(uv, (1, .5, 1)), 900., 4, .7); h = m.math("ADD", m.math("MULTIPLY", crack, .8), m.math("ADD", m.math("MULTIPLY", fine, .45), m.math("MULTIPLY", grit, .2))); nor = m.bump(h, .012, 1.)
    if moss:
        up = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeNewGeometry", None, "Normal")}, 2); mn = m.noise(ob, 7., 5, .6)
        k = m.math("MULTIPLY", m.step(m.math("ADD", m.math("MULTIPLY", up, .6), m.math("ADD", mn, m.math("MULTIPLY", m.noise(ob, 1.3, 2, .5), .5))), 1.42 - .34 * moss, 1.56 - .34 * moss), m.math("ADD", m.math("MULTIPLY", crack, .5), .5))
        col = m.mix(k, col, m.mix(m.noise(ob, 90., 3, .6), (*MOSS_A, 1), (*MOSS_B, 1))); rough = m.math("ADD", m.math("MULTIPLY", k, .25), .62)
    else: rough = .72
    if hollow:
        hol = m.attr("hol"); col = m.mix(hol, col, m.mix(fine, (.020, .011, .006, 1), (.085, .048, .024, 1)))
    p = m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": rough, "Normal": nor, "Specular IOR Level": .25}); return m.out(p)

def soil():
    m = Mat("soil"); ob = m.coord(); a = m.noise(ob, 3., 6, .6); b = m.noise(ob, 60., 5, .7); c = m.voro(ob, 180., "F1")
    col = m.mix(a, (.012, .008, .005, 1), (.070, .046, .028, 1)); col = m.mix(m.math("MULTIPLY", b, .5), col, (.10, .07, .045, 1)); big = m.noise(ob, .45, 4, .6)
    col = m.mix(m.ramp(big, [(.42, (0, 0, 0)), (.62, (.7, .7, .7))]), col, (.105, .082, .055, 1)); col = m.mix(m.ramp(m.noise(ob, .8, 5, .65), [(.56, (0, 0, 0)), (.70, (.75, .75, .75))]), col, m.mix(b, (*MOSS_A, 1), (.085, .120, .022, 1)))
    nor = m.bump(m.math("ADD", m.math("MULTIPLY", b, .6), m.math("MULTIPLY", c, .4)), .006, 1.)
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .92, "Normal": nor, "Specular IOR Level": .15}))

def rock():
    m = Mat("rock"); ob = m.coord(); a = m.noise(ob, 4., 8, .6); b = m.noise(ob, 45., 6, .65); up = m.n("ShaderNodeSeparateXYZ", {0: m.n("ShaderNodeNewGeometry", None, "Normal")}, 2)
    col = m.ramp(a, [(.3, (.050, .047, .044)), (.7, (.230, .215, .195))]); k = m.step(m.math("ADD", up, m.math("MULTIPLY", b, .7)), .95, 1.25)
    col = m.mix(k, col, m.mix(b, (*MOSS_A, 1), (*MOSS_B, 1))); nor = m.bump(m.math("ADD", a, m.math("MULTIPLY", b, .3)), .01, .8)
    return m.out(m.n("ShaderNodeBsdfPrincipled", {"Base Color": col, "Roughness": .8, "Normal": nor}))
