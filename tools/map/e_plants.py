# ═════════ planting: nothing left empty. Flower beds, clipped hedges, street trees, tall trees that hide the sides of the White House
TR=[tree(i) for i in range(6)]; PM=[palm(i) for i in range(6)]; CH=[retint(t,'chb') for t in TR[:4]]; DK=[retint(t,'dkl') for t in TR]; YL=[retint(t,'yel') for t in TR[:3]]; MIX=TR*3+DK*4+YL; SHR=[shrub(i) for i in range(4)]
FLS={c:[shrub(40+i*3+k,(c,c,"leaf0")) for k in range(2)] for i,c in enumerate(("fl0","fl1","fl2","fl3","fl4","fl5","fl6"))}
def boxhedge(l=2.0,w=.9,h=.9): b=B(); b.box(l,w,0,h,"hedge","hedge"); return b.done("bh",True)
def topi():
    b=B(); b.cyl(.12,0,.6,"bark",n=5); [ball(b,0,0,z,r,r,r*.9,"hedge",12,8) for z,r in ((1.0,.95),(2.2,.68),(3.1,.42))]; return b.done("tp",True)
def cypress(s):
    b=B(); QQ=random.Random(s); b.cyl(.2,0,.6,"bark",n=5); [b.cyl(1.05*(1-k/9)**.7*QQ.uniform(.92,1.08),.5+k*1.0,1.75+k*1.0,"hedge","leaf0",n=9,r1=.9*(1-(k+.6)/9.4)**.7) for k in range(8)]; return b.done("cy",True)
BH=boxhedge(); TP=topi(); CY=[cypress(i) for i in range(3)]
exec(open("e_trees.py").read())
FIR=[fir(i) for i in range(7)]; LAR=[refir(t,"lar") for t in FIR[:3]]; BSP=[refir(t,"bsp") for t in FIR[2:6]]; SFR=[fir(60+i,R.uniform(7,9.5)) for i in range(4)]; MPG=[retint(t,"mpg") for t in TR[:3]]; MPR=[retint(t,"mpr") for t in TR[1:4]]; MAP=[retint(t,'map') for t in TR[:4]]; PLN=[retint(t,'pln') for t in TR[:4]]; MAG=[retint(t,'mag') for t in TR[:3]]; ELM=[retint(t,'elm') for t in TR[:5]]; JAC=[retint(t,'jac') for t in TR[:3]]; ELD=[retint(t,"eld") for t in TR[:4]]; ELG=[retint(t,"elg") for t in TR[:5]]; BOU=[retint(s,'bou') for s in SHR]; LAV=[shrub(90+k,("lav","lav","leaf0")) for k in range(2)]; HYD=[shrub(94+k,("fl5","chb3","leaf0")) for k in range(2)]
# what grows where: every land gets its own trees
_wp=sorted([(p[1],p[0]) for p in WW.coords if p[1]>229]); _ep=sorted([(p[1],p[0]) for p in EW.coords if p[1]>229])
rim_=lambda y:math.sqrt(max(0,79**2-(min(y,590)-512)**2))
WX=lambda y:float(np.interp(y,[p[0] for p in _wp],[p[1] for p in _wp])) if y<474 else 735-rim_(y)
EX=lambda y:float(np.interp(y,[p[0] for p in _ep],[p[1] for p in _ep])) if y<474 else 735+rim_(y)
TRIN_=prep(PC(TRL.coords).buffer(9))
def zone(x,y):
    if x>1085: return "south"   # past the tram it's plain Florida woods
    if y>586 and not (x<612 and TRIN_.contains(Point(x,y))): return "front"
    if y>586: return "taiga"
    if y<206: return "north" if x<612 else ("dc" if x<858 else "south")
    if x<WX(y)-2:
        if y<=250 or (y<262 and x<480): return "north"
        if x<470 and y<452: return "elder"
        if y>398 and y<488 and x<652: return "elder"
        return "europe" if y<446 else "taiga"
    if x<700 and y<306: return "north"
    if x>EX(y)+2: return ("fiesta" if y<322 else ("wonder" if y<468 else ("meadow" if x<1076 else "south"))) if x>EX(y)+13 else ("fiesta" if y<300 else ("garden" if y<470 else "south"))
    if x>770 and y<306: return "fiesta"
    return "dc"
