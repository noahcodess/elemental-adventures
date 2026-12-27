# ═════════ planting: nothing left empty. Flower beds, clipped hedges, street trees, tall trees that hide the sides of the White House
TR=[tree(i) for i in range(6)]; PM=[palm(i) for i in range(6)]; CH=[retint(t,'chb') for t in TR[:4]]; DK=[retint(t,'dkl') for t in TR]; YL=[retint(t,'yel') for t in TR[:3]]; MIX=TR*3+DK*4+YL; SHR=[shrub(i) for i in range(4)]
FLS={c:[shrub(40+i*3+k,(c,c,"leaf0")) for k in range(2)] for i,c in enumerate(("fl0","fl1","fl2","fl3","fl4","fl5","fl6"))}
def boxhedge(l=2.0,w=.9,h=.9): b=B(); b.box(l,w,0,h,"hedge","hedge"); return b.done("bh",True)
def topi():
    b=B(); b.cyl(.12,0,.6,"bark",n=5); [ball(b,0,0,z,r,r,r*.9,"hedge",12,8) for z,r in ((1.0,.95),(2.2,.68),(3.1,.42))]; return b.done("tp",True)
def cypress(s):
    b=B(); QQ=random.Random(s); b.cyl(.2,0,.6,"bark",n=5); [b.cyl(1.05*(1-k/9)**.7*QQ.uniform(.92,1.08),.5+k*1.0,1.75+k*1.0,"hedge","leaf0",n=9,r1=.9*(1-(k+.6)/9.4)**.7) for k in range(8)]; return b.done("cy",True)
BH=boxhedge(); TP=topi(); CY=[cypress(i) for i in range(3)]
SQ=[q.buffer(.2) for q in solid]; pS=prep(U(SQ)); hard=U([paths,pst,cirw,inP,yardN,yards,SPL]); pH=prep(hard); pR=prep(roadband.union(TRAM.buffer(4))); GH={}; P1p=prep(P1.buffer(34)); P1n=prep(P1.buffer(14)); LOW=prep(U([slawn.buffer(3),sbox(680,386,790,412),sbox(672,404,798,436),Point(GLOBE[:2]).buffer(20),Point(MOON[:2]).buffer(23),sbox(664,628,700,642),sbox(690,648,784,668)])); north_=lambda q:q
front_=prep(U([aff.translate(q,0,5.5).union(q).convex_hull for q in SQ if q.area>60]))   # ground right in front of a building: only low plants, so the front shows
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
# trees and beds along both sides of every main walkway
for l in (WW,EW):
    for s in (-1,1): hedge(l,s*7.6); along(l,s*9.0,1.25,FLS["fl1" if s>0 else "fl3"]+FLS["fl0"],.85,1.05,1.0,.7); along(l,s*12.2,8.6,CH if s*(1 if l is WW else -1)>0 else MIX,.92,6.5,3.4,2.2); along(l,s*10.6,4.3,SHR,1.15,1.6,1.4,1)
RG=LineString(Point(FX,FY).buffer(RO,96).exterior.coords); RGO=lambda d:LineString(Point(FX,FY).buffer(RO+d,96).exterior.coords)
hedge(RGO(1.5)); along(RGO(2.8),0,1.2,FLS["fl2"]+FLS["fl0"],.85,1.05,1,.6); along(RGO(4.0),0,1.2,FLS["fl4"]+FLS["fl3"],.85,1.05,1,.6); 
for d_ in (6.2,12.4,18.6):   # ribbons of flowers that follow the curve of the fountain across the south lawn
    q=RGO(d_).intersection(slawn.buffer(-1.5)); q=[z for z in getattr(q,"geoms",[q]) if z.length>4]
    for l in q: hedge(l,0,0,.72); [along(l,o,1.05,FLS[c],.8,.95,.8,.5) for o,c in ((1.15,"fl4"),(2.05,"fl3"),(2.95,"fl5"))]
for t in np.arange(0,RGO(6.6).length,8):
    p=RGO(6.6).interpolate(t)
    if not slawn.buffer(4).contains(p) and not LOW.contains(p) and can(p.x,p.y,1.4,2.6) and far(p.x,p.y,5): add(PM,p.x,p.y,.98,5)
