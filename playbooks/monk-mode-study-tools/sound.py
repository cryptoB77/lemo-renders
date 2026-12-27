import subprocess, numpy as np, json
for n in range(1,5):
    r=subprocess.run(f'ffmpeg -hide_banner -nostats -i v{n}.mp4 -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr
    L=[l.strip() for l in r.split('Summary')[-1].splitlines() if any(k in l for k in ('I:','LRA:','Peak:'))]
    y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i v{n}.mp4 -ac 1 -ar 22050 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
    import librosa
    on=librosa.onset.onset_detect(y=y,sr=22050,units='time',backtrack=False,delta=.12); tempo=float(np.atleast_1d(librosa.beat.beat_track(y=y,sr=22050)[0])[0])
    H,P=librosa.effects.hpss(y); rms=librosa.feature.rms(y=y,frame_length=4096,hop_length=2205)[0]; db=20*np.log10(rms+1e-6)
    print(n,L,'tempo',round(tempo),'onsets/min',round(len(on)/len(y)*22050*60),'percussive share',round(float((P**2).sum()/(y**2).sum()),2),'level dB p10/p50/p90',np.percentile(db,[10,50,90]).round(1),'quiet(<-50dB) share',round(float((db<-50).mean()),2))
