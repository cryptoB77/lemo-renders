"""Silly Until Science, part 1: the wet-sand sledge.

Own story, own cast (Tamu, Boss Haru, Bek, a donkey), own desert. Drawn for the NoCodeHack
animation engine with its public building blocks only. All times are narration seconds
(audio_start = 0), taken from words.json of the locked voice.
"""

from math import cos, pi, sin

import numpy as np
from engine.camera import Shot
from engine.characters import CharacterSpec, _material, pose
from engine.core import V, align, ease, lerp, rot, roll, tilt, unit, up
from engine.environments import terrain
from engine.scene import Scene

# ---------------------------------------------------------------- cast
tamu = CharacterSpec("Tamu", "curl", skin="#c98a5a", body="#eadfc2", clothes="#2a9d9a",
                     hair="#1b1210", hat="#2a9d9a", ratio=1.08, band=(1.04, 1.12), expression="smile")
haru = CharacterSpec("Haru", "swept", skin="#b87444", body="#b5412a", clothes="#f2b632",
                     hair="#140d0b", ratio=1.06, band=(1.02, 1.10), expression="determined")
bek = CharacterSpec("Bek", "knit", skin="#d39a63", body="#7d8f3c", clothes="#efe3c5",
                    hat="#c9b384", ratio=1.07, band=(1.03, 1.11), expression="smile")
crowd1 = CharacterSpec("Crowd1", "plain", skin="#be8050", body="#efe3c5", clothes="#e9d9a6",
                       hair="#1a1210", hat="#efe3c5", ratio=1.05, band=(1.01, 1.09), expression="neutral")
crowd2 = CharacterSpec("Crowd2", "curl", skin="#a96a3f", body="#d9c9a0", clothes="#3b7f9c",
                       hair="#241812", hat="#3b7f9c", ratio=1.08, band=(1.04, 1.12), expression="neutral")
crowd3 = CharacterSpec("Crowd3", "swept", skin="#d8a06a", body="#f1e8cf", clothes="#c0563a",
                       hair="#2a1b14", ratio=1.06, band=(1.02, 1.10), expression="neutral")
CAST = (tamu, haru, bek, crowd1, crowd2, crowd3)
CROWD = (crowd1, crowd2, crowd3)

# ---------------------------------------------------------------- timing (narration seconds)
LENGTH = 68.0
T_COLLAR, T_HIT, T_DRINK2 = 26.6, 27.3, 66.3
T_GASP, T_DRINK, T_LICK, T_STAKES, T_LAUGH, T_REED = 2.96, 4.66, 6.54, 8.38, 12.68, 14.96
T_HARU, T_FLEX, T_PULL, T_FLAG, T_SNAP, T_STUCK = 19.5, 23.68, 27.84, 34.22, 37.70, 41.28
T_GLIDE, T_DRY, T_WETG, T_LAB, T_SOUP, T_BOWL, T_END = 43.84, 48.64, 51.62, 54.08, 57.62, 61.04, 63.72
MACRO = V(0.0, 0.0, -120.0)  # the grains diorama sits far from the stage on the same sand

sat = lambda x: min(1.0, max(0.0, x))
def sm(a, b, t): return ease(a, b, t)
def hash01(i, k=0): return float(np.random.default_rng(int(i) * 7919 + int(k) * 104729).random())

# ---------------------------------------------------------------- sand paint (trusted GLSL)
SHADER = """
uniform vec3 wetA;
uniform vec3 wetS;
uniform float wetG;
float wetness(vec3 P){
    float c=1.-smoothstep(wetA.z*.7,wetA.z+.001,length(P.xz-wetA.xy));
    float s=(1.-smoothstep(wetS.z*.6,wetS.z+.001,abs(P.z)))
        *smoothstep(wetS.x-.6,wetS.x+.6,P.x)*(1.-smoothstep(wetS.y-.6,wetS.y+.6,P.x));
    return max(c,s);
}
void deform(inout vec3 P,inout vec3 N){}
void paint(inout vec3 col,int k,vec3 P,vec3 n,float nl,float a,float grit){
    if(k==20||k==24){
        vec3 lo=vec3(.70,.47,.24),hi=vec3(1.20,.93,.55);
        col=mix(lo,hi,clamp(.18+.82*nl,0.,1.));
        col*=.94+.06*sin(P.x*.95+2.*sin(P.z*.45));
        if(k==20)col*=mix(1.,.46,wetness(P));
        if(k==24)col*=mix(1.,.62,wetG);
    }
    if(k==25)col=vec3(.86,.78,.64)*(.60+.46*clamp(nl,0.,1.));
}
"""


# ---------------------------------------------------------------- world (static)
def world(m):
    ax = np.linspace(-130, 130, 131)
    az = np.linspace(-210, 70, 141)

    def height(x, z):
        dm = np.hypot(x / 3.2, z)
        dq = np.hypot(x / 2.2, z + 120)
        w = np.clip((dm - 14) / 18, 0, 1) * np.clip((dq - 12) / 18, 0, 1)
        w = w * w * (3 - 2 * w)
        return w * (3.2 * np.sin(x * 0.045 + 1.3) * np.sin(z * 0.04 + 0.4) + 1.4 * np.sin(x * 0.11 + z * 0.07))

    terrain(m, ax, az, height)
    # far temple at the end of the road (right side of the stage)
    o = V(96, 0, -26)
    m.box(o + V(0, 0.9, 0), V(34, 1.8, 16), 57, 0)
    m.box(o + V(0, 2.6, 0), V(30, 1.6, 13), 57, 0)
    for i in range(-3, 4):
        m.rod(o + V(i * 4.2, 3.4, 5.4), o + V(i * 4.2, 13.0, 5.4), 0.95, 57, 0, 12)
    m.box(o + V(0, 13.6, 0), V(30, 1.4, 14), 57, 0)
    m.box(o + V(0, 15.4, 0), V(24, 2.2, 11), 47, 0.8)
    for s in (-1, 1):  # gate towers
        m.box(o + V(s * 20, 7.5, 2.0), V(5, 15, 5), 47, 0.7)


