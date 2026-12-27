import cv2, numpy as np, json, sys
# candidates for travelling camera moves: fast zoom bursts (all features) + the 'move/reveal' changes of the join pass
out=[]
for n in range(1,5):
    c=cv2.VideoCapture(f'/tmp/if/v{n}.mp4'); g=[]; col=[]
    while True:
        ok,f=c.read()
        if not ok: break
        g.append(cv2.cvtColor(cv2.resize(f,(320,180)),cv2.COLOR_BGR2GRAY)[24:156]); col.append(cv2.resize(f,(160,90)))
    s=np.ones(len(g))
    for i in range(1,len(g)):
        p=cv2.goodFeaturesToTrack(g[i-1],250,.01,5)
        if p is None or len(p)<12: continue
        q,st,_=cv2.calcOpticalFlowPyrLK(g[i-1],g[i],p,None,winSize=(31,31),maxLevel=4); m=st.ravel()==1
        if m.sum()<12: continue
        M,inl=cv2.estimateAffinePartial2D(p[m],q[m],ransacReprojThreshold=1.5)
        if M is not None and inl.sum()>.5*m.sum(): s[i]=np.hypot(M[0,0],M[1,0])
    r=(s-1)*24   # per second
    fast=np.abs(r)>.25; ev=[]; i=0
    while i<len(g):
        if fast[i]:
            j=i; 
            while j+1<len(g) and (fast[j+1] or (j+2<len(g) and fast[j+2])): j+=1
            seg=s[i:j+1]; z=float(np.prod(seg))
            if j-i+1>=4 and abs(z-1)>.12 and (np.mean(np.sign(seg-1)==np.sign(z-1))>.7): ev.append((i,j,z,'zoom'))
            i=j+1
        else: i+=1
    for x,k,L in json.load(open(f'/tmp/if/m{n}.json'))['joins']:
        if k=='move/reveal':
            fr=int(round(x*24))
            if not any(a-12<=fr<=b+12 for a,b,_,_ in ev): ev.append((max(0,fr-8),min(len(g)-1,fr+8),1.0,'reveal'))
    ev.sort()
    rows=[]
    for k,(a,b,z,kind) in enumerate(ev):
        idx=np.linspace(max(0,a-4),min(len(g)-1,b+4),8).astype(int)
        row=np.hstack([col[t] for t in idx]).copy()
        cv2.putText(row,f'{n}.{k} {a/24:.1f}s {kind} x{z:.2f} {(b-a)/24:.1f}s',(3,12),0,.4,(0,255,255),1)
        rows.append(row); out.append(dict(id=f'{n}.{k}',v=n,t=round(a/24,2),kind=kind,z=round(z,2),dur=round((b-a)/24,2)))
    for p in range(0,len(rows),12):
        cv2.imwrite(f'/tmp/if/travel/v{n}_{p//12}.jpg',np.vstack(rows[p:p+12]))
    print(n,'minutes',round(len(g)/24/60,2),'candidates',collections_count if False else len(ev), sum(e[3]=='zoom' for e in ev),'zoom bursts')
json.dump(out,open('/tmp/if/travel/c.json','w'))
