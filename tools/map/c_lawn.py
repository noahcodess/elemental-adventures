# ═════════ lawns, grills, courts, shelters, lamps, benches and people
LQ=random.Random(91)
# ── Starfield Grills: every square of grass has its own grill, a table and a bit of shade
b=B(); GP_=[t.centroid for t in GRT if t.area>90]; sm=0
def grill(b,x,y): y=-y; b.box(1.0,.7,0,.9,"cst2","cst2",cx=x,cy=y); b.box(1.2,.85,.9,1.12,"iron2","coal",cx=x,cy=y); [b.box(1.1,.04,1.13,1.17,"metal","metal",cx=x,cy=y+q) for q in (-.28,-.14,0,.14,.28)]; b.box(1.25,.1,1.1,1.6,"iron2","iron2",cx=x,cy=y+.42)
def ptable(b,x,y,yaw=0): T0=getattr(b,"T",None); b.T=move(x,-y,0,yaw); b.box(2.2,.95,.72,.82,"wood","wood"); [b.box(2.2,.4,.42,.5,"wood","wood",cy=s*.95) for s in (-1,1)]; [b.box(.1,1.9,.3,.42,"cirn","cirn",cx=s*.8) for s in (-1,1)]; [b.box(.1,.1,0,.75,"cirn","cirn",cx=s*.8) for s in (-1,1)]; b.T=T0
for i,p in enumerate(GP_):
    s=1 if i%2 else -1; grill(b,p.x+s*3.2,p.y-2.6); ptable(b,p.x-s*1.4,p.y+.8,LQ.uniform(-12,12)); solid+=[Point(p.x+s*3.2,p.y-2.6).buffer(.9),Point(p.x-s*1.4,p.y+.8).buffer(1.7)]
    if i%3!=1: parasol(b,p.x+s*2.2,p.y+2.6,("cnv","cteal","cor")[i%3],"cwhi",1.5); solid.append(Point(p.x+s*2.2,p.y+2.6).buffer(1.6))
    if i%4==0: [ball(b,p.x+s*3.2+.25*k,-(p.y-2.6)+.1*k,2.0+.7*k,.28+.13*k,.28+.13*k,.3+.1*k,"smk",7,5) for k in range(4)]
b.done("grills")
for x,y in ((66.6,206.5),(117.4,155.4)): b=B(x,y); b.box(10,7,0,.12,"cst2","cst3"); [b.cyl(.16,0,3.4,"cwhi",cx=q,cy=r,n=7) for q in (-4.4,0,4.4) for r in (-3,3)]; b.hip(10,7,3.4,2.2,"cteal",o=.7); [ptable(b,q,0,90) for q in (-2.8,2.8)]; b.done("shelter"); solid.append(sbox(x-5.4,y-4,x+5.4,y+4))
# ── courts: hoops, lights, a low fence and seats
b=B()
for (x,y) in CRT:
    for s in (-1,1): Y_=-(y+s*14.6); b.cyl(.16,0,3.2,"cirn",cx=x,cy=Y_,n=7); stick(b,(x,Y_,3.2),(x,Y_+s*1.4,3.5),.12,"cirn"); b.box(1.8,.1,2.9,4.0,"cwhi","cwhi",cx=x,cy=Y_+s*1.4); ring(b,x,Y_+s*1.85,3.05,.3,.05,"cor",n=12,m=4); [tube(b,[(x+.3*math.cos(t),Y_+s*1.85+.3*math.sin(t),3.05),(x+.17*math.cos(t),Y_+s*1.85+.17*math.sin(t),2.5)],.025,"cwhi",3,False) for t in np.arange(0,6.2,.785)]
x0,y0,x1,y1=COURT.bounds
for z in polys(COURT.buffer(.3)):
    l=z.exterior; P_=[l.interpolate(t) for t in np.arange(0,l.length,3)]; P_=[p for p in P_ if not (abs(p.y-168)<3 and (p.x<x0+1 or p.x>x1-1))]; [b.cyl(.06,0,1.3,"cirn",cx=p.x,cy=-p.y,n=5) for p in P_]; [tube(b,[(p.x,-p.y,1.3),(q.x,-q.y,1.3)],.05,"cgold",4,False) for p,q in zip(P_,P_[1:]) if p.distance(q)<4]
for x,y in ((x0-1,y0-1),(x1+1,y0-1),(x0-1,y1+1),(x1+1,y1+1),((x0+x1)/2,y0-1),((x0+x1)/2,y1+1)): b.cyl(.16,0,9.5,"cirn",cx=x,cy=-y,n=8,r1=.1); b.box(1.8,.3,9.2,9.9,"cirn","cirn",cx=x,cy=-y); [b.box(.7,.1,9.3,9.8,"orb","orb",cx=x+q,cy=-y-.2) for q in (-.45,.45)]; solid.append(Point(x,y).buffer(.5))
for k in range(3): b.box(3.0-0*k,22-0*k,0,.45*(k+1),"cst2","cst3",cx=(CRT[0][0]+CRT[1][0])/2,cy=-168.6) if k==0 else [b.box(.9,22,0,.45*(k+1),"cst2","wood",cx=(CRT[0][0]+CRT[1][0])/2+s*(.0),cy=-168.6) for s in (0,)]
b.done("courts"); solid.append(COURT)
# ── shelters with sliced domes, all along the walks
KI_=[(148,70,3.0,0),(190,66.6,2.6,1),(62,140,3.2,0),(98,140.6,2.8,2),(243,118,3.4,1),(293,122,3.0,0),(66,262,3.2,2),(118,303,3.2,0),(186,284,3.0,1),(208,286.6,2.6,0),(311,152,2.8,2),(307,262,3.4,0),(338,216,3.0,1),(341.4,284,3.0,0),(230,300-20.4+30,0,0),(34,262,2.8,1),(284,308,3.2,2),(140,310,3.2,1),(290,240.6-60,0,0),(108,176+20,0,0)]
for x,y,r_,c_ in KI_:
    if r_ and not paths.buffer(-.2).intersects(Point(x,y).buffer(r_*.8)) and not any(s.intersects(Point(x,y).buffer(r_)) for s in solid): kiosk(x,y,r_,(("cteal","cteald"),("cnv","cnv2"),("cst3","cor"))[c_])
