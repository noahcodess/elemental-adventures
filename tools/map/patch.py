import sys,os,subprocess,cv2,numpy as np
part,FW,big,ox,oy=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); im=cv2.imread(big); S=3000/464
for i,B in enumerate(sys.argv[6:]):
    n=f"pt_{part}_{i}"; e=dict(os.environ,PART=part,CROP="1",BORDER=B,K="6"); subprocess.run([sys.executable,"-W","ignore",os.environ.get("SCRIPT","espn.py"),str(FW),"18",n],env=e,check=True,stdout=subprocess.DEVNULL); subprocess.run([sys.executable,"ink.py",n+".exr",n+".png"],env=dict(os.environ,FULLW=str(FW)),check=True)
    p=cv2.imread(n+".png"); x0,y0,x1,y1=map(float,B.split(",")); X,Y=round((x0-ox)*S),round((y0-oy)*S); best=None
    for dy in range(-3,4):
        for dx in range(-3,4):
            a,b=max(0,X+dx),max(0,Y+dy); q=im[b:b+p.shape[0],a:a+p.shape[1]]; h,w=min(q.shape[0],p.shape[0]),min(q.shape[1],p.shape[1]); d=np.median(np.abs(q[8:h-8:3,8:w-8:3].astype(int)-p[8:h-8:3,8:w-8:3]).sum(2)) + np.abs(q[8:h-8:3,8:w-8:3].astype(int)-p[8:h-8:3,8:w-8:3]).mean()
            if best is None or d<best[0]: best=(d,a,b,h,w)
    d,a,b,h,w=best; m=np.zeros((h+2,w+2),np.uint8); m[1:-1,1:-1]=1; m=np.clip(cv2.distanceTransform(m,cv2.DIST_L2,5)[1:-1,1:-1]/16,0,1)[...,None]
    if a==0: m[:, :20]=m[:,20:21]
    im[b:b+h,a:a+w]=(im[b:b+h,a:a+w]*(1-m)+p[:h,:w]*m+.5).astype(np.uint8); print(n,round(float(d),2),a-X,b-Y,flush=True); cv2.imwrite(n+"_v.jpg",cv2.resize(im[max(0,b-60):b+h+60,max(0,a-60):a+w+60],None,fx=.5,fy=.5,interpolation=3))
cv2.imwrite(big,im)
