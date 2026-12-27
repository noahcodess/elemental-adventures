# ═════════ Great North: the Icebound arena, Maple Ridge, and the lake with the Muskoka boathouse
NQ=random.Random(23); M("mred","#c9302c",.6,.1,.5,.2,"course",2.2); M("mredd","#a32622",.6,.1); M("icew","#dff2fb",.35,.08,.4,.1,spec=.7); M("iceg","#a9dcf2",.2,.08,.4,.1,spec=.8,emit=.18); M("icel","#e9fbff",.4,.03,1,0,emit=1.6)
LEAF=[(0,1),(.12,.72),(.30,.80),(.24,.42),(.52,.62),(.60,.50),(.90,.54),(.80,.34),(.86,.24),(.50,-.06),(.56,-.20),(.08,-.14),(.08,-.62)]; LEAF=LEAF+[(-x,y) for x,y in LEAF[::-1][:-1]]
def leaf(b,x,y,z,s,m="mred",fn=None):   # a maple leaf laid on a surface
    P_=[(x+u*s,y+v*s) for u,v in LEAF]; tri=__import__("shapely").constrained_delaunay_triangles(PC(P_)) if hasattr(__import__("shapely"),"constrained_delaunay_triangles") else None
    f=fn or (lambda u,v:z); Q=[(u,v,f(u,v)) for u,v in P_]; Q=Q if PC(P_).exterior.is_ccw else Q[::-1]; b.face(Q,m)
# ── the arena: a wide arched roof of white ribs with a big red maple leaf, glass front, ice crystals over the doors
x0,y0,x1,y1=ARENA.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; w,d=x1-x0,y1-y0; b=B(cx,cy); r=b.rect(w,d); b.prism(r,0,11,"wpan" if "wpan" in MATS else "icew","roof2"); nz_=18; zf=lambda t:11+7.5*math.sin(math.pi*t)**.8 if 0<t<1 else 11.0; hs=[zf(k/nz_) for k in range(nz_+1)]; ys=[-d/2-1.2+(d+2.4)*k/nz_ for k in range(nz_+1)]
for k in range(nz_): b.face([(-w/2-1,ys[k],hs[k]),(w/2+1,ys[k],hs[k]),(w/2+1,ys[k+1],hs[k+1]),(-w/2-1,ys[k+1],hs[k+1])],"icew" if 5<k<13 or k in (0,17) else "mred",True)
for s in (-1,1): P_=[(s*(w/2+1),ys[k],hs[k]) for k in range(nz_+1)]; b.face(P_ if s>0 else P_[::-1],"icew"); P_=P_+[(s*(w/2+.0),ys[-1],0),(s*(w/2+.0),ys[0],0)]
hz=lambda v:float(np.interp(v,ys,hs))
for u in np.linspace(-w/2,w/2,12): tube(b,[(u,ys[k],hs[k]+.15) for k in range(nz_+1)],.26,"icew",5)
for k in range(24):   # the big leaf, cut into strips so it follows the arch
    a0,a1=-11.5+k*23/24*1.0,-11.5+(k+1)*23/24; q=PC([(u*13.5,v*13.5+.6) for u,v in LEAF]).intersection(sbox(-20,a0,20,a1))
    for g in getattr(q,"geoms",[q]):
        if g.geom_type=="Polygon" and g.area>.02: P_=list(g.exterior.coords)[:-1]; P_=P_ if PC(P_).exterior.is_ccw else P_[::-1]; b.face([(u,v,hz(v)+.62) for u,v in P_],"mred")
yf=-d/2; n=14
for k in range(n): u=-w/2+w/n*(k+.5); b.box(w/n-.7,.2,.8,9.4,"glasslab" if "glasslab" in MATS else "iceg","icew",cx=u,cy=yf-.12); [b.box(w/n-.6,.3,z,z+.18,"icew","icew",cx=u,cy=yf-.16) for z in (3.6,6.4)]
b.box(30,6,0,8.4,"icew","icew",cy=yf-2.8); b.box(26,.3,.6,4.2,"winlit","icew",cy=yf-5.85); [b.box(.3,.4,.4,4.3,"mredd","mredd",cx=u,cy=yf-5.9) for u in np.linspace(-13,13,14)]; b.box(32,8,8.4,9.0,"mred","icew",cy=yf-3.4); b.box(24,.6,9.0,12.6,"sblk","icew",cy=yf-6.2)
for k in range(26): u=-15+k*1.2; h=NQ.uniform(1.0,2.4); b.cyl(.34,8.4-h,8.4,"icel" if k%3 else "iceg",cx=u,cy=yf-7.2,n=5,r1=.34); 
for k in range(34): s=(-1)**k; u=s*(16+NQ.uniform(0,5.5)); h=NQ.uniform(3,9.5); b.T=move(u,yf-NQ.uniform(1.0,5.2),0,0,NQ.uniform(-14,14),NQ.uniform(-12,12)); b.cyl(NQ.uniform(.5,1.1),0,h,"iceg" if k%3 else "icel",n=6,r1=.05); b.T=None
[(b.box(3,2.4,11.6,13.4,"metal","metal",cx=s*(w/2-6),cy=d/2-4)) for s in (-1,1)]; b.done("arena"); letter("ICEBOUND",cx,-cy+yf-6.6,9.5,2.5,0,"icel",d=.25); solid.append(sbox(x0-2,y0-2,x1+2,y1+7))
b=B()
for k,s in enumerate((-1,1)):   # ice sculptures and flags on the plaza
    X=cx+s*31; b.cyl(1.7,0,.7,"concrete","icew",cx=X,cy=-208,n=8); [b.cyl(.5-.1*j,.7,4.4-j*.9,"iceg" if j%2 else "icel",cx=X+.8*math.cos(j*1.6),cy=-208+.8*math.sin(j*1.6),n=6,r1=.06) for j in range(4)]; solid.append(Point(X,208).buffer(2.2))