# ---------------------------------------------------------------- small builders
def jug(m, base, direction, k=47):
    d = unit(np.asarray(direction, float))
    m.shape(base, [0.01, 0.3, 0.4, 0.36, 0.24, 0.16, 0.2], [0.0, 0.03, 0.4, 0.8, 1.05, 1.18, 1.28],
            k, 0.12, align(d), 14)
    return base + d * 1.28


def rope(m, a, b, r=0.06, k=57):
    m.rod(np.asarray(a, float), np.asarray(b, float), r, k, 0, 8)


def small_sledge(m, cx, z=0.0, sink=0.0, tilt=0.0):
    """Small wooden sledge with a stone statue, for the close-up science shots. Returns its nose."""
    R = roll(-tilt)
    c = V(cx, -sink, z)
    m.box(c + V(0, 0.3, 0), V(3.2, 0.22, 1.7), 44, 0.25, R)
    for dz in (-0.7, 0.7):
        m.box(c + V(0, 0.1, dz), V(3.6, 0.2, 0.24), 44, 0.1, R)
    m.box(c + R @ V(0, 1.15, 0), V(1.0, 1.5, 0.8), 25, 0.3, R)
    m.ball(c + R @ V(0, 2.1, 0), (0.42, 0.46, 0.4), 25, 0.4, eye3_(), 12, 8)
    return c + V(1.7, 0.45, 0)


def sledge(m, sx, dip=0.0):
    """Wooden sledge with the stone statue on it. sx = centre x. dip = nose-down (dug in)."""
    R = roll(-dip)  # nose down toward +x
    c = V(sx, 0, 0)
    m.box(c + V(0, 0.45, 0), V(6.6, 0.3, 2.8), 44, 0.25, R)
    for z in (-1.1, 1.1):
        m.box(c + V(0, 0.14, z), V(7.4, 0.28, 0.34), 44, 0.1, R)
        m.ball(c + R @ V(3.7, 0.3, z), (0.5, 0.34, 0.17), 44, 0.1, R, 9, 6)
    top = c + V(0, 0.6, 0)
    m.box(top + V(0, 0.5, 0), V(2.4, 0.9, 1.7), 25, 0.2)
    m.box(top + V(0, 2.4, 0), V(1.7, 2.9, 1.1), 25, 0.3)
    m.box(top + V(0, 3.4, 0), V(2.4, 0.8, 1.1), 25, 0.4)
    m.ball(top + V(0, 4.3, 0), (0.78, 0.84, 0.7), 25, 0.4, eye3_(), 14, 10)
    m.box(top + V(0, 5.05, 0), V(1.3, 0.5, 1.0), 25, 0.5)
    m.box(top + V(0, 5.4, 0), V(0.2, 0.7, 0.2), 25, 0.5)
    return c + V(1.0, 2.9, 0)  # where the rope is tied on the statue


def eye3_():
    return np.eye(3)


def blob(m, p, yaw, skin, mood, t, s):
    """Cheap background man: gasping (mood 1), smirking (2) or hauling (0)."""
    A = rot(yaw)
    f = lambda x, y, z: p + A @ V(x, y, z)
    b = 0.05 * sin(t * 5 + s * 3.1)
    m.ball(f(0, 1.55 + b, 0), (0.5, 1.0, 0.42), 57, 0, A, 9, 6)
    m.ball(f(0, 3.0 + b, 0), (0.5, 0.54, 0.5), 47, skin, A, 9, 6)
    m.ball(f(0, 3.26 + b, -0.05), (0.55, 0.3, 0.52), 45, 0, A, 8, 5)
    if mood == 1:
        m.ball(f(0, 2.82 + b, 0.47), (0.1, 0.14, 0.05), 45, 0, A, 6, 4)
    for d in (-1, 1):
        sh = f(0.55 * d, 2.2 + b, 0)
        hand = f(0.42 * d, 2.85, 0.4) if mood == 1 else f(0.72 * d, 1.4 + 0.1 * sin(t * 3 + s), 0.15)
        m.rod(sh, hand, 0.1, 47, skin, 6)
        m.rod(f(0.22 * d, 0.8, 0), f(0.24 * d, 0.0, 0.05), 0.11, 47, skin, 6)


def crowd(m, t, n, x0, x1, z0, z1, yaw, mood, seed=0, grow=None, fall_t=None):
    for i in range(n):
        if grow is not None and t < grow[0] + grow[1] * i / max(1, n - 1):
            continue
        x = lerp(x0, x1, hash01(i, seed))
        z = lerp(z0, z1, hash01(i, seed + 1))
        blob(m, V(x, 0, z), yaw + 0.25 * (hash01(i, seed + 2) - 0.5), 0.1 + 0.4 * hash01(i, seed + 3),
             mood, t, i + seed)


def man(m, t, spec, p, yaw=0.0, **kw):
    return pose(m, t, spec, np.asarray(p, float), yaw, **kw)


def big_haru(m, t, pos, yaw, collar=True, expression=None, **kw):
    """Boss Haru: the same drawn man, built up wide (belly, shoulders) with a gold collar on his neck."""
    man(m, t, haru, pos, yaw, expression=expression, **kw)
    who, slot = _material(m, haru, expression or haru.expression)
    A = rot(yaw)
    hip = np.asarray(pos, float) + A @ V(0.0, 1.36 + kw.get("bob", 0.0), 0.0)
    m.ball(hip + A @ V(0.0, 0.1, 0.1), (1.0, 0.75, 0.85), who, slot, A, 14, 10)
    for d in (-1, 1):
        m.ball(hip + A @ V(d * 0.78, 0.72, 0.0), (0.42, 0.34, 0.4), who, slot, A, 10, 8)
    if collar:
        m.shape(hip + A @ V(0.0, 0.88, 0.05), [0.62, 0.72, 0.72, 0.62], [0.0, 0.0, 0.16, 0.16], 48, 0, np.eye(3), 16)


