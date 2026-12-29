"""The plan for Lunar Dunes Resort: low buildings in pairs with a garden walk between them. Two rings around the Crater Pool, a third layer along the bottom, two more pairs around the south pool, two lobbies and a big garage. Same coordinates as the sketch board, in meters."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union, linemerge
from props import curve
from west_plan import fil, WL, S_, BV, palmsdr, lotS, lotc, lunc, GAR, GW
PC=Polygon; sc=lambda *p:LineString(curve(list(p),False)); cv=lambda *p,n=8:PC(curve(list(p),n=n))
VIEW=(-140,-104,378,492); G0=(-196,-150,430,546)
water=PC([(-260,-136),(-215,-118),(-150,-124),(-95,-131),(-40,-133),(20,-129),(87,-136),(200,-134),(460,-134),(460,-46)]+[(x,-46-3*math.sin(x*.03)) for x in range(450,190,-10)]+[(180,-49),(100,-50),(20,-42),(-50,-47),(-120,-44),(-190,-47),(-260,-46)]).buffer(3).buffer(-3)
BW,HT,NF,GAP=17,16.2,5,22   # each building is 17 m deep and 5 floors; the garden walk between a pair is 22 m wide
# ── the rings
CX=230; CL=LineString([(CX,92),(CX,138)]); Ri,Ro=62,62+BW+GAP; ringI=LineString(CL.buffer(Ri,48).exterior.coords); ringO=LineString(CL.buffer(Ro,48).exterior.coords); ringW=LineString(CL.buffer((Ri+Ro)/2,48).exterior.coords)
diag=[LineString([(CX,92),(CX+s*98,-14)]) for s in (-1,1)]
gapI=unary_union([sbox(CX-14,138,CX+14,320),sbox(CX-9,-90,CX+9,92),sbox(CX-140,108,CX+140,120)]); gapO=gapI.union(unary_union([l.buffer(5.5) for l in diag]))
def pieces(l,g):
    q=l.difference(g.buffer(BW/2)); q=linemerge(q) if q.geom_type!="LineString" else q; return [z for z in (q.geoms if hasattr(q,"geoms") else [q]) if z.length>16]
R3=Ro+BW+GAP; ring3=LineString(CL.buffer(R3,64).exterior.coords); ringW3=LineString(CL.buffer((Ro+R3)/2,64).exterior.coords)   # the outer layer along the bottom: one curved building on each side
gap3=unary_union([sbox(-200,-300,600,214),sbox(CX-16,138,CX+16,400),sbox(-200,-300,121,600),sbox(339,-300,600,600)])
# ── south: on each side one long building outside, two short ones inside, a walk between them, and the pool in the middle
XB,XS=(143,317),(181,279); YT,YB=351,448; PX_=(CX,406); ln_=lambda x,a,b:LineString([(x,a),(x,(a+b)/2),(x,b)]); wkS=[LineString([(162,338),(162,460)]),LineString([(298,338),(298,460)])]
SOUTH=[("big",ln_(XB[k],YT,YB),wkS[k]) for k in (0,1)]+[("small",ln_(XS[k],a,b),wkS[k]) for k in (0,1) for a,b in ((YT+1,388),(411,YB))]
BL=[("ring",l,ringW) for l in pieces(ringI,gapI)+pieces(ringO,gapO)]+[("outer",l,ringW3) for l in pieces(ring3,gap3)]+SOUTH; BP=[l.buffer(BW/2,14) for _,l,_ in BL]; bldU=unary_union(BP)
court=PC(ringO.coords).difference(PC(ringI.coords)); between=unary_union([PC(ring3.coords).difference(PC(ringO.coords)).intersection(sbox(121,214,339,400)),sbox(143,344,181,455),sbox(279,344,317,455)])
# ── lobbies: the lagoon lobby has shells that overlap like armor (middle x, front y, half width, depth, height); the south lobby is a small round building
LOB2=[(142,-12,23,18,11),(142,-6,18.5,17,8.8),(142,-1,13.5,15,6.6)]; LOBC=(CX,298,14)
import shapely.affinity as aff
shellP=lambda L:unary_union([aff.translate(aff.scale(Point(0,0).buffer(1,32).intersection(sbox(-1,-1,1,.001)),w,d,origin=(0,0)),x,y) for x,y,w,d,h in L]); LP1,LP2=Point(LOBC[:2]).buffer(LOBC[2]+1.6),shellP(LOB2)
# ── roads
MY=304; RB=(20,310); mW=LineString([(-260,MY-6.8),(-6,MY-6.8)]); mE=LineString([(-260,MY+6.8),(-6,MY+6.8)]); sW=LineString([(20-6.8,336),(20-6.8,560)]); sE=LineString([(20+6.8,336),(20+6.8,560)])
drive=sc((20,310),(70,310),(104,311),(140,318),(168,328),(192,333),(200,333.5)); up=LineString([(104,310),(104,6)]); L1=LineString([(208,333),(252,333)]); l1i=L1.buffer(7.6); l1o=L1.buffer(16).difference(l1i); T2=Point(104,-4); t2i=T2.buffer(5.6); t2o=T2.buffer(14).difference(t2i); gin=LineString([(104,60),(88,60)])
rbC=Point(RB); rbO=rbC.buffer(21).difference(rbC.buffer(11)); roads2=[(drive,10.5),(up,9),(gin,8.5),(lunc,9),(lotc,8.5),(palmsdr,10)]
app=[PC([(-12,MY-11.2),(-12,MY+11.2),(6,MY+17),(6,MY-9)]),PC([(20-11.2,342),(20+11.2,342),(20+10,322),(20-10,322)])]
raw=unary_union([l.buffer(4.4) for l in (mW,mE,sW,sE)]+[l.buffer(w/2) for l,w in roads2]+[rbO,l1o,t2o]+app)
med=[sbox(-260,MY-2.4,-16,MY+2.4).buffer(-1.8).buffer(1.8),sbox(20-2.4,346,20+2.4,560).buffer(-1.8).buffer(1.8)]
LLOT=sbox(47,333,119,472); LLK=[LineString([(70,310),(70,334)]),LineString([(26.8,454),(48,454)])]; raw=unary_union([raw]+[l.buffer(4.25) for l in LLK])   # the lot west of the south buildings: one way in from the resort's drive, one straight across from The Hub
lotp=unary_union([lotS.buffer(1.5),LLOT.buffer(1.5)]); rd=raw.buffer(8).buffer(-8).difference(unary_union([l1i,t2i,rbC.buffer(11),lotp]+med))
# ── pools
CRA=cv((206,64),(228,54),(252,62),(262,82),(256,104),(262,122),(246,134),(228,128),(212,134),(200,118),(206,100),(198,84)); MOON=cv((206,152),(218,158),(232,160),(246,158),(256,151),(258,162),(246,172),(230,175),(214,172),(203,163)); SP=cv((230,376),(248,379),(256,392),(249,406),(256,421),(247,435),(230,439),(213,435),(204,421),(211,406),(204,392),(212,379)); TUBS=[(196,146),(264,146),(201,406),(259,406)]
CRA,MOON,SP=[q.buffer(-5).buffer(9).buffer(-4) for q in (CRA,MOON,SP)]; POOLS=[CRA,MOON,SP]
camp=unary_union([CL.buffer(Ro+BW/2+7),PC(ring3.coords).buffer(BW/2+6).intersection(sbox(108,206,352,300)),sbox(188,280,272,360),sbox(128,336,332,463).buffer(-14).buffer(14),LP2.buffer(9)]).buffer(6).buffer(-6)   # the sand garden stays inside the resort; past this it is all trees
if __name__=="__main__":
    tot=sum(l.length+BW*.5 for _,l,_ in BL); a,b,c,d=GAR.bounds; print(len(BL),"buildings",round(tot),"m, rooms",round(2*tot/3.9*NF*.89)); print("garage spaces",round((c-a)*(d-b)*7/32),"south lot",round(lotS.area/29)); import cv2
    k=2; x0,y0,x1,y1=VIEW; im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(150,200,225),np.uint8); f=lambda c:((np.array(c)-(x0,y0))*k).astype(np.int32)
    def dr(g,c):
        for p in ([g] if g.geom_type=="Polygon" else g.geoms): t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(p.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in p.interiors]; im[t>0]=c
    dr(water,(210,160,70)); dr(court,(170,215,190)); dr(between,(170,215,190)); dr(rd,(110,110,110)); dr(lotp,(140,140,140)); dr(GAR,(120,120,160)); dr(bldU,(245,245,245)); [dr(q,(230,200,90)) for q in POOLS]; dr(LP1,(200,120,160)); dr(LP2,(200,120,160)); cv2.imwrite("plan.png",im)
