#!/usr/bin/env python3
"""Builds the ONE music bed for crow-court from the 5 approved cues (take 1). $0, no generation.
usage: make_bed.py VOICE.wav MUSIC_DIR OUT.wav     cue times are the approved ones; twist = frame 1198 (39.93 s)
Prints each cue's place and its first measured hit. Levels: every cue is set to the same loudness; sound.py sets the final distance to the voice."""
import sys,os,subprocess,re,numpy as np,librosa,soundfile as sf
V,MD,OUT=sys.argv[1:4]; SR=48000; v,_=librosa.load(V,sr=SR); N=len(v); M=np.zeros(N)
P=[("1-court",0.0,24.48,.25),("2-inspection",24.38,37.80,.03),("3-reveal",1198/30,41.90,.35),("4-science",42.95,55.62,.30),("5-escape",55.60,N/SR,.004)]
def lufs(a):
    sf.write("/tmp/_c.wav",a,SR); e=subprocess.run(["ffmpeg","-nostats","-i","/tmp/_c.wav","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
for n,a,b,fade in P:
    f=[x for x in sorted(os.listdir(MD)) if x.startswith(n)][0]; m,_=librosa.load(os.path.join(MD,f),sr=SR)
    o=librosa.onset.onset_detect(y=m[:SR*3],sr=SR,units="time"); h=float(o[0]) if len(o) else 0.0
    s=max(0,h-.01); L=int(round((b-a)*SR)); c=m[int(s*SR):int(s*SR)+L].copy(); c*=10**((-30-lufs(c if L>SR*4 else np.tile(c,3)))/20)
    k=int(fade*SR); c[-k:]*=np.linspace(1,0,k); i=int(round(a*SR)); c=c[:N-i]; M[i:i+len(c)]+=c
    print(f"{n}: film {a:.2f}-{b:.2f} s, starts {s:.2f} s into {f}, first hit lands at {a+h-s:.2f} s")
i,j=int(27.74*SR),int(29.80*SR); e=int(.15*SR); g=np.ones(N); g[i:j]=.45; g[i-e:i]=np.linspace(1,.45,e); g[j:j+e]=np.linspace(.45,1,e); M*=g
sf.write(OUT,np.stack([M,M],1),SR,subtype="PCM_24"); print("wrote",OUT,round(N/SR,2),"s")
