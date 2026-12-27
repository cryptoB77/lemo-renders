"""The squirrel's 8 seconds: where the eye is, where it looks, focus. t in seconds; plain version until the camera step."""
import numpy as np
from world import *
FPS, NF = 30, 240
T_OUT, T_RUN, T_TIP, T_JUMP, T_LAND, T_ACORN, T_HOLD = 1.75, 2.25, 4.62, 5.05, 5.62, 6.75, 7.50        # the run ends early: it stops at the tip to look (Prompt 5); T_HOLD: it sits up with the nut in one quick move and holds still
def interp(t, K):
    """Smooth path through keys [(time, value)]."""
    k = np.array([q[0] for q in K], float); v = np.array([q[1] for q in K], float).reshape(len(K), -1); i = np.clip(np.searchsorted(k, t, "right") - 1, 0, len(k) - 2)
    u = ss(0, 1, (np.asarray(t, float) - k[i]) / (k[i + 1] - k[i])); return v[i] + (v[i + 1] - v[i]) * u[..., None]
RISE = .026                                  # in the run the head is carried this much higher: it looks down on its hands, and the arms have room above the moss
def limb_top(s, h=0.): s = np.asarray(s, float); return limb_axis(s) + Z * (limb_r(s) + h)[..., None]
S0, S1 = .62, 2.60
A = limb_top(np.array([S1 + .05]), .058)[0]; B = np.array([LAND[0], LAND[1], G0 + .075]); TF = T_LAND - T_JUMP; V0 = (B - A) / TF + Z * .5 * 9.81 * TF
def eye(t):
    t = np.atleast_1d(np.asarray(t, float))
    hol = interp(t, [(0, (.275, .012, 1.512)), (.55, (.318, .006, 1.520)), (1.1, (.356, -.004, 1.536)), (T_OUT, (.47, 0, 1.530)), (T_RUN, tuple(limb_top(np.array([S0]), .060)[0]))])
    s = S0 + (S1 - S0) * ss(0, 1, (t - T_RUN) / (T_TIP - T_RUN)) ** .9 + .05 * ss(T_TIP, T_JUMP, t); run = limb_top(s, .060 + RISE * ss(T_RUN, T_RUN + .4, t) * (1 - ss(T_TIP - .5, T_TIP - .08, t)) - .012 * ss(T_TIP, T_JUMP - .05, t))
    q = np.clip(t - T_JUMP, 0, TF)[:, None]; fly = A + V0 * q - Z * .5 * 9.81 * q * q
    gr = interp(t, [(T_LAND, tuple(B)), (6.0, (LAND[0] + .05, LAND[1], G0 + .076)), (6.75, (ACORN[0] - .094, ACORN[1] - .006, G0 + .085)), (7.10, (ACORN[0] - .094, ACORN[1] - .004, G0 + .082)), (T_HOLD, (ACORN[0] - .125, ACORN[1], G0 + .112)), (9., (ACORN[0] - .125, ACORN[1], G0 + .112))])
    return np.where((t < T_RUN)[:, None], hol, np.where((t < T_JUMP)[:, None], run, np.where((t < T_LAND)[:, None], fly, gr)))
def turn(t):
    """Sitting up with the nut it turns a little to the right, away from the glare: the sun then falls on its hands from the side (radians, left +)."""
    return -np.radians(38) * ss(7.08, T_HOLD - .04, np.asarray(t, float))
def gaze(t):
    """Point the eye looks at."""
    t = np.atleast_1d(np.asarray(t, float)); e = eye(t); ac = np.array([ACORN[0], ACORN[1], G0 + .012])
    ahead = limb_top(np.clip(e[:, 0] + .9 - .38 * ss(T_RUN, T_RUN + .4, t), 0, 3.6), .0); far = e + [3., .2, -.25]
    x = np.clip((t - T_TIP + .58) / .15, 0, 1); dn = (x ** 3 * (10 - 15 * x + 6 * x * x))[:, None]; out = np.where((t < T_OUT)[:, None], far, ahead * (1 - dn) + (B + [.3, 0, 0]) * dn)          # near the tip the head drops to look at the ground: a quick look of four frames, not a cut
   
    w = ss(T_LAND - .1, 6.3, t)[:, None]; out = out * (1 - w) + ac * w; w2 = ss(7.14, T_HOLD - .04, t)[:, None]; a = turn(t); return out * (1 - w2) + (e + np.stack([.30 * np.cos(a), .30 * np.sin(a), -.085 + 0 * a], 1)) * w2
def focus(t): return np.linalg.norm(gaze(t) - eye(t), axis=1)
