# ═════════ every fountain in Celestial Park
# ── The Orrery Fountain: a golden sun, brass orbits with glass planets, and jets that reach in from the edge like rays
ox,oy=OR; b=B(ox,oy); block(b,Point(0,0).buffer(ORR+1.5,64).difference(Point(0,0).buffer(ORR+.2,64)),0,.7,"cst2","cst3"); ring(b,0,0,.74,ORR+.85,.10,"cgold",n=90,m=4)
b.cyl(5.2,0,.5,"cst2","cst3",n=40); b.cyl(4.2,.5,1.5,"cst2","cst3",n=36); b.cyl(3.9,1.5,1.55,"cpool2","cpool2",n=36); b.cyl(2.2,1.5,2.7,"cst3","cst3",n=26,r1=1.6); b.cyl(1.0,2.7,4.8,"cbrs","cgold",n=16,r1=.8); spill(b,0,0,4.2,1.55,4.95,.55,34)
ball(b,0,0,6.9,2.5,2.5,2.5,"cgold",28,18); [tube(b,[(2.5*math.cos(a)*.98,2.5*math.sin(a)*.98,6.9),((4.4 if i%2==0 else 3.5)*math.cos(a),(4.4 if i%2==0 else 3.5)*math.sin(a),6.9)],[.34,.03],"cgold",5) for i,a in enumerate(np.linspace(0,6.2832,20,endpoint=False))]; ring(b,0,0,6.9,2.72,.12,"cbrs",n=36,m=5)
b.T=move(0,0,6.9,20,24); ring(b,0,0,0,5.4,.14,"cgold",n=60,m=5); b.T=move(0,0,6.9,110,-30); ring(b,0,0,0,6.1,.12,"cbrs",n=60,m=5); b.T=None
PLN_=[(8.6,.75,"cor",30,None),(12.2,1.15,"cpool2",200,None),(12.2,.5,"cst3",236,None),(15.9,1.0,"cred2",318,None),(19.8,1.95,"cviol",118,"cgold"),(19.8,.85,"cteal",285,None),(23.6,1.5,"cblue",62,"cwhi"),(23.6,1.05,"cpk",172,None)]
for r_ in (8.6,12.2,15.9,19.8,23.6): ring(b,0,0,1.15,r_,.15,"cgold",n=110,m=5); [b.cyl(.09,0,1.15,"cbrs",cx=r_*math.cos(a),cy=r_*math.sin(a),n=5) for a in np.arange(.2,6.3,.7854)]
for r_,q_,m_,a_,rg in PLN_: a=math.radians(a_); x,y=r_*math.cos(a),r_*math.sin(a); b.cyl(.13,0,1.3,"cbrs",cx=x,cy=y,n=6); sphere_(b,x,y,1.3+q_,q_,m_,rg)
for i in range(36):   # the rays
    a=i*6.2832/36; arc(b,26.5*math.cos(a),26.5*math.sin(a),21.4*math.cos(a),21.4*math.sin(a),3.2,.12)
for i in range(18): a=i*.3491+.13; jet(b,14.0*math.cos(a),14.0*math.sin(a),3.0+1.2*math.sin(i*1.396),.10)
for i in range(8): a=i*.7854+.39; jet(b,17.9*math.cos(a),17.9*math.sin(a),10.5,.22)
[jet(b,5.9*math.cos(a),5.9*math.sin(a),2.6,.09) for a in np.arange(0,6.2,.42)]
b.done("orrery"); solid.append(Point(ox,oy).buffer(ORR+1.6))
for i in range(12): a=i*.5236; mlamp(ox+31.0*math.cos(a),oy+31.0*math.sin(a),0,3.6)
b=B()   # round benches facing the water
for i in range(24):
    a=i*.2618+.1309
    if min(abs((math.degrees(a)-q+180)%360-180) for q in (90,270,176,353,130))<9: continue
    cbench(b,ox+40.3*math.cos(a),oy+40.3*math.sin(a),math.degrees(math.atan2(-math.cos(a),-math.sin(a))),2.6)
