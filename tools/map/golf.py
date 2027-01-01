"""Vallee Reserve Elemental Jacksonville: the 18-hole course, the Short Course, and the Art Deco club. PART=main is all of it, PART=road the road that goes on north, PART=sw the woods and road down to Omni Stonegate."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from ekit import *; from props import *; from golf_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "gf1"; GN="gg"+PART; PLAT=[]; PLANT=os.environ.get("PLANT","1")=="1"
R=random.Random(33); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0); unary_union=U; WL=-1.1
g=Ground(*G0,k=K,seed=9); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4); _gl,_gt,_gn=g.lay,g.tint,g.line
def _in(q): b=q.bounds; return len(b)==4 and b[2]>G0[0]+2 and b[0]<G0[2]-2 and b[3]>G0[1]+2 and b[1]<G0[3]-2
g.lay=lambda q,*a,**k:_gl(q.intersection(W0.buffer(-1)),*a,**k) if _in(q) else None; g.tint=lambda q,*a,**k:_gt(q.intersection(W0.buffer(-1)),*a,**k) if _in(q) and not q.intersection(W0.buffer(-1)).is_empty else None
exec(open("common_ground.py").read()); T0_=time.time()
fp=lambda L,f,P,v:cv2.fillPoly(L,[np.array([f(p) for p in P],np.int32)],v,cv2.LINE_AA,4)
PLAY=U([FAIR,GREENS,TEES]+[s for h in ALLH for s in h["sand"]]); COR=U([h["fair"].buffer(9) for h in ALLH]+[h["fringe"].buffer(12) for h in ALLH]+[t.buffer(6) for h in ALLH for t in h["tees"]]).buffer(8).buffer(-8)
# ═════════ the land: deep green under the trees, rough that gets shorter toward the fairways
g.lay(W0.buffer(-1),("#5f9040","#6d9f49","#7fb055"),(70,18),edge=0,shadow=0); g.lay(COR,("#74a746","#82b44f","#92c25c"),(34,10),edge=.05,shadow=0)
QR=random.Random(5)
for _ in range(120):
    x,y=QR.uniform(230,1090),QR.uniform(-240,790); w=QR.uniform(16,44); q=aff.rotate(aff.scale(Point(x,y).buffer(1),w,w*.45),QR.uniform(-50,50)); g.tint(q,QR.choice(("#639443","#a5cc6b","#8dbb55","#568a3a")),.28,5)
# tall golden grass in the open spots between the holes
NAT=[]; no=U([PLAY.buffer(7),CARTP.buffer(3),WATER.buffer(1),RD.buffer(14),CLUB.buffer(6),LAG.buffer(9)])
for _ in range(260):
    x,y=QR.uniform(240,1070),QR.uniform(-230,770); q=blob(x,y,QR.uniform(9,20),QR.uniform(5,9),_,QR.uniform(0,3),.25).difference(no); q=max(polys(q),key=lambda z:z.area,default=None)
    if q is not None and q.area>70 and PLAY.distance(q)<22 and all(q.distance(z)>16 for z in NAT) and len(NAT)<46: NAT.append(q)
for q in NAT: g.lay(q,("#a5b05c","#bcbf6c","#d0cb80"),(5,2),edge=.05,shadow=.1); 
# ═════════ the course
def mowed(h,w,v0,v1):   # a checkerboard of mower stripes that follows the hole
    l=h["l"]
    def d(L,f):
        n=int(l.length/w)+3
        for i in range(-1,n):
            a,b=max(0,i*w),min(l.length,(i+1)*w)
            if b<=a: continue
            p,q=l.interpolate(a),l.interpolate(b); u0,u1=dirn(l,a),dirn(l,b)
            for sd in (1,-1): fp(L,f,[(p.x,p.y),(q.x,q.y),(q.x-u1[1]*30*sd,q.y+u1[0]*30*sd),(p.x-u0[1]*30*sd,p.y+u0[0]*30*sd)],v0 if (i+(sd>0))%2 else v1)
    return d
g.lay(FAIR.buffer(2.6).difference(WATER.buffer(1)),("#84b850","#92c55c","#a0d068"),(20,6),edge=.04,shadow=0)
for h in ALLH: s_=h["L"]<125; g.lay(h["fair"].difference(WATER.buffer(2.5)),("#93cb5c","#a0d667","#b0e177"),(26,8),edge=.03,shadow=.06,lines=mowed(h,4.5 if s_ else 8.5,34,0),gain=.08)
for h in ALLH: g.lay(h["fringe"],("#7fbb4c","#8cc857"),(9,3),edge=.05,shadow=.1); g.lay(h["green"],("#a5e06d","#b4ea7c","#c4f38e"),(16,5),edge=.05,shadow=.12,lines=lambda L,f:[dr(L,f,[(BBX[0]-9+x,BBX[1]),(BBX[0]+x+9,BBX[3])],26,max(1,int(.85*g.k))) for BBX in (h["green"].bounds,) for x in np.arange(-10,BBX[2]-BBX[0]+20,1.9)],gain=.06)
g.lay(PUTT.buffer(2),("#7fbb4c","#8cc857"),(9,3),edge=.05,shadow=.1); g.lay(PUTT,("#a5e06d","#b4ea7c","#c4f38e"),(16,5),edge=.05,shadow=.12,gain=.06)
for h in ALLH:
    for q in h["tees"]: g.lay(q.buffer(1.1),("#7fb64d","#8bc257"),edge=.05,shadow=.12); g.lay(q,("#a0d868","#b0e378"),(8,3),edge=.04,shadow=0,lines=lambda L,f:[dr(L,f,[(q.bounds[0],y),(q.bounds[2],y)],24,max(1,int(.5*g.k))) for y in np.arange(q.bounds[1],q.bounds[3],1.4)])
for h in ALLH:
    for q in h["sand"]: g.lay(q.buffer(.9),("#6fa043","#7bae4c"),edge=.1,shadow=.2); g.lay(q,("#eadbb4","#f5e9c8","#fdf6de"),(5,1.6),edge=.30,shadow=0,rim=None,gain=.1)
# ═════════ The Range field: turf with nine glowing targets and distance arcs
def tf(L,f): [fp(L,f,[(24,y),(224,y),(224,y+7.4),(24,y+7.4)],26) for y in np.arange(326,549,14.8)]
g.lay(FLD.buffer(3).buffer(0),("#5d8f3c","#6a9c45"),edge=.1,shadow=.15); g.lay(FLD,("#6fb648","#7cc353","#8bcf60"),(24,7),edge=.03,shadow=0,lines=tf)
for yd_ in (50,100,150,200): r_=yd_/1.0936; c_=[(124+r_*math.sin(a)*1.6,324+r_*math.cos(a)) for a in np.linspace(-.8,.8,60)]; c_=[p for p in c_ if 27<p[0]<221]; (_gn(c_,"#f4f8ea",.5),word(str(yd_),124,324+r_-4.6,3.0)) if MAIN else None
TGT=[(66,362,8),(124,356,6.4),(184,366,8),(48,418,10),(106,408,9),(166,420,10),(206,470,10),(76,482,12.5),(140,488,13.5)]; TC_=("#e8b23a","#1f9d86","#d64a4a","#3f7fd0","#e8b23a","#8a5cc4","#1f9d86","#d64a4a","#e8b23a")
for (x,y,r_),c_ in zip(TGT,TC_):
    for q,cc in ((1.0,c_),(.76,"#f8f3df"),(.54,c_),(.30,"#f8f3df"),(.13,"#2a2d33")): g.lay(ell(x,y,r_*q,r_*q),(cc,cc),edge=.03,shadow=.18 if q==1 else 0,rim="#fff3c4" if q==1 else None)
# ═════════ roads
A9=("#6f7278","#7d8086"); g.lay(RD,A9,(18,4),edge=.12,rim="#d3cec1"); jx=U([LOOP.buffer(3),DROP.buffer(1),Point(9.4,202).buffer(11),Point(258,152).buffer(7),Point(128,770).buffer(14)])
for l in RW: [stripe(par(l,d),Y_,.18) for d in (-.26,.26)]
for x in (133.3,147): stripe(LineString([(x,790),(x,825)]),W_,.2,(3,4),None)
g.line(list(Point(ARC).buffer(RL,64).exterior.coords),W_,.2,(2.4,2.4)); [arrow(ARC[0]+RL*.93*math.cos(a),ARC[1]+RL*.93*math.sin(a),math.degrees(a)-90,.9) for a in (.2,2.2,4.2)] if MAIN else None
g.lay(MED,("#7fb04f","#9ac665"),edge=.2,rim="#e6e3d8",shadow=.2)
# ═════════ cart paths and paving
g.lay(CARTP,("#c9c1b0","#d6cfbf","#e2dccd"),(14,4),edge=.10,rim="#a99f8c",shadow=.2)
CRM=("#d9cfb8","#e4dbc6","#eee7d6"); GD="#c79a3c"
def deco(s=3.0):   # big diamonds with a fan in the corners
    def d(L,f): x0,y0,x1,y1=BB; h=y1-y0; [dr(L,f,[(x,y0),(x+h,y1)],46) for x in np.arange(x0-h,x1,s*1.41)]; [dr(L,f,[(x,y0),(x-h,y1)],46) for x in np.arange(x0,x1+h,s*1.41)]
    return d
lay(HARD0,CRM,deco(3.0),rim=GD); lay(YARD.union(CYARD).difference(RD),("#bdb6a6","#c9c2b2","#d4cebf"),grid(4,30),rim="#a99f8c")
if MAIN:
    for x0,x1,y0,y1 in ((177.4,229.6,211.5,255.5),(300,416,205,217.6)):   # gold lines set in the paving
        for i in (0,1.1): g.line([(x0+i,y0+i),(x1-i,y0+i),(x1-i,y1-i),(x0+i,y1-i),(x0+i,y0+i)],GD,.28)
for k in range(24): a=k*math.pi/12; g.line([(ARC[0]+(RL+5.2)*math.cos(a),ARC[1]+(RL+5.2)*math.sin(a)),(ARC[0]+(RL+9)*math.cos(a),ARC[1]+(RL+9)*math.sin(a))],GD,.22) if MAIN and not RD.contains(Point(ARC[0]+(RL+7)*math.cos(a),ARC[1]+(RL+7)*math.sin(a))) else None
ISL=Point(ARC).buffer(RL-4.8,64); g.lay(ISL,("#6fae45","#83c053"),edge=.1,rim="#efe6cf",shadow=.2)
SUN=[]   # flower beds like the rays of a sun
if MAIN:
    for k in range(12): a=k*math.pi/6+.13; q=PC([(ARC[0]+r_*math.cos(a+d_),ARC[1]+r_*math.sin(a+d_)) for r_,d_ in ((11.5,-.10),(22.6,-.15),(23.4,0),(22.6,.15),(11.5,.10))]).buffer(-.4).buffer(.4); SUN.append(q); g.lay(q,("#5d4837","#6d5542"),edge=.2,rim=GD)
    lay(Point(ARC).buffer(10.4,48),CRM,None,rim=GD)
# a formal garden in front of the lobby: clipped hedges in circles and squares, with a gold sundial
PTR=[(150,236.5,40,17),(322,66,0,0)]
if MAIN:
    x,y,w_,d_=PTR[0]; q=sbox(x-w_/2,y-d_/2,x+w_/2,y+d_/2).buffer(-2).buffer(2); g.lay(q,CRM,(6,2),edge=.05,rim=GD,shadow=.1); PCELL=[]
    for i in range(4):
        c=sbox(x-w_/2+1.4+i*9.6,y-d_/2+1.4,x-w_/2+9.8+i*9.6,y+d_/2-1.4).buffer(-1.2).buffer(1.2).difference(Point(x,y).buffer(4.6)); c=max(polys(c),key=lambda z:z.area); PCELL.append(c); g.lay(c,("#6fae45","#83c053"),edge=.1,rim="#e9e0c8",shadow=.1); g.lay(ell(c.centroid.x,c.centroid.y,2.1,4.2),("#5d4837","#6d5542"),edge=.2,rim=GD)
# mini golf: eighteen little greens around a pond
MG=[]; MPOND=cv((60,232),(74,226),(86,236),(82,250),(70,256),(58,248))
if MAIN:
    g.lay(MINI,("#7bb850","#8bc75c","#9bd368"),(16,5),edge=.06,rim="#efe6cf"); Q=random.Random(17); gp=U([LineString([(28,222),(56,222),(94,224),(112,238),(108,262),(88,276),(56,278),(32,266),(30,240),(28,222)]).buffer(1.5),LineString([(94,224),(92,250),(88,276)]).buffer(1.3),LineString([(46,222),(48,250),(44,272)]).buffer(1.3),LineString([(112,232),(122,228)]).buffer(1.5)]); lay(gp.intersection(MINI.buffer(6)),CRM,grid(1.4,24),rim="#b9a880")
    for _ in range(4000):
        if len(MG)>=18: break
        x,y,L_=Q.uniform(28,113),Q.uniform(213,283),Q.uniform(7,10.5); a=Q.choice((0,90,35,-35)); q=aff.rotate(U([sbox(x-L_/2,y-1.3,x+L_/2,y+1.3),sbox(x+L_/2-2.6,y-1.3,x+L_/2,y+Q.choice((3.6,-1,3.6)))]),a,origin=(x,y)).buffer(.5)
        if MINI.buffer(-1.5).contains(q) and q.distance(gp)>.5 and q.distance(MPOND)>1.5 and all(q.distance(z)>1.1 for z,_a,_b in MG): MG.append((q,(x-L_/2+1.6,y),(x+L_/2-1.2,y)))
    for i,(q,_a,_b) in enumerate(MG): g.lay(q,("#2f9a55","#3cab62") if i%3 else ("#1d8a7a","#27998a"),edge=.05,rim="#e7c063",shadow=.25)
# flower beds around the buildings
BEDS=[sbox(300,218.4,306,245),sbox(230,212.6,274,219).buffer(-1).buffer(1),ell(262,238,9,3),sbox(128,248,176,253),ell(436,232,12,4,20),ell(447,214,9,3.4,-14),sbox(228,186,254,190).buffer(-1).buffer(1),ell(240,206,10,2.2,-14),ell(292,226,3.2,5),sbox(306,142,364,144.6),sbox(218.5,60,221.5,100),ell(236,54,9,3.4),ell(262,60,9,3.4,8),ell(884,368,9,3),ell(812,300,3.4,10),ell(280,60,3,6)] if MAIN else []
BEDS=[q.difference(U([RD.buffer(1.2),CARTP.buffer(1),BLD.buffer(1),PLAY.buffer(2)]+[l.buffer(2.8) for l in WALKS])) for q in BEDS]; BEDS=[z for q in BEDS for z in polys(q) if z.area>8]
for q in BEDS: g.lay(q,("#5d4837","#6d5542"),edge=.2,rim="#efe6cf")
g.lay(MAINT.buffer(9).difference(MAINT.buffer(-2)),("#b7ae9c","#c6beac"),(9,3),edge=.1,rim="#9a917f")
[g.lay(sbox(x-5.5,y-3,x+5.5,y+7).buffer(-1).buffer(1),("#b7ae9c","#c6beac"),(6,2),edge=.15) for x,y in SHED]
water=U([LAG]+([WATER] if MAIN else [])).intersection(W0) if MAIN else PC([(-999,-999),(-998,-999),(-998,-998)]); 
if MAIN:
    for q in PONDS+[LAKE]: g.water(q,deep=13,wallh=0,cols=("#8fdcd4","#4fb7cb","#2f93bd","#2577ab"),sand=False)
    g.water(LAG,deep=24,wallh=0); g.water(MPOND,deep=8,wallh=0,sand=False,cols=("#a5ebe6","#66cfdb","#45b3d2","#3a9cc6"))
g.save("/tmp/"+GN); print("ground",round(time.time()-T0_),flush=True); g._im=None; g.fine=None; del g.wet; import gc,ctypes; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0)
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); earthmats(); space(); lunar2(); water=U([LAG,WATER]) if MAIN else water
exec(open("common_terrain.py").read().replace("np.clip(dw/9,0,1)","np.clip(dw/2.6,0,1)"))
exec(compile(open("golf_club.py").read(),"golf_club.py","exec")) if MAIN else exec("solid=[]")
exec(compile(open("golf_plants.py").read(),"golf_plants.py","exec")) if PLANT else None
exec(open("common_render.py").read())
