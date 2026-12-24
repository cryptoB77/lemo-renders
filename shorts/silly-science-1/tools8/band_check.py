"""silly-science-1 C12 M2 check: level in the phone band (300 Hz-4 kHz) over 200 ms at each hit, effects vs voice.
python3 -I tools8/band_check.py  (reads voice_en.wav, sound/sfx_stem.wav with the mix effects gain 0.15 and lowshelf)"""
import subprocess, numpy as np
def load(path, af):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",path,"-af",af,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
band = "highpass=f=300:poles=2,highpass=f=300:poles=2,lowpass=f=4000:poles=2,lowpass=f=4000:poles=2"
v = load("voice_en.wav", band); s = load("sound/sfx_stem.wav", "lowshelf=f=100:g=-6,volume=0.15," + band)
def lv(x, t, win=0.2): a = int(t*48000); seg = x[a:a+int(win*48000)]; return 10*np.log10(np.mean(seg**2)+1e-12)
def vref(t): return lv(v, max(0.0, t-0.4), 1.0)   # the voice around the hit
for name, f in [("men_1",630),("men_2",663),("flex",755),("gasp_jolt",96),("collar_hit",815),("dig1",905),("snap_hit",1142),("stop",1727),("pour",6),("drink",150),("fall1",1197)]:
    t = f/30; win = {"pour": 1.4, "drink": 0.5}.get(name, 0.2)
    print(f"{name:11s} f{f:5d}  effect {lv(s,t,win):6.1f} dB  voice {vref(t):6.1f} dB  effect-voice {lv(s,t,win)-vref(t):+5.1f}")
