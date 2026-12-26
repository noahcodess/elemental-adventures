"""Elemental ESPN Sports Resort, ESPN Stadium, their parking and the landscaped drive. PART=main is the campus and the drive, PART=drive is the short stretch of main road that joins it to Lunar Dunes."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
import shapely.affinity as aff
from arena import *; from steam import metals; from dunes import space, lunar2; from espn_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "e1"; GN="ge"+PART; PLAT=[]
R=random.Random(51); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]
g=Ground(*G0,k=K,seed=77); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read()); W0=sbox(G0[0],G0[1],G0[2],G0[3])
lay_=lay; lay=lambda q,*a,**k:lay_(q.intersection(W0.buffer(-1)),*a,**k)
# ═════════ lawns: mown stripes on the campus and along both sides of the drive
mow=lambda s,v=16:(lambda L,f:[cv2.fillPoly(L,[np.array([f(p) for p in ((x,BB[1]),(x+s,BB[1]),(x+s-30,BB[3]),(x-30,BB[3]))],np.int32)],v,cv2.LINE_AA,4) for x in np.arange(BB[0]-30,BB[2]+40,2*s)])
GRN=("#6fa444","#82b653","#95c462"); keepout=unary_union([rd,lotU])
ALLW=unary_union(DUAL); driveL=ALLW.buffer(34).intersection(W0).difference(keepout.buffer(.6)).difference(water.buffer(3)); g.lay(driveL.buffer(-3).buffer(3),("#78ab49","#8bbb58","#9ac665"),edge=0,shadow=0)
if not MAIN:   # the open grass: long soft bands of lighter and darker green, and patches of wildflowers
    big=sbox(*G0).difference(unary_union([rd.buffer(.6),water.buffer(2)])); g.lay(big.intersection(sbox(G0[0]-50,G0[1]-50,200,1300)).buffer(-8).buffer(8).intersection(W0),("#7caf4b","#8dbd59","#a0ca6a"),(90,24),edge=0,shadow=0); QR=random.Random(5)
    for _ in range(46): x,y=QR.uniform(-740,30),QR.uniform(600,1100); w=QR.uniform(26,70); q=aff.rotate(aff.scale(Point(x,y).buffer(1),w,w*.4),QR.uniform(-30,30)).difference(rd.buffer(2)).difference(water.buffer(3)).intersection(sbox(*G0).buffer(-16)); (g.tint(q,QR.choice(("#6a9d3f","#b4d67c","#a9cf70","#73a646")),.34,5) if not q.is_empty else None)
if MAIN: lay(YARD.union(sbox(-690+H_,785,-494+H_,912)).difference(keepout.buffer(1)),GRN,mow(5),rim=None)
# ═════════ the plaza
plaza=camp.difference(unary_union([STADU.buffer(-2),HOTU.buffer(-1)]))
def pavers(L,f):
    grid(2.2,22)(L,f)
    for d,w in ((8,2),(17,2)): dr(L,f,list(STAD.buffer(d).exterior.coords),86,int(1.1*g.k))
    for y in (978,1037.5,1041): dr(L,f,[(-480,y),(20,y)],70,int(.8*g.k))
    for x in (-226,-172,HX-58,HX-34,HX+34,HX+58,HX+90): dr(L,f,[(x,930),(x,1084)],60,int(.8*g.k))
    for i in range(0,288,8): a=i/288*6.2832; x,y=sup(SA,SB,2.35,a); dr(L,f,[(SX+x*1.02,SY+y*1.02),(SX+x*1.3,SY+y*1.24)],64,int(.7*g.k))
if MAIN: lay(plaza,("#c2bcb2","#d0cac0","#dcd7ce"),pavers,rim="#aaa398")
YP=[LineString([(-105,778),(-105,912)]),LineString([(-186,700),(-186,905)]),sc((-186,884),(-150,888),(-105,884),(-70,888),(-40,880),(0,884)),LineString([(-127,832),(-105,832)]),LineString([(-105,836),(-90,836)])]
EW=[LineString([(-603,592+95.6*k-5.1),(-452,592+95.6*k-5.1)]) for k in (1,2,3,4)]+[LineString([(-452,682),(-400,694)])]; NP=[LineString([(SX,674),(SX,714)])]; TRL=[]
def wander(l,side,t0,t1,off=35,amp=4):   # a path that wanders along beside the road
    L_=l.parallel_offset(off,side); L_=L_ if L_.geom_type=="LineString" else max(L_.geoms,key=lambda z:z.length); P_=[]
    for t in np.arange(t0,L_.length-t1,14): p=L_.interpolate(t); q=l.interpolate(l.project(p)); d_=math.dist((p.x,p.y),(q.x,q.y)) or 1; o=amp*math.sin(t*.05); P_.append((p.x+(p.x-q.x)/d_*o,p.y+(p.y-q.y)/d_*o))
    return LineString(curve(P_,False,6))
TRL=[wander(way[1],"right",24 if not MAIN else 700,26)]
if PART=="meadow": TRL.append(wander(way[0],"right",26,30))
WK=[(l,1.7) for l in TRL]+([(l,2.1) for l in YP]+[(l,2.4) for l in EW]+[(l,4) for l in NP]+[(LineString([(-140,674),(-140,700)]),1.7),(LineString([(-94,1122),(-94,1136)]),2)] if MAIN else [])
if not MAIN: YP=[]; EW=[]; NP=[]
walks=unary_union([l.buffer(w) for l,w in WK]+[Point(-9000,-9000).buffer(1)]).buffer(2).buffer(-2).difference(unary_union([rd.buffer(.4),lotU.buffer(.4)]+([plaza] if MAIN else [])))
lay(walks,("#d3cec4","#e0dbd1","#ebe7de"),grid(2.1,26),rim="#b9b1a4")
# ═════════ roads
g.lay(rd.intersection(W0),("#6f7278","#7d8086"),(18,4),edge=.12,rim="#d3cec1")
for q in polys(medB)+[medS]: g.lay(q.intersection(W0),("#7fb04f","#9ac665"),edge=.2,rim="#e6e3d8",shadow=.2)
JN=[Point(p).buffer(31) for p in RND]+([sbox(HX-46,1084,HX-18,1124),sbox(HX+18,1080,HX+46,1124)] if MAIN else []); jx=unary_union(JN)
for l in blv+mS: stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
jx=unary_union([Point(p).buffer(24) for p in RND]+JN[len(RND):]+[l.buffer(6,cap_style=2) for l in links]); [stripe(par(l,d),Y_,.18) for l in TWO for d in (-.26,.26)]
for c_ in RND: stripe(LineString(Point(c_).buffer(17).exterior.coords),W_,.2,(2,2.4),None)
if MAIN: stripe(LineString(Point(GL).buffer(LPR).exterior.coords),W_,.2,(2.4,2.6),None)
if MAIN:
    for x in (-150,-300,-420,-540): arrow(x,1093,180); arrow(x,1097.3,180); arrow(x,1110.7,0); arrow(x,1115,0)
    for a in ((-500,563.8,180),(-250,563.8,180),(-60,563.8,180),(-440,568.4,0),(-200,568.4,0),(-627.2,680,-90),(-622.8,720,90),(-627.2,900,-90),(-622.8,1000,90),(-90,684.8,0),(-20,689.2,180)): arrow(*a)
    zebra(-140,687,9.4,"y"); zebra(HX,1042.6,9,"y"); zebra(-352,1095,9,"y"); zebra(-352,1113,9,"y"); zebra(-94,1095,9,"y"); zebra(-94,1113,9,"y")
    word("BUS",-221,1088,2.2); word("BUS",-250,1120.6,2.2)
# ═════════ parking with gardens in it
STRIPS_=[]; TREEI=[]
def glot(l,blue):
    a,b,c,d=l.bounds; g.lay(l.intersection(W0),("#767a80","#868a8f"),(22,4),edge=.06,rim="#dcd9ce"); n=round((d-b-7)/PITCH)
    for r in range(n):
        y=b+7+r*PITCH; x0,x1=a+8.6,c-8.6; m=max(1,round((x1-x0)/27)); xs=[x0+(x1-x0-3)*i/m for i in range(m+1)]
        q=unary_union([sbox(x0,y+5,x1,y+7.6)]+[sbox(x,y+.4,x+3,y+12.2).buffer(-1.3).buffer(1.3) for x in xs]).buffer(.6).buffer(-.6); g.lay(q.intersection(W0),("#74a845","#8bbb58"),edge=.2,rim="#e6e3d8",shadow=.25); STRIPS_.append((x0,x1,y+6.3)); TREEI.extend((x+1.5,y+6.3) for x in xs)
        for u,v in zip(xs,xs[1:]):
            k=int((v-u-3)/2.75); w=(v-u-3)/k
            for i in range(k+1): X=u+3+i*w; [g.line([(X,y0),(X,y1)],"#eceeef",.2) for y0,y1 in ((y+.1,y+4.8),(y+7.8,y+12.5))]
            for i in range(k):
                X=u+3+(i+.5)*w
                for s,Y in ((-1,y+2.4),(1,y+10.2)): bl=blue(X,Y); STALL.append((X,Y,bl,l)); (g.lay(sbox(X-w/2+.15,Y-2.3,X+w/2-.15,Y+2.3),("#3b78b8","#4a86c4"),edge=0,shadow=0) if bl else None)
        if r<n-1: [arrow(x,y+16.1,0 if r%2 else 180,.8) for x in np.arange(a+20,c-14,36)]
for l in LOTS: glot(l,(lambda x,y:x>-516 and y>LOTW[4].bounds[1]+60) if l is LOTW[4] else (lambda x,y:-124<x<-84 and y>763) if l is LOTH[0] else (lambda x,y:-112<x<-76 and y<1146) if l is LOTH[2] else (lambda x,y:False))
if MAIN: g.lay(unary_union([links[i].buffer(3.9,cap_style=2) for i in range(len(links))]).intersection(lotU.buffer(.8)),("#72757b","#80838a"),(18,4),edge=0,shadow=0)
if MAIN:
    # ═════════ the field
    X_=lambda x,y:(SX+x,SY-y); fb=BOWL.buffer(.5); g.lay(fb,("#a6262f","#b8323b"),edge=0,shadow=0)
    g.lay(sbox(SX-31,SY-60,SX+31,SY+60).buffer(-6).buffer(6),("#3f9437","#4aa141"),edge=0,shadow=0)
    for i in range(24): y=-54.86+i*4.572; g.lay(sbox(SX-24.4,SY-y-4.572,SX+24.4,SY-y),(("#3f9a38","#469f3e") if i%2 else ("#56b04b","#5db852")) if 1<i<22 else (("#b3252f","#c22c37") if i<2 else ("#22345f","#2a3e6e")),edge=0,shadow=0)
    q=[X_(-24.4,-54.86),X_(24.4,-54.86),X_(24.4,54.86),X_(-24.4,54.86)]; g.line(q+q[:1],"#ffffff",.7)
    for i in range(21): y=-45.72+i*4.572; g.line([X_(-24.4,y),X_(24.4,y)],"#ffffff",.3 if i%20 else .5)
    for i in range(101):
        y=-45.72+i*.9144
        if i%5: [g.line([X_(x-.35,y),X_(x+.35,y)],"#ffffff",.16) for x in (-23.8,-3,3,23.8)]
    for i,t in enumerate(("10","20","30","40","50","40","30","20","10")): y=-36.58+i*9.144; [word(t,*X_(s*15.5,y),2.4,90*s) for s in (-1,1)]
    word("BLAZE",*X_(0,-50.3),5.4); word("RIPTIDE",*X_(0,50.3),5.4); g.lay(Point(SX,SY).buffer(6.6),("#c3262f","#d0323b"),edge=0,shadow=0,rim="#ffffff"); word("E",SX,SY,8)
    for s in (-1,1): g.line([X_(s*27.4,-22),X_(s*27.4,22)],"#ffffff",.5)
    # ═════════ courts, the pitch, lawns
    def court(q,c1,c2,wood=False):
        a,b,c,d=q.bounds; g.lay(q.buffer(1.6),("#25272e","#30333b"),edge=.05,rim="#e8e4da"); v=d-b>c-a; i=q.buffer(-1.2); g.lay(i,c1,edge=0,shadow=0); a,b,c,d=i.bounds; mx,my=(a+c)/2,(b+d)/2; ln=lambda p:g.line(p,"#ffffff",.24); ln([(a,b),(c,b),(c,d),(a,d),(a,b)]); T=(lambda u,w:(mx+w,my+u)) if v else (lambda u,w:(mx+u,my+w)); H=(d-b)/2 if v else (c-a)/2; W=(c-a)/2 if v else (d-b)/2
        ln([T(0,-W),T(0,W)]); ln(list(Point(mx,my).buffer(1.9).exterior.coords))
        for s in (-1,1):
            k=PC([T(s*H,-2.45),T(s*H,2.45),T(s*(H-5.8),2.45),T(s*(H-5.8),-2.45)]); g.lay(k,c2,edge=0,shadow=0); ln(list(k.exterior.coords)); ln([T(s*(H-5.8)-s*1.8*math.sin(t),1.8*math.cos(t)) for t in np.arange(0,3.2,.3)]); ln([T(s*H,-6.6)]+[T(s*(H-1.6)-s*6.7*math.sin(t),-6.6*math.cos(t)) for t in np.arange(.2,3,.2)]+[T(s*H,6.6)])
    for q in COURT+COURTH: court(q,("#cf343c","#da4249"),("#25272e","#30333b"))
    q=PITCHF; g.lay(q.buffer(2),("#d9d5cc","#e4e0d7"),edge=.05,rim="#ffffff"); a,b,c,d=q.bounds
    for i in range(12): w=(c-a)/12; g.lay(sbox(a+i*w,b,a+i*w+w,d),("#3a9440","#419c46") if i%2 else ("#4dae50","#55b658"),edge=0,shadow=0)
    ln=lambda p:g.line(p,"#ffffff",.26); a,b,c,d=q.buffer(-1.4).bounds; mx,my=(a+c)/2,(b+d)/2; ln([(a,b),(c,b),(c,d),(a,d),(a,b)]); ln([(mx,b),(mx,d)]); ln(list(Point(mx,my).buffer(4).exterior.coords)); [ln([(x,my-6.5),(x+s*5.5,my-6.5),(x+s*5.5,my+6.5),(x,my+6.5)]) for x,s in ((a,1),(c,-1))]
    # tennis, pickleball, sand volleyball, a flag football field, mini golf and batting cages
    def lines(q,P_): [g.line([(q[0]+u*(q[2]-q[0]),q[1]+v*(q[3]-q[1])) for u,v in p],"#ffffff",.22) for p in P_]
    BOXL=[(0,0),(1,0),(1,1),(0,1),(0,0)]
    for q in TENN: g.lay(q.buffer(1),("#2f6b4c","#38795a"),edge=.05,rim="#e8e4da"); i=q.buffer(-1.6); i=sbox(i.bounds[0],i.bounds[1]+3,i.bounds[2],i.bounds[3]-3); g.lay(i,("#2b64a6","#3573b8"),edge=0,shadow=0); lines(i.bounds,[BOXL,[(.12,0),(.12,1)],[(.88,0),(.88,1)],[(.12,.23),(.88,.23)],[(.12,.77),(.88,.77)],[(.5,.23),(.5,.77)]])
    for q in PICK: g.lay(q.buffer(.4),("#b5333b","#c23d45"),edge=.05,rim="#e8e4da"); i=q.buffer(-1.1); g.lay(i,("#2b64a6","#3573b8"),edge=0,shadow=0); lines(i.bounds,[BOXL,[(0,.34),(1,.34)],[(0,.66),(1,.66)],[(.5,0),(.5,.34)],[(.5,.66),(.5,1)]])
    for q in VOLL: g.lay(q.buffer(.6).buffer(1).buffer(-1),("#e3cf9f","#eddbb0","#f5e8c8"),(6,2),edge=.12,rim="#b98f5e"); i=q.buffer(-2.6).bounds; g.line([(i[0],i[1]),(i[2],i[1]),(i[2],i[3]),(i[0],i[3]),(i[0],i[1])],"#2b64a6",.24)
    q=FLAG; g.lay(q.buffer(1.4),("#d9d5cc","#e4e0d7"),edge=.05,rim="#ffffff"); a_,b_,c_,d_=q.bounds
    for i in range(12): w=(c_-a_)/12; g.lay(sbox(a_+i*w,b_,a_+i*w+w,d_),("#c98a1e","#d6972a") if i==0 else ("#5a3c94","#6547a2") if i==11 else ("#3f9a38","#469f3e") if i%2 else ("#56b04b","#5db852"),edge=0,shadow=0); g.line([(a_+i*w,b_),(a_+i*w,d_)],"#ffffff",.22)
    g.line([(a_,b_),(c_,b_),(c_,d_),(a_,d_),(a_,b_)],"#ffffff",.36); word("RUMBLE",a_+2.8,(b_+d_)/2,2.6,90); word("VOLTAGE",c_-2.8,(b_+d_)/2,2.6,-90)
    lay(MINI,("#5b9a3c","#6bab48","#7cba57"),None,rim="#cbb28a"); HOLES=[]
    for i,(p,q_) in enumerate((((-208,968),(-190,962)),((-184,968),(-184,984)),((-190,990),(-208,984)),((-212,994),(-212,1008)),((-205,1000),(-188,1002)),((-184,1012),(-198,1014)),((-206,1016),(-206,1026)),((-198,1028),(-186,1022)),((-200,976),(-194,982)))): m9=((p[0]+q_[0])/2+(2 if i%2 else -2),(p[1]+q_[1])/2+2); h9=LineString(curve([p,m9,q_],False,6)).buffer(1.7); HOLES.append((h9,q_)); g.lay(h9,("#8ed35a","#9fe06a"),edge=.1,rim="#f2ede0")
    # a small softball diamond and a skate park on the lawn between the stadium and the hotel
    hx,hy,hr_=DIA; wedge=PC([(hx,hy)]+[(hx-hr_*math.cos(a),hy-hr_*math.sin(a)) for a in np.arange(0,1.58,.08)]).buffer(2.2); g.lay(wedge,("#c9824f","#d8955f"),edge=.08,rim="#f0ece2"); g.lay(wedge.buffer(-3.4),("#4fa540","#5cb44b"),(9,3),edge=0,shadow=0); g.lay(PC([(hx,hy)]+[(hx-23*math.cos(a),hy-23*math.sin(a)) for a in np.arange(0,1.58,.08)]).buffer(1.4),("#c9824f","#d8955f"),(6,2),edge=.05,shadow=0); d9=15.2
    g.lay(sbox(hx-d9+1.6,hy-d9+1.6,hx-1.6,hy-1.6).buffer(-1).buffer(1),("#4fa540","#5cb44b"),edge=0,shadow=0); g.lay(Point(hx-d9/2,hy-d9/2).buffer(1.7),("#c9824f","#d8955f"),edge=0,shadow=0); g.line([(hx-hr_,hy),(hx,hy),(hx,hy-hr_)],"#ffffff",.26)
    for x,y in ((hx,hy),(hx-d9,hy),(hx-d9,hy-d9),(hx,hy-d9)): g.lay(sbox(x-.6,y-.6,x+.6,y+.6),("#ffffff","#ffffff"),edge=0,shadow=0)
    lay(SKATE,("#a9adb2","#b7bbc0","#c5c9cd"),grid(5,34),rim="#e9e6de"); lay(DGAR,("#5d4837","#6d5542"),None,rim="#e0463f")
    for q in CAGE: g.lay(q,("#3f9a4a","#48a553"),edge=.05,rim="#e8e4da")
    for q in LAWN+[SCRL]: lay(q,("#62a83f","#74b84c","#86c65c"),mow(3.4,20),rim="#f0ece2")
    lay(BEER,("#cdb48c","#dcc6a2","#e8d6b8"),None,rim="#8a6a48")
    g.lay(TRACK.difference(TRACK.buffer(-5)),("#b8433a","#c65046"),edge=.05,rim="#f3efe6")
    for d in (1.7,3.4): g.line(list(TRACK.buffer(-d).exterior.coords),"#ffffff",.16)
    deck=unary_union([POOLF.buffer(7.5),sbox(-545+H_,818,-522+H_,854)]).buffer(4).buffer(-4); lay(deck,("#cfc6b6","#ddd5c7","#e9e3d7"),grid(1.8,24),rim="#b3a893")
    for s in (-13,13): g.line([(SX+s,972),(SX+s,1043)],"#cf2832",.45)
    g.lay(Point(GL).buffer(LPR-5.7,40),("#6fa444","#86b956"),edge=.15,rim="#e0463f")
# ═════════ flower beds along the drive, in long curved pieces
BEDS=[]
for l0,s,o in [(l,s,15.6) for l in DUAL for s in ("left","right")]:
    l=l0.parallel_offset(o,s); l=l if l.geom_type=="LineString" else max(l.geoms,key=lambda z:z.length); t=34
    while t<l.length-30:
        q=LineString([l.interpolate(t+u).coords[0] for u in np.arange(0,27,3)]).buffer(1.7); t+=40
        if not q.buffer(.5).intersects(unary_union([rd,walks,lotU])) and not (MAIN and q.intersects(camp)): BEDS.append(q)
for q in BEDS: g.lay(q.intersection(W0),("#5d4837","#6d5542"),edge=.2,rim="#eae6db")
(g.water(water,wall="#8a9a5a",wallh=0,deep=20) if PONDS else None); [g.lay(LineString([p,(c9[0]+(p[0]-c9[0])*22.4/math.dist(p,c9),c9[1]+(p[1]-c9[1])*22.4/math.dist(p,c9))]).buffer(1.7).intersection(W0).difference(rd.buffer(.5)),("#d3cec4","#e0dbd1","#ebe7de"),edge=.12,rim="#b9b1a4") for l in TRL for p in ((l.coords[-1],) if MAIN else (l.coords[0],l.coords[-1])) for c9 in [min(RND+[(-658+(720 if MAIN else 0),900)],key=lambda c:math.dist(c,p))] if 24<math.dist(p,c9)<90]   # the path meets the sidewalk at every roundabout
g.save("/tmp/"+GN); print("ground",round(time.process_time())); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); space(); lunar2(); sports(); M("wire","#e9dcc0",.6,.02); M("bulb","#fff3cf",.4,0,1,0,emit=1.2); canal=Point(-9999,-999).buffer(1); CUTS=[]
exec(open("common_terrain.py").read()); solid=[STADU.buffer(3),HOTU.buffer(2)] if MAIN else [Point(-9000,0).buffer(1)]
PL=[]   # round planters with a glowing red rim: x, y, radius, what grows in it
if MAIN:
    stadium(); hotel(); skybridge([(HX-86,935),(-184,930),(-208,914),(-232,892),(-257,868)]); globe(*GL); solid.append(sbox(HX-38,942,HX+38,980)); print("buildings",round(time.process_time()))
    solid+=[Point(SX-94,SY+66).buffer(15),Point(SX+94,SY+66).buffer(15)]
    ring_=LineString(STAD.buffer(13).exterior.coords)
    for i in range(int(ring_.length/24)):
        p=ring_.interpolate(i*24+6)
        if p.y>690 and not (abs(p.x-SX)<70 and p.y>SY) and not (abs(p.x-SX)<9) and Point(-450,890).distance(p)>22 and Point(-250,890).distance(p)>22 and not BEER.buffer(4).contains(p) and not SCRL.buffer(4).contains(p): PL.append((p.x,p.y,3.6,"t"))
    PL+=[(SX+s*19,y,3.2,"t") for s in (-1,1) for y in (988,1006,1024)]+[(SX+s*19,y,3.2,"t") for s in (-1,1) for y in (1044,1062,1078)]+[(-172,1034,2.6,"p"),(-224,954,3,"p"),(-224,1030,3,"p")]+[(-428,978,2.6,"t"),(-276,978,2.6,"t")]
    b=B()
    KID=[aff.translate(q9.buffer(0),H_,5) for q9 in [cv((-684,966),(-664,960),(-648,970),(-656,984),(-676,986)),cv((-688,1004),(-662,996),(-634,1008),(-636,1020),(-664,1026),(-686,1022)),cv((-552,1008),(-536,998),(-514,1004),(-512,1018),(-534,1026),(-550,1022)),cv((-540,966),(-524,960),(-510,968),(-514,980),(-532,984))]]
    for q in KID: q=q.buffer(0); block(b,q,0,.9,"conc","soil"); tube(b,[(x,-y,.95) for x,y in q.exterior.coords],.22,"ledr",5,False); solid.append(q.buffer(1))
    q=Point(GL).buffer(19.5,30); block(b,q.difference(Point(GL).buffer(12.4)),0,.7,"conc","soil"); tube(b,[(x,-y,.75) for x,y in q.exterior.coords],.24,"ledr",5,False); solid.append(Point(GL).buffer(24))
    for x,y,r_,k in PL: b.cyl(r_,0,.9,"conc","soil",cx=x,cy=-y,n=26); ring(b,x,-y,.92,r_,.2,"ledr",n=26,m=5); solid.append(Point(x,y).buffer(r_+.6))
    # the football pool behind the hotel, with laces painted on the bottom
    block(b,POOLF.buffer(1.5),-.2,.45,"conc","fwhite"); plate(b,POOLF,.5,"pools"); plate(b,POOLF.buffer(-2.4),.53,"poolm"); plate(b,POOLF.buffer(-6),.56,"poolb"); x_,y_=POOLF.centroid.coords[0]; plate(b,sbox(x_-13,y_-.5,x_+13,y_+.5),.62,"fwhite"); [plate(b,sbox(x_+u-.35,y_-2.6,x_+u+.35,y_+2.6),.63,"fwhite") for u in range(-12,13,4)]; [plate(b,POOLF.intersection(sbox(x_+s*24-1.2,800,x_+s*24+1.2,870)),.62,"fwhite") for s in (-1,1)]; solid.append(POOLF.buffer(2))
    for y in (826,846): b.cyl(3,0,1,"conc","fwhite",cx=-530+H_,cy=-y,n=24); b.cyl(2.4,1,1.05,"pools","pools",cx=-530+H_,cy=-y,n=24); solid.append(Point(-530+H_,y).buffer(3.4))
    cx9=-566+H_; b.box(16,6,0,3.6,"eblk","ered",cx=cx9,cy=-864); b.box(18,8,3.6,4.1,"ered","fred",cx=cx9,cy=-864); b.box(14,.3,1.1,3,"warmin",cx=cx9,cy=-867.2); solid.append(sbox(cx9-10,859,cx9+10,869)); solid+=[q.buffer(1.8) for q in COURT+COURTH+TENN+PICK+VOLL+[FLAG]+CAGE]+[MINI,wedge,SKATE.buffer(1),DGAR]
    def net(x0,y0,x1,y1,h,m="fwhite"): [b.cyl(.09,0,h+.1,"eblk",cx=x,cy=-y,n=5) for x,y in ((x0,y0),(x1,y1))]; b.box(abs(x1-x0)+.1,abs(y1-y0)+.1,h*.25 if h<1.5 else h*.55,h,m,m,cx=(x0+x1)/2,cy=-(y0+y1)/2)
    for q in TENN+PICK: a_,b_,c_,d_=q.bounds; net(a_+.5,(b_+d_)/2,c_-.5,(b_+d_)/2,1)
    for q in VOLL:
        a_,b_,c_,d_=q.bounds; mx,my=(a_+c_)/2,(b_+d_)/2
        net(mx,b_+1.4,mx,d_-1.4,2.5) if c_-a_>d_-b_ else net(a_+1.4,my,c_-1.4,my,2.5)
    # skate park: two bowls, a half pipe, ramps, boxes and rails
    for x,y,r8 in ((-214,812,6),(-205,822,4.6)): b.cyl(r8+1,0,1.5,"conc","fwhite",cx=x,cy=-y,n=30); b.cyl(r8,1.5,1.55,"concd","concd",cx=x,cy=-y,n=30); b.cyl(r8*.72,1.55,1.6,"silvl","silvl",cx=x,cy=-y,n=26); ring(b,x,-y,1.55,r8,.16,"ered",n=30,m=5)
    for s_,x in ((-1,-221),(1,-203)):
        X=lambda t:x-s_*4.4*(1-math.sin(t)); Z=lambda t:3*(1-math.cos(t))
        for i in range(6): a,c=i/6*1.4,(i+1)/6*1.4; b.face([(X(a),-850,Z(a)),(X(a),-838,Z(a)),(X(c),-838,Z(c)),(X(c),-850,Z(c))],"conc"); b.face([(X(a),-850,Z(a)),(X(c),-850,Z(c)),(X(c),-850,0),(X(a),-850,0)],"eblk2")
        b.box(1.8,12,0,2.6,"eblk2","ered",cx=x+s_*.8,cy=-844)
    for x,y,w,d,h in ((-215,828,5,2,.7),(-208,833,1,5,.5),(-219,831,3,1.4,.5)): b.box(w,d,0,h,"conc","fwhite",cx=x,cy=-y)
    stick(b,(-222,-822,.8),(-216,-822,.8),.09,"ered",5); [stick(b,(x,-822,0),(x,-822,.8),.07,"eblk",4) for x in (-222,-216)]
    # softball: backstop, dugouts, a low fence
    [stick(b,(hx+1.8+u,-hy+v,0),(hx+1.8+u,-hy+v,4.6),.1,"eblk",5) for u,v in ((-3.6,-2.6),(0,-1.8),(.8,1.8))]
    for z in np.arange(.4,4.7,.7): stick(b,(hx-1.8,-hy-2.6,z),(hx+1.8,-hy-1.8,z),.06,"metal",4); stick(b,(hx+1.8,-hy-1.8,z),(hx+2.6,-hy+1.8,z),.06,"metal",4)
    b.box(9,1.8,0,2.3,"eblk","ered",cx=hx-10,cy=-hy-3.4); b.box(1.8,9,0,2.3,"eblk","ered",cx=hx+3.4,cy=-hy+10); fe=[(hx-(hr_+1.9)*math.cos(a),-hy+(hr_+1.9)*math.sin(a),1.1) for a in np.arange(0,1.58,.08)]; tube(b,fe,.14,"fyel",5); [b.cyl(.07,0,1.1,"eblk",cx=p[0],cy=p[1],n=4) for p in fe]
    for q in CAGE:   # batting cages: a black frame with netting
        a_,b_,c_,d_=q.bounds
        for x in np.arange(a_,c_+.1,7): [stick(b,(x,-y,0),(x,-y,3.8),.1,"eblk",5) for y in (b_,d_)]; stick(b,(x,-b_,3.8),(x,-d_,3.8),.09,"eblk",4)
        for y in np.arange(b_,d_+.1,2): stick(b,(a_,-y,3.8),(c_,-y,3.8),.05,"metal",4)
        [stick(b,(a_,-y,z),(c_,-y,z),.06,"eblk",4) for y in (b_,d_) for z in (1.3,2.6,3.8)]; b.box(1.2,1,0,1.3,"ered","eblk",cx=c_-3,cy=-(b_+d_)/2)
    for i,(h9,q_) in enumerate(HOLES):   # mini golf: a flag at every hole, and oversized sports balls to putt around
        stick(b,(q_[0],-q_[1],0),(q_[0],-q_[1],3),.08,"fwhite",5); b.face([(q_[0],-q_[1],3),(q_[0]+1.5,-q_[1],2.6),(q_[0],-q_[1],2.1)],"ered"); b.cyl(.3,0,.08,"eblk","eblk",cx=q_[0],cy=-q_[1],n=10)
    for x,y,r9,m in ((-199,970,2.2,"orange"),(-195,995,2.4,"fwhite"),(-197,1020,2,"fyel")): ball(b,x,-y,r9,r9,r9,r9,m,16,10); ring(b,x,-y,r9,r9*1.01,.1,"eblk",n=24,m=4); ring(b,x,-y,r9,r9*1.01,.1,"eblk","y",24,4)
    def hoop(x,y,dx,dy): stick(b,(x-dx*1.4,-(y-dy*1.4),0),(x-dx*1.4,-(y-dy*1.4),3.6),.16,"eblk",5); stick(b,(x-dx*1.4,-(y-dy*1.4),3.4),(x,-y,3.4),.12,"eblk",4); b.box(1.9 if dy else .16,.16 if dy else 1.9,2.9,4.1,"fwhite","fwhite",cx=x,cy=-y); ring(b,x+dx*.5,-(y+dy*.5),3.1,.36,.07,"orange",n=10,m=4)
    for q in COURT: a_,b_,c_,d_=q.bounds; [hoop((a_+c_)/2,y,0,s) for y,s in ((b_+2.2,1),(d_-2.2,-1))]
    for q in COURTH: a_,b_,c_,d_=q.bounds; [hoop(x,(b_+d_)/2,s,0) for x,s in ((a_+2.2,1),(c_-2.2,-1))]
    a_,b_,c_,d_=PITCHF.bounds; my=(b_+d_)/2
    for x,s in ((a_+1.2,-1),(c_-1.2,1)): [stick(b,(x,-my+t,0),(x,-my+t,2.2),.12,"fwhite",5) for t in (-2.6,2.6)]; stick(b,(x,-my-2.6,2.2),(x,-my+2.6,2.2),.12,"fwhite",5)
    for u,v in ((a_-2,c_+2),): [b.box(v-u,.35,0,1,"fwhite","fwhite",cx=(u+v)/2,cy=-y) for y in (b_-2,d_+2)]; [b.box(.35,(d_-b_)/2-3,0,1,"fwhite","fwhite",cx=x,cy=-(my+s*((d_-b_)/4+2))) for x in (u,v) for s in (-1,1)]
    solid.append(PITCHF.buffer(2.6))
    # goal posts on the field
    for s in (-1,1): Y=-SY+s*55.5; stick(b,(SX,Y+s*1.6,0),(SX,Y,3.2),.22,"fyel",6); stick(b,(SX-2.9,Y,3.2),(SX+2.9,Y,3.2),.2,"fyel",5); [stick(b,(SX+t,Y,3.2),(SX+t,Y,11),.16,"fyel",5) for t in (-2.9,2.9)]
    # string lights over the lawns and the beer garden
    b8=b; b=B()
    def pole2(x,y,h=6.6): b.cyl(.16,0,h,"eblk",cx=x,cy=-y,n=6)
    def sag(p,q,h=6.4,d=1.5): P_=[(p[0]+(q[0]-p[0])*t,-(p[1]+(q[1]-p[1])*t),h-d*4*t*(1-t)) for t in [i/10 for i in range(11)]]; tube(b,P_,.09,"wire",3,False); L__=math.dist(p,q); [ball(b,p[0]+(q[0]-p[0])*t,-(p[1]+(q[1]-p[1])*t),h-d*4*t*(1-t)-.1,.3,.3,.3,"bulb",6,4) for t in [i/int(L__/1.5) for i in range(1,int(L__/1.5))]]
    for q in LAWN:
        a_,b_,c_,d_=q.bounds; ys=[b_+1+(d_-b_-2)*i/3 for i in range(4)]; [pole2(x,y) for x in (a_+1,c_-1) for y in ys]; [sag((a_+1,ys[i]),(c_-1,ys[i+1])) for i in range(3)]; [sag((c_-1,ys[i]),(a_+1,ys[i+1])) for i in range(3)]; [sag((x,ys[i]),(x,ys[i+1]),6.4,1) for x in (a_+1,c_-1) for i in range(3)]
        for x,y in ((a_+10,b_+10),(c_-9,b_+16),(a_+9,d_-14),(c_-11,d_-9),((a_+c_)/2,(b_+d_)/2)): b.box(5,1,.75,.9,"wood","wood",cx=x,cy=-y); [b.box(5,.5,.4,.5,"wood","wood",cx=x,cy=-y+t) for t in (-1.1,1.1)]; solid.append(sbox(x-3,y-2,x+3,y+2))
        solid+=[Point(x,y).buffer(.6) for x in (a_+1,c_-1) for y in ys]
    bx=[(-287,924),(-262,903),(-242,912),(-235,940),(-240,970),(-262,975),(-280,957)]; [pole2(x,y) for x,y in bx+[(-262,939)]]; [sag(p,(-262,939)) for p in bx]; b.done("string lights").pass_index=1; b=b8
    b.box(18,5,0,3.6,"timber","eblk2",cx=-262,cy=-908); b.box(20,7.4,3.6,4.1,"eblk","eblk2",cx=-262,cy=-908.6); b.box(15,.3,1.1,3.1,"warmin",cx=-262,cy=-910.7); solid.append(sbox(-273,903,-251,914)); flatsign("beer",-262,912.5,11,4.1,6.7,.5)
    # the big screen on the west lawn
    b.box(17,1.4,2,10.6,"eblk","eblk",cx=-455,cy=-914); [b.box(.8,1.2,0,2,"eblk","eblk",cx=-455+s*7,cy=-914) for s in (-1,1)]; solid.append(sbox(-465,911,-445,917)); flatsign("board",-455,914.8,16,2.6,10.1,.5)
    # food trucks, and small red tents
    def truck(x,y,c,c2,rot=0): b.T=move(x,-y,0,rot); b.box(8.4,2.8,.6,3.5,c,"fwhite"); b.box(2,2.5,.6,2.6,c,c,cx=5.1); b.box(1,2.3,1.7,2.5,"wdk","wdk",cx=5.7); b.box(5,.1,1.5,2.9,"warmin","warmin",cx=-.8,cy=-1.45); b.face([(-3.6,-1.5,3.2),(2,-1.5,3.2),(2,-3.4,2.7),(-3.6,-3.4,2.7)][::-1],c2); [b.box(1,2.9,0,1,"rubber",cx=t) for t in (-2.6,3.8)]; b.box(1.6,1.2,3.5,4.1,"metal","metal",cx=-2); b.T=None; solid.append(sbox(x-6,y-3.6,x+6,y+4))
    for x,y,c,c2 in ((-470,983,"ered","fwhite"),(-456,983,"fwhite","ered"),(-442,983,"eblk","ered"),(-438,1037.2,"fyel","fwhite")): truck(x,y,c,c2) if y<1000 else None
    truck(-243,990,"fyel","fwhite"); truck(-258,990,"ered","fwhite")
    def tent(x,y,s=2.6,c="ered"): p=[(x+s,-y+s,2.5),(x-s,-y+s,2.5),(x-s,-y-s,2.5),(x+s,-y-s,2.5)]; [b.face([p[i],p[(i+1)%4],(x,-y,4.2)],c if i%2 else "fred") for i in range(4)]; [b.cyl(.1,0,2.5,"fwhite",cx=q[0],cy=q[1],n=5) for q in p]; [b.face([(*p[i][:2],2.1),(*p[(i+1)%4][:2],2.1),p[(i+1)%4],p[i]],"fwhite") for i in range(4)]; solid.append(Point(x,y).buffer(s+1))
    for x,y in ((SX-30,978),(SX+30,978),(-433,957),(-428,1004),(-277,1010),(-428,1038.5),(-176,1070)): tent(x,y)
    # signs: the black road sign, premium parking gates
    for sx_,sy_,w,h in ((HX,1075,25,11.5),): b.prism([(sx_-w/2-1.6,-sy_-1.6),(sx_+w/2+1.6,-sy_-1.6),(sx_+w/2+1.6,-sy_+1.6),(sx_-w/2-1.6,-sy_+1.6)],0,.8,"conc","conc"); b.box(w,1.6,.8,h+.8,"eblk","eblk",cx=sx_,cy=-sy_); b.box(w+.3,1.9,.8,1.1,"ledr","ledr",cx=sx_,cy=-sy_); flatsign("road",sx_,sy_+.85,w-.6,1.2,h+.6,.5); solid.append(sbox(sx_-w/2-2,sy_-3,sx_+w/2+2,sy_+3))
    a_,b_,c_,d_=LOTW[4].bounds; gy=(b_+d_)/2; F_=LineString([(a_-1.6,b_-1.6),(c_+1.6,b_-1.6),(c_+1.6,d_+1.6),(a_-1.6,d_+1.6),(a_-1.6,b_-1.6)]).difference(unary_union([Point(a_-1.6,LOTW[4].bounds[1]+42.7).buffer(7),Point(c_+1.6,gy).buffer(4)]))
    for z in getattr(F_,"geoms",[F_]):
        for u,v in zip(list(z.coords),list(z.coords)[1:]): [tube(b,[(u[0],-u[1],h_),(v[0],-v[1],h_)],.09,"eblk",4) for h_ in (.4,1.5)]
        for t in np.arange(0,z.length,2.2): p=z.interpolate(t); b.cyl(.07,0,1.6,"eblk",cx=p.x,cy=-p.y,n=4)
        for t in np.arange(0,z.length+1,17.6): p=z.interpolate(t); b.box(.9,.9,0,2.3,"conc","fwhite",cx=p.x,cy=-p.y)
    X8,Y8=a_-3,b_+42.7; [b.box(1.8,1.8,0,5.4,"conc","eblk",cx=X8,cy=-Y8+t) for t in (-6.6,6.6)]; b.box(1.6,15,5.4,6.4,"eblk","ledr",cx=X8,cy=-Y8); b.box(9,1,0,3.6,"eblk","ledr",cx=X8-5,cy=-Y8-14); flatsign("prem",X8-5,Y8+14.6,8.6,.5,3.4,.5); solid.append(sbox(X8-10,Y8+11,X8,Y8+17)); b.done("grounds")
    bus(-198,1087.6,180,"red"); bus(-228,1120.4,0,"navy"); shelter(-222,1080.6,10,0); shelter(-198,1080.6,10,0); shelter(-248,1127.6,10,180); shelter(-230,1127.6,10,180); solid+=[sbox(-229,1078,-191,1083),sbox(-254,1124.6,-224,1130)]
# the sign where the drive begins, and the middle of the roundabout
b=B()
SG9=[(-24,672),(-318,1046),(-40,562)] if not MAIN else []   # black signs where you turn, so nobody gets lost
for x,y in SG9: b.box(20,1.8,0,8.4,"eblk","eblk",cx=x,cy=-y); b.box(20.4,2.1,0,.5,"ledr","ledr",cx=x,cy=-y); b.box(20.3,2.1,8.3,8.7,"ledr","ledr",cx=x,cy=-y); flatsign("stad" if y==562 else "road",x,y+1,19.4,.7,8.2,.5); solid.append(sbox(x-12,y-3,x+12,y+4))
FO=[p for p in RND if p!=W2]
for X9,Y9 in FO: b.cyl(4.6,0,1,"conc","pool",cx=X9,cy=-Y9,n=30); ring(b,X9,-Y9,1,4.6,.2,"ledr",n=30,m=5); [tube(b,[(X9+(4-2.6*k/6)*math.cos(a),-Y9+(4-2.6*k/6)*math.sin(a),1+3.4*math.sin(k/6*3.1416)) for k in range(7)],.12,"sprayw",4,False) for a in np.arange(0,6.28,.52)]; tube(b,[(X9,-Y9,1),(X9,-Y9,6)],[.5,.1],"sprayw",6)
for q in PONDS:   # a fountain in every pond
    x,y=q.centroid.x,q.centroid.y; b.cyl(1.2,WL,WL+.5,"conc","conc",cx=x,cy=-y,n=14); tube(b,[(x,-y,WL),(x,-y,WL+8)],[.55,.12],"sprayw",7); [tube(b,[(x+6.4*k/7*math.cos(a),-y+6.4*k/7*math.sin(a),WL+.3+4.6*math.sin(k/7*3.1416)) for k in range(8)],.14,"sprayw",4,False) for a in np.arange(0,6.28,.45)]
FL=[]   # flags along the drive
for l0,s,o in [(l,s,14.6) for l in DUAL for s in ("left","right")]:
    l=l0.parallel_offset(o,s); l=l if l.geom_type=="LineString" else max(l.geoms,key=lambda z:z.length)
    for i,t in enumerate(np.arange(26,l.length-20,40)):
        p=l.interpolate(t)
        if not rd.buffer(.4).contains(p) and not unary_union(solid+[lotU]).buffer(1).contains(p): b.cyl(.13,0,6.6,"eblk",cx=p.x,cy=-p.y,n=5); FL.append((p.x,p.y,i)); solid.append(Point(p.x,p.y).buffer(.5))
b.done("drive bits"); [flatsign(f"flag{i%2}",x+1.05,y+.05,1.9,1.7,6.5,.2) for x,y,i in FL]
# ═════════ planting
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SHR=[shrub(i) for i in range(4)]; FLW=[[shrub(20+i,(c,c,"leaf0"))] for i,c in enumerate(("ered","fwhite","fyel","pink","orange"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal","white","metal")]
S=unary_union([q.buffer(0) for q in solid]); hard=unary_union([walks,Point(-9000,0).buffer(1)]+([plaza,deck,TRACK.difference(TRACK.buffer(-5))]+COURT+COURTH if MAIN else [])); pS,pH,pR,pW=prep(S),prep(hard),prep(unary_union([rd,lotU])),prep(water.buffer(1.4)); GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<max(d,e)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def can(x,y,r,wall,road=None,hardok=False): p=Point(x,y); return not(pR.intersects(p.buffer(road or r)) or pS.intersects(p.buffer(wall)) or (not hardok and pH.intersects(p.buffer(r))) or pW.intersects(p.buffer(r)))
def add(k,x,y,s,d,z=None): rem(x,y,d); put(R.choice(k),x,y,s,R.uniform(0,6.28),zat(x,y) if z is None else z,ix=1)
FRONT=sbox(-484,1070,20,1092)
def row(l,off,step,k,s,d,wall=3,r=1,jit=.1):
    for i in range(int(l.length/step)):
        t=(i+.5)*step; p,q=l.interpolate(t),l.interpolate(t+.3); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; x,y=p.x-dy/n_*off,p.y+dx/n_*off
        if can(x,y,r,wall) and far(x,y,d) and not (MAIN and abs(off)>15 and FRONT.contains(Point(x,y))): add(k,x,y,s*R.uniform(1-jit,1+jit),d)
# the median: a tall palm, then flowers and round shrubs, all the way out
def island(l,step,sz=1.02):
    for i,t in enumerate(np.arange(4,l.length-3,step)):
        p=l.interpolate(t); q=l.interpolate(t+.3)
        if not any(z.buffer(-1.6).contains(p) for z in ISL): continue
        put(PM[i%5],p.x,p.y,sz*R.uniform(.95,1.08),R.uniform(0,6),0,ix=1); rem(p.x,p.y,4); c=FLW[(i//3)%3]
        dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; nx_,ny_=-dy/n_,dx/n_
        for u in np.arange(1.5,step,1.45):
            w=l.interpolate(t+u)
            for o in (-1.9,0,1.9): 
                if any(z.buffer(-1.1).contains(Point(w.x+nx_*o,w.y+ny_*o)) for z in ISL): put(R.choice(c if o or R.random()<.3 else SHR),w.x+nx_*o,w.y+ny_*o,R.uniform(.66,.84),u,0,ix=1)
ISL=polys(medB); [island(l,11) for l in DUAL]; ISL=polys(medS); island(LineString([(20,440),(20,610)]),11,.95) if ISL else None
for c_,r_ in [(p,8.6) for p in RND]:
    for k,(rr,kd) in enumerate(((r_+1.2,FLW[0]),(r_-.6,FLW[1]))): [put(R.choice(kd),c_[0]+rr*math.cos(a),c_[1]+rr*math.sin(a),.8,a,0,ix=1) for a in np.arange(0,6.28,1.5/rr)]
if MAIN: [put(PM[i],W2[0]+3*math.cos(i*2.1),W2[1]+3*math.sin(i*2.1),.85,i,0,ix=1) for i in range(3)]; [put(R.choice(SHR),W2[0]+a*math.cos(a*2.4),W2[1]+a*math.sin(a*2.4),.8,a,0,ix=1) for a in np.arange(.8,4.4,.3)]
for i,q in enumerate(BEDS):   # beds: a row of flowers in front, green behind, a palm in each end
    c=q.buffer(-1.0); a_,b_,c_,d_=q.bounds; pk=prep(q.buffer(-.55)); G_=[]
    for _ in range(260):
        x,y=R.uniform(a_,c_),R.uniform(b_,d_)
        if pk.contains(Point(x,y)) and all((x-u)**2+(y-v)**2>1.3 for u,v in G_): G_.append((x,y)); rem(x,y,1.2); put(R.choice(FLW[i%3] if R.random()<.72 else SHR),x,y,R.uniform(.7,.9),x,0,ix=1)
for l in DUAL:
    for s in (1,-1): row(l,s*18.8,12,PM,1.16,5,2.5); row(l,s*26.5,14,TR,1.05,5,3)
for s in (-1,1): [(row(LineString([(20,440),(20,612)]),s*14.2,11,PM,1.0,5,2.5)) for _ in mS[:1]]
for l in TWO:
    for s in (-1,1): row(l,s*8,13,(PM if s>0 else TR) if l in (srd2 if MAIN else None,) else (TR if s>0 else PM),.95,5,2.4,1.2)
[row(l,-4,30,TR,.85,6,2.5) for l in TRL]; [row(l,s*(w+1.2),1.5,FLW[0]+FLW[1]+SHR,.8,1.2,1,.5) for l,w in [(q,2.4) for q in EW]+[(q,4) for q in NP] for s in (-1,1)]; [row(l,s*(w+2.6),9.5,PM,.95,4,2,.8) for l,w in [(q,2.4) for q in EW]+[(q,4) for q in NP] for s in (-1,1)]
# parking gardens: a tree on every island, hedges down the strips
for i,(x,y) in enumerate(TREEI):
    if G0[0]<x<G0[2] and G0[1]<y<G0[3]: put(TR[i%5] if i%3 else PM[i%5],x,y,.78 if i%3 else .95,R.uniform(0,6),ix=1); [put(R.choice(SHR if u%2 else FLW[(i//2)%2]),x,y+v,.78,u,ix=1) for u,v in enumerate((-4.6,-3.2,3.2,4.6))]; rem(x,y,3)
for x0,x1,y in STRIPS_:
    for x in np.arange(x0+1,x1-1,1.5):
        if G0[0]<x<G0[2] and G0[1]<y<G0[3] and all(abs(x-u)>1.8 or abs(y-v)>1 for u,v in TREEI): put(R.choice(SHR),x,y,R.uniform(.72,.88),x,ix=1)
    for x in np.arange(x0+15,x1-8,27): 
        if G0[0]<x<G0[2] and G0[1]<y<G0[3]: put(R.choice(TR),x,y,.62,x,ix=1)
for l in LOTS: e=LineString(l.buffer(3.4).exterior.coords); row(e,0,1.6,SHR,1.0,1.2,1.1,.6); row(LineString(l.buffer(4.6).exterior.coords),0,10,TR+PM,.8,5,2.2,1)
if MAIN:
    NOP=unary_union(COURT+TENN+PICK+VOLL+[FLAG]+CAGE).buffer(3.4); [put(PM[int(x)%5],x,1087.8,1.0,x,ix=1) for x in np.arange(-478,18,10.5) if can(x,1087.8,.8,2,hardok=True) and not NOP.intersects(LineString([(x,1088),(x,1078)]))]; [put(R.choice(SHR),x,1088.2,.95,x,ix=1) for x in np.arange(-478,18,1.7) if can(x,1088.2,.4,1,hardok=True)]; [row(LineString([(-480,y),(20,y)]),0,1.6,FLW[0]+FLW[1],.72,1.1,1,.3) for y in (1085.9,)]
    for x,y,r_,k in PL: put(R.choice(TR if k=="t" else PM),x,y,.72 if k=="t" else 1.0,R.uniform(0,6),.8,ix=1); [put(R.choice(SHR+FLW[0]),x+r_*.66*math.cos(a),y+r_*.66*math.sin(a),.66,a,.8,ix=1) for a in np.arange(0,6.28,1.25/(r_*.66))]
    e9=LineString(DGAR.buffer(-1.6).exterior.coords)
    for i in range(int(e9.length/1.5)):
        p=e9.interpolate(i*1.5)
        if not sbox(HX-14,1072,HX+14,1079).contains(p): put(R.choice(FLW[0] if i%6<3 else FLW[1]),p.x,p.y,.85,i,ix=1)
    for x,y in ((HX-14,1056),(HX+14,1056),(HX-5,1051),(HX+5,1051)): put(PM[int(abs(x))%5],x,y,.95,x,ix=1)
    for _ in range(420):
        x,y=R.uniform(HX-18,HX+18),R.uniform(1048,1082)
        if DGAR.buffer(-2.6).contains(Point(x,y)) and not sbox(HX-14.6,1071,HX+14.6,1078).contains(Point(x,y)) and far(x,y,1.7): rem(x,y,1.5); put(R.choice(SHR+FLW[2]),x,y,R.uniform(.7,.9),x,ix=1)
    for q in KID:
        a_,b_,c_,d_=q.bounds; pk=prep(q.buffer(-1.1)); G_=[]
        for _ in range(900):
            x,y=R.uniform(a_,c_),R.uniform(b_,d_)
            if pk.contains(Point(x,y)) and all((x-u)**2+(y-v)**2>1.9 for u,v in G_): G_.append((x,y)); put(R.choice(SHR if R.random()<.7 else FLW[0]),x,y,R.uniform(.75,.95),x,.8,ix=1)
        n_=0; pp=prep(q.buffer(-3.4)); H8=[]
        for _ in range(300):
            x,y=R.uniform(a_,c_),R.uniform(b_,d_)
            if n_<4 and pp.contains(Point(x,y)) and all((x-u)**2+(y-v)**2>60 for u,v in H8): H8.append((x,y)); n_+=1; put(PM[n_],x,y,1.05,x,.8,ix=1)
    for i,a in enumerate(np.arange(0,6.28,1.5/15.8)): put(R.choice(FLW[0] if i%4<2 else SHR),GL[0]+15.8*math.cos(a),GL[1]+15.8*math.sin(a),.9,a,.6,ix=1)
    for a in np.arange(.4,6.6,1.05): put(PM[int(a*3)%5],GL[0]+17.4*math.cos(a),GL[1]+17.4*math.sin(a),.8,a,.6,ix=1)
    lng=B(); lng.box(.95,2.2,.15,.4,"fwhite","fwhite"); lng.face([(-.47,.4,.45),(.47,.4,.45),(.47,1.2,1.1),(-.47,1.2,1.1)],"ered"); LG=lng.done("lng",True); UM=[umbrella("ered","fwhite"),umbrella("eblk2","ered")]
    e=POOLF.buffer(3.6).exterior
    for i in range(int(e.length/1.7)):
        p=e.interpolate(i*1.7); c=POOLF.centroid
        if i%9<7 and can(p.x,p.y,.2,.4,hardok=True): q=e.interpolate(i*1.7+.3); a=math.atan2(-(q.y-p.y),q.x-p.x); nx_,ny_=-math.sin(a),math.cos(a); put(LG,p.x,p.y,.95,a if nx_*(p.x-c.x)-ny_*(p.y-c.y)>0 else a+math.pi)
        if i%9==8: o=POOLF.buffer(5).exterior; o=o.interpolate(o.project(p)); put(UM[0],o.x,o.y,1.1,0)
    for x,y in ((-540,822),(-540,850),(-526,836),(-536,836)): put(UM[1],x+H_,y,1.1,0)
    pb=prep(BEER.buffer(-3.4)); T_=[]
    for _ in range(400):
        x,y=R.uniform(-290,-230),R.uniform(916,980)
        if pb.contains(Point(x,y)) and math.hypot(x+262,y-939)>3 and can(x,y,.5,2.4,hardok=True) and all((x-u)**2+(y-v)**2>38 for u,v in T_): T_.append((x,y)); put(UM[len(T_)%2],x,y,1.12,0)
    for i,q in enumerate((sbox(-512,952,-503,1024),sbox(-428,975,-425,979))): pass
    row(LineString(YARD.buffer(-1).exterior.coords),0,9,TR+PM,.88,5,3); row(LineString(TRACK.buffer(-8).exterior.coords),0,11,PM,.9,6,3)
    row(LineString([(HX-71,914),(HX+71,914)]),-6,8,TR,.8,5,3); [row(LineString([(x,952),(x,1080)]),0,14,PM,1.0,6,2,.6) for x in (HX-60,HX+60)]
    row(LineString([(-481.5,940),(-481.5,1080)]),0,9,TR,.8,5,2,.4)
drv=prep(ALLW.buffer(34)); cp=prep(unary_union([camp.buffer(4),YARD.buffer(2)]+LAWN+[l.buffer(5) for l in LOTS]) if MAIN else Point(-9000,0).buffer(1)); nt=0
for _ in range(500):   # a few park trees on the lawns by the drive
    x,y=R.uniform(G0[0],G0[2]),R.uniform(G0[1],G0[3])
    if drv.contains(Point(x,y)) and not cp.contains(Point(x,y)) and can(x,y,3,4) and far(x,y,14): add(TR if R.random()<.7 else PM,x,y,R.uniform(.9,1.15),12)
SRc=np.array(srd.coords); SR9=lambda x:float(np.interp(-x,-SRc[:,0],SRc[:,1]))
def openland(x,y):   # what stays grass
    if MAIN: return x>88+8*math.sin(y*.03) and 600+8*math.sin(x*.05)<y<1090
    return x<34 and SR9(x)+12+5*math.sin(x*.05)<y<1098+6*math.sin(x*.05)
if PART!="drive":
    GR=[]; Q=random.Random(9 if MAIN else 14)
    for _ in range(900):
        x,y=Q.uniform(G0[0],G0[2]),Q.uniform(560,1095)
        if len(GR)<(1 if MAIN else 17) and openland(x,y) and not drv.contains(Point(x,y)) and all(math.hypot(x-u,y-v)>74 for u,v in GR): GR.append((x,y))
    for gx9,gy9 in GR:
        for _ in range(Q.randint(4,9)*3):
            x,y=gx9+Q.gauss(0,11),gy9+Q.gauss(0,7)
            if can(x,y,3,4) and far(x,y,6.4): add(TR,x,y,Q.uniform(.9,1.3),6.4)
        for _ in range(26):
            x,y=gx9+Q.gauss(0,17),gy9+Q.gauss(0,10)
            if can(x,y,1,2) and far(x,y,2): rem(x,y,1.6); put(Q.choice(SHR),x,y,Q.uniform(.7,1.2),x,0,ix=1)
    for _ in range(9 if not MAIN else 2):   # drifts of wildflowers
        x0,y0=Q.uniform(-640,20) if not MAIN else Q.uniform(95,170),Q.uniform(620,1080); c=FLW[Q.randrange(5)]
        for _ in range(150):
            x,y=x0+Q.gauss(0,15),y0+Q.gauss(0,5.5)
            if G0[0]+2<x<G0[2]-2 and openland(x,y) and can(x,y,.8,1) and far(x,y,1.5): rem(x,y,1.3); put(Q.choice(c if Q.random()<.8 else SHR),x,y,Q.uniform(.45,.65),x,0,ix=1)
for _ in range(62000 if MAIN else 30000 if PART=="meadow" else 9000):   # and woods past that
    x,y=R.uniform(max(G0[0],VIEW[0]-14),min(G0[2],VIEW[2]+14)),R.uniform(max(G0[1],VIEW[1]-6),min(G0[3],VIEW[3]+34))
    if drv.contains(Point(x,y)) or cp.contains(Point(x,y)) or (PART!="drive" and openland(x,y)) or (MAIN and -480<x<-168 and y>690 and y<1088): continue
    if can(x,y,3.6,4.8) and far(x,y,5.7): add(TR if R.random()<.76 else PM,x,y,R.uniform(.85,1.2),R.uniform(5.1,6.3)); nt+=1
for q in PONDS:   # reeds and rocks at the edge of the ponds
    e=q.buffer(1.8).exterior
    for t in np.arange(0,e.length,1.9):
        p=e.interpolate(t+R.uniform(-.6,.6))
        if math.sin(t*.16+q.area)>-.2 and G0[0]+3<p.x<G0[2]-3 and G0[1]+3<p.y<G0[3]-3 and not pR.intersects(p.buffer(1)): put(R.choice(SHR+(FLW[2] if R.random()<.3 else [])),p.x,p.y,R.uniform(.6,1),t,zat(p.x,p.y),ix=1)
print("woods",nt); b=B(); LP=[]
def lamp(x,y,h=4.8):
    if can(x,y,.05,.9,hardok=True) and all((x-u)**2+(y-v)**2>110 for u,v in LP): LP.append((x,y)); b.cyl(.13,0,h,"eblk",cx=x,cy=-y,n=5); b.box(1.5,.5,h,h+.2,"eblk","ledw2",cx=x,cy=-y)
for l in (TRL+EW+NP+YP[:3]): [lamp(q.interpolate(t).x,q.interpolate(t).y) for q in (par(l,2.2),) for t in np.arange(5,q.length,17)]
if MAIN:
    rl_=LineString(STAD.buffer(20).exterior.coords); [lamp(rl_.interpolate(t).x,rl_.interpolate(t).y) for t in np.arange(12,rl_.length,24)]; [lamp(x,y) for x in range(-476,20,24) for y in (978,1039.5)]
b.done("lamps"); Hr=math.pi/2
for i,(x,y,bl,l) in enumerate(STALL):
    f=.42 if bl else .74 if l in LOTH else .5
    f+=.22*math.sin(x*.05+y*.03)
    if G0[0]<x<G0[2] and G0[1]<y<G0[3] and R.random()<f: put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
def cars(l,off,step,d,sk=0):
    for t in np.arange(12+sk,l.length-8,step):
        t+=R.uniform(-9,9); p,q=l.interpolate(t),l.interpolate(t+.4)
        if any(j.buffer(3).contains(p) for j in JN): continue
        dx,dy=(q.x-p.x)*d,(q.y-p.y)*d; n_=math.hypot(dx,dy) or 1; put(R.choice(CR),p.x-dy/n_*off,p.y+dx/n_*off,1,math.atan2(-dy,dx)-Hr)
for i,l in enumerate(blv): d=-1 if i%2==0 else 1; cars(l,2.1,72,d,7*i); cars(l,-2.1,98,d,24)
for l in TWO: cars(l,2.2,92,-1); cars(l,2.2,84,1,18)
for l,d in zip(mS,(1,1,-1,-1)): cars(l,2,46,d); cars(l,-2,60,d,14)
if MAIN: [put(R.choice(CR),GL[0]+r_*math.cos(a),GL[1]+r_*math.sin(a),1,-a) for r_,a in ((29.6,.5),(25.4,2.4),(29.6,3.4),(29.6,-.5),(25.4,-.1))]
for o in list(bpy.data.objects):   # nothing tall in the middle of a roundabout with a fountain
    if o.type=="MESH" and o.data.name.split(".")[0] in ("t","p") and any(math.hypot(o.location.x-x,-o.location.y-y)<11.5 for x,y in FO): bpy.data.objects.remove(o)
exec(open("common_render.py").read())
