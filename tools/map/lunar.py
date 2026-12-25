"""Lunar Dunes Resort: the domes on the lagoon, the Cabanas, the Ranchos and the Casitas, the garage, and the main road."""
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
camp=unary_union([cv((114,-34),(150,-40),(240,-41),(330,-40),(350,-20),(352,120),(352,300),(350,424),(334,444),(240,448),(176,456),(80,456),(44,452),(38,340),(60,326),(100,324),(116,300),(114,180),(112,60)),cv((-132,336),(-60,328),(-2,336),(2,380),(0,452),(-60,456),(-126,452),(-136,400))])
g.tint(camp.buffer(7),"#c9b37c",.6,5); g.tint(camp.buffer(1),"#dcbf90",1,3.4)
def ripples(L,f):   # wind lines in the sand
    x0,y0,x1,y1=BB
    for i,y in enumerate(np.arange(y0-30,y1+30,3.4)): dr(L,f,[(x,y+2.6*math.sin(x*.045+i*.13)+1.3*math.sin(x*.11+i*.4)) for x in np.arange(x0,x1,3)],26 if i%4 else 40)
lay(camp.buffer(-5).difference(rd.buffer(1)),("#d9b884","#e6cb9d","#f0dcb6"),ripples,rim="#e0c698")
for q in range(16):   # darker reddish patches, like the sketch
    x,y=R.uniform(120,345),R.uniform(-30,440); p=cv(*[(x+R.uniform(7,15)*math.cos(a),y+R.uniform(5,10)*math.sin(a)) for a in np.arange(0,6.2,.8)]).intersection(camp.buffer(-9)).difference(rd.buffer(2))
    if not p.is_empty: g.tint(p,"#cf9a66",.4,3)
# ═════════ paving
deckC=CRA.buffer(8.5); deck2=CR2.buffer(6); deck3=CR3.buffer(5); plazaH=unary_union([hubP.buffer(7),sbox(114,-16,168,46).buffer(-4).buffer(4),sbox(196,34,284,56)]).buffer(6).buffer(-6)
ends=[(162,190),(318,190),(214,92),(266,92),(162,228),(318,228),(216,250),(264,250),(-112,362),(170,436)]; PODS=[(162,193,11.5,30,"cab"),(318,193,11.5,30,"cab"),(162,226,11.5,30,"ran"),(318,226,11.5,30,"ran"),(-112,360,11.5,30,"cas"),(172,436,11.5,30,"cas"),(86,366,13,33,"cas"),(-46,434,12.5,32,"cas")]
podP=unary_union([Point(x,y).buffer(r) for x,y,r,*_ in PODS]); B_=unary_union([wingU,podP,hubP,GAR])
P5=[(sc((240,40),(240,80),(240,122)),6),(sc((240,176),(238,214),(242,250),(240,309)),6),(LineString([(240,319),(240,338)]),4),(sc((176,160),(192,158),(204,158)),3.4),(sc((304,160),(290,158),(276,158)),3.4),(sc((162,210),(186,206),(214,212),(238,213)),4),(sc((318,210),(296,206),(268,212),(242,213)),4),
 (sc((214,104),(222,114),(238,118)),3),(sc((266,104),(258,114),(242,118)),3),(sc((216,238),(224,228),(238,222)),3),(sc((264,238),(256,228),(242,222)),3),(sc((240,-22),(240,-44)),5),(sc((190,236),(188,250),(188,258)),3),(sc((290,236),(292,252),(290,270)),3),(sc((190,212),(190,224),(190,238)),3),(sc((291,212),(291,224),(290,238)),3),
 (sc((332,206),(342,170),(343,90),(336,30),(306,-14),(240,-31),(170,-28),(120,-22)),3),(sc((332,212),(342,250),(343,320),(331,352)),3),(sc((147,210),(142,180),(143,100),(147,60),(156,44)),3),(sc((147,216),(142,250),(143,307)),3),
 (LineString([(44,321.6),(262,321.6)]),3),(sc((108,322),(112,350),(116,384),(112,410),(112,424)),3.4),(sc((112,404),(140,398),(170,404),(176,422)),3),(sc((190,322),(190,360),(182,400),(180,424)),3.4),(sc((157,322),(157,334),(157,346)),4),(sc((157,384),(157,392),(150,398)),4),(sc((190,366),(182,366),(172,366)),3.4),(sc((76,410),(68,404),(60,396)),3),(sc((-37,404),(-28,400),(-10,392),(5.5,392)),3),(LineString([(5.5,378),(5.5,500)]),2.6),(LineString([(34.5,378),(34.5,500)]),2.6),(sc((-100,352),(-78,344),(-48,346),(-10,340)),3),(sc((-80,345),(-80,362),(-80,376)),3),(sc((112,424),(112,410),(104,398)),3),(sc((60,396),(46,398),(34.5,398)),3)]
