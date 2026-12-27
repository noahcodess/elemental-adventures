"""The plan for the double parking lot south of Azure Palms and The Hub, Elemental's support center. Sketch board meters."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
from props import curve
from lunar_plan import mW,mE,sW,sE,rbO,rbC,app,RB,MY
from west_plan import lotS,palmsdr,lotc,BV
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2; bx=lambda x,y,w,d:sbox(x,y,x+w,y+d)
VIEW=(-432,197,50,542); G0=(-480,150,100,600)
RL=(-400,MY); mids=(-36,20); mid2=(-308,-190)          # walks through the lots; the bridges stand on the same lines
LU=sbox(-368,217.5,-128,290); LD=sbox(-368,318,-12,390.5); LV=sbox(-388,411,-200,501); lots=unary_union([lotS,LU,LD,LV])
mW2,mE2=LineString([(-379,MY-6.8),(-260,MY-6.8)]),LineString([(-379,MY+6.8),(-260,MY+6.8)]); bvs=[LineString([(BV+s*6.8,140),(BV+s*6.8,283)]) for s in (-1,1)]
lk=[LineString([(-250,MY-8),(-250,288)]),LineString([(-250,MY+8),(-250,320)]),LineString([(-72,MY+8),(-72,320)]),LineString([(-234,388),(-234,413)]),LineString([(-340,388),(-340,413)])]; OP=sbox(-258,MY-14,-242,MY+14)
HD=sc((8,452),(-6,452),(-14,452)); HL=(-27,452); hloop=Point(HL).buffer(15.5,40).difference(Point(HL).buffer(7,40)); hserv=sc((-202,433),(-190,433),(-176,433))
OP2=sbox(4,440,36,464)
raw=unary_union([l.buffer(4.4) for l in [mW,mE,sW,sE,mW2,mE2]+bvs]+[palmsdr.buffer(5),lotc.buffer(4.25),rbO,hloop,HD.buffer(4.6),hserv.buffer(4)]+[l.buffer(4.4) for l in lk]+app+[Point(RL).buffer(22),PC([(BV-11.2,278),(BV+11.2,278),(BV+11,290),(BV-11,290)]),PC([(-376,MY-11.2),(-376,MY+11.2),(-386,MY+12),(-386,MY-12)]),OP.intersection(sbox(-300,MY-8,-200,MY+8)),OP2.intersection(sbox(12,440,28,464))])
med=unary_union([q.buffer(-1.8).buffer(1.8) for q in (sbox(-368,MY-2.4,-260,MY+2.4),sbox(-240,MY-2.4,-16,MY+2.4),sbox(20-2.4,346,20+2.4,438),sbox(20-2.4,466,20+2.4,560),sbox(BV-2.4,140,BV+2.4,180),sbox(BV-2.4,200,BV+2.4,272))])
rd=raw.buffer(7).buffer(-7).difference(unary_union([rbC.buffer(11),Point(RL).buffer(11.5),Point(HL).buffer(7),lots.buffer(1.5),med]))
# ── The Hub: flat roofs over pale stone and warm wood, leaning stone slabs over the lobby, two low pavilions, and pools down the middle
C=(-94,452); RO,RI=47,29; A0,A1=-14,194   # degrees, counter-clockwise from east, open to the south
def cres(ro,ri,a0=A0,a1=A1,n=60): f=lambda r,a:(C[0]+r*math.cos(math.radians(a)),C[1]-r*math.sin(math.radians(a))); return PC([f(ro,a0+(a1-a0)*i/n) for i in range(n+1)]+[f(ri,a1-(a1-a0)*i/n) for i in range(n+1)])
rr=lambda x0,y0,x1,y1,r=5:sbox(x0,y0,x1,y1).buffer(-r).buffer(r)
# flat-roofed blocks of pale stone and wood: x0, y0, x1, y1, height, wall, floors
VOL=[(-143,409,-110,432,13.4,"lime",3),(-143,430,-123,462,9.2,"lime",2),(-124,428,-112,442,18,"wsid",4),(-78,409,-45,432,13.4,"lime",3),(-66,430,-46,459,9.2,"lime",2),(-77,427,-66,440,14.6,"wsid",3)]
PV=[[(-164,476,-132,500,5.2,"lime",1),(-135,472,-114,499,9.4,"wsid",2)],[(-74,474,-52,500,9.4,"wsid",2),(-55,478,-26,501,5.2,"lime",1)]]
SLB=[(-110.4,-103,424,447,17),(-102.2,-93.6,416,449,23),(-92.8,-85,420.5,447.5,19.5),(-84.2,-78,427,446,15)]   # the leaning stone slabs over the lobby: x0, x1, y at the top, y at the bottom, height
LOBBY=sbox(-111,409,-77.6,449); bld=unary_union([sbox(*v[:4]) for v in VOL+PV[0]+PV[1]]+[LOBBY])
RPOOL=sbox(-114,458,-74,471); LPOOL=rr(C[0]-5,476,C[0]+5,509,2); SPOOLS=[rr(-160,410,-146,424,2),rr(-160,430,-146,444,2),rr(-44,412,-18,419,2),rr(-62,505,-34,510,1.5),rr(-152,505,-124,510,1.5)]; pools=unary_union([RPOOL,LPOOL]+SPOOLS)
plaza=unary_union([sbox(-172,404,-4,513).buffer(-8).buffer(8)]).difference(rd.buffer(.6))
GREENS=[rr(-168,450,-148,467),rr(-168,404.5,-144,407.5,1),rr(-40,404,-8,409,2),rr(-16,424,-7,440,2),rr(-16,464,-7,508,3),rr(-108,484,-102,508,2),rr(-86,484,-80,508,2),rr(-171,472,-167,508,1.5)]
BR=[sbox(x-3.2,283,x+3.2,325) for x in mid2]; bridges=unary_union(BR)
if __name__=="__main__": n=lambda l:round((l.bounds[3]-l.bounds[1])/17.6)*2*int((l.bounds[2]-l.bounds[0]-20)/2.9*.9); print("top lot",n(lotS),"+",n(LU),"bottom",n(LD),"hub lot",n(LV),"building m2",round(sum((v[2]-v[0])*(v[3]-v[1])*v[6] for v in VOL+PV[0]+PV[1])+LOBBY.area*2))