b.done("benches")
# ── the Eclipse pool: jets right up against the windows, and long arcs from the banks
b=B(); curb(b,ECP); EC_=(120,96); lb=LineString(list(ECP.buffer(-1.0).exterior.coords)); RB_=[(EC_[0],EC_[1],15.2),(105.6,107.6,7.6)]
rfree=lambda x,y,d=0:all(math.hypot(x-u,y-v)>r+d for u,v,r in RB_)
for i,t in enumerate(np.arange(0,lb.length,2.5)):
    p=lb.interpolate(t); dx,dy=EC_[0]-p.x,EC_[1]-p.y; l=math.hypot(dx,dy); r_=min(6.5,max(0,l-19.5))
    if r_>2 and rfree(p.x,p.y,1.5) and rfree(p.x+dx/l*r_,p.y+dy/l*r_,1): arc(b,p.x,p.y,p.x+dx/l*r_,p.y+dy/l*r_,2.4+r_*.42,.12)
for (u,v,r),n_ in zip(RB_,(46,22)):
    for i in range(n_):
        a=i*6.2832/n_; x,y=u+(r+1.25)*math.cos(a),v+(r+1.25)*math.sin(a)
        if ECP.buffer(-.6).contains(Point(x,y)) and all(math.hypot(x-p,y-q)>s+.8 for p,q,s in RB_): jet(b,x,y,3.4+1.5*math.sin(i*1.05),.12)
b.done("eclipsepool"); solid.append(ECP.buffer(.9))
# the brook under the walkway, over little falls, into the lily pond
b=B(); 
for x,y,w_ in ((66,111,5.6),(59.5,112.6,6.2)):   # two low falls
    for k in range(9): ball(b,x+CQ.uniform(-.5,.5),-(y-w_/2+w_*k/8),.1,.8,.6,CQ.uniform(.4,.7),CQ.choice(("rka","rkc","rkb")),6,4)
    [tube(J_(b),[(x+.4,-(y-w_/2.6+w_*k/13),.55),(x-.5,-(y-w_/2.6+w_*k/13),.4),(x-1.0,-(y-w_/2.6+w_*k/13),.02)],.13,"jet",4,False) for k in range(10)]
for z in polys(U([LIL,STM.difference(PW.buffer(5.4))])):
    for t in np.arange(0,z.exterior.length,1.5):
        p=z.exterior.interpolate(t)
        if not paths.buffer(.4).contains(p) and not ECP.buffer(1.6).contains(p) and CQ.random()<.78: r=CQ.uniform(.45,1.1); ball(b,p.x,-p.y,.05,r,r*.75,r*.6,CQ.choice(("rka","rkc","rkb","moss")),7,4)
[jet(b,x,y,h,.1) for x,y,h in ((26,112,4.2),(31,120,3.2),(23,122,3.2),(38,108,2.6),(20,108,2.4))]
for s in (-1,1): L_=[(76.4+s*5.0-.6,-(111.3+q)) for q in np.linspace(-4,4,9)]; [b.cyl(.09,0,1.1,"cwhi",cx=u,cy=v,n=5) for u,v in L_]; tube(b,[(u,v,1.1) for u,v in L_],.09,"cgold",5)
b.done("lilypond"); solid+=[LIL,STM.difference(PW.buffer(5.4))]
# ── the two long canals beside the main walk, with jets that jump from one end to the other
b=B()
for c in CAN:
    curb(b,c,.6,.5); q=c.minimum_rotated_rectangle; y0,y1=c.bounds[1]+1.6,c.bounds[3]-1.6; xm=lambda y:(lambda s:(s.bounds[0]+s.bounds[2])/2)(c.intersection(LineString([(100,y),(240,y)])))
    n_=8; Y_=np.linspace(y0,y1,n_+1); [arc(b,xm(a),a,xm(e),e,3.2,.13) for a,e in zip(Y_,Y_[1:])]; [jet(b,xm(a),a,1.5,.09) for a in Y_]
    solid.append(c.buffer(.6))
b.done("canals")
# ── the comet fountain by Pizza Star: a star on a post, and a tail of arcs that swings around the pool
cx_,cy_=59,71; b=B(cx_,cy_); P0=Point(0,0).buffer(12.4,48); block(b,P0.buffer(.85).difference(P0),0,.62,"cst2","cst3"); b.cyl(2.6,0,.9,"cst2","cst3",cx=4.2,cy=2.4,n=24); b.cyl(.3,.9,4.6,"cbrs","cbrs",cx=4.2,cy=2.4,n=10,r1=.2); star3(b,4.2,2.4,6.0,1.9,.5,yaw=25)
for k in range(5):
    r_=3.6+k*1.75; A=np.linspace(-.5-.10*k,3.5+.05*k,7+k*2); [arc(b,4.2*(1-k/5)+r_*math.cos(a0),-2.4*(1-k/5)+r_*math.sin(a0),4.2*(1-k/5)+r_*math.cos(a1),-2.4*(1-k/5)+r_*math.sin(a1),2.9-.28*k,.12) for a0,a1 in zip(A,A[1:])]
