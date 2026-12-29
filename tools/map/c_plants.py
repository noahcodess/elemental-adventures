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
WAL=U([SEA]+([HPOOL,SPA,DECK] if HOTEL else [])+pools+[ell(*GEC)]); TIL=U([MLE,SLE,GRL]).buffer(.6); HARD=U([paths,rd,lots,BLO.difference(BLI),cir(ORT+2)]); SOL=U([q.buffer(.3) for q in solid if not q.is_empty]); BEDU=U(BEDP)
WAL=U([WAL,Point(sx_,sy_).buffer(10.6)]); P0_=prep(U([HARD.buffer(.45),WAL.buffer(.9),SOL,TIL])); PT=prep(U([HARD.buffer(1.5),WAL.buffer(1.7),SOL.buffer(1.1),TIL.buffer(.8)])); PB_=prep(U([HARD.buffer(2.6),WAL.buffer(2.4),SOL.buffer(2.8),TIL.buffer(2.2)]))
FR=prep(U([aff.translate(q.buffer(.2),0,d) for q in solid if q.area>70 and q.area<5000 for d in (0,3.5,7)]+[aff.translate(p_,0,d) for p_ in pools for d in (0,3.5,6.5)]+[aff.translate(cir(ORT),0,d) for d in (0,4,8)])); GA=prep(GARD.difference(SEA)); GAi=prep(GARD.buffer(-4))
okf=lambda x,y:not P0_.contains(Point(x,y)); okt=lambda x,y:not PT.contains(Point(x,y)) and not FR.contains(Point(x,y)); okb=lambda x,y:not PB_.contains(Point(x,y)) and not FR.contains(Point(x,y))
# what blooms where
PAL={"eclipse":[F["fl5"],LAV,WHT,F["fl3"]],"gate":[F["fl0"],F["fl6"],WHT,LAV],"moon":[WHT,SLV,LAV,F["fl3"]],"palm":[F["fl1"],F["fl2"],MLY,F["fl6"]],"grill":[F["fl2"],F["fl6"],F["fl4"],MLY],"lawn":[F["fl1"],WHT,MLY,F["fl0"]],"lagoon":[F["fl5"],LAV,WHT,MLY],"river":[LAV,MLY,F["fl5"],WHT]}
PAL["walk"]=[LAV,F["fl0"],WHT,F["fl6"]]
PAL["hotel"]=[F["fl6"],WHT,LAV,F["fl0"]]; PAL["hpool"]=[F["fl1"],F["fl2"],WHT,F["fl6"]]
def zone(x,y):
    if HOTEL and x>404: return "hpool" if Point(x,y).distance(DECK)<16 else "hotel"
    if x<126 and y<56 or x<30: return "walk"
    if x>326: return "river"
    if y>300: return "lagoon"
    if y<100: return "gate"
    if x<166 and y<224: return "eclipse"
    if x>240 and y<214: return "palm"
    if y<130: return "moon"
    if x<196: return "grill"
    return "lawn"
for l,w_ in ([(RPM,2.9)]+[(l,2.6) for l in HP] if HOTEL else [])+[(MAIN,9),(LOOPL,5),(WS,4),(ES,4),(SOUTH,7),(HG,4.8),(RWK,2.8),(LPW,3.2),(LPE,3.2)]:   # small flowering trees, two by two
    for t in np.arange(4,l.length-2,6.8):
        for s in (-1,1):
            p,q=l.interpolate(t),l.interpolate(min(l.length,t+.5)); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; d=w_+R.uniform(2.6,3.8); x,y=p.x-dy/n_*s*d,p.y+dx/n_*s*d
            if okt(x,y) and GA.contains(Point(x,y)) and farT(x,y,4.4): z=zone(x,y); addT(JAC if z in("eclipse","lagoon") else MAG+PCH if z=="moon" else PCH+JAC if z=="river" else PCH,x,y,R.uniform(.52,.68),4.2)
