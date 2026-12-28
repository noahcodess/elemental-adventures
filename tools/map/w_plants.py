# ═════════ planting. Thick jungle for the pirates, cactus and scrub up on the rock, dark green around the factories, big glossy leaves at the station, and reeds along the natural shore
for n_,c in dict(agave="#7f9f82",trunkf="#8d7a5f",skirt="#8f7a50",fan0="#5f8f3e",fan1="#74a34a",fan2="#4d7a35").items():
    if n_ not in MATS: M(n_,c,.8,.18,1.2,.2)
_p=open("e_plants.py").read(); exec(_p[:_p.index("def cypress(s):")]); exec(open("e_trees.py").read())
FNP=[fanpalm(i) for i in range(4)]; AGV=[agave(i) for i in range(3)]; ELM=[retint(t,'elm') for t in TR[:4]]; JAC=[retint(t,'jac') for t in TR[:2]]; HYD=[shrub(94+k,("fl5","chb3","leaf0")) for k in range(2)]; BOU=[retint(s,'bou') for s in SHR]; LAV=[shrub(90+k,("lav","lav","leaf0")) for k in range(2)]
M("saf0","#8f9a4a",.85,.2,1.4,.2); M("saf1","#a3ab58",.85,.2,1.4,.2); M("saf2","#767f3c",.85,.2,1.4,.2); M("saf3","#b7b868",.85,.2,1.4,.2); M("reed","#7f9a3f",.85,.2,1.5,.1); M("reed2","#a5ad55",.85,.2,1.5,.1); M("cattl","#6a4326",.9,.1); M("lily","#4f8a3c",.5,.16,.8,.1); M("lily2","#6ba24a",.5,.16,.8,.1); M("bana0","#4f9a35",.55,.16,1.2,.1,spec=.4); M("bana1","#6db546",.55,.16,1.2,.1,spec=.4); M("bana2","#3d7f2f",.55,.16,1.2,.1,spec=.4)
for i,c in enumerate(("#2d6a33","#3a7d3c","#245a2c","#4c9148")): M(f"jgl{i}",c,.75,.2,1.5,0,spec=.3)
JGL=[retint(t,"jgl") for t in TR]; ACA=[retint(t,"saf") for t in TR[:3]]; SCR=[shrub(300+i,("saf0","saf1","saf2")) for i in range(4)]
def cactus(s):   # a tall saguaro with arms
    Q=random.Random(s); b=B(); h=Q.uniform(3.4,5.4); b.cyl(.36,0,h,"cact",n=9,r1=.34); b.dome(.34,h,.36,"cact",n=9,k=3)
    for k in range(Q.choice((1,2,2,3))): a=Q.uniform(0,6.28) if k else Q.choice((0,3.14)); z=h*Q.uniform(.35,.6); L=Q.uniform(.8,1.2); up=Q.uniform(1.0,1.9); c,s_=math.cos(a),math.sin(a); tube(b,[(0,0,z),(c*L*.7,s_*L*.7,z+.05),(c*L,s_*L,z+.4),(c*L,s_*L,z+up)],[.24,.25,.25,.22],"cact",8)
    return b.done("cact",True)
def pricklyp(s):
    Q=random.Random(s); b=B()
    for k in range(9): a=Q.uniform(0,6.28); r=Q.uniform(0,.6); z=Q.uniform(.3,1.1); ball(b,r*math.cos(a),r*math.sin(a),z,.36,.14,.42,"cact",8,6); ball(b,r*math.cos(a),r*math.sin(a),z+.44,.1,.1,.12,"fl1",5,3) if k%2 else None
    return b.done("ppear",True)
