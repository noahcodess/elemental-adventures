# ═════════ Azure Palms
b=B()
for n,x,y,w,d,fl,kind in AZ: hblock(b,x,-y,w,d,fl,kind,R); solid.append(S0(x,y,w+1.4,d+1.4))
b.done("azure"); b=B()
low(b,-298,-38-0,0.1,0.1) if False else None
b.box(22,18,5.4,5.9,"teak","teakl",cx=-317,cy=-40); hiproof(b,-317,-40,20,16,5.9,3.4,1.8); [b.box(1.2,1.2,0,5.4,"lime","lime",cx=x,cy=y) for x in (-326.4,-307.6) for y in (-33,-47)]; solid.append(sbox(-328,31,-306,49)); solid.append(sbox(-310,14,-268,62))
# spa: three quiet pavilions around a still pool
for n,x,y,w,d,fl,kind in spa: low(b,x,-y,w,d); cupola(b,x,-y,4.9+min(w,d)*.24-.6,2.6); solid.append(S0(x,y,w+3,d+3))
block(b,sbox(-351.6,121,-346.4,142),0,.35,"deckw","deckw"); plate(b,sbox(-351,121.8,-347,141.2),.4,"poolm"); solid.append(sbox(-352,120,-346,143))
# verandas along the garden side of the right wing, lobby bar, and the open pavilion by the pool
for y in (46,102,156): low(b,-90.6,-y,6,18,3.6,1,rise=1.6,open_=True); solid.append(sbox(-94.4,y-10,-87.4,y+10))
for y in (80,133): low(b,-283,-y,5,16,3.6,.9,rise=1.5,open_=True); solid.append(sbox(-286,y-9,-280,y+9))
low(b,-128,-34,26,11,4,1.8,open_=True); solid.append(sbox(-142,28,-114,40)); low(b,-240,-28,20,8,3.8,1.6,open_=True); solid.append(sbox(-251,23.6,-229,32.6))
# ───────── the lagoon pool, with round planters standing in it like the picture
isl=unary_union([Point(x,y).buffer(rr,24) for x,y,rr in AISL])
for Q,z0 in ((APOOL,.35),(UPOOL,1.0)):
    block(b,Q.buffer(1.3),-.2,z0,"deckw","deckw"); q_=Q.difference(isl.buffer(-.4)); plate(b,q_,z0+.04,"pools"); plate(b,Q.buffer(-3.4).difference(isl.buffer(3)),z0+.07,"poolm"); plate(b,Q.buffer(-8).difference(isl.buffer(5.4)),z0+.1,"poolb"); solid.append(Q.buffer(1.8))
for x,y,rr in AISL: b.cyl(rr,0,1.2,"deckw","deckw",cx=x,cy=-y,n=36); b.cyl(rr-.7,1.2,1.25,"hedge","hedge",cx=x,cy=-y,n=36)
b.done("azpools"); b=B()
waterfall_rocks(b,-243.6,-101.6,R,9,1.5); [b.face([(x,-101.4,1.1),(x+1,-101.4,1.1),(x+1,-100.2,.5),(x,-100.2,.5)],"fall") for x in (-242.5,-241.4)]
# in the picture there are steps and a shallow shelf at the wide end
for i in range(3): b.box(9-i*1.6,1.3,.1,.36-i*.1,"deckw","deckw",cx=sx(-222),cy=-102.6+i*1.2)
# ───────── the long infinity pool on its raised terrace: two levels with glass between them, daybeds in the upper one
TZ=1.7; block(b,terr,-.3,TZ,"lime2","deckw"); block(b,poolN.buffer(.7),TZ-1,TZ+.12,"deckw","deckw"); plate(b,poolN,TZ+.16,"poolm"); plate(b,poolN.buffer(-1.4),TZ+.19,"poolb"); block(b,poolS.buffer(.5).difference(poolN),TZ,TZ+.8,"deckw","deckw"); PS=poolS.difference(poolN.buffer(.5)); plate(b,PS,TZ+.84,"pools"); plate(b,PS.buffer(-1.6),TZ+.87,"poolm")
n=int(INF.length/2.4)
for i in range(2,n-2):
    p,q_=INF.interpolate(i*INF.length/n),INF.interpolate((i+1)*INF.length/n); [b.face([(p.x,-p.y,TZ+.7),(q_.x,-q_.y,TZ+.7),(q_.x,-q_.y,TZ+2),(p.x,-p.y,TZ+2)][::s],"glassr") for s in (1,-1)]; b.cyl(.09,TZ+.6,TZ+2.05,"steel",cx=p.x,cy=-p.y,n=5)
