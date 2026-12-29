"""Celestial Park. The plan is cel_plan.py; c_kit (fountains and small things), c_water (every fountain), c_build (buildings), c_lawn (lawns, grills, courts), c_plants."""
import sys, time, os, cv2, json, re, numpy as np
from shapely.prepared import prep
from ekit import *; from cel_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "c1"; GN="gc"; PLAT=[]; MODS=("water","build","lawn"); ONLY=os.environ.get("ONLY",",".join(MODS)).split(","); PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(71); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=57); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read()); _s=open("earth.py").read(); exec(_s[_s.index("def flag("):_s.index("GRN=(")])
def mow(a,s=2.6,v=34):   # the stripes a mower leaves
    def d(L,f): x0,y0,x1,y1=BB; c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); m=((x0+x1)/2,(y0+y1)/2); r=math.hypot(x1-x0,y1-y0); [dr(L,f,[(m[0]+u*-q-c*r,m[1]+u*c-q*r),(m[0]+u*-q+c*r,m[1]+u*c+q*r)],v,max(1,int(s*.5*g.k))) for u in np.arange(-r,r,s)]
    return d
G(W0.buffer(-1),("#33682c","#437a35","#588f41"),(16,5),edge=0,shadow=0)
LAWN=("#64a63d","#72b548","#82c455"); G(GARD.difference(SEA),LAWN,mow(24,3.4,20),(18,6),edge=.05,shadow=0)
g.water(SEA); WT=("#6cc4ee","#3b93da","#2468bd","#1b4c9c")
# ── the walkways: pale stone, a thin line of blue and brass along every edge
CRM=("#dcd5c7","#e8e1d4","#f2ede2"); BLU=("#8fa8c4","#a3bad2"); BRS="#b98f45"; RM="#a99c86"
lay(paths,CRM,flag(3.2,34),rim=RM); g_=lambda q,c,w:[g.line(list(l.coords),c,w) for z in polys(q) for l in [z.exterior]+list(z.interiors)]
in_=paths.buffer(-1.0); [g.line(list(l.coords),"#a9bccf",.26) for z in polys(in_) for l in [z.exterior]+list(z.interiors) if l.length>12]; in2=paths.buffer(-1.62); [g.line(list(l.coords),BRS,.13) for z in polys(in2) for l in [z.exterior]+list(z.interiors) if l.length>12]
lay(walks,("#d6d0c3","#e2dccf","#ece7db"),None,rim=RM)
def orbit(c,rx,ry,seed,hub=.26):   # a round plaza: rings like orbits, with small planets on them
    Q=random.Random(seed); G(ell(*c,rx,ry),("#d2dbe4","#dde5ec"),radial(*c,[0,rx*.5,rx],36,26),rim="#8fa3b8",shadow=.03,edge=.08); G(ell(*c,rx*.93,ry*.93),CRM,radial(*c,[rx*.3,rx*.62,rx*.93],36,26),rim=None,shadow=0)
    for q in (.78,.60,.42): g.line([(c[0]+rx*q*math.cos(t),c[1]+ry*q*math.sin(t)) for t in np.linspace(0,6.2832,90)],"#7f97b3" if q!=.60 else BRS,.26)
    for q,cs in ((.78,(("#3a5f9e","#4a72b4"),1.05)),(.60,(("#b98f45","#d0a656"),.8)),(.42,(("#7a5fb0","#8f74c6"),.62)),(.78,(("#c9824f","#dc9862"),.7))): t=Q.uniform(0,6.28); G(Point(c[0]+rx*q*math.cos(t),c[1]+ry*q*math.sin(t)).buffer(cs[1]),cs[0],None,rim="#5f6f86",shadow=0,edge=.05)
    G(ell(*c,rx*hub,ry*hub),("#35538a","#4567a4"),None,rim=BRS,shadow=0,edge=.1); [G(PC([(c[0]+rx*hub*.86*(1 if k%2==0 else .4)*math.cos(k*.7854),c[1]+ry*hub*.86*(1 if k%2==0 else .4)*math.sin(k*.7854)) for k in range(8)]),("#e6c878","#f0d892"),None,rim=None,shadow=0,edge=0)]
