# ═════════ Ignition Labs: the place that learned to make fire in every color. Gray steel and poured concrete over a seam of coal that never stopped burning
LQ=random.Random(404); COLS=("B","G","V","P",None); CGL={"B":"ltcy","G":"grl","V":"vil","P":"fP1",None:"orl","O":"orl"}
def ibeam(b,p,q,r=.30,m="pdk"): stick(b,p,q,r*1.35,m,4)
def flood(b,x,y,z,s=1.0): b.box(2.6*s,.4,z,z+1.3*s,"pdk","pdk",cx=x,cy=y); [b.box(.95*s,.3,z+.18*s,z+1.1*s,"ltcy","ltcy",cx=x+q*s,cy=y-.24) for q in (-.6,.6)]
def lattice(b,x,y,w,z0,z1,m="pdk",t=.8):   # a steel lattice tower
    f=lambda z:w/2*(1-(1-t)*(z-z0)/(z1-z0)); [ibeam(b,(x+sx*f(z0),y+sy*f(z0),z0),(x+sx*f(z1),y+sy*f(z1),z1),.2,m) for sx in (-1,1) for sy in (-1,1)]; n=max(1,int((z1-z0)/2.6))
    for k in range(n): a,c=z0+(z1-z0)*k/n,z0+(z1-z0)*(k+1)/n; [stick(b,(x-f(a)*q,y+sy*f(a),a),(x+f(c)*q,y+sy*f(c),c),.09,"pdl",4) for sy in (-1,1) for q in (-1,1)]; [stick(b,(x-f(c),y+sy*f(c),c),(x+f(c),y+sy*f(c),c),.1,m,4) for sy in (-1,1)]
def burner(b,x,y,z,s,col): b.cyl(.8*s,z,z+1.2*s,"pdk","coal",cx=x,cy=y,n=14,r1=1.25*s); ring(b,x,y,z+1.2*s,1.27*s,.09*s,CGL[col],n=16,m=4); flame(b,x,y,z+.9*s,1.45*s,LQ,col)
def ftube(b,x,y,z,r,h,col): ftank(b,x,y,z,r,h,cap="steelg",n=16,fl=2 if r>1.3 else 1,col=col); ring(b,x,y,z+h*.10,r*1.16,.10,CGL[col],n=18,m=4)
# ── the Element Fire entrance: the same 22 lanes as Element Water, under one long wall built like the gate of a paddock
x,y=GX,GY; b=B(x,y); WD=27
for s in (-1,1):
    u=s*(WD+1.6); b.box(5.8,7.0,0,7.4,"cnc","cnc2",cx=u); b.box(6.1,7.3,0,.9,"cnc2","cnc2",cx=u); b.box(3.6,.2,1.6,4.4,"wfire","pdk",cx=u,cy=-3.55); b.box(6.2,.3,5.2,5.7,"orl","orl",cx=u,cy=-3.5); lattice(b,u,0,4.6,7.4,20.5); burner(b,u,0,20.4,1.5,"B" if s<0 else "V"); flood(b,u,-2.0,16.6,1.2)
    m_=s*10.6; b.box(2.2,2.6,0,2.0,"cnc2","cnc",cx=m_,cy=-1.0); lattice(b,m_,-1.0,2.0,2.0,17.6,t=.7); burner(b,m_,-1.0,17.4,1.05,None if s<0 else "G"); flood(b,m_,-2.1,13.4,.9)