def banana(s):   # big broad leaves
    Q=random.Random(s); b=B(); n=Q.choice((7,8,9)); [b.cyl(.2,0,1.8,"bana2",cx=Q.uniform(-.3,.3),cy=Q.uniform(-.3,.3),n=6) for _ in range(3)]
    for j in range(n):
        a=j*6.283/n+Q.uniform(-.3,.3); L=Q.uniform(2.4,3.6); up=Q.uniform(.7,1.5); d=Vector((math.cos(a),math.sin(a),0)); sd=Vector((-d.y,d.x,0)); m=f"bana{Q.randrange(3)}"; P_=[Vector((0,0,1.5))+d*L*t+Vector((0,0,up*2.2*t-2.6*t*t)) for t in np.linspace(0,1,7)]; W_=[.08,.42,.6,.62,.52,.32,.02]
        for i in range(6):
            for g_ in (-1,1): f=[P_[i],P_[i+1],P_[i+1]+sd*g_*W_[i+1]+Vector((0,0,.12)),P_[i]+sd*g_*W_[i]+Vector((0,0,.12))]; b.face(f if g_<0 else f[::-1],m)
    return b.done("ban",True)
def reeds(s):
    Q=random.Random(s); b=B()
    for _ in range(26): x,y=Q.gauss(0,.55),Q.gauss(0,.4); h=Q.uniform(1.2,2.5); lx,ly=Q.uniform(-.4,.4),Q.uniform(-.4,.4); w=.07; m=Q.choice(("reed","reed","reed2")); a=Q.uniform(0,3.14); c,s_=math.cos(a)*w,math.sin(a)*w; [b.face(f,m) for f in ([(x-c,y-s_,-.6),(x+c,y+s_,-.6),(x+lx,y+ly,h)],[(x+c,y+s_,-.6),(x-c,y-s_,-.6),(x+lx,y+ly,h)])]
    for _ in range(4): x,y=Q.gauss(0,.5),Q.gauss(0,.3); h=Q.uniform(1.6,2.3); b.cyl(.03,-.5,h,"reed",cx=x,cy=y,n=4); b.cyl(.09,h,h+.45,"cattl",cx=x,cy=y,n=6)
    return b.done("reeds",True)
def lilies(s):
    Q=random.Random(s); b=B()
    for _ in range(9): x,y,r=Q.gauss(0,1.2),Q.gauss(0,.9),Q.uniform(.3,.62); a0=Q.uniform(0,6); b.face([(x,y,.03)]+[(x+r*math.cos(a0+q),y+r*math.sin(a0+q),.03) for q in np.linspace(.25,6.0,11)],Q.choice(("lily","lily","lily2")))
    for _ in range(2): x,y=Q.gauss(0,1),Q.gauss(0,.7); ball(b,x,y,.16,.2,.2,.18,Q.choice(("chb1","fl3")),7,4)
    return b.done("lilies",True)
def fern(s):
    Q=random.Random(s); b=B()
    for j in range(12):
        a=j*.5236+Q.uniform(-.2,.2); L=Q.uniform(.9,1.5); d=Vector((math.cos(a),math.sin(a),0)); sd=Vector((-d.y,d.x,0)); m=f"jgl{Q.choice((1,3,3))}"
        for i in range(6): t0,t1=i/6,(i+1)/6; p=lambda t:d*L*t+Vector((0,0,.2+1.1*t-1.1*t*t)); w=.32*math.sin(3.14*(t0*.85+.12)); [b.face(f,m) for g_ in (-1,1) for f in ([p(t0),p(t1),p(t0)+sd*g_*w],[p(t1),p(t0),p(t0)+sd*g_*w])]
    return b.done("fern",True)
