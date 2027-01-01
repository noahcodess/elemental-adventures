# ═════════ everything that grows, the flags, and the carts
_p=open("e_plants.py").read(); exec(_p[:_p.index("def cypress(s):")]); exec(_p[_p.index("def cypress(s):"):_p.index("BH=boxhedge()")]); exec(open("e_trees.py").read()); CY=[cypress(i) for i in range(3)]; TP=topi()
ELM=[retint(t,"elm") for t in TR[:5]]; MAG=[retint(t,"mag") for t in TR[:3]]; BOU=[retint(s,"bou") for s in SHR]
for n_,c in (("flw","#fbf7ec"),("fly","#f6c93f"),("flp","#8d5fc0"),("flr","#d8434a")): M(n_,c,.7,.06)
FLW=[[shrub(20+i,(c,c,"leaf0"))] for i,c in enumerate(("flw","fly","flp","flr"))]; M("gr0","#cfc274",.95,.12,1.4,.1,emit=.10); M("gr1","#ded38e",.95,.1,1.4,.1,emit=.12); M("gr2","#b5b565",.95,.12,1.4,.1,emit=.08); GRS=[shrub(70+i,("gr0","gr1","gr2")) for i in range(3)]; RDS=[shrub(76+i,("leaf2","palm2","gr2")) for i in range(2)]
_s=open("espn.py").read(); exec(_s[_s.index("def far(x,y,d):"):_s.index("def planters(")]); exec(_s[_s.index("def bedfill("):_s.index("LP=[]\ndef lamp")]); GH={}
HARD=U([HARD0,CARTP,YARD,CYARD]+[Point(ARC).buffer(RL+10)] if MAIN else [CARTP]); BIGB=U([aff.translate(q,0,-h_) for q,h_ in ((GAR,0),(BLD,0))]); lean=lambda q,h,s=3:U([aff.translate(q,0,h*k/s) for k in range(s+1)])
pS,pH,pR,pW=prep(U([q.buffer(0) for q in solid]+[Point(-9000,0).buffer(1)])),prep(U([HARD,Point(-9000,0).buffer(1)])),prep(RD),prep(water.buffer(1.4))
KEEP=prep(U([lean(U([FAIR,GREENS,TEES]),8.0).buffer(3.4),lean(U([s for h in ALLH for s in h["sand"]]),7.0).buffer(3.0),lean(CARTP,3.0,2).buffer(2.8),lean(water,4.5,2).buffer(3.6),lean(RD,4.5,2).buffer(3.4),lean(CLUB,8).buffer(2) if MAIN else Point(-9000,0).buffer(1),lean(U([Point(x,y).buffer(6) for x,y in SHED]),8)]))
PLd=U([FAIR,GREENS,TEES]); pNA=prep(PLd.buffer(17)); pNear=prep(PLd.buffer(34)); nt=0; Q=random.Random(4); SR=lambda *a:R.choice(a)
if MAIN:   # inside the club: royal palms, hedges and flowers in neat rows
    for i,q in enumerate(BEDS): bedfill(q,(0,1,0,2)[i%4],p=.8,n=int(q.area*7)); 
    for i,q in enumerate(SUN): bedfill(q,(1,0)[i%2],p=.95,gap=1.1,n=int(q.area*9))
    for k in range(12): a=k*math.pi/6+.13+math.pi/12; put(CY[k%3],ARC[0]+20*math.cos(a),ARC[1]+20*math.sin(a),.62,k,0,ix=1); put(TP,ARC[0]+13.2*math.cos(a),ARC[1]+13.2*math.sin(a),.7,k,0,ix=1)
    row(LineString(ISL.buffer(-1).exterior.coords),0,1.25,SHR,.62,1.0,0,.2,.05); 
    for l,o,st,k,s,d in ((LineString(GAR.buffer(3.4).exterior.coords),0,1.5,SHR,1.0,1.2),(LineString(GAR.buffer(6.4).exterior.coords),0,8.5,PM,1.0,4),(LineString(FLD.buffer(5).exterior.coords),0,1.6,SHR,1.05,1.2),(LineString(MINI.buffer(2.2).exterior.coords),0,1.4,SHR,.95,1.1),(LineString(PUTT.buffer(4.4).exterior.coords),0,1.4,FLW[0]+SHR+FLW[1],.8,1.1),(LineString(MAINT.buffer(12).exterior.coords),0,1.6,SHR,1.05,1.2),(LineString(CIRW.buffer(1.6).exterior.coords),0,1.4,SHR+FLW[0],.8,1.1),(LineString(CIRW.buffer(4.6).exterior.coords),0,7.5,PM,1.05,4)): row(l,o,st,k,s,d,wall=1.0,r=.7)
    for l in (LOB,CLB,PRO,CART,TER,HALF,SNK,RNG,BARN): row(LineString(l.buffer(2.4).exterior.coords),0,1.4,SHR+FLW[0],.85,1.1,wall=.6,r=.6)
    for l in RW[:3]:
        for s in (-1,1): row(l,s*8.6,9,PM,1.08,5,wall=2,r=2.0); row(l,s*7.4,1.6,SHR+FLW[0]+FLW[1],.85,1.1,wall=1,r=.6)
    for l in WALKS:
        for s in (-1,1): row(l,s*3.4,1.4,SHR+FLW[0],.78,1.1,wall=.8,r=.6); row(l,s*4.4,7,PM,.9,4,wall=1.5,r=.9)
    for q in PONDS+[LAKE]:   # reeds, lilies and rocks at the edge
        e=q.buffer(1.7).exterior
        for t in np.arange(0,e.length,1.7):
            p=e.interpolate(t)
            if math.sin(t*.13+q.area)>-.35 and not PLAY.buffer(3).contains(p) and not CARTP.buffer(1).contains(p): put(Q.choice(RDS+SHR+GRS),p.x,p.y,Q.uniform(.6,1.05),t,0,ix=1)
    for q in NAT:
        x0,y0,x1,y1=q.bounds; pq=prep(q.buffer(-.4))
        for _ in range(int(q.area*.55)):
            x,y=Q.uniform(x0,x1),Q.uniform(y0,y1)
            if pq.contains(Point(x,y)): put(Q.choice(GRS),x,y,Q.uniform(.5,.95),x,0,ix=1)
