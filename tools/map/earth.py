"""Element Earth. The plan is earth_plan.py; each area is its own file (e_front, e_fount, e_white, e_lib, e_paris)."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from ekit import *; from earth_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "o1"; GN="ge"; PLAT=[]; water=Point(-9999,0).buffer(1); ONLY=os.environ.get("ONLY","front,fount,white,lib,paris").split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=43); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
def flag(s,v=60,seed=5):   # big cut stones that don't line up
    def d(L,f):
        Q=random.Random(seed); y=BB[1]
        while y<BB[3]:
            h=Q.choice((s*.7,s,s*1.2)); dr(L,f,[(BB[0],y),(BB[2],y)],v); x=BB[0]+Q.uniform(0,s)
            while x<BB[2]: dr(L,f,[(x,y),(x,y+h)],v); x+=Q.choice((s,s*1.4,s*1.9))
            y+=h
    return d
def radial(cx,cy,rs,n,v=60):
    def d(L,f):
        for a,b_ in zip(rs,rs[1:]): dr(L,f,[(cx+a*math.cos(t),cy+a*math.sin(t)) for t in np.linspace(0,6.2832,120)],v); [dr(L,f,[(cx+a*math.cos(t),cy+a*math.sin(t)),(cx+b_*math.cos(t),cy+b_*math.sin(t))],v) for t in np.arange((rs.index(a)%2)*3.1416/n,6.283,6.2832/n)]
    return d
def fans(s,v=70):   # the scalloped cobbles of Paris streets
    def d(L,f):
        for i,y in enumerate(np.arange(BB[1]-s,BB[3]+s,s*.5)):
            for x in np.arange(BB[0]-s,BB[2]+s,s): xx=x+(i%2)*s/2; [dr(L,f,[(xx+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(3.5,5.9,7)],v if r>s*.4 else int(v*.6)) for r in (s*.5,s*.36,s*.22)]
    return d
def herring(s,v=60):
    def d(L,f):
        for i,y in enumerate(np.arange(BB[1],BB[3]+s,s)):
            for x in np.arange(BB[0]-s*2,BB[2],s*2): xx=x+(i%2)*s; dr(L,f,[(xx,y),(xx+s,y+s),(xx+2*s,y)],v)
    return d
def G(q,cols,lines=None,noise=(14,4),**k):   # paint one shape; lines draws its joints
    global BB
    if isinstance(lines,tuple): noise,lines=lines,None
    for z in polys(q.intersection(W0)):
        if z.area>.005: BB=[math.floor(v/12)*12 for v in z.bounds[:2]]+[z.bounds[2]+2,z.bounds[3]+2]; g.lay(z,cols,noise,lines=lines,**{**dict(edge=.16,shadow=.25),**k})
GRN=("#4f7d34","#639343","#7aa854"); BEDC=("#5c4a34","#6d5840","#7d6750"); GRA=("#cfc3ae","#ddd2bf","#e9dfce"); GRB=("#bdab90","#cbba9f","#d8c9b0")
G(W0.buffer(-1),("#42702f","#54843b","#699a49"),(16,5),edge=0,shadow=0)
# road
rdq=roadband.intersection(W0.buffer(-.5)); G(rdq,("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd")
G(MR.buffer(2.4).intersection(W0.buffer(-.5)),("#7fa84f","#9bbf66"),edge=.2,rim="#e6e3d8",shadow=.2)
for l in mrs: stripe(l,W_,.22,(3,4),None); [stripe(par(l,d),W_,.2,None,None) for d in (-3.9,3.9)]
[g.line([(704+i*2.3,669.4),(704+i*2.3,677.2)],W_,1.0) for i in range(28)]; [g.line([(704+i*2.3,682.8),(704+i*2.3,690.6)],W_,1.0) for i in range(28)]; G(sbox(703,677.4,768,682.6),GRA,flag(2.4),rim="#a8957a")
G(sbox(696,691.6,776,703).intersection(W0),GRA,flag(2.8),rim="#a8957a")
# tram track from the Omni
G(TRAM.buffer(3.4),("#8b8780","#989389","#a5a095"),None,rim="#c9c4b7"); [g.line(list(par(TRAM,o).coords),"#5e6166",.2) for o in (-.8,.8)]
# walkways: warm cut stone with darker bands along both edges
lay(U([west,east,wgate,fgate]),GRA,flag(3.0),rim="#a08a6c"); 
for l in (WW,EW): [g.line(list(par(l,d).coords),"#b39a78",.55) for d in (-5.1,5.1)]; [g.line(list(par(l,d).coords),"#8d7657",.14) for d in (-4.6,4.6)]
for l in (WW,EW):   # a round inlay every so often
    for t in np.arange(14,l.length-8,24): p=l.interpolate(t); G(p.buffer(2.7),GRB,radial(p.x,p.y,[0,1.2,2.7],10),rim="#8d7657",shadow=0); G(p.buffer(1.05),("#a9855a","#bd9a6c"),None,rim="#7d6543",shadow=0)
lay(outer,GRA,flag(3.0),rim="#a08a6c")
lay(RINGP,GRA,radial(FX,FY,[66,69.2,72.5,75.8,79],72),rim="#a08a6c")
for r,w,c in ((67.2,.8,"#b08d64"),(77.8,.8,"#b08d64"),(72.5,.3,"#8d7657")): g.line([(FX+r*math.cos(t),FY+r*math.sin(t)) for t in np.linspace(0,6.2832,200)],c,w)
for i in range(24): a=i*.2618+.1309; x,y=FX+72.5*math.cos(a),FY+72.5*math.sin(a); G(Point(x,y).buffer(2.5),GRB,radial(x,y,[0,1.1,2.5],10),rim="#8d7657",shadow=0); G(PC([(x+(2.1 if k%2==0 else .8)*math.cos(k*.7854+a),y+(2.1 if k%2==0 else .8)*math.sin(k*.7854+a)) for k in range(8)]),("#2f8f98","#46a9ae"),None,rim="#8d7657",edge=0,shadow=0)
G(Point(FX,FY).buffer(66),("#d9ccb4","#e6dac4"),radial(FX,FY,[49.2,52.4],60),edge=0)
# front plaza: a line of achievements in bronze, and a dark blue starry walk around the moon
lay(front.difference(moonw.buffer(.2)),GRA,flag(2.8,seed=8),rim="#a08a6c"); gx1,gy1=GLOBE[:2]; G(Point(gx1,gy1).buffer(18.6),GRB,radial(gx1,gy1,[11,13.2,15.8,18.6],40),rim="#8d7657",shadow=0)
for k in range(16): a=k*.3927; q=PC([(gx1+11.6*math.cos(a-.05),gy1+11.6*math.sin(a-.05)),(gx1+18*math.cos(a),gy1+18*math.sin(a)),(gx1+11.6*math.cos(a+.05),gy1+11.6*math.sin(a+.05))]); G(q,("#a9855a","#c09c6c"),None,edge=0,shadow=0)
G(sbox(733.8,586,736.2,596),("#a9855a","#c09c6c"),grid(1.2,70),edge=0,shadow=0); G(sbox(733.8,633,736.2,656),("#a9855a","#c09c6c"),grid(1.2,70),edge=0,shadow=0)
lay(moonw,("#18233f","#202e50","#2a3a62"),None,rim="#c9b48c"); Q=random.Random(4)
for _ in range(230):
    a,r=Q.uniform(0,6.283),Q.uniform(MOON[2]+1,MOON[2]+5); x,y=MOON[0]+r*math.cos(a),MOON[1]+r*math.sin(a); s=Q.choice((.09,.1,.13,.22)); G(Point(x,y).buffer(s),("#fff6d8","#ffffff"),None,edge=0,shadow=0,rim=None)
lay(Point(PAD).buffer(7.4),("#8f9294","#a2a5a6"),radial(PAD[0],PAD[1],[2,4.5,7.4],16),rim="#d9b13a")
# Liberty Square brick, with stone sidewalks
BRK=("#a86f52","#b98065","#c79379"); lay(U([street,ave,npl,links]),BRK,herring(.75,55),rim="#d9cdb6")
[G(q,GRA,flag(1.8),rim="#b8a88c",shadow=.1) for q in (sbox(604,234.7,858,237.6),sbox(746,244.9,858,247.8),sbox(604,244.9,724.4,247.8),sbox(726.2,248,729,302),sbox(741,248,743.8,302))]; G(Point(735,241.2).buffer(5.2),GRB,radial(735,241.2,[0,2,3.6,5.2],20),rim="#7d3f33",shadow=0); q=PC([(735+(4.6 if k%2==0 else 1.8)*math.sin(k*.62832),241.2-(4.6 if k%2==0 else 1.8)*math.cos(k*.62832)) for k in range(10)]); G(q,("#24406b","#31528a"),None,edge=0,shadow=0,rim="#e9dfce")
G(Point(735,282).buffer(5),GRB,radial(735,282,[0,3,5],18),rim="#7d3f33",shadow=0)
yards=U([sbox(694,249,726,302),sbox(744,249,776,302)]); lay(yards,("#8d8475","#9d9484"),bond(1.6,.8,50),rim=None)
# White House drives and lawn garden
lay(slawn,GRN,None,rim=None); lay(sdrive,GRA,flag(1.6),rim="#b8a88c")
# Paris: fan cobbles, stone sidewalks and an inlaid star under the tower
COB=("#8f877b","#a09789","#b0a797"); lay(pst,COB,fans(2.4,62),rim="#d9ccb4")
nl,sl_=off(PS,-PHW+1.5),off(PS,PHW-1.5); [G(l.buffer(1.5,cap_style=2).difference(WLK),("#c7b99f","#d6c9b1"),flag(1.5),rim="#a3947a",shadow=.15) for l in (nl,sl_)]
G(ell(492,331,9,5.5),GRB,radial(492,331,[0,2,4,6,9],20),rim="#7d7568",shadow=0)
lay(inP.difference(pst).buffer(-.2),("#8f8674","#a09684"),bond(1.4,.7,50),rim=None); lay(FLYP,COB,fans(2.4,62),rim="#d9ccb4")
yardN=PC([(588,300),(604,304),(640,316),(640,346),(612,342),(588,334)]); lay(yardN,("#8f8674","#a09684"),bond(1.4,.7,50),rim=None); lay(Point(CIR[:2]).buffer(25.5),("#b59a72","#c7ad84"),radial(CIR[0],CIR[1],[22,23.8,25.5],60),rim="#8d7657")
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
yy_,xx_=np.mgrid[0:1,0:1]
def SINK(H):   # the fountain sits in a shallow bowl
    h,w=H.shape; yy,xx=np.mgrid[0:h,0:w]; r=np.hypot(G0[0]+xx/3-FX,G0[1]+yy/3-FY); return np.where(r<66.6,-2.9*np.clip((66.6-r)/1.6,0,1),H).astype(np.float32)
exec(open("common_terrain.py").read().replace("zat=lambda","Hm=SINK(Hm)\nzat=lambda",1)); solid=[]; BLD=[]
for nm_ in ("front","fount","white","lib","paris"):
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"e_{nm_}.py").read(),f"e_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("e_plants.py").read(),"e_plants.py","exec"))
exec(open("common_render.py").read())
