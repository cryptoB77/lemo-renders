"""Bending the forelimb, in plain numpy: shoulder blade, elbow, wrist, fingers; one skin, and a coat that follows its root triangles.
Adapted from pawpose.py of the public squirrel film (MIT, see THIRD-PARTY-NOTICE.md). Ours differs in: finger poses, shorter reach of the shoulder blade,
all times solved at once instead of one by one."""
import numpy as np
from world import unit
UPPER, FORE, PALM = .042, .050, .0150                                                                  # metres: upper arm, forearm, wrist to knuckles
def rotm(ax, a):
    """Turn by a (number or array) about one axis."""
    x, y, z = unit(np.asarray(ax, float)); a = np.asarray(a, float); c, s = np.cos(a), np.sin(a); C = 1 - c
    return np.moveaxis(np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]]), (0, 1), (-2, -1))
def frame(X, Zh):
    """Frames (n,3,3) whose first column is X and whose third is close to Zh."""
    X = unit(np.asarray(X, float)); Y = unit(np.cross(Zh, X)); return np.stack([X, Y, np.cross(X, Y)], -1)
def arc(a, b):
    """Shortest turn that takes unit vector a to unit vector b."""
    c = np.cross(a, b); k = np.linalg.norm(c); return rotm(c / k, np.arctan2(k, a @ b)) if k > 1e-6 else np.eye(3)
def shoulder(S, W, f, u, free):
    """The shoulder blade slides after a paw that reaches far, and swings up and back for one that passes close underneath. free: 0 when both hands hold the nut."""
    q = np.clip((.088 - np.linalg.norm(W - S, axis=-1)) / .058, 0, 1); S = S + (free * q * q * (3 - 2 * q))[:, None] * (u * .022 - f * .028)
    d = W - S; L = np.linalg.norm(d, axis=-1, keepdims=True); return S + d / (L + 1e-9) * .018 * (1 - np.exp(-np.clip(L - .070, 0, None) / .035))
def elbow(S, W, pole):
    """Two bones of fixed length. Only past 97 % of their reach do both give a little, so the arm always spans shoulder to wrist."""
    d = W - S; L = np.linalg.norm(d, axis=-1, keepdims=True); k = np.maximum(1., L / (.97 * (UPPER + FORE))); U, F = UPPER * k, FORE * k; L2 = np.clip(L, np.abs(U - F) + 1e-4, U + F - 1e-4); d = d / (L + 1e-9)
    a = (U ** 2 - F ** 2 + L2 ** 2) / (2 * L2); return S + d * a + unit(pole - d * (pole * d).sum(-1, keepdims=True)) * np.sqrt(np.clip(U ** 2 - a * a, 0, None))
# finger poses in degrees: three joints for each of the four fingers (index first), then the spread of the four. They add to the slight curl of the rest pose.
# splay: press with the toes thrown wide, the way an animal lands on loose leaves.
# press: the last joint bends up, so the pads lie on the ground and the claws reach forward over it, where the eye above can see them.
FLEX = dict(splay=[(-12, -4, -44), (-12, -4, -46), (-12, -4, -46), (-12, -4, -43)], press=[(-12, -4, -44), (-12, -4, -46), (-12, -4, -46), (-12, -4, -43)], reach=[(-15, 5, -24), (-17, 4, -26), (-16, 5, -26), (-12, 7, -24)], tuck=[(26, 36, 12)] * 4, relax=[(12, 24, 16)] * 4, hook=[(0, 30, 32), (0, 32, 34), (0, 32, 34), (0, 30, 30)],
            grip=[(10, 24, 20), (12, 26, 20), (12, 26, 20), (10, 24, 18)])
SPREAD = dict(splay=(26, 8, -10, -29), press=(17, 5, -6, -20), reach=(12, 4, -4, -15), tuck=(-4, -1, 1, 5), relax=(0, 0, 0, 0), hook=(12, 4, -5, -14), grip=(17, 5, -6, -20))
def fingers(**w):
    """Weighted mixture of named poses -> bend (n,4,3), spread (n,4) in radians."""
    s = sum(w.values()) + 1e-9; return sum(np.radians(np.array(FLEX[k], float))[None] * (v / s)[:, None, None] for k, v in w.items()), sum(np.radians(np.array(SPREAD[k], float))[None] * (v / s)[:, None] for k, v in w.items())

