import sys,numpy as np,cv2,OpenEXR
src,out,mode,ext=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]=='1'
im=cv2.imread(src).astype(np.float32)/255
with OpenEXR.File(src.replace('.png','.exr')) as f:
    ch={}
    for p in f.parts:
        for k,c in p.channels.items(): ch[k]=c.pixels
z=next(v for k,v in ch.items() if 'Depth' in k or k.endswith('.Z') or k=='Z');z=z[...,0] if z.ndim==3 else z
if z.shape!=im.shape[:2]: z=cv2.resize(z,(im.shape[1],im.shape[0]))
sky=z>50000
hz=np.array({'day':(.96,.90,.83),'dusk':(.60,.72,.95),'night':(.30,.17,.12)}[mode],np.float32)   # BGR haze
d=np.where(sky,0,z);k=(1150. if mode!='night' else 900.) if ext else (900. if mode!='night' else 1400.);s0=330. if ext else 30.
a=(1-np.exp(-np.maximum(0,d-s0)/k))*(.85 if ext else .6);a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.8)[...,None];im=im*(1-a)+hz*a
th=.80 if mode!='night' else .74;br=np.maximum(0,im-th)/(1-th)
g=sum(cv2.GaussianBlur(br,(0,0),s*im.shape[1]/1200)*w for s,w in((4,.10),(14,.10),(42,.10)));im=1-(1-im)*(1-np.clip(g*(1 if mode!='night' else 1.9),0,1))
l=im@np.array([.114,.587,.299],np.float32);im=l[...,None]+(im-l[...,None])*(1.14 if mode!='night' else 1.1);im=np.clip(im,0,1);im=im*(1+.10*(im-.5)*(1-np.abs(2*im-1)))
H,W=l.shape;yy,xx=np.mgrid[0:H,0:W];v=1-.13*(((xx/W-.5)**2+(yy/H-.5)**2)*2);im=np.clip(im*v[...,None],0,1)
bl=cv2.GaussianBlur(im,(0,0),1);im=np.clip(im+.35*(im-bl),0,1)
if ext and mode!='night':   # paint out the seam where the ground meets the sky
    rows=np.where(sky.mean(1)>.5)[0]
    if len(rows) and rows.max()>12:
        h=rows.max();a0,a1=max(0,h-34),min(H-1,h+16)
        base=cv2.GaussianBlur(im,(0,0),9);far=(cv2.blur((np.where(sky,60000,z)).astype(np.float32),(3,3))>2500)
        for y in range(a0,a1+1):
            t=(y-a0)/(a1-a0);t=t*t*(3-2*t);m=far[y][:,None];im[y]=np.where(m,base[a0]*(1-t)+base[a1]*t,im[y])
cv2.imwrite(out,(im*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86])
