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
FLUME=sc((41,433.6),(56,433.6),(72,433.4),(88,432),(101,426.6),(113,414),(124,399),(135,384),(148,370))   # the boats leave the boarding dock, go under the street and out into the lagoon
RAPIDS=sc((40,190),(46,175),(58,165),(74,157),(79,144),(72,131)); POOL=ell(166,262,33,22)
# ── paths
PRC=LG.buffer(8.8).buffer(10).buffer(-20).buffer(10); PRM=PRC.buffer(4.6).difference(PRC.buffer(-4.6))
ENT=sc((163,528),(163,508),(164,490),(165,474),(167,446),(178,414),(190,392))
FORE=cv((153.8,530),(153.8,513),(147,505.5),(133,500),(131,480),(199,480),(218,481),(219,489),(200,497),(180,505.5),(172.2,513),(172.2,530),n=5)   # the forecourt outside the gates, where everybody spreads out over the lanes
PLZE=ell(165,450.5,25,17.5); ent=U([sbox(182,453.5,223,466),ENT.buffer(9.2),FORE,PLZE,sbox(139,456,191,481)]).buffer(-3).buffer(6).buffer(-3).difference(sbox(100,512,230,530)).union(sc((163,528),(163,508),(163.6,490)).buffer(9.2))
FIRE=sc((297,268),(322,262),(370,250),(430,248),(490,248),(552,248)); fire=FIRE.buffer(6)
PST=sc((160,450),(136,446),(111,432),(98,406),(102,379),(118,362)); COURT=(79,411.5,17.5,13.4); LANE=sc((150,446),(145,430),(143.4,414),(149,400),(158,392),(168,388)); DST=sc((120,322),(108,290),(112,254),(132,226),(166,214),(200,220),(222,240),(232,252))
CST=sc((248,338),(270,350),(300,372),(346,384),(400,384),(452,378),(480,350),(484,304),(472,254)); CS2=sc((330,382),(318,418),(330,458),(380,480),(444,476),(474,444),(468,384))
near=cv((-40,240),(262,216),(330,240),(330,560),(-40,560),n=4).union(sbox(-40,300,330,560)); nearr=PRM.intersection(near); farr=PRM.difference(near)
prom=U([nearr,ent])
pirate=U([PST.buffer(5.6),sc((160,451),(136,447.5),(113,434)).buffer(7),LANE.buffer(3.9),ell(*COURT),sbox(78,400,97,422),to(PST,(121,462),w=5)]).buffer(-1.5).buffer(3).buffer(-1.5)
DSW=7.5   # the western street is 15 meters wide now
MYARD=cv((80,205.5),(116,205.5),(128,216),(118,238),(100,234),(84,226),n=5)   # the mine yard in front of Desert Runoff
PASS=sc((206,226),(222,208),(228,186),(226,160),(221,134),(224,104))   # Canyon Pass: a second way out, along the cliffs to Abyssal Point
BASIN=cv((112,254),(132,226),(166,214),(200,220),(230,250),(228,282),(214,304),(196,322),(150,326),(122,326),(106,290),n=6)   # the plaza around the raft river, open to the lagoon walk
RIM0=cv((136,233),(158,228.5),(198,231),(206,240),(200,246),(188,241),(168,239),(146,241),(134,246),(130,240))
BEDS=[ell(147,298.5,9,4.2,-14),ell(186,300,9.5,4.2,10),ell(212,276,4.4,8.6,18),ell(120,262,3.4,6.6,-6),ell(166,308,6.5,2.8)]   # raised beds with cactus and shade trees
desert=U([DST.buffer(DSW),MYARD,PASS.buffer(5.6),BASIN,to(DST,(166,231),w=8)]).buffer(2).buffer(-2).difference(U([POOL.buffer(4.6).difference(sbox(160,222,172,254)),RIM0.buffer(1.6).difference(sbox(161.6,222,170.4,252))]+BEDS))
# Copper Harbor, on two levels. The upper plaza stands 5 meters up; wide stairs fan down from it, and the Steam Shack is tucked underneath
UZ=5.0; CN=sc((345,251),(350,272),(359,298),(364,322)); FRW=sc((228,374),(250,397),(276,409),(312,411),(360,408))   # the way in from the north, and Foundry Row, the shopping street
UPPER=PC([(393,313),(444,313),(444,360),(424,360),(424,371.4),(416,372.8),(407,372.2),(399.6,369.4),(394,364.4),(391,357),(389.6,346),(389.4,334),(391,322)])
SEDGE=sc((392.6,315.5),(390.6,324),(389.4,334),(389.6,346),(391,357),(393.4,363.2)); NST=13; STEPS=[SEDGE.buffer(.86*(k+1),cap_style=2).difference(UPPER) for k in range(NST)]
LOWP=cv((345,318),(362,312),(376,314),(382,330),(382,352),(388,368),(400,376),(424,376),(440,386),(449,402),(449,424),(438,440),(418,445),(398,440),(384,426),(368,420),(350,418),(349,394),(350,366),(349,340),n=6)
TT=(418,416); TR_=(24.5,21.5)   # the sunken turntable
copper=U([CN.buffer(6.4),FRW.buffer(7.6),ell(304,408,25,9.5),sbox(284,398,326,412),sbox(285,412,327,438),sbox(285,350.4,343,380),sbox(396,372,426,386),sbox(340,354.4,358,363.2),sbox(326.4,378,337.4,404),LOWP,UPPER,PC([(378,356),(394,360),(408,374),(396,382),(380,374)])]+STEPS).buffer(1.5).buffer(-1.5)
HYD=(388,106); HRO=(59,47); HRI=(50,40)   # the station's deck out on the water
hring=ell(*HYD,*HRO).difference(ell(*HYD,*HRI)); BRG=[sbox(298,86.5,334,97.5),sbox(386,150,398,190),sbox(442,104.5,482,115.5)]
PAD=(500,58); GATEB=(344,-9)
HYDRO=(115,38,112,100); LOBBY=(222,77,38)   # Hydro Protocol: the ride is in the big straight building on the edge of the park, the front hall is turned toward the plaza, and the line runs through the odd-shaped part in between
QHALL=PC([(168,18),(190,18),(203,33),(236,45),(243,55),(196,93),(182,95),(168,84)]); QRIV=LineString(curve([(166.6,38),(176,39.6),(190,45),(203,54.5),(211,63.6)],False,10))
SHOPA=(260,64.5,38,14.4)   # Abyssal Station Supply, where the ride lets you out
def arc(a0,a1,o=0,n=40): return LineString([(388+(88.8+o)*math.cos(t),107.5+(70.8+o)*math.sin(t)) for t in np.linspace(math.radians(a0),math.radians(a1),n)])
TB=sc((344,40),(344,20),(344,-26)); TERM=U([sbox(284,-45,404,-24),sbox(318,-27,370,-14)]).buffer(3).buffer(-3); FING=[sbox(x-1.8,-60,x+1.8,-40) for x in (290,312,334,354,376,398)]   # the water taxi terminal and its docks
GRD=ell(262,150,24,25).difference(ell(262,150,18.6,19.4)); GDN=U([GRD,buf([(262,126),(264,108)],6.5),buf([(285,152),(298,160)],6.5),buf([(262,174),(272,190),(284,196)],6.5)])   # the water garden's loop
MEET=sc((426,188),(446,186),(464,198),(474,218),(478,250)); NEB=(445,203)   # Nebula Floats has this corner to itself
PADO=ell(*PAD,33,28)
plazaA=U([PADO,buf([(478,84),(466,92)],15),PC([(196,104),(206,90),(238,68),(282,71),(300,72),(316,84),(316,100),(300,109),(262,111),(226,112),(206,111)]).buffer(2).buffer(-1),ell(447,206,19,14.5),sbox(322,-17,366,1),buf([(300,92),(316,94)],16),TB.buffer(10),ell(344,-24,34,12),MEET.buffer(6.4),ell(392,194,18,10),buf([(392,194),(428,188)],11),GDN]).buffer(0)
_ang=lambda p:math.degrees(math.atan2(p[1]-107.5,p[0]-388))%360
def along(a0,a1):   # a stretch of the lagoon walk, by compass angle around the theater
    c=list(PRC.exterior.segmentize(2).coords)[:-1]; q=sorted([(_ang(p),p) for p in c if a0<=_ang(p)<=a1]); return LineString([p for _,p in q]).simplify(.4)
