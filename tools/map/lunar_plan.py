"""The plan for Lunar Dunes Resort: the domes on the lagoon, three lodging villages, and the main road that runs underneath one of them. Same coordinates as the sketch board, in meters."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
from props import curve
from west_plan import fil, river, lagoon, WL, S_, BV, lotA, lunc, palmsdr
PC=Polygon; sc=lambda *p:LineString(curve(list(p),False)); cv=lambda *p,n=8:PC(curve(list(p),n=n))
VIEW=(-140,-104,378,470); G0=(-196,-150,430,520)
water=PC([(-260,-136),(-215,-118),(-150,-124),(-95,-131),(-40,-133),(20,-129),(87,-136),(200,-134),(460,-134),(460,-46)]+[(x,-46-3*math.sin(x*.03)) for x in range(450,190,-10)]+[(180,-49),(100,-50),(20,-42),(-50,-47),(-120,-44),(-190,-47),(-260,-46)]).buffer(3).buffer(-3)
# ── villages: long wings with round ends. 7 floors, rooms on both sides of the hall
WW,ZB,ZT,FL=18,5.4,26.4,6
CAB=[fil([(162,190),(162,92),(214,92)],20),fil([(318,190),(318,92),(266,92)],20)]
RAN=[fil([(162,228),(162,296),(216,296),(216,250)],19),fil([(318,228),(318,296),(264,296),(264,250)],19)]
CAS=[fil([(-112,362),(-112,434),(-46,434),(-46,366),(86,366),(86,436),(170,436)],21)]
VIL=[("cab",CAB),("ran",RAN),("cas",CAS)]; wings=[(k,l) for k,L in VIL for l in L]; WP={i:l.buffer(WW/2,16) for i,(k,l) in enumerate(wings)}; wingU=unary_union(list(WP.values()))
HUB=(240,8,33); SD=[(188,12,19),(292,12,19)]; hubP=unary_union([Point(HUB[0],HUB[1]).buffer(HUB[2])]+[Point(x,y).buffer(r) for x,y,r in SD]+[sbox(188,4,292,20)])
FH_=(157,366,15)
GAR=sbox(200,338,330,412)
# ── roads: the main road comes along the south edge, meets a roundabout and turns south under the Casitas; Lunar Drive goes on to the domes and the garage
MY=304; RB=(20,310); mW=LineString([(-260,MY-6.8),(-6,MY-6.8)]); mE=LineString([(-260,MY+6.8),(-6,MY+6.8)]); sW=LineString([(20-6.8,336),(20-6.8,560)]); sE=LineString([(20+6.8,336),(20+6.8,560)])
drive=LineString([(20,314),(268,314)]); up=LineString([(132,314),(132,58)]); LL=LineString([(132,8),(132,40)]); lisl=LL.buffer(9.4); lloop=LL.buffer(18.6).difference(lisl); gin=LineString([(268,314),(268,340)])
rbC=Point(RB); rbO=rbC.buffer(21).difference(rbC.buffer(11)); roads2=[(drive,10.5),(up,10.5),(gin,10),(lunc,9)]
app=[PC([(-12,MY-11.2),(-12,MY+11.2),(6,MY+17),(6,MY-9)]),PC([(20-11.2,342),(20+11.2,342),(20+10,322),(20-10,322)])]
raw=unary_union([l.buffer(4.4) for l in (mW,mE,sW,sE)]+[l.buffer(w/2) for l,w in roads2]+[rbO,lloop]+app)
med=[sbox(-260,MY-2.4,-16,MY+2.4).buffer(-1.8).buffer(1.8),sbox(20-2.4,346,20+2.4,560).buffer(-1.8).buffer(1.8)]
rd=raw.buffer(9).buffer(-9).difference(unary_union([lisl,rbC.buffer(11)]+med)); lotp=lotA.buffer(1.5)
# ── water you swim in
CRA=unary_union([Point(240,152).buffer(27),Point(212,160).buffer(17),Point(268,160).buffer(17)]).buffer(10).buffer(-10); CR2=cv((-92,378),(-66,376),(-64,400),(-70,414),(-90,412),(-95,396)); CR3=cv((178,244),(199,242),(201,258),(190,264),(178,260))
if __name__=="__main__":
    L=sum(l.length+WW for _,l in wings); rooms=2*L/4.0*7*.9; print("wing length",round(L),"rooms about",round(rooms)); import cv2
    k=2; x0,y0,x1,y1=VIEW; im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(150,200,225),np.uint8); f=lambda c:((np.array(c)-(x0,y0))*k).astype(np.int32)
    def dr(g,c):
        for p in ([g] if g.geom_type=="Polygon" else g.geoms): t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(p.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in p.interiors]; im[t>0]=c
    dr(water,(210,160,70)); dr(rd,(110,110,110)); dr(lotp,(140,140,140)); dr(GAR,(120,120,160))
    for i,(kk,l) in enumerate(wings): dr(WP[i],{"cab":(170,160,40),"ran":(190,90,120),"cas":(70,110,220)}[kk])
    dr(hubP,(240,240,240)); [dr(q,(230,200,90)) for q in (CRA,CR2,CR3)]; cv2.imwrite("plan.png",im)
