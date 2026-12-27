"""Camera zoom and pan for light flat figures on dark painted places. Bright figures, text and the day tag are masked out; background lines are tracked."""
import cv2, numpy as np
def read(p):
    c=cv2.VideoCapture(p); o=[]
    while True:
        ok,f=c.read()
        if not ok: break
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); o.append(g)
    return o
LUT=np.clip(np.sqrt(np.arange(256)/255.)*255,0,255).astype(np.uint8)
def mask(f):
    m=(f<150).astype(np.uint8)*255; m=cv2.erode(m,np.ones((13,13),np.uint8)); m[:40]=0; m[322:]=0; m[:80,:150]=0; return m
def measure(fr,a,b,step=1):
    f0=LUT[fr[a]]; m=mask(fr[a]); p0=cv2.goodFeaturesToTrack(f0,500,.004,6,mask=m)
    if p0 is None or len(p0)<18: return None
    p=p0.copy(); al=np.ones(len(p0),bool); prev=f0
    for i in list(range(a+step,b,step))+[b]:
        cur=LUT[fr[i]]; q,s,_=cv2.calcOpticalFlowPyrLK(prev,cur,p,None,winSize=(23,23),maxLevel=3); r,s2,_=cv2.calcOpticalFlowPyrLK(cur,prev,q,None,winSize=(23,23),maxLevel=3)
        al&=(s.ravel()==1)&(s2.ravel()==1)&(np.linalg.norm((r-p).reshape(-1,2),axis=1)<.35); p=q; prev=cur
    if al.sum()<14: return None
    A,B=p0[al].reshape(-1,2),p[al].reshape(-1,2); M,inl=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=.9,maxIters=5000,confidence=.999)
    if M is None: return None
    inl=inl.ravel()==1; s=float(np.hypot(M[0,0],M[1,0])); c=np.array([320.,180.]); t=M[:,:2]@c+M[:,2]-c; sp=float(np.hypot(*A[inl].std(0)))
    return dict(s=s,tx=float(t[0]/640),ty=float(t[1]/640),n=int(inl.sum()),frac=float(inl.mean()),good=bool(inl.sum()>=14 and inl.mean()>=.45 and sp>60))
if __name__=='__main__':
    rng=np.random.default_rng(5); E=[];P=[];T=K=0
    for n in range(1,5):
        fr=read(f'v{n}.mp4')
        for k in range(30):
            img=fr[int(rng.integers(150,len(fr)-300))]
            if img[45:320].std()<9: continue
            rate=float(rng.choice([0,0,.01,.02,.04,.08,-.02,-.04])); px=float(rng.choice([0,0,.02,-.03])); seq=[]
            for i in range(60):
                z=(1+rate)**(i/30)*1.02; g=cv2.warpAffine(img,np.float32([[z,0,320*(1-z)+px*640*i/30],[0,z,180*(1-z)]]),(640,360),borderMode=cv2.BORDER_REFLECT)
                cv2.circle(g,(150+i*3,150),40,222,-1); cv2.rectangle(g,(125+i*3,190),(175+i*3,300),222,-1); cv2.circle(g,(480-i,200),30,10,-1)
                seq.append(np.clip(g+rng.normal(0,1.2,g.shape),0,255).astype(np.uint8))
            T+=1; m=measure(seq,0,59)
            if m and m['good']: K+=1; E.append(abs(m['s']**(30/59)-1-rate)*100); P.append(abs(m['tx']*30/59-px)*100)
    print(f'calibration {T} tests, {K} measurable; zoom error %/s median {np.median(E):.3f} 90th {np.percentile(E,90):.3f} worst {max(E):.2f}; pan error %w/s median {np.median(P):.3f} 90th {np.percentile(P,90):.3f}')
