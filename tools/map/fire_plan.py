"""The plan for Element Fire, second version: Noah's board plus his changes from December 28. Meters: x right, y down. On the resort map the land sits at +918, -82."""
import math, os, numpy as np, random
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union, nearest_points
import shapely.affinity as aff
from props import curve
PC=Polygon; U=unary_union; WL=-1.2
sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)).buffer(0)
ell=lambda x,y,a,b,rot=0:aff.rotate(aff.scale(Point(x,y).buffer(1,24),a,b),rot)
VIEW=(-63,-26,312,690); G0=(-92,-56,342,720)
_ss=lambda t:t*t*(3-2*t); _cl=lambda v:max(0,min(1,v))
shore=lambda x:38+2.4*math.sin((x+538)*.045)+1.6*math.sin((x+538)*.11+1)-11*_ss(_cl((x-50)/40))*(1-_ss(_cl((x-160)/26)))-5*_ss(_cl((x-172)/12))*(1-_ss(_cl((x-306)/8)))
SEA=PC([(-110,-90),(360,-90)]+[(x,shore(x)) for x in range(360,-111,-4)]).buffer(0)
# ── the heart of the city: the plaza, closed in on every side by houses that follow its curve
PLX,PLY=109,225.6; PLZ=ell(PLX,PLY,36,28); arc=lambda a,e=4:(PLX+(36+e)*math.cos(math.radians(a)),PLY+(28+e)*math.sin(math.radians(a)))
MAIN=sc((102.8,430),(106.6,394),(102,354),(104.6,314),(109,274),(109,240))
WST=sc((-14,312),(0,312.2),(27,315.4),(59,323.6),(101,335.6))
WALK=sc((109.6,206),(109.6,190),(114,177),(127,167),(136,157),(134.6,146),(127,137),(125,126))   # the old drive up to the hotel
DOCKW=sc((244,40),(244,62),(243,78),(234,97),(214,112),(190,120),(166,124),(140,125))   # from the boats to the hotel's front court
HFC=cv((64,119),(92,115.5),(130,114.5),(164,115.5),(170,124),(160,135),(128,139),(92,134),(66,130),n=6)
ALY=sc((110,276),(80,276),(52,275.6),(39,268),(33,256),(38,245.8),(54,243.6),(82,242.4))   # Cinder Alley
LANE=LineString([(53.6,316),(53.8,366)])   # Soot Lane: straight across from the bakery, shops on both sides, down to the theater
SQN=PC([(12,361.4),(98,361.4),(98,384),(80,386),(62,379),(40,386),(24,392),(14,384)])   # the square on the theater's north side
PSQ=cv((114,250),(132,247),(146,243),(150,252),(146,263),(136,272),(122,279),(113,276),n=5)   # the small square in front of Project Phoenix
XSQ=ell(103,336,16.5,15.5); YARD=ell(33,257,12.5,11); LSQ=PC([(62,303),(98,309),(104,330),(80,330),(56,322)]); FSQ=PC([(84,378),(104,378),(104,427),(76,429),(74,421),(90,410)])
FAL=sc((106,401.6),(140,401.6),(156,402)); FPT=sbox(141,372,166,399)   # beside and behind Forno Ashfall
# ── the ring where Element Fire and Element Water meet
RX,RY=-29,312; RING=ell(RX,RY,20,18.6); ISL=ell(RX,RY,6.6,6.0); WIN=sc((-80,312),(-40,312))
city=U([PLZ,XSQ,YARD,HFC,LSQ,FSQ,PSQ,FPT,WST.buffer(7.4),WALK.buffer(6.2),ALY.buffer(5),LANE.buffer(7,cap_style=2),SQN,FAL.buffer(3.2),MAIN.buffer(6.9)]).buffer(2).buffer(-4).buffer(2)
city=U([city,DOCKW.buffer(6.2).intersection(sbox(100,60,250,150))])
RGW=U([RING,WIN.buffer(6),sbox(-20,304.6,-2,319.6)]).buffer(2).buffer(-2).difference(ISL)
# ── the boat station: the same as Element Water's, moved here
BX,BY=244-344,64; sb=lambda a,b,c,d:sbox(a+BX,b+BY,c+BX,d+BY)
TERM=U([sb(284,-45,404,-24),sb(318,-27,370,-14)]).buffer(3).buffer(-3); FING=[sb(x-1.8,-60,x+1.8,-40) for x in (290,312,334,354,376,398)]; BGATE=(244,55)
DCK=U([TERM,sbox(224,48,264,64).buffer(2),DOCKW.buffer(9).intersection(sbox(200,56,290,78))]).buffer(3).buffer(-3)
# ── Ignition Labs. The entrance is the same size as Element Water's: 22 lanes, ticket booths out front, Guest Services on the right, restrooms on the left
GX,GY=12,537; ew=lambda x,y:(x-165+GX,y-473+GY)   # Element Water's numbers, moved here
FORE=cv(*[ew(*p) for p in ((153.8,530),(153.8,513),(147,505.5),(133,500),(131,480),(199,480),(218,481),(219,489),(200,497),(180,505.5),(172.2,513),(172.2,530))],n=5)
NECK=sc((11,585),(9.6,594),(6.8,611),(3,628),(-3.6,652),(-8.8,670),(-12.2,684),(-16.5,698),(-21,709))
def _taper(l,r): return U([l.interpolate(t).buffer(r(l.interpolate(t).y)) for t in np.arange(0,l.length,1.0)])
PLZL=ell(12,514,25,17.5)
LNE=sc((18,512),(42,499),(60,488.5),(76,475),(91,457.6),(99.6,443),(102.8,430))   # up to Ashfall City, over the ravine
EST=sc((24,520),(50,524),(78,526.6),(100,529.6),(116,537),(132,550),(148,559.6),(166,564.6))   # past Spin Test X, out to the expansion land
EXPG=(163.6,564.2); EXPT=ell(150,561,9,6.6)
labs=U([PLZL,FORE,sbox(*ew(139,456),*ew(191,481)),sbox(*ew(182,453.5),*ew(223,466)),LNE.buffer(6.9),EST.buffer(5.6),EXPT,sbox(64,514,150,524).intersection(EST.buffer(16)),sbox(-6,488,46,504)]).buffer(-3).buffer(6).buffer(-3).difference(city)
approach=U([_taper(NECK,lambda y:9.4 if y<650 else max(5.7,9.4-(y-650)*.085)),FORE.intersection(sbox(-60,569,90,600))]).buffer(8).buffer(-8)
paths=U([city,labs,approach,DCK,RGW]); GATEC=(102.8,433); GATEW=(6,312.4)
RAV=cv((56,448),(66,439),(90,436.8),(112,437.6),(130,443),(145,445),(148,452),(134,459),(114,471),(94,479),(76,481),(61,470),n=6)   # the ravine the coaster comes through, under the walkway
BRI=LNE.buffer(6.9).intersection(RAV.buffer(2.4))
ZONE=cv((124,440),(160,438),(200,446),(214,470),(214,505),(208,530),(180,536),(152,536),(140,526),(150,516),(152,496),(108,488),(106,476),(122,466),n=6)   # coal rock country
HILLZ=cv((-6,440),(10,428),(40,430),(60,438),(64,456),(50,462),(4,462),(-6,454),n=6)
# ── buildings: left, top, right, bottom
HSHOW=(94,33,168,68); HOTEL=(98,66,162,112); GIFT=(62,84,95,115); KES=(22,211,70,239); VLT=(115.4,304,152,371.6); VSH=(152,307,234,367); FRN=(115.8,371.6,141,398)
PDR=(157,247,13.2); PHX=(180,196,242,256); FTE=(63,402,27.5,21.6); CIN=(119.4,280,148,301); HRT=(36,290.6,72,303.4); RST=(69,349,86,360)
TK7=(-2,465.6,42,490.6); SPL=(72,493,104,515.6); STN=(120,497.6,148,510.4); QUE=PC([(106,511.6),(148,511.6),(146,525),(128,528),(112,524),(106,521)])
# what this piece must cover where it lies on top of its neighbors, for the join
CORE=U([sbox(5,-30,340,575),sbox(-4,416,6,497),ell(RX,RY,24.5,23.5),sbox(-52.6,287,-42,331),sbox(-12,298,6,328),U([labs,approach.intersection(sbox(-80,500,90,668)),approach.intersection(sbox(-60,640,60,674))]).buffer(3.4),sbox(*ew(112,462),*ew(222,481)).buffer(2),sbox(233,560,340,720)])
PLANTED=U([sbox(5,-30,340,575),sbox(-4,416,6,497),ell(RX,RY,24.5,23.5),sbox(-52.6,287,-42,331),sbox(-12,298,6,328),U([labs,approach.intersection(sbox(-80,500,90,676)),approach.intersection(sbox(-60,640,60,684))]).buffer(3.4),sbox(*ew(112,462),*ew(222,481)).buffer(2),sbox(233,560,340,720)])   # where trees get planted: keep this fixed, or every tree moves
if __name__=="__main__":
    import cv2
    im=np.full((716*2,375*2,3),(60,110,60),np.uint8); P=lambda q:np.int32([((x-VIEW[0])*2,(y-VIEW[1])*2) for x,y in q])
    for g,c in ((SEA,(180,120,50)),(ZONE,(90,90,90)),(HILLZ,(90,100,90)),(city,(150,180,200)),(labs,(170,180,180)),(approach,(200,220,230)),(DCK,(190,190,200)),(RGW,(200,220,230)),(RAV,(40,40,40)),(BRI,(140,150,200)),(QUE,(160,200,160)),(FPT,(120,160,220))):
        for z in getattr(g,"geoms",[g]): cv2.fillPoly(im,[P(z.exterior.coords)],c); [cv2.fillPoly(im,[P(i.coords)],(60,110,60)) for i in z.interiors]
    for n in "HSHOW HOTEL GIFT KES VLT VSH FRN PHX CIN HRT RST TK7 SPL STN".split(): q=globals()[n]; p=P([(q[0],q[1]),(q[2],q[3])]); cv2.rectangle(im,tuple(map(int,p[0])),tuple(map(int,p[1])),(60,110,230),-1); cv2.putText(im,n,tuple(map(int,p[0]+[3,14])),0,.42,(0,0,0),1)
    for q in (PDR,(63,402,24)): cv2.circle(im,tuple(map(int,P([q[:2]])[0])),int(q[2]*2),(220,110,160),-1)
    for z in getattr(CORE,"geoms",[CORE]): cv2.polylines(im,[P(z.exterior.coords)],True,(0,0,255),1)
    [cv2.circle(im,tuple(map(int,P([arc(a)])[0])),2,(0,0,255),-1) for a in range(0,360,10)]; cv2.imwrite("/tmp/fp.png",im); print("walkable",round(paths.area))
    import json; json.dump([[list(map(lambda p:[round(p[0]+918,2),round(p[1]-82,2)],z.exterior.coords))] for z in getattr(CORE,"geoms",[CORE])],open("out/fire.json","w"))
