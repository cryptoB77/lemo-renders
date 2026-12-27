import cv2, numpy as np, json, sys
def read(p, w=640):
    c = cv2.VideoCapture(p); out = []; fps = c.get(5)
    while True:
        ok, f = c.read()
        if not ok: break
        out.append(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))
    return out, fps
def measure(fr, a, b):
    """camera zoom and pan between frames a and b, from background points only, tracked frame by frame and checked backwards"""
    f0 = fr[a]; H, W = f0.shape
    mask = (f0 > 42).astype(np.uint8) * 255          # figures are near-black: ignore them and their rims
    mask = cv2.erode(mask, np.ones((11, 11), np.uint8))
    mask[:int(H*.09)] = 0; mask[int(H*.91):] = 0      # letterbox
    p0 = cv2.goodFeaturesToTrack(f0, 500, 0.005, 7, mask=mask)
    if p0 is None or len(p0) < 20: return None
    p = p0.copy(); alive = np.ones(len(p0), bool)
    for i in range(a+1, b+1):
        q, st, _ = cv2.calcOpticalFlowPyrLK(fr[i-1], fr[i], p, None, winSize=(21, 21), maxLevel=3)
        back, st2, _ = cv2.calcOpticalFlowPyrLK(fr[i], fr[i-1], q, None, winSize=(21, 21), maxLevel=3)
        alive &= (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm((back-p).reshape(-1, 2), axis=1) < .25)
        p = q
    if alive.sum() < 15: return None
    A, B = p0[alive].reshape(-1, 2), p[alive].reshape(-1, 2)
    M, inl = cv2.estimateAffinePartial2D(A, B, ransacReprojThreshold=.7, maxIters=5000, confidence=.999)
    if M is None: return None
    inl = inl.ravel() == 1
    res = float(np.sqrt(np.mean(np.sum((A[inl] @ M[:, :2].T + M[:, 2] - B[inl])**2, 1))))
    s = float(np.hypot(M[0, 0], M[1, 0])); c = np.array([W/2, H/2]); t = M[:, :2] @ c + M[:, 2] - c
    spread = float(np.hypot(*A[inl].std(0)))
    good = inl.sum() >= 15 and inl.mean() >= .45 and res < .45 and spread > W*.12
    return dict(s=s, tx=float(t[0]/W), ty=float(t[1]/W), inl=int(inl.sum()), frac=float(inl.mean()), res=res, good=bool(good))

def measure2(fr, a, b):
    """dense fallback for flat or blurred backgrounds: align every background pixel (ECC), chained every 6 frames"""
    H, W = fr[a].shape; total = np.eye(3); worst = 1.0; step = 6
    pts = list(range(a, b, step)) + [b]
    for i, j in zip(pts, pts[1:]):
        x, y = fr[i], fr[j]
        mk = cv2.erode(((x > 42) & (y > 42)).astype(np.uint8)*255, np.ones((9, 9), np.uint8))
        mk[:int(H*.09)] = 0; mk[int(H*.91):] = 0
        # leave out pixels that change on their own (moving people and props)
        d = cv2.GaussianBlur(cv2.absdiff(x, y), (9, 9), 0); mk[d > max(14, np.percentile(d, 88))] = 0
        if mk.mean() < 255*.2 or x[mk > 0].std() < 9: return None
        M = np.eye(2, 3, dtype=np.float32)
        try: cc, M = cv2.findTransformECC(x, y, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-6), mk, 5)
        except cv2.error: return None
        worst = min(worst, cc); total = np.vstack([M, [0, 0, 1]]) @ total
    A = total[:2, :2]; sx, sy = np.linalg.norm(A[:, 0]), np.linalg.norm(A[:, 1])
    c = np.array([W/2, H/2]); t = A @ c + total[:2, 2] - c
    good = worst > .985 and abs(sx-sy) < .006 and abs(A[0, 1]) < .006 and abs(A[1, 0]) < .006
    return dict(s=float((sx+sy)/2), tx=float(t[0]/W), ty=float(t[1]/W), good=bool(good), cc=float(worst))