walks=dry(unary_union([l.buffer(w/2) for l,w in P5]).buffer(3).buffer(-3)).difference(unary_union([wingU.buffer(-1.5),hubP]))
fireP=[Point(290,258).buffer(13),Point(60,396).buffer(12),Point(-20,412).buffer(11),Point(142,402).buffer(12)]
CON=("#e4e0d8","#f0ede6","#faf8f3")
lay(unary_union([walks]+fireP),CON,grid(2.6,30),rim="#b9ada0"); lay(sbox(90,57.4,130,62.6).difference(rd.buffer(.4)),("#ddd0b8","#eae0cc","#f3ebda"),grid(1.8,34),rim="#c9bb9f"); lay(dry(plazaH),("#cfcac1","#dfdbd3","#ece9e2"),grid(3.2,34),rim="#b9ada0"); lay(dry(unary_union([deckC,deck2,deck3])),("#dcc3a2","#e9d4b6","#f3e4cb"),slant(2.6,30),rim="#c39a72")
for l,w in P5[:2]+P5[5:7]:   # thin light lines set into the main walks
    for s in (-1,1): q=par(l,s*(w/2-.5)); g.line(list(q.coords),"#7fe7ea",.24)
for r_ in (39,42.5): z=Point(HUB[0],HUB[1]).buffer(r_).exterior; stripe(LineString(z.coords),"#7fe7ea",.24,None,unary_union([hubP.buffer(1),sbox(100,-90,380,8)]))
court=sbox(284,392+30,326,440).buffer(0); sport=[sbox(224,424,252,440),sbox(260,424,288,440)]
for q,c in zip(sport,(("#2c9aa0","#38acb0"),("#7a57c8","#8a69d4"))): lay(q.buffer(2),("#c98a5c","#d69a6c")); lay(q,c); a,b_,c_,d=q.bounds; [g.line(p,W_,.25) for p in ([(a+1,b_+1),(c_-1,b_+1),(c_-1,d-1),(a+1,d-1),(a+1,b_+1)],[((a+c_)/2,b_+1),((a+c_)/2,d-1)])]
g.line([(240+3*math.cos(t),432+3*math.sin(t)) for t in np.arange(0,6.4,.3)],W_,.25) if False else None
greens=[cv((184,60),(206,56),(228,62),(226,72),(200,74),(182,70)),cv((252,62),(276,56),(298,60),(298,70),(276,74),(254,72)),LL.buffer(7.6),rbC.buffer(10)]
lawnish=greens[:2]
for q in greens[2:]: g.lay(q,("#d9b884","#e9cfa3"),edge=.15,rim="#efece4",shadow=.3)
for q in lawnish: g.lay(dry(q),("#8fae5a","#a7c46e"),edge=.2,rim="#e6e2d8",shadow=.2)
# ═════════ roads
g.lay(rd,("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd"); g.lay(lotp,("#767a80","#868a8f"),(22,4),edge=.08,rim="#d6d3c8")
for q in med: g.lay(q,("#7fa84f","#9bbf66"),edge=.2,rim="#e2dfd4",shadow=.2)
jx=unary_union([rbC.buffer(26),Point(70,314).buffer(9),Point(132,314).buffer(10),LL.buffer(20),Point(268,314).buffer(9),lotp.buffer(3),sbox(-14,290,8,320),sbox(4,320,36,344)])
for l in (mW,mE,sW,sE): stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
for l,w in roads2: [stripe(par(l,d),Y_,.18) for d in (-.26,.26)]
stripe(LineString(LL.buffer(14).exterior.coords),W_,.2,(2.4,2.6),None); stripe(LineString(rbC.buffer(16).exterior.coords),W_,.2,(2,2.4),None)
for a in ((-100,295.2,180),(-100,299.4,180),(-60,308.6,0),(-60,313,0),(11,356,90),(15.4,352,90),(24.6,400,-90),(29,404,-90),(11,440,90),(90,316.6,0),(110,311.4,180),(180,316.6,0),(200,311.4,180),(129.4,280,90),(134.6,270,-90),(129.4,150,90),(134.6,140,-90),(129.4,90,90),(134.6,84,-90),(67.8,280,90),(72.2,270,-90),(67.8,226,90),(72.2,232,-90),(116,16,90),(120,34,90),(144,20,-90),(148,8,-90)): arrow(*a)
for a in ((240,314,8.6,"y"),(132,64,8.6,"x"),(LL.coords[0][0]-14,30,7,"x"),(26.8,340,7,"x"),(13.2,340,7,"x"),(190,314,8.6,"y")): zebra(*a)
word("BUS",116.6,6,2.2,90); word("PICKUP",147.6,8,2.0,-90)
for y in (12,26,40): g.line([(118.2,y-6),(118.2,y+6),(114.4,y+6)],Y_,.22); g.line([(118.2,y-6),(114.4,y-6)],Y_,.22)
g.water(water,wall="#8a7a58",wallh=0,deep=24); g.save("/tmp/"+GN); print("ground",round(time.process_time())); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); space(); canal=Point(-999,-999).buffer(1); CUTS=[]
exec(open("common_terrain.py").read()); solid=[wingU,podP.buffer(1),hubP.buffer(1)]
# ═════════ the villages
b=B(); under=sbox(1,330,39,400)
for i,(v,l) in enumerate(wings): podwing(b,l,WW,ZB,ZT,FL,v,under if v=="cas" else None)
for x,y,r,h,v in PODS: pod(b,x,y,r,h,v)
for x in (1.5,20,38.5): b.box(1.6,15,0,ZB,"skin","skin",cx=x,cy=-366)
b.box(39,.6,ZB-1.1,ZB+.2,"casn","casn",cx=20,cy=-375.4); b.done("villages")
# ═════════ the domes
b=B(); X,Y,r=HUB; b.cyl(r-3,0,6.4,"winl","skin",cx=X,cy=-Y,n=48); [b.box(.5,1,0,6.4,"skin",cx=X+(r-2.8)*math.cos(t),cy=-Y+(r-2.8)*math.sin(t)) for t in [i*.1309 for i in range(48)]]
b.cyl(r-1,6.2,8.2,"skin","skin",cx=X,cy=-Y,n=48,r1=r+4.5); b.cyl(r+4.7,8.2,8.8,"cabn","cabn",cx=X,cy=-Y,n=48); b.cyl(r+4.5,8.8,9.8,"skin","skin2",cx=X,cy=-Y,n=48,r1=r+3); b.rim(b.circ(r+2.6,48,X,-Y),9.8,.3,1,"skin")
for i in range(24): a=i*.2618; b.T=move(X+(r+.6)*math.cos(a),-Y+(r+.6)*math.sin(a),9.8,math.degrees(a)+90); b.box(2.4,1.6,0,.9,"skin2","sage" if i%2 else "sagel"); b.T=None
paneldome(b,X,Y,r-2,9.6,16.5,("skin","skin2","cab2",3),(0,1,7),48,10); b.cyl(6.4,25.2,27,"skin","skin2",cx=X,cy=-Y,n=30,r1=7.4); ring(b,X,-Y,27.1,7.2,.35,"casn",n=30,m=6); b.dome(5.6,26.8,3,"winl",cx=X,cy=-Y,n=24,k=5); tube(b,[(X,-Y,29),(X,-Y,38)],[.4,.1],"skin",8); [ring(b,X,-Y,z,q,.12,"casn",n=14,m=4) for z,q in ((31.5,1.6),(33.4,1.1),(35,.7))]
for k,(x,y,rr) in enumerate(SD):
    b.cyl(rr-1.6,0,5,"winl","skin",cx=x,cy=-y,n=36); b.cyl(rr-.6,4.8,6.4,"skin","skin",cx=x,cy=-y,n=36,r1=rr+1.6); b.cyl(rr+1.7,6.4,6.9,"rann" if k else "casn","rann" if k else "casn",cx=x,cy=-y,n=36); b.cyl(rr+1.6,6.9,7.6,"skin","skin2",cx=x,cy=-y,n=36); paneldome(b,x,y,rr-.8,7.5,11,("skin","skin2","ran1" if k else "cas1",3),(0,5),30,7); b.cyl(3,17.6,18.8,"skin","skin2",cx=x,cy=-y,n=20,r1=3.6); b.dome(2.6,18.8,1.4,"winl",cx=x,cy=-y,n=16,k=4)