L2=INF.length; sg=1 if infS.interpolate(1).distance(INF.interpolate(1))<9 else 0
for i in range(13):
    t=L2*(.1+.066*i); p=INF.interpolate(t); q_=INF.interpolate(t+.4); dx,dy=q_.x-p.x,q_.y-p.y; l=math.hypot(dx,dy); nx_,ny_=-dy/l,dx/l
    if ny_<0: nx_,ny_=-nx_,-ny_
    if i in (3,9): continue
    daybed(b,p.x+nx_*6.6,-(p.y+ny_*6.6),TZ+.8,math.degrees(math.atan2(-dy,dx)))
b.done("infinity"); solid.append(terr.buffer(.4)); b=B()
# ───────── cabanas, gazebo, fire bowls, stage, dock
CAB=[(-262,-76-0,10,7,90),(-268,-90,8,7,90)]
for x,y,w,d,r_ in ((-263,74,9,6.4,0),(-214,117,10,7,0),(-196,120,9,6.4,0),(-160,108,11,7.4,0),(-139,104,9,6.4,0),(-101,82,8,6,0),(-98,56,7,6,0),(-228,121,8,6,0)): pergola(b,x,-y,w,d,3.3,r_); solid.append(S0(x,y,w+1.6,d+1.6))
hiproof(b,-106,-118,10,10,3.8,2.6,1.6); [b.box(.8,.8,0,3.8,"lime","teak",cx=-106+s*4.4,cy=-118+t_*4.4) for s in (-1,1) for t_ in (-1,1)]; solid.append(Point(-106,118).buffer(7.4))
for x,y in ((-252,40),(-104,96),(-300,-19.6),(-150,-19.6),(-90,-19.6),(-240,-19.6),(-371,113),(-327,113)): b.cyl(1.1,0,.9,"lime","ember",cx=x,cy=-y,n=14); solid.append(Point(x,y).buffer(1.6))
b.box(16,10,0,1,"teak","teakl",cx=-359,cy=24); [tube(b,[(-359+8.4*math.cos(t),24+4.6-k*3,1+7*math.sin(t)) for t in [i/12*3.1416 for i in range(13)]],.28,"teak",6,False) for k in range(4)]
for k in range(3):
    for i in range(12): a,c=i/12*3.1416,(i+1)/12*3.1416; f=lambda t,kk:(-359+8.3*math.cos(t),28.6-kk*3,1+6.9*math.sin(t)); b.face([f(a,k),f(c,k),f(c,k+1),f(a,k+1)],"linen2" if k%2 else "azroof",True)
solid.append(sbox(-368,-30,-350,-18)); [b.box(9,.8,.1,.55,"teak","teakl",cx=-359+s*5.2,cy=16-i*2.6) for i in range(3) for s in (-1,1)]
# boat dock and two restaurants over the water
def pierA(poly,z): block(b,poly,z-.6,z,"teak","teakl"); a,b_,c,d=poly.bounds; [b.cyl(.35,WL,z+.8,"teak","deckw",cx=x,cy=-y,n=7) for x in np.arange(a+.4,c,5) for y in (b_+.3,d-.3)]
# the boat dock is on the far right now, past the end of the beach
DZ=-2.2; plate(b,sbox(-37,-46,-31,-33),lambda x,y:DZ*max(0,min(1,(-33-y)/11)),"teakl"); DK=unary_union([sbox(-37,-68,-31,-45),sbox(-56,-71,-12,-62.5)]); pierA(DK,DZ); solid.append(sbox(-39,-46,-29,-33))
b.T=move(0,0,DZ); hiproof(b,-34,67,28,6,3.9,2,1.5); cupola(b,-34,67,5.4,1.8); [b.cyl(.28,0,3.9,"whiter",cx=-34+x,cy=67+s*2.6,n=8) for x in (-13,-7.8,-2.6,2.6,7.8,13) for s in (-1,1)]; [b.box(4.6,.8,.45,.7,"teak","teakl",cx=-34+x,cy=69) for x in (-10,10)]; b.cyl(.16,0,7,"whiter",cx=-14,cy=63.4,n=6); b.box(3.4,.25,5,7,"azroof","azroof",cx=-15.6,cy=63.2); b.T=None
for x in (-284,-116):
    pierA(sbox(x-15,-62,x+15,-44),-1.6); plate(b,sbox(x-2.4,-46,x+2.4,-32),lambda X,Y:-1.6*max(0,min(1,(-32-Y)/12)),"teakl"); b.T=move(0,0,-1.6); b.box(20,9,0,4,"lime","lime2",cx=x,cy=54); b.wins(b.rect(20,9,x,54),.3,3.7,1,2.4,"glassa","whiter",.94,.94); hiproof(b,x,54,20,9,4.2,2.6,2.2); cupola(b,x,54,6.2,2.2); [b.cyl(.26,0,4.2,"whiter",cx=x-11+i*4.4,cy=48.6,n=8) for i in range(6)]; b.T=None
