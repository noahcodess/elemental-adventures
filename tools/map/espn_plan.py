"""The plan for the Elemental ESPN Sports Resort, ESPN Stadium and the one-curve drive out to them.
Everything is in sketch board meters. The stadium stands straight north to south; it and its lots are drawn in their own frame (S, only moved). The hotel is turned 30 degrees with its back to the stadium; it is drawn straight in its own frame (H) and then turned."""
import math, os, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
import shapely.affinity as aff
from props import curve
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2; bx=lambda x,y,w,d:sbox(x,y,x+w,y+d)
PART=os.environ.get("PART","main"); MAIN=PART=="main"; HQP=PART=="hq"
VIEW={"main":(-1320,305,-205,1345),"meadow":(-356,474,52,1130),"hq":(-1495,162,-985,520)}[PART]; G0={"main":(-1350,275,-150,1385),"meadow":(-406,430,100,1180),"hq":(-1530,120,-950,580)}[PART]
# ── frames
DS=(-518,-92); FS=[1,0,0,1,*DS]; MR=(-285,1010); TH=math.radians(30); ct,st=math.cos(TH),math.sin(TH); HX,HL,HD,HY,FY=-80,150,22,944,1104
PRX,PRY=MR[0]-125*ct,MR[1]+125*st; FH=[ct,st,-st,ct,PRX-ct*HX-st*FY,PRY+st*HX-ct*FY]; toS=lambda q:aff.affine_transform(q,FS); toH=lambda q:aff.affine_transform(q,FH)
def inv(F): a,b,c,d,e,f=F; k=a*d-b*c; return [d/k,-b/k,-c/k,a/k,(b*f-d*e)/k,(c*e-a*f)/k]
pt=lambda F,x,y:(F[0]*x+F[1]*y+F[4],F[2]*x+F[3]*y+F[5]); wS=lambda x,y:pt(FS,x,y); wH=lambda x,y:pt(FH,x,y); unH=lambda q:aff.affine_transform(q,inv(FH)); unS=lambda q:aff.affine_transform(q,inv(FS))
# ── the stadium, S frame: middle, half width, half length. The open end with the entrance faces south
SX,SY,SA,SB=-352,832,99,117
def sup(a,b,n,t): c,s=np.cos(t),np.sin(t); return np.sign(c)*abs(c)**(2/n)*a,np.sign(s)*abs(s)**(2/n)*b
_t=np.linspace(0,2*np.pi,721)[:-1]; ov=lambda a,b,n=2.35:PC(np.stack(sup(a,b,n,_t),1)+(SX,SY)); STAD=ov(SA,SB); BOWL=ov(37.5,64,4.2); ENT=sbox(SX-55,SY+90,SX+55,SY+134); STADU=unary_union([STAD,ENT])
# the garage: a low, wide building that curves around the northeast side of the stadium
ray=lambda a,r=300:(SX+r*math.cos(a)*SA/SB,SY-r*math.sin(a)); _sec=PC([(SX,SY)]+[ray(math.radians(a)) for a in np.arange(1,50,2)]); GARE=STAD.buffer(80).difference(STAD.buffer(30)).intersection(_sec).buffer(-5).buffer(5); NLEV=4
# ── the hotel, H frame
HR=317.; hm=math.asin(HL/2/HR)
def hf(u,d=0): a=(u-.5)*2*hm; return HX+(HR+d)*math.sin(a),HY-((HR+d)*math.cos(a)-HR*math.cos(hm))   # along the front, d meters back from it
HOT=PC([hf(i/40) for i in range(41)]+[hf(i/40,HD) for i in range(40,-1,-1)]); SLAB=sbox(HX+74,922,HX+97,950); PYL=sbox(HX-87,920,HX-74,949); HOTU=unary_union([HOT,SLAB,PYL])
# ── roads. RN: stadium traffic turns off. RB: the drive starts. MR: you're there
RN=(20,532); RB=(20,640); WX=-643; W2=wS(WX,FY); OFF=9; W2S=(WX,FY)
way=[sc((-2,640),(-64,646),(-126,690),(-150,775),(-158,875),(-192,962),(-262,1006))]
srd=sc((-2,532),(-70,540),(-150,574),(-236,582),(-326,556),(-420,516),(-520,494),(-620,478),(-700,474),(-800,474),(-900,474)); spur=sc((-280,1030),(-264,1064),(-253,1100),(-247,1150),(-246,1202))
HWY=sc((-90,1186),(-170,1188),(-236,1210),(-296,1252),(-366,1298),(-450,1345),(-560,1390)); hwc=[HWY.parallel_offset(11.5,s) for s in ('left','right')]
BLV=sc((MR[0]-22*ct,MR[1]+22*st),wH(HX+60,FY),wH(HX,FY),wH(HX-70,FY),wH(-215,FY),(-562,1156),(-622,1136),(-666,1084),(-706,1036),(-764,1013),(-840,1012),(-960,1012),(W2[0]+22,1012)); DUAL=[way[0],BLV]
arc=lambda cx,cy,r,a0,a1,n=8:[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
srd2=toS(LineString([(-370,566),(WX+20,566)]+arc(WX+20,586,20,270,180)[1:]+[(WX,FY-22)]))
pinkS=LineString([(WX,826)]+arc(-506,806,20,90,0)+arc(-466,701,20,180,270)+[(-306,681)]+[(x,y) for x,y in curve([(-290,681),(-262,676),(-242,656),(-236,630),(-236,600)],False,8)]+[(-236,566)]); pink=toS(pinkS)
GDRS=sc((-236,634),(-222,642),(-205,658),(-190,684),(-183,712),(-181,730),(-184,742),(-196,747)); gdr=toS(GDRS)   # into the garage
PITCH=19.6; GY=1142+3.5+3*PITCH; hdr=toH(LineString([(-212,FY),(-212,1066)])); GY2=1280+3.5+3*PITCH; gw2=toS(LineString([(WX,GY-30),(WX,GY2-16)]+arc(WX+16,GY2-16,16,180,90)+[(-618,GY2)])); ge2=toS(LineString([(-200,GY),(-200,1284)])); gw=toS(LineString([(WX,FY+18)]+[(WX,FY+40),(WX,GY-16)]+arc(WX+16,GY-16,16,180,90)+[(-618,GY)])); ge=toS(LineString([(-231,GY),(-131,GY)])); east=sc((42,640),(70,642),(110,655),(160,672))
mS=[LineString([(20+s*6.8,a),(20+s*6.8,b)]) for s in (-1,1) for a,b in ((400,512),(552,618))]; # the ESPN headquarters and members' lounge, northwest of the stadium (New Year's Eve 2026): a road around it, a loop at the door, parking above it and beside it
rqa=LineString([(-1156,484),(-1336,484)]+arc(-1336,472,12,90,180)[1:]+[(-1348,314)]+arc(-1336,314,12,180,270)[1:]+[(-1112,302)]+arc(-1112,314,12,270,360)[1:]+[(-1100,357)]); rqb=LineString([(-1348,316),(-1348,246)]); rql=sc((-1287,484),(-1284,464),(-1270,449),(-1250,444),(-1230,449),(-1216,464),(-1213,484))
TWO=[rqa,rqb,srd,srd2,pink,gdr,hdr,spur,east,gw,ge,gw2,ge2]; RND=[RN,RB,MR,W2]
blv=[l.parallel_offset(OFF,s) for l in DUAL for s in ("left","right")]
GL=(HX,1010); LPR=27.5; loopH=Point(GL).buffer(LPR+5.6,40).difference(Point(GL).buffer(LPR-5.6,40)); linH=[sc((HX-32,1096),(HX-30,1060),(HX-23,1034)),sc((HX+32,1096),(HX+30,1060),(HX+23,1034))]
# ── parking
PITCH=19.6; lotb=lambda x0,x1,y,n:sbox(x0,y,x1,y+7+n*PITCH)
_bl=sc((MR[0]-22*ct,MR[1]+22*st),wH(HX+60,FY),wH(HX,FY),wH(HX-70,FY),wH(-215,FY),(-562,1156),(-622,1136),(-666,1084),(-706,1036),(-764,1013),(-840,1012))
_prom=sc(wS(-140,1000),(-628,926),(-592,958),wH(-180,960))     # the same promenade as below
LOBA=unH(sbox(-900,700,-300,1300)).intersection(sbox(-520,900,-193,1080)).difference(unH(_bl.buffer(29))).difference(unH(toS(sbox(-300,700,-138,1090)).buffer(7))).difference(unH(_prom.buffer(11.5)).union(unH(Point(_prom.interpolate(.5,normalized=True)).buffer(19))))
LOBA=min(getattr(LOBA,"geoms",[LOBA]),key=lambda z:z.distance(Point(-233,985)))
def fitrows(P,y0,n,x1,mn=34):   # a parking lot that follows the shape of the land: every row as long as it can be
    R_=[]
    for r in range(n):
        y=y0+r*PITCH; q=P.intersection(LineString([(-900,y+k),(900,y+k)]) if 0 else sbox(-900,y,900,y+PITCH+7)); xs=[]
        for k in np.arange(.2,PITCH+7,1.5):
            z=P.intersection(LineString([(-900,y+k),(900,y+k)])); z=[w for w in getattr(z,"geoms",[z]) if w.length>5]
            if not z: xs=[]; break
            w=max(z,key=lambda w:w.bounds[2]); xs.append((w.bounds[0],w.bounds[2]))
        if xs and min(x1,min(b for a,b in xs))-max(a for a,b in xs)>mn: R_.append(sbox(max(a for a,b in xs),y,min(x1,min(b for a,b in xs)),y+PITCH+7))
    return unary_union(R_)
_best=max(((fitrows(LOBA,y0,n,-196),y0,n) for n in range(3,9) for y0 in np.arange(905,960,3) if y0+7+n*PITCH<=1080.5),key=lambda v:v[0].area); LOBR=_best[0]; LOBY=_best[1]; LOBL=LOBR.convex_hull.intersection(LOBA).buffer(-3).buffer(3)
LOTH=[lotb(HX-215,HX+45,1131,5),LOBL,lotb(32,104,859.4,10)]   # only for hotel guests: the big one below the hotel, a small one beside it, and a tall one on the right
LOTN=[lotb(-486,-252,586,4)]; LOTW=[lotb(-622,-502,592+95.6*k,4) for k in (0,1,3,4)]; LOTG=[lotb(-622,-364,1142,6),lotb(-340,-227,1142,6)]; LOTX=[lotb(-754,-664,592+95.6*k,4) for k in (0,1,3,4)]+[lotb(-766,-676,1070,4),lotb(-754,-664,1165.6,4),lotb(-754,-664,1261.2,6)]+[lotb(-622,-502,443,5),lotb(-486,-219,443,5)]+[lotb(-622,-364,1280,5),lotb(-340,-180,1280,5)]   # what was added at the end of 2026: across the road on the north and west, and a second set on the south
LOTQ=[lotb(-824,-602,298,4)]+[lotb(-934,-844,298+95.6*k,4) for k in range(3)]
LOTSS=LOTN+LOTW+LOTG+LOTX+LOTQ; lotU=unary_union([toH(l) for l in LOTH]+[toS(l) for l in LOTSS])   # LOTG: the big lot south of the boulevard, with a garden walk through it
lkS=[LineString(p) for p in [((-390,589),(-390,564)),((-300,589),(-300,564)),((-410,668),(-410,683)),((-320,668),(-320,683)),((-505,730.4),(-486,730.4))]+[((-618,634.7+95.6*k),(WX-2,634.7+95.6*k)) for k in (0,1,3,4)]]; lkS+=[LineString([(-368,GY),(-336,GY)]),LineString([(-368,GY2),(-336,GY2)])]+[LineString([(-668,q.bounds[1]+42.7),(WX-2,q.bounds[1]+42.7)]) for q in LOTX[:4]+[LOTX[5]]]+[LineString([(-668,1261.2+3.5+3*PITCH),(WX-2,1261.2+3.5+3*PITCH)]),LineString([(-680,FY),(WX-20,FY)])]+[LineString([(x,544),(x,564)]) for x in (-390,-300,-580)]; lkS+=[LineString([(-847,y),(-832,y)]) for y in (340.7,436.3,531.9)]+[LineString([(-829,340.7),(-820,340.7)])]+[LineString([(x,382),(x,392)]) for x in (-790,-690)]; lkH=[LineString([(x,FY+6),(x,1134)]) for x in (HX-32,HX+32,-212)]+[LineString([(45,1088),(45,1060)])]
links=[toS(l) for l in lkS]+[toH(l) for l in lkH]
# a few spaces along the new road, in small pockets between the gardens: x, y, which way the car points
POCKS=[(u+1.45+i*2.9,826+s*7.2,0) for s,U in ((-1,(-612,-566,-528)),(1,(-590,-546))) for u in U for i in range(5)]+[(-493.2,u+1.45+i*2.9,1) for u in (745,772) for i in range(5)]+[(u+1.45+i*2.9,681-7.2,0) for u in ( ) for i in range(5)]
pocS=[sbox(x-1.45,y-2.6,x+1.45,y+2.6) if not r else sbox(x-2.6,y-1.45,x+2.6,y+1.45) for x,y,r in POCKS]; pocU=toS(unary_union(pocS).buffer(.3))
OPH=[sbox(HX-42,1084,HX-22,1124),sbox(HX+22,1084,HX+42,1124),sbox(-222,1084,-202,1124)]; OPEN=[toH(q) for q in OPH]   # gaps in the median
raw=[l.buffer(4.4) for l in mS+blv]+[Point(p).buffer(22) for p in RND]+[l.buffer(4.6) for l in TWO]+[l.buffer(4.3) for l in links]+[l.buffer(5,cap_style=2).intersection(q) for l in DUAL for q in OPEN]+[pocU]+[l.buffer(7) for l in hwc]+[rql.buffer(4.2)]
for l in DUAL:   # both sides of the boulevard run into the roundabout together
    for a,b in ((l.coords[0],l.coords[4]),(l.coords[-1],l.coords[-5])):
        if any(math.dist(a,p)<34 for p in RND): raw.append(LineString([a,b]).buffer(13))
raw+=[toH(l.buffer(4.6)) for l in linH]+[toH(loopH)]+[PC([(9,y0),(31,y0),(33,y1),(7,y1)]) for y0,y1 in ((606,628),(498,520),(574,552))]
BAYH=[sbox(HX-104,1084,HX-52,1093).buffer(-3).buffer(3)]; BAYS=[sbox(-318,1084,-266,1093).buffer(-3).buffer(3),sbox(-318,1115,-266,1124).buffer(-3).buffer(3)]; BAY=[toH(q) for q in BAYH]+[toS(q) for q in BAYS]   # the hotel's own bus stop, and the stadium's
isl=[Point(p).buffer(11.5) for p in RND]
medB=unary_union([l.buffer(4.6,cap_style=2) for l in DUAL]).difference(unary_union([Point(p).buffer(31) for p in RND]+OPEN)); medB=unary_union([q.buffer(-2).buffer(2) for q in getattr(medB,"geoms",[medB])])
medS=unary_union([sbox(20-2.4,a,20+2.4,b).buffer(-1.8).buffer(1.8) for a,b in ((400,500),(570,606))])
rd=unary_union(raw+BAY).buffer(6).buffer(-6).difference(unary_union(isl+[medB,medS,lotU,toH(Point(GL).buffer(LPR-5.6,40))]))
# ── one lake inside the curve
PONDS=[aff.translate(cv((-262,772),(-232,762),(-214,790),(-218,832),(-206,872),(-226,912),(-262,922),(-296,900),(-318,862),(-306,828),(-318,796),(-296,772)),14,-122)]; water=unary_union(PONDS)
# ── stadium campus, S frame
rdS,rdH,lotUS,lotUH=unS(rd),unH(rd),unS(lotU),unH(lotU)
campS=unary_union([STAD.buffer(24),sbox(-476,930,-224,1084),sbox(-230,842,-138,1084),sbox(-252,896,-216,960)]).buffer(8).buffer(-8).difference(rdS.buffer(1.6)).difference(lotUS.buffer(3)).difference(GARE.buffer(.5))
COURT=[bx(-477,1000,19,32),bx(-453,1000,19,32)]; TENN=[bx(-444,1045,15,34),bx(-424,1045,15,34)]+[bx(-216+17*i,850,15,34) for i in range(4)]; PICK=[bx(x,y,8.6,15.4) for x in (-402,-390.6) for y in (1045,1063.4)]; VOLL=[bx(-477,1045,24,15),bx(-477,1064,24,15),bx(-250,1046,20,32)]
rr=lambda x0,y0,x1,y1,r=4:sbox(x0,y0,x1,y1).buffer(-r).buffer(r); FLAG=bx(-322,1040,66,34); LAWN=[rr(-424,984,-382,1033),rr(-322,984,-280,1033),rr(-218,896,-184,938),rr(-178,896,-148,938)]; PITCHF=sbox(-271,1002,-229,1031); BEER=cv((-290,918),(-262,898),(-240,906),(-233,938),(-238,974),(-262,980),(-282,960)); SCRL=cv((-474,912),(-452,906),(-436,924),(-424,948),(-430,968),(-458,972),(-474,954))
MINI=cv((-214,962),(-196,954),(-180,964),(-178,990),(-186,1010),(-180,1026),(-196,1034),(-214,1026),(-218,1004),(-212,984)); CAGE=[bx(-216,1042,42,6),bx(-216,1050,42,6),bx(-216,1058,42,6)]; KO=(54,146); SKATE=aff.translate(cv((-228,806),(-206,800),(-196,812),(-197,846),(-204,860),(-222,856),(-226,838)),*KO)
TG=(-458,712); TGR=17   # the trophy garden
# ── the headquarters, S frame: four wings that cross like an X, with a round glass lobby in the middle
QX,QY=-732.,473.; QA={"nw":(210,24.6),"ne":(-30,20.9),"sw":(150,16.2),"se":(30,16.2)}   # which way each wing points, and how high it is
def qarm(k,r0=12,r1=80,w=25): a=math.radians(QA[k][0]); c,s=math.cos(a),math.sin(a); return LineString([(QX+c*r0,QY+s*r0),(QX+c*r1,QY+s*r1)]).buffer(w/2,cap_style=2)
QARM={k:qarm(k) for k in QA}; QDR=Point(QX,QY).buffer(20,48); QB=unary_union(list(QARM.values())+[QDR])
campQ=sbox(-823.6,401,-626.6,572).buffer(-7).buffer(7).difference(rdS.buffer(1.5)).difference(lotUS.buffer(3)); campQ=max(getattr(campQ,"geoms",[campQ]),key=lambda z:z.area)
def QV(x0,x1,m):   # the open ground between two wings, m meters in from each wing's middle line
    h=lambda x:max(.05,abs(x)*.5774-m); return PC([(QX+x0,QY-h(x0)),(QX+x1,QY-h(x1)),(QX+x1,QY+h(x1)),(QX+x0,QY+h(x0))]).buffer(0)
QCOURT=PC([(QX-46,QY+44),(QX-20,QY+22),(QX+20,QY+22),(QX+46,QY+44),(QX+44,QY+64),(QX-44,QY+64)]).buffer(-3).buffer(3); QDECK=QV(40,86,17).union(sbox(QX+84,QY-31,QX+97,QY+31)).buffer(-4).buffer(4); QPOOL=sbox(QX+60,QY-7,QX+92,QY+6).buffer(-2).buffer(2); QAMP=(QX-50,QY)
QISL=PC([(x+518,y+92) for x,y in rql.coords]).buffer(-6)
QW=[sc((-493,555.4),(-560,555.4),(-631,555.4),(-662,546),(-690,541)),sc((-631,556),(-631,500),(-631,440),(-633,401)),sc((-732,401),(-732,430),(-732,456)),sc((-633,416),(-690,412),(-732,414),(-776,412),(-808,420),(-816,473),(-814,522),(-796,547),(-776,543)),sc((-825,484.1),(-814,482)),sc((-816,473),(-800,473)),sc((-838.5,388.6),(-838.5,412),(-834,415.5)),sc((-825,415.5),(-812,418)),LineString([(-732,383),(-732,390)]),LineString([(-838.5,480),(-834,484.1)]),sc((-631,473),(-640,473)),LineString([(-934,388.6),(-838.5,388.6)]),LineString([(-934,484.1),(-835,484.1)]),sc((-732,396),(-732,404))]
QXW=[(-732,394,"y"),(-830,484.1,"x"),(-580,555.4,"x"),(-830,415.5,"x")]
# ── two walking bridges over the boulevard, S frame: x, width. The wide one lands on the main walkway
BRG=[(SX,12),(-487,6)]; BY0,BY1=1087,1121; GPR=sbox(SX-7,1121,SX+7,1280+7+5*PITCH-4); BPT=[LineString([(-487,1080),(-487,969)]),LineString([(-487,1128),(-487,1146)])]
# ── hotel grounds, H frame
campH=sbox(-180,936,20,1084).buffer(-4).buffer(4).difference(rdH.buffer(1.4)).difference(lotUH.buffer(3)); COURTF=[bx(-166,1039,18,34),bx(-143,1039,18,34)]; TENNF=[bx(-38,1044,15,34)]; PICKF=[bx(x,y,8.6,15.4) for x in (-17,-5.6) for y in (1044,1062.6)]
DGAR=cv((HX-17,1050),(HX,1045),(HX+17,1050),(HX+20,1068),(HX+18,1080),(HX,1083),(HX-18,1080),(HX-20,1068)); H_=HX+593; YARD=sbox(-690+H_,790,-494+H_,884).buffer(-10).buffer(10); COURTH=[bx(-672+H_,808,32,19),bx(-672+H_,836,32,19)]
def football(cx,cy,L,W): h=L/2; r=(h*h+W*W/4)/W; return Point(cx,cy+r-W/2).buffer(r,64).intersection(Point(cx,cy-r+W/2).buffer(r,64))
POOLF=football(-566+H_,836,66,32).buffer(-2).buffer(2); TRACK=sbox(-684+H_,796,-500+H_,876).buffer(-22).buffer(22)
# ── the walks between the hotel and the stadium
PROM=sc(wS(-140,1000),(-628,926),(-592,958),wH(-180,960)); PNODE=PROM.interpolate(.5,normalized=True); PNODE=(PNODE.x,PNODE.y); GWALK=sc(wS(-140,918),(-650,838),(-634,866),wH(-186,850))
if __name__=="__main__":
    import cv2; cnt=lambda l:round((l.bounds[3]-l.bounds[1]-7)/PITCH)*2*int((l.bounds[2]-l.bounds[0]-17)/2.9*.93)
    f_=330+44+way[0].length+44+BLV.project(Point(wH(HX+32,FY)))+95; print("guest lots",[cnt(l) for l in LOTH],"stadium lots",sum(cnt(l) for l in LOTSS),"+",len(POCKS),"garage",round(GARE.area*NLEV/32),"rooms",round(2*HL/3.9*14*.89),"drive",round(f_),"m",round(f_/11.18/60,1),"min at 25 mph")
    print("lobby to stadium gate",round(math.dist(wH(HX,914),wS(SX+92,SY+62))),"m; garage",[round(v) for v in GARE.bounds],"stadium center",wS(SX,SY),"hotel",wH(HX,936))
    k=1.5; x0,y0,x1,y1=(-1200,190,60,1400); im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(90,150,110),np.uint8); f=lambda c:((np.array(c)-(x0,y0))*k).astype(np.int32)
    def dr(g,c):
        for p in ([g] if g.geom_type=="Polygon" else g.geoms):
            if p.geom_type!="Polygon" or p.is_empty: continue
            t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(p.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in p.interiors]; im[t>0]=c
    dr(toS(campS),(200,205,210)); dr(toH(campH),(200,205,210)); dr(toS(GPR),(215,220,225)); dr(PROM.buffer(5),(215,220,225)); dr(GWALK.buffer(2),(215,220,225)); dr(rd,(105,105,105)); dr(lotU,(140,140,140)); dr(water,(210,160,70)); dr(medB,(80,200,80)); dr(toS(STADU),(60,60,160)); dr(toS(BOWL),(80,190,80)); dr(toS(GARE),(150,90,150)); dr(toH(HOTU),(40,40,40))
    for F,L,c in ((toS,COURT,(60,60,210)),(toH,COURTF+COURTH,(60,60,210)),(toS,TENN+PICK,(190,110,60)),(toH,TENNF+PICKF,(190,110,60)),(toS,VOLL,(150,210,235)),(toS,LAWN+[FLAG,PITCHF,MINI],(80,200,80)),(toS,CAGE+[SKATE],(90,90,90)),(toS,[BEER],(90,170,220)),(toH,[POOLF],(220,190,60)),(toH,[DGAR],(60,120,60)),(toS,[Point(TG).buffer(TGR)],(60,200,240))): [dr(F(q),c) for q in L]
    dr(toH(Point(GL).buffer(12)),(60,60,230))
    try:
        import hub_plan as hp; [dr(toS(sbox(x-w/2,BY0,x+w/2,BY1)),(255,255,255)) for x,w in BRG]; dr(hp.rd,(105,105,105)); dr(hp.lots,(140,140,140)); dr(hp.med,(80,200,80)); dr(hp.plaza,(200,205,210)); dr(hp.bld,(240,240,240)); dr(hp.pools,(220,190,60)); dr(hp.bridges,(60,60,60))
    except ImportError: pass
    cv2.imwrite("plan.png",im)