# south lawn of the White House: clipped scrolls, red white and blue beds, topiary, low so the house shows
for s in (-1,1):
    for x,y,a,c_,rot,cols in ((24,409.7,7.5,1.5,0,("fl3","fl4")),(40,408.3,7,1.6,0,("fl3","fl5")),(55,408.8,6.5,1.7,0,("fl4","fl3"))):
        q=ell(735+s*x,y,a,c_,s*rot)
        if not q.intersects(U(SQ)) : bed(q.difference(sdrive.buffer(.5)),cols,1.05); hedge(LineString(q.buffer(.75).exterior.coords),0,0,.62)
    [add(TP,735+s*x,y,1.0,2.2) for x,y in ((9,416.4),(18.5,416),(31.5,414.6),(46,417),(50,421.5)) if can(735+s*x,y,.6,1.0)]
    for i in range(6): x,y=735+s*(60+R.uniform(0,8)),409+i*4.6; (add(CH,x,y,.8,5) if can(x,y,2,3) and far(x,y,5) and abs(x-735)>63 else None)
    q=sbox(*sorted((735+s*49,735+s*63)),405.2,407.6) if False else None
hedge(sc((676,407),(690,407.4),(706,407.6)),0,0,.8); hedge(sc((764,407.6),(780,407.4),(794,407)),0,0,.8)
# deep green on both sides of the ride building, so the walkways only see trees
for s in (-1,1):
    for _ in range(900):
        x,y=735+s*R.uniform(40,72),R.uniform(330,404)
        if can(x,y,2.0,2.2) and far(x,y,5.0): add(CH if R.random()<.22 else MIX,x,y,R.uniform(1.0,1.25),5.0)
# Capitol grounds
for s in (-1,1): bed(ell(735+s*24,232,8.6,1.5),("fl4","fl3","fl5"),1.05); bed(ell(735+s*41,232.6,7,1.3),("fl3","fl5"),1.05); hedge(LineString([(735+s*15.5,233.8),(735+s*50,233.8)]),0,0,.8); [add(CY,735+s*x,231.6,.72,2) for x in (16.4,32.2,49.6)]
# street trees in Liberty Square, in brick squares
if "lib" in ONLY:
    for x,y in [(730.2,254),(739.8,254),(730.2,263.5),(739.8,263.5),(730.2,293),(739.8,293),(730.2,300.5),(739.8,300.5)]+[(x,237.2) for x in list(range(612,712,13))+list(range(762,856,13))]+[(x,246.2) for x in (650,664,678)]: put(R.choice(TR),x,y,.52,x,0,ix=1); rem(x,y,2)
    b=B()
    for x,y,a in ((730.6,258.8,90),(739.4,258.8,-90),(730.6,297,90),(739.4,297,-90),(722,236.6,0),(748,236.6,0),(700,245.6,180),(790,236.8,0),(806,236.8,0),(668,236.8,0)): bench(b,x,-y,a)
    b.done("benches")
    for (v,k) in ROOFT: put(R.choice(FLS["fl1"]+SHR),v.x,-v.y,1.1,k,v.z,ix=1)
    for x,y in ((692,262),(691,276),(692.5,290),(780,262),(779,276),(780,292),(697,277.6),(774,280.4)):
        if can(x,y,.4,2,True): add(TR,x,y,.7,4)
