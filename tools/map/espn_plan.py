"""The plan for the Elemental ESPN Sports Resort, ESPN Stadium and the drive out to them. The hotel is on the side closest to the other resorts, the stadium is past it, and stadium parking is on the far side with its own road."""
import math, os, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
import shapely.affinity as aff
from props import curve
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2
PART=os.environ.get("PART","main"); MAIN=PART=="main"   # main: the campus, in its own coordinates (add DX to x for the sketch board). meadow: the long way in, in sketch board coordinates
DX=-720; VIEW={"main":(-660,545,126,1214),"meadow":(-650,474,52,1112)}[PART]; G0={"main":(-710,505,176,1262),"meadow":(-700,430,100,1160)}[PART]
# ── the stadium: middle, half width, half length. The open end with the entrance faces south
SX,SY,SA,SB=-352,832,99,117
def sup(a,b,n,t): c,s=np.cos(t),np.sin(t); return np.sign(c)*abs(c)**(2/n)*a,np.sign(s)*abs(s)**(2/n)*b
_t=np.linspace(0,2*np.pi,721)[:-1]; ov=lambda a,b,n=2.35:PC(np.stack(sup(a,b,n,_t),1)+(SX,SY)); STAD=ov(SA,SB); BOWL=ov(37.5,64,4.2); ENT=sbox(SX-55,SY+90,SX+55,SY+134); STADU=unary_union([STAD,ENT])
# ── the hotel: a long front that curves in, the giant banner slab at the right where guests arrive, a dark pylon at the left by the stadium
HX,HL,HD,HY=-80,150,22,944; HR=317.; hm=math.asin(HL/2/HR)
def hf(u,d=0): a=(u-.5)*2*hm; return HX+(HR+d)*math.sin(a),HY-((HR+d)*math.cos(a)-HR*math.cos(hm))   # along the front, d meters back from it
HOT=PC([hf(i/40) for i in range(41)]+[hf(i/40,HD) for i in range(40,-1,-1)]); SLAB=sbox(HX+74,922,HX+97,950); PYL=sbox(HX-87,920,HX-74,949); HOTU=unary_union([HOT,SLAB,PYL])
# ── roads. Guests: RB on the main road, one long S through open grass, MR halfway, then RC beside the hotel. Stadium traffic leaves the main road sooner, at RN, and stays on its own road the whole way
RN=(20,532); RB=(20,640); MR=(-285,1010); RC=(62,900); W2=(-625,1104); FY=1104; OFF=9; tr=lambda q:aff.translate(q,-DX,0) if MAIN else q
way=[sc((-2,640),(-64,646),(-126,690),(-150,775),(-158,875),(-192,962),(-262,1006)),sc((-306,998),(-344,958),(-374,880),(-384,790),(-404,704),(-456,640),(-528,632),(-578,678),(-592,752),(-594,830),(-608,884),(-636,900))]
srd=sc((-2,532),(-70,540),(-150,574),(-236,580),(-326,548),(-420,540),(-512,566),(-600,574),(-690,562),(-800,560),(-900,566),(-1000,566),(-1100,566)); spur=sc((-281,1030),(-268,1064),(-272,1100),(-286,1140))
way,srd,spur=[tr(q) for q in way],tr(srd),tr(spur)
BLV=sc((62,922),(63,985),(52,1048),(18,1090),(-40,1104),(-110,1104),(-200,1104),(-400,1104),(-603,1104)); DUAL=[way[1],BLV] if MAIN else way
srd2=LineString([(-300,566),(-605,566)]+[(-605-20*math.sin(a),586-20*math.cos(a)) for a in np.arange(.1,1.57,.1)]+[(-625,586),(-625,1082)])
hrd=sc((62,880),(58,830),(42,770),(33,720),(33,687)); hrd2=LineString([(33,687),(-136,687)]); east=sc((42,640),(70,642),(110,655),(160,672))
mS=[] if MAIN else [LineString([(20+s*6.8,a),(20+s*6.8,b)]) for s in (-1,1) for a,b in ((400,512),(552,618))]; TWO=[srd,srd2,hrd,hrd2] if MAIN else [srd,spur,east]; RND=[RC,W2] if MAIN else [RN,RB,MR]
blv=[l.parallel_offset(OFF,s) for l in DUAL for s in ("left","right")]
GL=(HX,1010); LPR=27.5; loop=Point(GL).buffer(LPR+5.6,40).difference(Point(GL).buffer(LPR-5.6,40)); lin=[sc((HX-32,1096),(HX-30,1060),(HX-23,1034)),sc((HX+32,1096),(HX+30,1060),(HX+23,1034))]
# ── parking: rows with a planted strip down the middle of every pair, and wide garden walks between the lots
PITCH=19.6; lotb=lambda x0,x1,y,n:sbox(x0,y,x1,y+7+n*PITCH)
LOTH=[lotb(-177,19,697,4),lotb(-177,19,591,4),lotb(-172,8,1131,3)]   # for hotel guests: right above the hotel, one more above that, and one below it
LOTN=[lotb(-470,-234,592,4)]; LOTW=[lotb(-604,-484,592+95.6*k,4) for k in range(5)]   # for the stadium, on the far side
LOTS=LOTH+LOTN+LOTW if MAIN else []; lotU=unary_union(LOTS)
links=[LineString(p) for p in [((-60,672),(-60,700)),((-130,672),(-130,700)),((-390,595),(-390,564)),((-300,595),(-300,564)),((-120,1112),(-120,1134)),((-30,1106),(-30,1134))]+[((-600,634.7+95.6*k),(-627,634.7+95.6*k)) for k in range(5)]] if MAIN else []
OPEN=[sbox(HX-42,1084,HX-22,1124),sbox(HX+22,1084,HX+42,1124)] if MAIN else []   # gaps in the median
raw=[l.buffer(4.4) for l in mS+blv]+[Point(p).buffer(22) for p in RND]+[l.buffer(4.6) for l in TWO]+[l.buffer(4.3) for l in links]+[l.buffer(5,cap_style=2).intersection(q) for l in DUAL for q in OPEN]
for l in DUAL:   # both sides of the boulevard run into the roundabout together
    for a,b in ((l.coords[0],l.coords[4]),(l.coords[-1],l.coords[-5])):
        if any(math.dist(a,p)<34 for p in RND): raw.append(LineString([a,b]).buffer(13))