def palms(pts,s=(.72,.92),k=None,d=3.6): [addT(k or PM,x,y,R.uniform(*s),d) for x,y in pts if okt(x,y) and farT(x,y,d)]
palms([(OR[0]+46.2*math.cos(a),OR[1]+46.2*math.sin(a)) for a in np.arange(.05,6.3,.135)],(.78,.94))   # a ring of palms around the Orrery Fountain
palms([(200+s*14.4,y) for s in (-1,1) for y in np.arange(134,164,5.6)],(.8,.95)); palms([(200+s*11.6,y) for s in (-1,1) for y in np.arange(250,332,6.4)],(.74,.88))
palms([(C0[0]+42.6*math.cos(a),C0[1]+42.6*math.sin(a)) for a in np.arange(-3.0,.45,.142)],(.82,1.0))   # around the arrival plaza
palms([(x,(30 if x<-10 else 30+4*(x+12)/178)+s*(8.2 if x<-10 else 11.6)) for x in list(np.arange(-124,132,6.6))+([x-d_ for d_ in SH for x in np.arange(-124,-12,6.6)] if LOTS else []) for s in (-1,1)],(.78,.94))   # the long walk, both sides
palms([(x,y) for x in np.arange(-430 if LOTS else -150,12,8.2) for y in (105.2,)],(.72,.86)); palms([(x,342.6+4.2) for x in np.arange(74,160,7.4)]+[(x,350.4) for x in np.arange(250,336,7.4)],(.7,.84))
for (x,y,r) in PLP: palms([(x+(r+7.4)*math.cos(a),y+(r+7.4)*math.sin(a)) for a in np.arange(0,6.28,5.6/(r+7.4))],(.66,.84),PM+PM+SPM)
palms([(sx_+13.4*math.cos(a),sy_+13.4*math.sin(a)) for a in np.arange(0,6.2,.42)],(.66,.84))
for p_,d_ in ((EP1,3.4),(EP2,3.4)): l_=p_.buffer(d_).exterior; palms([(lambda q:(q.x,q.y))(l_.interpolate(t)) for t in np.arange(0,l_.length,5.2)],(.62,.8))
for x,y in ECPL: put(R.choice(MAG+PCH),x,y,.46,R.uniform(0,6),1.2,ix=1)
[put(R.choice(PM),BL[0]+13*math.cos(a),BL[1]+7.4*math.sin(a),R.uniform(.8,.95),R.uniform(0,6),0,ix=1) for a in np.arange(.2,6.3,.7)]; [addT(BIGT,BL[0]+q,BL[1],.8,4) for q in (-5,5)]
if HOTEL:
    for l_,d_,s_ in [(RPM,5.6,7.0)]+[(l,8.6,8.4) for l in RDH]: palms([(p_.x-dy_*q/n_,p_.y+dx_*q/n_) for t in np.arange(3,l_.length-2,s_) for q in (-d_,d_) for p_,w_ in ((l_.interpolate(t),l_.interpolate(min(l_.length,t+.4))),) for dx_,dy_ in ((w_.x-p_.x,w_.y-p_.y),) for n_ in (math.hypot(dx_,dy_) or 1,)],(.74,.92))
    l_=DECK.buffer(4.4).exterior; palms([(p_.x,p_.y) for t in np.arange(0,l_.length,5.4) for p_ in (l_.interpolate(t),)],(.72,.9)); l_=DECK.buffer(-2.2).exterior; palms([(p_.x,p_.y) for t in np.arange(0,l_.length,17) for p_ in (l_.interpolate(t),)],(.6,.72))
    palms([(LX+(LA_-9)*math.cos(a),LY+(LB_-8.4)*math.sin(a)) for a in np.arange(.2,6.3,.62)],(.8,.95))
for q_ in BEDP:   # the beds in the middle of the walks: clipped hedge edge, rings of flowers, a palm or a flowering tree in the center
    c_=q_.centroid; K_=PAL[zone(c_.x,c_.y)] if c_.y>60 or c_.x>126 else [F["fl0"],F["fl6"],WHT,F["fl1"],LAV]; o_=R.randrange(4)
    for i,d in enumerate(np.arange(.55,6,.78)):
        z=q_.buffer(-d)
        if z.is_empty: break
        l=z.exterior
        for t in np.arange(0,l.length,.82): p_=l.interpolate(t); add(K_[(o_+i)%len(K_)],p_.x,p_.y,.62,.6)
    lo=q_.bounds; hz=lo[2]-lo[0]>lo[3]-lo[1]; n_=3 if max(lo[2]-lo[0],lo[3]-lo[1])>13 else 1
    for j in range(n_): u=(j-(n_-1)/2)*5.0; addT(PM if n_>1 and j!=1 else JAC+PCH,c_.x+(u if hz else 0),c_.y+(0 if hz else u),R.uniform(.5,.66),2.2)
