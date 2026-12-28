"""The plan for Element Water, from the layout Noah picked: draft 3, River to the Station.
Numbers are the park's own meters from the layout board: x right, y down. On the resort map the park sits at +380, -18."""
import math, os, numpy as np, random
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union, nearest_points
import shapely.affinity as aff
from props import curve
PC=Polygon; U=unary_union; WL=-1.2
sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)).buffer(0)
ell=lambda x,y,a,b,rot=0:aff.rotate(aff.scale(Point(x,y).buffer(1,24),a,b),rot)
VIEW=(-20,-64,540,520); G0=(-50,-94,570,550)
def blob(x,y,a,b,seed,rough=.12,n=44):
    R=random.Random(seed); q=[R.uniform(0,6.28) for _ in range(4)]; return PC([(x+a*(1+rough*(math.sin(2*t+q[0])*.5+math.sin(3*t+q[1])*.35+math.sin(5*t+q[2])*.2))*math.cos(t),y+b*(1+rough*(math.sin(2*t+q[3])*.5+math.sin(3*t+q[0])*.35+math.sin(5*t+q[1])*.2))*math.sin(t)) for t in np.linspace(0,6.283,n,endpoint=False)]).buffer(0)
buf=lambda P,w:(P if hasattr(P,"geom_type") else sc(*P)).buffer(w/2)
def to(G,*pts,w=6):   # a walkway from each front door to the nearest path
    return U([LineString([p,nearest_points(Point(p),G)[1].coords[0]]).buffer(w/2) for p in pts])
# ── water: the lagoon narrows into a river and opens again around the station
LG=U([buf([(150,352),(206,340),(250,302),(272,252),(296,204),(336,164),(380,126)],38),blob(178,346,48,29,7),blob(262,276,34,28,6,.10),blob(388,108,80,62,8,.07)]).buffer(12).buffer(-12).simplify(.2)
SEA=PC([(-60,-100),(576,-100),(576,-24)]+[(x,-26+2.4*math.sin(x*.045)+1.6*math.sin(x*.11+1)) for x in range(560,-61,-8)]+[(-60,-26)]).buffer(0)   # the resort's own big lagoon, behind the park
FLUME=sc((72,413),(88,412.4),(104,406),(121,395),(136,383),(148,370))   # the boats' way from the fort to the lagoon, under the street
RAPIDS=sc((25,206),(31,188),(34,150),(62,132),(98,136),(128,112),(150,82),(146,48),(168,24)); POOL=ell(166,262,33,22)
# ── paths
PRC=LG.buffer(8.8).buffer(10).buffer(-20).buffer(10); PRM=PRC.buffer(4.6).difference(PRC.buffer(-4.6))
ENT=sc((163,528),(163,508),(163.6,490),(165,474),(168,446),(178,414),(190,392)); ent=ENT.buffer(7).difference(sbox(100,492,230,530)).union(ENT.buffer(5.6))
FIRE=sc((297,268),(322,262),(370,250),(430,248),(490,248),(552,248)); fire=FIRE.buffer(6)
PST=sc((168,450),(136,446),(106,430),(92,404),(100,376),(118,362)); DST=sc((120,322),(108,290),(112,254),(132,226),(166,214),(200,220),(222,240),(232,252))
CST=sc((248,338),(270,350),(300,372),(346,384),(400,384),(452,378),(480,350),(484,304),(472,254)); CS2=sc((330,382),(318,418),(330,458),(380,480),(444,476),(474,444),(468,384))
near=cv((-40,240),(262,216),(330,240),(330,560),(-40,560),n=4).union(sbox(-40,300,330,560)); nearr=PRM.intersection(near); farr=PRM.difference(near)
prom=U([nearr,ent,ell(167,450,20,13)])
pirate=U([PST.buffer(4.6),to(PST,(75,403),w=9),to(PST,(122,464),w=5),to(ENT,(200,458),w=9),ell(184,461,24,5)])
desert=U([DST.buffer(5.2),to(DST,(166,231),w=6),to(DST,(230,205),w=5),to(DST,(92,208),w=7),ell(114,270,9,16)])
TT=(296,392)   # the round sunken plaza
STM=(324,340); TERR=sbox(290,357.5,361,370).buffer(2)
copper=U([CST.buffer(5.6),CS2.buffer(4.4),to(CST,(392,356),w=11),to(CST,(356,372),w=9),to(CS2,(394,462),w=11),to(CS2,(494,442),w=5),ell(*TT,27,23),TERR,cv((346,374),(372,359),(400,358),(438,359),(456,370),(452,384),(400,392),(350,392),n=6),cv((352,462),(362,460),(436,460),(446,464),(430,480),(396,486),(366,478),n=6)]).buffer(1.5).buffer(-1.5)
HYD=(388,106); HRO=(59,47); HRI=(50,40)   # the station's deck out on the water
hring=ell(*HYD,*HRO).difference(ell(*HYD,*HRI)); BRG=[sbox(298,86.5,334,97.5),sbox(386,150,398,190),sbox(442,104.5,482,115.5)]
PAD=(510,64); REACT=(436,222); LABS=(259,158)
plazaA=U([ell(PAD[0],PAD[1],23,21),buf([(PAD[0],PAD[1]),(470,92)],9),ell(REACT[0],REACT[1],15,13),buf([(REACT[0],REACT[1]),(452,186)],8),ell(LABS[0]+4,LABS[1],13,24),buf([(LABS[0]+8,LABS[1]),(290,168)],8),ell(276,66,47,33),buf([(344,38),(344,-26)],13),buf([(444,176),(470,206),(478,246)],11),buf([(492,118),(466,114)],10),ell(496,164,20,15),buf([(496,164),(458,152)],10),ell(392,194,17,9)]).buffer(0)
abyss=U([farr,hring,plazaA]+BRG).buffer(3).buffer(-3)
abyss=abyss.difference(U([PRC.buffer(-4.6).difference(U([hring.buffer(2)]+BRG))])).union(U(BRG)).union(hring)
_in=PRC.buffer(4.6); fire=fire.difference(_in); copper=copper.difference(U([_in,fire])); pirate=pirate.difference(U([prom,_in])); desert=desert.difference(_in); abyss=abyss.difference(U([fire,prom]))
# ── buildings
FORT=(44,404); TOWER=(141,369); ROCK=(162,331); OUTF=(200,446,30,18); SHIPD=[(226,380),(224,358),(220,346)]; CAPT=(236,337,-24)
RAFTB=sbox(12,157,88,215)   # where most of the raft ride is, inside the rock
MINE=(92,196,34,16); GATEE=(165,476); GATEF=(490,248)
CLIMB=(398,342,.95); AGE=(394,432); SUPPLY=(356,366,24,12)
PRESS=(276,54,72,48); GAL=(498,160); NEB=(330,206); SHOPA=(500,118,16,26)
TANKS=[(430,26,5.6,18),(448,34,5.6,18),(464,46,5.6,18),(476,62,5.6,18),(318,22,5,15),(318,42,5,15),(300,140,4.4,13),(290,156,4.4,13),(280,172,4.4,13)]
TLINK=[((430,26),(448,34)),((448,34),(464,46)),((464,46),(476,62)),((440,34),(418,66)),((318,22),(318,42)),((300,140),(290,156)),((290,156),(280,172))]
def wob(p,a,s,sd=0):   # push an outline in and out, so no cliff runs straight
    q=p.exterior.segmentize(4); return PC([(x+a*(math.sin(y*s+sd)+.6*math.sin(y*s*2.3+x*s+sd*2)),y+a*.8*(math.sin(x*s+sd+1)+.6*math.sin(x*s*2.1-y*s+sd))) for x,y in q.coords[:-1]]).buffer(0)