CAC=[cactus(i) for i in range(6)]; PPR=[pricklyp(i) for i in range(3)]; BAN=[banana(i) for i in range(4)]; RDS=[reeds(i) for i in range(4)]; LIL=[lilies(i) for i in range(4)]; FRN=[fern(i) for i in range(3)]; BH=boxhedge()
from mathutils import noise as _mn
grv=lambda x,y,k=0,s=.030:_mn.noise(Vector((x*s+k*17.3,y*s-k*9.1,k*3.7+1.5)))
DZ=prep(U([canyon.buffer(5),desert.buffer(9),POOL.buffer(13)])); SAND_=prep(U([canyon.buffer(7.5),desert.buffer(8),POOL.buffer(14)]))
def zone(x,y):
    p=Point(x,y)
    if DZ.contains(p): return "desert"
    if y<112 and x>122 or 232<x<260 and y<236: return "abyss"
    if x<30 and y<372 or y<330 and x<236: return "edge"
    if x>250 and y<235+max(0,(330-x))*.25: return "abyss"
    if x>236 and y>378 and y<446 or x>262 and y>330: return "copper"
    if (x>282 and y>252) or x>330: return "copper" if y>240 else "abyss"
    return "pirate"
PINE_=[fir(i) for i in range(5)]
GROVE={"pirate":[PM,JGL,PM,BAN+PM,JGL+PM,PM],"desert":[ACA,CAC,ACA+CAC],"copper":[ELM,LIN,PINE_,TR,PINE_,ELM+PINE_],"abyss":[PM,JGL,FNP,JAC+JGL,PM+BAN],"edge":[TR,PM,JGL,PM,LIN]}
SHZ={"pirate":SHR+BAN+FRN*3+BOU+FLS["fl4"]+FLS["fl2"],"desert":SCR*3+PPR+AGV*2,"copper":SHR*3+LAV+FLS["fl2"],"abyss":SHR+FRN*2+HYD*2+BAN+LAV,"edge":SHR*3+FRN*2+BOU}
GAP={"pirate":4.5,"desert":8.0,"copper":4.9,"abyss":4.8,"edge":4.9}
def add(k,x,y,s,d,z=0,rot=None): rem(x,y,d); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28) if rot is None else rot,z,ix=1)
GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
RT=[LineString([(p[0],p[1]) for p in Pcc if p[2]<30]).buffer(1.6) if "Pcc" in globals() else Point(-999,0).buffer(1)]
PADR=ell(*PAD,26,22); GARD=ell(262,150,19,20); SQ=[q.buffer(.2) for q in solid]+[PADR,GARD]+[q.buffer(2.6) for q in TRACKW[:1]]; pS=prep(U(SQ)); hard=U([paths,LG.buffer(.6),SEA.buffer(1),POOL.buffer(1.5),FLUME.buffer(3.6)]); pH=prep(hard)
TRKF=prep(U([aff.translate(q,0,d) for q in RT for d in (0,2,4,6)]+[aff.translate(paths,0,d) for d in (0,2,4,5.5)]+[aff.translate(LG,0,d) for d in (0,2.4)]+[aff.translate(FLUME.buffer(3.4),0,d) for d in (0,3,6,9)]+[aff.translate(desert,0,3)]+SGN+[Point(-999,0).buffer(1)]))   # tall trees may not lean over a path, the water or a sign
front_=prep(U([aff.translate(q,0,8.5).union(q).convex_hull for q in SQ if q.area>40 and q.convex_hull.area<q.area*2.4 and q.area<9000]))
can=lambda x,y,r,wall,hardok=False:(lambda p:not(pS.intersects(p.buffer(wall)) or (not hardok and pH.intersects(p.buffer(r)))))(Point(x,y))
IN_=prep(sbox(VIEW[0]-12,VIEW[1]-6,VIEW[2]+12,VIEW[3]+12))
# the shore: reeds in clumps, lily pads in the quiet corners, a strip of ferns and flowers between the water and the rail
sh_=LG.exterior; nR=0
for t in np.arange(0,sh_.length,1.15):
    p=sh_.interpolate(t); g_=grv(p.x,p.y,3,.09)
    if pS.contains(p.buffer(1.4)) or U(BRG).buffer(2.4).contains(p) or hring.buffer(3).contains(p): continue
    q=nearest_points(LG.buffer(-1.0),p)[0]; o_=nearest_points(LG.buffer(1.6).exterior,p)[0]
    if g_>.05: put(R.choice(RDS),q.x+R.uniform(-.5,.5),q.y+R.uniform(-.4,.4),R.uniform(.7,1.15),R.uniform(0,6),WL*.6,ix=1); nR+=1
    elif g_<-.22: q2=nearest_points(LG.buffer(-3.2),p)[0]; put(R.choice(LIL),q2.x,q2.y,R.uniform(.8,1.2),R.uniform(0,6),WL+.06,ix=1)
    k_=(HYD+FRN+SHR) if zone(p.x,p.y)=="abyss" else (FRN*2+SHR+BAN+FLS["fl2"]+FLS["fl4"]) 
    if can(o_.x,o_.y,0,.3,True) and not paths.buffer(.5).contains(o_) and far(o_.x,o_.y,1.2): add(k_,o_.x,o_.y,R.uniform(.6,.95),1.2)