for s in (-1,1): cx_=X+s*33; vault(b,15,11,5.4,4.6,"winl","skin",cx_,-Y-3,"x",10,.2,"skin",3); b.box(15,11,0,5.4,"winl","skin",cx=cx_,cy=-Y-3)
b.box(18,8,0,.3,"skin2","skin2",cx=X,cy=-Y-r-3); vault(b,14,20,5.2,3.4,"skin","winl",X,-Y-r-1,"y",12,.4,"cabn",5)   # the front door toward the villages
b.done("hub"); solid.append(sbox(X-9,Y+r-2,X+9,Y+r+12))
b=B(); x,y,rr=FH_; b.cyl(rr-1.4,0,5,'winl','skin',cx=x,cy=-y,n=36); b.cyl(rr-.6,4.8,6.2,'skin','skin',cx=x,cy=-y,n=36,r1=rr+1.8); b.cyl(rr+1.9,6.2,6.7,'casn','casn',cx=x,cy=-y,n=36); b.cyl(rr+1.8,6.7,7.3,'skin','skin2',cx=x,cy=-y,n=36); paneldome(b,x,y,rr-1,7.2,8,('skin','skin2','cas1',2),(0,4),30,7); b.cyl(2.8,14.8,16,'skin','skin2',cx=x,cy=-y,n=20,r1=3.4); b.dome(2.4,16,1.3,'winl',cx=x,cy=-y,n=16,k=4); vault(b,9,9,4.6,2.6,'skin','winl',x,-y-rr-1,'y',10,.3,'casn',4); b.done('food hall'); solid.append(Point(x,y).buffer(rr+2.4)); solid.append(sbox(x-6,y+rr-2,x+6,y+rr+7))
b=B()   # arrival canopy: a white shell over the pickup lane
n=14
for i in range(n):
    a,c=i/n,(i+1)/n; z=lambda t:5+3.6*math.sin(t*3.1416); f=lambda t:138+t*33; [b.face([(f(a),-30+s*(6.4+1.6*math.sin(a*3.14)),z(a)-(0 if s<0 else 0)),(f(c),-30+s*(6.4+1.6*math.sin(c*3.14)),z(c)),(f(c),-30,z(c)+.8),(f(a),-30,z(a)+.8)][::s],"skin" if i%4 else "winl",True) for s in (1,-1)]