else:
    for l in RW+[LineString([(140,786),(140,826)])]:
        for s in (-1,1): row(l,s*9.6,10,PM,1.05,5,r=2.0)
[add(PM,140.2,y,1.0,4) for y in range(789,824,9)] if PART!="road" else None
if MAIN:
    for c in PCELL:
        row(LineString(c.buffer(-.7).exterior.coords),0,1.05,SHR,.62,.9,wall=.2,r=.1,hardok=True); [put(R.choice(FLW[(i%3)]),c.centroid.x+1.5*math.cos(a)*k_,c.centroid.y+3.5*math.sin(a)*k_,.7,a,0,ix=1) for i in range(1) for k_ in (.35,1) for a in np.arange(0,6.28,.62 if k_==1 else 1.57)]
    # trees on the lawns around the club: tall palms and round shade trees, never in front of a building
    pL=prep(U([sbox(16,20,300,212),sbox(300,22,349,102),sbox(224,186,300,236),sbox(424,146,460,206),sbox(420,214,440,226),sbox(224,326,232,552),sbox(120,250,127,292),sbox(812,268,890,374)]).difference(U([lean(BLD.buffer(3.5),9),GAR.buffer(12),HARD0.buffer(1.5),*[Point(x,y).buffer(8) for x,y,_ in TRAM.values()]]))); pp=prep(U([lean(PLD_,7).buffer(3) for PLD_ in (U([FAIR,GREENS,TEES,SAND]),)]))
    for _ in range(9000):
        x,y=R.uniform(16,890),R.uniform(20,552); p=Point(x,y)
        if pL.contains(p) and not pp.contains(p) and can(x,y,2.2,4,3.4) and far(x,y,7.2): add(PM if R.random()<.5 else TR if R.random()<.7 else LIN,x,y,R.uniform(.8,1.02),7.2)
    for _ in range(5000):
        x,y=R.uniform(16,440),R.uniform(20,300); p=Point(x,y)
        if pL.contains(p) and not pp.contains(p) and can(x,y,.8,1.6,1.2) and far(x,y,2.0) and R.random()<.5: rem(x,y,1.6); put(R.choice(SHR+FLW[R.randrange(3)]),x,y,R.uniform(.65,.95),x,0,ix=1)
