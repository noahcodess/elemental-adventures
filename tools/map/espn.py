"""Elemental ESPN Sports Resort, ESPN Stadium, their parking and the one-curve drive. PART=main is the campus, PART=meadow is the drive through the grass. See espn_plan.py for the two frames."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
import shapely.affinity as aff
from arena import *; from steam import metals; from dunes import space, lunar2; from espn_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "e1"; GN="ge"+PART; PLAT=[]
R=random.Random(51); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
G_=Ground(*G0,k=K,seed=77); g=G_; dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
class Turned:   # the same painter, working in the S or H frame
    def __init__(s,F): s.F=F
    def __getattr__(s,n): return getattr(G_,n)
    def lay(s,q,cols,noise=(20,5),lines=None,**k):
        q=aff.affine_transform(q,s.F).intersection(W0.buffer(-1)); q=unary_union([z for z in polys(q)]) if q.geom_type!="Polygon" else q
        if not q.is_empty: G_.lay(q,cols,noise,lines=(lambda L,f:lines(L,lambda p:f(pt(s.F,p[0],p[1])))) if lines else None,**k)
    def line(s,pts,*a,**k): G_.line([pt(s.F,p[0],p[1]) for p in pts],*a,**k)
word0=word; WF=[None]
def word(t,x,y,h,rot=0): word0(t,*(pt(WF[0],x,y) if WF[0] else (x,y)),h,rot+(30 if WF[0] is FH else 0))
def frame(F): global g; WF[0]=F; g=Turned(F) if F else G_
frame([1,0,0,1,0,0]); WF[0]=None
mow=lambda s,v=16:(lambda L,f:[cv2.fillPoly(L,[np.array([f(p) for p in ((x,BB[1]),(x+s,BB[1]),(x+s-30,BB[3]),(x-30,BB[3]))],np.int32)],v,cv2.LINE_AA,4) for x in np.arange(BB[0]-30,BB[2]+40,2*s)])
GRN=("#6fa444","#82b653","#95c462"); keepout=unary_union([rd,lotU]); ALLW=unary_union(DUAL); PLZ=("#b1aca3","#bfbab1","#cdc8bf")
# ═════════ open grass: long soft bands of lighter and darker green
big=W0.difference(unary_union([rd.buffer(.6),water.buffer(2)])); G_.lay(big,("#7caf4b","#8dbd59","#a0ca6a"),(90,24),edge=0,shadow=0); QR=random.Random(5)
for _ in range(80):
    x,y=QR.uniform(-1200,30),QR.uniform(560,1200); w=QR.uniform(26,70); q=aff.rotate(aff.scale(Point(x,y).buffer(1),w,w*.4),QR.uniform(-30,30)).difference(rd.buffer(2)).difference(water.buffer(3)).intersection(W0.buffer(-16)); c=QR.choice(("#6a9d3f","#b4d67c","#a9cf70","#73a646"))
    if not q.is_empty: G_.tint(q,c,.34,5)
driveL=ALLW.buffer(34).intersection(W0).difference(keepout.buffer(.6)).difference(water.buffer(3)); g.lay(driveL.buffer(-3).buffer(3),("#78ab49","#8bbb58","#9ac665"),edge=0,shadow=0)
grass_lines=mow(5)
TILE=sbox(-622,783.2,-502,868.6)
# ═════════ walks
def wander(l,side,t0,t1,off=35,amp=4):   # a path that wanders along beside the road
    L_=l.parallel_offset(off,side); L_=L_ if L_.geom_type=="LineString" else max(L_.geoms,key=lambda z:z.length); P_=[]
    for t in np.arange(t0,L_.length-t1,14): p=L_.interpolate(t); q=l.interpolate(l.project(p)); d_=math.dist((p.x,p.y),(q.x,q.y)) or 1; o=amp*math.sin(t*.05); P_.append((p.x+(p.x-q.x)/d_*o,p.y+(p.y-q.y)/d_*o))
    return LineString(curve(P_,False,6))
TRL=[wander(way[0],"right",26,30)]; TRL=[sc((2,655),(-20,664),*[c for c in TRL[0].coords if c[0]>-182 and c[0]<-48][::3],(-206,1014),(-236,1022),(-263,1021))]
YP=[LineString([(-105,778),(-105,912)]),LineString([(-186,849),(-186,962)]),sc((-186,884),(-150,888),(-105,884),(-70,888),(-40,880),(0,884)),LineString([(-127,832),(-105,832)]),LineString([(-105,836),(-90,836)]),LineString([(-198,990),(-176,990)])]+[LineString([(x,1118),(x,1134)]) for x in (HX-58,HX+22)]+[LineString([(12,y),(33,y)]) for y in (962,1030)]
EW=[LineString([(-621,592+95.6*k-5.1),(-470,592+95.6*k-5.1)]) for k in (2,3,4)]+[LineString([(-621,682.5),(-498,682.5)])]
EW+=[LineString([(-756,y),(-621,y)]) for y in (682.5,969.3)]+[LineString([(-756,y),(-655,y)]) for y in (1160.5,1256.1)]+[LineString([(-655,969.3),(-655,1064.9),(-756,1064.9)]),LineString([(-655,1256.1),(-655,1135.7),(-619,1135.7)]),LineString([(-494,440),(-494,716),(-474,715.4)])]   # the sidewalks between the newer lots, all the way to the stadium's side of the road
XW=[(WX,682.5,"x"),(WX,969.3,"x"),(WX,1135.7,"x"),(-494,566,"y"),(-486,716,"x")]; NP=[LineString([(SX,669),(SX,712)])]
GLK=((-263,792),(-228,781))   # stadium gate to garage
plazaS=campS.difference(STADU.buffer(-2)); plazaH=campH.difference(HOTU.buffer(-1)); TGP=Point(TG).buffer(TGR,40)
GPW=sbox(SX-4.6,1120,SX+4.6,GPR.bounds[3]); BPU=unary_union([l.buffer(2.6,cap_style=2) for l in BPT]+[sbox(-620,1133.4,-368,1138),sbox(-336,1133.4,-229,1138)]); hardS=unary_union([plazaS,TGP,LineString(GLK).buffer(5),GPW,BPU]).difference(rdS.buffer(.4)); wS_=unary_union([l.buffer(2.4) for l in EW]+[l.buffer(4) for l in NP]).difference(unary_union([rdS.buffer(.4),lotUS.buffer(.4),hardS])); wH_=unary_union([l.buffer(2.1) for l in YP]).difference(unary_union([rdH.buffer(.4),lotUH.buffer(.4),plazaH]))
wW_=unary_union([l.buffer(1.7) for l in TRL]+[PROM.buffer(5),Point(PNODE).buffer(13),GWALK.buffer(2)]).difference(unary_union([rd.buffer(.4),toS(hardS),toH(plazaH)])); STONE=("#d3cec4","#e0dbd1","#ebe7de")
lay(wW_.intersection(W0.buffer(-1)),STONE,grid(2.1,26),rim="#b9b1a4")
# ═════════ roads
g.lay(rd.intersection(W0),("#6f7278","#7d8086"),(18,4),edge=.12,rim="#d3cec1")
for q in polys(medB)+polys(medS): g.lay(q.intersection(W0),("#7fb04f","#9ac665"),edge=.2,rim="#e6e3d8",shadow=.2)
JN=[Point(p).buffer(31) for p in RND]+OPEN; jx=unary_union(JN)
for l in hwc: stripe(l,W_,.24,(3,5)); [stripe(par(l,d),W_ if d<0 else Y_,.24) for d in (-6,6)]
for l in blv+mS: stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
jx=unary_union([Point(p).buffer(24) for p in RND]+OPEN+[l.buffer(6,cap_style=2) for l in links]+[ALLW.buffer(14),Point(wS(-236,566)).buffer(8),Point(wS(-236,632)).buffer(8),Point(wS(WX,826)).buffer(8),Point(wS(WX,GY)).buffer(9),Point(wS(-200,GY)).buffer(8)]); [stripe(par(l,d),Y_,.18) for l in TWO for d in (-.26,.26)]
for c_ in RND: stripe(LineString(Point(c_).buffer(17).exterior.coords),W_,.2,(2,2.4),None)
# ═════════ parking with gardens in it
STALLW=[]; PARKG=[]
def lots_in(F,LL,blue,p):
    global STRIPS_,TREEI,STALL
    frame(F); STRIPS_=[]; TREEI=[]; STALL=[]
    for l in LL: glot(l,blue)
    PARKG.append((F,LL,STRIPS_,TREEI)); [STALLW.append((*pt(F,x,y),TH if F is FH else 0,.42 if bl else p)) for x,y,bl,l in STALL]
STRIPS_=[]; TREEI=[]
def glot(l,blue):
    A_,b,C_,d=l.bounds; g.lay(l,("#767a80","#868a8f"),(22,4),edge=.06,rim="#dcd9ce"); n=round((d-b-7)/PITCH); b=LOBY if l is LOBL else b; n=round((LOBR.bounds[3]-b-7)/PITCH) if l is LOBL else n
    for r in range(n):
        y=b+7+r*PITCH; a,c=(lambda q:(max(z[0] for z in q),min(z[2] for z in q)))([l.intersection(LineString([(A_-5,y+o),(C_+5,y+o)])).bounds for o in (.1,6,12.4,18)]); x0,x1=a+8.6,c-8.6; m=max(1,round((x1-x0)/27)); xs=[x0+(x1-x0-3)*i/m for i in range(m+1)]
        q=unary_union([sbox(x0,y+5,x1,y+7.6)]+[sbox(x,y+.4,x+3,y+12.2).buffer(-1.3).buffer(1.3) for x in xs]).buffer(.6).buffer(-.6); g.lay(q,("#74a845","#8bbb58"),edge=.2,rim="#e6e3d8",shadow=.25); STRIPS_.append((x0,x1,y+6.3)); TREEI.extend((x+1.5,y+6.3) for x in xs)
        for u,v in zip(xs,xs[1:]):
            k=int((v-u-3)/2.75); w=(v-u-3)/k
            for i in range(k+1): X=u+3+i*w; [g.line([(X,y0),(X,y1)],"#eceeef",.2) for y0,y1 in ((y+.1,y+4.8),(y+7.8,y+12.5))]
            for i in range(k):
                X=u+3+(i+.5)*w
                for s,Y in ((-1,y+2.4),(1,y+10.2)): bl=blue(X,Y); STALL.append((X,Y,bl,l)); (g.lay(sbox(X-w/2+.15,Y-2.3,X+w/2-.15,Y+2.3),("#3b78b8","#4a86c4"),edge=0,shadow=0) if bl else None)
        if r<n-1: [arrow(x,y+16.1,0 if r%2 else 180,.8) for x in np.arange(a+20,c-14,36)]
if MAIN:
    lots_in(FS,LOTSS,lambda x,y:(y>1142 and y<1160 and abs(x-SX)<36) or (x>-530 and LOTW[3].bounds[1]+60<y<1090) or (x>-300 and LOTN[0].bounds[1]+66<y<700),.5); lots_in(FH,LOTH,lambda x,y:HX-32<x<HX+8 and y<1146,.74)
    frame(FS); jx=None; g.lay(unary_union([l.buffer(3.9,cap_style=2) for l in lkS]).intersection(unary_union(LOTSS).buffer(.8)),("#72757b","#80838a"),(18,4),edge=0,shadow=0)
    for x,y,r_ in POCKS:   # the pockets of parking on the new road
        for s in (-1,1): g.line([(x+s*1.45,y-2.5),(x+s*1.45,y+2.5)] if not r_ else [(x-2.5,y+s*1.45),(x+2.5,y+s*1.45)],"#eceeef",.2)
        STALLW.append((*pt(FS,x,y),0 if not r_ else math.pi/2,.55))
    for x in (-420,-500,-590,-300): arrow(x,1093,180); arrow(x,1097.3,180); arrow(x,1110.7,0); arrow(x,1115,0)
    for a in ((-500,563.8,180),(-350,568.4,0),(WX-2.2,640,-90),(WX+2.2,760,90),(WX-2.2,940,-90),(WX+2.2,1020,90),(-560,823.7,180),(-545,828.3,0),(-488.2,730,90),(-483.8,790,-90),(-380,678.7,180),(-360,683.3,0),(-233.8,600,90),(-238.2,606,-90)): arrow(*a)
    zebra(SX,GY,9,"y"); zebra(SX,GY2,9,"y"); [zebra(x_,y_,9.2,o_) for x_,y_,o_ in XW]; zebra(SX,681,9.4,"y"); [zebra(-486,592+95.6*k-5.1,9.4,"x") for k in (2,)]; word("BUS",-309,1088,2.2); word("BUS",-282,1120.6,2.2)
    # ═════════ stadium grounds
    lay(unary_union([STAD.buffer(24),sbox(-476,686,-232,930)]).buffer(6).buffer(-6).difference(unary_union([rdS.buffer(1),lotUS.buffer(1),hardS])),GRN,mow(5),rim=None); lay(TILE.difference(rdS.buffer(.8)),GRN,mow(5),rim=None)
    lay(wS_,STONE,grid(2.1,26),rim="#b9b1a4")
    def pavers(L,f):
        grid(2.2,24)(L,f)
        for d in (8,17): dr(L,f,list(STAD.buffer(d).exterior.coords),92,int(1.3*G_.k))
        for y in (978,1037.5,1041): dr(L,f,[(-480,y),(-138,y)],74,int(.8*G_.k))
        for x in (-226,-172): dr(L,f,[(x,842),(x,1084)],64,int(.8*G_.k))
        for y in (846,889,943): dr(L,f,[(-228,y),(-138,y)],64,int(.8*G_.k))
        for i in range(0,288,8): a=i/288*6.2832; x,y=sup(SA,SB,2.35,a); dr(L,f,[(SX+x*1.02,SY+y*1.02),(SX+x*1.3,SY+y*1.24)],70,int(.8*G_.k))
    lay(plazaS,PLZ,pavers,rim="#989187"); lay(LineString(GLK).buffer(5).difference(plazaS).difference(GARE),PLZ,grid(2.2,24),rim="#989187")
    lay(unary_union([GPW,BPU]).difference(rdS.buffer(.4)).difference(lotUS.buffer(.3)),PLZ,grid(2.2,24),rim="#989187"); lay(unary_union([sbox(SX-10.6,1138,SX-4.9,GPR.bounds[3]),sbox(SX+4.9,1138,SX+10.6,GPR.bounds[3])]).difference(rdS.buffer(.8)),GRN,None,rim=None)
    lay(TGP,PLZ,lambda L,f:[dr(L,f,list(Point(TG).buffer(r).exterior.coords),88,int(.9*G_.k)) for r in (12.6,16)]+[dr(L,f,[(TG[0]+9*math.cos(a),TG[1]+9*math.sin(a)),(TG[0]+17*math.cos(a),TG[1]+17*math.sin(a))],64,int(.5*G_.k)) for a in np.arange(0,6.28,.393)],rim="#e0463f")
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
    def court(q,c1,c2,wood=False):
        a,b,c,d=q.bounds; g.lay(q.buffer(1.6),("#25272e","#30333b"),edge=.05,rim="#e8e4da"); v=d-b>c-a; i=q.buffer(-1.2); g.lay(i,c1,edge=0,shadow=0); a,b,c,d=i.bounds; mx,my=(a+c)/2,(b+d)/2; ln=lambda p:g.line(p,"#ffffff",.24); ln([(a,b),(c,b),(c,d),(a,d),(a,b)]); T=(lambda u,w:(mx+w,my+u)) if v else (lambda u,w:(mx+u,my+w)); H=(d-b)/2 if v else (c-a)/2; W=(c-a)/2 if v else (d-b)/2
        ln([T(0,-W),T(0,W)]); ln(list(Point(mx,my).buffer(1.9).exterior.coords))
        for s in (-1,1):
            k=PC([T(s*H,-2.45),T(s*H,2.45),T(s*(H-5.8),2.45),T(s*(H-5.8),-2.45)]); g.lay(k,c2,edge=0,shadow=0); ln(list(k.exterior.coords)); ln([T(s*(H-5.8)-s*1.8*math.sin(t),1.8*math.cos(t)) for t in np.arange(0,3.2,.3)]); ln([T(s*H,-6.6)]+[T(s*(H-1.6)-s*6.7*math.sin(t),-6.6*math.cos(t)) for t in np.arange(.2,3,.2)]+[T(s*H,6.6)])
    for q in COURT: court(q,("#cf343c","#da4249"),("#25272e","#30333b"))
    q=PITCHF; g.lay(q.buffer(2),("#d9d5cc","#e4e0d7"),edge=.05,rim="#ffffff"); a,b,c,d=q.bounds
    for i in range(12): w=(c-a)/12; g.lay(sbox(a+i*w,b,a+i*w+w,d),("#3a9440","#419c46") if i%2 else ("#4dae50","#55b658"),edge=0,shadow=0)
    ln=lambda p:g.line(p,"#ffffff",.26); a,b,c,d=q.buffer(-1.4).bounds; mx,my=(a+c)/2,(b+d)/2; ln([(a,b),(c,b),(c,d),(a,d),(a,b)]); ln([(mx,b),(mx,d)]); ln(list(Point(mx,my).buffer(4).exterior.coords)); [ln([(x,my-6.5),(x+s*5.5,my-6.5),(x+s*5.5,my+6.5),(x,my+6.5)]) for x,s in ((a,1),(c,-1))]
    def lines(q,P_): [g.line([(q[0]+u*(q[2]-q[0]),q[1]+v*(q[3]-q[1])) for u,v in p],"#ffffff",.22) for p in P_]
    BOXL=[(0,0),(1,0),(1,1),(0,1),(0,0)]
    for q in TENN: g.lay(q.buffer(1),("#2f6b4c","#38795a"),edge=.05,rim="#e8e4da"); i=q.buffer(-1.6); i=sbox(i.bounds[0],i.bounds[1]+3,i.bounds[2],i.bounds[3]-3); g.lay(i,("#2b64a6","#3573b8"),edge=0,shadow=0); lines(i.bounds,[BOXL,[(.12,0),(.12,1)],[(.88,0),(.88,1)],[(.12,.23),(.88,.23)],[(.12,.77),(.88,.77)],[(.5,.23),(.5,.77)]])
    for q in PICK: g.lay(q.buffer(.4),("#b5333b","#c23d45"),edge=.05,rim="#e8e4da"); i=q.buffer(-1.1); g.lay(i,("#2b64a6","#3573b8"),edge=0,shadow=0); lines(i.bounds,[BOXL,[(0,.34),(1,.34)],[(0,.66),(1,.66)],[(.5,0),(.5,.34)],[(.5,.66),(.5,1)]])
    for q in VOLL: g.lay(q.buffer(.6).buffer(1).buffer(-1),("#e3cf9f","#eddbb0","#f5e8c8"),(6,2),edge=.12,rim="#b98f5e"); i=q.buffer(-2.6).bounds; g.line([(i[0],i[1]),(i[2],i[1]),(i[2],i[3]),(i[0],i[3]),(i[0],i[1])],"#2b64a6",.24)
    q=FLAG; a_,b_,c_,d_=q.bounds; g.lay(q.buffer(1.4),("#d9d5cc","#e4e0d7"),edge=.05,rim="#ffffff"); m_=(a_+c_)/2   # two small fields for kids, side by side
    for x0,x1 in ((a_,m_-1.6),(m_+1.6,c_)):
        for i in range(8): w=(x1-x0)/8; g.lay(sbox(x0+i*w,b_,x0+i*w+w,d_),("#3f9a38","#469f3e") if i%2 else ("#56b04b","#5db852"),edge=0,shadow=0); g.line([(x0+i*w,b_),(x0+i*w,d_)],"#ffffff",.2 if i not in (1,7) else .4)
        g.line([(x0,b_),(x1,b_),(x1,d_),(x0,d_),(x0,b_)],"#ffffff",.36)
    lay(MINI,("#5b9a3c","#6bab48","#7cba57"),None,rim="#cbb28a"); HOLES=[]
    for i,(p,q_) in enumerate((((-208,968),(-190,962)),((-184,968),(-184,984)),((-190,990),(-208,984)),((-212,994),(-212,1008)),((-205,1000),(-188,1002)),((-184,1012),(-198,1014)),((-206,1016),(-206,1026)),((-198,1028),(-186,1022)),((-200,976),(-194,982)))): m9=((p[0]+q_[0])/2+(2 if i%2 else -2),(p[1]+q_[1])/2+2); h9=LineString(curve([p,m9,q_],False,6)).buffer(1.7); HOLES.append((h9,q_)); g.lay(h9,("#8ed35a","#9fe06a"),edge=.1,rim="#f2ede0")
    lay(SKATE,("#a9adb2","#b7bbc0","#c5c9cd"),grid(5,34),rim="#e9e6de")
    for q in CAGE: g.lay(q,("#3f9a4a","#48a553"),edge=.05,rim="#e8e4da")
    for q in LAWN+[SCRL]: lay(q,("#62a83f","#74b84c","#86c65c"),mow(3.4,20),rim="#f0ece2")
    lay(BEER,("#cdb48c","#dcc6a2","#e8d6b8"),None,rim="#8a6a48")
    for s in (-13,13): g.line([(SX+s,972),(SX+s,1083)],"#e0383f",.55)
    BEDS_=[LineString([(x,826+s*(14+5*math.sin(x*.08+s))) for x in np.arange(a,b,3)]).buffer(1.9) for s,a,b in ((-1,-548,-534),(-1,-600+4,-568),(1,-618,-594),(1,-572,-550),(1,-526,-510))]+[LineString([(x,826+s*(30+4*math.sin(x*.06+2*s))) for x in np.arange(-616,-508,3)]).buffer(2.2) for s in (-1,1)]; BEDS_=[q.intersection(TILE.buffer(-2)).difference(rdS.buffer(1.4)) for q in BEDS_]; BEDS_=[q for z in BEDS_ for q in polys(z) if q.area>12]
    for q in BEDS_: g.lay(q,("#5d4837","#6d5542"),edge=.2,rim="#eae6db")
    # ═════════ hotel grounds
    frame(FH); jx=None
    for x in (HX-90,HX+70): arrow(x,1093,180); arrow(x,1097.3,180); arrow(x+16,1110.7,0); arrow(x+16,1115,0)
    zebra(HX-58,1095,9,"y"); zebra(HX-58,1113,9,"y"); zebra(HX+22,1095,9,"y"); zebra(HX+22,1113,9,"y"); word("BUS",HX-90,1088,2.2)
    lay(YARD.union(sbox(-690+H_,785,-494+H_,912)),GRN,mow(5),rim=None); lay(wH_,STONE,grid(2.1,26),rim="#b9b1a4")
    def pavH(L,f): grid(2.2,24)(L,f); [dr(L,f,[(-180,y),(20,y)],74,int(.8*G_.k)) for y in (978,1037.5,1041)]; [dr(L,f,[(x,930),(x,1084)],64,int(.8*G_.k)) for x in (HX-58,HX-34,HX+34,HX+58,HX+90)]
    lay(plazaH,PLZ,pavH,rim="#989187"); stripe(LineString(Point(GL).buffer(LPR).exterior.coords),W_,.2,(2.4,2.6),None); lay(DGAR,("#5d4837","#6d5542"),None,rim="#e0463f")
    for q in COURTF+COURTH: court(q,("#cf343c","#da4249"),("#25272e","#30333b"))
    T0,P0,V0=TENN,PICK,VOLL; TENN,PICK,VOLL=TENNF,PICKF,[]
    def lines(q,P_): [g.line([(q[0]+u*(q[2]-q[0]),q[1]+v*(q[3]-q[1])) for u,v in p],"#ffffff",.22) for p in P_]
    BOXL=[(0,0),(1,0),(1,1),(0,1),(0,0)]
    for q in TENN: g.lay(q.buffer(1),("#2f6b4c","#38795a"),edge=.05,rim="#e8e4da"); i=q.buffer(-1.6); i=sbox(i.bounds[0],i.bounds[1]+3,i.bounds[2],i.bounds[3]-3); g.lay(i,("#2b64a6","#3573b8"),edge=0,shadow=0); lines(i.bounds,[BOXL,[(.12,0),(.12,1)],[(.88,0),(.88,1)],[(.12,.23),(.88,.23)],[(.12,.77),(.88,.77)],[(.5,.23),(.5,.77)]])
    for q in PICK: g.lay(q.buffer(.4),("#b5333b","#c23d45"),edge=.05,rim="#e8e4da"); i=q.buffer(-1.1); g.lay(i,("#2b64a6","#3573b8"),edge=0,shadow=0); lines(i.bounds,[BOXL,[(0,.34),(1,.34)],[(0,.66),(1,.66)],[(.5,0),(.5,.34)],[(.5,.66),(.5,1)]])
    for q in VOLL: g.lay(q.buffer(.6).buffer(1).buffer(-1),("#e3cf9f","#eddbb0","#f5e8c8"),(6,2),edge=.12,rim="#b98f5e"); i=q.buffer(-2.6).bounds; g.line([(i[0],i[1]),(i[2],i[1]),(i[2],i[3]),(i[0],i[3]),(i[0],i[1])],"#2b64a6",.24)
    TENN,PICK,VOLL=T0,P0,V0
    g.lay(TRACK.difference(TRACK.buffer(-5)),("#b8433a","#c65046"),edge=.05,rim="#f3efe6")
    for d in (1.7,3.4): g.line(list(TRACK.buffer(-d).exterior.coords),"#ffffff",.16)
    deck=unary_union([POOLF.buffer(7.5),sbox(-545+H_,818,-522+H_,854)]).buffer(4).buffer(-4); lay(deck,("#cfc6b6","#ddd5c7","#e9e3d7"),grid(1.8,24),rim="#b3a893")
    g.lay(Point(GL).buffer(LPR-5.7,40),("#6fa444","#86b956"),edge=.15,rim="#e0463f")
if HQP: exec(open("espn_hq.py").read().split("#@@@")[0])
frame(None)
# ═════════ flower beds along the drive, in long curved pieces
BEDS=[]
for l0,s,o in [(l,s,15.6) for l in DUAL for s in ("left","right")]:
    l=l0.parallel_offset(o,s); l=l if l.geom_type=="LineString" else max(l.geoms,key=lambda z:z.length); t=34
    while t<l.length-30:
        q=LineString([l.interpolate(t+u).coords[0] for u in np.arange(0,27,3)]).buffer(1.7); t+=40
        if not q.buffer(.5).intersects(unary_union([rd,wW_,lotU,toS(campS),toH(campH),toH(wH_)])): BEDS.append(q)
for q in BEDS: g.lay(q.intersection(W0),("#5d4837","#6d5542"),edge=.2,rim="#eae6db")
g.water(water,wall="#8a9a5a",wallh=0,deep=20); g.save("/tmp/"+GN); print("ground",round(time.process_time())); G_._im=None; del G_.wet; G_.fine=None; import gc,ctypes; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0)
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); space(); lunar2(); sports(); M("wire","#f3e6c8",.6,.02,emit=.25); M("bulb","#fff3cf",.4,0,1,0,emit=1.5); canal=Point(-9999,-999).buffer(1); CUTS=[]
exec(open("common_terrain.py").read()); CO=bpy.context.scene.collection
# ═════════ things that grow, and where they may grow
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SHR=[shrub(i) for i in range(4)]; FLW=[[shrub(20+i,(c,c,"leaf0"))] for i,c in enumerate(("ered","fwhite","fyel","pink","orange"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal","white","metal")]
lng=B(); lng.box(.95,2.2,.15,.4,"fwhite","fwhite"); lng.face([(-.47,.4,.45),(.47,.4,.45),(.47,1.2,1.1),(-.47,1.2,1.1)],"ered"); LG=lng.done("lng",True); UM=[umbrella("ered","fwhite"),umbrella("eblk2","ered")]
zat0=zat; SEEN=set(); NOPALM=[]
def ground(F,solid,hard):
    """switch planting to a frame: what is solid, paved, road or water there"""
    global pS,pH,pR,pW,GH,zat,CURF
    iv=(lambda q:aff.affine_transform(q,inv(F))) if F else (lambda q:q); pS,pH,pR,pW=prep(unary_union([q.buffer(0) for q in solid]+[Point(-9000,0).buffer(1)])),prep(unary_union([hard,Point(-9000,0).buffer(1)])),prep(iv(unary_union([rd,lotU]))),prep(iv(water.buffer(1.4))); GH={}; CURF=F; zat=(lambda x,y:0.) if F else zat0
def begin(): global SEEN; SEEN={o.as_pointer() for o in bpy.data.objects}
def finish(F):   # move everything made since begin() from its frame to the map
    m=Matrix.Translation((F[4],-F[5],0))@Matrix.Rotation(TH if F is FH else 0,4,"Z")
    for o in bpy.data.objects:
        if o.as_pointer() not in SEEN and o.type in ("MESH","FONT"): o.matrix_basis=m@Matrix.LocRotScale(o.location,o.rotation_euler,o.scale)
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def can(x,y,r,wall,road=None,hardok=False): p=Point(x,y); return not(pR.intersects(p.buffer(road or r)) or pS.intersects(p.buffer(wall)) or (not hardok and pH.intersects(p.buffer(r))) or pW.intersects(p.buffer(r)))
def add(k,x,y,s,d,z=None): rem(x,y,d); put(R.choice(k),x,y,s,R.uniform(0,6.28),zat(x,y) if z is None else z,ix=1)
def row(l,off,step,k,s,d,wall=3,r=1,jit=.1,skip=None,hardok=False):
    for i in range(int(l.length/step)):
        t=(i+.5)*step; p,q=l.interpolate(t),l.interpolate(min(l.length,t+.3)); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; x,y=p.x-dy/n_*off,p.y+dx/n_*off
        if can(x,y,r,wall,hardok=hardok) and far(x,y,d) and not (skip and skip.contains(Point(x,y))): add(k,x,y,s*R.uniform(1-jit,1+jit),d)
def planters(PL,b,solid):   # round, with a glowing red rim and a palm
    for x,y,r_ in PL: b.cyl(r_,0,.9,"conc","soil",cx=x,cy=-y,n=26); ring(b,x,-y,.92,r_,.22,"ledr",n=26,m=5); solid.append(Point(x,y).buffer(r_+.6)); put(PM[int(abs(x*3+y))%5],x,y,.98*R.uniform(.92,1.08),R.uniform(0,6),.8,ix=1); [put(R.choice(SHR+FLW[0]),x+r_*.66*math.cos(a),y+r_*.66*math.sin(a),.66,a,.8,ix=1) for a in np.arange(0,6.28,1.25/(r_*.66))]
def bedfill(q,i,z=0,p=.72,gap=1.3,n=260):
    a_,b_,c_,d_=q.bounds; pk=prep(q.buffer(-.55)); G9=[]
    for _ in range(n):
        x,y=R.uniform(a_,c_),R.uniform(b_,d_)
        if pk.contains(Point(x,y)) and all((x-u)**2+(y-v)**2>gap for u,v in G9): G9.append((x,y)); rem(x,y,1.2); put(R.choice(FLW[i%3] if R.random()<p else SHR),x,y,R.uniform(.7,.9),x,z,ix=1)
LP=[]
def lamp(b,x,y,h=4.8):
    if can(x,y,.05,.9,hardok=True) and all((x-u)**2+(y-v)**2>110 for u,v in LP): LP.append((x,y)); b.cyl(.13,0,h,"eblk",cx=x,cy=-y,n=5); b.box(1.5,.5,h,h+.2,"eblk","ledw2",cx=x,cy=-y)
def parkplant(LL,STR,TRI):   # a tree on every island, hedges down the strips and around the edge
    for i,(x,y) in enumerate(TRI): put(TR[i%5] if i%3 else PM[i%5],x,y,.78 if i%3 else .95,R.uniform(0,6),ix=1); [put(R.choice(SHR if u%2 else FLW[(i//2)%2]),x,y+v,.78,u,ix=1) for u,v in enumerate((-4.6,-3.2,3.2,4.6))]; rem(x,y,3)
    for x0,x1,y in STR:
        for x in np.arange(x0+1,x1-1,1.5):
            if all(abs(x-u)>1.8 or abs(y-v)>1 for u,v in TRI): put(R.choice(SHR),x,y,R.uniform(.72,.88),x,ix=1)
        for x in np.arange(x0+15,x1-8,27): put(R.choice(TR),x,y,.62,x,ix=1)
    for l in LL: row(LineString(l.buffer(3.4).exterior.coords),0,1.6,SHR,1.0,1.2,1.1,.6); row(LineString(l.buffer(4.6).exterior.coords),0,10,TR+PM,.8,5,2.2,1)
if MAIN:
    # ═════════ stadium campus
    begin(); solid=[STADU.buffer(3),GARE.buffer(2)]+[Point(x,y).buffer(15) for x,y in ((SX-94,SY+66),(SX+94,SY+66),(SX+92,SY-44))]; stadium(); GTOP,GT_,GMID=garage(); link(*GLK); trophy(*TG); solid.append(Point(TG).buffer(10)); print("stadium",round(time.process_time()))
    hd_=unary_union([hardS,wS_]); ground(FS,solid,hd_); b=B(); PL=[]; ring_=LineString(STAD.buffer(13).exterior.coords)
    for i in range(int(ring_.length/22)):
        p=ring_.interpolate(i*22+6)
        if not (abs(p.x-SX)<70 and p.y>SY) and not (abs(p.x-SX)<9) and all(Point(u).distance(p)>w for u,w in (((-450,890),22),((-250,890),22),((-258,792),17),(TG,24))) and not BEER.buffer(4).contains(p) and not SCRL.buffer(4).contains(p): PL.append((p.x,p.y,3.4))
    PL+=[(SX+s*19,y,3.1) for s in (-1,1) for y in (986,1002,1018,1044,1060,1076)]+[(-172,1034,2.8),(-224,1030,2.8),(-428,978,2.6),(-276,978,2.6),(-228,948,2.6),(-143,944,2.4),(-143,888,2.2),(-228,846,2.4),(-143,846,2.4),(-160,1072,2.8),(-160,1040,2.8)]+[(TG[0]+14.4*math.cos(a),TG[1]+14.4*math.sin(a),1.7) for a in np.arange(.39,6.28,.785)]
    planters(PL,b,solid)
    solid+=[q.buffer(1.8) for q in COURT+TENN+PICK+VOLL+[FLAG]+CAGE]+[MINI,SKATE.buffer(1)]
    def net(x0,y0,x1,y1,h,m="fwhite"): [b.cyl(.09,0,h+.1,"eblk",cx=x,cy=-y,n=5) for x,y in ((x0,y0),(x1,y1))]; b.box(abs(x1-x0)+.1,abs(y1-y0)+.1,h*.25 if h<1.5 else h*.55,h,m,m,cx=(x0+x1)/2,cy=-(y0+y1)/2)
    for q in TENN+PICK: a_,b_,c_,d_=q.bounds; net(a_+.5,(b_+d_)/2,c_-.5,(b_+d_)/2,1)
    for q in VOLL:
        a_,b_,c_,d_=q.bounds; mx,my=(a_+c_)/2,(b_+d_)/2
        net(mx,b_+1.4,mx,d_-1.4,2.5) if c_-a_>d_-b_ else net(a_+1.4,my,c_-1.4,my,2.5)
    b.T=move(54,-146,0)
    # skate park: two bowls, a half pipe, ramps, boxes and rails
    for x,y,r8 in ((-214,812,6),(-205,822,4.6)): b.cyl(r8+1,0,1.5,"conc","fwhite",cx=x,cy=-y,n=30); b.cyl(r8,1.5,1.55,"concd","concd",cx=x,cy=-y,n=30); b.cyl(r8*.72,1.55,1.6,"silvl","silvl",cx=x,cy=-y,n=26); ring(b,x,-y,1.55,r8,.16,"ered",n=30,m=5)
    for s_,x in ((-1,-221),(1,-203)):
        X=lambda t:x-s_*4.4*(1-math.sin(t)); Z=lambda t:3*(1-math.cos(t))
        for i in range(6): a,c=i/6*1.4,(i+1)/6*1.4; b.face([(X(a),-850,Z(a)),(X(a),-838,Z(a)),(X(c),-838,Z(c)),(X(c),-850,Z(c))],"conc"); b.face([(X(a),-850,Z(a)),(X(c),-850,Z(c)),(X(c),-850,0),(X(a),-850,0)],"eblk2")
        b.box(1.8,12,0,2.6,"eblk2","ered",cx=x+s_*.8,cy=-844)
    for x,y,w,d,h in ((-215,828,5,2,.7),(-208,833,1,5,.5),(-219,831,3,1.4,.5)): b.box(w,d,0,h,"conc","fwhite",cx=x,cy=-y)
    stick(b,(-222,-822,.8),(-216,-822,.8),.09,"ered",5); [stick(b,(x,-822,0),(x,-822,.8),.07,"eblk",4) for x in (-222,-216)]
    b.T=None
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
    a_,b_,c_,d_=PITCHF.bounds; my=(b_+d_)/2
    for x,s in ((a_+1.2,-1),(c_-1.2,1)): [stick(b,(x,-my+t,0),(x,-my+t,2.2),.12,"fwhite",5) for t in (-2.6,2.6)]; stick(b,(x,-my-2.6,2.2),(x,-my+2.6,2.2),.12,"fwhite",5)
    for u,v in ((a_-2,c_+2),): [b.box(v-u,.35,0,1,"fwhite","fwhite",cx=(u+v)/2,cy=-y) for y in (b_-2,d_+2)]; [b.box(.35,(d_-b_)/2-3,0,1,"fwhite","fwhite",cx=x,cy=-(my+s*((d_-b_)/4+2))) for x in (u,v) for s in (-1,1)]
    solid.append(PITCHF.buffer(2.6))
    # goal posts on the field
    for s in (-1,1): Y=-SY+s*55.5; stick(b,(SX,Y+s*1.6,0),(SX,Y,3.2),.22,"fyel",6); stick(b,(SX-2.9,Y,3.2),(SX+2.9,Y,3.2),.2,"fyel",5); [stick(b,(SX+t,Y,3.2),(SX+t,Y,11),.16,"fyel",5) for t in (-2.9,2.9)]
    b8=b; b=B()
    def pole2(x,y,h=6.6): b.cyl(.16,0,h,"eblk",cx=x,cy=-y,n=6)
    def sag(p,q,h=6.4,d=1.5): P_=[(p[0]+(q[0]-p[0])*t,-(p[1]+(q[1]-p[1])*t),h-d*4*t*(1-t)) for t in [i/10 for i in range(11)]]; tube(b,P_,.09,"wire",3,False); L__=math.dist(p,q); [ball(b,p[0]+(q[0]-p[0])*t,-(p[1]+(q[1]-p[1])*t),h-d*4*t*(1-t)-.1,.3,.3,.3,"bulb",6,4) for t in [i/int(L__/1.5) for i in range(1,int(L__/1.5))]]
    for q in LAWN:
        a_,b_,c_,d_=q.bounds; ys=[b_+1+(d_-b_-2)*i/3 for i in range(4)]; [pole2(x,y) for x in (a_+1,c_-1) for y in ys]; [sag((a_+1,y),(c_-1,y)) for y in (ys[0],ys[3])]; [sag((a_+1,ys[i]) if i%2==0 else (c_-1,ys[i]),(c_-1,ys[i+1]) if i%2==0 else (a_+1,ys[i+1])) for i in range(3)]; [b.box(1,1.7,.35,.6,c_9,'fwhite',cx=(a_+c_)/2+u,cy=-(d_-8)) for u,c_9 in ((-4.5,'ered'),(4.5,'navy'))]; [ball(b,(a_+c_)/2+u,-(b_+9+abs(u)),.5,.6,.6,.6,m9,8,6) for u,m9 in ((-6,'orange'),(2,'fwhite'),(7,'fyel'))]; [sag((x,ys[i]),(x,ys[i+1]),6.4,1) for x in (a_+1,c_-1) for i in range(3)]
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
    a_,b_,c_,d_=LOTW[3].bounds; gy=(b_+d_)/2; F_=LineString([(a_-1.6,b_-1.6),(c_+1.6,b_-1.6),(c_+1.6,d_+1.6),(a_-1.6,d_+1.6),(a_-1.6,b_-1.6)]).difference(unary_union([Point(a_-1.6,LOTW[3].bounds[1]+42.7).buffer(7),Point(c_+1.6,gy).buffer(4)]))
    for z in getattr(F_,"geoms",[F_]):
        for u,v in zip(list(z.coords),list(z.coords)[1:]): [tube(b,[(u[0],-u[1],h_),(v[0],-v[1],h_)],.09,"eblk",4) for h_ in (.4,1.5)]
        for t in np.arange(0,z.length,2.2): p=z.interpolate(t); b.cyl(.07,0,1.6,"eblk",cx=p.x,cy=-p.y,n=4)
        for t in np.arange(0,z.length+1,17.6): p=z.interpolate(t); b.box(.9,.9,0,2.3,"conc","fwhite",cx=p.x,cy=-p.y)
    X8,Y8=a_-3,b_+42.7; [b.box(1.8,1.8,0,5.4,"conc","eblk",cx=X8,cy=-Y8+t) for t in (-6.6,6.6)]; b.box(1.6,15,5.4,6.4,"eblk","ledr",cx=X8,cy=-Y8); b.box(9,1,0,3.6,"eblk","ledr",cx=X8-5,cy=-Y8-14); flatsign("prem",X8-5,Y8+14.6,8.6,.5,3.4,.5); solid.append(sbox(X8-10,Y8+11,X8,Y8+17)); b.done("grounds")
    # ═════════ the walking bridges over the boulevard: stairs and an elevator at both ends
    b=B(); ZB=6.4
    for x,w in BRG:
        yc=(BY0+BY1)/2; L9=BY1-BY0; h9=w/2; b.box(w,L9,ZB-.8,ZB,"eblk","conc",cx=x,cy=-yc); [b.box(.24,L9,ZB-.7,ZB-.3,"ledr","ledr",cx=x+s*(h9+.06),cy=-yc) for s in (-1,1)]
        for s in (-1,1):
            b.box(.9,L9-7,ZB,ZB+.75,"eblk","hedge",cx=x+s*(h9-.7),cy=-yc); A9=[(x+s*(h9+.25),-(BY0+L9*k/18),ZB-.5+6.4*math.sin(math.pi*k/18)) for k in range(19)]; tube(b,A9,.34,"ered",7); [stick(b,(A9[k][0],A9[k][1],ZB-.4),A9[k],.09,"fwhite",4) for k in range(2,17)]
            for i,y in enumerate(np.arange(BY0+4.4,BY1-4,1.4)): put(R.choice(SHR if i%3==0 else FLW[0]),x+s*(h9-.7),y,.78,i,ZB+.55,ix=1)
        for y in (BY0+1.2,yc,BY1-1.2): [b.cyl(.5,0,ZB-.7,"conc",cx=x+s*(h9-1.4),cy=-y,n=9) for s in (-1,1)]
        for y,s in ((BY0,-1),(BY1,1)):
            n=16; L_=11; sw=w-2.4 if w>8 else 3.4
            for i in range(n): b.box(sw,L_/n+.02,0,ZB*(1-(i+.5)/n),"conc","fwhite" if i%2 else "conc",cx=x,cy=-(y+s*(i+.5)*L_/n))
            [stick(b,(x+t*sw/2,-y,ZB+1),(x+t*sw/2,-(y+s*L_),1),.1,"ered",5) for t in ((-1,0,1) if w>8 else (-1,1))]
            ex=x-h9-2.1; b.box(3.4,3.4,0,ZB+4,"glassc","eblk",cx=ex,cy=-(y-s*1.7)); b.box(4,4,ZB+4,ZB+4.5,"ered","ered",cx=ex,cy=-(y-s*1.7)); [b.box(3.5,3.5,z,z+.25,"eblk","eblk",cx=ex,cy=-(y-s*1.7)) for z in (3.1,6.2)]
            solid+=[sbox(x-sw/2-.6,min(y,y+s*L_),x+sw/2+.6,max(y,y+s*L_)),sbox(ex-2.4,y-s*1.7-2.4,ex+2.4,y-s*1.7+2.4)]
        solid.append(sbox(x-h9-1.6,BY0,x+h9+1.6,BY1))
    b.done("bridges")
    # the garage roof: cars and a garden
    for i,(x,y,a) in enumerate(GTOP): put(R.choice(CR),x,y,1,a+(0 if i%2 else math.pi),GT_) if R.random()<.62 else None
    for t in np.arange(2,GMID.length-1,1.5): p=GMID.interpolate(t); put(R.choice(SHR+FLW[0]),p.x,p.y,.85,t,GT_+.8,ix=1)
    for i,t in enumerate(np.arange(6,GMID.length-3,11)): p=GMID.interpolate(t); put(PM[i%5],p.x,p.y,.66,t,GT_+.8,ix=1)
    bus(-296,1087.6,180,"red"); bus(-296,1120.4,0,"navy"); [shelter(x,1080.6,10,0) for x in (-308,-282)]; [shelter(x,1127.6,10,180) for x in (-306,-284)]; solid+=[sbox(-315,1078,-275,1083),sbox(-313,1124.6,-277,1130)]
    ground(FS,solid,hd_); F_,LL,STR,TRI=PARKG[0]; parkplant(LL,STR,TRI)
    NOP=unary_union(COURT+TENN+PICK+VOLL+[FLAG]+CAGE).buffer(3.4)
    for x in np.arange(-474,-140,10.5):   # palms along the road, but never in front of a court
        if can(x,1087.8,.8,2,hardok=True) and not NOP.intersects(LineString([(x,1088),(x,1078)])): put(PM[int(x)%5],x,1087.8,1.0,x,ix=1)
    [put(R.choice(SHR),x,1088.2,.95,x,ix=1) for x in np.arange(-474,-140,1.7) if can(x,1088.2,.4,1,hardok=True)]
    pb=prep(BEER.buffer(-3.4)); T_=[]
    for _ in range(400):
        x,y=R.uniform(-290,-230),R.uniform(916,980)
        if pb.contains(Point(x,y)) and math.hypot(x+262,y-939)>3 and can(x,y,.5,2.4,hardok=True) and all((x-u)**2+(y-v)**2>38 for u,v in T_): T_.append((x,y)); put(UM[len(T_)%2],x,y,1.12,0)
    for i,q in enumerate(BEDS_): bedfill(q,i,n=int(q.area*9))
    for l,w in [(q,2.4) for q in EW]+[(q,4) for q in NP]: [(row(l,s*(w+1.2),1.5,FLW[0]+FLW[1]+SHR,.8,1.2,1,.5),row(l,s*(w+2.6),9.5,PM,.95,4,2,.8)) for s in (-1,1)]
    row(pinkS,-7.4,10,PM,.98,5,2.4,1.1); row(pinkS,7.4,10,PM,.98,5,2.4,1.1); [row(pinkS,s*7.2,1.6,SHR+FLW[1]+FLW[0],.82,1.2,1.2,.7) for s in (-1,1)]; row(GDRS,7,9,PM,.9,5,3,1.1); row(GDRS,-7,9,PM,.9,5,3,1.1)
    [([put(PM[int(y)%5],SX+s*7.4,y,1.02,y,ix=1) for y in np.arange(1143,GPR.bounds[3]-4,10.4) if abs(y-GY)>7.5 and abs(y-GY2)>7.5],row(LineString([(SX+s*5.7,1140),(SX+s*5.7,GPR.bounds[3]-2)]),0,1.5,FLW[0]+FLW[1]+SHR,.8,1.2,1,.5)) for s in (-1,1)]; [row(BPT[0],s*4.4,10,PM,.95,5,2,.9) for s in (-1,1)]
    for _ in range(420):   # the gardens where a lot used to be, the lawns around the stadium, and beside the garage
        x,y=R.uniform(-622,-150),R.uniform(676,930); w=Point(x,y)
        if can(x,y,3,4.4) and far(x,y,8.4) and not w.intersects(GARE.buffer(5)): add(TR if R.random()<.55 else PM,x,y,R.uniform(.8,1.05),7.4)
    row(LineString(GARE.buffer(3.4).exterior.coords),0,1.7,SHR,1.0,1.2,1,.6); row(LineString(GARE.buffer(6.4).exterior.coords),0,9.5,PM,.92,5,3,1)
    b=B(); LP=[]; [lamp(b,q.interpolate(t).x,q.interpolate(t).y) for l in EW+NP for q in (par(l,2.2),) for t in np.arange(5,q.length,17)]; rl_=LineString(STAD.buffer(20).exterior.coords); [lamp(b,rl_.interpolate(t).x,rl_.interpolate(t).y) for t in np.arange(12,rl_.length,24)]; [lamp(b,x,y) for x in range(-470,-140,24) for y in (978,1039.5)]; [lamp(b,x,y) for x in (-226,-143) for y in range(862,940,24)]; b.done("lamps")
    solS=list(solid); finish(FS); print("stadium campus",round(time.process_time()),len(bpy.data.objects))
    # ═════════ the hotel and its grounds
    begin(); solid=[HOTU.buffer(2),sbox(HX-38,942,HX+38,980)]; hotel(); globe(*GL); hdH=unary_union([plazaH,wH_,deck,TRACK.difference(TRACK.buffer(-5))]+COURTF+COURTH); ground(FH,solid,hdH); b=B()
    KID=[aff.translate(q9.buffer(0),H_,5) for q9 in [cv((-684,966),(-664,960),(-648,970),(-656,984),(-676,986)),cv((-688,1004),(-662,996),(-634,1008),(-636,1020),(-664,1026),(-686,1022)),cv((-552,1008),(-536,998),(-514,1004),(-512,1018),(-534,1026),(-550,1022)),cv((-540,966),(-524,960),(-510,968),(-514,980),(-532,984))]]
    for q in KID: q=q.buffer(0); block(b,q,0,.9,"conc","soil"); tube(b,[(x,-y,.95) for x,y in q.exterior.coords],.22,"ledr",5,False); solid.append(q.buffer(1))
    q=Point(GL).buffer(19.5,30); block(b,q.difference(Point(GL).buffer(12.4)),0,.7,"conc","soil"); tube(b,[(x,-y,.75) for x,y in q.exterior.coords],.24,"ledr",5,False); solid.append(Point(GL).buffer(24))
    planters([(-172,1034,2.6),(-172,962,3),(-172,996,3),(14,1034,2.6)],b,solid)
    # the football pool behind the hotel, with laces painted on the bottom
    block(b,POOLF.buffer(1.5),-.2,.45,"conc","fwhite"); plate(b,POOLF,.5,"pools"); plate(b,POOLF.buffer(-2.4),.53,"poolm"); plate(b,POOLF.buffer(-6),.56,"poolb"); x_,y_=POOLF.centroid.coords[0]; plate(b,sbox(x_-13,y_-.5,x_+13,y_+.5),.62,"fwhite"); [plate(b,sbox(x_+u-.35,y_-2.6,x_+u+.35,y_+2.6),.63,"fwhite") for u in range(-12,13,4)]; [plate(b,POOLF.intersection(sbox(x_+s*24-1.2,800,x_+s*24+1.2,870)),.62,"fwhite") for s in (-1,1)]; solid.append(POOLF.buffer(2))
    for y in (826,846): b.cyl(3,0,1,"conc","fwhite",cx=-530+H_,cy=-y,n=24); b.cyl(2.4,1,1.05,"pools","pools",cx=-530+H_,cy=-y,n=24); solid.append(Point(-530+H_,y).buffer(3.4))
    cx9=-566+H_; b.box(16,6,0,3.6,"eblk","ered",cx=cx9,cy=-864); b.box(18,8,3.6,4.1,"ered","fred",cx=cx9,cy=-864); b.box(14,.3,1.1,3,"warmin",cx=cx9,cy=-867.2); solid.append(sbox(cx9-10,859,cx9+10,869)); solid+=[q.buffer(1.8) for q in COURTF+COURTH+TENNF+PICKF]+[DGAR]
    T0,P0,V0=TENN,PICK,VOLL; TENN,PICK,VOLL=TENNF,PICKF,[]
    for q in TENN+PICK: a_,b_,c_,d_=q.bounds; net(a_+.5,(b_+d_)/2,c_-.5,(b_+d_)/2,1)
    for q in VOLL:
        a_,b_,c_,d_=q.bounds; mx,my=(a_+c_)/2,(b_+d_)/2
        net(mx,b_+1.4,mx,d_-1.4,2.5) if c_-a_>d_-b_ else net(a_+1.4,my,c_-1.4,my,2.5)
    TENN,PICK,VOLL=T0,P0,V0
    for q in COURTF: a_,b_,c_,d_=q.bounds; [hoop((a_+c_)/2,y,0,s) for y,s in ((b_+2.2,1),(d_-2.2,-1))]
    for q in COURTH: a_,b_,c_,d_=q.bounds; [hoop(x,(b_+d_)/2,s,0) for x,s in ((a_+2.2,1),(c_-2.2,-1))]
    for sx_,sy_,w,h in ((HX,1075,25,11.5),): b.prism([(sx_-w/2-1.6,-sy_-1.6),(sx_+w/2+1.6,-sy_-1.6),(sx_+w/2+1.6,-sy_+1.6),(sx_-w/2-1.6,-sy_+1.6)],0,.8,"conc","conc"); b.box(w,1.6,.8,h+.8,"eblk","eblk",cx=sx_,cy=-sy_); b.box(w+.3,1.9,.8,1.1,"ledr","ledr",cx=sx_,cy=-sy_); flatsign("road",sx_,sy_+.85,w-.6,1.2,h+.6,.5); solid.append(sbox(sx_-w/2-2,sy_-3,sx_+w/2+2,sy_+3))
    b.done("hotel grounds"); bus(HX-78,1087.6,180,"red"); [shelter(x,1080.8,10,0) for x in (HX-90,HX-66)]; solid.append(sbox(HX-97,1078,HX-59,1083.4))
    ground(FH,solid,hdH); F_,LL,STR,TRI=PARKG[1]; parkplant(LL,STR,TRI)
    e9=LineString(DGAR.buffer(-1.6).exterior.coords)   # the sign garden: flowers and low shrubs only, so nothing stands in front of the sign
    for i in range(int(e9.length/1.5)):
        p=e9.interpolate(i*1.5)
        if not sbox(HX-14,1072,HX+14,1079).contains(p): put(R.choice(FLW[0] if i%6<3 else FLW[1]),p.x,p.y,.85,i,ix=1)
    for x,y in ((HX-15,1055),(HX+15,1055)): put(PM[int(abs(x))%5],x,y,.9,x,ix=1)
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
    e=POOLF.buffer(3.6).exterior
    for i in range(int(e.length/1.7)):
        p=e.interpolate(i*1.7); c=POOLF.centroid
        if i%9<7 and can(p.x,p.y,.2,.4,hardok=True): q=e.interpolate(i*1.7+.3); a=math.atan2(-(q.y-p.y),q.x-p.x); nx_,ny_=-math.sin(a),math.cos(a); put(LG,p.x,p.y,.95,a if nx_*(p.x-c.x)-ny_*(p.y-c.y)>0 else a+math.pi)
        if i%9==8: o=POOLF.buffer(5).exterior; o=o.interpolate(o.project(p)); put(UM[0],o.x,o.y,1.1,0)
    for x,y in ((-540,822),(-540,850),(-526,836),(-536,836)): put(UM[1],x+H_,y,1.1,0)
    row(LineString(YARD.buffer(-1).exterior.coords),0,9,TR+PM,.88,5,3); row(LineString(TRACK.buffer(-8).exterior.coords),0,11,PM,.9,6,3); row(LineString([(HX-71,914),(HX+71,914)]),-6,8,TR,.8,5,3); [row(LineString([(x,952),(x,1080)]),0,14,PM,1.0,6,2,.6,hardok=True) for x in (HX-60,HX+60)]
    [put(R.choice(SHR),x,1088.2,.95,x,ix=1) for x in np.arange(-178,18,1.7) if can(x,1088.2,.4,1,hardok=True)]; [row(l,s*7.6,10,PM,.95,5,2.4,1.1) for l in (LineString([(-212,1090),(-212,1016)]),) for s in (-1,1)]
    b=B(); LP=[]; [lamp(b,x,y) for x in range(-172,20,24) for y in (978,1039.5)]; [lamp(b,q.interpolate(t).x,q.interpolate(t).y) for l in YP[:3] for q in (par(l,2.2),) for t in np.arange(5,q.length,17)]; b.done("lamps")
    solH=list(solid); finish(FH); print("hotel",round(time.process_time()),len(bpy.data.objects))
else: solS=[]; solH=[]
if HQP: exec(open("espn_hq.py").read().split("#@@@")[1])
# ═════════ the drive and everything between, on the map itself
solid=[toS(q) for q in solS]+[toH(q) for q in solH]+[Point(-9000,0).buffer(1)]; hardW=unary_union([wW_]+([toS(hardS),toS(wS_),toH(plazaH),toH(wH_),toH(TRACK.difference(TRACK.buffer(-5)))] if MAIN else [toS(hdQ)] if HQP else [])); b=B()
SG9=[(-36,598),(-40,562)]   # black signs where you turn, so nobody gets lost
for x,y in SG9: b.box(20,1.8,0,8.4,"eblk","eblk",cx=x,cy=-y); b.box(20.4,2.1,0,.5,"ledr","ledr",cx=x,cy=-y); b.box(20.3,2.1,8.3,8.7,"ledr","ledr",cx=x,cy=-y); flatsign("stad" if y==562 else "road",x,y+1,19.4,.7,8.2,.5); solid.append(sbox(x-12,y-3,x+12,y+4))
FO=list(RND)
for X9,Y9 in FO: b.cyl(4.6,0,1,"conc","pool",cx=X9,cy=-Y9,n=30); ring(b,X9,-Y9,1,4.6,.2,"ledr",n=30,m=5); [tube(b,[(X9+(4-2.6*k/6)*math.cos(a),-Y9+(4-2.6*k/6)*math.sin(a),1+3.4*math.sin(k/6*3.1416)) for k in range(7)],.12,"sprayw",4,False) for a in np.arange(0,6.28,.52)]; tube(b,[(X9,-Y9,1),(X9,-Y9,6)],[.5,.1],"sprayw",6)
for q in PONDS:   # a fountain in every pond
    x,y=q.centroid.x,q.centroid.y; b.cyl(1.2,WL,WL+.5,"conc","conc",cx=x,cy=-y,n=14); tube(b,[(x,-y,WL),(x,-y,WL+8)],[.55,.12],"sprayw",7); [tube(b,[(x+6.4*k/7*math.cos(a),-y+6.4*k/7*math.sin(a),WL+.3+4.6*math.sin(k/7*3.1416)) for k in range(8)],.14,"sprayw",4,False) for a in np.arange(0,6.28,.45)]
X9,Y9=PNODE; b.cyl(5.4,0,1,"conc","fwhite",cx=X9,cy=-Y9,n=36); b.cyl(4.7,1,1.05,"pool","pool",cx=X9,cy=-Y9,n=36); ring(b,X9,-Y9,1.02,5.4,.18,"ledr",n=36,m=5); [tube(b,[(X9+(4.3-2.6*k/6)*math.cos(a),-Y9+(4.3-2.6*k/6)*math.sin(a),1+3.2*math.sin(k/6*3.1416)) for k in range(7)],.12,"sprayw",4,False) for a in np.arange(0,6.28,.45)]; tube(b,[(X9,-Y9,1),(X9,-Y9,6.4)],[.5,.1],"sprayw",6); solid.append(Point(PNODE).buffer(6.4))
FL=[]; ug=unary_union(solid+[lotU]).buffer(1); CAMPW=unary_union([toS(campS),toH(campH)])
SGW=unary_union([toH(sbox(HX-34,1062,HX+30,1128))]+[toS(sbox(x-w/2-5.4,BY0-12,x+w/2+3.6,BY1+18)) for x,w in BRG])   # keep palms and flags away from the sign garden
for l0,s,o in [(l,s,14.6) for l in DUAL for s in ("left","right")]:
    l=l0.parallel_offset(o,s); l=l if l.geom_type=="LineString" else max(l.geoms,key=lambda z:z.length)
    for i,t in enumerate(np.arange(26,l.length-20,40)):
        p=l.interpolate(t)
        if not rd.buffer(.4).contains(p) and not ug.contains(p) and not SGW.contains(p) and not CAMPW.contains(p): b.cyl(.13,0,6.6,"eblk",cx=p.x,cy=-p.y,n=5); FL.append((p.x,p.y,i)); solid.append(Point(p.x,p.y).buffer(.5))
b.done("drive bits"); [flatsign(f"flag{i%2}",x+1.05,y+.05,1.9,1.7,6.5,.2) for x,y,i in FL]
b=B(); q9=par(PROM,6.6),par(PROM,-6.6); PLW=[(q.interpolate(t).x,q.interpolate(t).y,2.3) for q in q9 for t in np.arange(7,q.length-4,14) if q.interpolate(t).distance(Point(PNODE))>17]+[(PNODE[0]+15.5*math.cos(a),PNODE[1]+15.5*math.sin(a),2.2) for a in (.95,1.65,4.1,4.8)]
ground(None,solid,hardW); planters([p for p in PLW if can(p[0],p[1],2.6,2.6,hardok=True)],b,solid); b.done("promenade planters"); ground(None,solid,hardW)
# the median: a tall palm, then flowers and round shrubs, all the way out
def island(l,step,sz=1.02):
    for i,t in enumerate(np.arange(4,l.length-3,step)):
        p=l.interpolate(t); q=l.interpolate(t+.3)
        if not any(z.buffer(-1.6).contains(p) for z in ISL): continue
        (put(PM[i%5],p.x,p.y,sz*R.uniform(.95,1.08),R.uniform(0,6),0,ix=1) if not SGW.contains(p) else None); rem(p.x,p.y,4); c=FLW[(i//3)%3]
        dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; nx_,ny_=-dy/n_,dx/n_
        for u in np.arange(1.5,step,1.45):
            w=l.interpolate(t+u)
            for o in (-1.9,0,1.9): 
                if any(z.buffer(-1.1).contains(Point(w.x+nx_*o,w.y+ny_*o)) for z in ISL): put(R.choice(c if o or R.random()<.3 else SHR),w.x+nx_*o,w.y+ny_*o,R.uniform(.66,.84),u,0,ix=1)
ISL=polys(medB); [island(l,11) for l in DUAL]; ISL=polys(medS); island(LineString([(20,440),(20,610)]),11,.95)
for c_,r_ in [(p,8.6) for p in RND]:
    for k,(rr_,kd) in enumerate(((r_+1.2,FLW[0]),(r_-.6,FLW[1]))): [put(R.choice(kd),c_[0]+rr_*math.cos(a),c_[1]+rr_*math.sin(a),.8,a,0,ix=1) for a in np.arange(0,6.28,1.5/rr_)]
for i,q in enumerate(BEDS): bedfill(q,i)
NOROW=unary_union([CAMPW.buffer(7),SGW,toH(sbox(-200,1070,30,1092))]) if MAIN else None
for l in DUAL:
    for s in (1,-1): row(l,s*18.8,12,PM,1.16,5,2.5,skip=NOROW); row(l,s*26.5,14,TR,1.05,5,3,skip=NOROW)
for s in (-1,1): row(LineString([(20,440),(20,612)]),s*14.2,11,PM,1.0,5,2.5)
for l in (srd,srd2,hdr,spur,east):
    for s in (-1,1): row(l,s*8,13,TR if s>0 else PM,.95,5,2.4,1.2)
[row(l,-4,30,TR,.85,6,2.5) for l in TRL]; [row(GWALK,s*4.6,8,PM,.92,5,2.4,.8) for s in (-1,1)]; [row(GWALK,s*3.1,1.5,FLW[0]+FLW[1]+SHR,.78,1.2,1,.5) for s in (-1,1)]; [row(PROM,s*6.4,1.5,FLW[0]+FLW[1]+SHR,.8,1.2,1.2,.5) for s in (-1,1)]
SRc=np.array(srd.coords); SR9=lambda x:float(np.interp(-x,-SRc[:,0],SRc[:,1])); BLc=np.array([c for c in BLV.coords]); o9=np.argsort(BLc[:,0]); BL9=lambda x:float(np.interp(x,BLc[o9,0],BLc[o9,1]))
drv=prep(ALLW.buffer(34)); cp=prep(unary_union([toS(campS).buffer(4),toH(campH).buffer(4),toH(YARD).buffer(2),lotU.buffer(5),toS(sbox(-626,672,-150,1088)),PROM.buffer(12)]+([toS(campQ).buffer(1)]+[toS(aff.translate(l[0] if isinstance(l,tuple) else l,0,6)).buffer(4) for l in LOTQ] if HQP else []))); nt=0; SEAMX=lambda y:-330 if y<790 else (-322+(y-790)*.6 if y<950 else -226)
def openland(x,y):   # what stays grass
    if x>34 or y<SR9(x)+12+5*math.sin(x*.05): return False
    if x>-285: return y<1098+6*math.sin(x*.05)
    return x>-672 and y<BL9(x)+16
for _ in range(900):   # a few park trees on the lawns by the drive
    x,y=R.uniform(G0[0],G0[2]),R.uniform(G0[1],G0[3])
    if drv.contains(Point(x,y)) and not cp.contains(Point(x,y)) and can(x,y,3,4) and far(x,y,14) and not SGW.contains(Point(x,y)): add(TR if R.random()<.7 else PM,x,y,R.uniform(.9,1.15),12)
GR=[]; Q=random.Random(14)   # groves standing in the open grass; the same ones in both pictures
for _ in range(1500):
    x,y=Q.uniform(-672,34),Q.uniform(500,1140); w=Point(x,y)
    if len(GR)<26 and openland(x,y) and not ALLW.buffer(34).contains(w) and abs(x-SEAMX(y))>24 and True and all(math.hypot(x-u,y-v)>62 for u,v in GR): GR.append((x,y))
for gi,(gx9,gy9) in enumerate(GR):
    Q=random.Random(100+gi)
    for _ in range(Q.randint(4,9)*3):
        x,y=gx9+Q.gauss(0,11),gy9+Q.gauss(0,7)
        if can(x,y,3,4) and far(x,y,6.4) and not cp.contains(Point(x,y)): add(TR,x,y,Q.uniform(.9,1.3),6.4)
    for _ in range(26):
        x,y=gx9+Q.gauss(0,17),gy9+Q.gauss(0,10)
        if can(x,y,1,2) and far(x,y,2) and not cp.contains(Point(x,y)): rem(x,y,1.6); put(Q.choice(SHR),x,y,Q.uniform(.7,1.2),x,0,ix=1)
Q=random.Random(6)
for _ in range(13):   # drifts of wildflowers
    x0,y0=Q.uniform(-660,20),Q.uniform(600,1080); c=FLW[Q.randrange(5)]
    for _ in range(150):
        x,y=x0+Q.gauss(0,15),y0+Q.gauss(0,5.5)
        if G0[0]+2<x<G0[2]-2 and openland(x,y) and can(x,y,.8,1) and far(x,y,1.5) and not cp.contains(Point(x,y)) and abs(x-SEAMX(y))>6: rem(x,y,1.3); put(Q.choice(c if Q.random()<.8 else SHR),x,y,Q.uniform(.45,.65),x,0,ix=1)
for _ in range(90000 if MAIN else 26000):   # and woods past that
    x,y=R.uniform(max(G0[0],VIEW[0]-14),min(G0[2],VIEW[2]+14)),R.uniform(max(G0[1],VIEW[1]-6),min(G0[3],VIEW[3]+34))
    if drv.contains(Point(x,y)) or cp.contains(Point(x,y)) or openland(x,y): continue
    if can(x,y,3.6,4.8) and far(x,y,5.7): add(TR if R.random()<.76 else PM,x,y,R.uniform(.85,1.2),R.uniform(5.1,6.3)); nt+=1
for q in PONDS:   # reeds and rocks at the edge of the ponds
    e=q.buffer(1.8).exterior
    for t in np.arange(0,e.length,1.9):
        p=e.interpolate(t+R.uniform(-.6,.6))
        if math.sin(t*.16+q.area)>-.2 and G0[0]+3<p.x<G0[2]-3 and G0[1]+3<p.y<G0[3]-3 and not pR.intersects(p.buffer(1)): put(R.choice(SHR+(FLW[2] if R.random()<.3 else [])),p.x,p.y,R.uniform(.6,1),t,zat(p.x,p.y),ix=1)
print("woods",nt); b=B(); LP=[]; [lamp(b,q.interpolate(t).x,q.interpolate(t).y) for l,w in [(l,2.2) for l in TRL]+[(PROM,5.4),(PROM,-5.4),(GWALK,2.6)] for q in (par(l,w),) for t in np.arange(5,q.length,17)]; b.done("lamps"); Hr=math.pi/2
for x,y,a,p in STALLW:
    if R.random()<p+.2*math.sin(x*.05+y*.03): put(R.choice(CR),x,y,1,a+(0 if R.random()<.5 else math.pi))
def cars(l,off,step,d,sk=0):
    for t in np.arange(12+sk,l.length-8,step):
        t+=R.uniform(-9,9); p,q=l.interpolate(t),l.interpolate(t+.4)
        if any(j.buffer(3).contains(p) for j in JN): continue
        dx,dy=(q.x-p.x)*d,(q.y-p.y)*d; n_=math.hypot(dx,dy) or 1; put(R.choice(CR),p.x-dy/n_*off,p.y+dx/n_*off,1,math.atan2(-dy,dx)-Hr)
for i,l in enumerate(blv): d=-1 if i%2==0 else 1; cars(l,2.1,72,d,7*i); cars(l,-2.1,98,d,24)
for l in TWO: cars(l,2.2,92,-1); cars(l,2.2,84,1,18)
for l,d in zip(mS,(1,1,-1,-1)): cars(l,2,46,d); cars(l,-2,60,d,14)
if MAIN:
    for r_,a in ((29.6,.5),(25.4,2.4),(29.6,3.4),(29.6,-.5),(25.4,-.1)): x,y=wH(GL[0]+r_*math.cos(a),GL[1]+r_*math.sin(a)); put(R.choice(CR),x,y,1,-a+TH)
for o in list(bpy.data.objects):   # nothing tall in the middle of a roundabout with a fountain
    if o.type=="MESH" and o.data.name.split(".")[0] in ("t","p") and any(math.hypot(o.matrix_basis.translation.x-x,-o.matrix_basis.translation.y-y)<11.5 for x,y in FO): bpy.data.objects.remove(o)
exec(open("common_render.py").read())
