import sys, json; sys.path.insert(0,'/home/claude/automated-channels/tools')
import kie, urllib.request
P=("Photorealistic vertical aerial photograph taken from the South Rim of the Grand Canyon at golden hour. The camera hovers just above the rim edge at the very top-left of the frame, looking down and forward into the vast canyon. Layered red, orange and cream sandstone cliffs drop away in steep terraces toward the narrow green Colorado River far below at the centre bottom, with long warm shadows across the canyon walls and soft haze in the distance. Natural, sharp, cinematic landscape photo, no people, no buildings, no text.")
url=kie.image('nano-banana-pro',{'prompt':P,'aspect_ratio':'9:16','resolution':'2K','output_format':'png'})
open('still_url.txt','w').write(url); print(url)
urllib.request.urlretrieve(url,'still.png')
