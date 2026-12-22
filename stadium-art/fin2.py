# finishing for the stadium picture: a real sunset sky, haze that hides the far distance, bloom and a gentle grade
import cv2,numpy as np,sys,OpenEXR
src,out=sys.argv[1:3];im=cv2.imread(src)[...,:3].astype(np.float32)/255;H,W=im.shape[:2];q=W/1700
ch={}
with OpenEXR.File(src.replace('.png','.exr')) as f:
    for p in f.parts:
        for k,c in p.channels.items(): ch[k]=c.pixels
z=next(v for k,v in ch.items() if 'Depth' in k or k.endswith('.Z') or k=='Z');z=z[...,0] if z.ndim==3 else z
Y,X=np.mgrid[0:H,0:W].astype(np.float32);HZ=float(sys.argv[3]) if len(sys.argv)>3 else 128.;HZ*=q;SX,SY=(float(sys.argv[4]) if len(sys.argv)>4 else 985)*q,HZ-13*q   # horizon row and the sun
BGR=lambda r,g,b:np.array([b,g,r],np.float32)
def ramp(x,s): xs=[a for a,_ in s];return np.stack([np.interp(x,xs,[c[k] for _,c in s]) for k in range(3)],-1).astype(np.float32)
# ── the sky ──  t: 0 at the horizon, 1 at the top of the picture
t=np.clip((HZ-Y)/HZ,0,1);near=np.exp(-((X-SX)/(620*q))**2)[...,None]
warm=ramp(t,[(0,BGR(1.0,.70,.34)),(.18,BGR(1.0,.60,.33)),(.42,BGR(.95,.47,.40)),(.70,BGR(.70,.38,.50)),(1,BGR(.42,.31,.56))]);cool=ramp(t,[(0,BGR(.93,.55,.42)),(.22,BGR(.82,.45,.45)),(.5,BGR(.60,.37,.53)),(.78,BGR(.38,.30,.55)),(1,BGR(.24,.24,.50))])
sky=warm*near+cool*(1-near)
rg=np.random.default_rng(11)
def fbm(sx,sy,o=6):   # stretched noise, like clouds seen edge-on
    n=np.zeros((H,W),np.float32);a=1
    for k in range(o):
        gw,gh=max(2,int(W/(sx*q)*2**k))+3,max(2,int(HZ/(sy*q)*2**k))+3;g=rg.random((gh,gw)).astype(np.float32);u=cv2.resize(g,(W,int(HZ)+4),interpolation=cv2.INTER_CUBIC);n[:u.shape[0]]+=u[:H]*a;a*=.55
    v=n[:int(HZ)];return (n-v.mean())/v.std()
hi=fbm(520,34);lo=fbm(300,15);band=fbm(900,60,3)
c1=np.clip((hi+.5*band-.15)*.85,0,1)*np.clip(t*3.2,0,1);c2=np.clip((lo-.55)*.9,0,1)*np.clip(t*7,0,1)*np.clip(1.15-t*1.5,0,1)
def edge(c,s): d=cv2.GaussianBlur(c,(0,0),s*q);return np.clip((np.roll(d,-int(max(1,3*q)),0)-d)*0+(d-np.roll(d,int(max(1,4*q)),0))*6,-1,1)   # lit from below
for c,s in((c1,2.2),(c2,1.6)):
    c=cv2.GaussianBlur(c,(0,0),.9*q);e=-edge(c,s);k_=int(6*q)+2;e[:k_]=e[k_]
    lit=ramp(t,[(0,BGR(1.0,.66,.36)),(.45,BGR(1.0,.50,.38)),(1,BGR(.92,.45,.50))]);sh=ramp(t,[(0,BGR(.72,.38,.36)),(.5,BGR(.46,.28,.42)),(1,BGR(.27,.22,.42))])
    m=np.clip(.30+.55*near[...,0]+.9*e,0,1)[...,None];col=sh*(1-m)+lit*m;a=(c*.80)[...,None];sky=sky*(1-a)+col*a