from mathutils import noise as _mn
grv=lambda x,y,k=0,s=.030:_mn.noise(Vector((x*s+k*17.3,y*s-k*9.1,k*3.7+1.5)))   # slow noise: trees of one kind stand together in groves
# each land: groves by kind. The first list that wins the noise there gets the tree, with a few strays mixed in
GROVE={"front":[TR,LIN,PM,PM,OLI+TR],"dc":[ELM,CH,LIN,MAG,TR,PCH],"europe":[PLN,LIN,POP,PLN,CH+PLN],"north":[FIR,MAP,BIR,MPG,PNE,MPR,BSP+FIR,MAP],"taiga":[FIR,FIR+SFR,PNE,BSP,LAR,BIR,FIR],"fiesta":[PM,JAC,TR,OLI,PM,YL],"garden":[TR,JAC,CH,MAG,LIN],"south":[TR,PM,LIN,DK,PM],"elder":[ELG,ELD,FIR,BSP,ELG+ELD],"wonder":[CH,JAC,MAG,PCH,LIN,YL],"meadow":[TR,ELM,LIN,YL,BIR,DK]}
SHZ={"elder":SHR*3+LAV*3+FLS["fl5"],"wonder":SHR+FLS["fl0"]+FLS["fl1"]+FLS["fl2"]+FLS["fl6"]+FLS["fl5"]+FLS["fl3"],"meadow":SHR*3+FLS["fl2"]+FLS["fl3"]+FLS["fl0"],"front":SHR*2+FLS["fl1"]+FLS["fl2"],"dc":SHR*3+HYD*2+FLS["fl4"]+FLS["fl3"]+FLS["fl5"],"europe":SHR*2+LAV*4+FLS["fl1"]+FLS["fl3"],"north":SHR*4+FLS["fl4"],"taiga":SHR*4+FLS["fl3"],"fiesta":SHR*2+BOU*3+FLS["fl2"]+FLS["fl6"],"garden":SHR*2+FLS["fl0"]+FLS["fl1"]+FLS["fl6"]+FLS["fl2"],"south":SHR*4+BOU}
def grow(x,y):
    z=zone(x,y); L=GROVE[z]; k=max(range(len(L)),key=lambda q:grv(x,y,q,.05 if z=="wonder" else .030)+R.uniform(-.09,.09)) if R.random()<.86 else R.randrange(len(L)); cold=z in ("taiga","north"); fam=L[k]
    nearw=z in ("north","taiga") and WATN.distance(Point(x,y))<7.5
    if nearw and R.random()<(.55 if z=="north" else .22): fam=WIL if R.random()<.45 else BIR
    s_=R.uniform(.55,.78) if z=="wonder" else R.uniform(.72,1.0) if z=="elder" else R.uniform(.82,1.18); add(fam,x,y,s_,R.uniform(3.6,4.4) if cold else R.uniform(3.9,4.9) if z=="elder" else R.uniform(4.6,5.9))
WATN=U([GNW,river])
_tk=[LineString([(p[0],p[1]) for p in globals()[k]]).buffer(1.6) for k in ("Phg","Prr") if k in globals()]+([LineString([(p[0],p[1]) for p in Pcd if not inside(*p)]).buffer(1.6)] if "Pcd" in globals() else [])
TRKF=prep(U([aff.translate(q,0,d) for q in _tk for d in (0,1.8,3.6,5.4,7.0)]+[aff.translate(q,0,d) for q in (lands2,tramw,river,GNW) for d in (0,2,4,5.5)]+[Point(-9999,0).buffer(1)]+(SGN if "SGN" in globals() else [])))
SQ=[q.buffer(.2) for q in solid]; pS=prep(U(SQ)); hard=U([paths,pst,paths_g,inP,SPL]); pH=prep(hard); pR=prep(roadband); GH={}; P1p=prep(P1.buffer(34)); P1n=prep(P1.buffer(14)); LOW=prep(U([slawn.buffer(3),sbox(680,386,790,412),sbox(672,404,798,436),Point(GLOBE[:2]).buffer(20),sbox(676,196,794,206)])); north_=lambda q:q
front_=prep(U([aff.translate(q,0,5.5).union(q).convex_hull for q in SQ if q.area>60 and q.convex_hull.area<q.area*3]))   # ground right in front of a building: only low plants, so the front shows
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def can(x,y,r,wall,hardok=False): p=Point(x,y); return not(pR.intersects(p.buffer(r)) or pS.intersects(p.buffer(wall)) or (not hardok and pH.intersects(p.buffer(r))))
def add(k,x,y,s,d,z=0,rot=None): rem(x,y,d); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28) if rot is None else rot,z,ix=1)
def along(l,o,step,k,s,d,wall=2.2,r=.9,hardok=False,jit=.06):
    q0=off(l,o) if o else l
    for i in range(int(q0.length/step)):
        p=q0.interpolate((i+.5)*step)
        if can(p.x,p.y,r,wall,hardok) and far(p.x,p.y,d): add(k,p.x,p.y,s*R.uniform(1-jit,1+jit),d)
