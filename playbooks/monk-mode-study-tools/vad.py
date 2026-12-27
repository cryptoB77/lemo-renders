import subprocess,numpy as np,torch
from silero_vad import load_silero_vad,get_speech_timestamps
m=load_silero_vad(onnx=True)
for n in range(1,5):
    y=np.frombuffer(subprocess.run(f'ffmpeg -v error -i v{n}.mp4 -ac 1 -ar 16000 -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy()
    s=get_speech_timestamps(torch.from_numpy(y),m,sampling_rate=16000,threshold=.5,return_seconds=True); print(n,'speech share',round(sum(x['end']-x['start'] for x in s)/(len(y)/16000),3),s[:6])