for i,(c,a,b_) in enumerate(NODES[:5]): orbit(c,a-2.4,b_-2.2,i)
orbit((169,-17),13,9.4,9); orbit((169,22),13,11,12)
# the ring around the Orrery Fountain, marked like the dial of an old star clock
for r_,c_ in ((41,("#d2dbe4","#dde5ec")),(39.6,CRM),(33.4,("#35538a","#4567a4")),(31.6,CRM)): G(Point(OR).buffer(r_,64),c_,radial(*OR,[27,33.4,41],72,30),rim="#8fa3b8",shadow=.03,edge=.06)
for i in range(72): a=i*.08727; r0=37.2 if i%6 else 35.2; g.line([(OR[0]+r0*math.cos(a),OR[1]+r0*math.sin(a)),(OR[0]+38.8*math.cos(a),OR[1]+38.8*math.sin(a))],BRS if i%6==0 else "#7f97b3",.42 if i%6==0 else .2)
for i in range(12): a=i*.5236+.2618; G(Point(OR[0]+36.6*math.cos(a),OR[1]+36.6*math.sin(a)).buffer(1.0),(("#3a5f9e","#4a72b4"),("#b98f45","#d0a656"),("#7a5fb0","#8f74c6"))[i%3],None,rim="#5f6f86",shadow=0,edge=.05)
# ── lawns
for i,t in enumerate(MLT): G(t,("#58a836","#66b741","#77c74f"),mow(-14 if i%2 else 76,2.2,34),(9,3),edge=.06,rim="#4f8f35",shadow=.05)
for i,t in enumerate(SLT): c=t.centroid; G(t,("#58a836","#66b741","#77c74f"),mow(math.degrees(math.atan2(c.y-344,c.x-55))+(0 if i%2 else 90),2.2,34),(9,3),edge=.06,rim="#4f8f35",shadow=.05)
for i,t in enumerate(GRT): G(t,("#5ca639","#69b344","#79c251"),mow(0 if i%2 else 90,2.2,30),(9,3),edge=.06,rim="#4f8f35",shadow=.05)
# ── basketball courts, painted like the night sky
G(COURT,("#5b6474","#687284"),None,rim="#c9c2b4",shadow=.1)
for (x,y),cs,kc in zip(CRT,(("#2b4a8c","#345699"),("#4a3a8c","#554499")),(("#4a3a8c","#554499"),("#2b4a8c","#345699"))):
    G(sbox(x-7.5,y-14,x+7.5,y+14),cs,None,(3,1),rim="#f1ede2",shadow=0,edge=.03); LN=lambda p,w=.16:g.line(p,"#f4f1e8",w)
    LN([(x-7.5,y),(x+7.5,y)]); LN([(x+1.8*math.cos(t),y+1.8*math.sin(t)) for t in np.linspace(0,6.2832,40)])
    for s in (-1,1):
        yb=y+s*14; G(sbox(x-2.45,min(yb,yb-s*5.8),x+2.45,max(yb,yb-s*5.8)),kc,None,rim="#f4f1e8",shadow=0,edge=0); LN([(x+1.8*math.cos(t),yb-s*5.8-s*1.8*abs(math.sin(t))) for t in np.linspace(0,3.1416,20)]); LN([(x-6.6,yb),(x-6.6,yb-s*3)]+[(x-6.75*math.cos(t)*.978,yb-s*(1.6+6.75*math.sin(t))) for t in np.linspace(.21,2.93,30)]+[(x+6.6,yb-s*3),(x+6.6,yb)])
    QS=random.Random(int(x)); [g.tint(Point(x+QS.uniform(-7,7),y+QS.uniform(-13.4,13.4)).buffer(QS.uniform(.06,.15)),"#e8efff",.8,.05) for _ in range(90)]; G(PC([(x+(1.5 if k%2==0 else .62)*math.sin(k*.6283),y-(1.5 if k%2==0 else .62)*math.cos(k*.6283)) for k in range(10)]),("#e2bd62","#efcf7e"),None,rim=None,shadow=0,edge=0)