nq=9; wq=2*(WD-1.2)/nq
for v in (-2.6,2.6): [b.box(.5,.5,0,6.4,"pdk","pdk",cx=-(WD-1.2)+wq*q,cy=v) for q in range(nq+1)]
for q in range(nq):   # steel and dark glass roofs, tipped up toward the front; the three in the middle stand taller
    cx0=-(WD-1.2)+wq*(q+.5); mid=abs(q-4)<=1; zf,zb=(11.4,8.8) if mid else (8.8,6.4); w_=wq/2-.12
    for k in range(4): v0,v1=-4.8+2.35*k,-4.8+2.35*(k+1); Z=lambda v:zf+(zb-zf)*(v+4.8)/9.4; b.face([(cx0-w_,v0,Z(v0)),(cx0+w_,v0,Z(v0)),(cx0+w_,v1,Z(v1)),(cx0-w_,v1,Z(v1))],("wdk","whglass","wdk","lbd")[k]); b.face([(cx0-w_,v1,Z(v1)-.25),(cx0+w_,v1,Z(v1)-.25),(cx0+w_,v0,Z(v0)-.25),(cx0-w_,v0,Z(v0)-.25)],"pdk"); stick(b,(cx0-w_,v0,Z(v0)+.05),(cx0+w_,v0,Z(v0)+.05),.13,"pdk",4)
    [ibeam(b,(cx0+s*wq/2,-4.8,zf),(cx0+s*wq/2,4.6,zb),.2) for s in (-1,1)]; z1=zf; z0=6.2
    k=q%3; [ibeam(b,(cx0-w_,-5.0,z),(cx0+w_,-5.0,z),.24) for z in (z0,z1)]   # the paddock wall above the lanes: bars, plates and braces
    if not mid:
        if k==0: [stick(b,(cx0-w_+2*w_*j/9,-5.0,z0),(cx0-w_+2*w_*j/9,-5.0,z1),.09,"pdl",4) for j in range(10)]
        elif k==1: b.box(2*w_,.24,z0,z1,"pdl","pdl",cx=cx0,cy=-4.95); [ibeam(b,(cx0-w_*j,-5.2,z0),(cx0+w_*j,-5.2,z1),.14) for j in (-1,1)]
        else: [ring(b,cx0-w_+.6+1.05*j+(.5 if i%2 else 0),-5.0,z0+.55+.9*i,.42,.08,"pdl",axis="y",n=6,m=4) for i in range(3) for j in range(5)]; b.box(2*w_,.2,z0,z1,"hexp","hexp",cx=cx0,cy=-4.8)
    b.box(2*w_,.3,z0-.42,z0-.12,"orl","orl",cx=cx0,cy=-5.0)
b.box(wq*3+.6,.6,6.6,11.2,"pdk","pdk",cy=-5.1); [b.box(wq*3+1.0,.8,z,z+.3,"hzy","hzy",cy=-5.1) for z in (6.4,11.1)]; [scanner(b,u,-.4) for u in np.arange(-24.2,24.3,2.2)]
for s in (-1,1):   # the big doors, rolled open
    b.T=move(s*24.6,-6.4,0,0); [ibeam(b,(q*5.2,0,0),(q*5.2,0,6.6),.3) for q in (-1,0,1)] if False else None; b.T=None
b.names=["pdk" if q=="trim" else q for q in b.names]; b.done("gateFire"); sgn("ELEMENT FIRE",x,y+5.55,7.5,2.7,0,"orl",None,.3); solid.append(sbox(x-WD-5,y-4.6,x+WD+5,y+5.4))
for s in (-1,1):   # ticket booths, off to both sides so the lanes stay clear
    for k in range(3): u=s*(20.4+k*4.4); v=17.6-k*3.0; b=B(x+u,y+v); b.cyl(1.7,0,3.0,"lbg","pdk",n=6); b.cyl(1.8,0,.8,"cnc2","cnc2",n=6); b.box(1.6,.2,1.2,2.4,"wfire","pdk",cy=-1.5); b.cyl(2.4,3.0,3.5,"pdk","pdk",n=6); b.cyl(2.1,3.5,4.5,"lbd","lbd",n=6,r1=.5); ring(b,0,0,3.25,2.42,.09,CGL[COLS[(k+(s>0)*3)%5]],n=6,m=4); b.done("booth"); solid.append(Point(x+u,y+v).buffer(2.2))
def labbox(b,w,d,H,front=True):   # the land's plain little building: poured concrete, a steel frame, a line of light
    b.box(w,d,0,H,"lbg","cnc2",cy=d/2); b.box(w+.4,d+.4,0,.7,"cnc2","cnc2",cy=d/2); b.rim(b.rect(w,d,0,d/2),H,.5,.8,"pdk"); n=max(2,round(w/4)); [ibeam(b,(-w/2+w*i/n,-.25,0),(-w/2+w*i/n,-.25,H+.6),.24) for i in range(n+1)]; b.box(w,.24,H-1.0,H-.7,"orl","orl",cy=-.12)
