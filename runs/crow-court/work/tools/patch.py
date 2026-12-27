# is the sun patch the brightest area behind the boy's head? compares it with the sky, in L*, on the hook view (540x960)
import sys, numpy as np
from PIL import Image
def L(a):
    c=a/255.; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); y=c@np.array([.2126,.7152,.0722]); return np.where(y>.008856,116*np.cbrt(y)-16,903.3*y)
im=L(np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((540,960)),float))
p=im[150:380,275:350]; s=im[0:300,60:225]
print(f'patch L median {np.median(p):.0f}; sky (x60-225,y0-300) L median {np.median(s):.0f}, p90 {np.percentile(s,90):.0f}')