if MAIN: raw+=[l.buffer(4.6) for l in lin]+[loop]
else: raw+=[PC([(9,y0),(31,y0),(33,y1),(7,y1)]) for y0,y1 in ((606,628),(498,520),(574,552))]
BAY=[sbox(-236,1084,-184,1093).buffer(-3).buffer(3),sbox(-262,1115,-214,1124).buffer(-3).buffer(3)] if MAIN else []   # bus stops, one each way
isl=[Point(p).buffer(11.5) for p in RND]
medB=unary_union([l.buffer(4.6,cap_style=2) for l in DUAL]).difference(unary_union([Point(p).buffer(31) for p in RND]+OPEN)); medB=unary_union([q.buffer(-2).buffer(2) for q in getattr(medB,"geoms",[medB])])
medS=unary_union([sbox(20-2.4,a,20+2.4,b).buffer(-1.8).buffer(1.8) for a,b in ((400,500),(570,606))]) if not MAIN else PC()
rd=unary_union(raw+BAY).buffer(6).buffer(-6).difference(unary_union(isl+[medB,medS,lotU]+([Point(GL).buffer(LPR-5.6,40)] if MAIN else [])))
# ── two natural ponds in the open grass
PONDS=[] if MAIN else [cv((-262,772),(-232,762),(-214,790),(-218,832),(-206,872),(-226,912),(-262,922),(-296,900),(-318,862),(-306,828),(-318,796),(-296,772)),cv((-520,752),(-488,742),(-462,762),(-456,800),(-478,834),(-512,842),(-542,820),(-548,780))]
water=unary_union(PONDS) if PONDS else Point(-9999,-9999).buffer(1)
# ── the campus: one big plaza from the hotel to the stadium, with sports all along the front
camp=unary_union([STAD.buffer(24),sbox(-480,930,-224,1084),sbox(-230,936,20,1084),sbox(-240,900,-165,1000)]).buffer(8).buffer(-8).difference(rd.buffer(1.4)).difference(lotU.buffer(3)).difference(BLV.buffer(20))
bx=lambda x,y,w,d:sbox(x,y,x+w,y+d)
COURT=[bx(-477,1000,19,32),bx(-453,1000,19,32),bx(-166,1044,18,34),bx(-143,1044,18,34)]; TENN=[bx(-444,1045,15,34),bx(-424,1045,15,34),bx(-38,1044,15,34)]; PICK=[bx(x,y,8.6,15.4) for x in (-402,-390.6) for y in (1045,1063.4)]+[bx(x,y,8.6,15.4) for x in (-17,-5.6) for y in (1044,1062.6)]; VOLL=[bx(-477,1045,24,15),bx(-477,1064,24,15),bx(-250,1046,20,32)]
FLAG=bx(-322,1045,66,34); LAWN=[sbox(-424,984,-382,1033).buffer(-4).buffer(4),sbox(-322,984,-280,1033).buffer(-4).buffer(4)]; PITCHF=sbox(-271,1002,-229,1031); BEER=cv((-290,918),(-262,898),(-240,906),(-233,938),(-238,974),(-262,980),(-282,960)); SCRL=cv((-474,912),(-452,906),(-436,924),(-424,948),(-430,968),(-458,972),(-474,954))
MINI=cv((-214,962),(-196,954),(-180,964),(-178,990),(-186,1010),(-180,1026),(-196,1034),(-214,1026),(-218,1004),(-212,984)); CAGE=[bx(-216,1042,42,6),bx(-216,1050,42,6),bx(-216,1058,42,6)]
DIA=(-195,776,38); SKATE=cv((-228,806),(-206,800),(-196,812),(-197,846),(-204,860),(-222,856),(-226,838)); DGAR=cv((HX-17,1050),(HX,1045),(HX+17,1050),(HX+20,1068),(HX+18,1080),(HX,1083),(HX-18,1080),(HX-20,1068))
H_=HX+593; YARD=sbox(-690+H_,790,-494+H_,884).buffer(-10).buffer(10); COURTH=[bx(-672+H_,808,32,19),bx(-672+H_,836,32,19)]
def football(cx,cy,L,W): h=L/2; r=(h*h+W*W/4)/W; return Point(cx,cy+r-W/2).buffer(r,64).intersection(Point(cx,cy-r+W/2).buffer(r,64))
POOLF=football(-566+H_,836,66,32).buffer(-2).buffer(2); TRACK=sbox(-684+H_,796,-500+H_,876).buffer(-22).buffer(22)
if __name__=="__main__":
    import cv2; cnt=lambda l:round((l.bounds[3]-l.bounds[1]-7)/PITCH)*2*int((l.bounds[2]-l.bounds[0]-17)/2.9*.93)
    f_=330+44+sum(l.length for l in way)+44+BLV.project(Point(HX+31,FY))+95; print(PART,"guest lots",[cnt(l) for l in LOTH],"stadium lots",sum(cnt(l) for l in LOTN+LOTW),"rooms",round(2*HL/3.9*14*.89),"drive",round(f_),"m, minutes at 25 and 30 mph",round(f_/11.18/60,1),round(f_/13.4/60,1))
    k=2; x0,y0,x1,y1=VIEW; im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(90,150,110),np.uint8); f=lambda c:((np.array(c)-(x0,y0))*k).astype(np.int32)
    def dr(g,c):
        for p in ([g] if g.geom_type=="Polygon" else g.geoms):
            if p.geom_type!="Polygon" or p.is_empty: continue
            t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(p.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in p.interiors]; im[t>0]=c
    if MAIN: dr(camp,(200,205,210)); dr(lotU,(140,140,140)); dr(STADU,(60,60,160)); dr(BOWL,(80,190,80)); dr(HOTU,(40,40,40)); [dr(q,(60,60,210)) for q in COURT+COURTH]; [dr(q,(190,110,60)) for q in TENN+PICK]; [dr(q,(150,210,235)) for q in VOLL]; [dr(q,(80,200,80)) for q in LAWN+[FLAG,PITCHF,MINI]]; [dr(q,(90,90,90)) for q in CAGE]; dr(BEER,(90,170,220)); dr(POOLF,(220,190,60))
    dr(rd,(105,105,105)); dr(water,(210,160,70)); dr(medB,(80,200,80)); cv2.imwrite("plan_"+PART+".png",im)
