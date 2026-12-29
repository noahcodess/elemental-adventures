"""Celestial Park. The plan is cel_plan.py; c_kit (water, domes and small things), c_water (every fountain), c_build (buildings), c_arrive (gate, buses, rideshare, lot), c_lawn (lawns, grills), c_plants."""
import sys, time, os, cv2, json, re, numpy as np
from shapely.prepared import prep
from ekit import *; from cel_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "c1"; GN="gc"; PLAT=[]; MODS=("water","build","arrive","lawn"); ONLY=os.environ.get("ONLY",",".join(MODS)).split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=12); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
HOTEL=os.environ.get('HOTEL'); LOTS=os.environ.get('LOTS'); _gt=g.tint; _gl=g.lay
def _in(q): b=q.bounds; return len(b)==4 and b[2]>G0[0]+6 and b[0]<G0[2]-6 and b[3]>G0[1]+6 and b[1]<G0[3]-6
g.tint=lambda q,*a,**k:_gt(q,*a,**k) if _in(q) else None; g.lay=lambda q,*a,**k:_gl(q,*a,**k) if _in(q) else None   # nothing to paint outside the picture
exec(open("common_ground.py").read()); _s=open("earth.py").read(); exec(_s[_s.index("def flag("):_s.index("GRN=(")])
def mow(a,s=2.6,v=34):   # the stripes a mower leaves
    def d(L,f): x0,y0,x1,y1=BB; c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); m=((x0+x1)/2,(y0+y1)/2); r=math.hypot(x1-x0,y1-y0); [dr(L,f,[(m[0]+u*-q-c*r,m[1]+u*c-q*r),(m[0]+u*-q+c*r,m[1]+u*c+q*r)],v,max(1,int(s*.5*g.k))) for u in np.arange(-r,r,s)]
    return d

