# ═════════ lawns, grills, shelters, lamps, benches and people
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
for x,y in ((141.6,232),): b=B(x,y); b.box(11,7,0,.12,"lime2","trimw"); [b.cyl(.16,0,3.4,"trimw",cx=q,cy=r,n=7) for q in (-4.4,0,4.4) for r in (-3,3)]; b.hip(11,7,3.4,2.2,"teals",o=.7,flat=.2); [ptable(b,q,0,90) for q in (-2.8,2.8)]; b.done("shelter"); solid.append(sbox(x-5.9,y-4,x+5.9,y+4))
# ── lamps every few steps, benches between them, and flower pots at the round plazas
LPQ=[MAIN,SOUTH,LOOPL,WS,ES,HG,RWK,LPW,LPE]; WDT=[9,7,5,4,4,4.8,2.8,3.2,3.2]; clear=U([Point(OR).buffer(43)]); b=B(); nl=0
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
b=B()
for l,xa,xb in ((LPW,64,158),(LPE,246,338)):
    P_=[(x,348.4) for x in np.arange(xa,xb,2.4)]; [b.cyl(.06,0,1.1,"cwhi",cx=x,cy=-y,n=5) for x,y in P_]; [tube(b,[(P_[0][0],-348.4,z),(P_[-1][0],-348.4,z)],.05,m,4,False) for z,m in ((1.1,"cgold"),(.6,"cwhi"))]
b.done("rail")
# ── picnic blankets, umbrellas, frisbees and a couple of soccer balls on the big lawns
b=B(); BKT=("red","cnv","cteal","cor","cpk","yellow","purple","cwhi")
for t in MLT+SLT:
    if t.area<90: continue
    x0,y0,x1,y1=t.bounds; q_=t.buffer(-2)
    for _ in range(LQ.choice((1,2,2,3))):
        x,y=LQ.uniform(x0,x1),LQ.uniform(y0,y1)
        if not q_.contains(Point(x,y)): continue
        a=LQ.uniform(0,90); m,m2=LQ.sample(BKT,2); b.T=move(x,-y,0,a); b.box(2.3,2.0,0,.05,m,m); [b.box(2.3,.22,.05,.065,m2,m2,cy=v) for v in (-.7,0,.7)]; b.box(.55,.4,.05,.4,"wood","wood",cx=.6,cy=.4); [(b.cyl(.22,.05,.75,LQ.choice(BKT),cx=u,cy=v,n=6),ball(b,u,v,.92,.18,.18,.2,LQ.choice(("peach","woodd","sandy")),6,4)) for u,v in ((-.6,.3),(.1,-.5),(-.5,-.5))[:LQ.choice((2,3))]]; b.T=None
        if LQ.random()<.22: parasol(b,x+1.6,y-1.4,m,"cwhi",1.3,2.0)
    if LQ.random()<.4: x,y=t.centroid.x+LQ.uniform(-3,3),t.centroid.y+LQ.uniform(-3,3); ball(b,x,-y,.18,.18,.18,.18,"cwhi",7,5)
b.done("blankets")
for t in MLT+SLT+GRT: people(t.centroid.x,t.centroid.y,4.5,4.5,LQ.choice((1,3,4,6)),t)
people(*OR,30,30,150,Point(OR).buffer(42).difference(Point(OR).buffer(35.6)))
for l,n_ in ((MAIN,60),(SOUTH,60),(LOOPL,260),(WS,40),(ES,40),(HG,14),(RWK,22),(LPW,40),(LPE,36),(PROM,90),(SPINE_,50)):
    for k in range(int(n_/5)): p=l.interpolate(LQ.uniform(0,l.length)); people(p.x,p.y,4,4,LQ.choice((3,4,5,7)),paths)
for x,y,s_,n_ in ((*C0,17,60),(*C1,10,34),(150,117,16,24),(250,117,16,22),(168,281,11,20),(200,348,12,20),(301,322,12,12),(74,151,8,14),(74,0,14,16),(54,63,14,24),(124,30,12,30),(299,190,7,12),(276,176,20,22)): people(x,y,s_,s_*.6,n_,paths.union(ell(*GEC)).union(Point(SPL[:2]).buffer(8)))
print("lamps",nl)