def hauler(m, t, spec, x, z, hand_y, lean, phase, fall=0.0, expr=None, id=None):
    """A man at (x, z) hauling a rope toward -x (faces the sledge). fall 0..1 = down on his back."""
    yaw = -pi / 2
    feet, hands = [], []
    for d in (-1, 1):
        ph = phase * pi + (0 if d < 0 else pi)
        lift = max(0.0, cos(ph)) * 0.2
        fx = x + 0.28 * sin(ph)
        fy = lift + fall * (0.9 + 0.5 * d)
        feet.append((V(fx + 0.3 * fall, fy, z + 0.19 * d), None))
        hands.append(V(x - 0.85 + 1.1 * fall, hand_y + 1.2 * fall, z + 0.17 * d))
    return pose(m, t, spec, V(x, 0, z), yaw, lean=lerp(lean, -1.5, fall), bob=-1.0 * fall,
                feet=feet, hands=hands, expression=expr or ("surprised" if fall > 0 else None), id=id)


def donkey(m, t, p, yaw, head=0.0, ears=0.0, k=22, c=0.45, y0=0.0):
    """Cartoon donkey, ~2.7 tall at the ears. head = nod (down positive)."""
    A = rot(yaw)
    f = lambda x, y, z: p + A @ V(x, y0 + y, z)
    m.ball(f(0, 1.75, 0), (0.62, 0.78, 1.15), k, c, A, 12, 8)
    m.ball(f(0, 1.95, 0.95), (0.42, 0.5, 0.5), k, c, A, 10, 7)  # chest
    neck_a, neck_b = f(0, 2.1, 1.05), f(0, 2.75 - 0.9 * head, 1.45 + 0.35 * head)
    m.rod(neck_a, neck_b, 0.3, k, c, 10)
    hd = neck_b
    muzzle = hd + A @ V(0, -0.15 - 0.25 * head, 0.62)
    m.ball(hd + A @ V(0, 0.05, 0.25), (0.34, 0.36, 0.5), k, c * 0.9, A, 10, 7)
    m.ball(muzzle, (0.26, 0.24, 0.3), 42, 0, A, 8, 6)
    for d in (-1, 1):
        base = hd + A @ V(0.2 * d, 0.3, -0.05)
        m.rod(base, base + A @ V(0.28 * d, 0.85 - 0.5 * ears, -0.15 - 0.2 * ears), 0.1, k, c, 7)
        m.ball(hd + A @ V(0.16 * d, 0.1, 0.55), 0.06, 45, 0, A, 6, 4)
        for z in (-0.75, 0.75):
            hip = f(0.38 * d, 1.2, z)
            m.rod(hip, f(0.38 * d, 0.08, z), 0.14, k, c * 0.8, 7)
            m.ball(f(0.38 * d, 0.06, z + 0.04), (0.17, 0.1, 0.2), 45, 0, A, 7, 5)
    m.rod(f(0, 2.15, -1.0), f(0, 1.1 + 0.2 * sin(t * 3), -1.5), 0.07, k, c * 0.7, 6)
    return muzzle


def flag(m, base, h=1.5, tilt_a=0.0):
    top = base + V(sin(tilt_a) * h, cos(tilt_a) * h, 0)
    m.rod(base, top, 0.06, 44, 0.3, 6)
    m.box(top + V(0.28, -0.22, 0), V(0.55, 0.38, 0.05), 32, 0)


def collar_path(t):
    """Boss Haru's collar: off his neck at 24.9, over the stage, onto the donkey's head at 26.1."""
    u = sat((t - 24.9) / 1.2)
    a, b = V(0.0, 2.65, 4.1), V(2.3, 2.9, 3.3)
    return lerp(a, b, u) + up * 2.8 * sin(pi * u) * (1 if u < 1 else 0), u


def wet(m, a=(0.0, 0.0, 0.001), s=(0.0, 0.0, 0.001), g=0.0):
    m.uniforms.update(wetA=tuple(map(float, a)), wetS=tuple(map(float, s)), wetG=float(g))


# ---------------------------------------------------------------- the dry attempt and the wet attempt
def mound_r(t):
    return 2.1 * sm(31.0, 34.0, t) * (1.0 if t < T_STUCK + 0.2 else 1.0)


def dry_sledge_x(t):
    return 0.0 + 0.35 * sm(27.9, 30.5, t)  # it creeps, then digs in


def crew_x(i):
    return 5.0 + 1.25 * i


def draw_crew(m, t, sx, n, specs, fall_t0=None, phase_speed=1.7, back=-0.42, thin=False, z_wob=0.5):
    hook = V(sx + 1.6, 3.0, 0.0)
    last = crew_x(n - 1) + (sx - 0.0)
    snapped = fall_t0 is not None and t >= fall_t0
    for i in range(n):
        x = crew_x(i) + (sx - 0.0)
        z = z_wob * (1 if i % 2 else -1) * (0.6 + 0.4 * hash01(i))
        hy = lerp(2.5, 1.2, (x - hook[0]) / max(1.0, last - hook[0]))
        fall = 0.0
        if fall_t0 is not None:
            fall = sat((t - (fall_t0 + 0.07 * i)) / 0.55)
        ph = t * phase_speed + hash01(i) * 2
        spec = specs[i % len(specs)]
        if fall > 0:
            ph = 0.0
        hauler(m, t, spec, x, z, hy, back if fall == 0 else back, ph if sx == 0 and not thin else ph, fall,
               "determined" if (fall == 0 and not thin) else ("smile" if fall == 0 else None), id=f"h{i}")
    return hook, V(crew_x(0) + sx - 0.85, 2.5 - 0.0, 0.0), V(last - 0.85 + sx * 0, 1.2, 0.0)


