# ═════════ Great North: the Icebound arena, Maple Ridge, and the lake with the Muskoka boathouse
NQ=random.Random(23); M("mred","#c9302c",.6,.1,.5,.2,"course",2.2); M("mredd","#a32622",.6,.1); M("icew","#dff2fb",.35,.08,.4,.1,spec=.7); M("iceg","#a9dcf2",.2,.08,.4,.1,spec=.8,emit=.18); M("icel","#e9fbff",.4,.03,1,0,emit=1.6)
LEAF=[(0,1),(.12,.72),(.30,.80),(.24,.42),(.52,.62),(.60,.50),(.90,.54),(.80,.34),(.86,.24),(.50,-.06),(.56,-.20),(.08,-.14),(.08,-.62)]; LEAF=LEAF+[(-x,y) for x,y in LEAF[::-1][:-1]]
def leaf(b,x,y,z,s,m="mred",fn=None):   # a maple leaf laid on a surface
    P_=[(x+u*s,y+v*s) for u,v in LEAF]; tri=__import__("shapely").constrained_delaunay_triangles(PC(P_)) if hasattr(__import__("shapely"),"constrained_delaunay_triangles") else None
    f=fn or (lambda u,v:z); Q=[(u,v,f(u,v)) for u,v in P_]; Q=Q if PC(P_).exterior.is_ccw else Q[::-1]; b.face(Q,m)
# ── Icebound: the Great North Arena. A big old wooden hockey barn: painted clapboard fronts in a row like a Canadian fishing town, a tall timber lobby in the middle, a long curved roof with cupolas behind
for n_,c in dict(cwred="#c23b32",cwblu="#2f6ea5",cwyel="#e9b23c",cwgrn="#3f8a5c",cwwht="#f3efe4",cwtea="#2f97a0",cworg="#de7634").items(): M(n_,c,.85,.12,.6,.3,"course",.42)
M("iroof","#33566b",.55,.16,.5,.4,"seam",1.5,spec=.45); M("iroofd","#2b4a5d",.6,.16,.5,.4,"seam",1.5)
x0,y0,x1,y1=ARENA.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; w,d=x1-x0,y1-y0; db=d-9; b=B(cx,cy-4.5); r=b.rect(w,db); b.prism(r,0,9.6,"logw","iroofd"); b.prism(b.rect(w+.6,db+.6),0,1.6,"rkc","rkc"); [b.box(.5,.5,0,9.6,"logd","logd",cx=-w/2+w*k/16,cy=s*(db/2+.1)) for k in range(17) for s in (-1,1)]; nz_=16; ys=[-db/2-1.4+(db+2.8)*k/nz_ for k in range(nz_+1)]; hs=[9.6+10.5*math.sin(math.pi*k/nz_)**.72 for k in range(nz_+1)]
for k in range(nz_): b.face([(-w/2-1.4,ys[k],hs[k]),(w/2+1.4,ys[k],hs[k]),(w/2+1.4,ys[k+1],hs[k+1]),(-w/2-1.4,ys[k+1],hs[k+1])],"iroof",True)
for s in (-1,1): P_=[(s*(w/2+.3),ys[k],hs[k]-.1) for k in range(nz_+1)]; b.face(P_ if s>0 else P_[::-1],"cwred"); tube(b,[(s*(w/2+1.4),ys[k],hs[k]+.1) for k in range(nz_+1)],.42,"cwwht",6)
hz=lambda v:float(np.interp(v,ys,hs)); [tube(b,[(u,ys[k],hs[k]+.12) for k in range(nz_+1)],.2,"iroofd",4) for u in np.linspace(-w/2+7,w/2-7,9)]
for u in (-30,-15,0,15,30):   # white cupolas along the ridge
    z=hz(0)-.3; b.box(3.2,3.2,z,z+2.8,"cwwht","iroof",cx=u); [b.box(.7,.1,z+.8,z+2.2,"winlit","cwwht",cx=u+o,cy=-1.66) for o in (-.8,.8)]; b.hip(3.2,3.2,z+2.8,2.0,"cwred",cx=u,o=.5); b.cyl(.07,z+4.6,z+6.2,"gold2",cx=u,n=5)
