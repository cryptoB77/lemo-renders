"""Original tune and effects made in code, timed from the shot list. python3 audio.py A|B"""
import numpy as np, json, sys, subprocess
from scipy.signal import butter, sosfilt
sr=44100; V=sys.argv[1]; cut=json.load(open(f'cut{V}.json')); st=[];t=0
for s in cut: st.append(t); t+=s['dur']
N=int((t+.2)*sr); L=np.zeros(N);R=np.zeros(N); rng=np.random.default_rng(4)
def put(x,t0,g=1,pan=0):
    i=int(t0*sr)
    if i<0 or i>=N: return
    n=min(len(x),N-i); L[i:i+n]+=x[:n]*g*(1-max(0,pan)*.6); R[i:i+n]+=x[:n]*g*(1+min(0,pan)*.6)
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=2.6,br=.5):
    n=int(sr*d); P=int(round(sr/hz(m))); b=rng.uniform(-1,1,P); b=np.convolve(b,np.ones(3)/3,'same')*br+b*(1-br)*.5; o=np.empty(n); k=.9965 if m<60 else .994
    for i in range(0,n,P):
        e=min(P,n-i); o[i:i+e]=b[:e]; b=k*.5*(b+np.roll(b,1))
    o*=np.exp(-np.arange(n)/sr*.9); body=sosfilt(butter(2,[90,240],'band',fs=sr,output='sos'),o); y=o+body*.9; y[:60]*=np.linspace(0,1,60); y[-800:]*=np.linspace(1,0,800); return y/np.abs(y).max()
def pad(ch,d,c=700,a=1.2,r=1.4):
    n=int(sr*d);x=np.arange(n)/sr; y=sum(np.sin(2*np.pi*hz(m)*x*(1+e)+p)+.35*np.sin(4*np.pi*hz(m)*x*(1+e)) for m in ch for e,p in((.0009,0),(-.0011,1.7))); y=sosfilt(butter(2,c,fs=sr,output='sos'),y); env=np.minimum(1,np.minimum(x/a,(d-x)/r)).clip(0); return y/np.abs(y).max()*env**1.3
def noise(d,lo,hi,env): n=int(sr*d); y=sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),rng.normal(0,1,n)); return y/np.abs(y).max()*env(np.arange(n)/n)
q=60/88 if V=='A' else 60/118   # one beat
TUNE=[(0,55),(0,67),(.5,71),(1,74),(1.5,71),(2,54),(2,69),(2.5,74),(3,78),(3.5,74),(4,52),(4,71),(4.5,76),(5,79),(5.5,76),(6,48),(6,72),(6.5,76),(7,79),(7.5,78)]
END=[(8,50),(8,74),(8.5,78),(9,81),(9.5,78),(10,55),(10,71),(10.5,74),(11,79),(12,55),(12,62),(12,67),(12,71),(12,83)]
def play(t0,a,b,g=.55,stop=None):
    for bt,m in TUNE+END:
        if a<=bt<b:
            tt=t0+(bt-a)*q
            if stop is None or tt<stop: put(pluck(m),tt,g*(.8 if m<60 else .62),(m-66)/40)