# ── lamps every few steps, benches between them, and flower pots at the round plazas
LPQ=[MAIN,SOUTH,PW,PE,WO,EO,HG,INN,RWK,LPR]; WDT=[8,6.8,4.9,4.9,4.8,4.8,4.6,3.4,2.7,3.4]; clear=U([Point(OR).buffer(43)]); b=B(); nl=0
for l,w_ in zip(LPQ,WDT):
    for i,t in enumerate(np.arange(7,l.length-4,11.5)):
        for s in ((-1,1) if w_>4.7 else ((-1,1)[i%2],)):
            p,q=l.interpolate(t),l.interpolate(min(l.length,t+.5)); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; x,y=p.x-dy/n_*s*(w_+.9),p.y+dx/n_*s*(w_+.9)
            if clear.contains(Point(x,y)) or SEA.buffer(1).contains(Point(x,y)) or paths.buffer(-.5).contains(Point(x,y)) or any(k.contains(Point(x,y)) for k in solid): continue
            mlamp(x,y,0,4.0); nl+=1
            t2=t+5.7
            if t2<l.length-4 and (i+(s>0))%2==0:
                p,q=l.interpolate(t2),l.interpolate(min(l.length,t2+.5)); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; ux,uy=-dy/n_*s,dx/n_*s; x,y=p.x+ux*(w_+1.0),p.y+uy*(w_+1.0)
                if not (clear.contains(Point(x,y)) or SEA.buffer(1).contains(Point(x,y)) or paths.buffer(-.8).contains(Point(x,y)) or any(k.contains(Point(x,y).buffer(1)) for k in solid)): cbench(b,x,y,math.degrees(math.atan2(-ux,-uy))); solid.append(Point(x,y).buffer(1.1))
b.done("benches")
# ── a railing along the lagoon
b=B(); l=LPR.parallel_offset(3.1,"right" if LPR.parallel_offset(3,"right").centroid.y>LPR.centroid.y else "left"); P_=[l.interpolate(t) for t in np.arange(0,l.length,2.4)]; P_=[p for p in P_ if not 142<p.x<198]
[b.cyl(.06,0,1.1,"cwhi",cx=p.x,cy=-p.y,n=5) for p in P_]; [tube(b,[(p.x,-p.y,z),(q.x,-q.y,z)],.05,m,4,False) for p,q in zip(P_,P_[1:]) if p.distance(q)<3 for z,m in ((1.1,"cgold"),(.6,"cwhi"))]; b.done("rail")
# ── picnic blankets, umbrellas, frisbees and a couple of soccer balls on the big lawns
b=B(); BL=("red","cnv","cteal","cor","cpk","yellow","purple","cwhi")
for t in MLT+SLT:
    if t.area<90: continue
    x0,y0,x1,y1=t.bounds; q_=t.buffer(-2)
    for _ in range(LQ.choice((1,2,2,3))):
        x,y=LQ.uniform(x0,x1),LQ.uniform(y0,y1)
        if not q_.contains(Point(x,y)): continue
        a=LQ.uniform(0,90); m,m2=LQ.sample(BL,2); b.T=move(x,-y,0,a); b.box(2.3,2.0,0,.05,m,m); [b.box(2.3,.22,.05,.065,m2,m2,cy=v) for v in (-.7,0,.7)]; b.box(.55,.4,.05,.4,"wood","wood",cx=.6,cy=.4); [(b.cyl(.22,.05,.75,LQ.choice(BL),cx=u,cy=v,n=6),ball(b,u,v,.92,.18,.18,.2,LQ.choice(("peach","woodd","sandy")),6,4)) for u,v in ((-.6,.3),(.1,-.5),(-.5,-.5))[:LQ.choice((2,3))]]; b.T=None
        if LQ.random()<.22: parasol(b,x+1.6,y-1.4,m,"cwhi",1.3,2.0)
    if LQ.random()<.4: x,y=t.centroid.x+LQ.uniform(-3,3),t.centroid.y+LQ.uniform(-3,3); ball(b,x,-y,.18,.18,.18,.18,"cwhi",7,5)
b.done("blankets")
for t in MLT+SLT+GRT: people(t.centroid.x,t.centroid.y,4.5,4.5,LQ.choice((1,3,4,6)),t)
people(*OR,30,30,170,Point(OR).buffer(42).difference(Point(OR).buffer(31)))
for l,n_ in ((MAIN,70),(SOUTH,60),(PW,55),(PE,55),(WO,60),(EO,60),(HG,14),(INN,26),(RWK,26),(LPR,50)):
    for k in range(int(n_/5)): p=l.interpolate(LQ.uniform(0,l.length)); people(p.x,p.y,4,4,LQ.choice((3,4,5,7)),paths)
for x,y,s_,n_ in ((169,24,18,44),(90,55,16,24),(38,64,9,22),(146,240,13,26),(233,40,9,14),(272,60,9,18),(170,350,12,18),(217,81,14,14)): people(x,y,s_,s_*.6,n_,paths.union(ell(*GEC)))
for x,y in CRT: people(x,y,4,8,8,COURT)
print("lamps",nl)