GALL=along(254,314)   # the shopping center: shops on the outside of the curve, a glass roof from their tops down to the water side
GOUT=LineString([(388+(88.8+12.4)*math.cos(t),107.5+(70.8+12.4)*math.sin(t)) for t in np.radians(np.linspace(254,314,60))])
abyss=U([farr,hring,plazaA]+BRG).buffer(3).buffer(-3).difference(PADO).union(PADO.difference(ell(*PAD,25.5,21.6)).union(ell(*PAD,17.6,15.4))).union(U([buf([(PAD[0]+27*math.cos(a),PAD[1]+23*math.sin(a)),(PAD[0]+14*math.cos(a),PAD[1]+12*math.sin(a))],5) for a in (1.571,2.6,0.54)]))
abyss=abyss.difference(U([PRC.buffer(-4.6).difference(U([hring.buffer(2)]+BRG))])).union(U(BRG)).union(hring).difference(ell(262,150,18.6,19.4)).difference(SEA.buffer(1)).union(U([TERM])).difference(sbox(420,247,540,264))
_in=PRC.buffer(4.6); fire=fire.difference(_in); copper=copper.difference(U([_in,fire])); pirate=pirate.difference(U([prom,_in])); desert=desert.difference(_in); abyss=abyss.difference(U([fire,prom]))
# ── buildings
FORT=(44,404); TOWER=(141,369); ROCK=(162,331); OUTF=(207,444,30,18); SHIPD=[(226,380),(224,358),(220,346)]; CAPT=(236,337,-24)
RAFTB=sbox(12,157,88,215)   # where most of the raft ride is, inside the rock
MINE=(92,196,34,16); GATEE=(165,473); GATEF=(490,248)
AGE=(306,445); SUPPLY=(436,372,24,24)
def wob(p,a,s,sd=0):   # push an outline in and out, so no cliff runs straight
    q=p.exterior.segmentize(4); return PC([(x+a*(math.sin(y*s+sd)+.6*math.sin(y*s*2.3+x*s+sd*2)),y+a*.8*(math.sin(x*s+sd+1)+.6*math.sin(x*s*2.1-y*s+sd))) for x,y in q.coords[:-1]]).buffer(0)