gx9,gy9=x+44.5,y+4.6; b=B(gx9,gy9); labbox(b,17,8,5.4); [b.box(2.9,.2,1.1,3.6,"wfire","pdk",cx=u,cy=-.1) for u in (-6.2,-2.1,2.1,6.2)]; b.box(17.4,2.2,3.9,4.15,"pdk","lbd",cy=-1.1); b.ac(-4,5,5.5); [ftube(b,u,4,5.5,.7,2.8,c) for u,c in ((3,"G"),(5.4,"B"))]; b.done("guest"); board(gx9,gy9+2.5,15.6,"GUEST SERVICES",4.4,1.25,0,"pdk","lith",None,1.75,"pdl"); solid.append(sbox(gx9-9,gy9-8.4,gx9+9,gy9+2.4))
rx9,ry9=x-43,y+3.4; b=B(rx9,ry9); labbox(b,13,8,5.0); [(b.box(1.5,.2,0,2.7,"pdk","pdk",cx=u,cy=-.1),b.box(1.1,.1,2.75,3.05,"ltcy","ltcy",cx=u,cy=-.16)) for u in (-4.6,-2.4,2.4,4.6)]; b.ac(3,5,5.1); b.done("wc"); board(rx9,ry9+.6,11.4,"RESTROOMS",3.3,1.2,0,"pdk","lith",None,1.75,"pdl"); solid.append(sbox(rx9-7,ry9-8.4,rx9+7,ry9+1))
# ── the middle of the entrance plaza: six glass burners, one for every color of fire they have made, around a caged ball of white heat
gx_,gy_=PLZL.centroid.x,PLZL.centroid.y; b=B(gx_,gy_); b.cyl(6.4,0,.7,"cnc2","soot",n=36); ring(b,0,0,.75,6.4,.2,"pdk",n=36,m=6); b.cyl(1.7,.7,3.2,"pdk","pdk",n=18,r1=1.0); ball(b,0,0,5.6,2.3,2.3,2.3,"flW",20,12); [ring(b,0,0,5.6,2.75,.13,"pdk",axis=ax_,n=28,m=5) for ax_ in ("x","y","z")]; [tube(b,[(2.8*math.cos(t),2.8*math.sin(t)*c_,5.6+2.8*math.sin(t)*s_) for t in np.linspace(0,6.283,29)],.13,"steelg",5,False) for c_,s_ in ((.7,.7),(.7,-.7))]
for i,c in enumerate(("O","P","V","B","G",None)):
    a=math.radians(-(60*i+30)); X_,Y_=4.9*math.cos(a),4.3*math.sin(a); ftube(b,X_,Y_,.6,.95,5.4,None if c=="O" else c)
b.done("colorburner"); solid.append(ell(gx_,gy_,7.2,6.8))
# ── Test Kitchen 7: bigger, right on the entrance plaza. Flasks the size of cars bubble on the roof over open burners
x0,y0,x1,y1=TK7; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; labbox(b,w,d,8.4)
for k in range(5):
    u=-w/2+w*(k+.5)/5
    if k==2: b.box(6.6,.3,0,5.6,"wfire","pdk",cx=u,cy=-.12); [b.box(.2,.34,0,5.6,"pdk","pdk",cx=u+q,cy=-.16) for q in (-3.3,-1.1,1.1,3.3)]
    else: b.box(6.6,.3,1.2,5.6,"wfire","pdk",cx=u,cy=-.12); b.box(7.2,1.6,1.0,1.4,"steelg","steelg",cx=u,cy=-.9); [flame(b,u+q,-.5,1.45,.5,LQ,COLS[(k+j)%5]) for j,q in enumerate((-2.2,0,2.2))]; [b.box(.14,.34,1.2,5.6,"pdk","pdk",cx=u+q,cy=-.16) for q in (-2.2,0,2.2)]