def hedge(l,o=0,z=0,s=1):   # one clean clipped hedge along a line
    q=off(l,o) if o else l
    for t in np.arange(.9,q.length-.6,1.8*s):
        p,w=q.interpolate(t),q.interpolate(t+.3); a=math.atan2(-(w.y-p.y),w.x-p.x)
        if can(p.x,p.y,.35,.7): put(BH,p.x,p.y,s,a,z,ix=1); rem(p.x,p.y,1.0)
def bed(poly,cols,gap=1.15,z=0,s=.82):   # flowers in stripes of color
    x0,y0,x1,y1=poly.bounds; pp=prep(poly.buffer(-.35)); y=y0; i=0
    while y<y1:
        x=x0+(i%2)*gap/2
        while x<x1:
            if pp.contains(Point(x,y)): c=cols[int((y-y0)/gap)%len(cols)]; put(R.choice(FLS[c]),x+R.uniform(-.15,.15),y+R.uniform(-.15,.15),s*R.uniform(.85,1.15),R.uniform(0,6),z,ix=1); rem(x,y,1.0)
            x+=gap
        y+=gap*.86; i+=1
wring_in=prep(PC(wring.coords).buffer(-6.2))
# the fountain: flowers behind the fence, a few low shrubs, and palms at the top of the terraces like the photo
if "fount" in ONLY:
    k=0
    for x,y,z in FBED:
        if far(x,y,.85) or k<0: pass
    for r_ in (46.2,47.2,48.1):
        for i in range(int(6.283*r_/1.15)): a=i*1.15/r_; put(R.choice(FLS[("fl0","fl2","fl1","fl3","fl0")[int(a*22)%5]] if r_<47.8 else SHR),FX+r_*math.cos(a),FY+r_*math.sin(a),.72,a,-1.85,ix=1)
    for i in range(32):
        a=(i+.5)*6.28318/32; dd=min(abs(math.atan2(math.sin(a+s),math.cos(a+s))) for s in STA)
        if dd>.075: x,y=FX+65.2*math.cos(a),FY+65.2*math.sin(a); put(PM[i%6] if math.sin(a)<.12 else TP,x,y,.9 if math.sin(a)<.12 else 1.25,a*3,-.1,ix=1); rem(x,y,3)
# both sides of every main walkway: a clipped hedge, a ribbon of flowers, then the trees of that land
ROWT={"elder":ELG+ELD,"wonder":CH+JAC,"meadow":TR,"dc":CH+PCH,"europe":PLN+LIN,"north":MAP+MPG+MPR+BIR,"taiga":FIR+PNE,"fiesta":JAC,"garden":CH+JAC,"south":TR,"front":PM}; RIB={"elder":None,"wonder":("fl0","fl6"),"meadow":("fl2","fl0"),"dc":("fl4","fl3"),"europe":None,"north":("fl4","fl2"),"taiga":("fl3","fl3"),"fiesta":("fl2","fl1"),"garden":("fl0","fl6"),"south":("fl2","fl0"),"front":("fl1","fl2")}
for l in (WW,EW):
    for s in (-1,1):
        hedge(l,s*7.6)
        for o_,st_,wh in ((9.0,1.25,0),(12.2,8.4,1),(10.6,4.3,2)):
            q=off(l,s*o_)
            for t in np.arange(.6,q.length,st_):
                p=q.interpolate(t); z=zone(p.x,p.y)
                if wh==0 and can(p.x,p.y,.7,1.0) and far(p.x,p.y,1.05): add(LAV if RIB[z] is None else FLS[RIB[z][int(t/6)%2]],p.x,p.y,.85,1.05)
                if wh==1 and can(p.x,p.y,2.2,3.2) and far(p.x,p.y,6): add(ROWT[z],p.x,p.y,R.uniform(.88,1.0),6.2)
                if wh==2 and can(p.x,p.y,1,1.4) and far(p.x,p.y,1.6): add(SHZ[z],p.x,p.y,1.12,1.6)