# north side of the White House: a loop of hedges and flowers by the porch
for s in (-1,1): bed(ell(735+s*24,318.4,9,1.6),("fl1","fl3"),1.05); hedge(LineString([(735+s*14,316.4),(735+s*46,316.4)]),0,0,.75) if False else None
# Paris: plane trees down the street, chestnuts in the courtyards, geraniums, pots by the tower
if "paris" in ONLY:
    for t in np.arange(12,Lp-10,11.5):
        for s in (-1,1):
            p=off(PS,s*(PHW-2.0)); p=order(p).interpolate(min(t,p.length-2))
            if can(p.x,p.y,.4,.7,True): put(R.choice(TR),p.x,p.y,.5,t,0,ix=1); rem(p.x,p.y,3)
    for q_,n_ in ((yardN,90),(inP,120),(PC([(508,338),(520,300),(548,284),(512,284),(500,296)]),60)):
        x0,y0,x1,y1=q_.bounds; pq=prep(q_)
        for _ in range(n_*6):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if pq.contains(Point(x,y)) and not pS.intersects(Point(x,y).buffer(1.7)) and far(x,y,4.2) and not prep(pst).intersects(Point(x,y).buffer(1)): add(TR,x,y,R.uniform(.5,.68),4.2)
    b=B()
    for a in range(20,170,16):
        x,y=EIF[0]+20.5*math.cos(math.radians(a)),EIF[1]+15.2*math.sin(math.radians(a))
        if can(x,y,.3,.9,True): b.cyl(.85,0,.95,"sgrn","soil2",cx=x,cy=-y,n=10,r1=1.0); put(TP,x,y,.72,a,.9,ix=1)
    b.done("pots")
    for a in range(0,360,9):
        x,y=CIR[0]+24.6*math.cos(math.radians(a)),CIR[1]+24.6*math.sin(math.radians(a))
        if can(x,y,.2,.6,True): put(R.choice(FLS["fl4" if a%18 else "fl6"]),x,y,.75,a,0,ix=1)
    UB=[umbrella("aw0","aw1"),umbrella("aw0","aw0"),umbrella("aw2","aw1")]
    for l_,n0 in ((order(off(PS,-PHW+2.6)),0),):
        for t in (10,13.4,16.8,20.2,24,58,61.5): p=l_.interpolate(t+4); (put(UB[int(t)%3],p.x,p.y,.92,t,0),rem(p.x,p.y,2)) if can(p.x,p.y,.2,1.0,True) and far(p.x,p.y,1.6) else None
    for x,y in ((478,336),(482,340),(503,339),(499,342.5)): put(UB[0],x,y,.95,x,0) if can(x,y,.2,1,True) else None
    hedge(LineString([(605,438.4),(605,434)]),0,0,.8); 
    for s in (-1,1): bed(ell(615+s*18,438.6,11,1.4),("fl4","fl3"),1.05); [add(CY,615+s*x,438.4,.8,2) for x in (9,20,30)]
# the front of the park
if "front" in ONLY:
    for q,cols in ((ell(712.5,612.5,2.6,8),("fl5","fl3","fl0")),(ell(758,613,3.2,6),("fl2","fl6","fl4")),(ell(714,592.5,3,2.2),("fl1","fl3")),(ell(757,592.5,3,2.4),("fl1","fl3")),(ell(735,650.6,11,1.1),("fl0","fl2","fl3")),(ell(700,650.6,7,1.1),("fl1","fl3")),(ell(770,650.4,7,1.1),("fl1","fl3")),(ell(790,626.2,12,1.0),("fl2","fl4"))): bed(q.difference(U(SQ)),cols,1.05); hedge(LineString(q.buffer(.7).exterior.coords),0,0,.62)
    for a in range(0,360,18):
        t=math.radians(a); x,y=GLOBE[0]+17.4*math.cos(t),GLOBE[1]+17.4*math.sin(t)
        if can(x,y,.3,1.0,True) and abs(math.cos(t))>.34 and abs(math.sin(t))>.2 and far(x,y,2): put(TP,x,y,1.05,a,0,ix=1); rem(x,y,2.6)
    for x in (694,702,768,776): put(PM[x%6],x,663.2,.85,x,0,ix=1)
    [add(CY,x,y,.75,2) for x,y in ((768.5,625.4),(811.5,625.4),(716.4,640),(753.6,640)) if can(x,y,.2,.5,True)]
    along(LineString([(640,664.6),(688,664.6)]),0,1.8,SHR,1.1,1.3,1,.6); along(LineString([(784,665.4),(826,665.4)]),0,1.8,SHR,1.1,1.3,1,.6)
