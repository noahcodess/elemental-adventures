"""The plan for Element Earth, second version: Noah's sketch board, draft 2, and his changes from Dec 27. Sketch board meters: x right, y down."""
import math, os, numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union
import shapely.affinity as aff
from props import curve
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2; U=unary_union
ell=lambda x,y,a,b,rot=0:aff.rotate(aff.scale(Point(x,y).buffer(1,24),a,b),rot)
VIEW=(436,104,916,776); G0=(326,84,1156,806); CX,FX,FY=735,735,512
def off(l,d):   # the line moved d meters to its right (screen right when walking along it)
    q=l.parallel_offset(abs(d),"right" if d<0 else "left"); q=q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length); return q
# ── main walkways: they swing wide around Liberty Square now, so Great North and Fiesta Plaza both have real room
RI,RO=66,79; RINGP=Point(FX,FY).buffer(RO,64).difference(Point(FX,FY).buffer(RI,64)); SY=211
WW=sc((664,474),(659,440),(656,405),(655,362),(653,334),(641,308),(616,289),(590,274),(574,252),(573,229),(583,215),(600,SY),(618,SY)); EW=sc((806,474),(812,440),(814,400),(815,362),(817,334),(829,308),(854,289),(880,274),(896,252),(897,229),(887,215),(870,SY),(852,SY))
west,east=WW.buffer(6.2),EW.buffer(6.2)
street=sbox(612,205,858,222.4); ave=sbox(724.5,215,745.5,306); capw=sbox(730.4,198,739.6,206); wgate=sc((592,212),(580,196),(562,172),(550,146),(544,112),(543,90)).buffer(5.6); fgate=sc((878,212),(890,196),(908,172),(920,146),(926,112),(927,90)).buffer(5.6)
npl=sbox(684,302,786,319).buffer(-4).buffer(4); links=U([sc((692,311),(674,312),(647,318)).buffer(3.6),sc((778,311),(796,312),(823,318)).buffer(3.6)])
# ── the park tram: one track on the ground that circles the park, beside the walkways and behind the lands
TR0=sc((436,206),(480,212),(520,222),(550,228),(574,229),(598,226),(616,219.5),(634,217.7),(660,217.7)); TR1=LineString([(660,217.7),(810,217.7)]); TR2=sc((810,217.7),(836,217.7),(854,219.5),(872,226),(896,229),(920,228),(960,222),(1010,212),(1060,216),(1090,240),(1098,290),(1098,420),(1096,560),(1080,612),(1030,632),(960,630),(900,612),(850,598.5),(826,597.4),(800,597.4))
TR3=LineString([(800,597.4),(622,597.4)]); TR4=sc((622,597.4),(604,598.6),(584,605),(556,620),(520,640),(450,650),(400,640),(376,606),(368,540),(366,440),(366,330),(372,256),(396,214),(436,206))
TRL=LineString(list(TR0.coords)+list(TR1.coords)[1:]+list(TR2.coords)[1:]+list(TR3.coords)[1:]+list(TR4.coords)[1:]); TRW=2.5; tramw=TRL.buffer(TRW)
STA={"main":(641,602.6,32,0),"liberty":(664,223.4,36,0)}   # x, y of the platform, length, turn
XING=[(735,597.4,30,0),(735,217.7,21,0),(573.4,229,12.4,-1),(896.6,229,12.4,1)]   # where the track crosses a walkway: x, y, how wide the walkway is, turn
plat=U([sbox(623,599.9,720,605.2),sbox(643,220.2,686,226.4)])
# ── the front: gate hall, entrance plaza, and the way in to the fountain
HALL=sbox(674,686,796,713); PLZ=sbox(664,633,806,684); WAY=sbox(719,588,751,640); GLOBE=(735,657,6.2); globew=Point(GLOBE[:2]).buffer(19,40)
STORE=sbox(752,606,806,632.6); OBS=(762,613.6,8.2); COFFEE=sbox(690,606,718,632.6); CAFE=sbox(664,607.4,690,632.6); FLW=sbox(640,636,664,682); FLE=sbox(806,636,830,682)
MOON=(652,659,11); PAD=(818,663); BRG=(735,622.5); FLYER=(704,617); BULB=(670,613.5); BAL=(684,646); SCOPE=(799,627); HELIX=((721.4,637),(748.6,637))
front=U([PLZ,globew,WAY.difference(Point(FX,FY).buffer(RO)),sbox(672,680,798,716)]); tix=[sbox(680,722,712,728.4),sbox(758,722,790,728.4)]; outer=sbox(668,712,802,738.6)
MR=sc((300,680),(470,680),(556,698),(636,738),(696,750),(735,750),(774,750),(834,738),(914,700),(1000,680),(1160,680)); mrs=[MR.parallel_offset(6.8,s) for s in ("left","right")]; roadband=MR.buffer(11.2)
WING=[]; LOCO=(735,622.5)
# ── the White House: south front, hidden ride building, north front
WHS=(735,396,62,17); WHM=(735,359.5,74,50); WHN=(735,327,62,15); PAV=[(735+s*56,396,15,15) for s in (-1,1)]; COL=[(735+s*40.4,397,18.4,6.4) for s in (-1,1)]
bldW=U([sbox(735-37,334.5,735+37,384.5),sbox(704,387.5,766,404.5),sbox(704,319.5,766,334.5)]+[sbox(x-w/2,y-d/2,x+w/2,y+d/2) for x,y,w,d in PAV+COL]+[sbox(735+s*42-11,323,735+s*42+11,331) for s in (-1,1)]+[Point(735,404).buffer(13)])
slawn=PC([(676,406),(794,406),(790,440),(735,434),(680,440)]).difference(Point(FX,FY).buffer(RO+1)); sdrive=sc((672,430),(690,416),(712,413.5),(735,420),(758,413.5),(780,416),(798,430)).buffer(1.9); LAWNF=(735,427.5)
# ── the Capitol
CAP=(735,180); bldC=U([sbox(721,165,749,196),sbox(700,171,770,192),sbox(686,167,704,195),sbox(766,167,784,195)]); patio=U([sbox(700.5,196,769.5,205.4),sbox(687,195,703,205.4),sbox(767,195,783,205.4)])
# ── Paris: streets that meet at a red-tent crossing, whole blocks around them, and the tower behind the houses
CR_=(592,356.5); S1=sc((657,364.5),(634,363.5),(612,361),(592,356.5),(572,349.5),(548,347),(512,346.6),(474,346.6))
EIF=(519,313); FLY=sbox(578,380,640,426); CIR=(604,323.5,18.5); LOW_=sbox(505,327,533,337.6)
alley=LineString([(579.4,345),(579.4,304),(572,296),(556,293)]).buffer(3.0); garden=PC([(490,300),(490,268),(500,262),(540,260),(562,266),(570,286),(570,300),(548,306),(536,326),(503,326)])
pst=U([S1.buffer(9.4,cap_style=2),sbox(584,336,626,360),sbox(585,356,633,380),alley,sbox(515.6,324,522.4,340),sc((479.6,350),(479.6,372),(476,400)).buffer(3.6)]).buffer(-2).buffer(2).buffer(1.6).buffer(-1.6)
paths_g=U([ell(519,282,9,7).difference(ell(519,282,5.4,4)),sbox(517,262,521,326),sbox(494,280,566,284),sbox(506,298,532,327)])   # gravel walks in the tower garden
WLK=U([west,east]); links=links.difference(WLK); pst=pst.difference(WLK)
paths=U([RINGP,west,east,street,ave,capw,wgate,fgate,npl,links,front,outer,patio,plat])
SPL=sbox(696,760.6,774,790)
# ── what part 1 of the map shows
P1=U([PC([(520,140),(620,130),(620,225),(540,225)]),PC([(850,130),(930,140),(916,225),(850,225)]),sbox(612,130,858,430),PC([(452,300),(470,252),(560,240),(600,196),(870,196),(906,216),(914,252),(890,300),(842,330),(838,470),(640,470),(560,440),(500,404),(462,380)]),sbox(640,430,830,640),sbox(622,590,850,744)]).buffer(8).buffer(-4)
if __name__=="__main__":
    import cv2
    X0,Y0,X1,Y1=340,84,1130,800; k=2; im=np.full((int((Y1-Y0)*k),int((X1-X0)*k),3),(80,130,95),np.uint8); f=lambda c:((np.array(c)-(X0,Y0))*k).astype(np.int32)
    def d(g,c):
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon" and not q.is_empty: t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(q.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in q.interiors]; im[t>0]=c
    d(P1,(90,170,120)); d(garden,(120,200,140)); d(paths,(200,215,225)); d(roadband,(110,110,110)); d(pst,(150,170,185)); d(paths_g,(150,190,210)); d(tramw,(90,90,100)); d(plat,(60,140,220))
    for q,c in [(bldW,(250,250,250)),(bldC,(235,235,235)),(STORE,(200,140,80)),(COFFEE,(120,160,60)),(CAFE,(60,170,220)),(FLW,(140,160,60)),(FLE,(140,160,60)),(FLY,(160,150,130)),(LOW_,(200,170,150)),(Point(CIR[:2]).buffer(CIR[2]),(60,50,190)),(Point(FX,FY).buffer(45),(210,170,70)),(HALL,(120,160,90))]+[(t,(140,160,60)) for t in tix]: d(q,c)
    d(sbox(EIF[0]-12,EIF[1]-12,EIF[0]+12,EIF[1]+12),(90,110,130)); cv2.rectangle(im,tuple(f(VIEW[:2])),tuple(f(VIEW[2:])),(255,255,255),2)
    for x,y,t,w,h in ((635,250,"Maple Ridge + pond",80,46),(505,176,"Icebound",84,56),(850,250,"Fiesta",70,46),(960,262,"Fiesta",70,60),(1000,390,"Wonder Gardens",150,120),(520,420,"Eldermore",100,60),(410,380,"Hagrid's",70,170),(550,530,"Tundra Forest",170,150),(980,540,"Africa later",170,140)): cv2.rectangle(im,tuple(f((x-w/2,y-h/2))),tuple(f((x+w/2,y+h/2))),(40,40,200),1); cv2.putText(im,t,tuple(f((x-w/2+2,y))),0,.5,(20,20,120),1,cv2.LINE_AA)
    cv2.imwrite("/tmp/plan.png",im)