for y in (23.6,36.4): tube(b,[(138+33*t,-y-(1.6 if y>30 else -1.6)*math.sin(t*3.14),5+3.6*math.sin(t*3.1416)) for t in [i/16 for i in range(17)]],.32,"casn",6)
[b.cyl(.4,0,5.2,"skin",cx=x,cy=-y,n=8) for x in (152,170) for y in (24.6,35.4)]; b.done("canopy"); solid.append(sbox(136,20,172,40))
# ═════════ the garage: six levels with solar shades on the roof
b=B(); gx0,gy0,gx1,gy1=GAR.bounds; GC=((gx0+gx1)/2,-(gy0+gy1)/2); GW,GD_=gx1-gx0,gy1-gy0
for f in range(6):
    z=f*3.1; b.prism(rrect(GW,GD_,9,*GC),z+2.3,z+3.1,"skin","roofd"); b.prism(rrect(GW-1.6,GD_-1.6,8.4,*GC),z,z+2.3,"dark","dark")
    for i in range(38):
        x=gx0+8+i*(GW-16)/37; k=(math.sin(i*.28+f*.7)+1)/2
        if k>.36: b.box((GW-16)/37*.8,.25,z+.1,z+2.25,f"{('cab','ran','cas')[i*3//38]}{min(3,int(k*3.9))}",cx=x,cy=-gy1-.25)
b.rim(rrect(GW,GD_,9,*GC),18.6,.6,1.1,"skin"); RZ=18.7; b.done("garage"); solid.append(GAR.buffer(1)); b=B()
for r_ in range(4):
    y=gy0+11+r_*17.4
    for s in (-1,1):
        for i in range(8): x=gx0+14+i*13; b.face([(x,-y-s*.4,RZ+3.3),(x+11.6,-y-s*.4,RZ+3.3),(x+11.6,-y-s*5.2,RZ+4.1),(x,-y-s*5.2,RZ+4.1)][::-1 if s>0 else 1],"solar") if (r_+i)%5 else None; [stick(b,(x+u,-y,RZ),(x+u,-y,RZ+3.3),.16,"skin",5) for u in (2,9.6)] if s>0 else None
    b.box(GW-24,.25,RZ-.05,RZ,"white","white",cx=GC[0]-4,cy=-y)
for k in range(2): b.cyl(11-k*3.6,18.6,18.9+k*.4,"skin","roofd" if k==0 else "skin",cx=gx1-13,cy=-gy1+13,n=30)
b.cyl(5,18.6,23,"winl","skin",cx=gx1-13,cy=-gy1+13,n=24); b.cyl(5.8,23,23.6,"cabn","skin",cx=gx1-13,cy=-gy1+13,n=24); b.done("garage roof"); GTOP=[]
for r_ in range(4):
    for i in range(38): GTOP+=[(gx0+13+i*2.75,gy0+11+r_*17.4+s*6.6) for s in (-1,1) if R.random()<.62]