RGO=lambda d:LineString(Point(FX,FY).buffer(RO+d,96).exterior.coords)
hedge(RGO(1.5)); along(RGO(2.8),0,1.2,FLS["fl2"]+FLS["fl0"],.85,1.05,1,.6); along(RGO(4.0),0,1.2,FLS["fl4"]+FLS["fl3"],.85,1.05,1,.6)
for d_ in (6.2,12.4,18.6):   # ribbons of flowers that follow the curve of the fountain across the south lawn
    q=RGO(d_).intersection(slawn.buffer(-1.5)); q=[z for z in getattr(q,"geoms",[q]) if z.length>4]
    for l in q: hedge(l,0,0,.72); [along(l,o,1.05,FLS[c],.8,.95,.8,.5) for o,c in ((1.15,"fl4"),(2.05,"fl3"),(2.95,"fl5"))]
for t in np.arange(0,RGO(6.8).length,8):
    p=RGO(6.8).interpolate(t)
    if not slawn.buffer(4).contains(p) and not LOW.contains(p) and can(p.x,p.y,1.4,2.6) and far(p.x,p.y,5): add(FIR if zone(p.x,p.y)=="taiga" else PM if p.y>470 else CH,p.x,p.y,.95,5)
# south lawn of the White House: clipped scrolls, red white and blue beds, topiary, low so the house shows
for s in (-1,1):
    for x,y,a,c_,rot,cols in ((24,409.7,7.5,1.5,0,("fl3","fl4")),(40,408.3,7,1.6,0,("fl3","fl5")),(55,408.8,6.5,1.7,0,("fl4","fl3"))):
        q=ell(735+s*x,y,a,c_,s*rot)
        if not q.intersects(U(SQ)) : bed(q.difference(sdrive.buffer(.5)),cols,1.05); hedge(LineString(q.buffer(.75).exterior.coords),0,0,.62)
    [add(TP,735+s*x,y,1.0,2.2) for x,y in ((9,416.4),(18.5,416),(31.5,414.6),(46,417),(50,421.5)) if can(735+s*x,y,.6,1.0)]
    for i in range(6): x,y=735+s*(60+R.uniform(0,8)),409+i*4.6; (add(CH,x,y,.8,5) if can(x,y,2,3) and far(x,y,5) and abs(x-735)>63 else None)
    q=sbox(*sorted((735+s*49,735+s*63)),405.2,407.6) if False else None
hedge(sc((676,407),(690,407.4),(706,407.6)),0,0,.8); hedge(sc((764,407.6),(780,407.4),(794,407)),0,0,.8)
# Washington: cherry trees and elms in rows down both sides of the White House, so the walkways only see trees
for s in (-1,1):
    for x_,k_ in ((43,ELM),(50,CH),(57,ELM),(64,CH)):
        for y in np.arange(338,384,6.4): (add(k_,735+s*x_,y+(x_%2)*2,R.uniform(.95,1.1),5.4) if can(735+s*x_,y,2.0,2.4) and far(735+s*x_,y,5) else None)
# Capitol: tables under umbrellas on the patio, clipped hedges, red, white and blue beds between the wings
UC=[umbrella("aw0","aw1"),umbrella("aw3","aw1")]
for s in (-1,1):
    for i,(x,y) in enumerate(((17,200.6),(22,202.2),(27,200.6),(32,202.2),(37,200.8),(42.4,202.4))): put(UC[i%2],735+s*x,y,.95,x,0); rem(735+s*x,y,2)
    bed(ell(735+s*24,192.6,7.4,1.6),("fl4","fl3","fl5"),1.05); hedge(LineString([(735+s*16.5,195.4),(735+s*31.5,195.4)]),0,0,.8); [add(CY,735+s*x,192.4,.72,2) for x in (16.0,32.0)]