[jet(b,11.0*math.cos(a),11.0*math.sin(a),1.9,.09) for a in np.arange(3.7,6.0,.3)]; b.done("comet"); solid.append(Point(cx_,cy_).buffer(13.2))
# ── three moons: three stone bowls that spill into each other, new, half and full
cx_,cy_=105,231; b=B(cx_,cy_); P0=Point(0,0).buffer(12.2,48); block(b,P0.buffer(.85).difference(P0),0,.62,"cst2","cst3")
for x,y,r_,z_ in ((0,-1.6,4.4,4.4),(-5.4,3.4,3.3,2.9),(5.2,4.2,2.8,2.0)): b.cyl(r_*.34,0,z_-.4,"cst2","cst3",cx=x,cy=-y,n=16); bowl(b,x,y,r_,z_); spill(b,x,y,r_,z_,r_+.7,.1,30); jet(b,x,y,z_*.9,.17,z_); ring(b,x,-y,z_+.06,r_*.98,.09,"cgold",n=40,m=4)
[arc(b,11.4*math.cos(a),11.4*math.sin(a),7.9*math.cos(a),7.9*math.sin(a),2.2,.1) for a in np.arange(0,6.28,.2618)]; b.done("moons"); solid.append(Point(cx_,cy_).buffer(13.1))
# ── the long reflecting pool: arcs crossing over it from both sides, like a ceiling of water
x0,y0,x1,y1=RPL.bounds; b=B(); curb(b,RPL,.8,.55)
for i,x in enumerate(np.arange(x0+3,x1-2,2.9)): arc(b,x,y0+1,x,(y0+y1)/2-1.6,3.2,.12); arc(b,x,y1-1,x,(y0+y1)/2+1.6,3.2,.12)
[jet(b,x,(y0+y1)/2,3.0+2.4*math.sin((x-x0)/(x1-x0)*math.pi),.14) for x in np.arange(x0+7,x1-5,5.6)]; b.done("reflect"); solid.append(RPL.buffer(.8))
b=B(); curb(b,CPL,.7,.55); [jet(b,x,y,h,.1) for x,y,h in ((301,17,3.6),(305,13,2.6),(298,21,2.6),(306,20,2.2),(299,13,2.2))]; b.done("cafepool"); solid.append(CPL.buffer(.7))
# ── the crescent in the walled garden: low and quiet
b=B(); curb(b,CRES,.6,.5); [jet(b,217+11*math.cos(a)*.98,81+9.2*math.sin(a),1.5,.08) for a in np.arange(1.5,4.6,.28)]; ball(b,221.6,-79,1.5,1.5,1.5,1.5,"orb",18,12); b.cyl(1.0,0,.3,"cst3","cst3",cx=221.6,cy=-79,n=18); b.done("crescent"); solid+=[CRES.buffer(.6),Point(221.6,79).buffer(1.2)]
# ── jets that come right out of the ground, for running through
b=B(); [jet(b,sx_+q*math.cos(a),sy_+q*math.sin(a),h,.11,.05) for q,n_,h in ((8.6,16,2.3),(5.4,8,3.6)) for a in np.linspace(0,6.2832,n_,endpoint=False)]; jet(b,sx_,sy_,5.6,.2,.05)
for (c,a,b_),n_ in zip(NODES[:5],(12,9,10,12,7)): [jet(b,c[0]+(a-2.4)*.52*math.cos(t),c[1]+(b_-2.2)*.52*math.sin(t),1.7,.09,.05) for t in np.linspace(0,6.2832,n_,endpoint=False)]
for x,y in ((174.6,214),(174.2,238),(171.4,262),(167,314),(167.4,328)): [jet(b,x+1.5*math.cos(t),y+1.5*math.sin(t),1.3,.08,.05) for t in np.arange(0,6.2,1.257)]; jet(b,x,y,2.5,.12,.05)
for x,y in ((MLT[i].centroid.x,MLT[i].centroid.y) for i in ()): pass
b.done("popjets")
# ── the smaller ones, one in every open corner
for x,y,r_,k_ in FTN:
    b=B(x,y); P0=Point(0,0).buffer(r_,40); block(b,P0.buffer(.75).difference(P0),0,.6,"cst2","cst3")
    if k_=="tier":
        b.cyl(.8,0,2.0,"cst2","cst3",n=14); bowl(b,0,0,r_*.52,2.3,.5); spill(b,0,0,r_*.52,2.3,r_*.62,.1,22); b.cyl(.35,2.3,3.6,"cst3","cst3",n=10); bowl(b,0,0,r_*.24,3.9,.4); spill(b,0,0,r_*.24,3.9,r_*.3,2.4,12); jet(b,0,0,2.0,.12,3.9); [arc(b,(r_-.7)*math.cos(a),(r_-.7)*math.sin(a),r_*.66*math.cos(a),r_*.66*math.sin(a),1.3,.08) for a in np.arange(0,6.2,.3927)]
    elif k_=="dand":   # a ball of water, like a dandelion or a far-off star
        z_=3.9; b.cyl(.2,0,z_,"cbrs","cbrs",n=8); ball(b,0,0,z_,.5,.5,.5,"cgold",10,8)
        for i in range(70): f=math.acos(1-2*(i+.5)/70); a=i*2.39996; d=Vector((math.sin(f)*math.cos(a),math.sin(f)*math.sin(a),math.cos(f))); p=Vector((0,0,z_))+d*2.7; tube(J_(b),[(0,0,z_),tuple(p)],[.03,.045],"jet",3,False); ball(J_(b),*p,.27,.27,.12,"jet",6,3)
        [jet(b,(r_-1.2)*math.cos(a),(r_-1.2)*math.sin(a),1.6,.08) for a in np.arange(0,6.2,.3927)]
    else:
        star3(b,0,0,.75,r_*.62,.5,"cst3",flat=True); [jet(b,r_*.56*math.cos(a+math.pi/2),-r_*.56*math.sin(a+math.pi/2),2.6,.11,.9) for a in np.arange(0,6.2,1.2566)]; jet(b,0,0,5.0,.18,1.0); [arc(b,(r_-.6)*math.cos(a),(r_-.6)*math.sin(a),(r_*.62)*math.cos(a+.35),(r_*.62)*math.sin(a+.35),1.6,.09) for a in np.arange(0,6.2,.4189)]
    b.done("fount"); solid.append(Point(x,y).buffer(r_+.8))
