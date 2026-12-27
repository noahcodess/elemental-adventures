"""The plan for Element Earth, from Noah's sketch board and draft 2 (Winding Trails). Sketch board meters: x right, y down."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union
import shapely.affinity as aff
from props import curve
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2; U=unary_union
ell=lambda x,y,a,b,rot=0:aff.rotate(aff.scale(Point(x,y).buffer(1,24),a,b),rot)
import os
VIEW=(430,142,878,702) if os.environ.get('PART1') else (362,146,1110,702); G0=(326,110,1146,742); CX,FX,FY=735,735,512
def off(l,d):   # the line moved d meters to its right (screen right when walking along it)
    q=l.parallel_offset(abs(d),"right" if d<0 else "left"); q=q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length); return q
# ── main walkways
RI,RO=66,79; RINGP=Point(FX,FY).buffer(RO,64).difference(Point(FX,FY).buffer(RI,64))
WW=sc((664,474),(659,440),(656,405),(655,362),(654,325),(646,304),(622,297),(600,286),(588,268),(591,251),(606,241),(626,241)); EW=sc((806,474),(812,440),(814,400),(814,360),(815,326),(825,303),(846,284),(864,266),(862,251),(850,241),(836,241))
west,east=WW.buffer(6.2),EW.buffer(6.2); street=sbox(604,234.5,858,248); ave=sbox(726,240,744,306); wgate=sc((606,241),(580,226),(556,208),(541,186)).buffer(5.6); fgate=sc((848,241),(860,228),(872,208),(880,180)).buffer(5.6)
npl=sbox(684,302,786,319).buffer(-4).buffer(4); links=U([sc((692,311),(676,312),(656,318)).buffer(3.6),sc((778,311),(796,312),(814,318)).buffer(3.6)])
# ── the front: a celebration of what people have done
GLOBE=(735,614,6.2); MOON=(686,615,15); PAD=(661,601); STORE=sbox(767,596,812,622); OBS=(776,603,8.2); LOCO=(800.5,631.4); BULB=(759.5,600); SCOPE=(712.6,617); HELIX=(711.5,596.5); FLYER=(759.5,616)
prom=sbox(717,586,753,640); moonw=Point(MOON[:2]).buffer(MOON[2]+5.4,40).difference(Point(MOON[:2]).buffer(MOON[2]+.6,40)); globew=Point(GLOBE[:2]).buffer(19,40)
front=U([prom,globew,moonw,sc((668,606),(664,603)).buffer(4),Point(PAD).buffer(7.6),sbox(752,622,814,640).buffer(-3).buffer(3),sbox(700,626,720,640),sc((700,606),(720,608)).buffer(3.4),sc((752,606),(768,609)).buffer(3)]).buffer(3).buffer(-3).difference(Point(FX,FY).buffer(RO))
GATE=(735,641.5); WING=[sbox(683,637.5,705,648),sbox(765,637.5,787,648)]; tix=sbox(706,654,764,660.6); outer=U([sbox(690,640,780,667.6),sbox(780,652,852,661)]).buffer(-3).buffer(3)
MR=LineString([(300,680),(1160,680)]); mrs=[MR.parallel_offset(6.8,s) for s in ("left","right")]; roadband=sbox(300,668.8,1160,691.2)
TRAM=sc((1130,541),(1104,553),(1096,600),(1078,640),(1040,656),(960,660),(860,660),(800,660)); STOP=(858,653.4)
# ── the White House: south front, hidden ride building, north front
WHS=(735,396,62,17); WHM=(735,359.5,74,50); WHN=(735,327,62,15); PAV=[(735+s*56,396,15,15) for s in (-1,1)]; COL=[(735+s*40.4,397,18.4,6.4) for s in (-1,1)]
bldW=U([sbox(735-37,334.5,735+37,384.5),sbox(704,387.5,766,404.5),sbox(704,319.5,766,334.5)]+[sbox(x-w/2,y-d/2,x+w/2,y+d/2) for x,y,w,d in PAV+COL]+[sbox(735+s*42-11,323,735+s*42+11,331) for s in (-1,1)]+[Point(735,404).buffer(13)])
slawn=PC([(676,406),(794,406),(790,440),(735,434),(680,440)]).difference(Point(FX,FY).buffer(RO+1)); sdrive=sc((672,430),(690,416),(712,413.5),(735,420),(758,413.5),(780,416),(798,430)).buffer(1.9); LAWNF=(735,427.5)
# ── the Capitol
CAP=(735,214); bldC=U([sbox(721,199,749,230),sbox(700,205,770,226),sbox(686,201,704,229),sbox(766,201,784,229)])
# ── Paris
PS=sc((655,362),(626,361),(596,353),(566,343),(536,334),(514,329)); EIF=(492,322); epl=ell(492,322,24,18); PHW=8.6; pst=U([PS.buffer(PHW,cap_style=2),epl]).buffer(2).buffer(-2); CIR=(562,304,21.5); FLY=sbox(584,390,646,436)
FLYP=U([sbox(600,440,655,449),sbox(604,434,626,449)]).buffer(-2).buffer(2)
cirw=U([Point(CIR[:2]).buffer(24),sc((565,320),(562,342)).buffer(8)])
inP=PC([(520,336),(538,342.5),(566,352),(596,362),(626,370),(650,371),(650,386),(512,386),(505,352)])
inP=inP.intersection(PS.buffer(PHW+13.5)); WLK=U([west,east]); links=links.difference(WLK); FLYP=FLYP.difference(WLK); pst=pst.difference(WLK); SPL=sbox(696,691.6,776,712)
paths=U([main for main in (RINGP,west,east,street,ave,wgate,fgate,npl,links,front,outer,FLYP)])
# ── what part 1 of the map shows
P1=U([sbox(660,170,810,668),sbox(645,584,824,668),PC([(462,300),(486,288),(600,292),(662,300),(662,446),(574,446),(574,398),(500,372),(466,352)]),PC([(585,232),(900,232),(900,300),(845,330),(820,420),(660,420),(600,330)]),sbox(780,640,880,668)]).buffer(6).buffer(-3)
if __name__=="__main__":
    import cv2
    k=3; im=np.full((int((VIEW[3]-VIEW[1])*k),int((VIEW[2]-VIEW[0])*k),3),(80,130,95),np.uint8); f=lambda c:((np.array(c)-VIEW[:2])*k).astype(np.int32)
    def d(g,c):
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon" and not q.is_empty: t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(q.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in q.interiors]; im[t>0]=c
    d(P1,(90,170,120)); d(paths,(200,215,225)); d(roadband,(110,110,110)); d(pst,(150,170,185)); d(bldW,(250,250,250)); d(bldC,(235,235,235)); d(STORE,(200,140,80)); d(Point(MOON[:2]).buffer(MOON[2]),(130,130,135)); d(Point(OBS[:2]).buffer(OBS[2]),(80,170,90)); [d(q,(140,160,60)) for q in WING+[tix]]; d(Point(CIR[:2]).buffer(CIR[2]),(60,50,190)); d(FLY,(160,150,130)); d(Point(FX,FY).buffer(45),(210,170,60)); cv2.imwrite("plan.png",im)