G(W0.buffer(-1).difference(FIELD),("#33682c","#437a35","#588f41"),(16,5),edge=0,shadow=0)
LAWN=("#64a63d","#72b548","#82c455"); G(GARD.difference(SEA),LAWN,mow(24,3.4,20),(18,6),edge=.05,shadow=0)
g.water(SEA,deep=24,wallh=0); WT=("#7fd0f2","#3b9be0","#2369c4","#17489a")
# ── roads and the lot, painted like the Harbor's
rl=U([rd,lots]); g.lay(rd,("#6f7278","#7d8086"),(18,4),edge=.2,rim="#d6d3c8"); g.lay(lots,("#767a80","#868a8f"),(22,4),edge=.12,rim="#d6d3c8")
jx=U([Point(x,120).buffer(8) for x in (LX2 if LOTS else (-108,-44))]+[lots.buffer(3),BLO.buffer(2)]); RL=LineString([(-600 if LOTS else -260,120),(14,120)])
for d in (-.28,.28): stripe(par(RL,d),Y_,.18,None,None)
for d in (-4.9,4.9): stripe(par(RL,d),W_,.2)
for l in DRV+[DRN]+(DRV2+DRN2 if LOTS else []): [stripe(par(l,d),Y_,.18) for d in (-.26,.26)]
for x in (LX2 if LOTS else (-108,-44)): zebra(x,111.9,8,"x"); arrow(x-2,104,-90); arrow(x+2.4,104,90)
for x in (-150,-76,-20): arrow(x,122,0); arrow(x+14,117,180)
lc=list(ell(*BL,30.6,20).exterior.coords); g.line(lc,W_,.18,(2.4,2.4)); lc=list(ell(*BL,34.4,23.9).exterior.coords); g.line(lc,W_,.18)
for t in (200,320,20): a=math.radians(t); arrow(BL[0]+30.6*math.cos(a)*.93,BL[1]+20*math.sin(a)*.93,math.degrees(math.atan2(-20*math.cos(a),30.6*math.sin(a))),.9)
rs_=LineString(RS); [stripe(par(rs_,d),W_,.18,(2.4,2.4) if d==0.01 else None,None) for d in (.01,4.1,-4.1)]; arrow(42,-38,90); arrow(106,-30,-90)
lot(LA,(),lambda x,y,s:x>-52 and y>8 and s>0); lot(LB,(),lambda x,y,s:x>-44 and y<56 and s<0); zebra(-133.6,30,8.6,"x")
if LOTS: [(lot(p_[0],(),lambda x,y,s:False),lot(p_[1],(),lambda x,y,s:False)) for p_ in LCP]; [zebra(-133.6-d_,30,8.6,"x") for d_ in SH]
if HOTEL: exec(open('c_hotel.py').read().split('#@@@')[1])
# ── the walkways: pale stone, a thin line of blue and brass along every edge
CRM=("#dcd5c7","#e8e1d4","#f2ede2"); BLU=("#8fa8c4","#a3bad2"); BRS="#b98f45"; RM="#a99c86"
lay(paths,CRM,flag(3.2,34),rim=RM); in_=paths.buffer(-1.0); [g.line(list(l.coords),"#a9bccf",.26) for z in polys(in_) for l in [z.exterior]+list(z.interiors) if l.length>12]; in2=paths.buffer(-1.62); [g.line(list(l.coords),BRS,.13) for z in polys(in2) for l in [z.exterior]+list(z.interiors) if l.length>12]
lay(walks,("#d6d0c3","#e2dccf","#ece7db"),None,rim=RM)
def orbit(c,rx,ry,seed,hub=.26):   # a round plaza: rings like orbits, with small planets on them
    Q=random.Random(seed); G(ell(*c,rx,ry),("#d2dbe4","#dde5ec"),radial(*c,[0,rx*.5,rx],36,26),rim="#8fa3b8",shadow=.03,edge=.08); G(ell(*c,rx*.93,ry*.93),CRM,radial(*c,[rx*.3,rx*.62,rx*.93],36,26),rim=None,shadow=0)
    for q in (.78,.60,.42): g.line([(c[0]+rx*q*math.cos(t),c[1]+ry*q*math.sin(t)) for t in np.linspace(0,6.2832,90)],"#7f97b3" if q!=.60 else BRS,.26)
    for q,cs in ((.78,(("#3a5f9e","#4a72b4"),1.05)),(.60,(("#b98f45","#d0a656"),.8)),(.42,(("#7a5fb0","#8f74c6"),.62)),(.78,(("#c9824f","#dc9862"),.7))): t=Q.uniform(0,6.28); G(Point(c[0]+rx*q*math.cos(t),c[1]+ry*q*math.sin(t)).buffer(cs[1]),cs[0],None,rim="#5f6f86",shadow=0,edge=.05)
    G(ell(*c,rx*hub,ry*hub),("#35538a","#4567a4"),None,rim=BRS,shadow=0,edge=.1); [G(PC([(c[0]+rx*hub*.86*(1 if k%2==0 else .4)*math.cos(k*.7854),c[1]+ry*hub*.86*(1 if k%2==0 else .4)*math.sin(k*.7854)) for k in range(8)]),("#e6c878","#f0d892"),None,rim=None,shadow=0,edge=0)]

def swirl(c,R_,seed,hub):   # the big plazas: wide overlapping circles of soft colored stone, thin brass orbits and one long comet needle
    Q=random.Random(seed); D_=Point(c).buffer(R_,64); G(D_,("#d9dde2","#e4e7ea"),radial(*c,[R_*.35,R_*.62,R_],44,24),rim="#8fa3b8",shadow=.03,edge=.06); G(Point(c).buffer(R_*.93,64),CRM,radial(*c,[R_*.3,R_*.6,R_*.93],44,22),rim=None,shadow=0,edge=0)
    CL=(("#c7d3df","#d3dde7"),("#e3cbb2","#ecd8c2"),("#cfd9d3","#dbe4de"),("#d5cbe0","#e0d8ea"))
    for i in range(7): a=Q.uniform(0,6.28); r=R_*Q.uniform(.24,.46); q=R_*Q.uniform(.30,.62); z=Point(c[0]+q*math.cos(a),c[1]+q*math.sin(a)).buffer(r,48).intersection(Point(c).buffer(R_*.92,64)); G(z,CL[i%4],None,rim="#a9b3bf",shadow=0,edge=.03)
    for q in (.86,.68,.5): g.line([(c[0]+R_*q*math.cos(t),c[1]+R_*q*math.sin(t)) for t in np.linspace(0,6.2832,110)],BRS if q==.68 else "#7f97b3",.3)
    for q,cs,r in ((.86,("#3a5f9e","#4a72b4"),.05),(.68,("#b98f45","#d0a656"),.04),(.5,("#7a5fb0","#8f74c6"),.035),(.86,("#c9824f","#dc9862"),.035)): t=Q.uniform(0,6.28); G(Point(c[0]+R_*q*math.cos(t),c[1]+R_*q*math.sin(t)).buffer(R_*r),cs,None,rim="#5f6f86",shadow=0,edge=.05)
    G(Point(c).buffer(R_*hub,48),("#2f4f8a","#3d61a0"),None,rim=BRS,shadow=0,edge=.1); [G(PC([(c[0]+R_*hub*.9*(1 if k%2==0 else .38)*math.cos(k*.3927),c[1]+R_*hub*.9*(1 if k%2==0 else .38)*math.sin(k*.3927)) for k in range(16)]),("#e6c878","#f0d892"),None,rim=None,shadow=0,edge=0)]
