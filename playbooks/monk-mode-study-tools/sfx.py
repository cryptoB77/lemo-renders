import numpy as np,librosa,subprocess,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
for v in range(1,5):
    y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i ../v{v}.mp4 -ac 1 -ar 32000 -f f32le -',shell=True,capture_output=True).stdout,np.float32); sr=32000
    S=np.abs(librosa.stft(y,n_fft=2048,hop_length=320)); f=librosa.fft_frequencies(sr=sr,n_fft=2048); L=20*np.log10(S+1e-4)
    bands={'low':(20,140),'mid':(300,2000),'high':(3500,12000)}; E={}
    for n,(a,b) in bands.items():
        m=L[(f>=a)&(f<b)]; fl=np.maximum(0,m-np.roll(m,3,1)).mean(0); fl[:6]=0; E[n]=fl
    out=[]
    for n,e in E.items():
        p=librosa.util.peak_pick(e,pre_max=8,post_max=8,pre_avg=60,post_avg=60,delta=e.std()*1.6,wait=8); out+=[(round(i/100,2),n,round(float(e[i]/e.std()),1)) for i in p]
    out.sort(); G=[]
    for t,n,s in out:
        if G and t-G[-1][0]<.06: G[-1][1].add(n); G[-1][2]=max(G[-1][2],s)
        else: G.append([t,{n},s])
    json.dump([[t,sorted(n),s] for t,n,s in G],open(f'sfx{v}.json','w'))
    print(v,'sound events',len(G),'per minute',round(len(G)/(len(y)/sr)*60),{k:sum(k in g[1] for g in G) for k in bands})
    fig,ax=plt.subplots(4,1,figsize=(24,15)); D=librosa.amplitude_to_db(librosa.feature.melspectrogram(y=y,sr=sr,n_fft=2048,hop_length=640,n_mels=96,fmax=14000)**.5,ref=1); T=len(y)/sr
    for i,a in enumerate(ax):
        s,e=i*T/4,(i+1)*T/4; k=slice(int(s*50),int(e*50)); a.imshow(D[:,k],origin='lower',aspect='auto',extent=[s,e,0,96],vmin=-45,vmax=18,cmap='magma'); a.set_xticks(range(int(s)+1,int(e)+1,2))
        for g in G:
            if s<=g[0]<e and g[2]>4: a.axvline(g[0],color='cyan',lw=.6,ymax=.08)
    plt.tight_layout(); plt.savefig(f'spec{v}.png',dpi=62); plt.close()