class Paw:
    """d: the dictionary of pawmesh.build(); side: 1 left, -1 right (mirrored)."""
    def __init__(s, d, side):
        s.side = side; m = np.array([1, side, 1.]); V, F, ti, ba = d["V"], d["F"], d["ti"], d["ba"]; pts = (V[F[ti]] * ba[..., None]).sum(1)[:, None] + np.einsum("nki,nij->nkj", d["loc"], s._tri(V, F, ti)); o = slice(None, None, side)
        s.V, s.F, s.ba, s.ti, s.W = V * m, F[:, o], ba[:, o], ti, d["W"]; s.H, s.T, s.PAR = d["H"] * m, d["T"] * m, d["PAR"]; s.CV, s.CF, s.CB, s.CC = d["CV"] * m, d["CF"][:, o], d["CB"], d["CC"]; s.hx, s.hz, s.hue = d["hx"], d["hz"], d["hue"]
        s.loc = np.einsum("nkj,nij->nki", pts * m - (s.V[s.F[ti]] * s.ba[..., None]).sum(1)[:, None], s._tri(s.V, s.F, ti)); s.nz = [np.nonzero(s.W[:, b] > 0)[0] for b in range(19)]
    @staticmethod
    def _tri(V, F, ti): a, b, c = V[F[ti, 0]], V[F[ti, 1]], V[F[ti, 2]]; e = unit(b - a); n = unit(np.cross(b - a, c - a)); return np.stack([e, np.cross(n, e), n], 1)
    def rigid(s, W, R, E, flex=None, spread=None, S=None, C=None):
        """Pure turn and centre of forearm (0), hand (1), upper arm (17) and chest side (18) at one moment: what the blur of the coat needs."""
        x0, x7 = unit(s.T[0] - s.H[0]), unit(s.T[17] - s.H[17]); Q = arc(R @ x0, unit(W - E)) @ R; Q7 = arc(Q @ x7, unit(S - E)) @ Q; Q8 = arc(Q7 @ unit(s.T[18] - s.H[18]), unit(C - S)) @ Q7; return {0: Q, 1: R, 17: Q7, 18: Q8}, {0: (W + E) / 2, 1: W + R[:, 0] * .008, 17: (E + S) / 2, 18: (S + C) / 2}
    def bones(s, W, R, E, flex, spread, S, C):
        """Matrix and place of each bone at one moment; forearm and upper arm are fitted between the joints."""
        A = np.zeros((19, 3, 3)); t = np.zeros((19, 3)); rot = s.rigid(W, R, E, flex, spread, S, C)[0]; x0, x7 = s.T[0] - s.H[0], s.T[17] - s.H[17]; l0, l7 = np.linalg.norm(x0), np.linalg.norm(x7); pull = lambda x, k: np.eye(3) + (k - 1) * np.outer(x, x)
        A[0] = rot[0] @ pull(x0 / l0, np.linalg.norm(W - E) / l0); t[0] = W - A[0] @ s.T[0]; A[17] = rot[17] @ pull(x7 / l7, np.linalg.norm(S - E) / l7); t[17] = E - A[17] @ s.H[17]; A[18] = rot[18]; t[18] = S - A[18] @ s.H[18]
        for i in range(4):
            A[1 + i] = R; t[1 + i] = W
            for j in range(3):
                b = 5 + 3 * i + j; p = s.PAR[b]; L = rotm(np.cross([0, 0, 1.], s.T[b] - s.H[b]), flex[i, j]); L = rotm([0, 0, 1.], spread[i] * s.side) @ L if j == 0 else L; A[b] = A[p] @ L; t[b] = A[p] @ s.H[b] + t[p] - A[b] @ s.H[b]
        return A, t
    def pose(s, *q):
        """Skin points and claw points."""
        A, t = s.bones(*q); X = np.zeros_like(s.V)
        for b, i in enumerate(s.nz): X[i] += s.W[i, b][:, None] * (s.V[i] @ A[b].T + t[b])
        return X, np.einsum("nij,nj->ni", A[s.CB], s.CV) + t[s.CB]
    def coat(s, X):
        """Hair points (hairs, 4, 3) on a posed skin."""
        return (X[s.F[s.ti]] * s.ba[..., None]).sum(1)[:, None] + np.einsum("nki,nij->nkj", s.loc, s._tri(X, s.F, s.ti))
    def tips(s, *q):
        """Points of the four claws (4,3): for checks and for the soil under a resting hand."""
        A, t = s.bones(*q); i = [np.nonzero(s.CB == 7 + 3 * k)[0][-1] for k in range(4)]; return np.array([A[s.CB[j]] @ s.CV[j] + t[s.CB[j]] for j in i])
