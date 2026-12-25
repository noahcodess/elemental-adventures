"""The plan for the west side: Ironworks Factory Resort and Azure Palms Resort, on the sketch board's own coordinates (meters)."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPoint
from shapely.ops import unary_union
from props import curve
def fil(pts,r,n=10):
    """straight runs with round corners"""
    o=[pts[0]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u=np.array(a,float)-b; v=np.array(c,float)-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); u/=lu; v/=lv; half=math.acos(max(-1,min(1,u@v)))/2; d=min(r/math.tan(half),lu/2,lv/2); q=d*math.tan(half); m=(u+v)/np.linalg.norm(u+v)*(q/math.sin(half)); ce=np.array(b)+m; p0,p1=np.array(b)+u*d,np.array(b)+v*d
        a0=math.atan2(*(p0-ce)[::-1]); a1=math.atan2(*(p1-ce)[::-1]); da=(a1-a0+math.pi)%(2*math.pi)-math.pi; o+=[tuple(ce+q*np.array((math.cos(a0+da*i/n),math.sin(a0+da*i/n)))) for i in range(n+1)]
    return LineString(o+[pts[-1]])
PC=Polygon; sc=lambda *p:LineString(curve(list(p),False)); cv=lambda *p,n=8:PC(curve(list(p),n=n))
S_=3000/464; VIEW=(110-3493/S_,-560,110+52/S_,-560+5011/S_); G0=(-452,-636,140,262); WL=-4.2
# ── water
river=PC(curve([(190,-720),(76,-720),(80,-600),(87,-520),(84,-450),(89,-380),(84,-320),(89,-260),(84,-200),(87,-130),(190,-100)]))
lagoon=PC(curve([(200,-130),(87,-136),(20,-129),(-40,-133),(-95,-131),(-150,-124),(-215,-118),(-285,-112),(-338,-100),(-360,-80),(-348,-60),(-312,-49),(-255,-45),(-190,-47),(-120,-44),(-50,-47),(20,-42),(100,-50),(200,-52)]))
c1=sc((112,-434),(64,-431),(28,-424),(5,-406),(-6,-384),(-20,-362),(-50,-349),(-80,-332),(-92,-300),(-90,-262),(-66,-234),(-44,-212),(-40,-176),(-46,-116)); c2=sc((-54,-226),(-14,-229),(30,-226),(112,-229))
canal=unary_union([c1.buffer(7.6),c2.buffer(6.4),Point(-92,-265).buffer(13)]); water=unary_union([river,lagoon,canal]).buffer(4).buffer(-4)
# ── raised ground at Ironworks
east=cv((26,-409),(50,-418),(78,-406),(80,-350),(78,-290),(77,-250),(70,-236),(20,-233),(-20,-233),(-46,-240),(-70,-272),(-76,-300),(-68,-320),(-40,-337),(-8,-349),(10,-376),(18,-396)).difference(water.buffer(1.5))
south=cv((-24,-212),(20,-213),(66,-212),(75,-196),(73,-158),(20,-154),(-20,-156),(-30,-184)).difference(water.buffer(1.5)); crag=cv((-40,-426),(-20,-440),(2,-434),(-4,-412),(-12,-384),(-24,-360),(-44,-354),(-47,-372),(-41,-400)).difference(water.buffer(1.5))
PLAT=[(east,7),(south,4),(crag,9)]; CUTS=[sbox(-70,-360,-58,-349),sbox(-76,-350.4,-50,-340),sbox(-128,-142,-104,-128)]
# ── Ironworks: one continuous building
ZB,ZT,WW=7,28,17
IP=[(-160,-388),(-160,-474),(-50,-474),(-50,-404),(66,-404),(66,-262),(8,-262),(8,-182),(-156,-182),(-156,-300),(-28,-300),(-28,-404)]
wingL=fil(IP,18,14); wingP=unary_union([wingL.buffer(WW/2,16)]); hall=unary_union([sbox(-98,-427,-58.8,-382).buffer(-8).buffer(8),sbox(-70,-427,-58.8,-400)]); link=sbox(-60,-426,-40,-400.5).difference(wingP).difference(hall);   # the lobby stands flush against the wing, and a lower roof fills the gap where the wing curves away
J1=wingL.project(Point(66,-338)); J2=wingL.project(Point(-68,-182))
# ── roads. One boulevard on the west; each resort gets its own straight drive, a one way loop with a bus curb and a pickup curb, and parking
BV=-400; bvW=LineString([(BV-6.8,-760),(BV-6.8,330)]); bvE=LineString([(BV+6.8,-760),(BV+6.8,330)])
ironway=LineString([(BV,-505),(-28,-505)]); entry=LineString([(-122,-505),(-122,-440)]); IL=LineString([(-122,-430),(-122,-364)]); iisl=IL.buffer(10.5); iloop=IL.buffer(20).difference(iisl); exit_=fil([(-122,-350),(-122,-251),(-206,-251)],16)
lotW=sbox(-354,-452,-205,-239); lotN=sbox(-30,-551,68,-459); lw1=LineString([(-279.5,-505),(-279.5,-450)]); lw2=LineString([(BV,-338),(-352,-338)])
palmsway=LineString([(BV,40),(-370,40)]); AL=LineString([(-354,40),(-335,40)]); aisl=AL.buffer(10); aloop=AL.buffer(19).difference(aisl); palmsdr=fil([(BV,190),(26,190),(26,164)],12); GAR=sbox(3,8,93,166); lunc=LineString([(70,165),(70,310)]); lotS=sbox(-128,217.5,56,290); lotc=LineString([(-60,190),(-60,219)]); GW=LineString([(-5.5,-14),(-5.5,184)])   # the garage shared with Lunar Dunes, its road south, the lot below the infinity pool, and the walk between the jungle and the garage
roads2=[(ironway,10),(entry,10.5),(exit_,9.5),(lw1,9),(lw2,9),(palmsway,10.5),(palmsdr,10),(lotc,8.5)]
raw=unary_union([bvW.buffer(4.4),bvE.buffer(4.4),iloop,aloop]+[l.buffer(w/2) for l,w in roads2]+[sbox(BV-8,y-6,BV+8,y+6) for y in (-505,-338,40,190)])
lots=[lotW,lotN]; lotp=unary_union([x.buffer(1.5) for x in lots]); med=[sbox(BV-2.4,a,BV+2.4,b).buffer(-1.8).buffer(1.8) for a,b in ((-760,-516),(-494,-347),(-329,30),(50,180),(200,330))]
rd=unary_union([raw,lotp]).buffer(7).buffer(-7).difference(lotp).difference(unary_union([iisl,aisl]+med)); 
# ── Azure Palms: blocks as (center x, center y, width, depth, floors, kind)
AZ=[("lobby",-289,38,40,44,4,"grand"),("w0",-286,5,34,30,5,"dorm"),("w1",-248,4,42,24,5,"long"),("p1",-217,6,20,27,6,"cup"),("w2",-186,4,42,24,5,"long"),("p2",-155,6,20,27,6,"cup"),("t1",-131,7,28,29,7,"dorm"),("t2",-96,9,42,35,8,"tower"),("r1",-72,42,30,34,6,"dorm"),("r2",-72,73,24,28,5,"longN"),("r3",-71,102,32,32,6,"cup"),("r4",-72,132,24,28,5,"longN"),("r5",-71,158,32,24,5,"dorm"),
 ("l1",-302,78,32,30,5,"dorm"),("l2",-302,106,24,26,5,"longN"),("l3",-301,132,32,28,6,"cup"),("l4",-302,157,27,22,5,"dorm")]
azB=unary_union([sbox(x-w/2,y-d/2,x+w/2,y+d/2) for _,x,y,w,d,*_r in AZ])
sx=lambda x:-252+(x+250)*1.27
APOOL=cv(*[(sx(a),b) for a,b in ((-250,62),(-240,46),(-214,41),(-192,50),(-174,43),(-150,47),(-137,62),(-140,82),(-158,93),(-178,86),(-192,92),(-206,105),(-232,102),(-248,86))]); AISL=[(-208,69,8.6),(-150,66,7.6),(-181,75,4.6)]
UPOOL=cv((-262,104),(-252,98),(-243,104),(-243,114),(-253,119),(-262,114))
INF=LineString([(-260,138),(-190,138),(-124,138)]); spa=[("spa1",-349,103,40,18,1,"hip"),("spa2",-361,131,17,20,1,"hip"),("spa3",-337,131,17,20,1,"hip")]
beach=cv((-326,-58),(-300,-54),(-250,-52),(-190,-54),(-120,-52),(-84,-54),(-72,-38),(-80,-24),(-120,-22),(-190,-24),(-250,-23),(-300,-25),(-322,-32))
SWIM=sc((-330,-50),(-324,-68),(-296,-78),(-198,-81),(-112,-79),(-78,-72),(-64,-48))   # the rope that keeps boats away from the beach
JX0,JX1=-48.6,-15.5; JW=[sc((-52,14),(-42,10),(-30,17),(-6,13)),sc((-52,68),(-43,73),(-28,64),(-6,68)),sc((-52,132),(-40,127),(-28,135),(-6,131))]   # three paths through the jungle, from the parking lot to the resort
if __name__=="__main__":
    import cv2
    k=2.2; x0,y0,x1,y1=VIEW; im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(120,190,130),np.uint8); f=lambda c:((np.array(c)-(x0,y0))*k).astype(np.int32)
    def dr(g,c):
        for p in ([g] if g.geom_type=="Polygon" else g.geoms):
            if p.geom_type!="Polygon": continue
            t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(p.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in p.interiors]; im[t>0]=c
    for p,h in PLAT: dr(p,(110+h*8,170+h*6,190))
    dr(water,(210,160,70)); dr(beach,(170,220,240)); dr(rd,(110,110,110)); dr(lotp,(150,150,150)); dr(wingP,(90,150,60)); dr(hall,(40,40,150)); dr(azB,(150,150,60)); dr(APOOL,(230,200,90)); dr(UPOOL,(230,200,90)); dr(INF.buffer(9.5,cap_style=2),(230,200,90)); [dr(sbox(x-w/2,y-d/2,x+w/2,y+d/2),(150,150,60)) for _,x,y,w,d,*r_ in spa]
    cv2.imwrite("plan.png",im); print(im.shape,VIEW,wingL.length)