# island beds: a flowering tree or three palms in the middle, flowers in rings around them
nb=0; BEDS=[]
for _ in range(6000):
    x,y=R.uniform(290 if HOTEL else 20,640 if HOTEL else 352),R.uniform(60 if HOTEL else -10,342); r_=R.uniform(3.4,6.2)
    if nb>(80 if HOTEL else 64): break
    if not GARD.buffer(-6).contains(Point(x,y)) or PB_.intersects(Point(x,y).buffer(r_)) or FR.contains(Point(x,y)) or any(math.hypot(x-u,y-v)<w+r_+4.6 for u,v,w in BEDS) or not farT(x,y,5): continue
    nb+=1; BEDS.append((x,y,r_)); K_=PAL[zone(x,y)]; o_=R.randrange(4); e_=R.uniform(.7,1); th=R.uniform(0,3.1)
    if nb%3==0: [addT(PM,x+1.7*math.cos(a+th),y+1.7*math.sin(a+th),R.uniform(.66,.9),2.6) for a in (0,2.1,4.2)]
    else: addT((JAC,PCH,MAG)[nb%3] if nb%2 else (PCH,JAC)[nb%4>1],x,y,R.uniform(.66,.9),5)
    for i,q in enumerate(np.arange(1.1,r_,.84)):
        for j in range(int(6.2832*q/.88)): a=j*.88/q; w=q*(1+.22*math.sin(2*a+th)); u,v=x+w*math.cos(a),y+w*e_*math.sin(a); (add(K_[(o_+min(3,int(i*4/(r_/.84))))%4],u,v,R.uniform(.62,.76),.76) if okf(u,v) and far(u,v,.72) else None)
print("beds",nb)
nf=0
for q_ in polys(U([paths,Point(OR).buffer(42),rd.intersection(sbox(0,-30,120,140))]).buffer(.75)):   # the drifts
    for l_ in [q_.exterior]+list(q_.interiors):
        L_=l_.length
        for t in np.arange(0,L_,.92):
            p=l_.interpolate(t); q=l_.interpolate((t+.3)%L_); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; nx,ny=dy/n_,-dx/n_
            if paths.contains(Point(p.x+nx,p.y+ny)): nx,ny=-nx,-ny
            v=grv(p.x,p.y,3,.045)+.35*grv(p.x,p.y,5,.13)
            if v<-.30: continue
            D=.7+min(1,(v+.30)*2.0)*4.6; k=PAL[zone(p.x,p.y)]; c0=int((grv(p.x,p.y,8,.028)+1)*6)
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
        if (x<x_ and abs(y-y_)<2.2) or (y>y_ and abs(x-x_)<2.2): continue
        put(R.choice(k) if isinstance(k,list) else k,x,y,s_*(1.25 if k is BH else 1),math.atan2(-ry_*math.cos(a),-rx_*math.sin(a)) if k is BH else R.uniform(0,6),0,ix=1); rem(x,y,.8)
for a in np.arange(.3927,6.3,.7854): put(R.choice(SPM),x_+rx_*.865*math.cos(a),y_+ry_*.865*math.sin(a),.62,R.uniform(0,6),0,ix=1); rem(x_+rx_*.865*math.cos(a),y_+ry_*.865*math.sin(a),3.4)
b=B(); [cbench(b,x_+rx_*.56*math.cos(a),y_+ry_*.56*math.sin(a),math.degrees(math.atan2(-math.cos(a),-math.sin(a))),2.2,"cst3") for a in np.arange(.7854,6.3,1.5708)]; b.done("mb")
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
for q in [s for s in solid if 90<s.area<5000 and s.geom_type=="Polygon" and s.centroid.y<340 and s.distance(Point(OR))>45]:
    l=q.buffer(1.1).exterior
    for t in np.arange(0,l.length,1.25):
        p=l.interpolate(t)
        if okf(p.x,p.y) and not PAL is None and far(p.x,p.y,1.0) and not WAL.contains(p): add(SHR+(F["fl0"] if p.y<60 else F["fl5"]),p.x,p.y,.66,1.1)
# groves of big old trees and palms standing in the grass, with room between them
for _ in range(9000):
    x,y=R.uniform(288,686) if HOTEL else R.uniform(16,356),R.uniform(-20,350)
    if not GAi.contains(Point(x,y)) or not okb(x,y): continue
    v=grv(x,y,1,.022)
    if v<-.30 or not far(x,y,2.4) or not farT(x,y,5.8): continue
    w=grv(x,y,12,.05); addT(PM if w>.08 else BIGT if w>-.16 else SPM+PM if x>240 else MAG+BIGT+JAC,x,y,R.uniform(.72,1.0),R.uniform(5.2,7.0),2.4)
