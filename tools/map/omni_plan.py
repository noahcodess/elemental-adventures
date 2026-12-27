"""The plan for the Omni Stonegate Resort: two long, low stone wings that curve around a pool garden like the walls of a ravine. Sketch board meters."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
import shapely.affinity as aff
from props import curve
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2; bx=lambda x,y,w,d:sbox(x,y,x+w,y+d); rr=lambda x0,y0,x1,y1,r=5:sbox(x0,y0,x1,y1).buffer(-r).buffer(r)
VIEW=(1092,322,1360,704); G0=(1050,280,1410,750); CX=1214
# ── the wings: four floors, stepping down at both ends
FH=3.5; BW=17.5
WN=sc((1122,404),(1146,383),(1178,370),(CX,366),(1250,370),(1282,383),(1306,404)); WS=sc((1122,440),(1146,459),(1178,470),(CX,474),(1250,470),(1282,459),(1306,440))
nar=lambda q:aff.scale(q,.94,1,origin=(CX,0)); WN,WS=nar(WN),nar(WS)
def part(l,a,b): n=30; return LineString([l.interpolate(a+(b-a)*i/n) for i in range(n+1)])
def steps(l): T=l.length; return [(part(l,0,T),3),(part(l,20,T-20),4)]     # (line, floors)
LKW,LKE=sc((1120,408),(1116.5,422),(1120,436)),sc((1308,408),(1311.5,422),(1308,436))     # a lower wing closes the west end; the east end is open at the ground
LKW,LKE=nar(LKW),nar(LKE)
wing=lambda l,w=BW:l.buffer(w/2,16)
LOB=sbox(CX-25,470,CX+25,496).buffer(-2).buffer(2); PYL=[sbox(CX-31,478,CX-24,492),sbox(CX+24,478,CX+31,492)]; PORT=sbox(CX-17,498,CX+17,511); DOM=(CX,484,12.5)
bld=unary_union([wing(WN),wing(WS),wing(LKW,14),wing(LKE,14),LOB]+PYL); inside=PC(list(WN.coords)+list(WS.coords)[::-1]).difference(bld.buffer(1))
# ── the pool garden, on two levels
rib=lambda *P:(lambda c,w:unary_union([Point(c.interpolate(t,normalized=True)).buffer(float(np.interp(t,np.linspace(0,1,len(w)),w))) for t in np.linspace(0,1,70)]).buffer(2).buffer(-2).simplify(.15))(LineString(curve([p[:2] for p in P],False,12)),[p[2] for p in P])
UP=rib((1142,412,5),(1150,424,8),(1165,434,10),(1182,434,9.5),(1194,425,8),(1201,418,6.5)); LO=rib((1216,412,6.5),(1230,401,9),(1247,399,10.5),(1262,410,10.5),(1274,424,8.5),(1288,427,5))   # one long pool that winds like a river, in two levels
UP,LO=nar(UP),nar(LO); POOLS=[UP,LO]; TUBS=[(1173,414),(1243,424)]
deckU=unary_union([UP.buffer(5.6),Point(TUBS[0]).buffer(6)]).buffer(5).buffer(-5).intersection(inside.buffer(-4)); deckL=unary_union([LO.buffer(5.6),Point(TUBS[1]).buffer(6)]).buffer(5).buffer(-5).intersection(inside.buffer(-4)); FALL=(1208,416)
ledge1=inside.buffer(-3).difference(unary_union([deckU,deckL]).buffer(1.2)); 
# ── roads. The main road runs along the east and south sides
MR=LineString([(1330,250),(1330,632)]+[(1290+40*math.cos(a),640+40*math.sin(a)) for a in np.linspace(0,math.pi/2,14)]+[(1280,680),(1000,680)]); OFF=6.8; mrs=[MR.parallel_offset(OFF,s) for s in ("left","right")]
LC=(CX,537); LR=17.; loop=Point(LC).buffer(LR+5,48).difference(Point(LC).buffer(LR-5,48)); drv=sc((1322,556),(1296,556),(1270,556),(1250,552),(1230,545)); lkl=LineString([(CX+6,553),(CX+6,574)])
LOT=sbox(1120,571,1308,660); lke=LineString([(1304,605.3),(1322,605.3)]); mids=(CX-14,)
BAY=sbox(1258,560,1296,568).buffer(-3).buffer(3)
TRC=(1158,537); tram=unary_union([Point(TRC).buffer(1).buffer(0)]); TRL=PC([(TRC[0]+s*0,0)]*3) if False else None
TLO=LineString([(1143,537),(1173,537)]).buffer(14.6,24); TLI=LineString([(1143,537),(1173,537)]).buffer(7,24); tramw=sc((1000,544),(1100,542),(1118,540),(1132,538)); tramrd=unary_union([TLO.difference(TLI),tramw.buffer(4)]).buffer(4).buffer(-4).difference(TLI)
OPN=[sbox(1318,546,1342,566),sbox(1318,595,1342,616)]
med=MR.buffer(2.4,cap_style=2).difference(unary_union(OPN)); med=unary_union([q.buffer(-1.8).buffer(1.8) for q in getattr(med,"geoms",[med])])
raw=[l.buffer(4.4) for l in mrs]+[loop,drv.buffer(5),lkl.buffer(4.2),lke.buffer(4.2),BAY]+[LineString([(1322,y),(1338,y)]).buffer(5) for y in (556,605.3)]
rd=unary_union(raw).buffer(6).buffer(-6).difference(unary_union([Point(LC).buffer(LR-5),med,LOT.buffer(1.5)])); roads=unary_union([rd,tramrd])
# ── walks and the arrival plaza
plaza=unary_union([sbox(CX-36,494,CX+36,520),Point(LC).buffer(LR+10)]).buffer(6).buffer(-6).difference(rd.buffer(.4)).difference(bld)
walks=unary_union([sc((CX-34,512),(1188,520),(1180,528),(1173,532)).buffer(2.6),TLI,LineString([(CX-14,556),(CX-14,572)]).buffer(2.2),sc((CX+34,512),(1254,532),(1266,545),(1276,560)).buffer(2),LineString([(1258,571),(1296,571)]).buffer(1.2) if False else LineString([(1262,569.4),(1292,569.4)]).buffer(1.4)]).difference(unary_union([rd.buffer(.4),tramrd.buffer(.3),bld,LOT.buffer(2)]))
if __name__=="__main__":
    import cv2
    L_=sum(l.length for l in (WN,WS)); r=round(((L_*2+BW*2)*3+(L_-80)*2-50*2*2-0)/3.95*.97+2*2*2*30/3.95); n=5*2*int((LOT.bounds[2]-LOT.bounds[0]-20)/2.9*.9); print("rooms",r,"spaces",n,"tall",4*FH)
    k=3; im=np.full((int((VIEW[3]-VIEW[1])*k),int((VIEW[2]-VIEW[0])*k),3),(90,150,110),np.uint8); f=lambda c:((np.array(c)-VIEW[:2])*k).astype(np.int32)
    def d(g,c):
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon" and not q.is_empty: t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(q.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in q.interiors]; im[t>0]=c
    d(ledge1,(120,125,128)); d(deckU,(170,175,180)); d(deckL,(170,175,180)); d(plaza,(200,205,210)); d(walks,(200,205,210)); d(rd,(105,105,105)); d(tramrd,(130,125,120)); d(LOT,(140,140,140)); d(med,(80,200,80)); d(wing(WN),(70,70,75)); d(wing(WS),(70,70,75)); d(wing(LKW,14),(95,95,100)); d(wing(LKE,14),(95,95,100)); d(LOB,(60,90,130)); [d(q,(40,40,40)) for q in PYL]; d(PORT,(150,150,200)); [d(q,(220,170,60)) for q in POOLS]; d(Point(DOM[:2]).buffer(DOM[2]),(50,110,170)); cv2.imwrite("plan.png",im)