# ── three pools that step down the west side, with a wall of water between them
for (x,y,r_),z_ in zip(MET,(1.6,.9,.3)):
    b=B(x,y); q=ell(0,0,r_,r_*.86); block(b,q.buffer(.8).difference(q),0,.62,"cst2","cst3"); [arc(b,(r_-.8)*math.cos(a),(r_-.8)*.86*math.sin(a),r_*.42*math.cos(a),r_*.36*math.sin(a),2.0,.1) for a in np.arange(0,6.2,.349)]; jet(b,0,0,5.2-r_*.2,.18); [jet(b,r_*.3*math.cos(a),r_*.3*math.sin(a),2.6,.1) for a in np.arange(.3,6.3,1.05)]; b.done("step"); solid.append(ell(x,y,r_+.8,r_*.86+.8))
def cascade(b,x,y0,y1,wd,z0,z1,n,k):   # water running down k little steps of rock, streaky, never one flat sheet
    for s in range(k):
        ya,yb=y0+(y1-y0)*s/k,y0+(y1-y0)*(s+1)/k; za,zb=z0+(z1-z0)*s/k,z0+(z1-z0)*(s+1)/k
        for i in range(n): u=x+wd*((i+.5)/n-.5)+CQ.uniform(-.12,.12); q=CQ.uniform(.75,1.1); tube(J_(b),[(u,-ya,za),(u+CQ.uniform(-.1,.1),-(ya+(yb-ya)*.45),za-.12),(u+CQ.uniform(-.2,.2),-(ya+(yb-ya)*q),zb)],[.10,.13,.05],CQ.choice(("jet","jet","cpool2","gls0")),4,False)
        for i in range(int(wd*1.3)): ball(b,x+wd*(CQ.random()-.5)*1.25,-(yb-.1),zb*.5,.6,.45,max(.3,zb*.6),CQ.choice(("rka","rkc","rkb")),6,4)