for _ in range(16000):   # low planting under them, thick
    x,y=R.uniform(288,686) if HOTEL else R.uniform(16,356),R.uniform(-20,350); v=grv(x,y,1,.022)
    if v<-.10 or not GAi.contains(Point(x,y)) or not okf(x,y) or TIL.contains(Point(x,y)) or not far(x,y,1.45): continue
    add(SHR*2+FRN*2+PAL[zone(x,y)][int((grv(x,y,14,.05)+1)*4)%4]+HYD,x,y,R.uniform(.62,.98),1.4)
# between the garden and the open land the woods begin; west of the park it stays grass with trees, like around the Harbor
FD=prep(FIELD.buffer(-4)); WD=prep(U([GARD.buffer(-3),SEA.buffer(3),HARD.buffer(3.4),SOL.buffer(3.5),FIELD.difference(FIELD.buffer(-1e-3)) if 0 else SEA])); GR_=[BIGT,PM,JGL,LIN,PINE_,PM+TR,MAG+ELM]
for _ in range(120000):
    x,y=R.uniform(max(VIEW[0]-10,G0[0]+8),VIEW[2]+10),R.uniform(VIEW[1]-8,VIEW[3]+6 if HOTEL else 358); p=Point(x,y)
    if FD.contains(p) or WD.contains(p) or FR.contains(p) or not far(x,y,2.4) or not farT(x,y,4.9): continue
    k=max(range(len(GR_)),key=lambda q:grv(x,y,q)+R.uniform(-.09,.09)); addT(GR_[k],x,y,R.uniform(.8,1.12),R.uniform(4.3,5.5),2.4)
for _ in range(90000):
    x,y=R.uniform(max(VIEW[0]-10,G0[0]+8),VIEW[2]+10),R.uniform(VIEW[1]-8,VIEW[3]+6 if HOTEL else 359); p=Point(x,y)
    if FD.contains(p) or GARD.buffer(-1).contains(p) or SEA.buffer(1.2).contains(p) or not okf(x,y) or not far(x,y,1.8): continue
    add(SHR*3+FRN*2+BOU,x,y,R.uniform(.8,1.2),1.6)
TRF=TR
def along(l,step,k,s,d,off=0):
    for t in np.arange(step/2,l.length,step):
        p,q=l.interpolate(t),l.interpolate(min(l.length,t+.3)); dx,dy=q.x-p.x,q.y-p.y; n=math.hypot(dx,dy) or 1; x,y=p.x-dy/n*off+R.uniform(-.1,.1),p.y+dx/n*off+R.uniform(-.1,.1)
        if d>4 and x<-10 and abs(y-30)<10: continue   # keep the garden walk open
        if okf(x,y) and far(x,y,d) and farT(x,y,d): (addT(k,x,y,s*R.uniform(.9,1.1),d,1.2) if d>4 else add(k,x,y,s*R.uniform(.9,1.1),d))
for L_ in (HLOT,) if HOTEL else [LA,LB]+([z for p_ in LCP for z in p_] if LOTS else []): along(L_.buffer(3.2).exterior,1.8,SHR,.95,1.3); along(L_.buffer(6.6).exterior,10,TRF+PM,.8,6)
along(LineString([(-172,120),(6,120)]),10,TRF,.84,6,14); along(LineString([(-160,356),(28,353)]),3,SHR,1.05,1.7); along(LineString([(-160,352),(28,348.6)]),10,PM,.92,6)
for q in GREEN: c=q.centroid; put(R.choice(TRF),c.x,c.y-1.6,.62,R.uniform(0,6),ix=1); [put(R.choice(SHR),c.x,c.y+u,.75,R.uniform(0,6),ix=1) for u in (1.6,3)]
WF=prep(U([HARD.buffer(4),SEA.buffer(3)]))
for _ in range(9000):   # clumps of trees in the open grass
    x,y=R.uniform(-450 if LOTS else -190,-90 if LOTS else 30),R.uniform(-86,150 if LOTS else 346); X_,Y_2=x+900,y-500; v=math.sin(X_*.035+1.3)*math.cos(Y_2*.041+.6)+.55*math.sin(X_*.09+Y_2*.07)
    if not FIELD.contains(Point(x,y)) or v<(-.15 if x<-150 or y<100 else .02) or WF.contains(Point(x,y)) or GARD.contains(Point(x,y)) or not farT(x,y,R.uniform(5.8,7)): continue
    addT(TRF if R.random()<.8 else PM if x<-40 or R.random()<.6 else JAC+PCH,x,y,R.uniform(.8,1.15),6,1.6)
print("plants",len(bpy.data.objects),"drift",nf,flush=True)