b=B()
for t in np.arange(0,sh_.length,2.6):   # stones at the waterline
    p=sh_.interpolate(t+R.uniform(-1,1))
    if R.random()<.55 and not U(BRG).buffer(2).contains(p) and not pS.contains(p): boulder(b,p.x,p.y,R.uniform(.4,1.1),WL+.2,"slat2" if R.random()<.4 else None)
b.done("shorestones")
# the outside edge of the walkways: flowers and low green, then small palms
KE={"pirate":FLS["fl4"]+FLS["fl2"]+FRN*2+BOU,"desert":AGV+SCR+FLS["fl6"],"copper":FLS["fl2"]+LAV+SHR,"abyss":HYD+LAV+FLS["fl3"],"edge":SHR}; ROWT={"pirate":PM,"desert":ACA+CAC,"copper":LIN+ELM,"abyss":PM+FNP,"edge":PM}
for q_ in polys(paths.buffer(1.0)):
    for l_ in [q_.exterior]+list(q_.interiors):
        for t in np.arange(0,l_.length,1.2):
            p=l_.interpolate(t); z=zone(p.x,p.y)
            if can(p.x,p.y,.55,.8) and far(p.x,p.y,1.05): add(KE[z],p.x,p.y,R.uniform(.72,.95),1.05,zrock(p.x,p.y))
for q_ in polys(paths.buffer(4.2)):
    for l_ in [q_.exterior]+list(q_.interiors):
        for t in np.arange(0,l_.length,7.4):
            p=l_.interpolate(t); z=zone(p.x,p.y)
            if can(p.x,p.y,1.8,2.4) and far(p.x,p.y,5) and zrock(p.x,p.y)<.4 and not any(s_.contains(p) for s_ in SGN): add(ROWT[z],p.x,p.y,R.uniform(.7,.92),4.6)
# flower beds in rings around the survey ship, a neat hedge on the outside, and the water garden
def ringplant(cx,cy,a0,b0,k,s,step,clear=None):
    n=int(6.2832*math.sqrt((a0*a0+b0*b0)/2)/step)
    for j in range(n):
        t=6.2832*j/n; x,y=cx+a0*math.cos(t),cy+b0*math.sin(t)
        if clear is None or not clear.contains(Point(x,y)): put(R.choice(k),x,y,s*R.uniform(.92,1.08),R.uniform(0,6.28),0,ix=1)