# Liberty Square: elms in brick squares, benches and lamps all the way down the avenue
if "lib" in ONLY:
    for x,y in [(x,y) for x in (728.8,741.2) for y in (241,250,271,280,289,298)]+[(x,206.8) for x in list(range(622,686,13))+list(range(803,852,13))]: put(R.choice(ELM),x,y,.5,x,0,ix=1); rem(x,y,2)
    b=B(); [bench(b,x,-y,a) for x,a in ((728.4,90),(741.6,-90)) for y in (236.4,245.6,266,275.6,284.6,293.6)]; [bench(b,x,-206.4,0) for x in (628,654,820)]; b.done("benches")
    for (v,k) in ROOFT: put(R.choice(FLS["fl1"]+SHR),v.x,-v.y,1.1,k,v.z,ix=1)
    UL=umbrella("fl6","fl3")
    for x,y in ((704.6,305.4),(709.4,306.6),(714.6,305.6),(720,306.8)): put(UL,x,y,.95,x,0) if can(x,y,.2,.6,True) else None
    for s in (-1,1): [add(MAG,735+s*30.5,y,.72,4.2) for y in (233,243,253,263,273,283,293) if can(735+s*30.5,y,1,2)]; hedge(LineString([(735+s*34.6,228),(735+s*34.6,299)]))
for s in (-1,1): bed(ell(735+s*24,316.6,8.6,1.1),("fl4","fl3","fl5"),1.05)
# Paris: plane trees along the curbs, a formal garden behind the tower with clipped hedges, lavender, cypress and roses
if "paris" in ONLY:
    for l_ in (off(S1,-7.4),off(S1,7.4)):
        for t in np.arange(6,l_.length-4,10.4):
            p=l_.interpolate(t)
            if can(p.x,p.y,.3,.7,True) and far(p.x,p.y,3): put(R.choice(PLN),p.x,p.y,.5,t,0,ix=1); rem(p.x,p.y,3)
    gl=garden.difference(paths_g.buffer(.9)).difference(U(SQ).buffer(1.2)).buffer(-1.2)
    for z in getattr(gl,"geoms",[gl]):
        if z.area<30: continue
        hedge(LineString(z.exterior.coords),0,0,.8)
        for w in getattr(z.buffer(-2.0),"geoms",[z.buffer(-2.0)]): along(LineString(w.exterior.coords),0,1.15,LAV,.85,1.0,.8,.5) if w.area>10 else None
        for w in getattr(z.buffer(-4.0),"geoms",[z.buffer(-4.0)]): bed(w.difference(w.buffer(-1.7)),("fl1","fl3"),1.1) if w.area>14 else None
    for x in (498,505,533,541,549,557): [add(CY,x,y,.95,2.4) for y in (277.6,286.6) if can(x,y,.5,1.0)]
    UB=[umbrella("aw0","aw1"),umbrella("aw0","aw0"),umbrella("aw2","aw1")]
    for i,(x,y) in enumerate(((507.6,340.2),(511.6,340.8),(526.4,340.8),(530.6,340.2),(629.6,356.6),(633.4,357.4),(637.4,356.8),(641,357.6),(551,341.4),(599.6,346.4),(588.4,346.6))): (put(UB[i%3],x,y,.9,x,0),rem(x,y,2)) if can(x,y,.2,.5,True) else None
    b=B()
    for x,y in ((516,341),(522,341)):
        if can(x,y,.3,.4,True): b.cyl(.85,0,.95,"sgrn","soil2",cx=x,cy=-y,n=10,r1=1.0); put(TP,x,y,.72,x,.9,ix=1)
    [bench(b,x,-y,0) for x,y in ((500,281.2),(508,281.2),(536,281.2),(546,281.2))]; b.done("pots")
    for a in range(18,163,9):
        x,y=CIR[0]+21.0*math.cos(math.radians(a)),CIR[1]+20.4*math.sin(math.radians(a))
        if can(x,y,.2,.4,True) and abs(x-CIR[0])>9: put(R.choice(FLS["fl4" if a%18 else "fl6"]),x,y,.75,a,0,ix=1)
