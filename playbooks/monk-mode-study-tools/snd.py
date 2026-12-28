import numpy as np,json,librosa,subprocess
J=json.load(open('../camera.json')); N='C C# D D# E F F# G G# A A# B'.split()
def keyof(c):
    M=[6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88];m=[6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17]
    return max((np.corrcoef(np.roll(p,k),c)[0,1],N[k]+n) for k in range(12) for p,n in((M,' major'),(m,' minor')))
tot={}
for v in range(1,5):
    y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i ../v{v}.mp4 -ac 1 -ar 22050 -f f32le -',shell=True,capture_output=True).stdout,np.float32); sr=22050; T=len(y)/sr
    H,P=librosa.effects.hpss(y,margin=2.0); ch=librosa.feature.chroma_cqt(y=H,sr=sr,hop_length=2048)
    print(f'\nFILM {v}  key overall',keyof(ch.mean(1)))
    S=np.abs(librosa.stft(y,n_fft=2048,hop_length=512)); fr=librosa.fft_frequencies(sr=sr,n_fft=2048); db=lambda a:10*np.log10((a**2).sum(0)+1e-9)
    low,mid,high=db(S[fr<160]),db(S[(fr>=160)&(fr<2500)]),db(S[fr>=2500]); tt=np.arange(S.shape[1])*512/sr
    for a in range(0,int(T),12):
        k=(tt>=a)&(tt<a+12); c=ch[:,int(a*sr/2048):int((a+12)*sr/2048)]
        if k.sum()<100: continue
        r,kk=keyof(c.mean(1)); lv=20*np.log10(np.sqrt((y[int(a*sr):int((a+12)*sr)]**2).mean())+1e-9); print(f'{a//60}:{a%60:02d} {lv:6.1f}dB key {kk:9s}({r:.2f}) low {low[k].mean():.0f} mid {mid[k].mean():.0f} high {high[k].mean():.0f}',end=' | ' if (a//12)%2==0 else '\n')
    env=librosa.onset.onset_strength(y=y,sr=sr,hop_length=512); on=librosa.onset.onset_detect(onset_envelope=env,sr=sr,hop_length=512,units='frames',delta=.12); ot=on*512/sr
    strong=on[env[on]>np.percentile(env[on],60)]*512/sr
    ev={'hard cut':[k['t'] for k in J if k['v']==v and k['i']=='cut'],'fade to new day':[k['t'] for k in J if k['v']==v and k['i']=='fade-black']}
    for n,e in ev.items():
        hit=np.mean([np.min(abs(strong-t))<.1 for t in e]); base=np.mean([np.min(abs(strong-t))<.1 for t in np.random.default_rng(1).uniform(5,T-10,4000)]); tot.setdefault(n,[]).append((hit,base,len(e)))
        print(f'   {n}: {len(e)} joins, strong sound within 0.1 s on {hit:.0%} (by chance {base:.0%})')
    rms=librosa.feature.rms(y=y,frame_length=4096,hop_length=1024)[0]; rd=20*np.log10(rms+1e-6); q=rd<np.median(rd)-14; runs=[];s=None
    for i,b in enumerate(list(q)+[False]):
        if b and s is None: s=i
        if not b and s is not None:
            if (i-s)*1024/sr>.35: runs.append((round(s*1024/sr,1),round((i-s)*1024/sr,1)))
            s=None
    print('   near-silences (start, length):',runs[:24])
    d=np.diff(np.convolve(rd,np.ones(20)/20,'same')); 
json.dump(tot,open('snd.json','w'))