r=np.hypot(X-SX,(Y-SY));glow=np.exp(-r/(38*q))*.75+np.exp(-r/(130*q))*.36+np.exp(-((Y-SY)/(16*q))**2)*np.exp(-np.abs(X-SX)/(330*q))*.30
sky=1-(1-np.clip(sky,0,1))*(1-np.clip(glow[...,None]*BGR(1,.78,.42),0,1))
disc=np.clip((20*q-r)/1.6+.5,0,1)[...,None];dc=ramp(np.clip((SY+20*q-Y)/(40*q),0,1),[(0,BGR(1,.78,.40)),(1,BGR(1,.95,.74))]);cut=(1-.35*cv2.GaussianBlur(c2,(0,0),1.2*q))[...,None];sky=sky*(1-disc*cut)+dc*disc*cut
# a soft, far tree line that sits in the haze
n1=np.interp(np.arange(W)/q,np.arange(0,1800,9),rg.random(200))*1.8+np.interp(np.arange(W)/q,np.arange(0,1900,55),rg.random(35))*1.0;ln=HZ-(.5+n1)*q
tl=np.clip(Y-ln[None]+.5,0,1)[...,None]
# ── the ground: fades into the sunset instead of ending in a black field ──
HG=ramp(np.exp(-((X-SX)/(560*q))**2),[(0,BGR(.50,.31,.36)),(1,BGR(.86,.50,.32))]);far=sky*(1-tl*.8)+(HG*.74)*tl*.8
g=z>15000;d=np.where(g,1e5,z);above=(Y<HZ+2*q)
base=np.where((d>1700)[...,None],far,0)
fade=np.clip((HZ+165*q-Y)/(165*q),0,1);fade=(fade*fade*(3-2*fade))[...,None]        # by height on the picture, for the ground
haze=np.clip((d-430)/1250,0,1);haze=(haze**.8)[...,None]
bld=((d<1300)&(im@np.array([.114,.587,.299],np.float32)>0))   # buildings keep their shape: only light haze by distance
low=np.clip((Y-HZ)/(150*q),0,1);gc=HG*(.78-.42*low[...,None])
flat=z<15000;gz=86/np.maximum(np.tan(np.arctan((Y-H/2)/(W/2/np.tan(np.radians(24.5))))+np.arctan((86-2.5)/318)),1e-3);dv=np.sqrt(1+0*X);isg=(np.abs(gz/np.maximum(z*np.cos(np.arctan((Y-H/2)/(W/2/np.tan(np.radians(24.5))))),1e-3)-1)<.0)
ha=np.clip(haze*.95,0,1);o=im*(1-ha)+gc*ha
below=np.clip((Y-HZ+1.5*q)/(4*q),0,1)[...,None];o=np.where((d>1700)[...,None],far*(1-below)+gc*below,o)
sm=np.clip((d-1150)/550,0,1)[...,None];o=np.where((d<=1700)[...,None],o*(1-sm)+gc*sm,o)
mist=np.exp(-((Y-HZ-6*q)/(26*q))**2)[...,None]*np.clip((d-650)/900,0,1)[...,None];o=o*(1-.55*mist)+HG*1.08*.55*mist
im=np.clip(o,0,1)
# warm light in the air around the sun, over everything
air=np.exp(-np.hypot((X-SX)/1.9,Y-SY)/(150*q))[...,None]*.20;im=1-(1-im)*(1-air*BGR(1,.62,.30))
br=np.maximum(0,im-.70)/.30;g_=sum(cv2.GaussianBlur(br,(0,0),s*W/1500)*w for s,w in((2.5,.09),(9,.08),(30,.06)));im=1-(1-im)*(1-np.clip(g_,0,1))
l=im@np.array([.114,.587,.299],np.float32);im=l[...,None]+(im-l[...,None])*1.10;im=np.clip(im,0,1);im=np.clip(im+.07*np.sin((im-.5)*np.pi)*(im*(1-im)*4)**.6,0,1)
xx,yy=X/W,Y/H;im*=(1-.16*np.clip(((xx-.5)**2+(yy-.50)**2)*1.7-.08,0,1))[...,None]
b=cv2.GaussianBlur(im,(0,0),W/1700);im=np.clip(im+.38*(im-b),0,1);im+=np.random.default_rng(1).normal(0,.0035,(H,W,1)).astype(np.float32)
cv2.imwrite(out,(np.clip(im,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