for u in (-22,22): b.T=move(u,-db*.27,hz(-db*.27)+.05,0,0,-22); b.box(9,4.6,0,.5,"cwwht","iceg"); [b.box(.16,4.6,.5,.62,"cwwht","cwwht",cx=o) for o in (-2.2,0,2.2)]; b.T=None
b.names=["cwwht" if q=="trim" else q for q in b.names]; b.done("arena")
yf=y1-9   # the row of painted houses across the front
FR=[(9.2,"cwyel",7.4),(8.6,"cwblu",8.8),(9.4,"cwred",7.0),(8.8,"cwtea",8.6)]; X=x0+.4
def clap(xc,w_,wall,H,ix):
    b=B(xc,yf+4.6); D=9.6; b.prism(b.rect(w_,D),0,H,wall,"iroof"); b.gable(w_,D,H,w_*.52,"iroofd" if ix%2 else "shing",wall,axis="y",o=.7,th=.35); [b.box(.45,.2,0,H,"cwwht","cwwht",cx=s*(w_/2-.2),cy=-D/2-.05) for s in (-1,1)]; [stick(b,(s*w_/2,-D/2-.12,H),(0,-D/2-.12,H+w_*.52),.17,"cwwht",5) for s in (-1,1)]
    b.box(w_-1.4,.16,.6,3.4,"winlit","cwwht",cy=-D/2-.06); [b.box(.2,.24,.4,3.5,"cwwht","cwwht",cx=u,cy=-D/2-.1) for u in np.linspace(-w_/2+.8,w_/2-.8,5)]; b.awning((-w_/2+.5,-D/2-.1),(w_/2-.5,-D/2-.1),3.9,1.8,.6,("cwred","cwblu","cwgrn")[ix%3],"cwwht"); [win(b,u,-D/2,4.7,1.2,1.9,"winlit" if (ix+k)%2 else "glassd","cwwht",0,True) for k,u in enumerate((-w_*.24,w_*.24))]; win(b,0,-D/2,H+.6,1.2,1.7,"winlit","cwwht",0,True); b.names=["cwwht" if q=="trim" else q for q in b.names]; b.done("clap")
for side in (-1,1):
    X=cx+side*12.4
    for ix,(w_,m,H) in enumerate(FR if side>0 else [(8.8,"cwgrn",8.6),(9.2,"cworg",7.2),(8.8,"cwtea",8.8),(8.6,"cwred",7.2)]):
        if abs(X+side*w_-cx)>w/2+1: break
        clap(X+side*w_/2,w_,m,H,ix); X+=side*w_
