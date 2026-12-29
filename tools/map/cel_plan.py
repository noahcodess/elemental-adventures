"""The plan for Celestial Park, from Noah's board of December 28. Meters: x right, y down. On the resort map the park sits at +900, -500."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box as sbox, MultiPoint
from shapely.ops import unary_union
from shapely import affinity as aff
import fire_plan as _f
U,sc,cv,PC,ell=(getattr(_f,k) for k in ("U","sc","cv","PC","ell")); OXY=(900,-500)
VIEW=(-26,-74,440,408); G0=(-56,-104,470,440)
big=lambda q:max(getattr(q,"geoms",[q]),key=lambda z:z.area)
# ── walkways, exactly where the board has them
MAIN=sc((169,-30),(169,14),(167.6,54),(165.6,86),(168,122)); SOUTH=sc((170,186),(175.6,224),(171,254),(164,290),(168,320),(170,352))
PW=sc((131,151),(104,146),(84,132),(74,108),(80,84),(104,66),(134,57),(166,54)); PE=sc((209,147),(236,129),(262,112),(274,88),(262,64),(232,48.5),(196,45),(168,51))
HG=sc((336,38),(308,44),(286,60),(272,84)); WO=sc((86,134),(66,156),(50,186),(52,222),(74,256),(108,280),(140,291),(166,292)); EO=sc((262,112),(292,136),(312,170),(316,214),(302,258),(266,290),(222,301),(168,297)); INN=sc((138,180),(120,196),(118,222),(126,250),(140,268),(166,276))
OR=(170,154); ORR=27.0   # the Orrery Fountain and its pool
RWK=sc((296,140),(318,150),(331,174),(333,204),(324,234),(331,264),(337,296),(331,326),(334,347)); LPR=sc((-4,349),(40,347.5),(96,349.5),(150,348),(200,348),(260,350),(334,348))   # along the river, and along the lagoon
NODES=[((168,52),13.5,12.2),((83.5,133),11,10),((264.5,109),12.4,11.2),((166,294),13.6,12.2),((273,82),8.4,7.6),((59,71),18,16.4),((105,231),16.4,15)]
CRT=[(243.6,168.6),(268.4,168.6)]; COURT=sbox(231,150,281,187.4).buffer(-2).buffer(2)
ML=(242,243,55,38.6); MLE=ell(*ML); SL=(55,300,43,32.5); SLE=ell(*SL); GRL=sbox(71.6,152,112.6,206).buffer(-3).buffer(3)
MKT=(124,206,167,235); GFT=(52,16,122,50); GSV=(218,15,250,32); CAF=(253,22,290,50); RR1=(20,158,45,171); RR2=(222,312,259,326); PZ=(24,43,28); HGT=(326,39)
link=lambda w,*p:sc(*p).buffer(w)
paths=U([MAIN.buffer(8),SOUTH.buffer(6.8),PW.buffer(4.9),PE.buffer(4.9),HG.buffer(4.6),WO.buffer(4.8),EO.buffer(4.8),INN.buffer(3.4),RWK.buffer(2.7),LPR.buffer(3.4),Point(OR).buffer(42.5)]+[ell(*c,a,b) for c,a,b in NODES]+
 [ell(169,-17,43,20),sbox(122,-2,216,40).buffer(-4).buffer(4),sbox(58,48,132,60).buffer(-3).buffer(3),sbox(214,31,254,46),sbox(250,49,292,66).buffer(-4).buffer(4),sbox(140,338,200,357).buffer(-3).buffer(3),
  link(3.2,(76,84),(66,76)),PC([(286,30),(299,31.4),(301,37),(297,42),(286,44)]).buffer(1),PC([(6,58),(34,68),(46,72),(52,60),(48,50),(20,52)]).buffer(4).buffer(-1),sbox(121,234,170,245).buffer(-2).buffer(2),link(2.2,(118,232),(112,231)),link(2.6,(44,166),(56,168)),
  link(3,(209,163),(231,166)),link(3,(281,168),(312,172)),COURT.buffer(3.4),MLE.buffer(3).difference(MLE),link(2.8,(176,240),(188,242)),link(2.8,(296,247),(306,248)),link(2.8,(242,281),(244,299)),
  SLE.buffer(2.8).difference(SLE),link(2.8,(70,254),(72,272)),link(2.8,(96,305),(112,284)),link(2.8,(55,331),(55,346)),link(2.6,(216,300),(214,326),(216,346)),sbox(214,325,262,333),link(2.6,(262,330),(258,346)),link(2.4,(168,322),(214,328)),
  link(2.4,(112,178),(121,196)),link(2.4,(60,180),(73,180)),link(2.6,(217,47),(217,62)),link(2.4,(240,84),(268,88)),link(2.4,(280,92),(300,98)),link(2.4,(304,112),(306,140))]).buffer(1.4).buffer(-2.8).buffer(1.4)
# ── water
ECP=cv((97,85),(111,74),(131,72.5),(143,82),(145,100),(139,113),(127,124),(111,131),(98,124),(91,106),n=9)   # the pool the Eclipse stands in
LIL=cv((14,95),(32,88),(50,98),(57,113),(49,133),(30,143),(13,136),(6,114),n=9); STM=sc((92,109),(80,113),(68,111),(54,113)).buffer(2.9)   # a brook runs from it, under the walkway, into the lily pond
CAN=[big(MAIN.parallel_offset(12.4,s).intersection(sbox(140,66,200,107)).buffer(2.3)) for s in ("left","right")]
GEC=(217,81,26.5,20.5); CRES=ell(217,81,12.6,10.6).difference(ell(222.4,78.6,9.8,8.4)); RPL=sbox(263,319,321,341).buffer(-2).buffer(2); CPL=cv((294,10),(306,7),(313,14),(310,25),(300,29),(293,22),n=8)
SPL=(307,99,10.4)
def ribbon(l,ws,n=70):
    t=np.linspace(0,l.length,n); w=np.interp(t,np.linspace(0,l.length,len(ws)),ws); return U([l.interpolate(a).buffer(b,24) for a,b in zip(t,w)]).buffer(3).buffer(-3).simplify(.15)
RIVL=sc((374,378),(372,354),(383,325),(398,296),(389,265),(368,240),(371,208),(393,184),(391,157),(374,138)); RIV=ribbon(RIVL,(30,21,17,17.5,14.5,12.6,14,16.4,14,11.5))
_sh=[(-70,356),(-30,358),(10,355.4),(50,357.8),(100,356),(144,357.6),(200,357),(250,358.4),(300,356.4),(345,357),(420,359),(480,352)]; LAG=PC(sc(*_sh).coords[:]+[(480,460),(-70,460)]); SEA=U([LAG,RIV]).buffer(2).buffer(-2)
paths=paths.difference(U([ECP.buffer(1),LIL.buffer(1),CPL.buffer(1),RPL.buffer(1),RIV.buffer(2)]+[c.buffer(.8) for c in CAN])).union(STM.intersection(PW.buffer(4.9)))
paths=U([paths.difference(SEA.buffer(.6)),sbox(144,342,196,358)]); paths=U([PC(z.exterior,[h for h in z.interiors if PC(h).area>42]) for z in getattr(paths,"geoms",[paths]) if z.area>60])
# more fountains, in every open corner: x, y, size, kind
FTN=[(207,199,6.6,"dand"),(143,262.5,5.4,"tier"),(300,197,5.4,"tier"),(114,324,7.2,"star"),(147,-17,5.6,"tier"),(191,-17,5.6,"tier"),(233,69.5,0,""),(196,316,5.4,"dand"),(300,72,5.2,"star"),(207,117,5.0,"tier"),(110,259,4.6,"dand"),(77,229,4.8,"star"),(302,284,6.4,"star"),(15,267,4.8,"dand")]; FTN=[f for f in FTN if f[2]]
MET=[(20,200,7.4),(13,221,8.6),(25,242,7.0)]   # three pools that step down the west side
pools=[ECP,LIL,RPL,CPL]+CAN
# ── lawns cut into big squares, with sidewalks between them
def tiles(e,s,gap,rot):
    x0,y0,x1,y1=e.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; o=[]
    for i in range(-6,7):
        for j in range(-6,7): q=aff.rotate(sbox(cx+(i-.5)*s+gap/2,cy+(j-.5)*s+gap/2,cx+(i+.5)*s-gap/2,cy+(j+.5)*s-gap/2),rot,origin=(cx,cy)).intersection(e.buffer(-.4)); o+=[z for z in getattr(q,"geoms",[q]) if z.area>26]
    return [z.buffer(-1.3).buffer(1.3) for z in o if not z.buffer(-1.3).is_empty]
MLT=tiles(MLE,18.6,2.5,-14)
def fan(e,c,r0,dr,gap):
    o=[]
    for k in range(6):
        a,b=r0+k*dr,r0+(k+1)*dr-gap; m=(a+b)/2; n=max(3,round(math.pi*m/19)); 
        for i in range(n):
            g=gap/2/m; t0,t1=math.pi+math.pi*i/n+g,math.pi+math.pi*(i+1)/n-g; T=np.linspace(t0,t1,12); q=PC([(c[0]+b*math.cos(t),c[1]+b*math.sin(t)) for t in T]+[(c[0]+a*math.cos(t),c[1]+a*math.sin(t)) for t in T[::-1]]).intersection(e.buffer(-.4)); o+=[z.buffer(-1.2).buffer(1.2) for z in getattr(q,"geoms",[q]) if z.area>30]
    return [z for z in o if not z.is_empty]
SLT=fan(SLE,(55,344),12,18.4,2.4); GRT=tiles(GRL,13.4,2.3,0)
walks=U([MLE.difference(U(MLT)),SLE.difference(U(SLT)),GRL.difference(U(GRT))])
PARK=cv((-6,20),(30,4),(120,-34),(218,-34),(300,-2),(346,14),(352,70),(356,120),(352,200),(350,280),(356,356),(170,366),(-6,360),(-10,200),n=10)   # where the gardens are; past it the woods begin
GARD=U([PARK,RIV.buffer(17)]).buffer(24).buffer(-24)
CORE=U([sbox(-8,-30,430,352),sbox(2,340,356,372)])
if __name__=="__main__":
    import cv2,json; k=2.6; f=lambda p:[int((p[0]-VIEW[0])*k),int((p[1]-VIEW[1])*k)]; im=np.full((int((VIEW[3]-VIEW[1])*k),int((VIEW[2]-VIEW[0])*k),3),(90,140,80),np.uint8)
    def fl(q,c):
        for z in getattr(q,"geoms",[q]):
            if z.geom_type=="Polygon": m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([f(p) for p in z.exterior.coords])],255); [cv2.fillPoly(m,[np.int32([f(p) for p in h.coords])],0) for h in z.interiors]; im[m>0]=c
    fl(GARD,(110,190,130)); fl(paths,(215,225,230)); fl(walks,(200,215,220)); [fl(t,(90,210,110)) for t in MLT+SLT+GRT]; fl(SEA,(200,120,40)); [fl(p,(210,130,30)) for p in pools]; fl(STM.difference(PW.buffer(4.9)),(210,130,30)); fl(Point(OR).buffer(ORR),(210,130,30)); fl(CRES,(210,130,30)); fl(COURT,(150,80,60)); fl(ell(SPL[0],SPL[1],SPL[2],SPL[2]),(230,200,150))
    for b in (MKT,GFT,GSV,CAF,RR1,RR2): cv2.rectangle(im,tuple(f(b[:2])),tuple(f(b[2:])),(70,70,230),2)
    cv2.imwrite("/tmp/cplan.png",im); print("paths",round(paths.area),"lawn tiles",len(MLT),len(SLT),len(GRT),[round(t.area) for t in MLT][:8])
