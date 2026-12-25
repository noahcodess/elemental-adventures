"""Turns the 3D render into a drawing: thin ink lines where shapes meet, a little richer colour."""
import sys, os, numpy as np, cv2, OpenEXR
src,out=sys.argv[1:3]; ch={}; [ch.update({(k if "." in k or not p.name() else p.name()+"."+k):v for k,v in p.channels.items()}) for p in OpenEXR.File(src).parts]; names=list(ch)
if len(sys.argv)>3:   # lay a re-rendered patch over the full picture
    base={}; [base.update({(k if "." in k or not p.name() else p.name()+"."+k):np.array(v.pixels) for k,v in p.channels.items()}) for p in OpenEXR.File(sys.argv[3]).parts]
    zk=[n for n in ch if n.endswith("Depth.Z")][0]; ck=[n for n in ch if n.endswith("Combined")][0]; got=np.abs(ch[ck].pixels[...,:3]).sum(2)>0; ys,xs=np.where(got); y0,y1,x0,x1=ys.min()+3,ys.max()-2,xs.min()+3,xs.max()-2; print("patch",x0,y0,x1,y1)
    class Q: pass
    for n in list(ch):
        if n in base: v=base[n]; v[y0:y1,x0:x1]=ch[n].pixels[y0:y1,x0:x1]; q=Q(); q.pixels=v; ch[n]=q
def get(*keys):
    for n in names:
        if any(n.endswith(k) for k in keys): p=ch[n].pixels; return p.astype(np.float32)
    raise SystemExit("no pass "+str(keys)+str(names))
rgb=get("Combined.RGBA","Combined.RGB","Combined")[...,:3]; z=get("Depth.Z","Depth.V","Depth","Z"); z=z if z.ndim==2 else z[...,0]; nr=np.stack([get("Normal."+a) for a in "XYZ"],2); ix=get("IndexOB.X","Object Index.X","Object Index","IndexOB"); ix=ix if ix.ndim==2 else ix[...,0]
c=np.clip(rgb,0,None); c=np.where(c>.8,.8+.2*(1-np.exp(-(c-.8)/.2)),c); c=np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,None)**(1/2.4)-.055)
f=float(os.environ.get('FULLW',c.shape[1]))/2300; z=np.minimum(z,2000)
dz=np.maximum(np.abs(cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)),np.abs(cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)))/8; dn=sum(np.hypot(cv2.Sobel(nr[...,i],cv2.CV_32F,1,0,ksize=3),cv2.Sobel(nr[...,i],cv2.CV_32F,0,1,ksize=3)) for i in range(3))/8
e=np.maximum(np.clip((dz*f-.28)/.5,0,1),np.clip((dn-.16)/.32,0,1)*.62); leaf=cv2.dilate((ix>.5).astype(np.uint8),np.ones((3,3),np.uint8)); e=np.where(leaf>0,np.clip((dz*f-1.6)/2.2,0,1)*.35,e); e=cv2.GaussianBlur(e,(0,0),max(.45,.55*f))
ink=np.array([.16,.15,.24],np.float32); a=(np.clip(e,0,1)*.62)[...,None]; s=(c*255).clip(0,255).astype(np.uint8); s=cv2.bilateralFilter(s,5,18,3).astype(np.float32)/255
g=s.mean(2,keepdims=True); s=g+(s-g)*1.1; s=np.clip((s-.5)*1.05+.51,0,1); o=s*(1-a)+ink*a
cv2.imwrite(out,(np.clip(o,0,1)*255+.5).astype(np.uint8)[...,::-1])