# ---------------------------------------------------------------- macro diorama: grains
GRAINS = [(i * 0.82, j, k * 0.82) for i in range(-9, 10) for k in range(-2, 3) for j in (0, 1)]


def grains(m, t, block_x, wetmix, bridges):
    """Rows of sand grains in front of a block. Dry grains pile into a wave; wet grains hold their place."""
    for gi, (gx, j, gz) in enumerate(GRAINS):
        px = MACRO[0] + gx
        h = 0.42 + j * 0.7
        shove = 0.0
        if px > block_x - 0.3 and wetmix < 0.5:
            u = (px - block_x) / 1.6
            shove = 1.8 * np.exp(-((u - 0.7) ** 2) / 0.9)
        y = h + shove * (0.55 if j == 0 else 1.0) * (1 - wetmix) + 0.04 * sin(gi * 1.7 + t * 2) * (1 - wetmix)
        pos = V(px + 0.25 * shove, y, MACRO[2] + gz + 0.05 * sin(gi * 2.3))
        m.ball(pos, 0.42, 24, 0, eye3_(), 9, 6)
    if bridges > 0:
        for gi, (gx, j, gz) in enumerate(GRAINS):
            if j != 1:
                continue
            for dx, dz in ((0.82, 0.0), (0.0, 0.82)):
                if gx + dx > 7.6 or gz + dz > 1.7:
                    continue
                a = V(MACRO[0] + gx, 1.12, MACRO[2] + gz)
                b = V(MACRO[0] + gx + dx, 1.12, MACRO[2] + gz + dz)
                mid = (a + b) / 2
                m.ball(mid, (0.1 + 0.1 * bridges, 0.1, 0.1 + 0.1 * bridges), 49, 0.3, eye3_(), 7, 5)


def sandcastle(m, p, wetg):
    m.box(p + V(0, 0.45, 0), V(3.2, 0.9, 3.2), 24, 0)
    for sx_ in (-1, 1):
        for sz in (-1, 1):
            m.rod(p + V(1.25 * sx_, 0, 1.25 * sz), p + V(1.25 * sx_, 2.1, 1.25 * sz), 0.42, 24, 0, 10)
            m.ball(p + V(1.25 * sx_, 2.2, 1.25 * sz), (0.5, 0.35, 0.5), 24, 0, eye3_(), 9, 6)
    m.box(p + V(0, 1.5, 0), V(1.7, 1.4, 1.7), 24, 0)
    flag(m, p + V(0, 2.2, 0), 0.9)


