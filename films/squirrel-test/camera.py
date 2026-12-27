"""Step 5: the camera is the animal's head. On top of the path: quick looks, the bob of each stride, the crouch and push of the leap,
the hit of the landing, a living tremble. Baked three times per frame so the shutter blurs fast moves."""
import math, numpy as np
from world import *
import track, paws
NEAR = None
from bl import drive
T3 = ((np.arange(track.NF)[:, None] + np.array([-.25, 0, .25])) / track.FPS).ravel(); F3 = T3 * track.FPS
# quick looks: (time, turn left +, look up +) in degrees; a squirrel's head jumps between fixed looks, it does not pan
LOOKS = [(0, 0, 0), (.34, 0, 0), (.42, 24, 5), (.80, 24, 5), (.87, -15, -38), (1.18, -15, -38), (1.26, 3, -16), (1.52, 3, -16), (1.62, 0, 0),
         (3.05, 0, 0), (3.12, -13, 2), (3.36, -13, 2), (3.44, 0, 0), (4.64, 0, 0), (4.71, 8, -9), (4.84, 8, -9), (4.90, -6, -11), (5.00, -6, -11), (5.06, 0, 0), (5.80, 0, 0), (5.87, 26, 9), (6.02, 26, 9), (6.09, -15, 5), (6.20, -15, 5), (6.28, -10, 0), (6.39, -10, 0), (6.47, -1.5, 0), (6.95, -1.5, 0), (7.15, 0, 0), (8.1, 0, 0)]                                          # no more quick looks once it holds the nut
WIDE = 0.                                    # degrees the head looks lower during the run, so that the hands do not sit at the very bottom (set in build.py: 5 for 9:16, 10 for 16:9, which is less tall)
FULL = False                                 # True from Prompt 5 on: breathing, landing shake, late turn, tremble
def mj(x): x = np.clip(x, 0, 1); return x ** 3 * (10 - 15 * x + 6 * x * x)        # smooth eye-jump curve, as in film.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md)
def _keys(t, k): tt = np.array([a[0] for a in LOOKS]); i = np.clip(np.searchsorted(tt, t, "right") - 1, 0, len(tt) - 2); u = mj((t - tt[i]) / (tt[i + 1] - tt[i])); v = np.array([a[k] for a in LOOKS], float); return v[i] * (1 - u) + v[i + 1] * u
def _n(t, seed, f): return vnoise(p3(t * f, seed * 7.31 + 0 * t, 0 * t), seed) * 2 - 1
def tremble(t, seed): return _n(t, seed, 2.3) + .5 * _n(t, seed + 1, 6.1) + .25 * _n(t, seed + 2, 13.)
def running(t): return ss(track.T_RUN - .1, track.T_RUN + .25, t) * (1 - ss(track.T_TIP - .12, track.T_TIP + .05, t))
WIDE2 = 0.                                   # the same from the landing to the hop, for 16:9 only (8, set in build.py): there the hands would sit on the bottom edge
def landed(t): return ss(track.T_LAND, track.T_LAND + .15, t) * (1 - ss(6.36, 6.50, t))
def pose(t):
    """Eye position, frame (n,3,3) with columns right, up, back, and focus distance."""
    t = np.atleast_1d(np.asarray(t, float)); K = 1. if FULL else 0.; e = track.eye(t); late = .085 * K * ss(0, .25, t); g = track.gaze(t - late) + (e - track.eye(t - late)); run = running(t); hop = ss(6.0, 6.2, t) * (1 - ss(6.8, 6.95, t))
    st = 2 * np.pi * (t - 2.44) / .36; bob = run * .0075 * np.sin(2 * st) + hop * .004 * np.sin(2 * np.pi * (t - 6.14) / .39 * 1.)                     # two footfalls per stride
    crouch = -.007 * ss(track.T_TIP - .05, track.T_JUMP - .04, t) * (1 - ss(track.T_JUMP - .04, track.T_JUMP + .05, t)); dl = np.clip(t - track.T_LAND, 0, None); hit = (t >= track.T_LAND) * np.exp(-dl / .085) * np.cos(2 * np.pi * 8.5 * dl)
    still = (1 - run) * (1 - hop) * (1 - ss(track.T_JUMP - .05, track.T_JUMP, t) * (1 - ss(track.T_LAND, track.T_LAND + .3, t))); breath = K * still * .0018 * np.sin(2 * np.pi * .95 * t)
    e = e + Z * (bob + crouch + breath - (.006 + .008 * K) * hit)[:, None] + K * p3(tremble(t, 3), tremble(t, 5), tremble(t, 7)) * .0006
    d = unit(g - e); yaw = np.radians(_keys(t, 1)) + run * np.radians(1.6) * np.sin(st) + K * np.radians(.45) * tremble(t, 11) + K * np.radians(1.2) * hit * np.sin(2 * np.pi * 8 * dl); pit = np.radians(_keys(t, 2)) - run * np.radians(1.3) * np.sin(2 * st + .6) - K * np.radians(4.5) * hit * (dl < .5) + K * np.radians(.4) * tremble(t, 13) + K * still * np.radians(.25) * np.sin(2 * np.pi * .95 * t + 1.)
    v = (track.eye(t + .03) - track.eye(t - .03)) / .06; lat = v[:, 1] - d[:, 1] * (v * d).sum(1); roll = run * np.radians(2.4) * np.sin(st + .9) + np.radians(5.) * np.clip(lat, -1, 1) + K * np.radians(2.5) * hit * (dl < .5) + K * np.radians(.5) * tremble(t, 17)
    r0 = unit(np.cross(d, Z)); u0 = np.cross(r0, d); d = unit(d * (np.cos(yaw) * np.cos(pit))[:, None] - r0 * (np.sin(yaw) * np.cos(pit))[:, None] + u0 * np.sin(pit)[:, None])
    r = unit(np.cross(d, Z)); u = np.cross(r, d); r2 = r * np.cos(roll)[:, None] + u * np.sin(roll)[:, None]; u2 = np.cross(r2, d); return e, np.stack([r2, u2, -d], 2), np.interp(t, T3, NEAR) if FULL else track.focus(t)        # Prompt 5: the paws and what they touch stay sharp, the wood goes soft
