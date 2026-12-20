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
T_PULLC, T_SOUPC, T_GLIDE2 = 28.3, 58.4, 46.18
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
    float c=1.-smoothstep(wetA.z*.93,wetA.z+.001,length(P.xz-wetA.xy));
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
        if(k==20){float w=wetness(P);col=mix(col,col*vec3(.56,.43,.33),w);}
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


def braid(m, a, b, r=0.22, n=14, sag=0.0):
    """Twisted rope: two strands (cream and brown) wind around each other, with a little sag."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    L = float(np.linalg.norm(d))
    if L < 0.05:
        return
    d = d / L
    u = np.cross(d, up)
    u = u / max(1e-6, np.linalg.norm(u))
    v = np.cross(d, u)
    N = max(3, int(L / 0.26))
    for j, k in ((0, 31), (1, 44)):
        prev = None
        for i in range(N + 1):
            f = i / N
            ph = i * 0.95 + j * pi
            off = (u * cos(ph) + v * sin(ph)) * r * 0.55
            c = a + d * (L * f) - up * sag * sin(pi * f) + off
            if prev is not None:
                m.rod(prev, c, r * 0.62, k, 0, 6)
            prev = c


def frays(m, tip, direction, t, n=7, length=0.9):
    """Loose fibres at a broken rope end: thin, bent, splayed strands."""
    d = unit(np.asarray(direction, float))
    for j in range(n):
        side = V(0.0, sin(j * 0.9 + 0.5), cos(j * 0.9 + 0.5)) * (0.25 + 0.12 * (j % 3))
        wob = 0.12 * sin(t * 13 + j)
        p1 = tip + d * length * 0.5 + side * 0.6 + up * wob
        p2 = tip + d * length * (0.8 + 0.25 * hash01(j)) + side * 1.3 - up * (0.15 + wob)
        k = 31 if j % 2 else 44
        m.rod(tip, p1, 0.028, k, 0, 5)
        m.rod(p1, p2, 0.022, k, 0, 5)


def stream(m, mouth, t, on=1.0):
    """A pour of water from a jug mouth to the sand, with a small splash."""
    mx, my, mz = (float(v) for v in mouth)
    m.rod(np.asarray(mouth, float), V(mx + 0.05, 0.05, mz), 0.065 * on, 49, 0.0, 6)
    for k_ in range(5):
        a_ = k_ * 1.25 + t * 0.5
        h_ = 0.2 * abs(sin(t * 7.0 + k_))
        m.ball(V(mx + 0.05 + 0.28 * cos(a_), 0.08 + h_, mz + 0.28 * sin(a_)), 0.055 * on, 49, 0.0, eye3_(), 6, 4)


def small_sledge(m, cx, z=0.0, sink=0.0, tilt=0.0, y0=0.0):
    """Small wooden sledge with a stone statue, for the close-up science shots. Returns its nose."""
    R = roll(-tilt)
    c = V(cx, y0 - sink, z)
    m.box(c + V(0, 0.3, 0), V(3.2, 0.22, 1.7), 44, 0.25, R)
    for dz in (-0.7, 0.7):
        m.box(c + V(0, 0.1, dz), V(3.6, 0.2, 0.24), 44, 0.1, R)
    t0 = V(0, 0.45, 0)  # same statue as the big sledge, at about 0.42 scale: plinth, body, shoulders, head, crown
    m.box(c + R @ (t0 + V(0, 0.2, 0)), V(1.1, 0.4, 0.8), 25, 0.2, R)
    m.box(c + R @ (t0 + V(0, 1.1, 0)), V(0.72, 1.2, 0.46), 25, 0.3, R)
    m.box(c + R @ (t0 + V(0, 1.55, 0)), V(1.0, 0.34, 0.46), 25, 0.4, R)
    m.ball(c + R @ (t0 + V(0, 1.98, 0)), (0.33, 0.35, 0.3), 25, 0.4, R, 12, 8)
    for e_ in (-1, 1):
        m.box(c + R @ (t0 + V(0.12 * e_, 2.05, 0.26)), V(0.1, 0.05, 0.06), 45, 0, R)
    m.box(c + R @ (t0 + V(0, 2.32, 0)), V(0.55, 0.22, 0.42), 25, 0.5, R)
    m.box(c + R @ (t0 + V(0, 2.55, 0)), V(0.09, 0.3, 0.09), 25, 0.5, R)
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
    for e_ in (-1, 1):  # carved face: eyes, nose, beard
        m.box(top + V(0.27 * e_, 4.45, 0.6), V(0.24, 0.1, 0.14), 45, 0)
    m.box(top + V(0, 4.2, 0.68), V(0.15, 0.32, 0.14), 25, 0.5)
    m.box(top + V(0, 3.72, 0.6), V(0.42, 0.5, 0.25), 25, 0.5)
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
        fy = lift + fall * (0.45 + 0.25 * d)
        feet.append((V(fx + 0.3 * fall, fy, z + 0.19 * d), None))
        hands.append(V(x - 0.85 + 1.1 * fall, hand_y + 1.2 * fall, z + 0.17 * d))
    return pose(m, t, spec, V(x, 0, z), yaw, lean=lerp(lean, -1.5, fall), bob=-1.0 * fall,
                feet=feet, hands=hands, expression=expr or ("surprised" if fall > 0 else None), id=id)


def donkey(m, t, p, yaw, head=0.0, ears=0.0, k=22, c=0.75, y0=0.0, collar=False):
    """Cartoon donkey, ~2.7 tall at the ears. head = nod (down positive)."""
    A = rot(yaw)
    f = lambda x, y, z: p + A @ V(x, y0 + y, z)
    m.ball(f(0, 1.75, 0), (0.62, 0.78, 1.15), k, c, A, 12, 8)
    m.ball(f(0, 1.95, 0.95), (0.42, 0.5, 0.5), k, c, A, 10, 7)  # chest
    neck_a, neck_b = f(0, 2.1, 1.05), f(0, 2.75 - 0.9 * head, 1.45 + 0.35 * head)
    m.rod(neck_a, neck_b, 0.3, k, c, 10)
    if collar:  # Haru's gold collar, worn around the donkey's neck
        dn = unit(neck_b - neck_a)
        m.shape(lerp(neck_a, neck_b, 0.3) - dn * 0.1, [0.4, 0.47, 0.47, 0.4], [0.0, 0.0, 0.2, 0.2], 48, 0, align(dn), 16)
    hd = neck_b
    muzzle = hd + A @ V(0, -0.15 - 0.25 * head, 0.62)
    m.ball(hd + A @ V(0, 0.05, 0.25), (0.34, 0.36, 0.5), k, c * 0.9, A, 10, 7)
    m.ball(muzzle, (0.26, 0.24, 0.3), 42, 0, A, 8, 6)
    for d in (-1, 1):
        base = hd + A @ V(0.2 * d, 0.3, -0.05)
        m.rod(base, base + A @ V(0.28 * d, 0.85 - 0.5 * ears, -0.15 - 0.2 * ears), 0.1, k, c, 7)
        m.ball(hd + A @ V(0.29 * d, 0.17, 0.4), 0.13, 42, 0, A, 8, 6)  # eye white
        m.ball(hd + A @ V(0.38 * d, 0.17, 0.44), 0.065, 45, 0, A, 6, 4)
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
    return 6.5 + 1.25 * i


def draw_crew(m, t, sx, n, specs, fall_t0=None, phase_speed=1.7, back=-0.8, thin=False, z_wob=0.5):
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
    """Wet sand holds its shape: wide base, four corner towers, walls, a keep, battlements and a gate."""
    m.box(p + V(0, 0.45, 0), V(5.0, 0.9, 5.0), 24, 0)
    for sx_ in (-1, 1):
        for sz in (-1, 1):
            tc = p + V(2.0 * sx_, 0, 2.0 * sz)
            m.box(tc + V(0, 1.7, 0), V(1.1, 1.6, 1.1), 24, 0)
            for cx_ in (-1, 1):
                for cz in (-1, 1):
                    m.box(tc + V(0.4 * cx_, 2.7, 0.4 * cz), V(0.3, 0.45, 0.3), 24, 0)
    for k_ in (-1, 1):
        m.box(p + V(0, 1.55, 2.0 * k_), V(2.9, 1.0, 0.35), 24, 0)
        m.box(p + V(2.0 * k_, 1.55, 0), V(0.35, 1.0, 2.9), 24, 0)
        for i in (-1, 0, 1):
            m.box(p + V(i * 1.0, 2.2, 2.0 * k_), V(0.4, 0.4, 0.35), 24, 0)
            m.box(p + V(2.0 * k_, 2.2, i * 1.0), V(0.35, 0.4, 0.4), 24, 0)
    m.box(p + V(0, 2.4, 0), V(2.0, 2.8, 2.0), 24, 0)
    for cx_ in (-1, 1):
        for cz in (-1, 1):
            m.box(p + V(0.7 * cx_, 4.0, 0.7 * cz), V(0.42, 0.5, 0.42), 24, 0)
    m.box(p + V(0, 1.45, 2.22), V(0.9, 1.1, 0.12), 45, 0)  # the gate
    flag(m, p + V(0, 3.8, 0), 0.9)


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
            stream(m, mouth, t, pouring)
        wet(m, a=(mx, mz, 0.5 + 1.2 * sm(0.4, 2.2, t)))
        mood = 1 if t >= T_GASP else 0
        crowd(m, t, 34, -15, 15, -3, -13, 0.0, mood, 3)
        for i, (x, z) in enumerate([(-4.2, -1.8), (3.6, -2.4), (-1.2, -3.2)]):
            man(m, t, CROWD[i], V(x, 0, z), 0.0, expression="surprised" if mood else "neutral",
                hands=[V(x - 0.45, 3.1, z + 0.4), V(x + 0.45, 3.1, z + 0.4)] if mood else None)

    elif s == "drink":
        mx, mz = 1.02, 5.15
        wet(m, a=(mx, mz, 1.7 * (1 - sm(4.9, 6.3, t)) + 0.001))
        man(m, t, tamu, V(-0.3, 0, 3.6), 0.2, nod=0.25, expression="neutral",
            hands=[V(-0.9, 1.4, 4.0), V(0.5, 1.8, 4.6)])
        d = unit(V(0.4, -0.9, 0.2))
        jug(m, V(0.6, 2.0, 4.6) - d * 0.3, d)
        crowd(m, t, 12, -10, 10, -2, -9, 0.0, 1, 5)

    elif s == "lick":
        d = unit(V(-1.0, 0.35, 0.0))
        mouth = V(0.75, 2.6, 4.6)
        base = mouth - d * 1.28
        jug(m, base, d)
        man(m, t, tamu, V(0, 0, 4.0), 0.0, nod=-0.05 + 0.05 * sin(t * 9), expression="squint" if t < 7.3 else "smile",
            hands=[V(-0.7, 1.5, 4.3), base + d * 0.45])
        m.ball(mouth + V(-0.1, -0.12 + 0.05 * sin(t * 12), 0.0), (0.2, 0.08, 0.1), 32, 0, eye3_(), 7, 5)
        crowd(m, t, 12, -10, 10, -2, -9, 0.0, 2, 6)

    # ---------------- 2. stakes and doubt
    elif s == "stakes":
        sledge(m, 0.0)
        crowd(m, t, 16, -22, -6, 1, 8, 0.9, 0, 9)
        man(m, t, tamu, V(-5.0, 0, 5.5), 0.5, nod=0.1, expression="determined")
        sad_ = sm(11.2, 11.7, t)
        hop = 0.09 * abs(sin(t * 3.1)) * (1 - sad_)
        donkey(m, t, V(7.5, 0, 4.5), -2.2 + 0.35 * sin(t * 1.3) * (1 - sad_),
               head=lerp(0.25 + 0.45 * max(0.0, sin(t * 1.9)), 0.75, sad_),
               ears=lerp(0.9 * sin(t * 3.7) ** 2, 1.0, sad_), y0=hop)

    elif s == "dinner":  # "or nobody got dinner": Haru and the workers with empty bowls, the donkey droops
        donkey(m, t, V(1.2, 0, -1.8), -pi / 2, head=0.8, ears=1.0)
        big_haru(m, t, V(0.0, 0, 4.0), 0.0, nod=0.25, expression="sad",
                 hands=[V(-0.75, 1.55 + 0.05 * sin(t * 6), 4.95), V(0.75, 1.55 + 0.05 * sin(t * 6 + 1), 4.95)])
        for i, (x, z) in enumerate([(-2.2, 2.8), (2.2, 2.8)]):
            bz = V(x, 1.75, z + 0.75)
            man(m, t, CROWD[i], V(x, 0, z), 0.15 * (1 if x < 0 else -1), nod=0.3, expression="sad",
                hands=[bz + V(-0.45, -0.05, 0.0), bz + V(0.45, -0.05, 0.0)])
            m.shape(bz - V(0, 0.2, 0), [0.01, 0.3, 0.48, 0.55], [0.0, 0.06, 0.24, 0.4], 42, 0, np.eye(3), 16)  # an empty bowl
        crowd(m, t, 14, -12, 12, -4, -10, 0.0, 1, 23)

    elif s == "laugh":  # the crowd laughs at Tamu: faces to camera, pointing, shaking
        man(m, t, tamu, V(0.0, 0, 5.6), 0.0, nod=0.2, expression="sad")
        for i, (x, z) in enumerate([(-2.6, 3.0), (2.6, 3.0), (-1.3, 1.6), (1.3, 1.6)]):
            sh = sin(t * 17 + 1.7 * i)
            side = -1 if x > 0 else 1
            point = V(0.0, 2.6, 5.6)
            sh_ = V(x + 0.5 * side, 2.3, z + 0.2)
            man(m, t, CROWD[i % 3], V(x, 0, z), 0.35 * side, lean=-0.25, nod=0.12 + 0.12 * sh, bob=0.06 * abs(sh),
                expression="squint", hands=[V(x - 0.5 * side, 1.5, z + 0.35), lerp(sh_, point, 0.45) + up * 0.15 * sh])
        crowd(m, t, 20, -12, 12, -4, -10, 0.0, 1, 11)

    elif s == "reed":
        stir = 0.7 * sin(t * 6.0)
        reed_tip = V(1.1 + stir, 0.1, 6.9 + 0.7 * cos(t * 6.0))
        wet(m, a=(1.1, 6.9, 0.9 + 0.5 * sin(t * 2.0) ** 2))
        hand = V(0.7 + 0.35 * sin(t * 6.0), 1.5, 5.6)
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
        if gone and u < 1:
            m.shape(lerp(a0, b0, u) + up * 1.6 * sin(pi * u),
                    [0.62, 0.72, 0.72, 0.62], [0.0, 0.0, 0.16, 0.16], 48, 0, roll(t * 14), 16)
        jolt = sat((t - T_HIT) / 1.2)
        shake = 0.35 * sin((t - T_HIT) * 16) * (1 - jolt) if t > T_HIT else 0.0
        donkey(m, t, pd, -pi / 2 + shake * 0.4, head=0.9 * sin(pi * min(1.0, jolt * 1.3)) * (1 if jolt < 0.77 else 0) + 0.2 * jolt,
               ears=sm(T_HIT, T_HIT + 0.15, t), y0=0.6 * sin(pi * min(1.0, jolt * 1.6)) * (1 if jolt < 0.62 else 0),
               collar=gone and u >= 1)
        if T_HIT < t < T_HIT + 0.6:  # impact dust ring
            m.air.smoke(V(hx + 2.65, 2.4, 3.6), t, r=0.7 * sin(pi * sat((t - T_HIT) / 0.6)))
        crowd(m, t, 30, -14, 14, -2, -13, 0.0, 0, 13)

    # ---------------- 4. the dry attempt
    elif s in ("pull", "flag", "snap", "stuck"):
        sx = dry_sledge_x(t)
        dig = sm(30.5, 32.0, t)
        sledge(m, sx, dip=0.05 * dig)
        r = mound_r(t)
        mound_c = V(sx + 4.4 + 0.2 * r, 0.0, 0.0)
        if r > 0.02:
            m.ball(mound_c + V(0, 0.05, 0), (1.05 * r, 0.8 * r, 1.0 * r), 24, 0, eye3_(), 14, 8)
        snap_t = T_SNAP if t < T_SNAP + 4 else None
        n = 10
        hook, h0, hl = draw_crew(m, t, 0.0, n, CROWD, fall_t0=T_SNAP + 1.2)
        hand_end = V(crew_x(n - 1) - 0.85, 1.2, 0.0)
        xb = 3.3
        Pm = lambda x_: lerp(hook, hand_end, (x_ - hook[0]) / (hand_end[0] - hook[0]))
        if t < T_SNAP - 1.4:  # taut, thick braided rope from the statue to the last hand
            braid(m, hook, hand_end, 0.17, sag=0.35 - 0.2 * sm(27.9, 30.0, t))
        elif t < T_SNAP:  # the rope frays: the thick middle thins into strands that part one by one
            fr = sat((t - (T_SNAP - 1.4)) / 1.4)
            braid(m, hook, Pm(xb - 0.6), 0.17)
            braid(m, Pm(xb + 0.6), hand_end, 0.17)
            for j in range(6):
                if fr < 0.4 + 0.1 * j:
                    off = V(0.0, 0.12 * sin(j * 1.9), 0.12 * cos(j * 1.9)) * (1 + 3 * fr)
                    a_ = Pm(xb - 0.6) + off
                    b_ = Pm(xb + 0.6) + off * 1.4 + up * 0.04 * sin(t * 30 + j)
                    mid_ = lerp(a_, b_, 0.5) + off * 0.6 - up * 0.06
                    m.rod(a_, mid_, 0.035, 31 if j % 2 else 44, 0, 5)
                    m.rod(mid_, b_, 0.035, 31 if j % 2 else 44, 0, 5)
        else:  # snapped: both frayed ends whip back, a puff of dust at the break
            drop = sm(T_SNAP, T_SNAP + 1.0, t)
            kick = sin(pi * sat((t - T_SNAP) / 0.5))
            tip_a = lerp(Pm(xb - 0.6), V(hook[0] + 1.2, 0.25, 0.0), drop) + V(-0.8 * kick, 0.6 * kick, 0.0)
            tip_b = lerp(Pm(xb + 0.6), V(xb + 4.0, 0.3, 0.4), drop) + up * 1.4 * sin(pi * drop) + V(1.0 * kick, 0.0, 0.0)
            braid(m, hook, tip_a, 0.17)
            braid(m, hand_end, tip_b, 0.17)
            frays(m, tip_a, V(1.0, 0.3, 0.0), t)
            frays(m, tip_b, V(-1.0, 0.3, 0.0), t)
            if t < T_SNAP + 1.4:
                ss_ = sat((t - T_SNAP) / 1.0)
                for j in range(8):  # a burst of sand at the break
                    dv = V(cos(j * 0.79), 0.6 + 0.4 * hash01(j, 3), sin(j * 0.79))
                    m.ball(Pm(xb) + dv * 1.4 * ss_ - up * 1.2 * ss_ * ss_, 0.16 * (1 - ss_) + 0.02, 24, 0, eye3_(), 6, 4)
        crowd(m, t, 60, 3.0, 19.0, -3.5, -12.0, -pi / 2, 1 if t >= T_SNAP else 0, 21)
        big_haru(m, t, V(12.5, 0, -4.8), 2.4, collar=False, nod=0.1,
                 hands=[V(11.5, 2.9 + 0.3 * sin(t * 9), -4.6), V(13.5, 2.9 + 0.3 * sin(t * 9 + 1), -4.6)],
                 expression="determined" if t < T_SNAP else "surprised")
        # donkey
        if t < 34.4:
            donkey(m, t, V(8.5, 0, -7.5), -2.3, head=0.3)
        else:
            u = sm(34.4, 35.4, t)
            top = 0.8 * r + 0.0
            p = lerp(V(8.5, 0, -7.5), V(mound_c[0] + 2.2, 0.0, -4.3), u)
            plant = sm(35.5, 35.9, t)
            leave = sm(T_SNAP + 0.3, T_SNAP + 3.0, t)
            p = lerp(p, V(16.0, 0.0, -9.0), leave)
            donkey(m, t, V(p[0], 0, p[2]), -2.3 + 0.9 * u, head=0.7 * (1 - sm(35.9, 36.4, t)) + 0.2,
                   ears=sm(36.4, 37.0, t), y0=p[1])
            flag(m, V(mound_c[0] + 0.0, top + 0.1 - 0.05 * (1 - plant), 0.5), 1.5 - 0.4 * (1 - plant),
                 0.1 * (1 - plant))

    # ---------------- 5. the wet attempt
    elif s in ("glide", "glide2"):
        go = sm(44.6, 49.0, t)
        sx = -40.0 + 22.0 * go
        sledge(m, sx)
        wet(m, s=(-60.0, 20.0, 6.0))  # the wet road: dark sand under the whole track
        nf, nb = 8, 30
        hook = V(sx + 1.6, 3.0, 0.0)
        x0 = sx + 5.0
        last = x0 + 1.2 * (nf - 1) + 1.0 * nb
        for i in range(nf):
            x = x0 + 1.2 * i
            z = 0.35 * (1 if i % 2 else -1)
            hy = lerp(2.5, 1.4, (x - hook[0]) / max(1.0, last - hook[0]))
            spec = tamu if i == 0 else CROWD[i % 3]
            hauler(m, t, spec, x, z, hy, -0.35, t * 2.1 * go + hash01(i), 0.0, "smile")
        for i in range(nb):  # the rest of the hundred friends, a long line down the road
            x = x0 + 1.2 * (nf - 1) + 1.0 * (i + 1)
            blob(m, V(x, 0, 0.3 * (1 if i % 2 else -1)), -pi / 2, 0.1 + 0.4 * hash01(i, 5), 0, t * 1.3 * go + t * 0.2, i)
        rope(m, hook, V(last, 1.4, 0.0), 0.08, 32)  # a thin red rope: wet sand needs half the pull
        for px in (-27.0, -19.0):  # two friends keep pouring water onto the road ahead
            P = V(px, 0, -2.6)
            dj = unit(V(0.45, -0.9, 0.35))
            hand = P + V(1.05, 2.15, 0.8)
            mouth = jug(m, hand - dj * 0.45, dj)
            man(m, t, CROWD[int(px) % 3], P, 0.0, nod=0.18, hands=[P + V(-0.6, 1.5, 0.4), hand], expression="smile")
            stream(m, mouth, t)
        for k_ in range(-12, 6):  # far marker posts
            px_ = k_ * 6.0
            m.rod(V(px_, 0.0, -4.8), V(px_, 2.6, -4.8), 0.13, 44, 0.3, 6)
            m.box(V(px_ + 0.35, 2.4, -4.8), V(0.7, 0.45, 0.06), 32, 0)
        for k_ in range(-14, 2):  # short near posts: they stream past the camera
            px_ = k_ * 3.5
            m.rod(V(px_, 0.0, 7.0), V(px_, 1.3, 7.0), 0.12, 44, 0.3, 6)
        crowd(m, t, 22, sx + 6, sx + 30, -6, -10, -pi / 2, 2, 15)

    # ---------------- 6. the science, shown literally (dry wave, wet sandcastle, lab bars, soup)
    elif s == "dry":
        g = sm(48.7, 51.4, t)
        sx = -0.6 + 1.4 * g
        nose = small_sledge(m, sx)
        px_ = nose[0] + 0.6 + 0.5 * g
        gg_ = 0.3 + 0.7 * g  # dry sand piles up into a wave that curls over in front of the sledge
        R_ = 1.05 * gg_
        cx_, cy_ = px_ + 0.9, 0.25 + 1.35 * gg_
        m.ball(V(px_ + 0.5, 0.35, 0.0), (0.9 + 0.4 * g, 0.45 * gg_ + 0.2, 2.2), 24, 0, eye3_(), 12, 6)
        m.box(V(cx_ - 0.75 * R_, 0.5 * cy_, 0.0), V(0.6 * gg_ + 0.2, cy_, 4.2), 24, 0)
        for j in range(11):
            a_ = pi * (1.05 - 1.25 * j / 10)
            rr = (0.5 - 0.03 * j) * gg_ + 0.08
            m.ball(V(cx_ + R_ * cos(a_), cy_ + R_ * sin(a_), 0.0), (rr, rr, 2.1), 24, 0, eye3_(), 10, 7)
        lip = V(cx_ + R_ * cos(-0.2 * pi), cy_ + R_ * sin(-0.2 * pi), 0.0)
        for j in range(6):  # spray off the lip
            ph = (t * 1.6 + j / 6) % 1.0
            m.ball(lip + V(0.6 * ph, 0.5 * sin(pi * ph) - 0.6 * ph * ph, 1.6 * (hash01(j) - 0.5) * 2), 0.11 * g, 24, 0,
                   eye3_(), 6, 4)

    elif s == "wetg":
        wet(m, s=(-30.0, 30.0, 6.0), g=0.9)
        g = sm(51.7, 54.0, t)
        small_sledge(m, -0.6 + 1.4 * g)
        sandcastle(m, V(5.2, -4.6 * (1 - sm(51.7, 52.7, t)), 2.6), 0.9)
        man(m, t, tamu, V(7.0, 0, 6.5), -0.5, expression="smile")

    elif s == "lab":
        grow = sm(54.6, 55.6, t)
        drop = sm(56.86, 57.3, t)
        wet(m, s=(4.8, 40.0, 9.0))
        lx_d, lx_w = 1.6, 7.9
        hk_d = small_sledge(m, lx_d)
        hk_w = small_sledge(m, lx_w)
        for yy in (2.3, 4.4):  # two gauge lines in front of the bars: the full pull, and exactly half of it
            m.box(V(4.75, yy, 4.6), V(11.0, 0.22, 0.22), 35, 0)
            for tx in (-0.5, 10.0):
                m.box(V(tx, yy / 2, 4.6), V(0.18, yy, 0.18), 35, 0)
        for lx, hk, col, hh in ((lx_d, hk_d, 32, 4.2 * grow), (lx_w, hk_w, 49, 4.2 * grow * (1 - 0.5 * drop))):
            m.box(V(lx, 0.1, 3.5), V(2.4, 0.2, 2.4), 48, 0)
            m.box(V(lx, 0.2 + hh / 2, 3.5), V(1.8, max(0.02, hh), 1.8), col, 0.2)
            rope(m, hk, V(lx, 0.3 + hh, 3.5), 0.09, 31)
        man(m, t, bek, V(4.75, 0, 8.5), 0.0, expression="surprised" if t > 56.9 else "smile")

    elif s == "soup":
        rise = sm(58.4, 60.2, t)
        wet(m, s=(-30.0, 40.0, 9.0), g=1.0)
        pc = V(8.6, 0.0, 0.0)  # a big cooking pot of teal soup, the statue sledge sinking into it
        m.shape(pc, [0.01, 3.6, 4.3, 4.5, 4.2, 4.6], [0.0, 0.1, 0.9, 1.5, 1.62, 1.75], 42, 0, np.eye(3), 20)
        m.shape(pc + V(0, 1.55, 0), [0.01, 4.15], [0.0, 0.0], 49, 0.5, np.eye(3), 20)
        for bx, bz in ((-1.5, 1.4), (1.7, -1.0), (0.5, 2.0)):
            m.ball(pc + V(bx + 0.2 * sin(t * 5 + bx), 1.6 + 0.12 * abs(sin(t * 4 + bz)), bz), 0.22, 49, 0.3, eye3_(), 8, 5)
        small_sledge(m, 8.6, sink=1.3 * rise, tilt=0.35 * rise, y0=1.7)
        m.air.smoke(V(8.6, 2.2, 1.6), t, r=0.8 * rise)
        man(m, t, tamu, V(6.0, 0, 5.8), 0.6, expression="sad")
        bk = V(11.2, 0, 5.8)
        man(m, t, bek, bk, -0.6, expression="smile", hands=[V(10.3, 1.8, 6.1), V(11.8, 2.6, 6.2)])
        m.rod(V(10.3, 1.8, 6.1), V(9.6, 2.6, 3.0), 0.09, 44, 0.5, 6)  # the big spoon
        m.ball(V(9.4, 2.55, 2.8), (0.38, 0.12, 0.3), 44, 0.5, eye3_(), 8, 5)

    # ---------------- 7. the end
    elif s == "bowl":
        bl = 0.35 * sm(61.3, 62.8, t)
        man(m, t, bek, V(0.0, 0, 4.2), 0.0, expression="neutral" if t < 62.4 else "smile", nod=0.1 * sm(61.3, 62.8, t),
            hands=[V(-0.5, 1.7 + bl, 5.2), V(0.5, 1.7 + bl, 5.2)])
        m.shape(V(0.0, 1.55 + bl, 5.45), [0.01, 0.3, 0.48, 0.55], [0.0, 0.06, 0.24, 0.4], 42, 0, np.eye(3), 16)
        m.shape(V(0.0, 1.93 + bl, 5.45), [0.01, 0.5], [0.0, 0.0], 49, 0.5, np.eye(3), 16)
        m.air.smoke(V(0.5, 2.0 + bl, 5.5), t, r=0.2)
        man(m, t, tamu, V(-5.2, 0, 2.0), 0.5, expression="smile")
        crowd(m, t, 10, -12, 12, -2, -9, 0.0, 2, 17)

    elif s in ("end", "drink2"):
        walk_u = (t - T_END) / (LENGTH - T_END)
        hx = lerp(-0.9, 0.0, sat(walk_u))
        d = unit(V(1.0, 0.25, 0.0))
        jug_hand = V(hx + 0.9, 1.5, 4.6)
        big_haru(m, t, V(hx, 0, 4.0), -0.5, collar=False, lean=0.05, nod=0.2, expression="sad",
                 hands=[V(hx - 0.9, 1.4, 4.1), jug_hand])
        jug(m, jug_hand + V(0.0, -0.2, 0.2) - d * 0.3, d)
        dr = sm(T_DRINK2 + 0.2, T_DRINK2 + 0.8, t)
        pd = V(hx + 3.9, 0, 4.8)
        donkey(m, t, pd, -pi / 2, head=0.15 + 0.85 * dr, ears=0.0, collar=True)
        man(m, t, tamu, V(hx - 5.5, 0, 3.5), 0.6, expression="smile")


# ---------------------------------------------------------------- camera
def shot(name, start, keys, light="noon", where=((0, 0, 0), 24), sd=0.3):
    return Shot(name, start, keys, light=light, shadow=where, sd=sd)


def glide_keys():
    return []

SHOTS = [
    shot("pour", 0.0, [(0.0, (3.0, 3.4, 13.5), (0.9, 1.3, 4.9), 42),
                       (2.0, (2.8, 3.2, 12.5), (0.8, 1.2, 4.8), 40),
                       (2.9, (3.4, 3.2, 13.0), (0.6, 1.8, 2.0), 44),
                       (4.6, (4.0, 4.4, 16.0), (0.0, 2.2, -1.0), 46)], where=((0, 0, 0), 22)),
    shot("drink", T_DRINK, [(T_DRINK, (3.4, 3.8, 12.5), (0.9, 0.8, 5.0), 40),
                            (T_LICK, (3.0, 3.5, 11.5), (0.9, 0.8, 5.0), 38)], where=((0, 0, 4), 14)),
    shot("lick", T_LICK, [(T_LICK, (1.2, 3.0, 9.4), (0.5, 2.7, 4.4), 36),
                          (T_STAKES, (1.0, 2.9, 8.6), (0.5, 2.7, 4.4), 32)], where=((0, 0, 4), 14)),
    shot("stakes", T_STAKES, [(T_STAKES, (-4.0, 3.2, 14.5), (0.0, 3.4, 0.0), 44),
                              (9.8, (-2.5, 3.2, 13.5), (0.5, 3.4, 0.0), 42),
                              (10.25, (6.0, 3.0, 14.0), (96.0, 9.0, -26.0), 46),
                              (11.15, (9.0, 3.0, 14.0), (96.0, 9.0, -26.0), 46)], light="dusk", where=((0, 0, 4), 34)),
    shot("dinner", 11.15, [(11.15, (0.0, 3.0, 15.0), (0.0, 2.2, 3.5), 46),
                           (T_LAUGH, (0.0, 2.9, 14.0), (0.0, 2.2, 3.5), 44)], light="dusk", where=((0, 0, 3), 18)),
    shot("laugh", T_LAUGH, [(T_LAUGH, (0.0, 3.0, 16.5), (0.0, 2.4, 3.5), 44),
                            (T_REED, (0.0, 2.9, 15.5), (0.0, 2.4, 3.5), 42)], where=((0, 0, 4), 22)),
    shot("reed", T_REED, [(T_REED, (0.9, 2.5, 13.5), (0.9, 1.4, 5.2), 40),
                          (T_HARU, (1.0, 2.3, 12.5), (1.0, 1.2, 5.4), 38)], where=((0, 0, 4), 18)),
    shot("haru", T_HARU, [(T_HARU, (0.0, 1.4, 12.0), (0.0, 3.1, 4.0), 44),
                          (21.4, (0.0, 1.6, 11.0), (0.2, 3.1, 4.0), 42),
                          (22.2, (-3.0, 3.6, 17.0), (1.0, 2.6, 0.0), 48),
                          (T_FLEX, (-2.0, 3.4, 16.0), (0.5, 2.6, 0.0), 48)], where=((0, 0, 0), 24)),
    shot("flex", T_FLEX, [(T_FLEX, (1.1, 3.0, 17.0), (1.1, 2.4, 3.8), 50),
                          (27.2, (1.2, 2.9, 16.0), (1.2, 2.4, 3.8), 48),
                          (27.5, (3.0, 3.0, 12.5), (2.6, 2.2, 3.6), 40),
                          (T_PULLC, (3.0, 3.0, 12.0), (2.6, 2.2, 3.6), 38)], where=((1, 0, 2), 22)),
    shot("pull", T_PULLC, [(T_PULLC, (20.0, 4.5, 18.0), (5.0, 2.2, 0.0), 50),
                          (T_FLAG, (12.0, 3.0, 16.0), (4.0, 2.2, 0.0), 46)], where=((8, 0, 2), 26)),
    shot("flag", T_FLAG, [(T_FLAG, (13.0, 3.6, 13.5), (5.2, 2.0, 0.3), 40),
                          (36.0, (8.0, 3.2, 12.0), (4.0, 2.4, 0.0), 38),
                          (T_SNAP, (4.6, 2.9, 9.5), (3.3, 2.8, 0.0), 36)], where=((6, 0, 2), 18)),
    shot("snap", T_SNAP, [(T_SNAP, (4.6, 2.9, 9.5), (3.3, 2.8, 0.0), 36),
                          (38.6, (7.0, 2.8, 10.0), (4.5, 2.2, 0.0), 40),
                          (T_STUCK, (14.0, 2.8, 12.0), (7.0, 1.2, 0.0), 48)], where=((8, 0, 2), 26)),
    shot("stuck", T_STUCK, [(T_STUCK, (12.0, 3.0, 11.0), (3.0, 2.0, 0.0), 42),
                            (T_GLIDE, (11.0, 3.0, 10.0), (2.5, 2.2, 0.0), 38)], where=((4, 0, 2), 20)),
    shot("glide", T_GLIDE, [(T_GLIDE, (-47.5, 9.0, 6.5), (-30.0, 0.8, 0.0), 46),
                            (T_GLIDE2, (-46.5, 8.8, 6.2), (-29.0, 0.8, 0.0), 46)], where=((-32, 0, 0), 36)),
    shot("glide2", T_GLIDE2, [(T_GLIDE2, (-31.5, 2.8, 18.0), (-31.5, 2.4, 0.0), 48),
                              (T_DRY, (-20.0, 2.8, 18.0), (-20.0, 2.4, 0.0), 48)], where=((-26, 0, 0), 36)),
    shot("dry", T_DRY, [(T_DRY, (1.8, 2.4, 13.5), (1.8, 1.5, 0.0), 46),
                        (T_WETG, (2.4, 2.3, 12.5), (2.4, 1.5, 0.0), 44)], where=((1, 0, 0), 14)),
    shot("wetg", T_WETG, [(T_WETG, (4.0, 3.4, 26.0), (4.0, 1.8, 3.0), 50),
                          (T_LAB, (4.0, 3.2, 24.0), (4.0, 1.8, 3.0), 48)], where=((3, 0, 0), 16)),
    shot("lab", T_LAB, [(T_LAB, (4.75, 4.6, 29.0), (4.75, 2.4, 0.0), 52),
                        (T_SOUPC, (4.75, 4.4, 26.0), (4.75, 2.4, 0.0), 50)], where=((4.75, 0, 0), 24)),
    shot("soup", T_SOUPC, [(T_SOUPC, (8.6, 4.0, 24.0), (8.6, 1.6, 0.0), 48),
                          (T_BOWL, (8.6, 3.6, 21.0), (8.6, 1.7, 0.0), 44)], where=((8, 0, 0), 18)),
    shot("bowl", T_BOWL, [(T_BOWL, (0.0, 2.5, 11.5), (0.0, 2.2, 5.0), 40),
                          (T_END, (0.0, 2.4, 10.0), (0.0, 2.2, 5.0), 38)], where=((0, 0, 4), 18)),
    shot("end", T_END, [(T_END, (1.6, 2.6, 21.0), (1.6, 2.0, 4.0), 44),
                        (T_DRINK2, (1.7, 2.6, 19.8), (1.7, 2.0, 4.0), 44)], light="dusk", where=((0, 0, 4), 24)),
    shot("drink2", T_DRINK2, [(T_DRINK2, (1.8, 2.4, 19.5), (1.8, 1.7, 4.4), 44),
                              (67.4, (1.8, 2.4, 19.0), (1.8, 1.7, 4.4), 44)], light="dusk", where=((0, 0, 4), 24)),
    shot("loop", 67.4, [(67.4, (3.0, 3.4, 13.5), (0.9, 1.3, 4.9), 42),
                        (LENGTH, (3.0, 3.4, 13.5), (0.9, 1.3, 4.9), 42)], where=((0, 0, 0), 22)),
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