# the lobby: heavy timber frame, a wall of warm glass, the name in lit ice, crossed hockey sticks and a puck clock
b=B(cx,yf+3.2); W_,D_,H_=24.6,17,11.5; b.prism(b.rect(W_,D_),0,H_,"logw","iroof"); b.prism(b.rect(W_+.8,D_+.8),0,1.7,"rkc","rkc"); b.gable(W_,D_+3.6,H_,11.2,"cwred","logw",axis="y",o=1.5,th=.55,cy=-1.8); yq=-D_/2; b.box(W_-3,.2,.4,H_-3.6,"winlit","logd",cy=yq-.12); [b.box(.34,.4,.2,H_-3.4,"logd","logd",cx=u,cy=yq-.2) for u in np.linspace(-W_/2+1.5,W_/2-1.5,9)]; b.box(W_-2.6,.44,4.0,4.4,"logd","logd",cy=yq-.2)
yg=yq-3.6; b.face([(-W_/2+1.4,yg+.02,H_+.1),(W_/2-1.4,yg+.02,H_+.1),(0,yg+.02,H_+9.9)],"winlit"); [stick(b,(s*(W_/2+.2),yg-.16,H_),(0,yg-.16,H_+11),.36,"logd",6) for s in (-1,1)]; [stick(b,(u,yg-.12,H_),(u,yg-.12,H_+(1-abs(u)/(W_/2))*10.8),.17,"logd",5) for u in np.linspace(-W_/2+3,W_/2-3,7)]; stick(b,(-W_/2,yg-.2,H_),(W_/2,yg-.2,H_),.42,"logd",6)
[ (b.cyl(.62,1.6,H_,"logd",cx=s*u,cy=yg+.5,n=10),b.box(2.1,2.1,0,2.0,"rka","rkc",cx=s*u,cy=yg+.5)) for s in (-1,1) for u in (W_/2-1.0,W_/2-7.2)]
# the marquee: a big old theater sign over the doors, the name inside rows of glowing bulbs, with a lit canopy under it
M("mqr","#a3201f",.45,.08,.4,.05,spec=.6); M("mqn","#14233c",.4,.08,.4,.05,spec=.6); M("mqb","#ffe9a6",.3,.02,1,0,emit=2.4); M("mqw","#fff7e2",.35,.03,1,0,emit=1.5)
MW,MZ0,MZ1=25.4,H_-4.2,H_+1.5; ym=yg-1.5; nA=16; top_=lambda u:MZ1+1.5*max(0,1-(u/(MW*.30))**2)**.5 if abs(u)<MW*.30 else MZ1
MQO=[(-MW/2,MZ0),(MW/2,MZ0),(MW/2,MZ1)]+[(u,top_(u)) for u in np.linspace(MW*.30,-MW*.30,nA)]+[(-MW/2,MZ1)]
def plate(o,m,y0_,y1_):   # the sign's outline moved in by o, as a flat plate
    q=PC(MQO).buffer(-o,join_style=2) if o else PC(MQO); P_=list(q.exterior.coords)[:-1]; P_=P_ if q.exterior.is_ccw else P_[::-1]; b.face([(u,y0_,z) for u,z in P_],m); [b.face([(P_[(k+1)%len(P_)][0],y0_,P_[(k+1)%len(P_)][1]),(P_[k][0],y0_,P_[k][1]),(P_[k][0],y1_,P_[k][1]),(P_[(k+1)%len(P_)][0],y1_,P_[(k+1)%len(P_)][1])],m) for k in range(len(P_))]
plate(0,"goldh",ym,yg-.4); plate(.22,"mqr",ym-.10,ym); plate(1.12,"goldh",ym-.16,ym); plate(1.28,"mqn",ym-.22,ym)
for o,st,r_ in ((.66,.86,.24),(1.28,.70,.13)):   # two rows of bulbs all the way around the name
    l=PC(MQO).buffer(-o,join_style=2).exterior; nb=int(l.length/st); [ball(b,q.x,ym-.24,q.y,r_,r_,r_,"mqb",8,6) for q in (l.interpolate(k*l.length/nb) for k in range(nb))]
b.prism([(-MW/2-.8,ym-3.0),(MW/2+.8,ym-3.0),(MW/2-.2,yg-.3),(-MW/2+.2,yg-.3)],MZ0-.95,MZ0-.1,"mqr","mqr"); [b.box(MW+1.7,.12,z,z+.14,"goldh","goldh",cy=ym-3.02) for z in (MZ0-.95,MZ0-.24)]; [ball(b,u,ym-3.1,MZ0-.52,.19,.19,.19,"mqb",8,6) for u in np.linspace(-MW/2-.3,MW/2+.3,34)]; b.box(MW-1,2.6,MZ0-1.05,MZ0-.95,"mqw","mqw",cy=ym-1.3)
star_=[(0,0)]; [ball(b,s*(MW/2-2.6),ym-.4,(MZ0+MZ1)/2,.62,.2,.62,"mqw",10,7) for s in (-1,1)]
for s in (-1,1):   # crossed sticks over the glass
    stick(b,(-s*3.0,yg-.5,H_+3.5),(s*2.4,yg-.5,H_+8.4),.22,"cwyel",6); stick(b,(-s*3.0,yg-.5,H_+3.5),(-s*4.4,yg-.5,H_+3.4),.3,"cwyel",6)
