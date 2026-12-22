# finishing for the realistic stadium picture: distance haze, light bloom, gentle grade
import cv2,numpy as np,sys,OpenEXR
src,out=sys.argv[1:3];im=cv2.imread(src).astype(np.float32)/255;H,W=im.shape[:2]
ch={}
with OpenEXR.File(src.replace('.png','.exr')) as f:
    for p in f.parts:
        for k,c in p.channels.items(): ch[k]=c.pixels
z=next(v for k,v in ch.items() if 'Depth' in k or k.endswith('.Z') or k=='Z');z=z[...,0] if z.ndim==3 else z;z=cv2.resize(z,(W,H)) if z.shape!=(H,W) else z
sky=z>15000;d=np.where(sky,0,z);xx=np.mgrid[0:H,0:W][1]/W
near=np.array([.31,.215,.20],np.float32);left=np.array([.32,.27,.40],np.float32);hz=near+(left-near)*np.clip(1-xx*1.25,0,1)[...,None]**1.6
a=(1-np.exp(-np.maximum(0,d-470)/1500.))*.92;a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.8)[...,None];
hr=int(round(.0581*W));hc=cv2.GaussianBlur(np.repeat(im[hr-8:hr-3].mean(0)[None],8,0),(0,0),W/30)[0]   # true horizon row for this camera
low=sky&(np.mgrid[0:H,0:W][0]>hr-3);d=np.where(low,9000,d);sky=sky&~low
u=np.clip((d-550)/4000.,0,1);k_=((1-(1-u)**3))[...,None].astype(np.float32);rw=np.clip((np.mgrid[0:H,0:W][0]-hr)/(H*.11),0,1)[...,None].astype(np.float32);rw=rw*rw*(3-2*rw)
tgt=hc[None]*(1-rw*np.array([.44,.52,.60],np.float32));hz=hz*(1-k_)+tgt*k_;a=np.maximum(a,k_*.97);a=np.where(sky[...,None],0,a)
im=im*(1-a)+hz*a
br=np.maximum(0,im-.66)/.34;g=sum(cv2.GaussianBlur(br,(0,0),s*W/1500)*w for s,w in((2.5,.10),(9,.10),(30,.085),(90,.05)));im=1-(1-im)*(1-np.clip(g,0,1))
l=im@np.array([.114,.587,.299],np.float32);im=l[...,None]+(im-l[...,None])*1.10;im=np.clip(im,0,1);im=np.clip(im+.075*np.sin((im-.5)*np.pi)*(im*(1-im)*4)**.6*np.sign(1),0,1)
yy=np.mgrid[0:H,0:W][0]/H;v=1-.22*np.clip(((xx-.5)**2+(yy-.52)**2)*1.7-.08,0,1);im*=v[...,None]
b=cv2.GaussianBlur(im,(0,0),W/1700);im=np.clip(im+.38*(im-b),0,1);im+=np.random.default_rng(1).normal(0,.0035,(H,W,1)).astype(np.float32)
cv2.imwrite(out,(np.clip(im,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
