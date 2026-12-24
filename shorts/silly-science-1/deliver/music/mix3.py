import numpy as np,librosa,subprocess,soundfile as sf
sr=48000; D=60+13/30
def load(p): 
    y,_=librosa.load(p,sr=sr,mono=False); return np.atleast_2d(y) if y.ndim==2 else np.vstack([y,y])
v=load("/tmp/del/silly-science-1_fr_voice_plus_effects.wav"); N=v.shape[1]
def rms(x): return np.sqrt(np.mean(x**2)+1e-12)
m=v.mean(0); fr=librosa.feature.rms(y=m,frame_length=4800,hop_length=2400)[0]; vr=rms(fr[fr>10**(-32/20)])
music=np.zeros((2,N))
def place(p,off,a,b,fi,fo):
    y=load(p); s=int(off*sr); i=int(a*sr); j=min(N,int(b*sr))
    seg=y[:,s:s+j-i].copy(); n=seg.shape[1]
    seg*=vr*10**(-17/20)/rms(seg)
    a_=max(1,int(fi*sr)); b_=max(1,int(fo*sr))
    seg[:,:a_]*=np.sin(np.linspace(0,np.pi/2,a_)); seg[:,-b_:]*=np.cos(np.linspace(0,np.pi/2,b_))
    music[:,i:i+n]+=seg
place("cue1_setup_1.mp3",2.74,0,13.45,0.02,0.3)
place("cue2_build_1.mp3",4.90,13.15,36.35,0.3,0.25)
place("cue3_reveal_2.mp3",2.93,38.25,D,0.3,0.35)
import scipy.ndimage as nd
place("cue2_build_1.mp3",4.90+36.2-13.15,36.15,38.45,0.25,0.25)
# even out sudden quiet spots (half-strength levelling, at most 8 dB)
env=np.sqrt(nd.uniform_filter1d((music**2).mean(0),int(0.4*sr))+1e-9); tgt=np.median(env)
music*=np.clip((tgt/env)**0.6,10**(-6/20),10**(9/20))
t=np.arange(N)/sr
def duck(a,b,db,r): music[:]*=10**(np.interp(t,[a-r,a,b,b+r],[0,db,db,0])/20)
duck(17.3,18.5,-6,0.15); duck(36.4,38.3,-3,0.5)
# one soft drum accent exactly on every cut
cuts=[0,2.6,4.1,7.4,11.3,13.333,17.4,23.8,24.8,28.6,32.6,33.5,36.2,38.4,39.1,45.7,47.1,48.2,53.9,54.4,60.2]
L=int(0.22*sr); x=np.arange(L)/sr; rng=np.random.default_rng(7)
hit=np.sin(2*np.pi*(70*x+60*(1-np.exp(-x*30))/30))*np.exp(-x*22)+0.5*rng.standard_normal(L)*np.exp(-x*90)
hit[:96]*=np.linspace(0,1,96); hit*=vr*10**(-6/20)/np.abs(hit).max()*2.2
for c in cuts:
    i=int(round(c*sr)); n=min(L,N-i); music[:,i:i+n]+=hit[:n]*(10**(-10/20) if c==17.4 else 1)
mix=v+music
sf.write("music_as_mixed.wav",music.T,sr); sf.write("mix_raw.wav",mix.T,sr,subtype="FLOAT")
T=librosa.onset.onset_detect(y=librosa.resample(music.mean(0),orig_sr=sr,target_sr=22050),sr=22050,hop_length=128,units="time")
print("cuts with a hit within 70 ms:",sum(np.min(np.abs(T-c))<0.07 for c in cuts[1:]),"of",len(cuts)-1)
e=20*np.log10(librosa.feature.rms(y=music.mean(0),frame_length=4800,hop_length=2400)[0]+1e-9)
print("audible %",round(100*np.mean(e>-45)),"| lowest 2s-58s:",round(float(e[40:1160].min())),"| voice-music dB",round(20*np.log10(vr/np.sqrt(np.mean(music**2)))))