# the front of the park: a ring of palms in big planters with benches, topiary around the globe, café tables
if "front" in ONLY:
    b=B(); GP=RIN.buffer(-13);
    for x,y in ((690,642),(690,668),(704,680.0),(780,642),(780,668),(766,680.0),(676,655),(794,655)):
        b.cyl(2.6,0,.75,"marble","soil2",cx=x,cy=-y,n=24); ring(b,x,-y,.75,2.5,.14,"marbled",n=24,m=5); put(PM[int(x)%6],x,y,.78,x,.6,ix=1); [put(R.choice(FLS[("fl1","fl2","fl3")[k%3]]),x+1.7*math.cos(k*.785),y+1.7*math.sin(k*.785),.72,k,.6,ix=1) for k in range(8)]; [bench(b,x+3.4*math.cos(a),-y+3.4*math.sin(a),math.degrees(a)+90) for a in (0,1.571,3.142,4.712)]
    b.done("planters")
    for a in range(10,370,20):
        t=math.radians(a); x,y=GLOBE[0]+17.4*math.cos(t),GLOBE[1]+17.4*math.sin(t)
        if can(x,y,.3,1.0,True) and abs(math.cos(t))>.42: put(TP,x,y,1.05,a,0,ix=1); rem(x,y,2.6)
    for x in (677,686,695,775,784,793): put(PM[int(x)%6],x,734.6,.85,x,0,ix=1)
    for x,y in ((704,633.4),(709,634.6),(714,633.4)): put(UBC[1],x,y,.95,x,0)
    for x,y in ((672.4,640),(676.4,636),(681,633.2),(670.6,645)): put(UBC[0],x,y,.95,x,0)
# palms and shrubs down the middle of the main road
for t in np.arange(4,MR.length-4,10):
    p=MR.interpolate(t)
    if not 698<p.x<772: put(R.choice(PM),p.x,p.y,.95,t,0,ix=1); [(lambda q:put(R.choice(SHR),q.x,q.y,.85,u,0,ix=1))(MR.interpolate(t+u)) for u in (2.6,5,7.4)]
for s in ("left","right"): along(MR.parallel_offset(13.4,s),0,1.8,SHR,1.05,1.3,1,.6)
if "wonder" in ONLY:   # the carousel's gardens: rings of roses, hydrangeas and lavender, clipped balls, cherry trees and palms
    cx_,cy_,cr_=CARO; HYP=[shrub(200+k,(c1,c2,"leaf0")) for k,(c1,c2) in enumerate((("fl1","chb0"),("chb2","chb3"),("fl0","lav"),("lav","chb3"),("fl5","lav"),("chb0","fl3")))]
    rr_=lambda r_,st,f,s_,d_:[(lambda x,y:(add(f(a),x,y,s_,d_) if can(x,y,.5,.35) and far(x,y,d_) else None))(cx_+r_*math.cos(a),cy_+r_*math.sin(a)) for a in np.arange(0,6.2832,st/r_)]
    rr_(18.3,1.05,lambda a:FLS["fl3"],.72,.9); rr_(19.3,1.15,lambda a:HYP[int(a/6.2832*18)%2],.95,1.0); rr_(20.5,1.2,lambda a:HYP[2+int(a/6.2832*14)%2],1.0,1.05); rr_(21.7,1.2,lambda a:HYP[(4,0,5,3)[int(a/6.2832*20)%4]],.95,1.05); rr_(22.6,1.0,lambda a:LAV,.72,.85)
    for a in np.arange(.22,6.4,.5236): x,y=cx_+20.6*math.cos(a),cy_+20.6*math.sin(a); (put(TP,x,y,.92,a,0,ix=1),rem(x,y,1.4)) if can(x,y,.4,.5) else None
    for a in np.arange(.05,6.3,.42): x,y=cx_+25.3*math.cos(a),cy_+25.3*math.sin(a); (add(HYP,x,y,1.25,1.5) if can(x,y,.8,.6) else None)
    for x,y,k,s_ in ((861.5,356,CH,.62),(859.6,382,CH,.66),(867,392,PM,.8),(880,398,CH,.6),(908.6,399,PM,.8),(872.6,350.4,PM,.8),(893,346.8,CH,.5),(912,348.6,PM,.78),(921.6,351,CH,.55),(882,392.6,JAC,.5)): (add(k,x,y,s_,3.2) if can(x,y,.6,.8) else None)
    for a in np.arange(0,6.28,.05):
        for r_ in (26.8,28.4,30.0,31.6): x,y=cx_+r_*math.cos(a),cy_+r_*math.sin(a); (add((HYP[int(a*7+r_)%6],) and HYP[int(a*7+r_)%6],x,y,R.uniform(.8,1.05),1.35) if 852<x<921 and wring_in.contains(Point(x,y)) and can(x,y,.7,.7) and far(x,y,1.35) else None)