b=B()
for (x0_,y0_),(x1_,y1_) in (((17.4,206),(15.6,213.6)),((17.6,228.6),(20.6,236))): [tube(J_(b),[(x0_+(x1_-x0_)*t+q*.62+.12*math.sin(9*t+q),-(y0_+(y1_-y0_)*t),.62-.34*t) for t in np.linspace(0,1,5)],[.03,.09,.05,.09,.03],"jet",4,False) for q in (-2.6,-1.3,0,1.2,2.5)]
b.done("falls")
# ── out in the lagoon and along the river: fans and small jets, with moon lamps floating between them
b=B()
for xa,xb in ((3,138),(205,335)):   # a chain of arches along the shore, a tall jet wherever two of them meet
    X_=np.linspace(xa,xb,round((xb-xa)/8.2)+1); Y_=[363.4+1.2*math.sin(x*.07) for x in X_]
    [arc(b,p,q,u,v,3.3,.15,WL+.15,WL+.1,13) for p,q,u,v in zip(X_,Y_,X_[1:],Y_[1:])]; [arc(b,u,v+1.7,p,q+1.7,2.0,.09,WL+.15,WL+.1,11) for p,q,u,v in zip(X_,Y_,X_[1:],Y_[1:])]; [jet(b,x,y,5.6 if k%2 else 3.8,.18,WL+.1) for k,(x,y) in enumerate(zip(X_,Y_))]
for t in np.arange(26,RIVL.length-6,5.6):
    p=RIVL.interpolate(t); q=RIVL.interpolate(t+1); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
    for s in (-1,1):
        w_=0
        while RIV.contains(Point(p.x+nx*s*(w_+1),p.y+ny*s*(w_+1))) and w_<30: w_+=1
        arc(b,p.x+nx*s*(w_-1.2),p.y+ny*s*(w_-1.2),p.x+nx*s*(w_-6.4),p.y+ny*s*(w_-6.4),2.1,.10,WL+.2,WL+.1)
for k in range(26): x=374+CQ.uniform(-10,10); ball(b,x,-(126+.10*(x-374)**2*.4+CQ.uniform(-1.5,1.5)),.4,CQ.uniform(1.1,2.3),CQ.uniform(.9,1.6),CQ.uniform(1.0,2.4),CQ.choice(("rka","rkc","rkb","moss")),8,5)
# where the river starts: three little pools up in the rocks, each one pouring into the next
for (x,y,rx,ry,z),(lx,ly,lz) in zip(((371.6,116.2,4.6,2.7,3.6),(375.6,121.8,5.4,2.9,2.3),(373.2,127.6,6.0,3.0,1.0)),((373.6,119.2,2.3),(374.4,124.8,1.0),(373.4,131.6,WL))):
    block(b,ell(x,y,rx+.7,ry+.6),-.3,z-.12,"rkb","rka"); b.cyl(1,z-.1,z,"rka","cpool2",cx=x,cy=-y,n=4) if 0 else plate(b,ell(x,y,rx,ry),z,"cpool2")
    for a in np.arange(0,6.28,.36):
        if abs((a-math.pi/2+math.pi)%6.283-math.pi)>.52: r=CQ.uniform(.6,1.25); ball(b,x+(rx+.5)*math.cos(a),-(y+(ry+.4)*math.sin(a)),z-.25,r,r*.8,r*.75,CQ.choice(("rka","rkc","rkb","moss")),7,5)
    wd=rx*.95; n=18
    for i in range(n):
        u0,u1=x-wd/2+wd*i/n,x-wd/2+wd*(i+1)/n; yl=y+ry*.93; J_(b).face([(u0,-ly-.1*math.sin(i*1.7),lz),(u1,-ly-.1*math.sin(i*1.7),lz),(u1,-yl,z+.05),(u0,-yl,z+.05)],("jet","gls2","jet","cpool2","jet","gls0")[(i*7+int(x))%6])
    [ball(J_(b),x-wd/2+wd*CQ.random(),-ly-CQ.uniform(-.1,.7),lz+.05,CQ.uniform(.25,.5),CQ.uniform(.2,.4),.16,"foamw",7,3) for _ in range(16)]
b.done("lagoonjets"); solid.append(ell(373.4,122,8.6,9.6))