b.T=move(0,yg-.8,H_+5.9,0,0,90); b.cyl(1.15,-.1,.25,"sblk","icel",n=22); b.T=None; b.names=["logd" if q=="trim" else q for q in b.names]; b.done("lobby"); letter("ICEBOUND",cx,-(yf+3.2)+yg-1.5-.30,H_-2.72,3.0,0,"mqw",d=.22,font="limelight"); solid.append(sbox(x0-2,y0-2,x1+2,y1+1)); solid.append(sbox(cx-13.4,y1,cx+13.4,y1+5.6))
# the plaza: four round gardens in a row, each with a Canadian flag in the middle, fire pits to the side, maples in stone rings
FLB=[(465.6,203.4),(483.2,203.4),(504.8,203.4),(522.4,203.4)]; QF=random.Random(3)
def canflag(b,x,y,h=12.5,w=6.4,t=3.2):   # a big flag, half lifted by the wind
    b.cyl(.34,0,.9,"rka","rkc",cx=x,cy=y,n=10); b.cyl(.15,.9,h,"alu",cx=x,cy=y,n=8,r1=.09); ball(b,x,y,h+.2,.26,.26,.26,"goldh",8,6); n=16; P=lambda u,v:(x+.12+u*w,y-.5*math.sin(u*5.2)*u-.18*v,h-.35-v*t-.5*u*u)
    for i in range(n):
        u0,u1=i/n,(i+1)/n; m="mred" if (u0+u1)/2<.25 or (u0+u1)/2>.75 else "cwht"
        for j in range(4): f=[P(u0,(j+1)/4),P(u1,(j+1)/4),P(u1,j/4),P(u0,j/4)]; b.face(f,m); b.face(f[::-1],m)
    for e in (-1,1): L_=[P(.5+q*.19,.46-v*.42) for q,v in LEAF]; L_=[(p[0],p[1]+e*.07,p[2]) for p in L_]; ccw=PC([(p[0],p[2]) for p in L_]).exterior.is_ccw; b.face(L_ if ccw==(e<0) else L_[::-1],"mred")
b=B()
for X,Y in FLB:
    b.cyl(4.3,0,.62,"rka","soil2",cx=X,cy=-Y,n=36); ring(b,X,-Y,.62,4.15,.26,"rkc",n=36,m=6); canflag(b,X,-Y); solid.append(Point(X,Y).buffer(4.6))
for X,Y in ((541,192.6),(541,206.2)): b.cyl(1.4,0,.55,"rka","coal",cx=X,cy=-Y,n=12); ball(b,X,-Y,.9,.55,.55,.75,"fl2",7,5); [b.box(2.2,.6,0,.5,"logw","logw",cx=X+3*c,cy=-Y) for c in (-1,1)]+[b.box(.6,2.2,0,.5,"logw","logw",cx=X,cy=-Y+3*c) for c in (-1,1)]; solid.append(Point(X,Y).buffer(4.2))
MAPR=[(455.4,191.4),(533.6,199.6),(533.4,190.6),(549.4,199.4)]
for X,Y in MAPR: b.cyl(2.1,0,.6,"rkc","soil2",cx=X,cy=-Y,n=16); solid.append(Point(X,Y).buffer(2.3))
b.done("plaza")
# ── Maple Ridge Pancake House, and the Muskoka Dock & Grill in a boathouse on the water
mx0,my0,mx1,my1=MAPLE.bounds; lodge((mx0+mx1)/2,(my0+my1)/2-1.0,mx1-mx0-3,my1-my0-5,6.4,"MAPLE RIDGE","mred","logw",porch=4.0,rise=.34,dorm=4,sgn=1.25,chims=2)
def lakeedge(q): 
    waterbody(q,rocks=True,gap=2.1)