gard_=prep(garden.buffer(1.5))
# everywhere else: the trees of that land, thick undergrowth, never open ground
nzp=lambda x,y:_mn.noise(Vector((x*.035,y*.035,9.1))); FARZ={"taiga":3.9,"north":3.9,"elder":4.1,"wonder":7.5,"meadow":6.2}
for q_,kk in ((fiesta,("fl2","fl1","fl6")),(gnorth,("fl4","fl3","fl6","fl4")),(elane,None),(wonder,("fl0","fl2","fl3","fl6","fl5","fl1"))):   # ribbons of flowers along the new walkways
    for g_ in getattr(q_.buffer(.95),"geoms",[q_.buffer(.95)]):
        for l_ in [g_.exterior]+list(g_.interiors):
            for t in np.arange(0,l_.length,1.15):
                p=l_.interpolate(t)
                if can(p.x,p.y,.6,.8) and far(p.x,p.y,1.0): add(LAV if kk is None else FLS[kk[int(t/5)%len(kk)]],p.x,p.y,.82,1.0)
for g_ in getattr(trails.buffer(1.0),"geoms",[trails.buffer(1.0)]):
    for l_ in [g_.exterior]+list(g_.interiors):
        for t in np.arange(0,l_.length,2.1):
            p=l_.interpolate(t+R.uniform(-.6,.6))
            if can(p.x,p.y,.6,.8) and far(p.x,p.y,1.4): add(SHR+FLS["fl3"],p.x,p.y,R.uniform(.7,1.0),1.4)
for _ in range(206000):
    x,y=R.uniform(G0[0]+4,G0[2]-4),R.uniform(G0[1]+4,G0[3]-4); p=Point(x,y)
    if P1p.contains(p) and can(x,y,2.6,3.0) and not TRKF.contains(p) and far(x,y,FARZ.get(zone(x,y),5.1)) and (zone(x,y)!="meadow" or nzp(x,y)>-.04) and not front_.contains(p) and not LOW.contains(p) and not gard_.contains(p): grow(x,y)
for _ in range(252000):
    x,y=R.uniform(VIEW[0]-12,VIEW[2]+12),R.uniform(VIEW[1]-12,VIEW[3]); p=Point(x,y)
    if zone(x,y)=="meadow" and nzp(x*2.2,y*2.2)<.12: continue
    if P1n.contains(p) and not slawn.contains(p) and not garden.contains(p) and can(x,y,.7,.9) and far(x,y,1.7): add(SHZ[zone(x,y)],x,y,R.uniform(.8,1.25),1.5)
if "elder" in ONLY: [put(R.choice(k),x,y,q,x,z,ix=1) for k,x,y,q,z in ((ELD,PORT[0]-6.6,389.5,.62,9.4),(ELG,PORT[0]+6.4,390.5,.5,9.0),(ELD,PORT[0]+10,392,.42,5.6),(BOU,PORT[0]-2,391,1.0,11.6),(LAV,PORT[0]+2.4,391,1.0,11.6))]   # small trees on the hill over the tunnel
if "north" in ONLY: [put(R.choice(k),X,Y,.55,i,.6,ix=1) for i,((X,Y),k) in enumerate(zip(MAPR,(MAP,MPG,MPR,MAP,MPG,MAP)))]
if "north" in ONLY:   # the round flag gardens: red and white rings, little evergreens around the pole
    for X,Y in FLB:
        for r_,c_,n_ in ((3.55,"fl4",20),(2.75,"fl3",15),(1.95,"fl4",10)): [put(R.choice(FLS[c_]),X+r_*math.cos(k*6.2832/n_),Y+r_*math.sin(k*6.2832/n_),.7,k,.55,ix=1) for k in range(n_)]
        [put(TP,X+1.15*math.cos(k*1.5708+.785),Y+1.15*math.sin(k*1.5708+.785),.5,k,.55,ix=1) for k in range(4)]
