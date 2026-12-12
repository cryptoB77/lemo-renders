import sys, json, urllib.request; sys.path.insert(0,'/home/claude/automated-channels/tools')
import kie
url=open('still_url.txt').read().strip()
P=("One single unbroken continuous shot: a slow, steady aerial camera glides gently forward and downward into the Grand Canyon, descending steadily from the rim toward the winding green river below. The red and orange sandstone cliff walls rise on both sides as the camera sinks lower, parallax between the near cliffs and the far haze, warm golden light, one uninterrupted take with a constant slow speed and the same framing throughout, photorealistic.")
body={'model':'kling-3.0/video','input':{'prompt':P,'image_urls':[url],'sound':False,'duration':'5','aspect_ratio':'9:16','mode':'pro','multi_shots':False}}
t=kie.req('https://api.kie.ai/api/v1/jobs/createTask',body); print(t)
tid=t['data']['taskId']; open('clip2_task.txt','w').write(tid)
import time
for _ in range(120):
    time.sleep(10); d=kie.req('https://api.kie.ai/api/v1/jobs/recordInfo?taskId='+tid)['data']
    if d['state']=='success':
        u=json.loads(d['resultJson'])['resultUrls'][0]; urllib.request.urlretrieve(u,'clip2.mp4'); print('ok',u); break
    if d['state']=='fail': print('FAIL',d.get('failMsg')); break