b.box(w+1.6,3.4,6.2,6.6,"pdk","lbd",cy=-1.7); [ibeam(b,(u,-3.2,0),(u,-3.2,6.2),.2) for u in np.linspace(-w/2,w/2,7)]
clear_("gB",(.45,.75,1.0),(.10,.35,.95),.34); clear_("gG",(.5,1.0,.6),(.08,.62,.22),.34); clear_("gV",(.75,.55,1.0),(.42,.14,.85),.34); clear_("gO",(1.0,.75,.45),(.95,.38,.05),.34); clear_("gW",(.92,.96,.98),(.2,.24,.26),.10)
def flask(b,X,Y,r,g,col):   # a round flask on a tripod over a burner
    zc=8.4+1.9+r; [stick(b,(X+r*.95*math.cos(a),Y+r*.95*math.sin(a),8.4),(X+r*.7*math.cos(a),Y+r*.7*math.sin(a),8.4+2.0+r*.3),.14,"pdk",5) for a in (.5,2.6,4.7)]; ring(b,X,Y,8.4+2.0+r*.3,r*.75,.12,"pdk",n=20,m=4); b.cyl(.7,8.4,9.1,"pdk","coal",cx=X,cy=Y,n=10); flame(b,X,Y,8.9,.75,LQ,col); nn=22
    prof=[(r*math.sin(t),zc-r*math.cos(t)) for t in np.linspace(.05,2.62,12)]+[(r*.40,zc+r*1.5),(r*.40,zc+r*2.0),(r*.52,zc+r*2.06)]; lv=zc+r*.15
    for (ra,za),(rb,zb) in zip(prof,prof[1:]):
        for i in range(nn): a0,a1=6.28318*i/nn,6.28318*(i+1)/nn; b.face([(X+ra*math.cos(a0),Y+ra*math.sin(a0),za),(X+ra*math.cos(a1),Y+ra*math.sin(a1),za),(X+rb*math.cos(a1),Y+rb*math.sin(a1),zb),(X+rb*math.cos(a0),Y+rb*math.sin(a0),zb)],"gW",True)
    lq={"gB":"ltcy","gG":"grl","gV":"vil","gO":"orl"}[g]; P2=[(ra*.94,za) for ra,za in prof if za<lv]
    for (ra,za),(rb,zb) in zip(P2,P2[1:]):
        for i in range(nn): a0,a1=6.28318*i/nn,6.28318*(i+1)/nn; b.face([(X+ra*math.cos(a0),Y+ra*math.sin(a0),za),(X+ra*math.cos(a1),Y+ra*math.sin(a1),za),(X+rb*math.cos(a1),Y+rb*math.sin(a1),zb),(X+rb*math.cos(a0),Y+rb*math.sin(a0),zb)],lq,True)
    ra,za=P2[-1]; b.face([(X+ra*math.cos(6.28318*i/nn),Y+ra*math.sin(6.28318*i/nn),za) for i in range(nn)],lq); [ball(b,X+LQ.uniform(-.5,.5)*r,Y+LQ.uniform(-.5,.5)*r,za+.1,.3,.3,.2,"lith",6,4) for _ in range(5)]; [ball(b,X+.3*k,Y+.2*k,zc+r*2.2+.8*k,.45+.2*k,.45+.2*k,.4+.16*k,"puff",7,5) for k in range(4)]
    return zc+r*1.8
tp=[flask(b,X,Y,r,g,c) for X,Y,r,g,c in ((-15,9,2.9,"gG","G"),(-5.4,12.4,2.3,"gB","B"),(4.6,9.4,3.1,"gV","V"),(15,11.4,2.6,"gO",None))]
tube(b,[(-15,9,tp[0]),(-12,10,tp[0]+1.4),(-8,12,tp[1]+1.6),(-5.4,12.4,tp[1])],.2,"steelg",6,False); tube(b,[(4.6,9.4,tp[2]),(8,10,tp[2]+1.2),(12,11,tp[3]+1.6),(15,11.4,tp[3])],.2,"steelg",6,False)
b.box(12,5,8.4,11.4,"lbg","cnc2",cx=-9,cy=20); b.box(11,.2,9.2,10.6,"wfire","pdk",cx=-9,cy=17.45); [b.cyl(.9,8.4,15,"steelg","coal",cx=u,cy=20.4,n=14) for u in (3,6,9)]; [b.ac(u,20,8.5) for u in (14,18)]; b.done("tk7"); board((x0+x1)/2,y1+3.4,19,"TEST KITCHEN 7",6.7,1.55,0,"pdk","lith",None,1.75,"hzy"); solid.append(sbox(x0-1,y0-1,x1+1,y1+3.6))
b=B(); [ctable(b,x_,y_,"tb") for x_,y_ in ((-2,496.6),(4,498),(10,496.6),(32,497),(38,498.4),(44,496.4),(-4,501.6),(1.6,503.4),(37,503),(43.4,502))]; b.done("labtables")
# ── the Spin Test Laboratory: you walk in through a glass front under a machine that spins test riders
x0,y0,x1,y1=SPL; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; labbox(b,w,d,9.4); n=9
for k in range(n):   # a curved glass front
    f=lambda i:(-w*.36+w*.72*i/n,-3.4*math.sin(math.pi*i/n)); (ua,va),(uc,vc)=f(k),f(k+1); b.face([(ua,va,.3),(uc,vc,.3),(uc,vc,7.2),(ua,va,7.2)],"wfire" if k%2 else "whglass"); stick(b,(ua,va,0),(ua,va,7.5),.16,"pdk",4); [stick(b,(ua,va,z),(uc,vc,z),.12,"pdk",4) for z in (.3,3.6,7.2)]; b.face([(ua,va-.5,7.6),(uc,vc-.5,7.6),(uc,0,8.2),(ua,0,8.2)],"lbd")