# ── pools: deep blue with lights like stars on the bottom
QW=random.Random(5)
def stars(q,n):
    x0,y0,x1,y1=q.bounds; k=0; P_=[]
    while k<n: 
        x,y=QW.uniform(x0,x1),QW.uniform(y0,y1); k+=1
        if q.contains(Point(x,y)): r=QW.choice((.07,.09,.09,.12,.19)); g.tint(Point(x,y).buffer(r*1.6),"#a9dcff",.4,.10); g.tint(Point(x,y).buffer(r),"#ffffff",.9,.02); P_.append((x,y))
    for _ in range(n//16):   # a few constellations
        if len(P_)<4: break
        a=QW.choice(P_); c=sorted(P_,key=lambda p:(p[0]-a[0])**2+(p[1]-a[1])**2)[1:QW.choice((3,4,5))]; [g.line([p,q_],"#7fb6e2",.07) for p,q_ in zip([a]+c,c)]
def pond(q,cols=WT,deep=11,n=None,rim=True):
    if rim: G(q.buffer(.95),("#cfc8ba","#ded8cb"),None,rim="#8f8672",shadow=.25)
    g.water(q,wall="#8fa0b4",wallh=.55,cols=cols,deep=deep,sand=False); stars(q.buffer(-.8),n if n is not None else int(q.area/5)) if n!=0 else None
ORP=Point(OR).buffer(ORR,64); pond(ORP,("#4fa5e2","#2c74c8","#1c4fa4","#163c82"),14,460); pond(ECP); pond(RPL); [pond(c,n=30) for c in CAN]; pond(CPL)
BRK=("#7fb8b4","#4b9099","#2f6f86","#235a74"); pond(U([LIL,STM.difference(PW.buffer(5.1))]),BRK,9,0,False)
pond(CRES,WT,5,40)
for c,r in (((59,71),12.4),((105,231),12.2)): pond(Point(c).buffer(r,48),WT,8,150)
for x,y,r,k_ in FTN: pond(Point(x,y).buffer(r,40),WT,6,int(r*8))
for x,y,r in MET: pond(ell(x,y,r,r*.86),WT,7,int(r*9))
# splash plaza in the palm garden: a star of blue stone where jets come right out of the ground
sx_,sy_,sr_=SPL; G(Point(sx_,sy_).buffer(sr_+1.6,48),CRM,radial(sx_,sy_,[4,8,12],32,30),rim=RM,shadow=.05); G(Point(sx_,sy_).buffer(sr_,48),("#7fb4d8","#95c5e4"),radial(sx_,sy_,[2.6,5.2,7.8,sr_],32,40),rim=BRS,shadow=0)
G(PC([(sx_+(sr_*.94 if k%2==0 else sr_*.42)*math.sin(k*.3927),sy_-(sr_*.94 if k%2==0 else sr_*.42)*math.cos(k*.3927)) for k in range(16)]),("#35538a","#4567a4"),None,rim=BRS,shadow=0,edge=.05); G(Point(sx_,sy_).buffer(2.6),("#e2bd62","#efcf7e"),None,rim=None,shadow=0)
for x,y in ((174.6,214),(174.2,238),(171.4,262),(167,314),(167.4,328)): G(Point(x,y).buffer(2.5,24),("#7fb4d8","#95c5e4"),None,rim=BRS,shadow=0,edge=.1); G(PC([(x+(2.2 if k%2==0 else .9)*math.sin(k*.3927),y-(2.2 if k%2==0 else .9)*math.cos(k*.3927)) for k in range(16)]),("#35538a","#4567a4"),None,rim=None,shadow=0,edge=.05)
for (x0_,y0_),(x1_,y1_) in (((19,203),(14.4,217)),((15,225),(23.6,240))): pond(LineString([(x0_,y0_),(x1_,y1_)]).buffer(2.4).difference(U([ell(x,y,r,r*.86) for x,y,r in MET])),WT,4,0)
# the walled garden: white gravel paths in circles, dark earth for the night flowers
x_,y_,rx_,ry_=GEC; G(ell(x_,y_,rx_-1,ry_-1),("#5a4a3c","#6b5a49"),None,(4,1),rim=None,shadow=.1)
for a,c_ in ((.92,("#e4dfd4","#efebe2")),(.80,("#5a4a3c","#6b5a49")),(.64,("#e4dfd4","#efebe2"))): G(ell(x_,y_,rx_*a,ry_*a),c_,None,(3,1),rim="#9b8f7c",shadow=.05,edge=.05)
for a in (90,0,180,270): t=math.radians(a); G(LineString([(x_+rx_*.6*math.cos(t),y_+ry_*.6*math.sin(t)),(x_+rx_*.98*math.cos(t),y_+ry_*.98*math.sin(t))]).buffer(1.6),("#e4dfd4","#efebe2"),None,rim=None,shadow=0,edge=0)
pond(CRES,WT,5,60)
# grass rolls right down to the lagoon and the river
g.save("/tmp/"+GN); print("ground",round(time.process_time()),flush=True); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats()
WL=-1.1; water=SEA; exec(open("common_terrain.py").read().replace("np.clip(dw/9,0,1)","np.clip(dw/2.6,0,1)")); solid=[]; TRACKW=[]
exec(compile(open("c_kit.py").read(),"c_kit.py","exec"))
for nm_ in MODS:
    if nm_ in ONLY: t0=time.time(); exec(compile(open(f"c_{nm_}.py").read(),f"c_{nm_}.py","exec")); print(nm_,round(time.time()-t0,1),"s",flush=True)
if PLANT: exec(compile(open("c_plants.py").read(),"c_plants.py","exec"))
exec(open("common_render.py").read())