b.done("azparts")
for x in (-284,-116): [put(UA[i%2],x-12+i*4.8,-46.4,.9,0,-1.6) for i in range(6) if abs(i*4.8-12)>2]
# the swimming beach: two lines of floats and marker posts keep the boats out
b=B(); SW2=SWIM.parallel_offset(3.4,"left"); SW2=SW2 if SW2.centroid.y>SWIM.centroid.y else SWIM.parallel_offset(3.4,"right"); inw=lambda p:water.buffer(-1).contains(p)
for ln,st,rr in ((SWIM,3.4,.95),(SW2,2.2,.5)):
    P=[ln.interpolate(k*st) for k in range(int(ln.length/st)+1)]; P=[p for p in P if inw(p)]
    for k,p in enumerate(P): ball(b,p.x,-p.y,WL+.25,rr,rr,rr,(("orange" if k%2 else "whiter") if rr>.6 else ("red" if k%3==0 else "whiter")),9,6)
    for p,q_ in zip(P,P[1:]):
        if p.distance(q_)<st*1.6: stick(b,(p.x,-p.y,WL+.2),(q_.x,-q_.y,WL+.2),.13,"whiter",4)
for k in range(1,10):
    p=SWIM.interpolate(k*SWIM.length/10)
    if inw(p): b.cyl(.35,WL-1,WL+4.4,"whiter","orange",cx=p.x,cy=-p.y,n=8); b.box(1.9,.2,WL+2.6,WL+4.2,"orange","orange",cx=p.x,cy=-p.y-.3); b.box(1.1,.1,WL+3,WL+3.8,"whiter","whiter",cx=p.x,cy=-p.y-.45); b.cyl(.9,WL,WL+.5,"orange","whiter",cx=p.x,cy=-p.y,n=10)
for x in (-304,-240,-160,-98):   # lifeguard chairs
    z=zat(x,-45); [stick(b,(x+u,45+v,z),(x+u*.6,45+v*.6,z+3),.12,"whiter",4) for u in (-1.1,1.1) for v in (-1,1)]; b.box(1.9,1.7,z+3,z+3.25,"whiter","teakl",cx=x,cy=45); b.box(1.9,.2,z+3.25,z+4.4,"red","red",cx=x,cy=44.2); b.box(2.6,2.4,z+5.4,z+5.6,"red","orange",cx=x,cy=45); [stick(b,(x+u,45+v,z+3),(x+u,45+v,z+5.4),.08,"whiter",4) for u in (-.9,.9) for v in (-.8,.8)]
RF=random.Random(12)
for k in range(46):   # people floating on rings and rafts
    x,y=RF.uniform(-320,-74),RF.uniform(-74,-52); p=Point(x,y)
    if inw(p.buffer(1.6)) and all(abs(x-c)>17 for c in (-284,-116)) and y>-71 and SW2.distance(p)>2.4: c_=RF.choice(("yellow","pink","teal","orange","whiter","red")); ring(b,x,-y,WL+.2,.85,.32,c_,n=12,m=6) if k%3 else b.box(1.1,2.3,WL,WL+.35,c_,"whiter",cx=x,cy=-y)
b.done("swim")
# strings of lights over the pool deck, and market stalls with striped awnings
b=B(); LS=B()
for x0,x1,y in ((-236,-150,31),):
    PL=[x0+(x1-x0)*k/5 for k in range(6)]; [b.cyl(.12,0,5.4,"teak",cx=x,cy=-y+s*6,n=5) for x in PL for s in (-1,1)]
    for k,(xa,xb) in enumerate(zip(PL,PL[1:])):
        for s in (-1,1): P=[(xa+(xb-xa)*t/9,-y+s*6*(1-2*t/9),5.3-1.4*math.sin(t/9*3.1416)) for t in range(10)]; tube(LS,P,.05,"whiter",3,False); [ball(LS,p[0],p[1],p[2]-.2,.36,.36,.36,"warm3",6,4) for p in P[1:-1]]
