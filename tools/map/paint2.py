"""Paints the ground (grass, water, paving, roads) as one picture for the 3D scene to sit on."""
import cv2, numpy as np
from shapely.geometry import Polygon
cv2.setNumThreads(2)
class Ground:
    def __init__(s,x0,y0,x1,y1,k=9,seed=3):
        s.o=(x0,y0); s.k=k; s.W,s.H=int((x1-x0)*k),int((y1-y0)*k); s.r=np.random.default_rng(seed)
        n=s.noise((180,60,22),(.5,.32,.18)); m=s.noise((30,9),(.6,.4)); s.im=s.ramp(n*.72+m*.28,("#6b9348","#86ab58","#9dbd6b")); s.wet=np.zeros((s.H,s.W),np.uint8); s.fine=s.noise((3,1.5),(.6,.4))
        s.im=s.im*(.93+.14*s.fine[...,None])
    def win(s,b,pad): x0,y0,x1,y1=b; return max(0,int((x0-pad-s.o[0])*s.k)),max(0,int((y0-pad-s.o[1])*s.k)),min(s.W,int((x1+pad-s.o[0])*s.k)+1),min(s.H,int((y1+pad-s.o[1])*s.k)+1)
    def noise(s,sizes,w,sh=None):
        H,W=sh or (s.H,s.W); a=np.zeros((H,W),np.float32)
        for z,q in zip(sizes,w): g=s.r.random((int(H/(z*s.k/4))+3,int(W/(z*s.k/4))+3)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1); g=(g-g.min())/(g.max()-g.min()); a+=q*cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)
        lo,hi=np.percentile(a[::9,::9],(3,97)); return np.clip((a-lo)/(hi-lo),0,1)
    def ramp(s,t,cols):
        c=np.array([[int(h[i:i+2],16) for i in (1,3,5)] for h in cols],np.float32); x=np.linspace(0,len(c)-1,256); lut=np.stack([np.interp(x,range(len(c)),c[:,j]) for j in range(3)],1).astype(np.float32); return cv2.remap(lut[None],np.clip(t,0,1).astype(np.float32)*255,np.zeros(t.shape,np.float32),cv2.INTER_LINEAR)
    def mask(s,g,w=None):
        w=w or (0,0,s.W,s.H); m=np.zeros((w[3]-w[1],w[2]-w[0]),np.uint8); f=lambda c:(((np.array(c)-s.o)*s.k-(w[0],w[1]))*16).round().astype(np.int32)
        for p in ([g] if g.geom_type=="Polygon" else g.geoms):
            if p.is_empty or p.geom_type!="Polygon": continue
            t=np.zeros_like(m); cv2.fillPoly(t,[f(p.exterior.coords)],255,cv2.LINE_AA,4)
            for h in p.interiors: cv2.fillPoly(t,[f(h.coords)],0,cv2.LINE_AA,4)
            m=np.maximum(m,t)
        return m
    @property
    def im(s): return s._im
    @im.setter
    def im(s,v): s._im=v.astype(np.float32,copy=False)
    def lay(s,g,cols,noise=(20,5),edge=.28,rim=None,shadow=.35,lines=None,gain=.12):
        """cols: colour ramp. lines: function that draws joints onto a 0..1 darkness layer"""
        if g.is_empty: return
        w=s.win(g.bounds,4)
        if w[2]<=w[0] or w[3]<=w[1]: return
        m=s.mask(g,w); im=s.im[w[1]:w[3],w[0]:w[2]]; fine=s.fine[w[1]:w[3],w[0]:w[2]]; a=(m/np.float32(255))[...,None].astype(np.float32); n=s.noise(noise,(.6,.4),m.shape); c=s.ramp(n,cols)*(1-gain/2+gain*fine[...,None])
        if lines is not None: L=np.zeros(m.shape,np.uint8); lines(L,lambda p:tuple(int(v) for v in (((np.array(p)-s.o)*s.k-(w[0],w[1]))*16))); c=c*(1-(L/np.float32(255))[...,None]*.5)
        bl=cv2.GaussianBlur(m,(0,0),s.k*1.1)/np.float32(255); inner=np.clip((bl-.5)*2,0,1)[...,None]; c=c*(1-edge*(1-inner)**2)
        if shadow: im*=1-shadow*np.clip(cv2.GaussianBlur(m,(0,0),s.k*1.0)[...,None]/np.float32(255),0,1)*(1-a)
        im[:]=im*(1-a)+c*a
        if rim:
            e=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((max(3,int(s.k*.7)),)*2,np.uint8)); e=(e/np.float32(255))[...,None]; rc=np.array([int(rim[i:i+2],16) for i in (1,3,5)],np.float32); im[:]=im*(1-e)+rc*e
        wt=s.wet[w[1]:w[3],w[0]:w[2]]; wt[m>127]=0
    def waves(s,c,m,d):
        lt=np.zeros((s.H,s.W),np.uint8); dk=np.zeros_like(lt); n=int((m>0).sum()/(s.k*s.k)/9); X=s.r.integers(0,s.W,n*4); Y=s.r.integers(0,s.H,n*4); q=0
        for x,y in zip(X,Y):
            if m[y,x]<128 or d[y,x]<1.2: continue
            w=s.r.uniform(1.6,4.2)*s.k; h=w*s.r.uniform(.1,.2); t=np.linspace(0,1,9); a=np.stack([x+(t-.5)*w,y-np.sin(t*3.1416)*h+np.sin(t*9)*h*.25],1); cv2.polylines(lt if q%3 else dk,[(a*16).astype(np.int32)],False,int(s.r.uniform(110,255)),max(1,int(s.k*s.r.uniform(.12,.3))),cv2.LINE_AA,4); q+=1
            if q>=n: break
        sh=np.clip(1.25-d/30,.45,1.1)[...,None]; a=(lt/np.float32(255))[...,None]*.42*sh; b=(dk/np.float32(255))[...,None]*.3; c=c*(1-b)+np.array([20,70,130],np.float32)*b; return c*(1-a)+np.array([190,236,246],np.float32)*a
    def water(s,g,wall="#b7a37d",wallh=2.2,cols=("#86dcd6","#45b4cf","#2388bd","#1c6aa8"),deep=26,sand=True):
        m=s.mask(g); a=(m/np.float32(255))[...,None].astype(np.float32)
        if sand: b=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((int(s.k*2.2),)*2,np.uint8)),(0,0),s.k*.6)/np.float32(255),0,1)[...,None]*.85; s.im=s.im*(1-b)+s.ramp(s.noise((8,2),(.6,.4)),("#c9b27e","#e2d0a0"))*b
        d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)/s.k; n=s.noise((26,8,3),(.5,.3,.2)); t=np.clip((d/deep)**.62+(n-.5)*.26,0,1); c=s.ramp(t,cols); c*=(.95+.1*s.noise((11,5),(.6,.4)))[...,None]; c=s.waves(c,m,d)
        fo=np.exp(-((d-.5)/.55)**2)[...,None]*.55; c=c*(1-fo)+np.array([226,244,244],np.float32)*fo; s.im=s.im*(1-a)+c*a
        if wallh:   # the bank you can see on the far side, because of the lean
            q=int(wallh*s.k); up=np.roll(m,q,0); up[:q]=0; w=((m>127)&(up<128)); wc=s.ramp(s.noise((5,1.5),(.6,.4)),(wall,wall)); yy=np.arange(s.H)[:,None]; s.im=np.where(w[...,None],wc*(.72+.2*s.fine[...,None]),s.im); sh=cv2.GaussianBlur((w*255).astype(np.uint8),(0,0),s.k*.9)/np.float32(255); s.im*=1-.35*(np.roll(sh,int(s.k*1.4),0)*(m>127)*(~w))[...,None]
        s.wet=np.where(m>127,255,s.wet)
    def tint(s,g,col,op=.5,blur=5):
        w=s.win(g.bounds,blur*3+2); a=cv2.GaussianBlur(s.mask(g,w),(0,0),blur*s.k)[...,None]/np.float32(255)*op; im=s.im[w[1]:w[3],w[0]:w[2]]; im[:]=im*(1-a)+np.array([int(col[i:i+2],16) for i in (1,3,5)],np.float32)*a
    def line(s,pts,col,w,dash=None):
        c=tuple(int(col[i:i+2],16) for i in (1,3,5)); P_=np.array(pts,float); wn=s.win((P_[:,0].min(),P_[:,1].min(),P_[:,0].max(),P_[:,1].max()),w+1)
        if wn[2]<=wn[0] or wn[3]<=wn[1]: return
        t=np.zeros((wn[3]-wn[1],wn[2]-wn[0]),np.uint8); f=lambda p:tuple(int(v) for v in (((np.array(p)-s.o)*s.k-(wn[0],wn[1]))*16))
        from shapely.geometry import LineString
        l=LineString(pts); seg=[]
        if dash: 
            q=0
            while q<l.length: seg.append((l.interpolate(q).coords[0],l.interpolate(min(l.length,q+dash[0])).coords[0])); q+=sum(dash)
        else: P=list(l.coords); seg=list(zip(P,P[1:]))
        for a,b in seg: cv2.line(t,f(a),f(b),255,max(1,int(w*s.k)),cv2.LINE_AA,4)
        a=(t/np.float32(255))[...,None].astype(np.float32); im=s.im[wn[1]:wn[3],wn[0]:wn[2]]; im[:]=im*(1-a)+np.array(c,np.float32)*a
    def save(s,p): cv2.imwrite(p+"_col.jpg",np.clip(s.im,0,255).astype(np.uint8)[...,::-1],[1,94]); cv2.imwrite(p+"_wet.png",s.wet)