# palms down the middle of the main road, shrubs between
for t in np.arange(G0[0]+4,G0[2],10): (put(R.choice(PM),t,680,.95,t,0,ix=1),[put(R.choice(SHR),t+u,680,.85,u,0,ix=1) for u in (2.6,5,7.4)]) if not 700<t<771 else None
for r_,k_,st_ in ((11.5,CH,8.4),(17.5,MIX,8.0)):   # cherry trees in a ring around the fountain walk, but never in front of the house or the front plaza
    q=RGO(r_)
    for t in np.arange(0,q.length,st_):
        p=q.interpolate(t)
        if not LOW.contains(p) and can(p.x,p.y,2,3) and far(p.x,p.y,6) and abs(p.x-FX)>30: add(k_,p.x,p.y,R.uniform(.88,1.02),6)
# everywhere else: mixed trees, thick undergrowth, never open ground
for _ in range(52000):
    x,y=R.uniform(G0[0]+4,G0[2]-4),R.uniform(G0[1]+4,G0[3]-4); p=Point(x,y)
    if not P1p.contains(p): continue
    if can(x,y,2.6,3.0) and far(x,y,5.1) and not front_.contains(p) and not LOW.contains(p) and not 690<y<698.5: add((CH if y<320 and 655<x<812 and R.random()<.3 else MIX) if R.random()<.84 else PM,x,y,R.uniform(.82,1.18),R.uniform(4.7,5.9))
for _ in range(60000):
    x,y=R.uniform(585,880),R.uniform(188,668)
    if R.random()<.35: x,y=R.uniform(462,664),R.uniform(282,448)
    if P1n.contains(Point(x,y)) and not slawn.contains(Point(x,y)) and can(x,y,.7,.9) and far(x,y,1.7): add(SHR if R.random()<.72 else FLS[R.choice(("fl0","fl1","fl2","fl3"))],x,y,R.uniform(.8,1.25),1.5)
# lamps
b=B(); LP=[]
def lamp_at(x,y,kind=0):
    if can(x,y,.05,.7,True) and all((x-u)**2+(y-v)**2>50 for u,v in LP): LP.append((x,y)); (lampost(b,x,-y,4.2,1 if kind==0 else 3) if kind<2 else lantern_(b,x,-y))
for l in (WW,EW):
    for s in (-1,1): q=off(l,s*5.7); [lamp_at(*q.interpolate(t).coords[0],0) for t in np.arange(5,q.length,13)]
[lamp_at(FX+66.9*math.cos(a),FY+66.9*math.sin(a),0) for a in np.arange(.1,6.3,.1963)]; [lamp_at(FX+78*math.cos(a),FY+78*math.sin(a),0) for a in np.arange(.0,6.3,.1963)]
[lamp_at(x,y,1) for x in list(range(610,730,14))+list(range(744,856,14)) for y in (235.6,246.8)]; [lamp_at(x,y,1) for x in (727.6,742.4) for y in range(250,304,11)]
for s in (-1,1): q=order(off(PS,s*(PHW-1.2))); [lamp_at(*q.interpolate(t).coords[0],2) for t in np.arange(6,q.length,12)]
[lamp_at(EIF[0]+22.6*math.cos(a),EIF[1]+16.8*math.sin(a),2) for a in np.arange(.1,3.1,.42)]; [lamp_at(GLOBE[0]+13*math.cos(a),GLOBE[1]+13*math.sin(a),1) for a in np.arange(.4,6.3,.785)]; [lamp_at(x,y,1) for x in range(694,780,12) for y in (651.4,665.6)]; [lamp_at(MOON[0]+20*math.cos(a),MOON[1]+20*math.sin(a),0) for a in np.arange(0,6.3,.7)]
b.done("lamps"); CR=[car(c) for c in ("white","navy","red","metal","dark","teal")]; [put(R.choice(CR),x,y,1,-math.pi/2 if y<680 else math.pi/2) for x,y in ((652,676.4),(676,671.0),(690,683.6),(640,689),(800,676.4),(822,683.4),(786,689),(846,671))]
print("plants",len(bpy.data.objects),flush=True)