# ═════════ pools
b=B()
def pool(Q,z=.4,deep=True): block(b,Q.buffer(1.5),-.2,z,"mars","mars2"); plate(b,Q.buffer(.2),z+.03,"skin"); plate(b,Q.buffer(-.5),z+.06,"pools"); plate(b,Q.buffer(-3),z+.09,"poolm"); (plate(b,Q.buffer(-7),z+.12,"poolb") if deep else None); solid.append(Q.buffer(2))
pool(CRA); pool(CR2); pool(CR3)
def rocks(x,y,s,n=5,R=random.Random(3)):
    for i in range(n): a=R.uniform(0,6.28); d=R.uniform(0,s*1.3); ball(b,x+d*math.cos(a),-y-d*.7*math.sin(a),R.uniform(0,.3)*s,s*R.uniform(.45,.95),s*R.uniform(.4,.8),s*R.uniform(.4,.95),"mars" if i%2 else "mars2",8,5)
    solid.append(Point(x,y).buffer(s*1.5))
for i in range(30):   # the lip of the crater
    e=CRA.buffer(2.6).exterior; p=e.interpolate(i*e.length/30)
    if i%5>1: rocks(p.x,p.y,1.25,3)
# the lander: a little spacecraft in the middle of the pool with slides coming down its sides
x,y=240,146; b.cyl(5.6,.4,1,"skin","mars2",cx=x,cy=-y,n=24); [stick(b,(x+5.6*math.cos(a),-y+5.6*math.sin(a),.6),(x+2.6*math.cos(a),-y+2.6*math.sin(a),7),.3,"skind",6) for a in (.6,2.5,3.8,5.6)]; b.cyl(3,6,11,"skin","skin",cx=x,cy=-y,n=16,r1=3.6); b.cyl(3.9,11,11.8,"casn","casn",cx=x,cy=-y,n=20); b.cyl(3.7,11.8,14,"winl","skin",cx=x,cy=-y,n=16,r1=2.8); b.dome(2.8,14,2.4,"cas1",cx=x,cy=-y,n=16,k=5); stick(b,(x,-y,16),(x,-y,20),.14,"skin",5); ball(b,x,-y,20.2,.5,.5,.5,"casn")
for s,m in ((1,"cas1"),(-1,"ran1")): tube(b,smooth3([(x+s*3,-y,9.6),(x+s*8,-y-2,8.6),(x+s*13,-y-7,6.8),(x+s*11,-y-13,4.8),(x+s*5,-y-13.6,3),(x+s*2.4,-y-18,1.2)],5),1.15,m,9)
for (x,y,r_,m) in ((210,161,3.2,"mars2"),(271,162,3.6,"ran2"),(-79,394,3,"cas2")): ball(b,x,-y,3.2,r_,r_,r_,m,20,12); (ring(b,x,-y,3.2,r_*1.55,.34,"skin",n=28,m=5) if m=="ran2" else None); [tube(b,[((x+(r_+.4+3*k/6)*math.cos(a)),-y+(r_+.4+3*k/6)*math.sin(a),2.6+2*math.sin(k/6*3.1)-k*.3) for k in range(7)],.12,"fall",4,False) for a in [i*.7854 for i in range(8)]]
b.done("pools")
# ═════════ furniture, courtyards, dock, signs
def lounge2(c): q=B(); q.box(.95,2.2,.15,.4,"skin","white"); q.face([(-.47,.4,.45),(.47,.4,.45),(.47,1.2,1.1),(-.47,1.2,1.1)],c); q.face([(-.47,1.2,1.1),(.47,1.2,1.1),(.47,.4,.45),(-.47,.4,.45)],c); return q.done("lng",True)
LN=[lounge2(c) for c in ("cas1","cab1","ran2")]
def shade(c):
    q=B(); q.cyl(.09,0,3,"skin",n=6); [q.face([(0,0,3.5),(2.5*math.cos(a),2.5*math.sin(a),2.7),(2.5*math.cos(a+.9),2.5*math.sin(a+.9),2.7)],c if i%2 else "white") for i,a in enumerate([k*1.0472 for k in range(6)])]; return q.done("shd",True)
