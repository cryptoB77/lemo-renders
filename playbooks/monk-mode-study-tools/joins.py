"""joins.py: cuts, fades through black and dissolves in dark flat animation (30 fps). Works on brightness^0.5 so night scenes count."""
import cv2, numpy as np, json, sys
def load(p):
    c=cv2.VideoCapture(p); g=[]; fps=c.get(5)
    while True:
        ok,f=c.read()
        if not ok: break
        g.append(cv2.cvtColor(cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY))
    return g,fps
out={}
for n in range(1,5):
    g,fps=load(f'v{n}.mp4'); N=len(g); row=np.max(np.stack(g[::20]),0).max(1); ys=np.where(row>24)[0]; top,bot=ys[0],ys[-1]+1
    a=np.stack([np.sqrt(cv2.resize(x[top:bot],(160,(bot-top)//2),interpolation=cv2.INTER_AREA).astype(np.float32)/255) for x in g])
    a[:, :10, :36]=0   # day tag
    con=a.reshape(N,-1).std(1); d=np.r_[0,np.abs(np.diff(a,axis=0)).reshape(N-1,-1).mean(1)]
    J=[]
    black=con<.022; i=0
    while i<N:
        if black[i]:
            j=i
            while j+1<N and black[j+1]: j+=1
            if i>5 and j<N-6:
                s=i
                while s>0 and con[s-1]>con[s]*1.01 and i-s<45: s-=1
                e=j
                while e<N-1 and con[e+1]>con[e]*1.01 and e-j<45: e+=1
                J.append(dict(t=(i+j)/2/fps,k='fade-black',L=int(e-s),down=int(i-s),hold=int(j-i+1),up=int(e-j)))
            i=j+1
        else: i+=1
    fb=[(x['t']*fps-x['L']/2-3,x['t']*fps+x['L']/2+3) for x in J]
    infb=lambda i:any(p<=i<=q for p,q in fb)
    for i in range(4,N-5):
        if infb(i): continue
        loc=np.median(d[max(1,i-9):i+10]); step=d[i]
        if step>.022 and step>4*loc+.008 and step==d[i-4:i+5].max():
            A,B=a[i-1],a[i+1]; c=np.corrcoef(A.ravel(),B.ravel())[0,1]
            J.append(dict(t=i/fps,k='cut',L=1,corr=float(c),step=float(step)))
    hard=[x['t']*fps for x in J if x['k']=='cut']
    i=6
    while i<N-32:
        best=None
        if not infb(i) and not infb(i+20):
            for L in (6,8,10,12,15,18,21,24,30):
                if any(i-2<=h<=i+L+2 for h in hard) or infb(i+L): continue
                D=a[i+L]-a[i]; s=np.abs(D).mean()
                if s<.05: continue
                dd=(D*D).sum(); al=[]; r=0
                for t in range(1,L): q=float(((a[i+t]-a[i])*D).sum()/dd); al.append(q); r+=np.abs(a[i+t]-(a[i]+q*D)).mean()
                r/=(L-1)*s
                if r<.24 and np.mean(np.diff([0]+al+[1])>-.02)>.85 and sum(.2<q<.8 for q in al)>=2 and max(np.diff([0]+al+[1]))<.5 and np.corrcoef(a[i].ravel(),a[i+L].ravel())[0,1]<.8 and (best is None or r<best[0]): best=(r,L)
        if best: J.append(dict(t=(i+best[1]/2)/fps,k='dissolve',L=best[1],res=best[0])); i+=best[1]+8
        else: i+=2
    J.sort(key=lambda x:x['t']); out[n]=dict(N=N,fps=fps,box=[int(top),int(bot)],joins=J)
    import collections
    print(n,'bar ratio',round(320/(bot-top),2),'joins',dict(collections.Counter(x['k'] for x in J)),'low-change cuts (corr>.85):',sum(x.get('corr',0)>.85 for x in J), 'identical frames share',round(float(np.mean(d[1:]<2e-4)),2))
    # strip: 3 frames before / 3 after every join
    c=cv2.VideoCapture(f'v{n}.mp4'); col=[]
    while True:
        ok,f=c.read()
        if not ok: break
        col.append(cv2.resize(f,(150,84)))
    R=[]
    for m,x in enumerate(J):
        f=int(x['t']*fps); h=max(3,x['L']//2+3); im=np.hstack([col[int(np.clip(k,0,N-1))] for k in (f-h-6,f-h,f-1,f+1,f+h)]).copy(); cv2.putText(im,f"{m} {x['t']:.1f} {x['k']} {x['L']}",(3,11),0,.38,(0,255,255),1); R.append(im)
    while len(R)%3: R.append(np.zeros_like(R[0]))
    cv2.imwrite(f'j{n}.jpg',np.vstack([np.hstack(R[k:k+3]) for k in range(0,len(R),3)]))
json.dump(out,open('joins.json','w'),default=float)
