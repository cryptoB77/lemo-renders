import json,numpy as np,collections
from cam import read,measure
J=json.load(open('joins.json'))
BAD={1:[2,4,21,22,23,61,66,67],2:[9,17,18,47,68,81,84,88],3:[10,14,15,17,18,19,22,50,52,56],4:[8,28]}
FLASH={4:[29]}  # white flash that changes the shot
ALL=[];joins=collections.Counter();per=[]
for n in range(1,5):
    fr=read(f'v{n}.mp4'); N=len(fr); js=J[str(n)]['joins']; keep=[]
    for i,x in enumerate(js):
        if x['k']=='dissolve' and i not in FLASH.get(n,[]): continue
        if i in BAD[n]: continue
        k='flash-cut' if i in FLASH.get(n,[]) else x['k']; keep.append((x['t']*30,k,x['L'])); joins[k]+=1
    per.append((n,round(N/30,1),dict(collections.Counter(k for _,k,_ in keep))))
    ed=[(0,'start',0)]+keep+[(N,'end',0)]
    for (a,ka,La),(b,kb,Lb) in zip(ed,ed[1:]):
        a2=int(a+(La/2 if ka=='fade-black' else 2)+2); b2=int(b-(Lb/2 if kb=='fade-black' else 2)-2); k=dict(v=n,t=round(a/30,2),dur=round((b-a)/30,2),i=ka,o=kb)
        if b2-a2>=15:
            w=[];s=a2
            while s+12<=b2:
                m=measure(fr,s,min(s+15,b2)); L=(min(s+15,b2)-s)/30
                w.append(None if not(m and m['good']) else (round((m['s']**(1/L)-1)*100,2),round(m['tx']/L*100,2),round(m['ty']/L*100,2))); s+=15
            k['w']=w; ok=[x for x in w if x]; k['cover']=len(ok)/len(w)
            if ok: k['zoom']=round((np.prod([1+x[0]/100*.5 for x in ok])-1)*100,1); k['peak']=max(ok,key=lambda x:abs(x[0]))[0]; k['pan']=round(sum(np.hypot(x[1],x[2]) for x in ok)*.5,1); k['panpk']=round(max(np.hypot(x[1],x[2]) for x in ok),1)
        ALL.append(k)
json.dump(ALL,open('camera.json','w'))
print(per,dict(joins)); tot=sum(joins.values()); print({k:f'{v/tot:.0%}' for k,v in joins.items()})
D=np.array([k['dur'] for k in ALL]); print('shots',len(D),'mean',D.mean().round(2),'median',np.median(D).round(2),'quartiles',np.percentile(D,[25,75]).round(2),'max',D.max(),'| per video median',[float(np.median([k['dur'] for k in ALL if k['v']==n])) for n in range(1,5)])
F=[x for n in range(1,5) for x in J[str(n)]['joins'] if x['k']=='fade-black']; print('fade: down',np.median([x['down'] for x in F])/30,'black hold',np.median([x['hold'] for x in F])/30,'up',np.median([x['up'] for x in F])/30,'per min',round(len(F)/(sum(j['N'] for j in J.values())/1800),1))
M=[k for k in ALL if k.get('cover',0)>=.6]; print('measured shots',len(M),'share of time',round(sum(k['dur'] for k in M)/D.sum(),2))
W=[x for k in M for x in k['w'] if x]; z=np.array([x[0] for x in W]); p=np.array([np.hypot(x[1],x[2]) for x in W]); lock=(abs(z)<.25)&(p<.25)
print('half-second windows',len(W),'locked',f'{lock.mean():.0%}','push',f'{((z>=.25)).mean():.0%}','pull',f'{((z<=-.25)).mean():.0%}','pan only',f'{((abs(z)<.25)&(p>=.25)).mean():.0%}')
print('push rate %/s p25/50/75/90',np.percentile(z[z>=.25],[25,50,75,90]).round(1),'pull',np.percentile(-z[z<=-.25],[25,50,75,90]).round(1),'pan %w/s',np.percentile(p[p>=.25],[25,50,75,90]).round(1))
def kd(k):
    if abs(k['zoom'])<1 and k['pan']<1: return 'locked'
    if k['zoom']>=1: return 'push in'
    if k['zoom']<=-1: return 'pull out'
    return 'pan'
c=collections.Counter(map(kd,M)); print('per shot',{a:f'{b} ({b/len(M):.0%})' for a,b in c.items()}); 
for q in ('push in','pull out','pan'):
    g=[k for k in M if kd(k)==q]; print(q,'total zoom median',np.median([abs(k['zoom']) for k in g]).round(1),'peak rate median',np.median([abs(k['peak']) for k in g]).round(1),'pan total',np.median([k['pan'] for k in g]).round(1),'dur',np.median([k['dur'] for k in g]))
fast=[k for k in M if abs(k['peak'])>12 or k['panpk']>15]; print('fast moves (>12%/s or >15%w/s):',len(fast),[(k['v'],k['t'],k['peak'],k['panpk']) for k in fast][:30])
