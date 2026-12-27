"""Sound for frames 0-91: the approved voice untouched, plus effects synthesised here (no samples, $0)."""
import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; N=int(round(92/30*SR)); out=np.zeros(N); rng=np.random.default_rng(7)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','inputs/voice_en.wav','-f','f64le','-ar',str(SR),'-ac','1','-'],capture_output=True,check=True).stdout,'<f8')[:N].copy()   # the file is 24-bit
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def t(d): return np.arange(int(d*SR))/SR
def add(frame,x,g):
    i=int(frame/30*SR); j=min(N,i+len(x)); out[i:j]+=g*x[:j-i]
def knock(f,d,body=1.0):   # wooden hit: inharmonic modes + click
    T=t(d); m=sum(a*np.sin(2*np.pi*f*r*T)*np.exp(-T*k) for r,a,k in [(1,1,16),(2.42,.6,26),(4.1,.35,42),(6.3,.2,70)])
    c=bp(rng.standard_normal(len(T)),900,7000)*np.exp(-T*220); return body*m+0.9*c
# gavel on the first word, with a short stone-court echo
g=knock(230,.5)
for k,(dl,a) in enumerate([(0,1),(.045,.28),(.083,.17),(.131,.1)]): add(dl*30,g,.42*a)
def whoosh(d,lo,hi):
    T=t(d); return bp(rng.standard_normal(len(T)),lo,hi)*np.sin(np.pi*T/d)**2
def snap(): return knock(620,.12,.6)
# cloth flutter while he drops; the tiger's first snap below him
T=t(.4); add(0,bp(rng.standard_normal(len(T)),1200,5200)*(.5+.5*np.sin(2*np.pi*19*T))**3,.07); add(4.6,snap(),.12)
add(14.8,whoosh(.26,500,3800),.30)
# jaws shut under his feet and kick him up: snap, thump, a rising whoosh, then cloth turning over in the air
add(29,snap(),.26); add(29.6,knock(105,.3,1.1),.34); add(30,whoosh(.5,400,3200),.34)
for f in (37,44,52): add(f,whoosh(.2,300,1700),.13)
# lever falls, hinges creak, crow's wing snaps out
add(62.6,knock(880,.15,.5),.16)
T=t(.95); ph=np.cumsum((26+58*(T/.95)**2)/SR); p=np.exp(-((ph%1)*SR/60)*.05); add(55,bp(p*(1+.4*rng.standard_normal(len(T))),380,2400)*np.minimum(1,T/.2),.15)
add(72,whoosh(.17,700,4600),.30)
T=t(.4); add(73,whoosh(.4,350,2600),.16)
# doors slam at 84, then the dock bars rattle up
s=knock(74,.6,1.3); T=t(.6); s=s+.8*bp(rng.standard_normal(len(T)),60,900)*np.exp(-T*20); add(84,s,.55)
for i,f in enumerate([86,87,88,89.2,90.4]): add(f,knock(520+90*i,.1,.5),.13)
mix=v+out*0.9; mix[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))
raw=np.repeat(mix[:,None],2,1).astype('<f8').tobytes()
def ff(af,extra,data): return subprocess.run(['ffmpeg','-hide_banner','-y','-f','f64le','-ar',str(SR),'-ac','2','-i','-','-af',af]+extra,input=data,capture_output=True)
import re
gain=3.0
for _ in range(5):   # one gain for everything, peaks held under -1.5 dB, until the loudness is -14 LUFS
    af=f'volume={gain}dB,aresample=192000,alimiter=limit=0.82:level=disabled:attack=2:release=40,aresample=48000'
    r=ff(af+',ebur128=peak=true',['-f','null','-'],raw).stderr.decode(); I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); gain+=-14-I
ff(af,['-c:a','pcm_s24le',sys.argv[1]],raw); print('LUFS',I,'gain',round(gain,2),re.findall(r'Peak:\s+(\S+)',r)[-1])
np.save('/tmp/claude-0/s/108914136343/scratchpad/fx.npy',np.c_[v,out*.9])
