"""Lunar Dunes Resort: two rings of low buildings around the Crater Pool, the dunes to the south, two lobbies, the shared garage, and the main road."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
import shapely.affinity as aff
from dunes import *; from lunar_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "l1"; GN="gl"; PLAT=[]
R=random.Random(21); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]
g=Ground(*G0,k=K,seed=31); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
dry=lambda q:q.difference(water.buffer(3)).difference(rd.buffer(.4))
# ═════════ the desert floor, with soft edges into the Florida green around it
g.tint(camp.buffer(3),"#cdbb8d",.6,3); g.tint(camp,"#e3cda6",1,1.6)
def ripples(L,f):
    x0,y0,x1,y1=BB
    for i,y in enumerate(np.arange(y0-30,y1+30,3.4)): dr(L,f,[(x,y+2.6*math.sin(x*.045+i*.13)+1.3*math.sin(x*.11+i*.4)) for x in np.arange(x0,x1,3)],20 if i%4 else 32)
lay(camp.buffer(-1).difference(rd.buffer(1)),("#e0c79f","#ebd6b2","#f4e4c8"),ripples,rim="#e6d2ab")
# ═════════ paving
inner=PC(ringI.coords); SPUR=[]
for kd,l,wk in BL: p=l.interpolate(l.length/2); q=wk.interpolate(wk.project(p)); d=p.distance(q); SPUR.append(LineString([(p.x+(q.x-p.x)/d*8.6,p.y+(q.y-p.y)/d*8.6),(q.x,q.y)]))
deckC=unary_union([CRA.buffer(8),MOON.buffer(6)]+[Point(*t).buffer(6) for t in TUBS[:2]]).buffer(7).buffer(-7); deckP=unary_union([SP.buffer(7)]+[Point(*t).buffer(6) for t in TUBS[2:]]).buffer(6).buffer(-6); plaza1=unary_union([LP1.buffer(4.5),sbox(204,306,256,318)]).buffer(6).buffer(-6); plaza2=unary_union([LP2.buffer(5),sbox(116,-14,150,10).buffer(-3).buffer(3)]).buffer(5).buffer(-5)
apron=unary_union([q.buffer(2.3) for q in BP])
arcW=max((lambda q:list(q.geoms) if hasattr(q,"geoms") else [q])(ringW3.intersection(sbox(121,214,339,400))),key=lambda q:q.length)
P5=[(ringW,5),(arcW,5),(wkS[0],5),(wkS[1],5),(LineString([(230,286),(230,168)]),8),(LineString([(230,58),(230,-32)]),6),(LineString([(112,114),(204,114)]),5),(LineString([(256,114),(340,114)]),4),(LineString([(150,3),(207,69)]),5),(LineString([(300,17),(253,66)]),3.4),
 (sc((142,-32),(160,-36),(200,-36),(230,-31)),3.4),(LineString([(142,-30),(142,-46)]),5),(LineString([(112,302),(112,14)]),3),(LineString([(230,349),(230,374)]),6),(sc((162,341),(176,341),(196,346),(204,351)),4),(sc((298,341),(284,341),(264,346),(256,351)),4),(LineString([(162,400),(208,400)]),4),(LineString([(252,400),(298,400)]),4),
 (sc((121.5,250),(116,252),(112,254)),3),(LineString([(162,458),(298,458)]),3.4),(LineString([(230,440),(230,458)]),4),(sc((44,318.4),(104,319.4),(136,326),(150,334),(162,342)),3)]+[(l,3.4) for l in SPUR]+[(LineString([(88,319.4),(88,334)]),3.2),(sc((118,455),(128,459),(142,461.5),(164,458)),3.2)]
walks=dry(unary_union([l.buffer(w/2) for l,w in P5]).buffer(3).buffer(-3))
gwalk=unary_union([GW.buffer(1.5),LineString([(-5.5,66),(4,66)]).buffer(2.4),LineString([(-20,13),(-5.5,13)]).buffer(2.5),LineString([(-20,68),(-5.5,68)]).buffer(2.5),LineString([(-20,131),(-5.5,131)]).buffer(2.5),LineString([(-40,181.8),(20,181.8)]).buffer(1.6),LineString([(-36,211),(-36,217)]).buffer(1.6)]).difference(rd.buffer(.3))
beds=unary_union([court,between]).difference(unary_union([apron,bldU,rd.buffer(1)]))
CON=("#e6e2da","#f1eee8","#fbf9f4"); WS=("#ddd0b8","#eae0cc","#f3ebda")
lay(beds,("#e6d6b8","#efe2c9","#f7edda"),None,rim="#d8c5a0"); lay(apron.difference(rd),("#d9cfbd","#e6decf","#f0eadd"),grid(1.95,26),rim="#cbbfa8"); lay(walks.difference(unary_union([LP1,LP2])),CON,grid(2.5,26),rim="#c0b4a0"); lay(dry(unary_union([plaza1,plaza2])),CON,grid(3.2,30),rim="#c0b4a0"); lay(unary_union([deckC,deckP]),("#e0d0b4","#ecdfc8","#f6eddc"),slant(2.6,22),rim="#cdb890"); lay(gwalk.difference(sbox(-40,205,-32,216.2)),WS,grid(1.8,34),rim="#c9bb9f")
for l,w in P5[:4]:
    for s in (-1,1): q=par(l,s*(w/2-.45)); g.line(list(q.coords),"#c98f63",.2)
for q in (l1i.buffer(-1.4),t2i.buffer(-1),rbC.buffer(10)): g.lay(q,("#e0c79f","#efdcba"),edge=.15,rim="#efece4",shadow=.3)
# ═════════ roads and the lot below the infinity pool
g.lay(rd,("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd"); g.lay(lotp,("#767a80","#868a8f"),(22,4),edge=.08,rim="#d6d3c8")
for q in med: g.lay(q,("#7fa84f","#9bbf66"),edge=.2,rim="#e2dfd4",shadow=.2)
jx=unary_union([rbC.buffer(26),Point(70,310).buffer(9),Point(104,310).buffer(9),Point(104,60).buffer(8),Point(-60,190).buffer(8),T2.buffer(16),L1.buffer(21),lotp.buffer(3),sbox(-14,290,8,320),sbox(4,320,36,344),GAR,sbox(28.8,446,49,462),Point(70,318).buffer(6)]); [stripe(par(l,d),Y_,.18) for l in LLK for d in (-.26,.26)]; [stripe(LineString([(a,310),(b,310)]),Y_,.18) for a,b in ()]
for l in (mW,mE,sW,sE): stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
for l,w in roads2: [stripe(par(l,d),Y_,.18) for d in (-.26,.26)]
stripe(LineString(L1.buffer(11.8).exterior.coords),W_,.2,(2.4,2.6),None); stripe(LineString(rbC.buffer(16).exterior.coords),W_,.2,(2,2.4),None)
for a in ((-100,295.2,180),(-100,299.4,180),(-60,308.6,0),(-60,313,0),(11,350,90),(15.4,348,90),(24.6,366,-90),(29,370,-90),(11,446,90),(29,452,-90),(90,312.6,0),(88,307.4,180),(101.8,270,90),(106.2,260,-90),(101.8,150,90),(106.2,140,-90),(101.8,30,90),(106.2,34,-90),(67.8,270,90),(72.2,262,-90),(67.8,200,90),(72.2,204,-90),(-62,206,90),(-57.8,206,-90),(-40,187.5,180),(-20,192.5,0)): arrow(*a)
for a in ((104,20,7.4,"x"),(230,344.8,8.4,"y"),(26.8,336,7,"x"),(13.2,336,7,"x"),(-60,216,7,"x"),(-5.5,190,8.4,"y")): zebra(*a) if a[2]>1 else None
word("BUS",247,345.2,2.0)
for x in (208,220): g.line([(x-5.6,344.4),(x+5.6,344.4),(x+5.6,348.4)],Y_,.22); g.line([(x-5.6,344.4),(x-5.6,348.4)],Y_,.22)
lot(lotS,(-36,20),lambda x,y,s:y<228 and -52<x<-20); lot(LLOT,(88,),lambda x,y,s:y<345 and 74<x<102); arrow(67.8,326,90); arrow(72.2,326,-90); arrow(40,451.8,180,.9); arrow(42,456.2,0,.9); zebra(38,454,8.6,'y'); zebra(70,320.0,8.6,'x')
g.water(water,wall="#8a7a58",wallh=0,deep=24); g.save("/tmp/"+GN); print("ground",round(time.process_time())); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); space(); lunar2(); canal=Point(-999,-999).buffer(1); CUTS=[]
exec(open("common_terrain.py").read()); solid=[bldU.buffer(.6),LP1.buffer(1.5),LP2.buffer(1.5)]
# ═════════ the paired buildings
b=B(); ENT=[]
for kd,l,wk in BL: ENT.append(sandwing(b,l,wk,BW,HT,NF,None))
for (ex,ey),_ in ENT: solid.append(Point(ex,ey).buffer(5))
b.done("pairs")
# ═════════ two lobbies
b=B(); lagoon(b,142,-14.6); X,Y_c,r=LOBC   # the round lobby: a glass drum under a wide white disc with a skylight in the middle
b.cyl(r-1.4,0,6.4,"glassn2","shw",cx=X,cy=-Y_c,n=44)
for k in range(44): a=k*.1428; b.box(.22,.22,0,6.4,"shw",cx=X+(r-1.3)*math.cos(a),cy=-Y_c+(r-1.3)*math.sin(a)); (b.face([(X+(r-1.25)*math.cos(a+u),-Y_c+(r-1.25)*math.sin(a+u),z) for u,z in ((.02,.3),(.12,.3),(.12,6),(.02,6))],"warm2") if k%3==0 else None)
b.cyl(r+.4,6.4,7.6,"shw","shw",cx=X,cy=-Y_c,n=48,r1=r+3); ring(b,X,-Y_c,7.7,r+3,.32,"copr",n=48,m=6); b.dome(r+2.8,7.7,3.6,"shw",cx=X,cy=-Y_c,n=48,k=8); b.cyl(5.2,10.6,12,"shw","shw",cx=X,cy=-Y_c,n=32); b.dome(4.7,12,1.7,"glassl",cx=X,cy=-Y_c,n=28,k=5); ring(b,X,-Y_c,12.1,5,.24,"copr",n=32,m=5)
for k in range(12):
    a=k*.5236+.2618; P_=[(X+q*math.cos(a),-Y_c+q*math.sin(a),7.9+3.6*math.sqrt(max(0,1-(q/(r+2.8))**2))) for q in (6.6,8.4,10.2,12,13.8)]; wv=(.1,.62,.8,.62,.1); n_=(-math.sin(a),math.cos(a))
    for (p,w0),(q,w1) in zip(zip(P_,wv),zip(P_[1:],wv[1:])): b.face([(p[0]-n_[0]*w0,p[1]-n_[1]*w0,p[2]),(q[0]-n_[0]*w1,q[1]-n_[1]*w1,q[2]),(q[0]+n_[0]*w1,q[1]+n_[1]*w1,q[2]),(p[0]+n_[0]*w0,p[1]+n_[1]*w0,p[2])],"glassn2"); b.face([(p[0]-n_[0]*w0,p[1]-n_[1]*w0,p[2]),(q[0]-n_[0]*w1,q[1]-n_[1]*w1,q[2]),(q[0]+n_[0]*w1,q[1]+n_[1]*w1,q[2]),(p[0]+n_[0]*w0,p[1]+n_[1]*w0,p[2])][::-1],"glassn2")
def canopy(x,y,w,d,z,m,h=4.2):
    b.prism(rrect(w,d,min(w,d)/2-.05,x,-y,8),z+h,z+h+.5,"shw","shw"); b.prism(rrect(w-1.4,d-1.4,min(w,d)/2-.8,x,-y,8),z+h+.5,z+h+.6,m,m); [b.cyl(.2,z,z+h,"shw",cx=x+s*(w/2-d/2+.2),cy=-y+t*(d/2-1),n=6) for s in (-1,1) for t in (-1,1)]
def arch(x0,x1,y,hw,h):   # a thin white shell over the cars
    n=16; z=lambda t:4.6+h*math.sin(t*3.1416); f=lambda t:x0+(x1-x0)*t; hh=lambda t:hw*(1+.18*math.sin(t*3.1416))
    for i in range(n):
        a,c=i/n,(i+1)/n
        for s in (1,-1): b.face([(f(a),-y+s*hh(a),z(a)),(f(c),-y+s*hh(c),z(c)),(f(c),-y,z(c)+1),(f(a),-y,z(a)+1)][::s],"glassl" if i in (3,4,11,12) else "shw",True)
    for s in (-1,1): tube(b,[(f(t),-y+s*hh(t),z(t)) for t in [i/16 for i in range(17)]],.26,"copr",6)
    for x in (x0+1,x1-1): [b.cyl(.35,0,4.8,"shw",cx=x,cy=-y+s*(hw-.6),n=8) for s in (-1,1)]
arch(214,246,321,4.4,1.8); arch(111,128,-1,5,1.6); solid+=[sbox(212,315,248,326),sbox(109,-7,130,6)]; b.done("lobbies")
# ═════════ the garage: seven levels behind a screen of fins shaped like dunes, with a garden and solar shades on the roof
b=B(); gx0,gy0,gx1,gy1=GAR.bounds; GC=((gx0+gx1)/2,-(gy0+gy1)/2); GWd,GD_=gx1-gx0,gy1-gy0; GH_=21
for f in range(7): z=f*3; b.prism(rrect(GWd,GD_,12,*GC),z+2.3,z+3,"shw2","roofs"); b.prism(rrect(GWd-1.8,GD_-1.8,11,*GC),z,z+2.3,"dark","dark")
fin=PC([(x,-y) for x,y in rrect(GWd,GD_,12,*GC)]).buffer(.5)
for x,y,ux,uy in edge_pts(fin,1.25):
    if uy>.8: continue
    u=x*.075+y*.05; h1=GH_*(.40+.22*math.sin(u)+.1*math.sin(u*2.3+1)); h2=GH_*(.74+.2*math.sin(u*.8+2.2)+.08*math.sin(u*2)); ox,oy=uy,-ux
    for z0,z1,m,o in ((.2,h1,"shw",.75),(h1,min(GH_+.4,h2),"copr",.4)): b.face([(x-ux*.12,y-uy*.12,z0),(x+ox*o-ux*.12,y+oy*o-uy*.12,z0),(x+ox*o-ux*.12,y+oy*o-uy*.12,z1),(x-ux*.12,y-uy*.12,z1)],m); wall_at(b,x,y,ux,uy,1.08 if m=="shw" else .78,z0,z1,m,o)
b.rim(rrect(GWd,GD_,12,*GC),GH_,.7,1,"shw"); gr=rrect(9,96,4.4,*GC); b.prism(gr,GH_,GH_+1,"shw","greenw"); b.done("garage"); solid.append(GAR.buffer(1.4)); b=B(); GTOP=[]
for sx_ in (-1,1):
    for c_ in (14.5,32.5):
        X=GC[0]+sx_*c_
        for i in range(8):
            Y=GC[1]-58+i*16.6
            if (abs(Y-GC[1]-63)<16 and sx_*c_>20) or (abs(Y-GC[1]+63)<16 and sx_*c_<-20): continue
            for s in (-1,1): b.face([(X+s*.3,Y-7,GH_+3.5),(X+s*6.2,Y-7,GH_+4.5),(X+s*6.2,Y+7,GH_+4.5),(X+s*.3,Y+7,GH_+3.5)][::s],"pvn"); [b.face([(X+s*.3,Y+q-.12,GH_+3.56),(X+s*6.2,Y+q-.12,GH_+4.56),(X+s*6.2,Y+q+.12,GH_+4.56),(X+s*.3,Y+q+.12,GH_+3.56)][::s],"shw") for q in (-7,-3.5,0,3.5,7)]
            [stick(b,(X,Y+q,GH_),(X,Y+q,GH_+3.5),.2,"shw",5) for q in (-4,4)]
    for i in range(44):
        for s in (-1,1):
            X=GC[0]+sx_*23.5+s*2.5; Y=GC[1]-62+i*2.85
            if R.random()<.7: GTOP.append((X,-Y,1))
for X,Y in ((gx1-15,-gy0-15),(gx0+15,-gy1+15)):   # round ramps in two corners
    for q in range(3): b.cyl(12.5-q*3.4,GH_-.1,GH_+.5+q*.7,"shw","roofs" if q%2==0 else "shw",cx=X,cy=Y,n=36)
    b.cyl(4,GH_,GH_+3,"glassl","shw",cx=X,cy=Y,n=22); b.cyl(4.5,GH_+3,GH_+3.5,"copr","shw",cx=X,cy=Y,n=22)
for X,Y in ((gx1-1,-66),(gx0+1,-66)): b.box(6,9,0,GH_+4.4,"glassl","shw",cx=X,cy=Y); b.box(7,10,GH_+4.4,GH_+5,"shw","shw",cx=X,cy=Y); [b.box(.3,9.2,z,z+.4,"shw","shw",cx=X+s*3,cy=Y) for z in range(3,25,3) for s in (-1,1)]
b.done("garage roof")
# ═════════ pools
b=B()
def pool(Q,z=.4,deep=True): block(b,Q.buffer(1.4),-.2,z,"shw2","shw"); plate(b,Q.buffer(-.1),z+.05,"pools"); plate(b,Q.buffer(-2.6),z+.08,"poolm"); (plate(b,Q.buffer(-6.4),z+.11,"poolb") if deep else None); solid.append(Q.buffer(1.8))
for Q in POOLS: pool(Q)
for x,y in TUBS: b.cyl(3.4,0,1,"shw","shw",cx=x,cy=-y,n=26); b.cyl(2.8,1,1.05,"pools","pools",cx=x,cy=-y,n=26); solid.append(Point(x,y).buffer(3.8))
def rocks(x,y,s,n=5,R=random.Random(3)):
    for i in range(n): a=R.uniform(0,6.28); d=R.uniform(0,s*1.3); ball(b,x+d*math.cos(a),-y-d*.7*math.sin(a),R.uniform(0,.3)*s,s*R.uniform(.45,.95),s*R.uniform(.4,.8),s*R.uniform(.4,.95),"regol" if i%2 else "cliff2",8,5)
    solid.append(Point(x,y).buffer(s*1.5))
for x,y,rr in ((230,98,8),(246,76,4),(216,118,4),(230,406,6)): b.cyl(rr,.3,1.1,"shw","shw",cx=x,cy=-y,n=32); b.cyl(rr-.6,1.1,1.2,"gravel","gravel",cx=x,cy=-y,n=32)
def moon(x,y,z,r,tilt=18):   # a white moon with a copper ring, set over water
    ball(b,x,-y,z,r,r,r,"shw",26,14); b.T=move(x,-y,z,20,tilt,0); ring(b,0,0,0,r*1.7,r*.055,"copr",n=40,m=6); ring(b,0,0,0,r*1.45,r*.03,"copr",n=40,m=5); b.T=None; b.cyl(r*.5,0,z-r*.8,"shw","shw",cx=x,cy=-y,n=14)
moon(230,98,8,4.6)
moon(142,-14.4,3.4,2,14)
tx,ty=205,92; b.cyl(2.8,0,10,"shw","shw",cx=tx,cy=-ty,n=20); b.cyl(3.6,10,10.6,"copr","shw",cx=tx,cy=-ty,n=22); canopy(tx,ty,8.4,8.4,10.4,"shw2",3)
for P_,m in (([(tx+2,-ty+1,10.4),(tx+8,-ty+5,9),(tx+10,-ty+13,7),(tx+16,-ty+18,4.6),(tx+22,-ty+15,2.4),(tx+24,-ty+11,1)],"shw"),([(tx+2,-ty-2,10.4),(tx+7,-ty-7,8.8),(tx+4,-ty-14,6.6),(tx+8,-ty-20,4.2),(tx+14,-ty-20,2.2),(tx+17,-ty-17,1)],"copr")): tube(b,smooth3(P_,5),1.1,m,9)
solid.append(Point(tx,ty).buffer(5)); b.done("pools"); b=B()
for x,y,w,d in ((230,143,24,8),(268,98,8,14),(230,448,20,6),(214,364,11,6),(246,364,11,6)): canopy(x,y,w,d,0,"shw2"); b.box(w*.55,1.4,0,1.15,"copr","shw",cx=x,cy=-y); solid.append(sbox(x-w/2-1,y-d/2-1,x+w/2+1,y+d/2+1))
DZ=-2.2; plate(b,sbox(139,-54,145,-40),lambda x,y:DZ*max(0,min(1,(-40-y)/9)),"shw2"); D=unary_union([sbox(139,-70,145,-52),sbox(120,-76,164,-68.5).buffer(-3).buffer(3)]); block(b,D,DZ-.7,DZ,"shw2","roofs"); [b.cyl(.35,WL,DZ+.9,"shw","copr",cx=x,cy=-y,n=8) for x in range(123,163,6) for y in (-75.6,-69)]; canopy(142,-72.4,34,6.4,DZ,"shw2",4); solid.append(sbox(136,-54,148,-38)); b.done("bits")
boat(108,-72,2,1.3,"white","teal",z=WL); boat(178,-71,178,1.3,"white","navy",z=WL); boat(330,-70,184,1.05,"white","yellow",z=WL); boat(262,-66,6,.95,"white","orange",z=WL)
# ═════════ furniture, signs
def lounge2(c): q=B(); q.box(.95,2.2,.15,.4,"shw","shw"); q.face([(-.47,.4,.45),(.47,.4,.45),(.47,1.2,1.1),(-.47,1.2,1.1)],c); q.face([(-.47,1.2,1.1),(.47,1.2,1.1),(.47,.4,.45),(-.47,.4,.45)],c); return q.done("lng",True)
LN=[lounge2(c) for c in ("copr","linen2")]
def shade(c):
    q=B(); q.cyl(.09,0,3,"shw",n=6); [q.face([(0,0,3.5),(2.6*math.cos(a),2.6*math.sin(a),2.7),(2.6*math.cos(a+.79),2.6*math.sin(a+.79),2.7)],c if i%2 else "shw") for i,a in enumerate([k*.7854 for k in range(8)])]; return q.done("shd",True)
SD_=[shade(c) for c in ("shw","linen2","copr")]; hs=prep(unary_union(solid))
for Q,off in ((CRA,4.2),(MOON,3.4),(SP,4)):
    e=Q.buffer(off).simplify(.8).exterior; cc=Q.centroid
    for i in range(int(e.length/1.6)):
        p=e.interpolate(i*1.6); q_=e.interpolate((i*1.6+.3)%e.length)
        if i%11>7 or hs.intersects(p.buffer(1)): continue
        a=math.atan2(-(q_.y-p.y),q_.x-p.x); nx_,ny_=-math.sin(a),math.cos(a); a=a if nx_*(p.x-cc.x)-ny_*(p.y-cc.y)>0 else a+math.pi; put(LN[(i//11)%2],p.x,p.y,.95,a)
        if i%11==4: w_=Q.buffer(off+2.4).exterior; o_=w_.interpolate(w_.project(p)); put(SD_[(i//11)%3],o_.x,o_.y,1.05,0)
def turnshelter(x,y,w,rot): shelter(x,y,w,rot); solid.append(sbox(x-2.6,y-w/2,x+2.6,y+w/2) if rot%180 else sbox(x-w/2,y-1.8,x+w/2,y+1.8))
for x in (208,220): turnshelter(x,351.6,10,0)
bus(208,346.8,0,"teal"); bus(220,346.8,0,"navy"); bus(-40,295.2,180,"orange"); bus(101.8,210,90,"teal")
b=B(); b.cyl(5.4,0,.9,"shw","shw",cx=230,cy=-333,n=34); b.cyl(4.8,.9,.95,"poolm","poolm",cx=230,cy=-333,n=34); moon(230,333,5.6,3,14); solid.append(Point(230,333).buffer(6)); b.cyl(1.6,0,1.6,"regol","regol",cx=20,cy=-310,n=10); moon(20,310,6.4,4,16); b.box(15,1,0,3,"shw","shw",cx=132,cy=-309.6); b.box(13.4,.2,.7,2.5,"copr",cx=132,cy=-310.2); solid.append(sbox(123,307.6,141,311)); b.done("signs")
# ═════════ planting: tall skinny palms, little bushes on an even grid, sand in between
FP=[fanpalm(i) for i in range(5)]; SG=[clump(i,m) for i,m in enumerate((("sage","sage2","sagel"),("sage2","sage","sagel"),("sagel","sage","sage2")))]; TU=[tuft(i,("gold1","gold2")) for i in range(2)]; AG=[agave(i) for i in range(2)]; BO=[clump(9,("pink","pinkl","leaf0"),1,1),clump(10,("orange","yellow","leaf0"),1,1)]; TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]; SHR=[shrub(i) for i in range(4)]
S=unary_union([q.buffer(0) for q in solid]); hard=unary_union([walks,apron,dry(plaza1),dry(plaza2),deckC,deckP,gwalk]); pS,pH,pR,pW,pC=prep(S),prep(hard),prep(unary_union([rd,lotp])),prep(water.buffer(2)),prep(camp.buffer(-3)); GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8)
    return not any((x-u)**2+(y-v)**2<max(d,e)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def can(x,y,r,wall,road=None): p=Point(x,y); return not(pR.intersects(p.buffer(road or r)) or pS.intersects(p.buffer(wall)) or pH.intersects(p.buffer(r)) or pW.intersects(p.buffer(r)))
def add(k,x,y,s,d): rem(x,y,d); put(R.choice(k),x,y,s,R.uniform(0,6.28),zat(x,y),ix=1)
def row(l,off,step,k,s,d,wall=3,r=1):
    for i in range(int(l.length/step)):
        t=(i+.5)*step; p,q=l.interpolate(t),l.interpolate(t+.3); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; x,y=p.x-dy/n_*off,p.y+dx/n_*off
        if can(x,y,r,wall) and far(x,y,d): add(k,x,y,s*R.uniform(.9,1.1),d)
# the garden walks: two neat rows of little bushes on each side, and a palm every so often
for l in (ringW,arcW,wkS[0],wkS[1]):
    for o,st,k_,s_ in ((4.3,3.3,SG,.95),(-4.3,3.3,SG,.95),(7.2,3.3,TU+AG,1.0),(-7.2,3.3,TU+AG,1.0)): row(l,o,st,k_,s_,1.6,1.7,.7)
    for o in (5.8,-5.8): row(l,o,19,FP,.72,2.2,3.2,.6)
for l,w in P5[4:6]+P5[13:14]: [row(l,s*(w/2+2.4),11,FP,1.05,5) for s in (-1,1)]
row(up,-10.6,11,PM,.9,5,2); row(up,6.8,11,PM,.85,5,2); [row(drive,s*8.6,12,PM,.95,5) for s in (-1,1)]
for l,w in P5[14:18]+P5[10:11]: row(l,w/2+2.2,17,FP,.95,6); row(l,-(w/2+2.2),17,FP,.95,6)
for q in (deckC,deckP,dry(plaza1),dry(plaza2)): [row(LineString(z.buffer(2.2).exterior.coords),0,12,FP,.95,5) for z in polys(q)]
[put(R.choice(SG),230+6.6*math.cos(a),98+6.6*math.sin(a),.9,a,1.1,ix=1) for a in np.arange(0,6.2,.42)]
for x,y,r_ in ((246,76,4),(216,118,4),(230,406,5.4)): [put(R.choice(FP),x+r_*.62*math.cos(a),y+r_*.62*math.sin(a),.62,a,1.1,ix=1) for a in np.arange(.5,6.2,2.1 if r_<6 else 1.25)]
for l,z0 in ((L1,0),): [(put(FP[i%5],x,y,.85,i,0,ix=1),[put(SG[i%3],x+2.4*math.cos(a),y+2.4*math.sin(a),.8,a,0,ix=1) for a in (0,2.1,4.2)]) for i,(x,y) in enumerate(((205,331),(214,336),(246,336),(255,331)))]
[put(FP[i%5],x,y,.62,i,.25,ix=1) for i,(x,y) in enumerate(((135.4,-13.4),(148.6,-13.4)))]; put(FP[2],104,-4,.9,0,0,ix=1); [put(SG[i%3],104+3*math.cos(i),-4+3*math.sin(i),.8,i,0,ix=1) for i in range(6)]
for a in np.arange(0,6.28,.524): put(AG[0] if int(a*2)%2 else SG[0],20+8.2*math.cos(a),310+8.2*math.sin(a),.9,a,0,ix=1)
for i in range(9): put(PM[i%5],GC[0],-GC[1]-42+i*10.5,.62,i,GH_+1,ix=1); [put(R.choice(SG),GC[0]+u,-GC[1]-37+i*10.5,.9,i,GH_+1,ix=1) for u in (-2,0,2)]
for q in med: a,b_,c,d=q.bounds; L_=LineString([((a+c)/2,b_+3),((a+c)/2,d-3)]) if d-b_>c-a else LineString([(a+3,(b_+d)/2),(c-3,(b_+d)/2)]); [(put(R.choice(PM),L_.interpolate(t).x,L_.interpolate(t).y,.95,R.uniform(0,6),0,ix=1),[put(R.choice(SG),L_.interpolate(t+u).x,L_.interpolate(t+u).y,.8,u,0,ix=1) for u in (3,6)]) for t in np.arange(2,L_.length-7,10) if not bldU.buffer(8).contains(L_.interpolate(t))]
for q in GREEN: c=q.centroid; put(R.choice(PM),c.x,c.y-1.6,.72,R.uniform(0,6),ix=1); [put(R.choice(SHR),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
for l_,k_ in ((lotS,PM),(GAR,PM),(LLOT,PM)): row(LineString(l_.buffer(3.2).exterior.coords),0,1.8,SHR,1.05,1.3,1.2,.8); row(LineString(l_.buffer(6.2).exterior.coords),0,12,k_,.85,6,4,1.6)
nb=0
for j,y in enumerate(np.arange(-36,466,4.4)):
    for i,x in enumerate(np.arange(-136,356,5.0)):
        X_=x+(j%2)*2.7
        if pC.contains(Point(X_,y)) and can(X_,y,1.3,2.0,2.2) and far(X_,y,1.7):
            z=math.sin(X_*.03+1)+math.cos(y*.035); K_=SG if z<.35 else (TU if z<.9 else AG); K_=BO if (i*7+j*3)%37==0 else K_; rem(X_,y,1.4); put(R.choice(K_),X_,y,R.uniform(1.1,1.35),R.uniform(0,6),0,ix=1); nb+=1
for _ in range(5000):
    x,y=R.uniform(-134,354),R.uniform(-34,452)
    if pC.contains(Point(x,y)) and can(x,y,2,4.4) and far(x,y,15): add(FP,x,y,R.uniform(.85,1.1),12)
b=B(); nr=0
for _ in range(900):
    x,y=R.uniform(-134,354),R.uniform(-34,452)
    if nr<12 and pC.contains(Point(x,y)) and can(x,y,2.6,4) and far(x,y,3.4): rem(x,y,9); rocks(x,y,R.uniform(1,1.8),5); nr+=1
b.done("rocks"); print("bushes",nb)
row(LineString([(-138,322),(-14,322)]),0,10,PM,.95,6); [row(l_,s*7.8,11,PM,.9,6) for l_ in (lunc,lotc) for s in (-1,1)]; row(LineString([(-138,200.6),(10,200.6)]),0,10,PM,.84,7); [row(l,s*14,11,PM,.95,6) for l in (LineString([(20,336),(20,500)]),) for s in (-1,1)]
campB=prep(camp.buffer(2.6))
for _ in range(30000):   # past the edge of the resort it is all trees
    x,y=R.uniform(-190,428),R.uniform(-42,540)
    if campB.contains(Point(x,y)) or (y<224 and x<1.5) or (x<96 and y<4): continue
    v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07)
    if (x>97 or y>322 or v>-.5) and can(x,y,3.6,4.8) and far(x,y,5.9): add(TR if R.random()<.66 else PM,x,y,R.uniform(.8,1.15),R.uniform(5.2,6.4))
b=B(); LP=[]
def lamp(x,y):
    if can(x,y,.05,1) and all((x-u)**2+(y-v)**2>90 for u,v in LP): LP.append((x,y)); b.cyl(.13,0,4.6,"shw",cx=x,cy=-y,n=5); b.cyl(.9,4.6,4.85,"shw","warm2",cx=x,cy=-y,n=12)
for l,w in P5[:22]+P5[-2:]: [lamp(q.interpolate(t).x,q.interpolate(t).y) for q in (par(l,w/2+.6),) for t in np.arange(5,q.length,15)]
b.done("lamps"); Hr=math.pi/2
for x,y,bl in STALL:
    if R.random()<(.4 if bl else .74): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
for x,y,_ in GTOP: put(R.choice(CR),x,y,1,Hr if R.random()<.5 else -Hr,GH_)
for x,y,r_ in ((-120,299.4,-Hr),(-80,295.2,-Hr),(-110,308.8,Hr),(-20,313,Hr),(5,300,-Hr),(10.8,350,math.pi),(24.6,392,0),(29,440,0),(10.8,444,math.pi),(24.6,456,0),(88,312.6,Hr),(52,307.4,-Hr),(106.2,250,0),(106.2,176,0),(101.8,120,math.pi),(106.2,90,0),(101.8,262,math.pi),(240,319.4,-Hr),(230,319.4,-Hr),(221,319.4,-Hr),(72.2,240,0),(67.8,256,math.pi),(-90,192.5,Hr),(-110,187.4,-Hr),(94,-6,0.4)): put(R.choice(CR),x,y,1,r_)
R9=random.Random(44); T9=[]   # trees between the garage and the water, and the hedge by the lot
for x in np.arange(-40.4,-31,1.7): put(SHR[int(x)%4],x,214.3,1.05,x,0,ix=1)
for _ in range(900):
    x,y=R9.uniform(6,88),R9.uniform(-41,-15)
    if all((x-u)**2+(y-v)**2>38 for u,v in T9): T9.append((x,y)); put(R9.choice(TR if R9.random()<.6 else PM),x,y,R9.uniform(.8,1.1),R9.uniform(0,6),zat(x,y),ix=1)
FPM={m.name for m in FP}
for o in list(bpy.data.objects):   # keep the lobby's front door clear
    if o.type=="MESH" and o.data.name in FPM and 133<o.location.x<151 and 1<-o.location.y<18: bpy.data.objects.remove(o)
exec(open("common_render.py").read())
