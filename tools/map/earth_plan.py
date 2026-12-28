"""The plan for Element Earth, second version: Noah's sketch board, draft 2, and his changes from Dec 27. Sketch board meters: x right, y down."""
import math, os, numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPoint, box as sbox
from shapely.ops import unary_union
import shapely.affinity as aff
from props import curve
PC=Polygon; sc=lambda *p,n=10:LineString(curve(list(p),False,n)); cv=lambda *p,n=8:PC(curve(list(p),n=n)); WL=-1.2; U=unary_union
ell=lambda x,y,a,b,rot=0:aff.rotate(aff.scale(Point(x,y).buffer(1,24),a,b),rot)
OX=60   # how far Omni Stonegate moved east: the woods and the road between it and the park are part of this picture now
VIEW=(374,92,1090+OX,776); G0=(344,70,1120+OX,806); CX,FX,FY=735,735,512
def off(l,d):   # the line moved d meters to its right (screen right when walking along it)
    q=l.parallel_offset(abs(d),"right" if d<0 else "left"); q=q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length); return q
# ── main walkways: they swing wide around Liberty Square now, so Great North and Fiesta Plaza both have real room
RI,RO=66,79; RINGP=Point(FX,FY).buffer(RO,64).difference(Point(FX,FY).buffer(RI,64)); SY=211
WW=sc((664,474),(659,440),(656,405),(655,362),(653,334),(641,308),(616,289),(590,274),(574,252),(573,229),(583,215),(600,SY),(618,SY)); EW=sc((806,474),(812,440),(814,400),(815,362),(817,334),(829,308),(854,289),(880,274),(896,252),(897,229),(887,215),(870,SY),(852,SY))
west,east=WW.buffer(6.2),EW.buffer(6.2)
street=sbox(612,205,858,222.4); ave=sbox(724.5,215,745.5,306); capw=sbox(730.4,198,739.6,206); WGL=sc((573,227),(568.5,216),(564.5,204),(562,190),(556,170),(549,146),(544,112),(543,90)); FGL=sc((897,227),(901.5,216),(905.5,204),(908,190),(914,170),(921,146),(926,112),(927,90)); wgate,fgate=U([WGL.buffer(5.6),sc((563.6,199),(562,190),(556,170),(549.6,146),(545.6,112),(543,90),(541,70)).buffer(9.2),sc((576,268),(574,252),(572.6,238),(570.6,222),(565,204),(562.4,192)).buffer(8.6)]).buffer(6).buffer(-6),FGL.buffer(5.6)   # straight on from the tram crossing, so the walkway into Liberty Square is its own turn
LK1,LK2=sc((655,352),(661.5,341),(669,328.5),(678,317),(690,311)),sc((815,352),(808.5,341),(801,328.5),(792,317),(780,311)); npl=sbox(684,302,786,319).buffer(-4).buffer(4); links=U([LK1.buffer(5.2),LK2.buffer(5.2)])   # they leave the big walkways at an angle, so you walk straight through the arches
# ── the park tram: one track on the ground that circles the park, beside the walkways and behind the lands
TR0=sc((420,223),(450,220),(500,219.4),(540,224),(574,229),(598,226),(616,219.5),(634,217.7),(660,217.7)); TR1=LineString([(660,217.7),(810,217.7)])
TR2=sc((810,217.7),(836,217.7),(854,219.5),(872,226),(896,229),(920,227.4),(960,222),(1010,214),(1050,218),(1074,238),(1081,276),(1081,330)); TR2b=LineString([(1081,330),(1081,420)]); TR2c=sc((1081,420),(1081,520),(1072,584),(1034,620),(970,630),(904,613),(850,598.5),(826,597.4),(800,597.4))
TR3=LineString([(800,597.4),(622,597.4)]); TR4=sc((622,597.4),(604,598.6),(584,607),(566,624),(546,637),(526,640),(516,640)); TR5=LineString([(516,640),(474,640)]); TR6=sc((474,640),(440,644),(412,636),(400,612),(398,585),(397,520),(396,462),(389,430),(383,392),(381,330),(384,272),(396,238),(420,223))
TRL=LineString(sum([list(q.coords)[(1 if k else 0):] for k,q in enumerate((TR0,TR1,TR2,TR2b,TR2c,TR3,TR4,TR5,TR6))],[])); TRW=2.5; tramw=TRL.buffer(TRW)
STA={"main":(641,602.6,32,0),"liberty":(664,223.4,36,0),"tundra":(495,645.2,34,0),"wonder":(1075.6,378,30,90)}   # x, y of the platform, length, turn
XING=[(735,597.4,30,0),(735,217.7,21,0),(572.2,229,17.4,-1),(896.6,229,12.4,1)]   # where the track crosses a walkway: x, y, how wide the walkway is, turn
plat=U([sbox(623,599.9,720,605.2),sbox(643,220.2,686,226.4),sbox(476,642.5,514,648.6),sbox(1070.6,360,1078.5,396)])
# ── the front: a long gate hall, and a plaza held by one smooth, curved ring of buildings
HALL=sbox(674,686,796,713); GLOBE=(735,654,6.2); globew=Point(GLOBE[:2]).buffer(19,40)
def rrect(x0,y0,x1,y1,r): return sbox(x0+r,y0+r,x1-r,y1-r).buffer(r,32)
RIN=rrect(661,626,809,702,34); ROUT=rrect(638,603.4,832,714,52); WAY=sbox(720,588,750,640); RINGB=ROUT.difference(RIN).difference(WAY).difference(sbox(672.6,680,797.4,740))   # inside edge, outside edge, and the buildings between them
STORE=sbox(752,606,806,632.6)
front=U([RIN.intersection(sbox(600,600,870,690)),WAY.difference(Point(FX,FY).buffer(RO)),sbox(672,680,798,716)]); tix=[sbox(680,722,712,728.4),sbox(758,722,790,728.4)]; outer=sbox(668,712,802,738.6); PLZ=RIN.intersection(sbox(600,600,870,686))
MR=sc((300,680),(470,680),(556,698),(636,738),(696,750),(735,750),(774,750),(834,738),(914,700),(1000,680),(1230,680)); mrs=[MR.parallel_offset(6.8,s) for s in ("left","right")]; roadband=MR.buffer(11.2)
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
pst=U([S1.buffer(9.4,cap_style=2),sbox(584,336,626,360),sbox(585,356,633,380),alley,sbox(515.6,324,522.4,340),sbox(473,350,493,374),ell(483,377,10.5,10.5),sc((483,386),(483,400)).buffer(4)]).buffer(-2).buffer(2).buffer(1.6).buffer(-1.6)
paths_g=U([ell(519,282,9,7).difference(ell(519,282,5.4,4)),sbox(517,262,521,326),sbox(494,280,566,284),sbox(506,298,532,327)])   # gravel walks in the tower garden
WLK=U([west,east]); links=links.difference(WLK); pst=pst.difference(WLK)
PORT=(483,393)
# ── Eldermore: out of the tunnel, down one curved village street, into the castle court. The castle curves all the way around the east end, and its back gate opens to Tundra Forest
ELS=sc((483,390),(483,400),(483,409),(488,422),(500,431),(518,436.5),(540,440),(560,445)); KEEP=sbox(586,430,636,448); GHALL=sbox(546,402,577,417)
CWALL=sc((549,464),(553,472),(562,477.6),(576,479),(590,479),(614,478),(632,472),(642,459),(644,446),(638,435)); CGATE=(582,479.4)
COURT=PC([(541,433),(546,420),(578,420),(585,432),(585,449),(637,450),(640,458),(631,469),(613,474.6),(590,475.6),(562,474),(552,466),(548,452),(541,447)]).buffer(-2).buffer(2)
elane=U([ELS.buffer(5.6),ell(491,423.6,11,8),COURT,sc((488,423),(477,426),(466,426)).buffer(3.6),sc((582,474),(581.8,482),(580.4,491)).buffer(4)])
HAGS=(458,425)
# ── Tundra Forest: winding trails around Mountain Ranger Rescue and right through it, a river from the waterfall, the mountain
MRR=sbox(524,501,568,527); tring=LineString(list(curve([(598,520),(588,545),(564,560),(532,561),(506,548),(494,522),(501,501),(521,491),(549,488.6),(580,496)],True,10))+[(598,520)])
trails=U([sbox(601,535.4,639,546).buffer(-2.4).buffer(2.4),sbox(600,528,610,544).buffer(-2).buffer(2),sc((590,543),(600,542),(610,542)).buffer(3.6),tring.buffer(4.2),sc((660,518),(640,519),(620,523),(598,520)).buffer(5),sc((506,548),(496,562),(494,578),(500,590)).buffer(4),sc((588,545),(598,556),(606,570)).buffer(4),sc((500,590),(512,606),(512,624),(508,641)).buffer(3.6),ell(502,592,12,7),sc((521,491),(534,496),(546,503)).buffer(2.6),sc((546,528),(552,542),(560,560)).buffer(3.2)])
MTN=ell(432,514,51,57); river=U([sc((468,552),(484,561),(500,570),(520,575),(544,574),(566,580),(584,585)).buffer(4.2),ell(466,551,10,7),ell(590,585,13,7.4)]); jeep=sc((568,508),(580,503),(588,512),(584,528),(574,536),(566,528),(562,522)); jeep2=sc((524,520),(514,524),(509,512),(514,500),(524,505))
TIMB=(612,575,34,20); OUTP=(630,535.6); CDST=sbox(472,600,502,611)
# ── Great North: the arena, the pancake lodge, and the lake with its boathouse
ARENA=sbox(452,134,536,184); MAPLE=sbox(603,228.6,650,249); BOAT=(620,272)
lake=U([ell(652,284,21,12.6),ell(638,278,12,9)]); brook=U([sc((662,276),(670,266),(682,260),(691,250),(690,240)).buffer(2.4),ell(690,238,6,4.4)])   # the brook that feeds the lake, under a footbridge
pondw=U([ell(424,190,17,10.5),ell(412,182,10,8),sc((414,180),(420,162),(412,142),(420,122),(414,104)).buffer(2.7)]); ponde=U([ell(603,176,11.5,9),sc((603,176),(594,156),(603,136),(594,116),(600,98)).buffer(2.5)]); GNW=U([lake,brook,pondw,ponde])
ICEP=U([sbox(450,184,556,212.6),PC([(548,184),(555,176),(564,202),(567,218.6),(548,212.6)])]).buffer(5).buffer(-5).buffer(-3).buffer(3)   # the big plaza in front of Icebound, wide open to the walkway
gnorth=U([sc((577,253),(592,254),(612,255),(640,255.6),(662,259),(676,270),(681,288),(678,304),(679,314)).buffer(4.4),sbox(600,248,654,262).buffer(-2).buffer(2),ICEP,sbox(612,262,630,268),sc((452,204),(443,205),(434,204)).buffer(2.6),ell(432,203,6,3.4)])
# ── Fiesta Plaza: a round dance floor, the big hacienda, a market street, and a garden side that leads to Liberty Square
FP=(1014,270,26,17); CASA=sbox(990,229,1038,250); MKT=sc((893,250),(905,256.5),(930,262.5),(960,266.5),(992,269)); FSL=sc((1012,284),(1005,296),(986,303.6),(956,305.4),(928,302.4),(906,294.6),(884,282))
fiesta=U([PC([(905.6,248.2),(911,249.2),(920,251.4),(930,253.4),(940,255.0),(951,256.2),(962,257.2),(972,257.8),(985,258),(985,263),(945,262),(905,257)]),ell(*FP),MKT.buffer(8.2),sbox(988,248,1040,262).buffer(-2).buffer(2),FSL.buffer(3.8),sc((950,305),(947,317),(938,329),(929,338)).buffer(4.2),sc((890,262),(868,260),(846,258),(818,263),(800,280),(793.6,302),(791,314)).buffer(4.6),ell(846,258,13,8)])
# ── Wonder Gardens: a rainbow loop around the carousel and the greenhouse, with Rainbow Run flying around the edge
CENT=LineString([(851,370),(866,369)]); CEXT=LineString([(897,388),(897,407)])   # ways in to the carousel
wring=LineString(list(curve([(848,392),(868,404),(897,409),(932,408),(966,402),(990,388),(996,368),(980,350),(950,341),(915,336),(885,339),(862,351),(849,370)],True,10))+[(848,392)])
wonder=U([wring.buffer(5),sc((818,402),(832,400),(850,394)).buffer(6),CENT.buffer(3.2),CEXT.buffer(2.8),sc((995,372),(1030,374),(1074,376)).buffer(3.4),ell(1004,398,12,9),sbox(920,384,970,398)]); CARO=(897,371,16.0); LOBE=(875.6,369,8.0); TEA=sbox(924,358,972,384); PETAL=(841,357); SPROUT=(1012,345); RRST=sbox(1008,392,1036,404)
wonder=U([wonder,sc((841,364.4),(845,369),(850,374)).buffer(3.6),ell(841,364.6,7,4),sc((1012,356),(1004,362),(994,368)).buffer(3.4),ell(1012,356.6,8,4.4)])
# every walkway stops cleanly where it meets a bigger one, and the corners flare out so people don't have to turn sharp
WLK=U([west,east]); big=U([WLK,RINGP,street,wgate,fgate]); links=links.difference(U([WLK,RINGP])).difference(npl); pst=pst.difference(WLK).difference(sbox(466,392,500,412)); gnorth=gnorth.difference(U([big,links,npl])); wonder=wonder.difference(big); fiesta=fiesta.difference(U([big,links,npl,wring.buffer(5)])); trails=trails.difference(big); elane=elane.difference(U([pst,trails]))
LD=dict(links=links,gnorth=gnorth,fiesta=fiesta,wonder=wonder,trails=trails,elane=elane); ALLP=U([big,npl,ave,pst,front]+list(LD.values())); NOFILL=U([tramw.buffer(1),GNW.buffer(.5),river.buffer(.5),ARENA,MAPLE,CASA,KEEP,GHALL,sbox(486,404,540,431),MRR,TEA,RRST])
for z_ in getattr(ALLP.buffer(5.5).buffer(-5.5).difference(ALLP),"geoms",[]):
    if not .4<z_.area<46: continue
    k_=max(LD,key=lambda k:z_.buffer(.25).intersection(LD[k]).area); LD[k_]=U([LD[k_],z_.buffer(.06).difference(NOFILL).difference(ALLP)]) if z_.buffer(.25).intersection(LD[k_]).area>.05 else LD[k_]