for X in (463,473,511,521): b.cyl(.13,0,11,"alu",cx=X,cy=-212.5,n=6); [b.face(f,m) for o,wq,m in ((0,1.1,"mred"),(1.1,2.2,"icew"),(3.3,1.1,"mred")) for f in ([(X+o,-212.5,10.8),(X+o+wq,-212.5,10.8),(X+o+wq,-212.7,8.2),(X+o,-212.7,8.2)],[(X+o,-212.5,8.2),(X+o+wq,-212.5,8.2),(X+o+wq,-212.5,10.8),(X+o,-212.5,10.8)][::-1])]; solid.append(Point(X,212.5).buffer(.7))
b.done("plaza")
# ── Maple Ridge Pancake House, and the Muskoka Dock & Grill in a boathouse on the water
mx0,my0,mx1,my1=MAPLE.bounds; lodge((mx0+mx1)/2,(my0+my1)/2-1.0,mx1-mx0-3,my1-my0-5,6.4,"MAPLE RIDGE","mred","logw",porch=4.0,rise=.34,dorm=4,sgn=1.25,chims=2)
def lakeedge(q): 
    waterbody(q,rocks=True,gap=2.1)
lakeedge(lake)
bx,by=BOAT; b=B(bx,by); b.box(19,13,.25,1.0,"woodd","deck"); [b.cyl(.2,0,1.0,"logd",cx=u,cy=-6.2,n=6) for u in np.linspace(-9,9,7)]; b.box(14,8,1.0,5.6,"mredd","shing",cy=1.8); b.gable(14,8,5.6,3.6,"shing","mredd",cy=1.8,axis="x",o=1.0,th=.35)
for u in (-4.4,0,4.4): b.box(3.1,.14,1.3,4.3,"winlit","icew",cx=u,cy=-2.26); [b.box(.16,.24,1.2,4.4,"icew","icew",cx=u+o,cy=-2.3) for o in (-1.6,0,1.6)]; b.box(3.5,.24,4.3,4.55,"icew","icew",cx=u,cy=-2.3)
b.names=["icew" if q=="trim" else q for q in b.names]; b.done("boathouse"); letter("MUSKOKA",bx,-by-2.6,4.62,.95,0,"icel",d=.12); solid.append(sbox(bx-10,by-7,bx+10,by+8)); b=B()
UT_=umbrella("mred","white"); [put(UT_,bx+u,by+4.6,.95,u,1.0) for u in (-7,-2.4,2.4,7)]
for (x,y,yw,L) in ((634,279,-90+12,15),(607.6,276,0,0)):   # docks with canoes
    if L: b.T=move(x,-y,0,-14); b.box(L,2.4,.55,.8,"deck","deck"); [b.cyl(.2,0,1.6,"logd",cx=u,cy=v,n=6) for u in np.linspace(-L/2+.5,L/2-.5,5) for v in (-1.1,1.1)]; b.T=None
def canoe(x,y,yaw,m): b.T=move(x,-y,.25,yaw); P_=[(-2.6,0),(-1.6,-.5),(0,-.66),(1.6,-.5),(2.6,0),(1.6,.5),(0,.66),(-1.6,.5)]; b.prism(P_,0,.55,m,"wood"); [b.box(.2,1.0,.55,.62,m,m,cx=u) for u in (-1.1,0,1.1)]; b.T=None
canoe(637,275.6,-10,"mred"); canoe(641.6,283,20,"tgrn" if "tgrn" in MATS else "sgrn"); canoe(655,280,-35,"dulcy" if "dulcy" in MATS else "gold2"); canoe(661,289,15,"mred")
def muskoka(x,y,yaw,m):   # the big slanted wooden chair
    b.T=move(x,-y,0,yaw); b.T=b.T@move(0,0,.45,0,0,8); b.box(.8,.9,0,.1,m,m); [b.box(.17,.1,.1,1.2,m,m,cx=u,cy=.46) for u in (-.3,-.1,.1,.3)]; [b.box(.2,1.0,.35,.45,m,m,cx=u,cy=-.05) for u in (-.5,.5)]; b.T=None
for k,a in enumerate(np.arange(20,165,18)): X,Y=652+25.6*math.cos(math.radians(a)),284+17*math.sin(math.radians(a)); (muskoka(X,Y,0+(90-a),("mred","icew","sgrn")[k%3]) if not gnorth.buffer(.8).contains(Point(X,Y)) else None); solid.append(Point(X,Y).buffer(1.1))
def picnic(x,y,yaw=0): b.T=move(x,-y,0,yaw); b.box(2.3,.95,.72,.86,"wood","wood"); [b.box(2.3,.36,.42,.52,"wood","wood",cy=s*.9) for s in (-1,1)]; [b.box(.14,2.0,.1,.72,"logd","logd",cx=s*.8) for s in (-1,1)]; b.T=None; solid.append(Point(x,y).buffer(1.6))
[picnic(x,y,a) for x,y,a in ((596,265,8),(588.6,262.6,-14),(602,271,20),(630,264,0),(645,266.6,0),(664,268,-16))]
b.cyl(1.5,0,.55,"rka","coal",cx=652,cy=-307,n=12); ball(b,652,-307,.9,.6,.6,.8,"fl2",7,5); [b.box(2.4,.6,.0,.55,"logw","logw",cx=652+3.4*c,cy=-307) for c in (-1,1)]; solid.append(Point(652,307).buffer(5)); b.done("lakeside")