[lakeedge(q_) for q_ in (U([lake,brook]).buffer(1).buffer(-1),pondw,ponde)]
footbridge(670.2,265.6,-52,8.2,8.4,"logd")   # the lake walk goes over the brook
b=B()
for fx,fy,ax in ((414,104,0),(600,98,0),(690,235,0)):   # little falls where each brook starts, tumbling over boulders
    [boulder(b,fx+NQ.uniform(-5.5,5.5),fy+NQ.uniform(-4.5,1),NQ.uniform(1.4,2.6),NQ.uniform(0,.8)) for _ in range(11)]; [boulder(b,fx+u,fy-2.4,2.4,2.0) for u in (-2.6,2.6)]
    for w_,o,m in ((2.6,.0,"lakes"),(1.7,.16,"foam")): f=[(fx-w_/2,-(fy-2.0),4.6+o),(fx+w_/2,-(fy-2.0),4.6+o),(fx+w_/2,-(fy+1.6)-.0,.35+o),(fx-w_/2,-(fy+1.6),.35+o)]; b.face(f,m); b.face(f[::-1],m)
    [ball(b,fx+NQ.uniform(-1.6,1.6),-(fy+2+NQ.uniform(-.6,1)),.35,.5,.45,.3,"foam",6,4) for _ in range(7)]
for q_ in (pondw,ponde,lake.difference(brook.buffer(3))):   # stepping stones, fallen logs and lily pads
    L_=q_.exterior.length
    for t in np.arange(3,L_,17): p=q_.exterior.interpolate(t); boulder(b,p.x,p.y,NQ.uniform(1.0,1.7)) if not WALKP[0].contains(p) else None
for X,Y in ((418,193),(428,188),(609,178),(664,291)): [(lambda z_:b.cyl(NQ.uniform(.4,.7),z_,z_+.05,"moss2" if "moss2" in MATS else "leaf0",cx=X+NQ.uniform(-2.4,2.4),cy=-Y+NQ.uniform(-1.6,1.6),n=9))(.12+.012*_) for _ in range(6)]
b.done("falls2"); b=B(432,203); b.cyl(3.6,.3,.75,"woodd","deck",n=20); [b.cyl(.12,.75,1.8,"logd",cx=3.4*math.cos(a),cy=3.4*math.sin(a),n=5) for a in np.arange(.8,3.6,.35)]; tube(b,[(3.4*math.cos(a),3.4*math.sin(a),1.8) for a in np.arange(.8,3.4,.2)],.09,"logd",5); b.done("lookout2"); solid.append(Point(424,206).buffer(1))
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
for k,a in enumerate(np.arange(20,165,18)): X,Y=652+25.6*math.cos(math.radians(a)),284+17*math.sin(math.radians(a)); (muskoka(X,Y,0+(90-a),("mred","icew","sgrn")[k%3]) if not U([gnorth,WLK,brook]).buffer(1.5).contains(Point(X,Y)) else None); solid.append(Point(X,Y).buffer(1.1))
def picnic(x,y,yaw=0): b.T=move(x,-y,0,yaw); b.box(2.3,.95,.72,.86,"wood","wood"); [b.box(2.3,.36,.42,.52,"wood","wood",cy=s*.9) for s in (-1,1)]; [b.box(.14,2.0,.1,.72,"logd","logd",cx=s*.8) for s in (-1,1)]; b.T=None; solid.append(Point(x,y).buffer(1.6))
[(muskoka(X,Y,a,m)) for X,Y,a,m in ((436.6,199.6,40,"mred"),(441,198.6,20,"icew"),(615,186,-60,"mred"),(617,181,-80,"sgrn"))]
[picnic(x,y,a) for x,y,a in ((447,199.4,0),(596,265,8),(588.6,262.6,-14),(602,271,20),(630,264,0),(645,266.6,0),(664,268,-16))]
b.cyl(1.5,0,.55,"rka","coal",cx=652,cy=-307,n=12); ball(b,652,-307,.9,.6,.6,.8,"fl2",7,5); [b.box(2.4,.6,.0,.55,"logw","logw",cx=652+3.4*c,cy=-307) for c in (-1,1)]; solid.append(Point(652,307).buffer(5)); b.done("lakeside")