if "signs" in ONLY:
    for X,Y,yw,L_,W_ in ISL:   # the flower islands under the signs
        a_=math.radians(yw); cc=("fl4","fl3","fl4") if X<700 else ("fl2","fl1","fl6")
        for j,v in enumerate((-W_*.3,0,W_*.3)):
            for u in np.arange(-L_/2+.9,L_/2-.8,.95): put(R.choice(FLS[cc[j]]),X+u*math.cos(a_)+v*math.sin(a_),Y-u*math.sin(a_)+v*math.cos(a_),.72,u,.36,ix=1)
    for X,Y,yw in LSB:   # Liberty Square's arches stand in round beds of red, white and blue with clipped evergreens
        for r_,c_,n_ in ((3.6,"fl4",16),(4.5,"fl3",20),(5.4,"fl5",24)):
            for k in range(n_):
                a_=k*6.2832/n_; x,y=X+r_*math.cos(a_),Y+r_*math.sin(a_)
                if can(x,y,.5,.1): rem(x,y,.8); put(R.choice(FLS[c_]),x,y,.72,a_,0,ix=1)
        for k in range(4):
            a_=k*1.5708+.785; x,y=X+6.6*math.cos(a_),Y+6.6*math.sin(a_)
            if can(x,y,.7,.6): rem(x,y,1.6); put(TP,x,y,.95,0,0,ix=1)
# lamps
b=B(); LP=[]
def lamp_at(x,y,kind=0):
    if can(x,y,.05,.7,True) and all((x-u)**2+(y-v)**2>50 for u,v in LP): LP.append((x,y)); (lampost(b,x,-y,4.2,1 if kind==0 else 3) if kind<2 else lantern_(b,x,-y))
for l in (WW,EW):
    for s in (-1,1): q=off(l,s*5.7); [lamp_at(*q.interpolate(t).coords[0],0) for t in np.arange(5,q.length,13)]
[lamp_at(FX+66.9*math.cos(a),FY+66.9*math.sin(a),0) for a in np.arange(.1,6.3,.1963)]; [lamp_at(FX+78*math.cos(a),FY+78*math.sin(a),0) for a in np.arange(.0,6.3,.1963)]
for q_,kd in ((fiesta,0),(gnorth,2),(wonder,0),(elane,2),(trails,2)):
    for g_ in getattr(q_.buffer(.7),"geoms",[q_.buffer(.7)]):
        for l_ in [g_.exterior]+list(g_.interiors): [lamp_at(*l_.interpolate(t).coords[0],kd) for t in np.arange(4,l_.length,15)]
[lamp_at(x,206.2,1) for x in list(range(618,686,14))+list(range(786,856,14))]; [lamp_at(x,221.8,1) for x in list(range(690,722,14))+list(range(750,850,14))]; [lamp_at(x,y,1) for x in (727.0,743.0) for y in range(232,304,9)]
for s in (-1,1): q=off(S1,s*8.0); [lamp_at(*q.interpolate(t).coords[0],2) for t in np.arange(4,q.length,12)]
[lamp_at(x,y,2) for x,y in ((496,285),(512,274),(526,274),(556,285),(586,372),(632,372),(599,378),(619,378))]
[lamp_at(x,y,1) for x in range(670,802,13) for y in (636.4,681)]; [lamp_at(x,y,1) for x in (721.6,748.4) for y in (592,603,612)]; [lamp_at(x,737.2,1) for x in range(674,800,12)]; [lamp_at(x,604.6,0) for x in (674,710)]
b.done("lamps"); CR=[car(c) for c in ("white","navy","red","metal","dark","teal")]
for x,s,ln in ((600,0,1),(634,0,-1),(682,0,1),(812,0,-1),(850,0,1),(890,0,-1),(612,1,-1),(660,1,1),(690,1,-1),(790,1,1),(838,1,-1),(880,1,1)):
    l=mrs[s]; t=min(np.arange(0,l.length,1.0),key=lambda u:abs(l.interpolate(u).x-x)); p,q=l.interpolate(t),l.interpolate(t+1); a=math.atan2(-(q.y-p.y),q.x-p.x); put(R.choice(CR),p.x+1.95*ln*math.sin(a),p.y+1.95*ln*math.cos(a),1,a+(math.pi/2 if s else -math.pi/2))
print("plants",len(bpy.data.objects),flush=True)
