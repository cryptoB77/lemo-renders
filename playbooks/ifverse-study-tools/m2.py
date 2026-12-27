import cv2, numpy as np, json, subprocess, sys
n = sys.argv[1]
c = cv2.VideoCapture(f'v{n}.mp4'); g = []; small = []; col = []
while True:
    ok, f = c.read()
    if not ok: break
    s = cv2.resize(f, (320, 180), interpolation=cv2.INTER_AREA)
    g.append(cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)); small.append(cv2.resize(s, (160, 90), interpolation=cv2.INTER_AREA))
N = len(g); fps = 24
# letterbox: share of dark rows
dark = np.mean([ (x.mean(1) < 12) for x in g[::48]], 0); top = int(np.argmin(dark[:90] > .8)); bot = int(np.argmin(dark[::-1][:90] > .8))
ga = [x[24:156].astype(np.float32) for x in g]
d = np.r_[0, [np.abs(ga[i] - ga[i-1]).mean() for i in range(1, N)]]
# --- joins: change over a window that is large compared with its own surroundings
W = 12
jump = np.array([np.abs(ga[min(N-1, i+W//2)] - ga[max(0, i-W//2)]).mean() for i in range(N)])
cands = []; i = W
while i < N - W:
    if jump[i] > 14 and jump[i] == jump[max(0, i-12):i+13].max(): cands.append(i); i += 12
    else: i += 1
joins = []; flashes = []
br = np.array([x.mean() for x in g])
for i in range(3, N-4):
    if br[i] > 165 and br[i] > br[i-3] + 45 and br[i] >= br[i-1] and br[i] >= br[i+1] and (not flashes or i - flashes[-1] > 8): flashes.append(i)
def diff(a, b): return float(np.abs(ga[a]-ga[b]).mean())
for i in cands:
    f = [x for x in flashes if abs(x-i) <= 8]
    if f:
        x = f[0]; joins.append((x, 'flash-cut' if diff(max(0,x-4), min(N-1,x+4)) > 18 else 'flash-accent', 4)); continue
    lo, hi = max(1, i-18), min(N-2, i+18)
    step = d[lo:hi]; j = lo + int(np.argmax(step)); peak = step.max(); second = np.sort(step)[-2]
    if peak > 14 and peak > 2.2 * second: joins.append((j, 'cut', 1)); continue
    best = None
    for L in range(4, 25):
        for s0 in range(max(1, i-L-4), min(N-L-1, i+4)):
            A, B = ga[s0], ga[s0+L]; D = B - A; dd = (D*D).sum(); size = np.abs(D).mean()
            if size < 12: continue
            al = []; res = 0
            for t in range(1, L):
                q = float(((ga[s0+t]-A)*D).sum()/dd); al.append(q); res += np.abs(ga[s0+t]-(A+q*D)).mean()
            res /= (L-1); mono = np.mean(np.diff([0]+al+[1]) > -0.02); score = res/size + .004*L
            if mono > .85 and sum(.2 < q < .8 for q in al) >= 2 and max(np.diff([0]+al+[1])) < .6 and (best is None or score < best[0]): best = (score, s0, L)
    if best and best[0] < 0.3:
        s0, L = best[1], best[2]; mid = ga[s0+L//2].mean()
        joins.append((s0 + L//2, 'fade-black' if mid < 14 else 'dissolve', L))
    elif min(g[k].mean() for k in range(lo, hi)) < 8: joins.append((i, 'fade-black', 12))
    elif peak > 14: joins.append((j, 'cut', 1))
    else: joins.append((i, 'move/reveal', 0))
for x in flashes:
    if not any(abs(x-j[0]) <= 12 for j in joins): joins.append((x, 'flash-cut' if diff(max(0,x-4), min(N-1,x+4)) > 18 else 'flash-accent', 4))
joins.sort(); u=[]
for j in joins:
    if not u or j[0]-u[-1][0] > 6: u.append(j)
joins = u
# --- camera motion per frame
rows = [(1.0, 0.0, 0.0, 0)]
for i in range(1, N):
    a, b = g[i-1][24:156], g[i][24:156]
    pts = cv2.goodFeaturesToTrack(a, 250, 0.01, 6); s, tx, ty, ok = 1.0, 0.0, 0.0, 0
    if pts is not None and len(pts) > 8:
        q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None, winSize=(21, 21), maxLevel=3); m = st.ravel() == 1
        if m.sum() > 8:
            M, inl = cv2.estimateAffinePartial2D(pts[m], q[m], ransacReprojThreshold=1.0)
            if M is not None and inl.sum() > .35*m.sum():
                s = float(np.hypot(M[0,0], M[1,0])); cx, cy = 160, 66
                tx = float(M[0,0]*cx + M[0,1]*cy + M[0,2] - cx); ty = float(M[1,0]*cx + M[1,1]*cy + M[1,2] - cy); ok = 1
    rows.append((s, tx, ty, ok))
r = np.array(rows)
real = [j for j in joins if j[1] not in ('move/reveal', 'flash-accent')]
edges = [0] + [j[0] for j in real] + [N]
shots = []
for a, b in zip(edges, edges[1:]):
    a2, b2 = a + 8, b - 8
    if b2 - a2 < 8: shots.append(dict(t=a/fps, dur=(b-a)/fps, kind='short', zoom=0, zr=0, pan=0)); continue
    seg = r[a2:b2]; z = float(np.prod(np.clip(seg[:,0], .9, 1.1))); sec = (b2-a2)/fps
    tx, ty = seg[:,1].sum()/320, seg[:,2].sum()/320  # share of width
    zr = (z**(1/sec) - 1) * 100; pan = float(np.hypot(tx, ty))/sec*100
    fast = float(np.percentile(np.abs(seg[:,0]-1), 95))*fps*100
    kind = 'push in' if zr > .8 else 'pull out' if zr < -.8 else 'pan' if pan > 1.0 else 'still'
    still_frames = float(np.mean(d[a2:b2] < 0.35))
    shots.append(dict(t=round(a/fps,2), dur=round((b-a)/fps,2), kind=kind, zoom=round((z-1)*100,1), zr=round(zr,2), pan=round(pan,2), fast=round(fast,1), frozen=round(still_frames,2)))
json.dump(dict(N=N, box=[top, bot], joins=[[round(j/fps,2), k, L] for j,k,L in joins], shots=shots, motion=np.round(d,2).tolist()), open(f'm{n}.json','w'))
S = [np.hstack([small[min(N-1, int((s['t'] + s['dur']*f)*fps))] for f in (.08,.5,.92)]) for s in shots]
for k in range(0, len(S), 24):
    cells = S[k:k+24]
    for m, cimg in enumerate(cells):
        cimg = cimg.copy(); cv2.putText(cimg, f"#{k+m} {shots[k+m]['t']:.1f}s {shots[k+m]['dur']:.1f} {shots[k+m]['kind']}", (3, 11), 0, .36, (0,0,0), 3); cv2.putText(cimg, f"#{k+m} {shots[k+m]['t']:.1f}s {shots[k+m]['dur']:.1f} {shots[k+m]['kind']}", (3, 11), 0, .36, (0,255,255), 1); cells[m] = cv2.copyMakeBorder(cimg, 3, 3, 3, 3, 0, value=(0,0,255))
    while len(cells) % 3: cells.append(np.zeros_like(cells[0]))
    cv2.imwrite(f'sh{n}_{k//24}.jpg', np.vstack([np.hstack(cells[x:x+3]) for x in range(0, len(cells), 3)]))
L = [s['dur'] for s in shots]
import collections
print('V', n, 'box', top, bot, 'joins', dict(collections.Counter(j[1] for j in joins)), '')
print(' flashes', len(flashes), 'dissolve frames', sorted(j[2] for j in joins if j[1]=='dissolve'))
print(' shots', len(L), 'avg', round(np.mean(L),2), 'median', round(np.median(L),2), 'max', max(L), 'first60:', sum(1 for s in shots if s['t']<60))
print(' kinds', dict(collections.Counter(s['kind'] for s in shots)), 'push rate %/s median', np.median([s['zr'] for s in shots if s['kind']=='push in'] or [0]), 'pull', np.median([s['zr'] for s in shots if s['kind']=='pull out'] or [0]), 'pan %w/s', np.median([s['pan'] for s in shots if s['kind']=='pan'] or [0]))