_pp=prep(abyss.buffer(.9))
for a0,b0,k,s in ((18.9,16.5,FLS["fl3"],.62),(20.3,17.7,LAV,.66),(21.7,18.8,FLS["fl6"],.62),(23.0,19.8,HYD,.70),(24.3,20.8,BOU,.62)): ringplant(*PAD,a0,b0,k,s,1.25,_pp)
_gp=prep(U([ell(262,150,10.6,10.8)]+[ell(x,y,4.8,4.8) for x,y in ((251.6,141),(272.6,141),(250.6,158.4),(273.4,158.4))]))
for a0,k,s in ((17.6,BOU,.6),(16.2,LAV,.66),(14.8,FLS["fl3"],.62),(13.4,FRN,.75),(12.0,HYD,.66)): ringplant(262,150,a0,a0*1.04,k,s,1.35,_gp)
for q in BEDS:   # cactus, agave and one shade tree in every bed on the desert plaza
    cx,cy=q.centroid.x,q.centroid.y; x0,y0,x1,y1=q.bounds; pq=prep(q.buffer(-.8)); cx+=5.6 if q is BEDS[0] else 0; put(R.choice(ACA),cx,cy,.62,R.uniform(0,6),0,ix=1); got=[(cx,cy)]
    for _ in range(400):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if pq.contains(Point(x,y)) and all(math.dist((x,y),p)>1.35 for p in got) and not any(z.contains(Point(x,y)) for z in solid): got.append((x,y)); put(R.choice(CAC) if R.random()<.16 else R.choice(AGV+PPR+SCR+FLS["fl6"]),x,y,R.uniform(.6,.85),R.uniform(0,6),0,ix=1)
# palms in the plaza, in barrels on the fort, in planters
for x,y in [(146.4,449),(183.6,452),(150,440.4),(180,461),(66.4,420.6),(92,404.6)]:
    if can(x,y,0,.6,True): add(PM,x,y,.72,3)
for x,y in (TUBS if "TUBS" in globals() else []): put(R.choice(PM),x,y,.62,x,1.3,ix=1)
# up on the rock: only where it's flat
nT_=0; TRd=prep(TRACKW[0].buffer(4.4)) if TRACKW else None; dpr=prep(U([desert]+BEDS+[Point(q).buffer(4.4) for q in CAMP]+[DBLD,RAPIDS.buffer(6),POOL.buffer(2)]))
for _ in range(16000):
    x,y=R.uniform(0,250),R.uniform(-16,348); p=Point(x,y); z=zrock(x,y)
    if z<2 or TRd.contains(p) or dpr.contains(p) or not far(x,y,3.0) or max(abs(zrock(x+u,y+v)-z) for u,v in ((1.5,0),(-1.5,0),(0,1.5),(0,-1.5)))>.8: continue
    g_=grv(x,y,2,.035)
    if R.random()>.30+.8*max(0,g_): continue
    k=R.random(); big=k<.30 and far(x,y,6); (add(ACA if g_>.0 else CAC,x,y,R.uniform(.5,.85) if g_>0 else R.uniform(.8,1.25),5.5,z-.1) if big else add(CAC if k<.45 else SCR+AGV+PPR,x,y,R.uniform(.7,1.2),2.6,z-.1)); nT_+=1
print("on the rock",nT_,"reeds",nR)
# everywhere else: thick, no bare ground
for _ in range(90000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(VIEW[1],VIEW[3]+10); p=Point(x,y); z=zone(x,y)
    if zrock(x,y)>.3 or not can(x,y,2.4,2.8) or TRKF.contains(p) or not far(x,y,GAP[z]) or front_.contains(p): continue
    if z=="desert" and R.random()<.8: continue
    if SAND_.contains(p) and z!="desert": continue
    L=GROVE[z]; k=max(range(len(L)),key=lambda q:grv(x,y,q)+R.uniform(-.09,.09)) if R.random()<.86 else R.randrange(len(L)); s_=R.uniform(.8,1.15); add(L[k],x,y,s_*(.72 if L[k] is ACA else 1),R.uniform(4.2,5.4) if z!="desert" else 7)
for _ in range(120000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(VIEW[1],VIEW[3]+10); p=Point(x,y); z=zone(x,y)
    if zrock(x,y)>.3 or not can(x,y,.7,.9) or not far(x,y,1.7): continue
    if z=="desert" and R.random()<.82: continue
    add(SHZ[z],x,y,R.uniform(.8,1.3),1.5)
print("plants",len(bpy.data.objects),flush=True)
for q in (CTREES if "CTREES" in globals() else []): add(ELM,q[0],q[1],q[2],3,q[3] if len(q)>3 else .7)