# ---------------------------------------------------------------- the animation
def animate(m, t):
    s = m.shot
    wet(m)
    if s == "loop":  # last 0.6 s: back to frame 0, Tamu pouring again
        s = "pour"
        t = t - 67.4

    # ---------------- 1. pour (0 - 4.66)
    if s == "pour":
        base_y = 0.0
        yaw = 0.2
        pouring = sat((t - 0.35) / 0.2) * (1 - sat((t - 2.55) / 0.25))
        tilt_a = lerp(0.0, 1.0, sm(0.1, 0.6, t))
        d = unit(V(0.45 * tilt_a + 0.0, -0.4 - 0.5 * tilt_a, 0.35 * tilt_a))
        hand = V(1.05, 2.15, 4.8)
        base = hand - d * 0.45
        mouth = jug(m, base, d)
        man(m, t, tamu, V(0, 0, 4.0), yaw, nod=0.18, hands=[V(-0.6, 1.5, 4.4), hand],
            expression="sad" if t > 2.4 else "determined")
        mx, mz = float(mouth[0]), float(mouth[2])
        if pouring > 0.01:
            m.rod(mouth, V(mx + 0.05, 0.05, mz + 0.05), 0.11 * pouring, 49, 0.3, 7)
            m.ball(V(mx + 0.05, 0.12, mz + 0.05), (0.32, 0.1, 0.32), 49, 0.3, eye3_(), 9, 5)
        wet(m, a=(mx, mz, 0.5 + 1.2 * sm(0.4, 2.2, t)))
        mood = 1 if t >= T_GASP else 0
        crowd(m, t, 34, -15, 15, -3, -13, 0.0, mood, 3)
        for i, (x, z) in enumerate([(-4.2, -1.8), (3.6, -2.4), (-1.2, -3.2)]):
            man(m, t, CROWD[i], V(x, 0, z), 0.0, expression="surprised" if mood else "neutral",
                hands=[V(x - 0.45, 3.1, z + 0.4), V(x + 0.45, 3.1, z + 0.4)] if mood else None)

    elif s == "drink":
        mx, mz = 1.02, 5.15
        wet(m, a=(mx, mz, 1.7 * (1 - sm(4.9, 6.3, t)) + 0.001))
        man(m, t, tamu, V(-0.3, 0, 3.6), 0.2, nod=0.25, expression="surprised",
            hands=[V(-0.9, 1.4, 4.0), V(0.5, 1.8, 4.6)])
        d = unit(V(0.4, -0.9, 0.2))
        jug(m, V(0.6, 2.0, 4.6) - d * 0.3, d)
        crowd(m, t, 12, -10, 10, -2, -9, 0.0, 1, 5)

    elif s == "lick":
        d = unit(V(-1.0, 0.35, 0.0))
        mouth = V(0.75, 2.6, 4.6)
        base = mouth - d * 1.28
        jug(m, base, d)
        man(m, t, tamu, V(0, 0, 4.0), 0.0, nod=-0.05 + 0.05 * sin(t * 9), expression="squint",
            hands=[V(-0.7, 1.5, 4.3), base + d * 0.45])
        m.ball(mouth + V(-0.1, -0.12 + 0.05 * sin(t * 12), 0.0), (0.2, 0.08, 0.1), 32, 0, eye3_(), 7, 5)
        crowd(m, t, 12, -10, 10, -2, -9, 0.0, 2, 6)

    # ---------------- 2. stakes and doubt
    elif s == "stakes":
        sledge(m, 0.0)
        m.ball(V(70, 12, -75), (6.0, 6.0, 6.0), 46, 0, eye3_(), 18, 12)  # the sun, sinking toward the temple
        crowd(m, t, 16, -22, -6, 1, 8, 0.9, 0, 9)
        man(m, t, tamu, V(-5.0, 0, 5.5), 0.5, nod=0.1, expression="determined")
        donkey(m, t, V(7.5, 0, 4.5), -2.2, head=0.2 + 0.25 * sin(t * 1.7), ears=0.5 * sin(t * 2.3) ** 2)

    elif s == "laugh":
        man(m, t, bek, V(-2.2, 0, 4.4), -0.15, expression="smile",
            hands=[V(-2.9, 2.4, 4.9), V(-1.6, 2.4, 4.9)] if False else None)
        man(m, t, tamu, V(3.8, 0, 3.2), -0.35, nod=0.15, expression="sad")
        for i, (x, z) in enumerate([(-6.0, 1.5), (0.6, 0.5), (6.2, -0.5)]):
            man(m, t, CROWD[i], V(x, 0, z), 0.1 * (i - 1), expression="smile" if i != 1 else "blink")
        crowd(m, t, 18, -14, 14, -3, -9, 0.0, 2, 11)

    elif s == "reed":
        stir = 0.35 * sin(t * 7.0)
        reed_tip = V(0.9 + stir, 0.12, 6.4 + 0.3 * cos(t * 7.0))
        hand = V(0.7, 1.7, 5.4)
        man(m, t, bek, V(0.0, 0, 4.2), 0.05, lean=0.3, nod=0.2, bob=-0.2,
            expression="smile", hands=[V(-0.55, 1.4, 4.7), hand])
        crowd(m, t, 22, -12, 12, -2, -10, 0.0, 2, 19)
        m.rod(hand + V(-0.05, 0.1, -0.15), reed_tip, 0.04, 44, 0.6, 6)
        man(m, t, tamu, V(-4.5, 0, 3.0), 0.5, nod=0.2, expression="sad")

    # ---------------- 3. Boss Haru's plan
    elif s == "haru":
        point = sm(19.4, 20.2, t)
        big_haru(m, t, V(0.0, 0, 4.0), 0.0, lean=-0.1, nod=-0.05 + 0.05 * sin(t * 8),
                 hands=[V(-1.3, 2.5, 4.7), lerp(V(1.2, 1.6, 4.6), V(3.2, 3.6, 3.2), point)],
                 expression="determined")
        n_men = int(6 + 70 * sm(19.4, 22.8, t))
        crowd(m, t, n_men, -16, 16, -2, -14, 0.0, 0, 13)
        man(m, t, tamu, V(-5.0, 0, 3.4), 0.4, expression="sad")

    elif s == "flex":
        f = sm(24.9, 25.6, t) * (0.8 + 0.2 * sin(t * 14)) * (1 - sm(T_HIT, T_HIT + 0.4, t))
        hx = -0.5
        gone = t >= T_COLLAR
        hit = sat((t - T_HIT) / 0.5)
        arms = [V(hx - 1.55, 2.3 + 1.4 * f - 0.9 * hit, 4.6), V(hx + 1.55, 2.3 + 1.4 * f - 0.9 * hit, 4.6)]
        big_haru(m, t, V(hx, 0, 4.0), 0.0, collar=not gone, lean=-0.05, bob=0.08 * f, nod=0.1 - 0.1 * f,
                 hands=arms, expression="surprised" if t > T_HIT else "determined")
        pd = V(hx + 3.9, 0, 3.6)
        u = sat((t - T_COLLAR) / 0.7)
        a0, b0 = V(hx, 2.24, 4.05), V(hx + 2.65, 2.45, 3.6)
        if gone:
            m.shape(lerp(a0, b0, u) + up * 1.6 * sin(pi * u) * (1 if u < 1 else 0),
                    [0.62, 0.72, 0.72, 0.62], [0.0, 0.0, 0.16, 0.16], 48, 0,
                    roll(t * 14) if u < 1 else np.eye(3), 16)
        jolt = sat((t - T_HIT) / 0.5)
        donkey(m, t, pd, -pi / 2, head=0.5 * sin(pi * jolt) * (1 if jolt < 1 else 0),
               ears=sm(T_HIT, T_HIT + 0.2, t), y0=0.35 * sin(pi * jolt) * (1 if jolt < 1 else 0))
        crowd(m, t, 30, -14, 14, -2, -13, 0.0, 0, 13)

    # ---------------- 4. the dry attempt
    elif s in ("pull", "flag", "snap", "stuck"):
        sx = dry_sledge_x(t)
        dig = sm(30.5, 32.0, t)
        sledge(m, sx, dip=0.05 * dig)
        r = mound_r(t)
        mound_c = V(sx + 4.4 + 0.2 * r, 0.0, 0.0)
        if r > 0.02:
            m.ball(mound_c + V(0, 0.05, 0), (1.35 * r, 0.8 * r, 1.15 * r), 24, 0, eye3_(), 14, 8)
        snap_t = T_SNAP if t < T_SNAP + 4 else None
        n = 6
        hook, h0, hl = draw_crew(m, t, 0.0, n, CROWD, fall_t0=T_SNAP + 1.2)
        hand_end = V(crew_x(n - 1) - 0.85, 1.2, 0.0)
        xb = 6.0
        if t < T_SNAP:  # taut, thick red rope from the statue to the last hand
            rope(m, hook, hand_end, 0.2, 32)
        else:  # snapped in the middle: both ends whip, a puff of dust at the break
            drop = sm(T_SNAP, T_SNAP + 0.6, t)
            tip_a = lerp(V(xb, 2.2, 0.0), V(hook[0] + 1.2, 0.25, 0.0), drop)
            tip_b = lerp(V(xb, 2.2, 0.0), V(xb + 4.0, 0.3, 0.4), drop) + up * 1.2 * sin(pi * drop)
            rope(m, hook, tip_a, 0.2, 32)
            rope(m, hand_end, tip_b, 0.2, 32)
            if t < T_SNAP + 1.4:
                m.air.smoke(V(xb, 2.2, 0.0), t, r=0.6 * sin(pi * sat((t - T_SNAP) / 1.4)))
        crowd(m, t, 60, 3.0, 19.0, -3.5, -12.0, -pi / 2, 1 if t >= T_SNAP else 0, 21)
        big_haru(m, t, V(12.5, 0, -4.8), 2.4, nod=0.1,
                 hands=[V(11.5, 2.9 + 0.3 * sin(t * 9), -4.6), V(13.5, 2.9 + 0.3 * sin(t * 9 + 1), -4.6)],
                 expression="determined" if t < T_SNAP else "surprised")
        # donkey
        if t < 34.4:
            donkey(m, t, V(8.5, 0, -7.5), -2.3, head=0.3)
        else:
            u = sm(34.4, 35.4, t)
            top = 0.8 * r + 0.0
            p = lerp(V(8.5, 0, -7.5), V(mound_c[0] + 0.3, top, 0.2), u)
            plant = sm(35.5, 35.9, t)
            leave = sm(T_SNAP + 0.3, T_SNAP + 3.0, t)
            p = lerp(p, V(16.0, 0.0, -9.0), leave)
            donkey(m, t, V(p[0], 0, p[2]), -2.3 + 0.9 * u, head=0.7 * (1 - sm(35.9, 36.4, t)) + 0.2,
                   ears=sm(36.4, 37.0, t), y0=p[1])
            flag(m, V(mound_c[0] + 0.0, top + 0.1 - 0.05 * (1 - plant), 0.5), 1.5 - 0.4 * (1 - plant),
                 0.1 * (1 - plant))

    # ---------------- 5. the wet attempt
    elif s == "glide":
        go = sm(44.6, 49.0, t)
        sx = -40.0 + 22.0 * go
        sledge(m, sx)
        wet(m, s=(-48.0, 10.0, 8.0))
        n = 6
        hook = V(sx + 1.6, 3.0, 0.0)
        last = sx + 5.0 + 1.25 * (n - 1)
        for i in range(n):
            x = sx + 5.0 + 1.25 * i
            z = 0.45 * (1 if i % 2 else -1)
            hy = lerp(2.5, 1.3, (x - hook[0]) / max(1.0, last - hook[0]))
            spec = tamu if i == 0 else CROWD[i % 3]
            hauler(m, t, spec, x, z, hy, -0.2, t * 2.1 * go + hash01(i), 0.0, "determined" if i else "smile")
        rope(m, hook, V(last - 0.85, 1.3, 0.0), 0.12, 32)
        for k_ in range(-12, 4):  # marker posts along the wet track: they slide past, so the motion reads
            px_ = k_ * 6.0
            m.rod(V(px_, 0.0, 7.0), V(px_, 2.6, 7.0), 0.13, 44, 0.3, 6)
            m.box(V(px_ + 0.35, 2.4, 7.0), V(0.7, 0.45, 0.06), 32, 0)
        crowd(m, t, 45, sx + 12, sx + 26, -9, 3, -pi / 2, 0, 15)
        man(m, t, bek, V(sx + 3.0, 0, 6.0), -1.8 if False else -2.4, nod=0.1, expression="surprised")

    # ---------------- 6. the science, shown literally (dry wave, wet sandcastle, lab bars, soup)
    elif s == "dry":
        g = sm(48.7, 51.4, t)
        sx = -0.6 + 1.4 * g
        nose = small_sledge(m, sx)
        px_ = nose[0] + 0.6 + 0.5 * g
        m.ball(V(px_ + 0.5, 0.45 + 0.55 * g, 0.0), (0.7 + 1.0 * g, 0.5 + 0.9 * g, 1.2 + 0.5 * g), 24, 0, eye3_(), 14, 9)
        for j in range(7):
            jx = px_ + 0.3 + 0.35 * j + 0.1 * g
            m.ball(V(jx, 0.3 + 0.5 * g + 0.25 * sin(j * 1.7 + t * 3), 0.9 * (hash01(j) - 0.5) * 2), 0.28, 24, 0,
                   eye3_(), 8, 6)
        man(m, t, tamu, V(4.6, 0, 3.0), -0.9, expression="surprised")

    elif s == "wetg":
        wet(m, s=(-30.0, 30.0, 6.0), g=0.9)
        g = sm(51.7, 54.0, t)
        small_sledge(m, -0.6 + 1.4 * g)
        sandcastle(m, V(3.3, 0.0, 3.1), 0.9)
        man(m, t, tamu, V(-2.2, 0, 3.4), 0.6, expression="smile")

    elif s == "lab":
        grow = sm(54.6, 55.6, t)
        drop = sm(56.8, 57.4, t)
        wet(m, s=(4.8, 40.0, 9.0))
        lx_d, lx_w = 0.9, 8.6
        hk_d = small_sledge(m, lx_d)
        hk_w = small_sledge(m, lx_w)
        for lx, hk, col, hh in ((lx_d, hk_d, 32, 4.2 * grow), (lx_w, hk_w, 49, 4.2 * grow * (1 - 0.5 * drop))):
            m.box(V(lx, 0.1, 4.6), V(2.0, 0.2, 2.0), 48, 0)
            m.box(V(lx, 0.2 + hh / 2, 4.6), V(1.4, max(0.02, hh), 1.4), col, 0.2)
            rope(m, hk, V(lx, 0.3 + hh, 4.6), 0.07, 32)
        man(m, t, bek, V(4.75, 0, 6.0), 0.0, expression="surprised" if t > 56.8 else "smile")
        man(m, t, crowd1, V(2.6, 0, 6.8), 0.0, expression="surprised")
        man(m, t, crowd2, V(6.9, 0, 6.8), 0.0, expression="surprised")

    elif s == "soup":
        rise = sm(57.8, 60.4, t)
        wet(m, s=(-30.0, 40.0, 9.0), g=1.0)
        m.box(V(8.6, 0.05 + 0.4 * rise, 0.0), V(7.0, 0.1 + 0.8 * rise, 8.0), 49, 0.5)
        small_sledge(m, 8.6, sink=0.9 * rise, tilt=0.35 * rise)
        m.air.smoke(V(8.6, 0.9 + 0.5 * rise, 1.0), t, r=0.8 * rise)
        man(m, t, tamu, V(5.2, 0, 3.4), 0.6, expression="sad")
        bk = V(11.2, 0, 3.2)
        man(m, t, bek, bk, -0.6, expression="smile", hands=[V(10.3, 1.3, 3.5), V(11.9, 2.0, 3.6)])
        m.rod(V(10.3, 1.3, 3.6), V(9.4, 0.6, 1.4), 0.07, 44, 0.5, 6)

    # ---------------- 7. the end
    elif s == "bowl":
        man(m, t, bek, V(0.0, 0, 4.2), 0.0, expression="neutral",
            hands=[V(-0.55, 1.3, 4.9), V(0.55, 1.3, 4.9)])
        m.shape(V(0.0, 1.05, 4.95), [0.01, 0.55, 0.8, 0.9], [0.0, 0.1, 0.35, 0.6], 47, 0.2, np.eye(3), 16)
        m.shape(V(0.0, 1.55, 4.95), [0.01, 0.8], [0.0, 0.0], 49, 0.5, np.eye(3), 16)
        m.air.smoke(V(0.0, 1.75, 4.95), t, r=0.5)
        man(m, t, tamu, V(-5.2, 0, 2.0), 0.5, expression="smile")
        crowd(m, t, 10, -12, 12, -2, -9, 0.0, 2, 17)

    elif s in ("end", "drink2"):
        walk_u = (t - T_END) / (LENGTH - T_END)
        hx = lerp(-1.6, 0.0, sat(walk_u))
        d = unit(V(1.0, 0.25, 0.0))
        jug_hand = V(hx + 0.9, 1.5, 4.6)
        big_haru(m, t, V(hx, 0, 4.0), -0.5, lean=0.05, nod=0.2, expression="sad",
                 hands=[V(hx - 0.9, 1.4, 4.1), jug_hand])
        jug(m, jug_hand + V(0.0, -0.2, 0.2) - d * 0.3, d)
        dr = sm(T_DRINK2 + 0.2, T_DRINK2 + 0.8, t)
        pd = V(hx + 4.35, 0, 4.8)
        donkey(m, t, pd, -pi / 2, head=0.15 + 0.85 * dr, ears=0.0)
        A_ = rot(-pi / 2)
        m.shape(pd + A_ @ V(0.0, 2.45 - 0.5 * dr, 1.25 + 0.2 * dr), [0.62, 0.72, 0.72, 0.62],
                [0.0, 0.0, 0.16, 0.16], 48, 0, np.eye(3), 16)  # the collar, still on the donkey
        man(m, t, tamu, V(hx - 5.5, 0, 3.5), 0.6, expression="smile")