for k,x in enumerate((-222,-208,-172,-158)):
    c=("red","yellow","teal","orange")[k]; b.box(4.4,2.4,0,1.1,"teak","linen2",cx=x,cy=-24.6); [b.face([(x-2.6+i*.65,-26.6,2.5),(x-2.6+(i+1)*.65,-26.6,2.5),(x-2.6+(i+1)*.65,-23.4,3.3),(x-2.6+i*.65,-23.4,3.3)],c if i%2 else "whiter") for i in range(8)]; [b.cyl(.09,0,2.6,"whiter",cx=x+s*2.4,cy=-26.4,n=4) for s in (-1,1)]; solid.append(sbox(x-3,23,x+3,27))
b.done("market"); LS.done("lights").pass_index=1
# furniture: loungers in soft rows around the pools, sunshades, thatch umbrellas on the sand
hs=prep(unary_union(solid+polys(gard))); PO=[]
for Q,off in ((APOOL,3.6),(UPOOL,3.2)):
    e=Q.buffer(off).simplify(.6).exterior
    for i in range(int(e.length/1.55)):
        p=e.interpolate(i*1.55); q_=e.interpolate((i*1.55+.3)%e.length)
        if i%11>7 or hs.intersects(p.buffer(1.0)): continue
        dx,dy=q_.x-p.x,-(q_.y-p.y); c=Q.centroid; a=math.atan2(dy,dx); nx_,ny_=-math.sin(a),math.cos(a); a=a if (nx_*(p.x-c.x)+ny_*-(p.y-c.y))>0 else a+math.pi; put(LG,p.x,p.y,.92,a); PO.append((p.x,p.y))
        if i%11==3: w_=Q.buffer(off+2.2).exterior; o_=w_.interpolate(w_.project(p)); put(UV[(i//11)%5],o_.x,o_.y,1.15,0) if not hs.intersects(o_.buffer(1.2)) else None
e=infS.parallel_offset(8.4,"left"); e=e if e.centroid.y>infS.centroid.y else infS.parallel_offset(8.4,"right")
for i in range(int(e.length/2.1)):
    p=e.interpolate(i*2.1)
    if i%9<6 and terr.buffer(-1.6).contains(p): put(LG,p.x,p.y,.9,0,TZ)
    elif i%9==7 and terr.buffer(-1.6).contains(p): put(PB,p.x,p.y,1,0,TZ)
bp=beach.buffer(-2.2)
HUT=[]; b=B()   # little painted beach huts: juice, jerk chicken, patties, rentals
for k,x in enumerate((-306,-262,-240,-214,-184,-160,-138,-92)):
    c=("yellow","cas1","teal","pinkl","lime3","orange","skyb","yellow")[k]; z=zat(x,-36); HUT.append((x,-36)); b.T=move(x,36,z,0); b.box(4.8,4,0,2.9,c,c); b.face([(-1.8,-2.06,1),(1.8,-2.06,1),(1.8,-2.06,2.4),(-1.8,-2.06,2.4)],"warm3"); b.box(4.2,1,.9,1.1,"whiter","teakl",cy=-2.4); hiproof(b,0,0,4.8,4,2.9,1.5,1.1,(c,c)); b.T=None
b.done("huts")
for i,x in enumerate(np.arange(-318,-70,8.6)):
    for y in (-41,-34.6,-28.2):
        if bp.contains(Point(x,y)) and not any(abs(x-c)<4 for c in (-284,-116)) and not any(abs(x+(y>-30 or y<-40)*3.4-u)<5.2 and -41<y<-31 for u,v in HUT): put(TH,x+(y>-30 or y<-40)*3.4,y,.95,0,zat(x,y)); [put(LG,x+(y>-30 or y<-40)*3.4+s*1.6,y+1.2,.85,math.pi,zat(x,y)) for s in (-1,1)]
fnt(-345,40,4.2,0,False)
for x in (-352,-338): turnshelter(x,62.6,10,0)
turnshelter(-352,16.4,9,180); bus(-352,57,0,"teal")
b=B(); b.box(18,1.2,0,1.2,"lime","lime2",cx=-376,cy=-27.6); b.box(15,.7,1.2,4,"lime","lime2",cx=-376,cy=-27.6); b.box(13.4,.2,1.7,3.5,"azroof",cx=-376,cy=-28.1); solid.append(sbox(-386,26,-366,29.4)); b.done("az sign")