mix=lambda x,y:math.sin(x*.021+1.3)+math.sin(y*.026+x*.009)+.6*math.sin((x-y)*.05)
def grove(n,r0,r1,ok):
    global nt
    for _ in range(n):
        x,y=R.uniform(G0[0]+3,G0[2]-3),R.uniform(G0[1]+3,G0[3]+3); p=Point(x,y)
        if KEEP.contains(p) or not ok(p,x,y) or not can(x,y,2.0,4.0,3.0): continue
        d=R.uniform(r0,r1)
        if not far(x,y,d): continue
        m=mix(x,y); near=pNear.contains(p); k=(PNE if R.random()<.7 else TR) if m>1.0 else (PM if R.random()<.62 else TR) if m<-1.05 else (TR if R.random()<.62 else ELM if R.random()<.45 else LIN if R.random()<.94 else MAG)
        if near and R.random()<.02: k=PCH
        add(k,x,y,R.uniform(.78,1.12),d); nt+=1
grove(26000 if MAIN else 3000,6.6,9.6,lambda p,x,y:pNear.contains(p) and R.random()<(.42 if pNA.contains(p) else .8)); grove(170000 if MAIN else 12000,4.9,6.2,lambda p,x,y:not pNear.contains(p) or R.random()<.05)
for _ in range(22000 if MAIN else 0):   # low bushes under the edge of the trees
    x,y=R.uniform(G0[0],G0[2]),R.uniform(G0[1],G0[3]); p=Point(x,y)
    if KEEP.contains(p) or not pNear.contains(p) or not can(x,y,1,1.5) or not far(x,y,1.6) or R.random()<.62: continue
    rem(x,y,1.4); put(R.choice(SHR+(GRS if R.random()<.3 else SHR)+(BOU if R.random()<.06 else SHR)),x,y,R.uniform(.7,1.15),x,0,ix=1)