def bake(cam, full=False):
    global FULL, NEAR; FULL = full; NEAR = paws.near() if full else None; e, M, _ = pose(T3); a = (np.radians(WIDE) * running(T3) + np.radians(WIDE2) * landed(T3))[:, None]; u, b = M[:, :, 1], M[:, :, 2]; drive(cam, F3, e, np.stack([M[:, :, 0], u * np.cos(a) - b * np.sin(a), b * np.cos(a) + u * np.sin(a)], 2))
def shutter(t):
    """Open part of the frame time. In the run the moss passes 6 cm under the eye at 4 cm a frame: a daylight-short shutter keeps the paws readable. In a quick look the head turns up to 20 degrees a frame: open only while it sweeps 3.5. The landing is as short as the run: the hands reach down, touch and fold within five frames, and they must be seen doing it."""
    s = .34 - .25 * float(ss(track.T_RUN - .1, track.T_RUN + .2, t) * (1 - ss(track.T_TIP - .15, track.T_TIP + .05, t))) - .24 * float(ss(track.T_LAND - .085, track.T_LAND - .06, t) * (1 - ss(track.T_LAND + .09, track.T_LAND + .14, t))); e, M, _ = pose(np.array([t - .17 / track.FPS, t + .17 / track.FPS])); a = math.degrees(math.acos(min(1., float((M[0, :, 2] * M[1, :, 2]).sum()))))
    go = math.degrees(float(np.linalg.norm(e[1] - e[0])) / .085); s = min(s, .34 * 3.5 / max(a, 1e-6), .34 * 1.2 / max(go, 1e-6) + 1. - float(ss(track.T_LAND, track.T_LAND + .12, t))); return max(s, .09)            # hopping over the leaves: the planted paws, 8 cm away, may smear 1.2 degrees
def care(t):
    """How many times the samples we ask for a frame gets: twice for every frame, up to three times where the picture moves far while the shutter is open (quick looks, the leap), so that no frame looks painted. After render.plan of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md)."""
    h = shutter(t) / 2 / track.FPS; e, M, _ = pose(np.array([t - h, t + h])); a = math.degrees(math.acos(min(1., float((M[0, :, 2] * M[1, :, 2]).sum())))); return 2. + float(ss(1.5, 4.5, a + math.degrees(float(np.linalg.norm(e[1] - e[0])) / .085)))
def focus(t): return float(pose(np.array([t]))[2][0])
