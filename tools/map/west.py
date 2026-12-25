"""The west side of the resort in one scene: Ironworks Factory Resort above the lagoon, Azure Palms Resort below it."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
import shapely.affinity as aff
from steam import *; import steam, props
from azure import *; from west_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "w1"
R=random.Random(7); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]
g=Ground(*G0,k=K,seed=8); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
def bond(w,h,v=60):
    def d(L,f): x0,y0,x1,y1=BB; [dr(L,f,[(x0,y),(x1,y)],v) for y in np.arange(y0,y1,h)]; [dr(L,f,[(x+(i%2)*w/2,y),(x+(i%2)*w/2,y+h)],v) for i,y in enumerate(np.arange(y0,y1,h)) for x in np.arange(x0,x1,w)]
    return d
def slant(s,v=52):
    def d(L,f): x0,y0,x1,y1=BB; h=y1-y0; [dr(L,f,[(x,y0),(x+h,y1)],v) for x in np.arange(x0-h,x1,s)]; [dr(L,f,[(x,y0),(x-h,y1)],v) for x in np.arange(x0,x1+h,s)]
    return d
def boards(s=1.1,v=88): return lambda L,f:[dr(L,f,[(BB[0],y),(BB[2],y)],v) for y in np.arange(BB[1],BB[3],s)]
def grid(s,v=40): return lambda L,f:[dr(L,f,[(BB[0],y),(BB[2],y)],v) for y in np.arange(BB[1],BB[3],s)]+[dr(L,f,[(x,BB[1]),(x,BB[3])],v) for x in np.arange(BB[0],BB[2],s)]
def polys(q): return [q] if q.geom_type=="Polygon" else [z for z in getattr(q,"geoms",[]) if z.geom_type=="Polygon"]
def lay(q,cols,lines=None,rim="#b3a48f",**k):
    global BB
    for z in polys(q):
        if z.area>.5: BB=[math.floor(v/12)*12 for v in z.bounds[:2]]+[z.bounds[2]+2,z.bounds[3]+2]; g.lay(z,cols,(14,4),edge=.16,rim=rim,lines=lines,shadow=.25,**k)
plats=[p for p,h in PLAT]; platu=unary_union(plats); dry=lambda q:q.difference(water.buffer(2.6)).difference(rd.buffer(.4)); B4=lambda *p:cv(*p,n=6)
W=unary_union([wingP,hall]); S0=lambda x,y,w,d:sbox(x-w/2,y-d/2,x+w/2,y+d/2)
# ═════════ ground: Ironworks
arrive=dry(unary_union([IL.buffer(28.5),hall.buffer(5),sbox(-122,-392,-96,-362),cv((-104,-390),(-84,-381),(-62,-379),(-48,-376),(-47,-364),(-56,-360.5),(-72,-360.5),(-84,-364),(-98,-366))]).difference(wingP.buffer(-1))); court=dry(sbox(-146.5,-290,-108,-191)).intersection(sbox(-146.5,-290,-104,-191)); quay=dry(cv((-116,-290),(-104,-292),(-99,-284),(-80,-248),(-58,-222),(-50,-196),(-64,-191.5),(-104,-191.5),(-116,-240)))
deckE=east.buffer(-3).difference(water.buffer(3)); deckS=south.buffer(-2.6); front_=dry(cv((-150,-172),(-100,-170),(-58,-172),(-56,-141),(-96,-139),(-140,-132),(-164,-140)))
walkI=unary_union([LineString([(BV+12.5,-498.4),(-130,-498.4)]).buffer(1.6),LineString([(-114,-498.4),(-34,-498.4)]).buffer(1.6),LineString([(-190.5,-496),(-190.5,-259)]).buffer(1.8),LineString([(-190.5,-243),(-190.5,-150)]).buffer(1.8),sc((-190.5,-150),(-176,-140),(-156,-137)).buffer(1.8),LineString([(-190,-398),(-170,-398)]).buffer(3),LineString([(-113.6,-342),(-113.6,-292)]).buffer(1.6),LineString([(-46,-498),(-46,-470),(-41,-462)]).buffer(1.8),sc((74,-402),(80.5,-350),(78.5,-290),(77,-244)).buffer(1.2)]).difference(water.buffer(2)).difference(rd)
# ═════════ ground: Azure Palms
azpave=unary_union([S0(x,y,w,d) for _,x,y,w,d,*_r in AZ]); bar_S=16
infL=INF.buffer(5.2,cap_style=1).intersection(INF.buffer(40,single_sided=True).union(INF.buffer(-40,single_sided=True)))
infN=INF.parallel_offset(4.6,"left"); infS=INF.parallel_offset(5.4,"right"); infN=infN if infN.centroid.y<INF.centroid.y else infS; infS=INF.parallel_offset(5.4,"right") if infN.equals(INF.parallel_offset(4.6,"left")) else INF.parallel_offset(5.4,"left")
poolN=infN.buffer(4.3); poolS=infS.buffer(5); terr=unary_union([INF.buffer(13),infS.buffer(12)]).buffer(4).buffer(-4)
deckP=unary_union([APOOL.buffer(6.4),UPOOL.buffer(5),cv((-262,26),(-240,22),(-130,24),(-92,34),(-92,40),(-130,36),(-240,33),(-262,38))]).buffer(5).buffer(-5)
pathsA=unary_union([sc((-268,44),(-262,60),(-262,84),(-255,100)).buffer(2.4),sc((-250,118),(-251,126),(-246,134)).buffer(2.2),sc((-108,70),(-96,76),(-86,74)).buffer(2.4),sc((-126,90),(-117,110),(-119,134)).buffer(2.4),sc((-166,98),(-174,116),(-180,132)).buffer(2.2),sc((-100,34),(-92,56),(-90,96),(-93,128),(-110,139)).buffer(2.2),sc((-270,60),(-292,74),(-306,96),(-306,120)).buffer(2.2),sc((-306,120),(-298,133),(-272,139)).buffer(2.2),
 sc((-340,-20),(-300,-17),(-240,-15),(-180,-15),(-110,-16),(-52,-17)).buffer(2.6),LineString([(-198,-16),(-198,-34)]).buffer(2.6),sc((-52,-17),(-40,-24),(-26,-29),(-22,-42)).buffer(2.6),sc((-24,-30),(-10,-17),(6,-6)).buffer(2.2),LineString([(-306,-16),(-306,12)]).buffer(2.4),sc((-52,-17),(-50,20),(-51,66),(-50,120),(-52,182)).buffer(1.8),sc((-322,58),(-330,78),(-330,94)).buffer(2.2)]+[q.buffer(2.5) for q in JW]).difference(rd.buffer(.4)); linkL=sbox(95.5,57.4,130,62.6)
arrA=unary_union([AL.buffer(27),sbox(-335,14,-300,62)]).buffer(6).buffer(-6).difference(rd.buffer(.4)); spaP=cv((-362,92),(-300,90),(-300,146),(-330,150),(-362,146)); stage=cv((-374,-36),(-346,-36),(-344,-8),(-372,-6)); gz=Point(-106,118).buffer(9)
walkA=unary_union([LineString([(BV+12.5,181.8),(20,181.8)]).buffer(1.6),LineString([(BV+13.6,-330),(BV+13.6,30)]).buffer(1.6),LineString([(BV+13.6,50),(BV+13.6,182)]).buffer(1.6),LineString([(BV+13.6,-496),(BV+13.6,-346)]).buffer(1.6),LineString([(BV+13.6,198),(BV+13.6,300)]).buffer(1.6)]).difference(rd.buffer(.2))
for blob in (water.buffer(9),arrive.buffer(9),front_.buffer(8),W.buffer(9),platu.buffer(4),azpave.buffer(12),deckP.buffer(14),terr.buffer(9),arrA.buffer(8)): g.tint(blob,"#6a9440",.35,3)
rockz=unary_union([p.buffer(1.4).difference(p.buffer(-2.6)) for p in plats]+[water.buffer(3.2).difference(water).intersection(canal.buffer(8))]).difference(rd.buffer(1)); g.lay(rockz,("#6d5c4b","#8c7965","#a8947d"),(5,1.6),edge=.25,shadow=.4)
lay(walkI,("#c3b7a4","#d5cab8"),bond(2.4,1.2,40)); lay(walkA,("#d3cab8","#e4dccb"),bond(2.4,1.2,40)); lay(arrive,("#a3664a","#b87a5b","#c98d6d"),slant(2,54)); lay(court,("#8c8378","#a19788","#b3a998"),bond(3,1.5,64)); lay(quay,("#9a7450","#b08a62","#c09b73"),boards()); lay(front_,("#c9b99c","#dccdb2","#e8dbc3"),bond(3.4,1.7,44)); lay(deckE,("#c7a383","#d8b797","#e4c8aa"),slant(2.6,40)); lay(deckS,("#9d6a4e","#b27f60","#c49374"),bond(2.6,1.3,58))
WS=("#ddd0b8","#eae0cc","#f3ebda"); beach=beach.difference(water.buffer(-1)); g.lay(beach,("#e2c994","#edd9ab","#f5e6c2"),(16,3),edge=.05,shadow=0); lay(pathsA,WS,grid(1.8,34),rim="#c9bb9f"); lay(arrA,("#cdbb9c","#ddccaf","#e8dac0"),slant(2.8,40),rim="#bfae90"); lay(spaP,WS,grid(2.6,34),rim="#c9bb9f"); lay(stage,("#b98a5a","#c99c6c"),boards(1.2,70),rim="#8a6238"); lay(deckP,WS,grid(2.6,30),rim="#cabda2"); lay(gz,WS,grid(2,34),rim="#c9bb9f"); lay(linkL,WS,grid(1.8,34),rim="#c9bb9f")
def inlay(x,y,r,c1,c2,n=14,t=0):
    o=[]
    for i in range(n):
        a=i/n*6.283+t; d=6.283/n
        for k,q in ((-.3,.86),(-.2,1),(.2,1),(.3,.86)): o.append((x+r*q*math.cos(a+k*d),y+r*q*math.sin(a+k*d)))
    G=PC(o).difference(Point(x,y).buffer(r*.6)); sp=unary_union([LineString([(x,y),(x+r*.7*math.cos(i*1.047+t),y+r*.7*math.sin(i*1.047+t))]).buffer(r*.07) for i in range(6)]+[Point(x,y).buffer(r*.2)]); g.lay(G.union(sp),(c1,c2),edge=.1,shadow=0)
for a in ((-118,-216,6,14,.1),(-96,-153,9,16,0),(-80,-158.6,6,12,.13),(-113,-158,7,14,.2),(-46,-272,8,14,0),(-32,-262,5.4,11,.1),(-52,-284,5,11,.2),(46,-184,10,16,0),(32,-194,5.4,11,.1),(60,-193,5,11,.2),(34,-172,4.6,10,0),(-14,-388,0.1,8,0)): inlay(a[0],a[1],a[2],"#5a4a3c","#6b5847",a[3],a[4]) if a[2]>1 else None
bedsI=[B4((26,-396),(44,-398),(40,-391),(25,-388)),B4((-17,-344),(-10,-346),(-9,-330),(-16,-326)),B4((46,-286),(54,-292),(54,-276),(44,-274)),B4((-17,-284),(-6,-280),(0,-274),(-14,-272)),B4((-66,-284),(-58,-290),(-55,-276),(-62,-270)),B4((24,-254),(40,-250),(38,-243),(24,-243)),B4((52,-250),(68,-250),(68,-243),(54,-243)),B4((-145,-288),(-131,-289),(-131,-266),(-144,-258)),B4((-145,-238),(-130,-238),(-131,-231),(-144,-231)),
 B4((-146,-170),(-130,-168),(-132,-160),(-148,-160)),B4((-76,-170),(-60,-170),(-62,-162),(-74,-163)),B4((-154,-147),(-136,-143),(-124,-141),(-128,-135),(-150,-136)),B4((-82,-148),(-62,-149),(-60,-142),(-80,-141)),B4((-18,-172),(-4,-171),(-4,-162),(-16,-160)),B4((60,-180),(70,-180),(69,-166),(62,-164)),B4((20,-206),(34,-208),(32,-201),(20,-200)),B4((-104,-274),(-99,-276),(-100,-266),(-104,-264)),B4((-102,-219),(-88,-219),(-90,-213),(-102,-212)),B4((-76,-206),(-64,-204),(-66,-198),(-78,-199)),B4((-10,-168),(8,-170),(6,-161),(-8,-160)),B4((14,-168),(30,-168),(28,-161),(14,-161))]
bedsA=[AL.buffer(8),B4((-374,-34),(-377,-22),(-374,-10),(-372,-22))]; bedsI=[q.difference(rd.buffer(1.5)).difference(water.buffer(3)).difference(W.buffer(1.5)) for q in bedsI]; bedsI=[z for q in bedsI for z in polys(q) if z.area>12]+[IL.buffer(8.6)]
for q in bedsI: g.lay(q,("#6f9f45","#8bb95a"),edge=.2,rim="#6b4a35",shadow=.3)
for q in bedsA: g.lay(q,("#5f9440","#7fb355"),edge=.2,rim="#efe6d2",shadow=.3)
# the tropical garden fills everything between the wings, the pools and the paths
bodyA=unary_union([sbox(-309,14,-50,172).difference(sbox(-400,60,-300,200)),cv((-306,120),(-290,96),(-262,90),(-80,90),(-60,120),(-60,176),(-300,178)),cv((-372,70),(-300,66),(-288,90),(-288,178),(-372,176)),cv((-376,-38),(-330,-20),(-306,-12),(-306,10),(-376,16)),sbox(-306,-14,-50,-7),sbox(-372,152,-50,179),sbox(-74,-8,-55,24),sbox(JX0,-14,JX1,176),cv((-62,-22),(-50,-30),(-34,-38),(-30,-20),(-44,-12))])
jung=unary_union([sbox(-372,157,-52,179),sbox(JX0,-14,JX1,176)])
gard=bodyA.difference(unary_union([azpave.buffer(1),deckP,pathsA,terr,arrA.buffer(.5),spaP,stage,gz,rd.buffer(2),beach.buffer(1),walkA.buffer(.5)])).buffer(-.6)
for q in polys(gard):
    if q.area>8: g.lay(q,("#4f8436","#669f45","#7fb455"),(9,3),edge=.18,rim="#efe6d2",shadow=.3)
# ═════════ roads
W_="#f1f1ec"; Y_="#edc95c"; g.lay(rd,("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd"); g.lay(lotp,("#767a80","#868a8f"),(22,4),edge=.08,rim="#d6d3c8")
for q in med: g.lay(q,("#6f9f45","#8bb95a"),edge=.2,rim="#e2dfd4",shadow=.2)
jx=unary_union([sbox(BV-16,y-9,BV+17,y+9) for y in (-505,-338,40,190)]+[Point(-122,-505).buffer(9),Point(-279.5,-505).buffer(8),Point(70,190).buffer(.1),IL.buffer(21),AL.buffer(20),Point(-122,-444).buffer(4),Point(26,190).buffer(0.1),lotp.buffer(3)])
def stripe(l,c,w,dash=None,cut=jx):
    q=l.difference(cut) if cut is not None else l
    for z in ([q] if q.geom_type=="LineString" else q.geoms):
        if z.length>2: g.line(list(z.coords),c,w,dash)
def par(l,d): q=l.parallel_offset(abs(d),"left" if d>0 else "right"); return q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length)
for l in (bvW,bvE): stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
for l,w in roads2: [stripe(par(l,d),Y_,.18) for d in (-.26,.26)]
for r_,ax in ((IL,20),(AL,19)): e=r_.buffer(15.2 if ax==20 else 14.4).exterior; stripe(LineString(e.coords),W_,.2,(2.4,2.6),None)
def arrow(x,y,a,s=1.0):
    t=math.radians(a); u=(math.cos(t),math.sin(t)); n=(-u[1],u[0]); P=lambda f,k:(x+u[0]*f*s+n[0]*k*s,y+u[1]*f*s+n[1]*k*s); g.line([P(-2,0),P(1.2,0)],W_,.3*s); g.line([P(.7,-.85),P(2,0),P(.7,.85)],W_,.34*s)
for y in range(-540,215,62):
    if all(abs(y-q)>16 for q in (-505,-338,40,190)): arrow(BV-8.8,y,90); arrow(BV-4.8,y,90); arrow(BV+4.8,y+8,-90); arrow(BV+8.8,y+8,-90)
for a in ((-340,-502.5,0),(-230,-507.5,180),(-90,-502.5,0),(-70,-507.5,180),(-124.6,-486,90),(-119.4,-458,-90),(-139.6,-410,90),(-135.6,-380,90),(-104.4,-380,-90),(-108.4,-410,-90),(-124.4,-322,90),(-119.6,-316,-90),(-172,-248.6,180),(-168,-253.4,0),(-281.7,-480,90),(-277.3,-480,-90),(-374,-335.8,0),(-374,-340.2,180),(67.8,186,90),(72.2,186,-90),(-383,42.6,0),(-383,37.4,180),(-346,56.6,0),(-340,23.4,180),(-318.4,42,-90),(-250,192.5,0),(-220,187.5,180),(-60,192.5,0),(-40,187.5,180)): arrow(*a)
def zebra(x,y,L,ax):   # ax: the way people walk
    for i in range(4): o=-1.45+i*.96; g.line([(x-L/2,y+o),(x+L/2,y+o)] if ax=="x" else [(x+o,y-L/2),(x+o,y+L/2)],W_,.5)
for a in ((-122,-498.4,9.4,"x"),(-279.5,-498.4,8,"x"),(-190.5,-251,8.4,"y"),(-139,-351,7,"x"),(BV+13.6,-505,9,"y"),(BV+13.6,-338,8,"y"),(BV+13.6,40,9.4,"y"),(BV+13.6,190,9,"y"),(-122,-296,0.1,"x")): zebra(*a) if a[2]>1 else None
for a in ([(BV+12,-510),(BV+12,-505)],[(BV+12,-342),(BV+12,-338)],[(BV+12,35),(BV+12,40)],[(BV+12,185),(BV+12,190)],[(-122,-500),(-117,-500)],[(-279.5,-500.4),(-275.5,-500.4)]): g.line(a,W_,.5)
def word(t,x,y,h,rot=0):
    s=h*g.k/22; (w,hh),_b=cv2.getTextSize(t,cv2.FONT_HERSHEY_DUPLEX,s,2); q=int(max(w,hh)*.6)+8; m=np.zeros((2*q,2*q),np.uint8); cv2.putText(m,t,(q-w//2,q+hh//2),cv2.FONT_HERSHEY_DUPLEX,s,255,max(1,int(g.k*.28)),cv2.LINE_AA); m=cv2.warpAffine(m,cv2.getRotationMatrix2D((q,q),rot,1),(2*q,2*q)); X,Y=int((x-g.o[0])*g.k),int((y-g.o[1])*g.k); v=g.im[Y-q:Y+q,X-q:X+q]; a=(m/np.float32(255))[...,None]; v[:]=v*(1-a)+np.array([241,241,236],np.float32)*a
word("BUS",-139.8,-428,2.2,90); word("PICKUP",-104.2,-424,2.2,-90); word("BUS",-331,56.4,2.2); word("PICKUP",-355,23.4,2.2)
for y in (-402,-385,-368): g.line([(-138.4,y-6),(-138.4,y+6),(-142.4,y+6)],Y_,.22); g.line([(-138.4,y-6),(-142.4,y-6)],Y_,.22)
for x in (-352,-341): g.line([(x-5.4,54.6),(x+5.4,54.6),(x+5.4,58.8)],Y_,.22); g.line([(x-5.4,54.6),(x-5.4,58.8)],Y_,.22)
STALL=[]; GREEN=[]; SPINE=[]
def lot(l,mids,blue):
    a,b,c,d=l.bounds; y=b+8
    while y<d-5:
        n=int((c-a)//44); ends=[a+3.4,c-7.4]+[a+3.4+(c-7.4-a-3.4)*i/n for i in range(1,n)]; ends=[u for u in ends if all(abs(u+2-m)>8 for m in mids)]
        for u in ends: q=sbox(u,y-4.4,u+4,y+4.4).buffer(-1.4).buffer(1.4); GREEN.append(q); g.lay(q,("#77a848","#90bd5c"),edge=.2,rim="#e2dfd4",shadow=.2)
        x=a+8.2
        while x<c-8.6:
            if any(abs(x+1.45-m)<3.4 for m in mids) or any(u-2.6<x<u+3.9 for u in ends): x+=1.45; continue
            for s in (-1,1):
                bl=blue(x,y,s); STALL.append((x+1.45,y+s*2.45,bl))
                if bl: g.lay(sbox(x+.15,min(y,y+s*4.8),x+2.75,max(y,y+s*4.8)),("#3b78b8","#4a86c4"),edge=0,shadow=0)
            [g.line([(xx,y-4.8),(xx,y+4.8)],"#e9ebec",.2) for xx in (x,x+2.9)]; g.line([(x,y),(x+2.9,y)],"#e9ebec",.2); x+=2.9
        for m in mids:
            g.lay(sbox(m-1.6,y-5,m+1.6,y+5),("#cfcdc4","#dedcd3"),edge=.1,shadow=.1)
            if y+12<d: [g.line([(m-1.1+i*1.1,y+5.6),(m-1.1+i*1.1,y+11.8)],W_,.5) for i in range(3)]
        if y+12<d: [arrow(x,y+8.7,0 if int((y-b)/17.6)%2 else 180,.8) for x in range(int(a)+16,int(c)-10,34) if all(abs(x-m)>5 for m in mids)]
        y+=17.6
lot(lotW,(-279.5,),lambda x,y,s:x>-231 and -404<y<-366); lot(lotN,(19,),lambda x,y,s:x<-8 and y>-478); lot(lotA,(40,),lambda x,y,s:x<12 and 48<y<84)
g.water(water,wall="#8a7a58",wallh=0,deep=24); g.save("/tmp/gw"); print("ground",round(time.process_time())); g._im=None; del g.wet
# ═════════ ground in 3D
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics()
q=3; shp=(int((G0[3]-G0[1])*q),int((G0[2]-G0[0])*q))
def ras(p,q=3):
    m=np.zeros(shp,np.uint8); [cv2.fillPoly(m,[((np.array(z.exterior.coords)-(G0[0],G0[1]))*q).astype(np.int32)],255) for z in polys(p)]; [cv2.fillPoly(m,[((np.array(h.coords)-(G0[0],G0[1]))*q).astype(np.int32)],0) for z in polys(p) for h in z.interiors]; return m
Hm=np.zeros(shp,np.float32)
for p,h in PLAT: Hm=np.maximum(Hm,h*np.clip(cv2.distanceTransform(ras(p),cv2.DIST_L2,5)/q/1.7,0,1))
dw=cv2.distanceTransform(255-ras(water),cv2.DIST_L2,5)/q; nat=ras(unary_union([river,lagoon]).buffer(6).difference(canal.buffer(5)))>0; bch=ras(beach.buffer(4))>0; Hm=WL+(Hm-WL)*np.clip(dw/np.where(bch,9,np.where(nat,2.6,1.5)),0,1)
for c_ in CUTS: Hm=np.where(ras(c_)>0,np.minimum(Hm,WL-.6),Hm)
zat=lambda x,y,q=3:float(Hm[max(0,min(shp[0]-1,int((y-G0[1])*q))),max(0,min(shp[1]-1,int((x-G0[0])*q)))])
st=1.0; nx,ny=int((G0[2]-G0[0])/st)+1,int((G0[3]-G0[1])/st)+1; ix=np.clip((np.arange(nx)*st*q).astype(int),0,shp[1]-1); iy=np.clip((np.arange(ny)*st*q).astype(int),0,shp[0]-1); Z=Hm[np.ix_(iy,ix)]
gx,gy=np.meshgrid(G0[0]+np.arange(nx)*st,G0[1]+np.arange(ny)*st); V=np.stack([gx,-gy,Z],2).reshape(-1,3); i0=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)).ravel(); F=np.stack([i0,i0+nx,i0+nx+1,i0+1],1)
me=bpy.data.meshes.new("g"); me.from_pydata(V.tolist(),[],F.tolist()); uv=me.uv_layers.new(); vi=F.ravel(); UV=np.stack([(V[vi,0]-G0[0])/(G0[2]-G0[0]),1-(-V[vi,1]-G0[1])/(G0[3]-G0[1])],1).astype(np.float32); uv.data.foreach_set("uv",UV.ravel()); me.polygons.foreach_set("use_smooth",[True]*len(F))
o=bpy.data.objects.new("g",me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new("ground"); m.use_nodes=True; N=m.node_tree.nodes; KK=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load("/tmp/gw_col.jpg"); KK.new(t.outputs[0],b.inputs["Base Color"])
w=N.new("ShaderNodeTexImage"); w.image=bpy.data.images.load("/tmp/gw_wet.png"); w.image.colorspace_settings.name="Non-Color"; mp=N.new("ShaderNodeMapRange"); mp.inputs[3].default_value=.95; mp.inputs[4].default_value=.22; KK.new(w.outputs[0],mp.inputs[0]); KK.new(mp.outputs[0],b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value=.3; me.materials.append(m)
solid=[wingP,hall]
LG=lounger(); PB=parasolb(); TH=thatch(); UM=[umbrella(*c) for c in (("cop2","white"),("teal","white"),("navy","white"))]; UA=[umbrella(*c) for c in (("linen","linen2"),("azroof","linen2"))]
exec(open("west_iron.py").read()); exec(open("west_azure.py").read()); exec(open("west_plants.py").read())
json.dump(dict(view=VIEW),open(OUT+".json","w"))
# ═════════ render
sc_=bpy.context.scene; camera(*VIEW,PX,samples=SPP); bpy.data.lights["s"].energy=2.85; vl=sc_.view_layers[0]; vl.use_pass_z=True; vl.use_pass_normal=True; vl.use_pass_object_index=True; sc_.render.resolution_y=round(PX*5011/3545)
BD=os.environ.get("BORDER")
if BD: u0,v0,u1,v1=map(float,BD.split(",")); rr=sc_.render; rr.use_border=True; rr.use_crop_to_border=bool(os.environ.get('CROP')); rr.border_min_x,rr.border_max_x=max(0,(u0-VIEW[0])/VW),min(1,(u1-VIEW[0])/VW); rr.border_min_y,rr.border_max_y=max(0,1-(v1-VIEW[1])/VH),min(1,1-(v0-VIEW[1])/VH)
ims=sc_.render.image_settings
try: ims.media_type="MULTI_LAYER_IMAGE"
except Exception as ex: print("media",ex)
ims.file_format="OPEN_EXR_MULTILAYER"; ims.color_depth="16"; sc_.render.filepath=os.path.abspath(OUT)+".exr"; print("objects",len(bpy.data.objects)); NS=int(os.environ.get("STRIPS","0")); rr=sc_.render
if NS:   # a big picture needs less memory in strips: OUT_0.exr, OUT_1.exr ... each a little taller than it has to be, joined by strips.py
    rr.use_border=True; rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x=0,1; ry=rr.resolution_y; rows=[]
    for i in range(NS):
        a0,a1=max(0,round(ry*i/NS)-24),min(ry,round(ry*(i+1)/NS)+24); rows.append((a0,a1)); json.dump(rows,open(OUT+"_rows.json","w")); rr.border_min_y,rr.border_max_y=1-a1/ry,1-a0/ry; rr.filepath=os.path.abspath(OUT)+f"_{i}.exr"
        if os.path.exists(rr.filepath) and os.environ.get("KEEP"): continue
        t0=time.time(); bpy.ops.render.render(write_still=True); print("strip",i,round(time.time()-t0),"s",flush=True)
else: t0=time.time(); bpy.ops.render.render(write_still=True); print("render",round(time.time()-t0),"s")