ok_=lambda q:U([z for z in getattr(U([q.buffer(-.7).buffer(.7),q.intersection(U([big,npl,pst,trails,wring.buffer(5)]).buffer(1.4)).buffer(-.12).buffer(.12)]).buffer(.05).buffer(-.05),"geoms",[q]) if z.area>2]); links,gnorth,fiesta,wonder,trails,elane=[ok_(LD[k]) for k in ("links","gnorth","fiesta","wonder","trails","elane")]
elane=max(getattr(elane,"geoms",[elane]),key=lambda z:z.area); lands2=U([gnorth,fiesta,wonder,trails,elane]); GW,GF=(546,126),(924,126)
paths=U([RINGP,west,east,street,ave,capw,wgate,fgate,npl,links,front,outer,patio,plat,lands2])
SPL=sbox(696,760.6,774,790)
# ── what part 1 of the map shows
P1=sbox(*VIEW)
if __name__=="__main__":
    import cv2
    X0,Y0,X1,Y1=340,84,1190,800; k=2; im=np.full((int((Y1-Y0)*k),int((X1-X0)*k),3),(80,130,95),np.uint8); f=lambda c:((np.array(c)-(X0,Y0))*k).astype(np.int32)
    def d(g,c):
        for q in getattr(g,"geoms",[g]):
            if q.geom_type=="Polygon" and not q.is_empty: t=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(t,[f(q.exterior.coords)],255); [cv2.fillPoly(t,[f(h.coords)],0) for h in q.interiors]; im[t>0]=c
    d(P1,(90,170,120)); d(garden,(120,200,140)); d(paths,(200,215,225)); d(roadband,(110,110,110)); d(pst,(150,170,185)); d(paths_g,(150,190,210)); d(tramw,(90,90,100)); d(plat,(60,140,220))
    for q,c in [(bldW,(250,250,250)),(bldC,(235,235,235)),(FLY,(160,150,130)),(LOW_,(200,170,150)),(Point(CIR[:2]).buffer(CIR[2]),(60,50,190)),(Point(FX,FY).buffer(45),(210,170,70)),(HALL,(120,160,90))]+[(t,(140,160,60)) for t in tix]: d(q,c)
    d(sbox(EIF[0]-12,EIF[1]-12,EIF[0]+12,EIF[1]+12),(90,110,130)); cv2.rectangle(im,tuple(f(VIEW[:2])),tuple(f(VIEW[2:])),(255,255,255),2)
    d(MTN,(120,130,130)); d(river,(200,150,60)); d(GNW,(200,150,60)); [d(q,(70,90,150)) for q in (ARENA,MAPLE,CASA,KEEP,GHALL,CWALL.buffer(1.4),TEA,MRR,CDST,RRST,sbox(TIMB[0]-17,TIMB[1]-10,TIMB[0]+17,TIMB[1]+10))]; d(Point(CARO[:2]).buffer(CARO[2]),(200,60,200)); d(RINGB,(140,160,60)); d(tramw,(90,90,100))
    cv2.imwrite("/tmp/plan.png",im)
