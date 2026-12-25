"""Joins a picture that was rendered in strips:  python3 strips.py wfinal"""
import sys,json,subprocess,cv2,numpy as np
n=sys.argv[1]; rows=json.load(open(n+"_rows.json")); H=rows[-1][1]; im=None
for i,(a,b) in enumerate(rows):
    subprocess.run([sys.executable,"ink.py",f"{n}_{i}.exr",f"{n}_{i}.png"],check=True); p=cv2.imread(f"{n}_{i}.png"); assert abs(p.shape[0]-(b-a))<=1,(p.shape,a,b); p=p[:b-a]
    if im is None: im=np.zeros((H,p.shape[1],3),np.uint8); im[a:a+len(p)]=p; end=a+len(p); continue
    ov=end-a; t=np.clip(np.linspace(-.3,1.3,ov),0,1)[:,None,None]; im[a:end]=(im[a:end]*(1-t)+p[:ov]*t+.5).astype(np.uint8); im[end:a+len(p)]=p[ov:]; end=a+len(p)
cv2.imwrite(n+".png",im); print(im.shape)