print("trees",nt,flush=True)
if MAIN:   # flags, tee markers, carts and players
    b=B(); Q=random.Random(12)
    def flag(x,y,c,h=5.2): b.cyl(.09,0,h,"white",cx=x,cy=-y,n=5); b.face([(x,-y,h),(x+2.5,-y+.1,h-.7),(x,-y,h-1.5)],c); b.face([(x,-y+.02,h),(x,-y+.02,h-1.5),(x+2.5,-y+.12,h-.7)],c); b.cyl(.32,.02,.05,"dark","dark",cx=x,cy=-y,n=8)
    for h in ALLH: gx,gy=h["l"].coords[-1]; s_=h["L"]<125; flag(gx+h["R"].uniform(-2,2)*(1 if s_ else 1.8),gy+h["R"].uniform(-1,2),"dgold" if s_ else "flr",4.4 if s_ else 5.4)
    [flag(x,y,"dgreen",2.6) for x,y in ((242,254),(262,252),(268,266),(250,270),(262,284),(244,290),(266,296))]
    for h in ALLH:
        for q in h["tees"]: c=q.centroid; ux,uy=dirn(h["l"],3); [ball(b,c.x-uy*s*2.6,-(c.y+ux*s*2.6),.25,.28,.28,.28,"dgold",7,5) for s in (-1,1)]
    def folk(x,y,z=0): b.cyl(.23,z,z+1.15,Q.choice(("blue","white","flr","yellow","navy","dgreen","white")),cx=x,cy=-y,n=6); ball(b,x,-y,z+1.36,.2,.2,.23,Q.choice(("peach","woodd","sandy")),6,4)
    for h in ALLH:
        gx,gy=h["l"].coords[-1]; k=Q.choice((0,1,1,2)); t=(h["tees"][Q.randrange(len(h["tees"]))].centroid)
        if k: [folk(gx+Q.uniform(-7,7)*(.6 if h["L"]<125 else 1),gy+Q.uniform(-5,5)*(.6 if h["L"]<125 else 1)) for _ in range(Q.choice((2,3,4)))]
        if k!=1: [folk(t.x+Q.uniform(-3,3),t.y+Q.uniform(-3,3)) for _ in range(Q.choice((2,3)))]
        if h["par"]>3: t_=Q.uniform(.35,.8)*h["L"]; p=h["l"].interpolate(t_); [folk(p.x+Q.uniform(-9,9),p.y+Q.uniform(-5,5)) for _ in range(2)]
    b.done("play")
    PTS=[]
    for l in CPL:
        for t in np.arange(Q.uniform(4,40),l.length-3,Q.uniform(46,70)):
            t+=Q.uniform(-10,10); p,q=l.interpolate(t),l.interpolate(t+.5); d=math.hypot(q.x-p.x,q.y-p.y)
            if d<.1 or any(math.dist((p.x,p.y),z)<13 for z in PTS): continue
            PTS.append((p.x,p.y)); long=Q.random()<.24; put(TRM[Q.randrange(2)] if long else GCT[Q.randrange(4)],p.x,p.y,1.12,math.atan2(-(q.y-p.y),q.x-p.x)+(0 if Q.random()<.5 else math.pi),0)
    print("carts",len(PTS))
    b=B(); hp=prep(HARD0.difference(U(solid)).buffer(-.6))
    for _ in range(1500):
        x,y=Q.uniform(120,450),Q.uniform(15,260)
        if hp.contains(Point(x,y)) and Q.random()<.55: folk(x,y)
    for _ in range(120):
        x,y=Q.uniform(815,882),Q.uniform(274,362)
        if hp.contains(Point(x,y)): folk(x,y)
    b.done("folk"); LP=[]; b=B()
    for l,o in [(l,3.0) for l in WALKS]+[(RW[1],7.0),(RW[2],-7.0)]:
        try: q=par(l,o)
        except Exception: continue
        for t in np.arange(4,q.length-2,16):
            p=q.interpolate(t)
            if not RD.buffer(.6).contains(p) and not BLD.buffer(.8).contains(p) and all(math.dist((p.x,p.y),z)>11 for z in LP): LP.append((p.x,p.y)); b.cyl(.13,0,3.7,"dblk",cx=p.x,cy=-p.y,n=5); ball(b,p.x,-p.y,4.05,.42,.42,.42,"dglow",8,6); b.cyl(.3,3.55,3.75,"dgold",cx=p.x,cy=-p.y,n=8)
    b.done("lamps")
def cars(l,off,step,d,sk=0):
    for t in np.arange(16+sk,l.length-12,step):
        t+=R.uniform(-9,9); p,q=l.interpolate(t),l.interpolate(t+.4); dx,dy=(q.x-p.x)*d,(q.y-p.y)*d; n_=math.hypot(dx,dy) or 1; put(R.choice(CR),p.x-dy/n_*off,p.y+dx/n_*off,1,math.atan2(-dy,dx)-math.pi/2)
CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal","white","metal")]
for i,l in enumerate(RW): cars(l,2.4,84,1,i*9); cars(l,2.4,96,-1,30)
