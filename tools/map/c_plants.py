# ═════════ planting: hundreds of grown palms, small flowering trees along every walk, flowers in long curving drifts, and clipped hedges
for n_,c_ in dict(cact="#5f8a4a",slat2="#8a8a88").items():
    if n_ not in MATS: M(n_,c_,.85,.2)
_w2=open("w_plants.py").read().replace("LIL=[lilies","LILM=[lilies"); exec(_w2[:_w2.index("DZ=prep(")])
for i,c in enumerate(("#a9c0bd","#c0d2cd","#8fa9a8")): M(f"slv{i}",c,.7,.14,1.3,0,spec=.35)
[M(f"spl{i}",c,.6,.16,1.3,0,spec=.4) for i,c in enumerate(("#86b8a4","#a6cfba","#6da08f"))]; M("slvs","#9fb8b0",.8,.14,1.6,.1); M("mly0","#d99ac0",.85,.14,1.8,.1); M("mly1","#e8b7d2",.85,.14,1.8,.1); M("wht0","#fbfaf4",.8,.06,1.6,.1)
def remat(me,f):
    q=me.copy()
    for i,m in enumerate(q.materials):
        if m and f(m.name): q.materials[i]=MATS[f(m.name)]
    return q
MAG=[retint(t,'mag') for t in TR[:3]]; SPM=[remat(t,lambda n:{"palm0":"spl0","palm1":"spl1","palm2":"spl2"}.get(n)) for t in PM[:4]]; SLV=[shrub(700+k,("slv0","slvs","slv1")) for k in range(3)]; MLY=[shrub(720+k,("mly0","mly1","mly0")) for k in range(3)]; WHT=[shrub(740+k,("wht0","wht0","leaf0")) for k in range(3)]; CRP=JAC+PCH+MAG+PCH; BIGT=ELM+LIN+TR; PINE_=[fir(i) for i in range(4)]
F=FLS; GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
TT={}
def farT(x,y,d):   # how far from the next tree; flowers can grow right up to a trunk
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<max(d,e)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in TT.get((i,j),()))
def addT(k,x,y,s,d,low=.9): TT.setdefault((int(x//8),int(y//8)),[]).append((x,y,d)); rem(x,y,low); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28),0,ix=1)
def add(k,x,y,s,d,z=0,rot=None): rem(x,y,d); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28) if rot is None else rot,z,ix=1)
WAL=U([SEA,LIL,STM]+pools+[ell(*GEC)]+[Point(x,y).buffer(r+.8) for x,y,r,_ in FTN]); TIL=U([MLE,SLE,GRL]).buffer(.6); SOL=U([q.buffer(.3) for q in solid if not q.is_empty])
WAL=U([WAL,Point(sx_,sy_).buffer(12.2)]); P0_=prep(U([paths.buffer(.45),WAL.buffer(.9),SOL,TIL])); PT=prep(U([paths.buffer(1.5),WAL.buffer(1.7),SOL.buffer(1.1),TIL.buffer(.8)])); PB_=prep(U([paths.buffer(3.0),WAL.buffer(3),SOL.buffer(3.2),TIL.buffer(2.6)]))
FR=prep(U([aff.translate(q.buffer(.2),0,d) for q in solid if q.area>70 and q.area<4000 for d in (0,3.5,7)]+[aff.translate(Point(x,y).buffer(r),0,d) for x,y,r in [(f[0],f[1],f[2]) for f in FTN]+list(MET)+[(59,71,12),(105,231,12)] for d in (0,3,6.5)])); GA=prep(GARD.difference(SEA)); GAi=prep(GARD.buffer(-6))
okf=lambda x,y:not P0_.contains(Point(x,y)); okt=lambda x,y:not PT.contains(Point(x,y)) and not FR.contains(Point(x,y)); okb=lambda x,y:not PB_.contains(Point(x,y)) and not FR.contains(Point(x,y))
# what blooms where
PAL={"eclipse":[F["fl5"],LAV,WHT,F["fl3"]],"gate":[F["fl0"],F["fl6"],WHT,LAV],"moon":[WHT,SLV,LAV,F["fl3"]],"palm":[F["fl1"],F["fl2"],MLY,F["fl6"]],"grill":[F["fl2"],F["fl6"],F["fl4"],MLY],"lawn":[F["fl1"],WHT,MLY,F["fl0"]],"lagoon":[F["fl5"],LAV,WHT,MLY],"river":[LAV,MLY,F["fl5"],WHT]}
def zone(x,y):
    if x>318: return "river"
    if y>300: return "lagoon"
    if y<54: return "gate"
    if x<160 and y<146: return "eclipse"
    if x>276 and y<140: return "palm"
    if y<130: return "moon"
    if x<176: return "grill" if y<250 else "lagoon"
    return "lawn"
for l,w_ in ((MAIN,8),(PW,4.9),(PE,4.9),(WO,4.8),(EO,4.8),(SOUTH,6.8),(HG,4.6),(RWK,2.7),(INN,3.4)):   # small flowering trees, two by two
    for t in np.arange(4,l.length-2,7.6):
        for s in (-1,1):
            p,q=l.interpolate(t),l.interpolate(min(l.length,t+.5)); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; d=w_+R.uniform(2.6,3.8); x,y=p.x-dy/n_*s*d,p.y+dx/n_*s*d
            if okt(x,y) and GA.contains(Point(x,y)) and farT(x,y,4.4): z=zone(x,y); addT(JAC if z in("eclipse","lagoon") else MAG+PCH if z=="moon" else PCH+JAC if z=="river" else PCH,x,y,R.uniform(.52,.68),4.2)
def palms(pts,s=(.72,.92),k=None,d=3.6): [addT(k or PM,x,y,R.uniform(*s),d) for x,y in pts if okt(x,y) and farT(x,y,d)]
palms([(OR[0]+45.6*math.cos(a),OR[1]+45.6*math.sin(a)) for a in np.arange(.05,6.3,.1366)],(.78,.92))   # a ring of palms around the Orrery Fountain
for s in (-1,1): palms([(lambda p:(p.x,p.y))(MAIN.parallel_offset(16.8,"left" if s<0 else "right").interpolate(t)) for t in np.arange(0,150,6.2)],(.78,.9))
x0,y0,x1,y1=RPL.bounds; palms([(x,y) for x in np.arange(x0-1,x1+3,5.4) for y in (y0-3.4,y1+3.0)],(.74,.86)); palms([(x,342.6+.8*math.sin(x*.1)) for x in np.arange(2,140,7.4)]+[(x,342.8) for x in np.arange(204,258,7.4)],(.74,.9))
palms([(sx_+q*math.cos(a),sy_+q*.94*math.sin(a)) for q,n_ in ((15.4,13),(20.6,18),(26,22)) for a in np.linspace(.1,6.38,n_,endpoint=False)],(.7,.96),PM+PM+SPM)   # the palm garden, in circles around the splash star
# island beds: a flowering tree or three palms in the middle, flowers in rings around them
nb=0; BEDS=[]
for _ in range(6000):
    x,y=R.uniform(-2,352),R.uniform(-26,344); r_=R.uniform(3.6,6.4)
    if nb>46: break
    if not GARD.buffer(-9).contains(Point(x,y)) or PB_.intersects(Point(x,y).buffer(r_)) or FR.contains(Point(x,y)) or any(math.hypot(x-u,y-v)<w+r_+7 for u,v,w in BEDS) or not farT(x,y,5): continue
    nb+=1; BEDS.append((x,y,r_)); K_=PAL[zone(x,y)]; o_=R.randrange(4); e_=R.uniform(.7,1); th=R.uniform(0,3.1)
    if nb%3==0: [addT(PM,x+1.7*math.cos(a+th),y+1.7*math.sin(a+th),R.uniform(.66,.9),2.6) for a in (0,2.1,4.2)]
    else: addT((JAC,PCH,MAG)[nb%3] if nb%2 else (PCH,JAC)[nb%4>1],x,y,R.uniform(.66,.9),5)
    for i,q in enumerate(np.arange(1.1,r_,.84)):
        for j in range(int(6.2832*q/.88)): a=j*.88/q; w=q*(1+.22*math.sin(2*a+th)); u,v=x+w*math.cos(a),y+w*e_*math.sin(a); (add(K_[(o_+min(3,int(i*4/(r_/.84))))%4],u,v,R.uniform(.62,.76),.76) if okf(u,v) and far(u,v,.72) else None)
print("beds",nb)
nf=0
for q_ in polys(U([paths,Point(OR).buffer(42)]).buffer(.75)):   # the drifts
    for l_ in [q_.exterior]+list(q_.interiors):
        L_=l_.length
        for t in np.arange(0,L_,.92):
            p=l_.interpolate(t); q=l_.interpolate((t+.3)%L_); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; nx,ny=dy/n_,-dx/n_
            if paths.contains(Point(p.x+nx,p.y+ny)): nx,ny=-nx,-ny
            v=grv(p.x,p.y,3,.045)+.35*grv(p.x,p.y,5,.13)
            if v<-.12: continue
            D=.7+min(1,(v+.12)*2.4)*4.2; k=PAL[zone(p.x,p.y)]; c0=int((grv(p.x,p.y,8,.028)+1)*6)
            for i,d in enumerate(np.arange(0,D,.86)):
                x,y=p.x+nx*d+R.uniform(-.12,.12),p.y+ny*d+R.uniform(-.12,.12)
                if not okf(x,y) or not GA.contains(Point(x,y)) or not far(x,y,.74): continue
                f_=k[(c0+(0 if d<D*.36 else 1 if d<D*.7 else 2))%4]; add(f_,x,y,(.52 if d<.6 else .62 if d<2 else .74)*R.uniform(.92,1.1),.76); nf+=1
# the walled garden: a round hedge with four gates, white flowers in rings, silver palms
x_,y_,rx_,ry_=GEC
for q,k,st,s_ in ((.985,BH,1.15,.72),(.885,WHT,.95,.62),(.845,SLV,.95,.58),(.72,WHT+F["fl3"],.9,.6),(.76,LAV,.95,.58)):
    n_=int(6.2832*(rx_+ry_)/2*q/st)
    for i in range(n_):
        a=6.2832*i/n_; x,y=x_+rx_*q*math.cos(a),y_+ry_*q*math.sin(a)
        if min(abs(x-x_),abs(y-y_))<2.0: continue
        put(R.choice(k) if isinstance(k,list) else k,x,y,s_*(1.25 if k is BH else 1),math.atan2(-ry_*math.cos(a),-rx_*math.sin(a)) if k is BH else R.uniform(0,6),0,ix=1); rem(x,y,.8)
for a in np.arange(.3927,6.3,.7854): put(R.choice(SPM),x_+rx_*.865*math.cos(a),y_+ry_*.865*math.sin(a),.62,R.uniform(0,6),0,ix=1); rem(x_+rx_*.865*math.cos(a),y_+ry_*.865*math.sin(a),3.4)
b=B(); [cbench(b,x_+rx_*.56*math.cos(a),y_+ry_*.56*math.sin(a),math.degrees(math.atan2(-math.cos(a),-math.sin(a))),2.2,"cst3") for a in np.arange(.7854,6.3,1.5708)]; b.done("mb")
# the lily pond and the brook
q_=LIL.buffer(-2.4); n_=0
for _ in range(4000):
    x,y=R.uniform(4,60),R.uniform(86,146)
    if q_.contains(Point(x,y)) and grv(x,y,2,.09)>.05 and far(x,y,2.6): add(LILM,x,y,R.uniform(.8,1.2),2.6,.02)
for t in np.arange(0,LIL.exterior.length,2.3):
    p=LIL.buffer(1.1).exterior.interpolate(t); x,y=p.x,p.y
    if paths.buffer(1).contains(p) or STM.buffer(1).contains(p): continue
    v=grv(x,y,6,.08); add(RDS if v>.12 else FRN+HYD if v>-.15 else LAV+F["fl5"],x,y,R.uniform(.6,.85),1.5)
for x,y in ((4,104),(20,148.6),(44,146.4),(8,136),(38,82),(62,124)): (add(WIL,x,y,.8,6) if not PT.contains(Point(x,y)) else None)
# the river: rocks, tall grasses, flowers and willows on both banks
for d,st,ks,pr in ((1.0,2.0,RDS+FRN,.7),(2.4,1.5,MLY+LAV,.8),(3.8,1.6,WHT+F["fl5"]+HYD,.7),(5.4,1.9,SHR+MLY+SLV,.6),(7.4,2.6,SHR+LAV+F["fl1"],.45)):
    l=RIV.buffer(d).exterior
    for t in np.arange(0,l.length,st):
        p=l.interpolate(t); x,y=p.x+R.uniform(-.3,.3),p.y+R.uniform(-.3,.3)
        if y<350 and R.random()<pr and okf(x,y) and far(x,y,1.3) and grv(x,y,4,.05)>-.32: add(ks,x,y,R.uniform(.62,.95),1.3)
b=B(); l=RIV.buffer(.3).exterior
for t in np.arange(0,l.length,1.7):
    p=l.interpolate(t)
    if p.y<353 and CQ.random()<.75: r=CQ.uniform(.45,1.25); ball(b,p.x,-p.y,-.35,r,r*.75,r*.7,CQ.choice(("rka","rkc","rkb","moss")),7,4)
b.done("riverrocks")
for d,st in ((8.4,9.5),(13.4,8.5)):
    l=RIV.buffer(d).exterior
    for t in np.arange(0,l.length,st):
        p=l.interpolate(t); x,y=p.x+R.uniform(-1.4,1.4),p.y+R.uniform(-1.4,1.4)
        if y<346 and okt(x,y) and farT(x,y,5): v=grv(x,y,9,.03); addT(WIL if v>.24 else JAC+PCH if v>0 else PM if v>-.22 else SPM,x,y,R.uniform(.62,.9),5)
# hedges and flowers against the buildings, clipped balls by the doors
for q in [s for s in solid if 90<s.area<3000 and s.geom_type=="Polygon" and s.centroid.y<340]:
    l=q.buffer(1.1).exterior
    for t in np.arange(0,l.length,1.25):
        p=l.interpolate(t)
        if okf(p.x,p.y) and not PAL is None and far(p.x,p.y,1.0) and not WAL.contains(p): add(SHR+(F["fl0"] if p.y<60 else F["fl5"]),p.x,p.y,.66,1.1)
# groves of big old trees and palms standing in the grass, with room between them
for _ in range(9000):
    x,y=R.uniform(-8,356),R.uniform(-30,346)
    if not GAi.contains(Point(x,y)) or not okb(x,y): continue
    v=grv(x,y,1,.022)
    if v<-.16 or not far(x,y,2.6) or not farT(x,y,6.4): continue
    w=grv(x,y,12,.05); addT(PM if w>.12 else BIGT if w>-.16 else SPM+PM if x>180 else MAG+BIGT,x,y,R.uniform(.72,1.0),R.uniform(5.6,7.6),2.6)
for _ in range(9000):   # low planting under them
    x,y=R.uniform(-8,356),R.uniform(-30,346); v=grv(x,y,1,.022)
    if v<.06 or not GAi.contains(Point(x,y)) or not okf(x,y) or TIL.contains(Point(x,y)) or not far(x,y,1.7): continue
    add(SHR*2+FRN+PAL[zone(x,y)][int((grv(x,y,14,.05)+1)*4)%4],x,y,R.uniform(.6,.95),1.6)
# the edge of the park runs into the woods in a soft line
WD=prep(U([GARD.buffer(-3.5),SEA.buffer(3),paths.buffer(3.4),SOL.buffer(3.5)])); GR_=[BIGT,PM,JGL,LIN,PINE_,PM+TR,MAG+ELM]
for _ in range(90000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(VIEW[1]-8,356); p=Point(x,y)
    if WD.contains(p) or FR.contains(p) or not far(x,y,2.4) or not farT(x,y,4.9): continue
    k=max(range(len(GR_)),key=lambda q:grv(x,y,q)+R.uniform(-.09,.09)); addT(GR_[k],x,y,R.uniform(.8,1.12),R.uniform(4.3,5.5),2.4)
for _ in range(90000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(VIEW[1]-8,357); p=Point(x,y)
    if GARD.buffer(-1).contains(p) or SEA.buffer(1.2).contains(p) or not okf(x,y) or not far(x,y,1.8): continue
    add(SHR*3+FRN*2+BOU,x,y,R.uniform(.8,1.2),1.6)
print("plants",len(bpy.data.objects),"drift",nf,flush=True)
