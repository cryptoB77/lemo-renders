import cv2,numpy as np,json
J=json.load(open('../camera.json')); R=[]
for v in range(1,5):
    c=cv2.VideoCapture(f'../v{v}.mp4'); prev=None; D=[];V=[];S=[]
    while True:
        ok,f=c.read()
        if not ok: break
        f=f[48:312]
        if prev is not None: D.append(float((cv2.absdiff(f,prev).max(2)>9).mean()))
        h=cv2.cvtColor(f[::4,::4],cv2.COLOR_BGR2HSV); V.append(h[...,2].mean()/255); S.append(float(((h[...,1]>110)&(h[...,2]>70)).mean())); prev=f
    D=np.array(D);V=np.array(V);S=np.array(S)
    print(v,'brightness mean',V.mean().round(3),'median',np.median(V).round(3),'| strong-colour share of picture median',np.median(S).round(4),'p90',np.percentile(S,90).round(3))
    for s in [k for k in J if k['v']==v]:
        a=int(s['t']*30)+8;b=min(len(D),int((s['t']+s['dur'])*30)-8)
        if b-a<20: continue
        x=D[a:b]; st=x<.0004
        R.append(dict(v=v,t=s['t'],dur=s['dur'],lock=abs(s.get('zoom',9))<1 and s.get('pan',9)<1,still=float(st.mean()),move=float(np.median(x)),p90=float(np.percentile(x,90)),b=float(V[a:b].mean()),pat=''.join('.' if q else '#' for q in st[:70])))
json.dump(R,open('anim.json','w')); L=[r for r in R if r['lock']]
print('shots',len(R),'locked',len(L),'| locked shots: share of frames where NOTHING changes',np.median([r['still'] for r in L]).round(2),'median % of picture changing',(100*np.median([r['move'] for r in L])).round(2),'busy moments',(100*np.median([r['p90'] for r in L])).round(2))
print('shot brightness: <6% / 6-10 / 10-15 / 15-25 / 25-40 / >40',np.histogram([r['b'] for r in R],bins=[0,.06,.1,.15,.25,.4,1])[0])
for r in L[5:45:4]: print(r['v'],r['t'],r['pat'])