b.box(4.6,.4,.3,3.8,"glow","pdk",cy=-3.5)
zg=18.6; b.cyl(7.2,9.4,10.2,"pdk","cnc2",cy=d*.52,n=32); ring(b,0,d*.52,10.3,7.2,.2,"hzy",n=36,m=5); [ibeam(b,(s*8.4,d*.52,9.4),(s*7.6,d*.52,zg),.5) for s in (-1,1)]   # the gyroscope: three rings turning inside each other
def tring(b,cx,cy,cz,R_,r_,m,tx,tz,n=36): Mx=Matrix.Rotation(math.radians(tz),4,"Z")@Matrix.Rotation(math.radians(tx),4,"X"); tube(b,[tuple(Vector((cx,cy,cz))+(Mx@Vector((R_*math.cos(t),R_*math.sin(t),0)))) for t in np.linspace(0,6.2832,n+1)],r_,m,8,False)
tring(b,0,d*.52,zg,7.4,.55,"steelg",78,0); tring(b,0,d*.52,zg,5.9,.48,"trkx",52,24); tring(b,0,d*.52,zg,4.5,.42,"hzy",28,-30); b.cyl(1.7,zg-.9,zg+.7,"trkx","pdk",cy=d*.52,n=18,r1=1.9); ring(b,0,d*.52,zg+.75,1.9,.16,"ltcy",n=18,m=5); [ball(b,.9*math.cos(a),d*.52+.9*math.sin(a),zg+1.1,.36,.36,.5,c,7,5) for a,c in ((.8,"red"),(2.4,"blue"),(4,"yellow"),(5.5,"green"))]
[b.ac(s*13,18,9.5) for s in (-1,1)]; b.names=["pdk" if q=="trim" else q for q in b.names]; b.done("spinlab"); board((x0+x1)/2,y1+3.9,17,"SPIN TEST X",7.7,2.0,0,"pdk","orl",None,1.6,"hzy"); solid.append(sbox(x0-1,y0-1,x1+1,y1+3.8))
# ── the bridge: the walkway to Ashfall City crosses the ravine and the coaster comes through underneath
b=B(); block(b,BRI,-1.0,.05,"pdk","cnc")
for s_ in (-1,1):
    l=LNE.parallel_offset(7.2,"left" if s_>0 else "right").intersection(RAV.buffer(3)); l=l if l.geom_type=="LineString" else max(l.geoms,key=lambda z:z.length); n=max(4,round(l.length/3.6)); P_=[l.interpolate(l.length*i/n) for i in range(n+1)]
    for i,(p,q) in enumerate(zip(P_,P_[1:])): a_,c_=(p.x,-p.y),(q.x,-q.y); [ibeam(b,(*a_,z),(*c_,z),r) for z,r in ((-3.6,.26),(-.3,.34),(2.6,.24))]; ibeam(b,(*a_,-3.6),(*a_,2.6),.22); ibeam(b,(*a_,-3.6 if i%2 else -.3),(*c_,-.3 if i%2 else -3.6),.16,"pdl"); [stick(b,(a_[0]+(c_[0]-a_[0])*t,a_[1]+(c_[1]-a_[1])*t,.1),(a_[0]+(c_[0]-a_[0])*t,a_[1]+(c_[1]-a_[1])*t,2.5),.05,"pdl",4) for t in np.linspace(0,1,7)]; stick(b,(*a_,.3),(*c_,.3),.1,"orl",4)
    [b.box(1.9,1.9,-6,-.6,"cnc2","cnc",cx=p.x,cy=-p.y) for p in (P_[0],P_[-1],P_[n//2])]; [(b.box(1.3,1.3,0,3.4,"cnc","cnc2",cx=p.x,cy=-p.y),burner(b,p.x,-p.y,3.4,.62,c)) for p,c in ((P_[0],"B"),(P_[-1],None))]
b.done("bridge")
# ── burners in glass along the walkways, every one a different color; floodlight posts; the land's low fence on every outside edge
b=B(); k=0
for l_,o_ in ((LNE,8.6),(EST,7.3)):
    for s_ in (-1,1):
        q=l_.parallel_offset(o_,"left" if s_>0 else "right"); q=q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length)
        for t in np.arange(16,q.length-8,13.5):
            p=q.interpolate(t)
            if paths.contains(p) or RAV.buffer(2.6).contains(p) or any(z.buffer(1.4).contains(p) for z in solid) or QUE.buffer(1).contains(p): continue
            ftube(b,p.x,-p.y,0,.85,4.2,COLS[k%5]); k+=1; solid.append(p.buffer(1.4))
for x_,y_ in ((-8,520),(31,522),(-6,506),(28,506),(0,527),(24,527),(-20,548),(44,548),(2,566),(22,566),(2.6,590),(20,590),(44,517),(62,520),(76,521.4),(108,526.6),(50,489),(66,478),(124,538),(140,551)):
    p=Point(x_,y_)
    if any(q.contains(p) for q in solid): continue
    b.cyl(.14,0,6.2,"pdk",cx=x_,cy=-y_,n=6); b.box(1.9,.5,6.0,6.4,"pdk","pdk",cx=x_,cy=-y_); b.box(1.7,.2,6.0,6.42,"ltcy","ltcy",cx=x_,cy=-y_-.3)
for x_,y_,n_ in ((-10,508,2),(56,516.6,3),(33,512,2),(112,532,2),(146,556,2)): [b.box(1.5,1.2,z,z+1.1,LQ.choice(("steelg","trkx","pdl","hzy")),"pdk",cx=x_+q*1.7,cy=-y_) for q in range(n_) for z in ((0,1.1) if q==0 else (0,))]
b.done("labbits")
S_=U([q.buffer(1.4) for q in solid]+[approach.buffer(2),city.buffer(3),RAV.buffer(5),QUE.buffer(2),STNP.buffer(1) if "STNP" in globals() else Point(-999,0).buffer(1),Point(EXPG).buffer(8)])
for q_ in polys(labs.buffer(1.3)):
    l=q_.exterior.difference(S_)
    for z in getattr(l,"geoms",[l]):
        if z.geom_type=="LineString" and z.length>7: sfence(z)
# the way to the land they'll build on next: a gate that stays shut for now
b=B(EXPG[0],EXPG[1],62); [(b.box(1.5,1.5,0,6.2,"cnc","cnc2",cx=s*6.4),burner(b,s*6.4,0,6.2,.7,None)) for s in (-1,1)]
for s in (-1,1): [ibeam(b,(s*.2,0,z),(s*5.6,0,z),.2) for z in (.5,2.4,4.6)]; [stick(b,(s*(.2+5.4*j/9),0,.5),(s*(.2+5.4*j/9),0,4.6),.07,"pdl",4) for j in range(10)]; ibeam(b,(s*.2,-.1,.5),(s*5.6,-.1,4.6),.12,"pdl"); stick(b,(s*.2,-.1,.3),(s*5.6,-.1,.3),.1,"orl",4)
b.done("nextgate"); solid.append(Point(EXPG).buffer(3))
# the steel arch over the walkway up from Element Earth
X,Y,A=across(NECK,6.8,611); b=B(X,Y,A); hw=10.4
for s in (-1,1): b.box(2.4,2.4,0,2.0,"cnc","cnc2",cx=s*hw); lattice(b,s*hw,0,1.8,2.0,8.4,t=.8); burner(b,s*hw,0,8.4,.75,"B" if s<0 else "V")
b.box(2*hw-1,.8,6.0,8.6,"pdk","pdk"); [b.box(2*hw-.8,1.0,z,z+.22,"hzy","hzy") for z in (5.9,8.5)]; b.done("arch"); a_=math.radians(A); sgn("ELEMENT FIRE",X+.62*math.sin(a_),Y+.62*math.cos(a_),6.65,1.45,A,"orl",None,.14); [solid.append(Point(X+s*hw*math.cos(a_),Y-s*hw*math.sin(a_)).buffer(1.6)) for s in (-1,1)]
for q_ in ((12,514,16,10,70,labs),(12,552,18,8,50,labs),(12,575,10,8,36,U([labs,approach])),(8,620,6,30,40,approach),(60,490,24,16,40,labs),(95,528,28,5,46,labs),(20,498,20,4,24,labs),(98,450,6,8,14,labs)): people(*q_)