idx={};
for i,s in enumerate(cut): idx.setdefault(s['scene'],[]).append(i)
y1=[i for i in idx['y1']]; y6=idx['y6']; y14=[i for i in idx['y14'] if i<idx['wipe'][0]][:1]; w=idx['wipe'][0]; ag=idx['again'][0]; sp=lambda i:cut[i].get('speed',1)
if 'card' in idx: put(pluck(55,3.4),.45,.4); put(pluck(74,3),1.4,.28); put(pad([43,55,62],cut[0]['dur']+.3),0,.10)
a=st[y1[0]]; stop=a+cut[y1[0]]['o']['stop']; play(a+.12,0,8,stop=stop); e=st[y6[0]]; ov=.9 if V=='B' else 0; put(pad([55,59,62],e-a+ov,900),a,.10)
put(pluck(78,2.2),stop+.02,.30)            # the tune stops on an open note
b=st[y14[0]]; put(pad([40,52,59],b-e+.3+ov,520,.5 if V=='B' else 1.2),e-ov*.5,.17); put(noise(b-e,900,5200,lambda x:np.minimum(1,np.minimum(x*9,(1-x)*9))),e,.035)
k=e+.2
while k<b-.2: put(noise(.018,1800,6000,lambda x:np.exp(-x*7)),k,.07*rng.uniform(.5,1),.35); k+=rng.choice([.11,.14,.19,.34])
for i in y6: put(pluck(rng.choice([64,67])),st[i]+.9/(1 if V=='A' else 1.6),.22)
z=st[ag]; put(pad([36,48,51],z-b+.4,420),b,.2 if V=='A' else .17); dt=st[y14[0]]+(2.95-cut[y14[0]].get('t0',0))/sp(y14[0]); put(noise(.5,40,190,lambda x:np.exp(-x*9)),dt-.03,.5,-.4); put(noise(.06,700,2400,lambda x:np.exp(-x*6)),dt-.02,.12,-.4); put(pluck(51,3),dt+.5,.24)
for o,d in((.5,.6),(1.05,.6),(1.6,.6)): put(noise(d/sp(w),1500,7000,lambda x:np.sin(np.pi*x)**2),st[w]+o/sp(w),.15,-.2)
for m,o in((55,1.3),(62,1.5),(71,1.75)): put(pluck(m,3.2),st[w]+o/sp(w),.18,-.1)
play(z+.15,2 if V=='A' else 4,99,g=.62); put(pad([43,55,62,67,71],t-z,1300,1.8,1.6),z,.2); do=st[ag]+cut[ag]['o']['door']/sp(ag); put(noise(.03,1200,5000,lambda x:np.exp(-x*6)),do-.05,.34,-.5); put(noise(.09,180,900,lambda x:np.exp(-x*7)),do-.03,.4,-.5)
cn=int(sr*.55); cx=np.arange(cn)/sr; cf=330+190*(cx/.55)+18*np.sin(2*np.pi*11*cx); cr=np.sign(np.sin(2*np.pi*np.cumsum(cf)/sr))*np.sin(np.pi*cx/.55)**2; put(sosfilt(butter(2,[500,2200],'band',fs=sr,output='sos'),cr),do+.08,.07,-.5)
for i,s in enumerate(cut):
    for l in s.get('say',[]): put(noise(.05,500,1700,lambda x:np.exp(-x*7)),st[i]+l[1],.14)
    if V=='B':
        for kk,(p,n2) in enumerate(zip(s['cam'],s['cam'][1:])):
            if len(n2)>4 and n2[4]=='io': d=n2[0]-p[0]; put(noise(d+.2,250,2600,lambda x:np.sin(np.pi*np.clip(x,0,1))**3),st[i]+p[0],.10+.10*(d>.6))
if V=='B':
    k=0
    while k<z: put(noise(.16,45,120,lambda x:np.exp(-x*8)),k,.22 if k<b else .3); k+=q*2 if k<b else q*4
def verb(x):
    o=np.zeros_like(x)
    for d,g in((.031,.30),(.047,.26),(.071,.2),(.113,.15),(.167,.1),(.233,.07)): i=int(d*sr); o[i:]+=x[:-i]*g
    return sosfilt(butter(1,4200,fs=sr,output='sos'),o)
l,r=L+verb(R),R+verb(L); y=np.stack([l,r],1); y=sosfilt(butter(2,28,'high',fs=sr,output='sos'),y,axis=0); fe=int((1.3 if V=='A' else .8)*sr); fs0=int(.2*sr); y[-fs0:]=0; y[-fs0-fe:-fs0]*=(np.cos(np.linspace(0,np.pi,fe))*.5+.5)[:,None]; y/=np.abs(y).max()*1.05
from scipy.io import wavfile; wavfile.write(f'a{V}.wav',sr,(y*32767).astype(np.int16)); print(V,'sound',round(t,1),'s')
