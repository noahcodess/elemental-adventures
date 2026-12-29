"""The plan for Celestial Park, second version: smaller, with one entrance building, the arrival area and far fewer, bigger fountains. Meters: x right, y down. On the resort map the park sits at +900, -500."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPoint
from shapely.ops import unary_union
from shapely import affinity as aff
import fire_plan as _f
U,sc,cv,PC,ell=(getattr(_f,k) for k in ("U","sc","cv","PC","ell")); OXY=(900,-500)
VIEW=(-172,-60,440,424); G0=(-200,-92,470,456)
big=lambda q:max(getattr(q,"geoms",[q]),key=lambda z:z.area); link=lambda w,*p:sc(*p).buffer(w) if len(p)>2 else LineString(p).buffer(w)
# ═════ the arrival, west and north of the park
RDW=5.4; ROAD=LineString([(-260,120),(8,120)])                      # the road that already comes from Elemental Harbor
LA,LB=sbox(-138,-37,-14,17),sbox(-138,43,-14,97)                     # the two halves of the lot, with the walkway between them
BL=(54,94); BLO=ell(*BL,35,24.5); BLI=ell(*BL,26,15.5)               # bus loop
RS=[(42,-100),(42,-24),(46,-13),(56,-9),(92,-9),(102,-13),(106,-24),(106,-100)]; RSL=LineString(RS).buffer(4.6)   # rideshare: down from the main road, along the curb, back up
DRV=[LineString([(x,97),(x,120)]) for x in (-108,-44)]; LINK=sbox(-138,17,-129,43); DRN=LineString([(-76,-37),(-76,-100)])
road_=U([ROAD.buffer(RDW),BLO.difference(BLI),PC([(8,114.6),(24,108),(30,116),(8,125.4)]),LINE_:=LineString([(8,120),(30,113)]).buffer(5.2)]+[d.buffer(4.25) for d in DRV]+[DRN.buffer(4.25)])
rd=U([road_,RSL]).buffer(6).buffer(-6).difference(U([LA,LB])).difference(BLI); lots=U([LA.buffer(1.5),LB.buffer(1.5),LINK])
C0=(200,40); C0R=37.0; C1=(200,112); C1R=21.0; GY=80.0
SPINE_=LineString([(-126,30),(-10,30)]); PROM=LineString([(-12,30),(166,34)])
walk_out=U([SPINE_.buffer(4.6,cap_style=2),PROM.buffer(7.6),Point(C0).buffer(C0R,64),
 link(4.2,(54,68),(56,54),(60,36)),sbox(26,58,82,68.6).buffer(-3).buffer(3),                                    # from the buses
 sbox(50,-4.4,98,4.4).buffer(-2).buffer(2),link(3.6,(90,1),(106,5),(117,14),(121,27)),sbox(132,12,170,52).buffer(-4).buffer(4),                          # from the rideshare curb, a walkway of its own
 LineString([(-240,111.95),(-128,111.95)]).buffer(1.7),PC([(-134,110.25),(-118,108.9),(-118,114.6),(-134,113.65)]),link(3.0,(-117,111.9),(-60,111.9),(6,110),(18,100)),link(3.0,(18,102),(16,80),(22,60),(34,38)),                # from Elemental Harbor, along the road
 link(1.5,(-200,129.4),(-20,129.4),(16,129.4),(40,126)),link(2.2,(-128,30),(-140.5,30)),link(1.6,(-108+6.6,99),(-108+6.6,112))])
# ═════ the entrance building: two wings that curve around the arrival plaza, and one gate that joins them
pol=lambda c,r,t:(c[0]+r*math.sin(math.radians(t)),c[1]+r*math.cos(math.radians(t)))     # t from straight down the page
ARC=[pol(C0,43.5,-t) for t in np.linspace(17,71,16)]
WWP=ARC+[(147,58),(128,62),(113,68),(110,74),(110,107),(143,107),(146,110.5),(170,110.5),(176.4,105),(181,97),(187.3,91)]
mir=lambda p:[(400-x,y) for x,y in p]
EWP=mir(ARC)+mir([(147,59),(130,63),(118,70),(116,76),(116,107),(146,107),(149,110.5),(170,110.5),(176.4,105),(181,97),(187.3,91)])
WW,EW=PC(WWP),PC(EWP); PZB=sbox(110,74,143,107)
# ═════ the park
OR=(200,204); ORB=21.0; ORT=35.0; ORW=42.5
LOOP=cv((200,120),(170,126),(130,125),(96,124),(72,140),(62,170),(61,210),(71,250),(99,284),(146,303),(200,307),(252,303),(298,285),(323,250),(330,210),(326,172),(314,141),(296,127),(268,123),(230,126),n=9)
LOOPL=LineString(list(LOOP.exterior.coords)); MAIN=LineString([(200,120),(200,164)]); SOUTH=LineString([(200,244),(200,340)])
WS=sc((160,208),(134,214),(110,222),(66,232)); ES=sc((240,210),(270,215),(329,213)); HG=sc((312,138),(326,120),(336,104),(343,92)); RWK=sc((316,140),(336,150),(346,174),(349,204),(342,236),(346,266),(351,296),(347,324),(340,345))
LPW=sc((198,319),(178,319),(161,323.4),(150,335),(130,344),(84,344),(62,334),(62,306),(74,262)); LPE=sc((202,319),(220,320.4),(236,326.4),(248,339),(270,345),(340,345))
NODES=[(C1,C1R,C1R),((200,307),14,12.6),((70,143),10,9.4),((316,140),10.6,10)]
EC=(111,153); ECR=16.6; ECT=PC([(70,144),(94,140),(97,136),(104,133),(104,172),(97,170),(94,166),(70,162)]).buffer(-1).buffer(1)      # Eclipse, and its terrace
EP1=cv((99,150),(95,166),(95,180),(110,190),(132,188),(147,176),(152,160),(147,145),(134,137),(116,136),(104,140),n=9); EP2=Point(88.6,197.4).buffer(15.8,48)
PLP=[(299.6,147.2,8.4),(283.4,163.4,13.6),(264.4,187.6,16.6)]; SPL=(299,190,8.8)
ML=(268,254,43,26.4); MLE=ell(*ML); SL=(110,323,37,15); SLE=ell(*SL); GRL=sbox(90,237,140.4,275.4).buffer(-3).buffer(3).difference(LOOPL.buffer(9.4)).buffer(-1.5).buffer(1.5)
MKT=(148,251,186,275); RR1=(28,178,52,192); RR2=(245,313,271,324.6); GEC=(301,322,21,13.6); CRES=ell(301,322,10.4,7.8).difference(ell(305.6,320.2,8.2,6.4))
DKP=sbox(168,337,232,358); TGY=331.0      # the landing outside the little water taxi gate
inside=U([MAIN.buffer(9),SOUTH.buffer(7),LOOPL.buffer(5),WS.buffer(4),ES.buffer(4),HG.buffer(4.8),RWK.buffer(2.8),LPW.buffer(3.2),LPE.buffer(3.2),Point(OR).buffer(ORW,64),ECT,sbox(112,106,288,122).buffer(-3).buffer(3)]+[ell(*c,a,b) for c,a,b in NODES]+
 [sbox(142,274,194,290).buffer(-3).buffer(3),link(2.6,(148,262),(140,262)),link(2.6,(114,275),(118,290)),link(2.6,(116,237),(118,222)),sbox(26,191,54,198),link(3,(52,196),(60,196)),sbox(236,323.6,274,330.6),link(2.6,(262,329),(264,343)),sbox(210,333,219,340),link(2.4,(300,336),(300,344)),link(2.4,(282,323),(270,327)),
  MLE.buffer(2.8).difference(MLE),link(2.8,(268,226),(268,216)),link(2.8,(268,281),(270,296)),link(2.8,(311,254),(321,254)),link(2.8,(226,256),(207,262)),SLE.buffer(2.6).difference(SLE),link(2.6,(110,338),(110,344)),link(2.6,(146,322),(156,326)),link(2.6,(102,309.5),(94,281)),
  Point(SPL[0],SPL[1]).buffer(SPL[2]+3.4),link(3,(309,190),(327,190)),link(2.6,(299,202),(299,213)),link(2.4,(283,143),(283,126)),U([Point(x,y).buffer(r+4.6) for x,y,r in PLP]).difference(U([Point(x,y).buffer(r+.2) for x,y,r in PLP]))]).buffer(1.2).buffer(-2.4).buffer(1.2)
gatep=sbox(188,70,212,96); POOLS=[EP1,EP2]+[Point(x,y).buffer(r,48) for x,y,r in PLP]
# ═════ water
def ribbon(l,ws,n=70):
    t=np.linspace(0,l.length,n); w=np.interp(t,np.linspace(0,l.length,len(ws)),ws); return U([l.interpolate(a).buffer(b,24) for a,b in zip(t,w)]).buffer(3).buffer(-3).simplify(.15)
RIVL=sc((374,378),(372,354),(383,325),(398,296),(389,265),(368,240),(371,208),(393,184),(391,157),(374,138)); RIV=ribbon(RIVL,(30,21,17,17.5,14.5,12.6,14,16.4,14,11.5))
_sh=[(-270,364),(-60,361.6),(-10,358),(40,356),(100,357.4),(144,358),(200,357.4),(250,358.4),(300,356.4),(345,357),(420,359),(480,352)]; LAG=PC(sc(*_sh).coords[:]+[(480,480),(-270,480)]); SEA=U([LAG,RIV]).buffer(2).buffer(-2)
paths=U([inside,walk_out.difference(rd.buffer(.3)),gatep]).difference(U([p.buffer(1) for p in POOLS]+[RIV.buffer(2),CRES.buffer(.4)])); paths=U([paths.difference(SEA.buffer(.6)),DKP]).difference(U([MLE,SLE,GRL]))
paths=U([PC(z.exterior,[h for h in z.interiors if PC(h).area>42]) for z in getattr(paths,"geoms",[paths]) if z.area>60]).difference(lots)
FTN=[]; MET=[]; pools=POOLS
# ═════ lawns cut into big squares, with sidewalks between them
def tiles(e,s,gap,rot):
    x0,y0,x1,y1=e.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; o=[]
    for i in range(-6,7):
        for j in range(-6,7): q=aff.rotate(sbox(cx+(i-.5)*s+gap/2,cy+(j-.5)*s+gap/2,cx+(i+.5)*s-gap/2,cy+(j+.5)*s-gap/2),rot,origin=(cx,cy)).intersection(e.buffer(-.4)); o+=[z for z in getattr(q,"geoms",[q]) if z.area>26]
    return [z.buffer(-1.3).buffer(1.3) for z in o if not z.buffer(-1.3).is_empty]
MLT=tiles(MLE,18.2,2.5,0)
def fan(e,c,r0,dr,gap,n_):
    o=[]
    for k,n in enumerate(n_):
        a,b=r0+k*dr,r0+(k+1)*dr-gap; m=(a+b)/2
        for i in range(n):
            g=gap/2/m; t0,t1=math.pi+math.pi*i/n+g,math.pi+math.pi*(i+1)/n-g; T=np.linspace(t0,t1,12); q=PC([(c[0]+b*math.cos(t),c[1]+b*math.sin(t)) for t in T]+[(c[0]+a*math.cos(t),c[1]+a*math.sin(t)) for t in T[::-1]]).intersection(e.buffer(-.4)); o+=[z.buffer(-1.2).buffer(1.2) for z in getattr(q,"geoms",[q]) if z.area>30]
    return [z for z in o if not z.is_empty]
SLT=fan(SLE,(110,358),21,16,2.4,(5,8,9)); GRT=tiles(GRL,12.6,2.2,0)
walks=U([MLE.difference(U(MLT)),SLE.difference(U(SLT)),GRL.difference(U(GRT))])
PARK=U([LOOP.buffer(18),sbox(46,296,350,352).buffer(4),U([WW,EW]).buffer(13),Point(C0).buffer(C0R+15),PROM.buffer(24),sbox(20,170,60,206).buffer(6),HG.buffer(12),RWK.buffer(14),SPINE_.buffer(12.6,cap_style=2),BLO.buffer(5),sbox(36,-20,112,30),link(12,(90,1),(106,5),(117,14),(121,27)),sbox(126,4,176,54)]).buffer(14).buffer(-14)
GARD=U([PARK,RIV.buffer(17)]).buffer(20).buffer(-20).difference(U([lots]))
FIELD=PC([(-260,-120),(-4,-120),(20,-60),(8,0),(6,130),(30,150),(18,240),(34,300),(30,372),(-260,372)])     # open grass with trees, like the land around the Harbor
import os
if os.environ.get("LOTS"): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"lot_plan.py")).read())
if os.environ.get("HOTEL"): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"hot_plan.py")).read())
if __name__=="__main__":
    import cv2; k=2.4; f=lambda p:[int((p[0]-VIEW[0])*k),int((p[1]-VIEW[1])*k)]; im=np.full((int((VIEW[3]-VIEW[1])*k),int((VIEW[2]-VIEW[0])*k),3),(80,130,70),np.uint8)
    def fl(q,c):
        for z in getattr(q,"geoms",[q]):
            if z.geom_type=="Polygon": m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([f(p) for p in z.exterior.coords])],255); [cv2.fillPoly(m,[np.int32([f(p) for p in h.coords])],0) for h in z.interiors]; im[m>0]=c
    fl(FIELD,(100,170,110)); fl(GARD,(110,190,130)); fl(rd,(120,115,110)); fl(lots,(150,145,140)); fl(paths,(215,225,230)); fl(walks,(200,215,220)); [fl(t,(90,210,110)) for t in MLT+SLT+GRT]; fl(SEA,(200,120,40)); [fl(p,(210,130,30)) for p in POOLS]; fl(Point(OR).buffer(ORT),(120,190,140)); fl(Point(OR).buffer(ORB),(210,130,30)); fl(CRES,(210,130,30)); fl(Point(SPL[:2]).buffer(SPL[2]),(230,200,150)); fl(WW,(150,180,210)); fl(EW,(150,180,210)); fl(PZB,(150,120,160)); fl(Point(EC).buffer(ECR,3),(120,200,230))
    if os.environ.get("HOTEL"): fl(HPOOL,(210,130,30)); fl(HOT,(150,180,210)); [fl(z.exterior.buffer(.4),(60,60,60)) for z,_,_ in HWG]; fl(BRG,(240,240,250)); print(NAME,"rooms, park view, meters away",views(),"hotel m",round(sum(w.length for w in WNG)))
    for b in (MKT,RR1,RR2): fl(sbox(*b),(70,70,230))
    for x in range(-150,440,50): cv2.putText(im,str(x),(f((x,0))[0],12),0,.4,(0,0,0),1); cv2.line(im,tuple(f((x,-60))),tuple(f((x,424))),(0,0,0),1) if 0 else None
    for y in range(-50,420,50): cv2.putText(im,str(y),(2,f((0,y))[1]),0,.4,(0,0,0),1)
    cv2.imwrite("/tmp/cplan.png",im); print("paths",round(paths.area),"lawn tiles",len(MLT),len(SLT),len(GRT)); print("park",round(LOOP.buffer(18).union(sbox(56,300,350,352)).area/4047,1),"acres")
