"""The plan for Element Fire, from Noah's own layout board. Meters: x right, y down. On the resort map the land sits at +918, -82."""
import math, os, numpy as np, random
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union, nearest_points
import shapely.affinity as aff
from props import curve
PC=Polygon; U=unary_union; WL=-1.2
sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)).buffer(0)
ell=lambda x,y,a,b,rot=0:aff.rotate(aff.scale(Point(x,y).buffer(1,24),a,b),rot)
VIEW=(-14,-26,276,600); G0=(-44,-56,306,630)
# ── the lagoon behind the land. The hotel's ride building pushes the shore out a little
_ss=lambda t:t*t*(3-2*t); _cl=lambda v:max(0,min(1,v))
shore=lambda x:38-0*x+2.4*math.sin((x+538)*.045)+1.6*math.sin((x+538)*.11+1)-17*_ss(_cl((x-6)/26))*(1-_ss(_cl((x-178)/30)))
SEA=PC([(-60,-70),(320,-70)]+[(x,shore(x)) for x in range(320,-61,-4)]).buffer(0)
# ── streets
MAIN=sc((6.6,600),(7.6,586),(8.8,572),(14,551),(31,526),(63,499),(88,469),(102.6,434),(106.6,394),(102,354),(104.6,314),(109,274),(109,240))   # up from Element Earth, through Ignition Labs, into Ashfall City
WST=sc((-40,312),(-16,312),(0,312.2),(27,315.4),(59,323.6),(101,335.6))   # in from Element Water
HLN=sc((130,218),(139,199),(146,176),(153,152))   # up to the hotel's front doors
ALY=sc((110,276),(80,276),(52,275.6),(39,268),(33,256),(38,245.4),(54,242.6),(82,241.6))   # Cinder Alley, around the back of the houses
SOT=sc((106,377),(74,377),(50,376.4),(34,368.6),(16,365.6),(7,352),(5.6,336),(7,318))   # Soot Lane
PXL=sc((110,261),(130,264),(148,274.6),(172,285.6))
PLZ=ell(109,225.6,36,28); XSQ=ell(103,336,16.5,15.5); YARD=ell(33,257,12.5,11); PXC=ell(182,285.6,24,11.4)
HCT=PC([(86,148),(112.7,148),(112.7,200),(92,206),(86,196)])   # the hotel's old carriage court
HTR=PC([(140.4,147),(168.4,147),(168.4,160),(150,166),(141,168)])
LSQ=PC([(62,303),(104,310),(104,330),(80,330),(56,322)])   # where Water's street opens up in front of the bakery
FOR=PC([(100,425),(116,427.4),(172,427.4),(174,439),(104,441.6)]); PAT=sbox(153.4,402,175,434)
FSQ=PC([(88,384),(104,384),(104,426),(84,426),(74,424),(92,414)])
city=U([PLZ,XSQ,YARD,PXC,HCT,HTR,LSQ,FOR,PAT,FSQ,WST.buffer(6.8),HLN.buffer(6.4),ALY.buffer(5),SOT.buffer(4.4),PXL.buffer(5.4),MAIN.buffer(6.9).intersection(sbox(-60,0,300,436))]).buffer(2).buffer(-4).buffer(2)
ENTX=PC([(70,498),(94,474),(101,484),(101,491),(126,491),(126,508),(112,519),(86,522),(56,516)]).buffer(3).buffer(-3)
KPAD=PC([(13,497),(58,497),(64,504),(40,524),(30,520),(13,508)]).buffer(2).buffer(-2)
labs=U([MAIN.buffer(6.7).intersection(sbox(-60,434,300,640)),ENTX,KPAD]).buffer(2).buffer(-2).difference(city)
XYD=sbox(104,452,232,549).buffer(-8).buffer(8).difference(ENTX.buffer(.6)).difference(MAIN.buffer(7.4))   # the gravel yard under Spin Test X
paths=U([city,labs]); GATEL=(9.4,564); GATEC=(102.8,433); GATEW=(13,313.4)
# ── buildings: left, top, right, bottom
HSHOW=(36,29,167,95); HOTEL=(84.3,97,168.3,146); GIFT=(113,146,139.8,186); PHX=(151,194,248,268.6); KES=(25,209,72.6,238); VLT=(115.4,304,152,397); VSH=(152,305,261,397)
FTH=(72,401.4,19.6); FRN=(117,402,152.6,426.8); CIN=(119.4,278.6,148,300); HRT=(36,290.6,72,303.4); TK7=(16,474,55,496.6); RST=(50,357.6,84,371.6)
if __name__=="__main__":
    import cv2
    im=np.full((626*3,290*3,3),(60,110,60),np.uint8); P=lambda q:np.int32([((x-VIEW[0])*3,(y-VIEW[1])*3) for x,y in q])
    for g,c in ((SEA,(180,120,50)),(XYD,(150,150,150)),(city,(150,180,200)),(labs,(170,180,180))):
        for z in getattr(g,"geoms",[g]): cv2.fillPoly(im,[P(z.exterior.coords)],c); [cv2.fillPoly(im,[P(i.coords)],(60,110,60)) for i in z.interiors]
    for n,q in dict(HSHOW=HSHOW,HOTEL=HOTEL,GIFT=GIFT,PHX=PHX,KES=KES,VLT=VLT,VSH=VSH,FRN=FRN,CIN=CIN,HRT=HRT,TK7=TK7,RST=RST).items(): p=P([(q[0],q[1]),(q[2],q[3])]); cv2.rectangle(im,tuple(map(int,p[0])),tuple(map(int,p[1])),(60,110,230),-1); cv2.putText(im,n,tuple(map(int,p[0]+[3,16])),0,.45,(0,0,0),1)
    cv2.circle(im,tuple(map(int,P([FTH[:2]])[0])),int(FTH[2]*3),(220,110,160),-1); cv2.imwrite("/tmp/fp.png",im); print("walkable",round(paths.area))