# ---------------------------------------------------------------- camera
def shot(name, start, keys, light="noon", where=((0, 0, 0), 24), sd=0.3):
    return Shot(name, start, keys, light=light, shadow=where, sd=sd)


def glide_keys():
    out = []
    for t in (T_GLIDE, 45.5, 47.0, 48.6):
        go = ease(44.6, 49.0, t)
        sx = -40.0 + 22.0 * go
        out.append((t, (sx + 9.0, 2.4, 13.5), (sx + 2.0, 1.6, 1.0), 50))
    return out


SHOTS = [
    shot("pour", 0.0, [(0.0, (2.8, 1.5, 10.6), (1.0, 1.3, 4.9), 42),
                       (2.9, (2.2, 2.0, 10.0), (0.8, 1.6, 4.8), 38),
                       (4.6, (5.0, 5.4, 19.5), (0.0, 2.4, -2.0), 46)], where=((0, 0, 0), 22)),
    shot("drink", T_DRINK, [(T_DRINK, (2.0, 2.2, 8.6), (0.9, 0.9, 5.0), 40),
                            (T_LICK, (1.8, 2.0, 8.2), (0.9, 0.9, 5.0), 38)], where=((0, 0, 4), 14)),
    shot("lick", T_LICK, [(T_LICK, (1.2, 3.0, 9.4), (0.5, 2.7, 4.4), 36),
                          (T_STAKES, (1.0, 2.9, 8.6), (0.5, 2.7, 4.4), 32)], where=((0, 0, 4), 14)),
    shot("stakes", T_STAKES, [(T_STAKES, (-9.0, 3.4, 19.0), (3.0, 2.6, 3.0), 46),
                              (10.4, (-2.0, 3.0, 15.0), (14.0, 3.4, -6.0), 44),
                              (T_LAUGH, (6.0, 3.2, 13.0), (40.0, 6.0, -24.0), 46)], where=((0, 0, 4), 34)),
    shot("laugh", T_LAUGH, [(T_LAUGH, (0.0, 3.3, 12.5), (-0.5, 2.6, 4.0), 40),
                            (T_REED, (0.5, 3.0, 11.0), (-0.3, 2.6, 4.0), 36)], where=((0, 0, 4), 22)),
    shot("reed", T_REED, [(T_REED, (-2.2, 2.7, 11.8), (0.7, 1.8, 5.3), 36),
                          (T_HARU, (-1.4, 2.4, 10.4), (0.7, 1.6, 5.4), 32)], where=((0, 0, 4), 18)),
    shot("haru", T_HARU, [(T_HARU, (0.0, 1.4, 12.0), (0.0, 3.1, 4.0), 44),
                          (21.4, (0.0, 1.6, 11.0), (0.2, 3.1, 4.0), 42),
                          (22.2, (-3.0, 3.6, 17.0), (1.0, 2.6, 0.0), 48),
                          (T_FLEX, (-2.0, 3.4, 16.0), (0.5, 2.6, 0.0), 48)], where=((0, 0, 0), 24)),
    shot("flex", T_FLEX, [(T_FLEX, (1.1, 3.0, 17.0), (1.1, 2.4, 3.8), 50),
                          (T_PULL, (1.2, 2.9, 16.0), (1.2, 2.4, 3.8), 48)], where=((1, 0, 2), 22)),
    shot("pull", T_PULL, [(T_PULL, (17.5, 3.4, 8.0), (4.5, 1.8, 0.0), 44),
                          (T_FLAG, (14.0, 3.2, 9.5), (4.0, 1.8, 0.0), 42)], where=((8, 0, 2), 26)),
    shot("flag", T_FLAG, [(T_FLAG, (11.5, 3.6, 12.5), (4.8, 2.0, 0.3), 38),
                          (T_SNAP, (10.5, 3.4, 12.0), (4.8, 2.0, 0.3), 36)], where=((6, 0, 2), 18)),
    shot("snap", T_SNAP, [(T_SNAP, (8.8, 2.4, 6.0), (6.0, 2.2, 0.0), 42),
                          (38.6, (10.5, 2.6, 7.5), (7.0, 1.8, 0.0), 44),
                          (T_STUCK, (14.0, 2.8, 12.0), (7.0, 1.2, 0.0), 48)], where=((8, 0, 2), 26)),
    shot("stuck", T_STUCK, [(T_STUCK, (12.0, 3.0, 11.0), (3.0, 2.0, 0.0), 42),
                            (T_GLIDE, (11.0, 3.0, 10.0), (2.5, 2.2, 0.0), 38)], where=((4, 0, 2), 20)),
    shot("glide", T_GLIDE, glide_keys(), where=((-30, 0, 2), 34)),
    shot("dry", T_DRY, [(T_DRY, (1.4, 1.3, 9.0), (1.4, 1.0, 0.0), 52),
                        (T_WETG, (1.6, 1.2, 8.6), (1.6, 1.0, 0.0), 50)], where=((1, 0, 0), 14)),
    shot("wetg", T_WETG, [(T_WETG, (1.4, 1.5, 9.0), (1.4, 1.0, 0.0), 52),
                          (T_LAB, (1.8, 1.6, 8.6), (1.8, 1.0, 0.0), 50)], where=((1, 0, 0), 14)),
    shot("lab", T_LAB, [(T_LAB, (4.75, 5.0, 24.0), (4.75, 1.8, 0.0), 46),
                        (T_SOUP, (4.75, 4.6, 22.0), (4.75, 1.9, 0.0), 44)], where=((4.75, 0, 0), 24)),
    shot("soup", T_SOUP, [(T_SOUP, (8.0, 2.6, 14.0), (8.0, 0.9, 0.0), 46),
                          (T_BOWL, (8.4, 2.4, 13.0), (8.4, 0.9, 0.0), 44)], where=((8, 0, 0), 16)),
    shot("bowl", T_BOWL, [(T_BOWL, (0.0, 3.0, 9.4), (0.0, 2.6, 4.6), 30),
                          (T_END, (0.0, 2.9, 8.2), (0.0, 2.5, 4.6), 26)], where=((0, 0, 4), 18)),
    shot("end", T_END, [(T_END, (-2.0, 2.8, 8.8), (-1.2, 2.9, 4.0), 34),
                        (T_DRINK2, (-0.6, 2.8, 8.4), (0.0, 2.9, 4.0), 32)], light="dusk", where=((0, 0, 4), 24)),
    shot("drink2", T_DRINK2, [(T_DRINK2, (2.6, 2.6, 18.5), (2.5, 2.0, 4.4), 46),
                              (67.4, (2.5, 2.5, 17.5), (2.5, 1.9, 4.4), 44)], light="dusk", where=((0, 0, 4), 24)),
    shot("loop", 67.4, [(67.4, (2.8, 1.5, 10.6), (1.0, 1.3, 4.9), 42),
                        (LENGTH, (2.79, 1.52, 10.58), (1.0, 1.3, 4.9), 42)], where=((0, 0, 0), 22)),
]

CUES = [
    (0.55, "click"), (2.96, "chime"), (4.7, "click"), (6.7, "click"), (7.2, "click"),
    (20.1, "thump"), (26.6, "pass"), (27.3, "thump"), (28.4, "step"), (29.0, "step"), (29.6, "step"),
    (31.3, "thump"), (32.5, "thump"), (33.8, "rumble"), (35.6, "click"), (37.70, "crack"),
    (39.2, "thump"), (39.5, "thump"), (39.8, "thump"), (40.1, "thump"), (40.4, "thump"),
    (44.6, "step"), (45.4, "step"), (46.18, "chime"), (46.9, "pass"), (48.7, "rumble"),
    (52.0, "click"), (52.4, "click"), (52.8, "click"), (55.0, "click"), (58.0, "wind"), (59.5, "wind"),
    (61.2, "thump"), (66.6, "click"),
]

scene = Scene(length=LENGTH, shots=SHOTS, world=world, animate=animate, cast=CAST, cues=CUES,
              music=0.0, shader=SHADER)