CANYON=[(RIM0,8),
 (wob(cv((40,126),(70,112),(110,109),(150,113),(184,112),(208,122),(214,150),(210,184),(152,214),(108,238),(99,290),(92,316),(60,333),(38,326),(30,290),(33,240),(27,190),(33,150)),2.8,.085),9),
 (wob(cv((46,132),(76,119),(120,117),(160,122),(194,120),(203,146),(196,172),(130,192),(92,226),(80,292),(56,316),(42,300),(42,240),(37,190)),3.6,.09,2),16),
 (wob(cv((54,140),(84,126),(112,126),(124,142),(108,160),(76,172),(60,200),(56,236),(54,278),(46,250),(44,190)),3.6,.1,4),23),
 (wob(cv((150,130),(178,128),(192,142),(186,160),(162,164),(148,150)),3.0,.12,5),21)]
canyon=U([p for p,_ in CANYON])
paths=U([prom,pirate,desert,copper,abyss,fire,PRM])
# ── the night show's fountains: a tall one in the middle, two rings, a line down the river, and a half circle around the round theater
_f=[(262,283,17.0,"c")]+[(262+8.6*math.cos(t),283+7.6*math.sin(t),9.5,"r") for t in np.arange(0,6.28,.7854)]+[(262+17*math.cos(t),283+14.6*math.sin(t),5.6,"s") for t in np.arange(.2,6.28,.4488)]
_l=sc((292,226),(306,206),(322,186),(336,172)); _f+=[(_l.interpolate(t).x,_l.interpolate(t).y,6.4+(k%2)*2.4,"s") for k,t in enumerate(np.arange(1,_l.length,7.4))]
_f+=[(388+69.4*math.cos(t),108+54.6*math.sin(t),5.2+2.2*(k%2),"s") for k,t in enumerate(np.radians(np.arange(3,363,8.5)))]+[(197.5+4.6*math.cos(t),345.5+3.6*math.sin(t),5.0,"s") for t in np.arange(0,6.28,1.2566)]
_b=U(BRG).buffer(3.2); FNTS=[q for q in _f if LG.buffer(-2.2).contains(Point(q[:2])) and not _b.contains(Point(q[:2])) and not hring.buffer(1.5).contains(Point(q[:2]))]
water=U([LG,SEA])
if __name__=="__main__":
    print("fountains",len(FNTS)); print("Tempest walkable m2",round(desert.area),"rock",round(canyon.difference(desert).area))
    import cv2
    X0,Y0,X1,Y1=G0; k=2; im=np.full((int((Y1-Y0)*k),int((X1-X0)*k),3),(80,130,95),np.uint8); f=lambda c:((np.array(c)-(X0,Y0))*k).astype(np.int32)
    def d(g,c):
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon" and not q.is_empty: t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(q.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in q.interiors]; im[t>0]=c
    d(canyon,(90,150,210)); d(water,(140,90,30)); d(FLUME.buffer(3),(180,120,50)); d(RAPIDS.buffer(4),(200,160,60)); d(POOL,(150,100,40))
    for g,c in ((prom,(150,200,220)),(pirate,(100,150,190)),(desert,(90,170,230)),(copper,(120,130,150)),(abyss,(230,225,215)),(fire,(180,210,225))): d(g,c)
    for q in FING: d(q,(200,200,190))
    for x,y,w,h in (HYDRO,SHOPA,OUTF,MINE,SUPPLY,(308,480,94,56),(418,301,20,18),(457,331,28,46),(458,299,11,10),(382,305,22,20)): d(sbox(x-w/2,y-h/2,x+w/2,y+h/2),(60,60,170))
    d(QHALL,(90,60,190)); d(UPPER,(120,170,200)); [d(q,(90,110,130)) for q in STEPS[:1]]; d(ell(*TT,*TR_),(60,60,60)); d(GOUT.buffer(7,cap_style=2),(60,60,170)); d(aff.rotate(sbox(LOBBY[0]-30,LOBBY[1]-12,LOBBY[0]+30,LOBBY[1]+6),-LOBBY[2],origin=LOBBY[:2]),(40,40,220)); d(ell(*NEB,9,9),(160,60,120))
    d(ell(*HYD,43,34),(120,40,60)); d(ell(*ROCK,21,15),(70,70,60)); cv2.rectangle(im,tuple(f(VIEW[:2]).tolist()),tuple(f(VIEW[2:]).tolist()),(255,255,255),2); cv2.imwrite("/tmp/wplan.png",im)