swirl(C0,C0R-1.5,5,.24); swirl(C1,C1R-1.4,8,.26)
for i,(c,a,b_) in enumerate(NODES[1:]): orbit(c,a-2.4,b_-2.2,i)
for i,x in enumerate(np.arange(16,120,33)): orbit((x,30+4*(x+12)/178),5.6,5.6,20+i,.3)
# the ring around the Orrery Fountain, marked like the dial of an old star clock
for r_,c_ in ((ORW-.4,("#d2dbe4","#dde5ec")),(ORW-1.6,CRM)): G(Point(OR).buffer(r_,64),c_,radial(*OR,[36,39.4,ORW],72,30),rim="#8fa3b8",shadow=.03,edge=.06)
for i in range(72): a=i*.08727; r0=37.4 if i%6 else 36.2; g.line([(OR[0]+r0*math.cos(a),OR[1]+r0*math.sin(a)),(OR[0]+38.8*math.cos(a),OR[1]+38.8*math.sin(a))],BRS if i%6==0 else "#7f97b3",.42 if i%6==0 else .2)
G(Point(OR).buffer(ORT+.4,64),("#cfc8ba","#ded8cb"),None,rim=RM,shadow=0)
# ── lawns
for i,t in enumerate(MLT): G(t,("#58a836","#66b741","#77c74f"),mow(0 if i%2 else 90,2.2,34),(9,3),edge=.06,rim="#4f8f35",shadow=.05)
for i,t in enumerate(SLT): c=t.centroid; G(t,("#58a836","#66b741","#77c74f"),mow(math.degrees(math.atan2(c.y-358,c.x-110))+(0 if i%2 else 90),2.2,34),(9,3),edge=.06,rim="#4f8f35",shadow=.05)
for i,t in enumerate(GRT): G(t,("#5ca639","#69b344","#79c251"),mow(0 if i%2 else 90,2.2,30),(9,3),edge=.06,rim="#4f8f35",shadow=.05)
# ── pools: man-made, clear and deep blue, with a clean stone edge and lights like stars on the bottom
QW=random.Random(5)
def stars(q,n):
    x0,y0,x1,y1=q.bounds; k=0; P_=[]
    while k<n: 
        x,y=QW.uniform(x0,x1),QW.uniform(y0,y1); k+=1
        if q.contains(Point(x,y)): r=QW.choice((.06,.07,.08,.10,.13)); g.tint(Point(x,y).buffer(r*1.6),"#a9dcff",.4,.10); g.tint(Point(x,y).buffer(r),"#ffffff",.9,.02); P_.append((x,y))
    for _ in range(n//22):   # a few constellations
        if len(P_)<4: break
        a=QW.choice(P_); c=sorted(P_,key=lambda p:(p[0]-a[0])**2+(p[1]-a[1])**2)[1:QW.choice((3,4,5))]; [g.line([p,q_],"#7fb6e2",.07) for p,q_ in zip([a]+c,c)]
def pond(q,cols=WT,deep=13,n=None,rim=True):
    if rim: G(q.buffer(.95),("#cfc8ba","#ded8cb"),None,rim="#8f8672",shadow=.25)
    g.water(q,wall="#8fa0b4",wallh=.55,cols=cols,deep=deep,sand=False); stars(q.buffer(-.8),n if n is not None else int(q.area/16)) if n!=0 else None

FOAM=lambda x,y,r,o=.6:g.tint(Point(x,y).buffer(r),"#ffffff",o,.28)
for p in POOLS: pond(p,WT,13)
pond(CRES,WT,5,40)
for (x,y,r) in PLP: [g.line([(x+r*q*math.cos(t),y+r*q*math.sin(t)) for t in np.linspace(0,6.2832,80)],"#7cc0ee",.16) for q in (.42,.7)]
if HOTEL: exec(open('c_hotel.py').read().split('#@@@')[2])
# splash plaza: a star of blue stone where jets come right out of the ground
sx_,sy_,sr_=SPL; G(Point(sx_,sy_).buffer(sr_+1.4,48),CRM,radial(sx_,sy_,[4,8,12],32,30),rim=RM,shadow=.05); G(Point(sx_,sy_).buffer(sr_,48),("#7fb4d8","#95c5e4"),radial(sx_,sy_,[2.6,5.2,7.8,sr_],32,40),rim=BRS,shadow=0)
G(PC([(sx_+(sr_*.94 if k%2==0 else sr_*.42)*math.sin(k*.3927),sy_-(sr_*.94 if k%2==0 else sr_*.42)*math.cos(k*.3927)) for k in range(16)]),("#35538a","#4567a4"),None,rim=BRS,shadow=0,edge=.05); G(Point(sx_,sy_).buffer(2.2),("#e2bd62","#efcf7e"),None,rim=None,shadow=0)
# the walled garden: white gravel in circles, dark earth for the night flowers
x_,y_,rx_,ry_=GEC; G(ell(x_,y_,rx_-1,ry_-1),("#5a4a3c","#6b5a49"),None,(4,1),rim=None,shadow=.1)
for a,c_ in ((.92,("#e4dfd4","#efebe2")),(.80,("#5a4a3c","#6b5a49")),(.64,("#e4dfd4","#efebe2"))): G(ell(x_,y_,rx_*a,ry_*a),c_,None,(3,1),rim="#9b8f7c",shadow=.05,edge=.05)
for a in (90,180): t=math.radians(a); G(LineString([(x_+rx_*.6*math.cos(t),y_+ry_*.6*math.sin(t)),(x_+rx_*1.0*math.cos(t),y_+ry_*1.0*math.sin(t))]).buffer(1.6),("#e4dfd4","#efebe2"),None,rim=None,shadow=0,edge=0)
pond(CRES,WT,5,60)
# flower beds down the middle of the long walk, and beside the gate
BEDP=[ell(x,30+4*(x+12)/178,7.6,2.5) for x in (0,32.5,65.5,98.5)]+[ell(x,30,9,1.5) for x in (-112,-88,-64,-40)]+([ell(x-d_,30,9,1.5) for d_ in SH for x in (-112,-88,-64,-40)] if LOTS else [])+[ell(200,142,2.6,9)]+[ell(200,264,2.2,8),ell(200,286,2.0,6)]
[G(q,("#5a4632","#6d573f"),None,(2,1),rim="#efe9dc",shadow=.15,edge=.1) for q in BEDP]
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
WL=-1.1; water=SEA; _ct=open("common_terrain.py").read().replace("np.clip(dw/9,0,1)","np.clip(dw/2.6,0,1)"); _ct=_ct.replace("zat=lambda",'yy_,xx_=np.mgrid[0:shp[0],0:shp[1]]; tw_=np.clip((xx_/q+G0[0]+130)/60,0,1); Hm=((-4.2+3.1*tw_)*(1-np.clip(dw/(9-6.4*tw_),0,1))).astype(np.float32); del tw_; Hm=np.where((xx_/q+G0[0]-OR[0])**2+(yy_/q+G0[1]-OR[1])**2<(ORT+.5)**2,-3.4,Hm).astype(np.float32); del xx_,yy_\nzat=lambda',1); exec(_ct); solid=[]; TRACKW=[]
exec(compile(open("c_kit.py").read(),"c_kit.py","exec"))
if HOTEL:
    MODS+=('hotel',); ONLY+=['hotel']; _pt=put; put=lambda me,x,y,*a,**k:_pt(me,x,y,*a,**k) if x>288 else None
if LOTS: _pt=put; put=lambda me,x,y,*a,**k:_pt(me,x,y,*a,**k) if -445<x<-100 and y<160 else None
for nm_ in MODS:
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"c_{nm_}.py").read().split('#@@@')[-1],f"c_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("c_plants.py").read(),"c_plants.py","exec"))
exec(open("common_render.py").read().replace("camera(*VIEW,PX,samples=SPP);","camera(*VIEW,PX,samples=SPP); sc_.cycles.transparent_max_bounces=10;"))