SD_=[shade(c) for c in ("cas1","cab1","ran1")]; hs=prep(unary_union(solid))
for Q,off,ki in ((CRA,4.4,0),(CR2,3.6,0),(CR3,3.4,2)):
    e=Q.buffer(off).simplify(.8).exterior; cc=Q.centroid
    for i in range(int(e.length/1.6)):
        p=e.interpolate(i*1.6); q_=e.interpolate((i*1.6+.3)%e.length)
        if i%12>8 or rd.intersects(p.buffer(1)) or wingU.intersects(p.buffer(1.4)): continue
        a=math.atan2(-(q_.y-p.y),q_.x-p.x); nx_,ny_=-math.sin(a),math.cos(a); a=a if nx_*(p.x-cc.x)-ny_*(p.y-cc.y)>0 else a+math.pi; put(LN[(ki+i//12)%3],p.x,p.y,.95,a)
        if i%12==4: w_=Q.buffer(off+2.6).exterior; o_=w_.interpolate(w_.project(p)); put(SD_[(ki+i//12)%3],o_.x,o_.y,1.05,0)
b=B()
for q in fireP:   # fire pits with round white couches
    c=q.centroid; b.cyl(1.7,0,.9,"mars","ember",cx=c.x,cy=-c.y,n=18); [ball(b,c.x+.5*math.cos(a),-c.y+.5*math.sin(a),1.1,.35,.35,.8,"casn",6,4) for a in (0,2,4)]; solid.append(q.buffer(.6))
    for k in range(4): a0=k*90+12; block(b,PC([(c.x+5.4*math.cos(math.radians(a0+i*8)),c.y+5.4*math.sin(math.radians(a0+i*8))) for i in range(9)]+[(c.x+7*math.cos(math.radians(a0+i*8)),c.y+7*math.sin(math.radians(a0+i*8))) for i in range(8,-1,-1)]),.1,.8,"skin","white")
    [put(SD_[k%3],c.x+9.4*math.cos(k*2.1+.5),c.y+9.4*math.sin(k*2.1+.5),1.1,0) for k in range(3) if False] if False else None
def canopy(x,y,w,d,z,m,h=4.2):   # a floating white disc roof
    b.prism(rrect(w,d,min(w,d)/2-.05,x,-y,8),z+h,z+h+.5,"skin","skin"); b.prism(rrect(w-1.6,d-1.6,min(w,d)/2-.9,x,-y,8),z+h+.5,z+h+.6,m,m); [b.cyl(.2,z,z+h,"skin",cx=x+s*(w/2-d/2+.2),cy=-y+t*(d/2-1),n=6) for s in (-1,1) for t in (-1,1)]
for x,y,w,d,m in ((206,130,14,7,"cab1"),(274,130,14,7,"ran1"),(240,186,20,8,"cas1"),(-64,364,12,6,"cas2"),(192,250,9,5,"ran2")): canopy(x,y,w,d,0,m); b.box(w*.55,1.4,0,1.15,"skin",m,cx=x,cy=-y); solid.append(sbox(x-w/2-1,y-d/2-1,x+w/2+1,y+d/2+1))
DZ=-2.2; plate(b,sbox(237,-52,243,-38),lambda x,y:DZ*max(0,min(1,(-38-y)/9)),"skin2"); D=unary_union([sbox(237,-70,243,-50),Point(240,-72).buffer(9),sbox(212,-75,268,-69)]); block(b,D,DZ-.7,DZ,"skin2","roofd"); [b.cyl(.35,WL,DZ+.9,"skin","cabn",cx=x,cy=-y,n=8) for x in range(213,269,6) for y in (-74.6,-69.4)]; canopy(240,-72,17,15,DZ,"cab1",4.4); [canopy(x,-72,13,5,DZ,"cab2",3.4) for x in (221,259)]; solid.append(sbox(234,-52,246,-36)); b.done("bits")
for a in ((206,-66,2,1.35,"white","teal"),(275,-66,178,1.35,"white","navy"),(150,-88,6,1.05,"white","orange"),(330,-94,184,1.1,"white","yellow"),(300,-114,8,.9,"white","red")): boat(*a,z=WL)
def turnshelter(x,y,w,rot): shelter(x,y,w,rot); solid.append(sbox(x-2.6,y-w/2,x+2.6,y+w/2) if rot%180 else sbox(x-w/2,y-1.8,x+w/2,y+1.8))
for y in (12,26,40): turnshelter(110.4,y,10,90)
bus(116,12,90,"teal"); bus(116,26,90,"purple"); bus(-40,295.2,180,"orange"); bus(129.4,210,90,"teal")
b=B()   # entry sign on the roundabout: a ringed moon on a dune; and totems for each village
ball(b,20,-311,5,3.6,3.6,3.6,"mars2",22,12); ring(b,20,-311,5,5.6,.42,"casn",n=30,m=6); b.cyl(1.6,0,1.8,"mars","mars2",cx=20,cy=-311,n=10); b.box(17,1.2,0,3.6,"skin","skin",cx=66,cy=-329.5); b.box(15,.2,.7,3,"cas1",cx=66,cy=-330.2); solid.append(sbox(56,327,76,332))
for x,y,m in ((183,204,"cab"),(300,216,"ran"),(104,338,"cas"),(-84,352,"cas")): b.box(1.5,.8,0,6.4,"skin","skin",cx=x,cy=-y); b.box(1.2,.2,1,5.8,m+"1",cx=x,cy=-y-.5); b.box(1.5,.9,6.4,6.8,m+"n",cx=x,cy=-y); solid.append(Point(x,y).buffer(1.6))
b.done("signs")
# a rocket on display between the domes and the pool
b=B(); x,y=206,57; X2=x; b.cyl(4.2,0,.9,"skin","mars2",cx=x,cy=-y,n=26); tube(b,[(X2,-y,1.4),(X2,-y,3),(X2,-y,11),(X2,-y,14.5),(X2,-y,17)],[1.1,1.5,1.6,1,.08],"skin",16); tube(b,[(X2,-y,6),(X2,-y,7)],1.66,"cas1",16); tube(b,[(X2,-y,10),(X2,-y,10.7)],1.66,"cab1",16); [b.face(q[::s],"cas0") for a in (0,2.094,4.189) for q in [[(X2+1.4*math.cos(a),-y+1.4*math.sin(a),2),(X2+3.4*math.cos(a),-y+3.4*math.sin(a),.9),(X2+3.4*math.cos(a),-y+3.4*math.sin(a),2.6),(X2+1.5*math.cos(a),-y+1.5*math.sin(a),6)]] for s in (1,-1)]; solid.append(Point(X2,y).buffer(5)); b.done("rocket")
# a big radio dish on the other side of the promenade
b=B(); x,y=277,57; b.cyl(3.4,0,1.4,"skin","skin2",cx=x,cy=-y,n=20); b.cyl(1.2,1.4,5.4,"skin2","skin2",cx=x,cy=-y,n=12); b.T=move(x,-y-.4,8.4,18,0,52); N_=22; f=lambda i,k:(5.4*k/5*math.cos(6.2832*i/N_),5.4*k/5*math.sin(6.2832*i/N_),1.9*(k/5)**2)
for k in range(5):
    for i in range(N_): q=[f(i,k),f(i+1,k),f(i+1,k+1),f(i,k+1)]; q=q if k else q[1:]; b.face(q,"skin",True); b.face(q[::-1],"skin2",True)
[stick(b,f(i*7,4),(0,0,4.6),.1,"skind",4) for i in range(3)]; ball(b,0,0,4.7,.5,.5,.5,"cas1"); b.T=None; solid.append(Point(x,y).buffer(6)); b.done("dish")
# ═════════ planting: tall skinny palms, little bushes on an even grid, sand in between
FP=[fanpalm(i) for i in range(5)]; SG=[clump(i,m) for i,m in enumerate((("sage","sage2","sagel"),("sage2","sage","sagel"),("sagel","sage","sage2")))]; TU=[tuft(i,("gold1","gold2")) for i in range(2)]; AG=[agave(i) for i in range(2)]; BO=[clump(9,("pink","pinkl","leaf0"),1,1),clump(10,("orange","yellow","leaf0"),1,1)]; TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
S=unary_union([q.buffer(0) for q in solid]); hard=unary_union([walks,dry(plazaH),deckC,deck2,deck3]+fireP+[q.buffer(2) for q in sport]+[linkw for linkw in [sbox(95,57.4,130,62.6)]]); pS,pH,pR,pW,pC=prep(S),prep(hard),prep(unary_union([rd,lotp])),prep(water.buffer(2)),prep(camp.buffer(-3)); GH={}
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
for l,w in P5[:2]: [row(l,s*(w/2+2.4),11,FP,1.05,5) for s in (-1,1)]
for l in (up,drive): [row(l,s*8.4,13,FP,1.08,5) for s in (-1,1)]
for l,w in P5[3:]: row(l,w/2+2.2,17,FP,.95,6); row(l,-(w/2+2.2),17,FP,.95,6)
for q in (deckC,deck2,deck3,dry(plazaH)): [row(LineString(z.buffer(2.4).exterior.coords),0,11,FP,.98,5) for z in polys(q)]
for x,y in [(LL.coords[0][0]+u,v) for u,v in ((0,2),(-3,12),(3,20),(-2,30),(2,40),(0,48))]: rem(x,y,2); put(R.choice(FP),x,y,.85,R.uniform(0,6),0,ix=1); [put(R.choice(SG+AG),x+2.6*math.cos(a),y+2.6*math.sin(a),.8,a,0,ix=1) for a in (0,2.1,4.2)]
for a in np.arange(0,6.28,.524): put(AG[0] if int(a*2)%2 else SG[0],20+8.2*math.cos(a),310+8.2*math.sin(a),.9,a,0,ix=1)
for q in med: a,b_,c,d=q.bounds; L_=LineString([((a+c)/2,b_+3),((a+c)/2,d-3)]) if d-b_>c-a else LineString([(a+3,(b_+d)/2),(c-3,(b_+d)/2)]); [(put(R.choice(FP if (L_.interpolate(t).y>330) else PM),L_.interpolate(t).x,L_.interpolate(t).y,.95,R.uniform(0,6),0,ix=1),[put(R.choice(SG),L_.interpolate(t+u).x,L_.interpolate(t+u).y,.8,u,0,ix=1) for u in (3,6)]) for t in np.arange(2,L_.length-7,10) if not(348<L_.interpolate(t).y<384)]
# the even grid of little bushes
nb=0
for j,y in enumerate(np.arange(-36,456,4.7)):
    for i,x in enumerate(np.arange(-136,352,5.4)):
        X_=x+(j%2)*2.7
        if pC.contains(Point(X_,y)) and can(X_,y,1.5,2.1,2.2) and far(X_,y,1.6):
            z=math.sin(X_*.03+1)+math.cos(y*.035); K_=SG if z<.35 else (TU if z<.9 else AG); K_=BO if (i*7+j*3)%29==0 else K_; rem(X_,y,1.4); put(R.choice(K_),X_,y,R.uniform(1.15,1.4),R.uniform(0,6),0,ix=1); nb+=1
for _ in range(5000):   # a few more palms standing in the sand, and loose groups of red rock
    x,y=R.uniform(-134,350),R.uniform(-34,452)
    if pC.contains(Point(x,y)) and can(x,y,2,4.4) and far(x,y,14): add(FP,x,y,R.uniform(.85,1.1),12)
b=B(); nr=0
for _ in range(900):
    x,y=R.uniform(-134,350),R.uniform(-34,452)
    if nr<34 and pC.contains(Point(x,y)) and can(x,y,2.6,4) and far(x,y,3.4): rem(x,y,9); rocks(x,y,R.uniform(1,1.9),5); nr+=1
b.done("rocks"); print("bushes",nb)
for e in [Point(0,0)]: pass
for q in lawnish: row(LineString(dry(q).exterior.coords),0,2.2,SG,.8,1.2,1.4,0) if False else None
row(LineString([(-138,322),(-14,322)]),0,10,PM,.95,6); row(LineString([(-138,287),(-4,287)]),0,10,PM,.95,6); [row(lunc,s*7.6,12,PM,.9,6) for s in (-1,1)]; [row(l,s*19,12,FP,1,6) for l in (LineString([(20,342),(20,470)]),) for s in (-1,1)]
for _ in range(15000):   # the green around it
    x,y=R.uniform(-190,428),R.uniform(-44,516); v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07)
    if camp.buffer(3).contains(Point(x,y)) or (y<224 and x<110) or (57<y<63 and x<116): continue
    if v>-.45 and can(x,y,4.2,4.8) and far(x,y,6.6): add(TR if R.random()<.72 else PM,x,y,R.uniform(.8,1.12),R.uniform(5.8,7))
# lamps, cars
b=B(); LP=[]
def lamp(x,y):
    if can(x,y,.05,1) and all((x-u)**2+(y-v)**2>90 for u,v in LP): LP.append((x,y)); b.cyl(.13,0,5,"skin",cx=x,cy=-y,n=5); b.cyl(.95,5,5.25,"skin","cabn",cx=x,cy=-y,n=12)
for l,w in P5: [lamp(q.interpolate(t).x,q.interpolate(t).y) for q in (par(l,w/2+.7),) for t in np.arange(5,q.length,14)]
for l,o in ((up,6.6),(drive,-6.6)): [lamp(q.interpolate(t).x,q.interpolate(t).y) for q in (par(l,o),) for t in np.arange(8,q.length,26)]
b.done("lamps"); Hr=math.pi/2
for x,y in GTOP: put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi,RZ)
for x,y,r_ in ((-120,299.4,-Hr),(-80,295.2,-Hr),(-110,308.8,Hr),(-20,313,Hr),(5,300,-Hr),(10.8,350,math.pi),(15.4,392,math.pi),(24.6,390,0),(29,430,0),(24.6,452,0),(11,424,math.pi),(100,316.6,Hr),(160,316.6,Hr),(150,311.4,-Hr),(222,311.4,-Hr),(252,316.6,Hr),(134.6,250,0),(134.6,176,0),(129.4,120,math.pi),(134.6,100,0),(129.4,262,math.pi),(147.6,44,0),(147.6,18,0),(147.6,10,0),(143.6,30,0),(118,-2,math.pi),(72.2,250,0),(67.8,262,math.pi),(39,316.6,Hr)): put(R.choice(CR),x,y,1,r_)
exec(open("common_render.py").read())
