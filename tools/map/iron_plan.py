"""Ironworks Factory Resort: the plan (all in the same meters as the Harbor)."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPoint
from shapely.ops import unary_union
from props import curve
PC=Polygon; sc=lambda *p:LineString(curve(list(p),False))
S_=3000/464; NPX=1948; VIEW=(110-NPX/S_,-560,110-NPX/S_+2000/S_,-78); G0=(-212,-640,132,-40); WL=-4.2
def fil(pts,r,n=10):
    """straight runs with round corners"""
    o=[pts[0]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        u=np.array(a,float)-b; v=np.array(c,float)-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); u/=lu; v/=lv; half=math.acos(max(-1,min(1,u@v)))/2; d=min(r/math.tan(half),lu/2,lv/2); q=d*math.tan(half); m=(u+v)/np.linalg.norm(u+v)*(q/math.sin(half)); ce=np.array(b)+m; p0,p1=np.array(b)+u*d,np.array(b)+v*d
        a0=math.atan2(*(p0-ce)[::-1]); a1=math.atan2(*(p1-ce)[::-1]); da=(a1-a0+math.pi)%(2*math.pi)-math.pi; o+=[tuple(ce+q*np.array((math.cos(a0+da*i/n),math.sin(a0+da*i/n)))) for i in range(n+1)]
    return LineString(o+[pts[-1]])
river=PC(curve([(180,-720),(66,-720),(70,-600),(78,-520),(74,-450),(80,-380),(74,-320),(80,-260),(74,-200),(78,-130),(180,-100)]))
lagoon=PC(curve([(-176,-50),(-172,-92),(-146,-122),(-95,-131),(-40,-133),(20,-129),(80,-136),(190,-130),(190,10),(-150,10)]))
c1=sc((100,-432),(62,-431),(28,-424),(6,-404),(4,-376),(-14,-353),(-50,-346),(-78,-330),(-88,-300),(-84,-262),(-62,-236),(-42,-212),(-38,-176),(-44,-120)); c2=sc((-52,-226),(-14,-229),(30,-226),(100,-229))
canal=unary_union([c1.buffer(7.6),c2.buffer(6.4),Point(-86,-266).buffer(13)]); water=unary_union([river,lagoon,canal]).buffer(4).buffer(-4)
# raised ground
east=PC(curve([(20,-408),(46,-418),(62,-404),(64,-350),(62,-290),(60,-236),(20,-233),(-20,-233),(-46,-240),(-68,-274),(-72,-300),(-62,-322),(-34,-334),(2,-340),(16,-360),(18,-386)])).difference(water.buffer(1.5)); south=PC(curve([(-22,-212),(20,-213),(60,-212),(62,-180),(58,-158),(20,-154),(-18,-156),(-26,-184)])).difference(water.buffer(1.5)); crag=PC(curve([(-44,-424),(-20,-440),(4,-434),(0,-410),(-4,-378),(-8,-352),(-28,-350),(-44,-352),(-46,-370),(-43,-400)])).difference(water.buffer(1.5))
hill=PC(curve([(-147,-459),(-124,-460),(-119,-448),(-121,-436),(-133,-434),(-147,-440)]))
PLAT=[(east,7),(south,4),(crag,9),(hill,5)]
CUTS=[sbox(-70,-360,-58,-342),sbox(-128,-142,-104,-128),sbox(-60,-254,-48,-238)]   # places where steps go down to the water
# wings: centerline, how wide, floor of the rooms, top, walls, roof
r=17
WINGS=dict(A=dict(p=[(-160,-392),(-160,-472),(-50,-472),(-50,-404),(50,-404),(50,-318)],w=16.5,zb=7,zt=29,wall="brick",roof="patina",rib="brass"),
 C=dict(p=[(50,-318),(50,-272),(6,-272),(6,-182),(54,-182)],w=16,zb=7,zt=25,wall="iwall",roof="cop",rib="iron"),
 B=dict(p=[(-20,-404),(-20,-300),(-152,-300),(-152,-214)],w=16,zb=7.4,zt=24,wall="brickd",roof="gun",rib="brass"),
 D=dict(p=[(-152,-214),(-152,-182),(6,-182)],w=16,zb=7,zt=21,wall="brick",roof="cop2",rib="brass"))
for k,v in WINGS.items(): v["l"]=fil(v["p"],r); v["g"]=v["l"].buffer(v["w"]/2)
hall=sbox(-96,-420,-50,-380).buffer(-8).buffer(8)
AC=(-122,-392)
main_=sc((-110,-720),(-110,-600),(-110,-500),(-110,-440),(-113,-410)); loop=Point(AC).buffer(15).difference(Point(AC).buffer(6.6)); out_=sc((-121,-374),(-118,-340),(-116,-300),(-116,-262),(-124,-244),(-146,-238),(-180,-238),(-230,-238)); lotr=sc((-108,-514),(-70,-514),(-30,-512)); busr=sc((-230,-432),(-180,-432),(-150,-430),(-140,-425),(-131,-410))
lot=sbox(-32,-548,58,-462); roads=[(main_,10.5),(out_,9),(lotr,8),(busr,8)]; rd=unary_union([l.buffer(w/2) for l,w in roads]+[loop]); lotp=lot.buffer(1.5)
W=unary_union([v["g"] for v in WINGS.values()]+[hall])
if __name__=="__main__":
    import cv2
    k=3; x0,y0,x1,y1=-200,-565,120,-78; im=np.full((int((y1-y0)*k),int((x1-x0)*k),3),(120,190,130),np.uint8); f=lambda c:((np.array(c)-(x0,y0))*k).astype(np.int32)
    def dr(g,c):
        for p in ([g] if g.geom_type=="Polygon" else g.geoms): 
            t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(p.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in p.interiors]; im[t>0]=c
    for p,h in PLAT: dr(p,(110+h*8,170+h*6,190))
    dr(water,(210,160,70)); dr(rd,(110,110,110)); dr(lotp,(140,140,140)); o=im.copy()
    for (n,v),c in zip(WINGS.items(),((90,150,60),(40,90,190),(80,60,60),(60,120,220))): dr(v["g"],c)
    dr(hall,(40,40,150)); im[:]=cv2.addWeighted(im,.75,o,.25,0); cv2.imwrite("plan.png",im); print(im.shape,VIEW)