CANYON=[(cv((136,233),(158,228.5),(198,231),(206,240),(200,246),(188,241),(168,239),(146,241),(134,246),(130,240)),8),
 (wob(cv((22,2),(52,-9),(110,-13),(170,-9),(214,-6),(232,14),(238,70),(244,136),(234,194),(152,216),(108,240),(101,300),(94,326),(52,343),(20,334),(8,296),(17,240),(5,180),(14,120),(6,60)),4.2,.085),12),
 (wob(cv((26,24),(60,3),(120,1),(196,6),(216,60),(212,110),(202,168),(130,194),(92,230),(80,302),(44,324),(24,310),(20,250),(16,180),(24,120),(16,70)),5.0,.075,2),20),
 (wob(cv((34,40),(62,16),(110,12),(136,30),(126,90),(88,116),(62,164),(46,236),(36,290),(24,250),(26,150),(26,90)),5.5,.08,4),29),
 (cv((118,240),(140,238),(134,262),(127,298),(116,308),(114,270)),9)]
canyon=U([p for p,_ in CANYON])
paths=U([prom,pirate,desert,copper,abyss,fire,PRM])
water=U([LG,SEA])
if __name__=="__main__":
    import cv2
    X0,Y0,X1,Y1=G0; k=2; im=np.full((int((Y1-Y0)*k),int((X1-X0)*k),3),(80,130,95),np.uint8); f=lambda c:((np.array(c)-(X0,Y0))*k).astype(np.int32)
    def d(g,c):
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon" and not q.is_empty: t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(q.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in q.interiors]; im[t>0]=c
    d(canyon,(90,150,210)); d(water,(140,90,30)); d(FLUME.buffer(3),(180,120,50)); d(RAPIDS.buffer(4),(200,160,60)); d(POOL,(150,100,40))
    for g,c in ((prom,(150,200,220)),(pirate,(100,150,190)),(desert,(90,170,230)),(copper,(120,130,150)),(abyss,(230,225,215)),(fire,(180,210,225))): d(g,c)
    for x,y,w,h in ((44,404,64,44),(400,342,110,40),(394,432,78,42),(324,340,60,32),(276,54,72,48),OUTF,MINE,SUPPLY,SHOPA): d(sbox(x-w/2,y-h/2,x+w/2,y+h/2),(60,60,170))
    d(ell(*HYD,43,34),(120,40,60)); d(ell(*ROCK,21,15),(70,70,60)); cv2.rectangle(im,tuple(f(VIEW[:2]).tolist()),tuple(f(VIEW[2:]).tolist()),(255,255,255),2); cv2.imwrite("/tmp/wplan.png",im)
