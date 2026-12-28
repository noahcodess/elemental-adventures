# ═════════ Copper Harbor: brick factories in steel frames, brass pipes, Copper Climb and its black lift tower, Age of Industry, the Steam Shack and the round plaza
CQ=random.Random(22); c_=open("coaster.py").read(); exec(c_[:c_.index("NOSUP=")]+"\nNOSUP=prep(U([copper.buffer(-.5),PRM,fire,Point(-999,0).buffer(1)]))\n"+c_[c_.index("def cat_"):])
M("crd","#8f1f2c",.45,.1,.4,.05,spec=.55); M("crs","#6d1722",.5,.1,.4,.05,spec=.5); M("ltc","#23292e",.6,.12,.5,.2,spec=.4); M("ltl","#39434a",.6,.12,.5,.2,spec=.4); M("bkA","#94543f",.93,.18,.8,.35,"course",1.3); M("bkB","#7f4433",.93,.18,.8,.35,"course",1.3); M("bkC","#a7654b",.93,.18,.8,.35,"course",1.3); M("frm","#6d6a66",.7,.12,.5,.2); M("saw","#5e5f61",.8,.14,.5,.4,"seam",.7); M("brnz","#7a5236",.55,.2,.5,.4,"seam",1.4,spec=.5); M("dtile","#3c4046",.85,.12,.6,.4,"course",1.2); M("panew","#c9d6d6",.2,.2,.4,0,spec=.9); M("ltw","#ffd27a",.3,.08,.8,0,emit=.8); M("sign","#2b2522",.7,.1)
BKS=("bkA","bkB","bkC","bk0","bk2","bk4")
def xframe(b,w,z0,z1,y=0,n=None,m="frm"):   # steel frame on a brick wall: posts, beams and crosses
    n=n or max(1,round(w/5)); [b.box(.34,.26,z0,z1,m,m,cx=-w/2+w*k/n,cy=y-.12) for k in range(n+1)]; [b.box(w+.3,.28,z-.17,z+.17,m,m,cy=y-.13) for z in (z0+.2,z1-.2)]
    return [(-w/2+w*k/n,-w/2+w*(k+1)/n) for k in range(n)]
def crossb(b,u0,u1,z0,z1,y,m="frm"): stick(b,(u0,y-.12,z0),(u1,y-.12,z1),.13,m,4); stick(b,(u1,y-.12,z0),(u0,y-.12,z1),.13,m,4)
def bigwin(b,cx,z0,w,h,y,lit=.35,cols=3,rows=4):   # a big factory window with many small panes
    b.box(w+.4,.16,z0-.2,z0+h+.2,"iron","iron",cx=cx,cy=y-.08); m=CQ.random()<lit
    for i in range(cols):
        for j in range(rows): u=cx-w/2+w*(i+.5)/cols; z=z0+h*(j+.5)/rows; a,c=w/cols*.43,h/rows*.41; b.face([(u-a,y-.2,z-c),(u+a,y-.2,z-c),(u+a,y-.2,z+c),(u-a,y-.2,z+c)],("ltw" if CQ.random()<.8 else "winlit") if m else ("whglass" if CQ.random()<.8 else "panew"))
def works(b,w,d,H,cx=0,cy=0,wall="bkA",roof="flat",frame=True,wz=None,lit=.35,teeth=4,back=True,win_=True):   # one factory building. cy is the middle, front faces -y
    T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move(cx,cy); b.box(w,d,0,H,wall,"roof2"); b.box(w+.4,d+.4,0,.8,"bk3","bk3"); yf=-d/2; fl=max(1,round(H/6.4)); hh=H/fl
    for f in range(fl):
        z0,z1=f*hh+(.8 if f==0 else 0),(f+1)*hh; bays=xframe(b,w,z0,z1,yf)
        for k,(u0,u1) in enumerate(bays):
            if win_ and (k+f)%3!=1: bigwin(b,(u0+u1)/2,z0+hh*.2,(u1-u0)*.62,hh*.52,yf,lit)
            elif frame: crossb(b,u0+.2,u1-.2,z0+.4,z1-.4,yf)
    for s in (-1,1):   # sides, so it holds up from the corner too
        T1=b.T; b.T=T1@move(s*w/2,0,0,90*s); bays=xframe(b,d,.8,H,0); [crossb(b,u0+.2,u1-.2,1.2,H-.4,0) for u0,u1 in bays[::2]]; b.T=T1
    b.box(w+.9,d+.9,H-.1,H+.5,"iron","roof2"); b.box(w+1.1,.4,H+.1,H+.36,"brass","brass",cy=yf-.35)
    if roof=="saw":   # rows of slanted roofs with glass on the side that faces you
        td=d/teeth
        for k in range(teeth): y0=-d/2+td*k+.3; y1=y0+td-.3; h=min(4.2,td*.62); b.face([(-w/2+.3,y0+.6,H+.5),(w/2-.3,y0+.6,H+.5),(w/2-.3,y0,H+.5+h),(-w/2+.3,y0,H+.5+h)],"glassv2" if CQ.random()<.75 else "ltw"); b.face([(-w/2+.3,y0,H+.5+h),(w/2-.3,y0,H+.5+h),(w/2-.3,y1,H+.5),(-w/2+.3,y1,H+.5)],"saw"); [b.face([(s*(w/2-.3),y0+.6,H+.5),(s*(w/2-.3),y1,H+.5),(s*(w/2-.3),y0,H+.5+h)][::s],wall) for s in (-1,1)]; [stick(b,(u,y0+.5,H+.6),(u,y0-.05,H+.5+h),.1,"iron",4) for u in np.linspace(-w/2+.4,w/2-.4,max(3,int(w/2.6)))]; tube(b,[(-w/2,y0-.05,H+.55+h),(w/2,y0-.05,H+.55+h)],.17,"iron",5)
    elif roof=="barrel": vault(b,w,d,H+.4,d*.30,"brnz",wall,axis="x",n=14,over=.4,ribs="iron" if False else None); [tube(b,[(u,-(d/2+.45)*math.cos(t),H+.5+d*.305*math.sin(t)) for t in np.linspace(0,math.pi,15)],.17,"iron",5,False) for u in np.arange(-w/2,w/2+.1,2.6)]
    elif roof=="gable": b.gable(w,d,H+.4,d*.30,"slateb",wall,axis="x",o=.8,th=.3)
    else: b.rim(b.rect(w,d),H+.4,.7,1.0,wall); [b.ac(CQ.uniform(-w*.3,w*.3),CQ.uniform(-d*.25,d*.3),H+.5) for _ in range(2)]; tube(b,[(-w*.4,d*.1,H+1.1),(w*.1,d*.1,H+1.1),(w*.1,-d*.3,H+1.1)],.32,"cop",7)
    b.T=T0
def smoker(b,x,y,z,h,r=1.7,m="bkB",sm=1.0): stack(b,x,y,z,h,r,mat=m); puff(b,x,y,z+h+1,.62*sm)
def cog(b,x,y,z,R,n=16,m="brass",turn=0): gear(b,x,y,z,R,m,n,.7,turn=turn)
def duct(b,pts,r=1.0,m="brass"):   # the fat yellow pipe
    P=[Vector(p) for p in pts]; [tube(b,[tuple(a),tuple(c)],r,m,14) for a,c in zip(P,P[1:])]; [ball(b,*p,r*1.06,r*1.06,r*1.06,m,12,8) for p in P[1:-1]]
    for a,c in zip(P,P[1:]):
        L=(c-a).length; d=(c-a)/L
        for t in np.arange(.8,L-.4,2.4): q=a+d*t; tube(b,[tuple(q-d*.16),tuple(q+d*.16)],r*1.2,"cop2",14)
def tank2(b,x,y,z,r,h,m="cop"): b.cyl(r,z,z+h,m,"iron",cx=x,cy=y,n=20); [b.cyl(r+.08,z+q*h,z+q*h+.22,"brass","brass",cx=x,cy=y,n=20) for q in (.12,.5,.86)]; b.dome(r,z+h,r*.4,m,cx=x,cy=y,n=20,k=4); b.cyl(.25,z+h+r*.35,z+h+r*.35+.9,"brass",cx=x,cy=y,n=8)
def names_(b,m="iron"): b.names=[m if q=="trim" else q for q in b.names]
# ── Copper Climb: the tall engine house with two chimneys, the tunnel under the sign, the boiler hall, and the power house with the brass duct
cx,cy,cs=CLIMB; f_=lambda a,b_:(cx+a*cs,cy+b_*cs)
b=B(cx,cy); b.T=move(0,0,0,0,0,0,cs); works(b,30,30,15,-26,3,"bkA","saw",teeth=4); works(b,15,22,26,-50,-1,"bkB","flat"); works(b,27,22,11.5,14,6,"bkC","barrel"); works(b,17,20,14.5,37,-1,"bkA","flat",lit=.7)
b.box(12,5,0,9.6,"bk4","roof2",cx=-5,cy=-7); b.rim(b.rect(12,5,-5,-7),9.6,.5,.7,"bk4"); yf=-9.6   # the tunnel house
arch=[(-5+3.6*math.cos(t),3.0+3.4*math.sin(t)) for t in np.linspace(0,math.pi,15)]; b.face([(-1.4,yf,0)]+[(u,yf,z) for u,z in arch]+[(-8.6,yf,0)],"cavd"); [b.box(.9,.5,-.42,.42,"stonew","stonew") for _ in ()]
for k in range(12): t=math.pi*(k+.5)/12; T0=b.T; b.T=T0@move(-5+4.0*math.cos(t),yf-.1,3.0+3.8*math.sin(t),0,math.degrees(-t)+90); b.box(1.0,.6,-.45,.45,"stonew","stonew"); b.T=T0
[b.box(.9,.6,z,z+.9,"stonew","stonew",cx=-5+s*4.0,cy=yf-.1) for s in (-1,1) for z in (0,1.0,2.0)]; b.box(11.4,.5,7.0,9.2,"sign","sign",cx=-5,cy=yf-.2); [b.box(.3,.7,6.9,9.3,"brass","brass",cx=-5+s*5.7,cy=yf-.2) for s in (-1,1)]
cog(b,-50,-12.6,20.4,4.6,18); cog(b,-45.8,-12.8,15.4,2.4,11,"cop2",.2); cog(b,-54.4,-12.8,15.0,1.8,9,"gears"); smoker(b,-53.4,4,26,15,2.0); smoker(b,-46.6,4,26,13,1.9); smoker(b,30,8,11,14,1.3,"brass",.6)
duct(b,[(26.4,-6,3),(26.4,-6,13.6),(26.4,2,17.4),(36,2,17.4),(36,2,14.6)],1.35); duct(b,[(-12,-14.0,2.4),(4,-14.0,2.4)] if False else [(4,-5.6,4.0),(24,-5.6,4.0)],.6,"cop"); duct(b,[(-41,-13.4,8),(-13.4,-13.4,8)],.42,"cop")
b.box(20,3.0,6.6,6.9,"iron","iron",cx=37,cy=-12.4); [b.box(.1,.1,6.9,8.1,"iron","iron",cx=37+u,cy=-13.8) for u in np.arange(-9.8,10,1.0)]; b.box(20,.14,8.0,8.16,"brass","brass",cx=37,cy=-13.8); [stick(b,(37+u,-11.2,4.6),(37+u,-13.6,6.6),.14,"iron",5) for u in (-9,-3,3,9)]
b.box(7,6,15.4,21,"brnz","iron",cx=4,cy=10); vault(b,7,6,21,2.6,"brnz","brnz",cx=4,cy=10,axis="x",n=10,over=.7); [b.box(7.2,6.2,z,z+.2,"iron","iron",cx=4,cy=10) for z in (17,19)]; b.cyl(.5,22,27,"brass",cx=4,cy=10,n=8)   # the slatted vent tower
b.T=None; names_(b); b.done("climb"); letter("COPPER CLIMB",cx-5*cs,-cy-10.2*cs,7.35*cs,1.25*cs,0,"bulbg",d=.14,font="rye"); solid.append(sbox(cx-58*cs,cy-20*cs,cx+47*cs,cy+16*cs))
def lattice3(x,y,h,w,d,m="ltc",arms=True,m2="ltl"):   # the black steel tower, with arches at every level
    b=B(x,y); b.fine=False; n=max(2,round(h/7.5)); L_=[(sx*w/2,sy*d/2) for sx in (-1,1) for sy in (-1,1)]; [b.box(1.3,1.3,0,h,m,m,cx=u,cy=v) for u,v in L_]; [b.box(2.4,2.4,0,1.6,"concrete","concrete",cx=u,cy=v) for u,v in L_]
    for k in range(n):
        z0,z1=h*k/n,h*(k+1)/n; [b.box(w,.8,z1-1.2,z1-.2,m,m2,cy=s*d/2) for s in (-1,1)]; [b.box(.8,d,z1-1.2,z1-.2,m,m2,cx=s*w/2) for s in (-1,1)]
        for s in (-1,1):
            [stick(b,(-w/2,s*d/2,z0),(w/2,s*d/2,z1-1),.26,m2,5),stick(b,(w/2,s*d/2,z0),(-w/2,s*d/2,z1-1),.26,m2,5),stick(b,(s*w/2,-d/2,z0),(s*w/2,d/2,z1-1),.26,m2,5),stick(b,(s*w/2,d/2,z0),(s*w/2,-d/2,z1-1),.26,m2,5)]
            tube(b,[(-w/2*math.cos(t),s*(d/2+.1),z1-1.2-3.0+3.0*math.sin(t)) for t in np.linspace(0,math.pi,9)],.24,m,5,False)
    b.box(w+2.4,d+2.4,h-.3,h+.3,m,"timb2"); [b.box(.12,.12,h+.3,h+1.5,"brass","brass",cx=u,cy=s*(d/2+1.1)) for s in (-1,1) for u in np.arange(-w/2-1.1,w/2+1.2,1.1)]; [b.box(w+2.4,.14,h+1.4,h+1.55,"brass","brass",cy=s*(d/2+1.1)) for s in (-1,1)]
    if arms: ring(b,-w*.22,0,h+3.0,2.6,.4,"brass",axis="y",n=24,m=6); ring(b,w*.22,0,h+3.0,2.6,.4,"brass",axis="y",n=24,m=6); [stick(b,(s*w*.22,0,h),(s*w*.22,0,h+3),.4,m,6) for s in (-1,1)]; b.box(w*.7,4.4,h+5.8,h+6.4,m,"cop"); [b.cyl(.2,h,h+5.9,m,cx=u,cy=v,n=6) for u in (-w*.32,w*.32) for v in (-2,2)]
    b.done("lattice"); solid.append(sbox(x-w/2-1.4,y-d/2-1.4,x+w/2+1.4,y+d/2+1.4))
tx_,ty_=f_(62,-12); lattice3(tx_,ty_,52,15,11); lattice3(*f_(80,16),19,8,7,arms=False)
TRP=[(-2,-23,5),(16,-27,5),(36,-26,6),(50,-20,12),(57,-13,30),(59,-12,47),(58,-20,55.4),(50,-34,50),(34,-45,28),(14,-50,8),(-8,-50,9),(-28,-46,24),(-46,-46,32),(-66,-42,26),(-82,-28,12),(-87,-6,7),(-84,18,15),(-72,33,27),(-52,38,24),(-34,37,10),(-20,36,5)]+[(x,y,z) for x,y,z in loop_(0,34,4.6,8.4,1,4.0)]+[(22,38,5),(42,36,9),(64,35,19),(84,26,27),(93,6,24),(89,-16,13),(75,-32,8),(58,-42,12),(40,-38,16),(22,-36,13),(4,-37,12),(-12,-35,14),(-26,-30,11),(-32,-25,7),(-18,-22.6,5)]
Pcc=cat_([(cx+a*cs,cy+b_*cs,z) for a,b_,z in TRP]); inC=lambda x,y,z:(cx-41*cs<x<cx+46*cs and cy-17*cs<y<cy+15*cs) or (z<8 and cx-60*cs<x<cx+30*cs and cy-24*cs<y<cy-10*cs and False)
Wc,Tc,Uc,Sc=track(Pcc,True,"crd","crs","bm","ltc",v0=17,every=9.0,hide=inC,skip=[(*f_(-26,-3),24),(*f_(16,-6),24),(tx_,ty_,11)],gauge=.78,scale=1.1); TRACKW.append(LineString([(p[0],p[1]) for p in Pcc]))
def ccar(b,k):
    b.box(2.4,2.0,.25,1.0,"iron","blk"); b.box(2.5,2.1,.5,.8,"brass","brass"); [(b.box(.5,.5,.9,1.95,"blk","blk",cx=-.35,cy=u),b.cyl(.2,.9,1.6,CQ.choice(("blue","white","yellow","green","orange")),cx=.05,cy=u,n=6),ball(b,.05,u,1.8,.19,.19,.22,CQ.choice(("peach","woodd","sandy")),6,4)) for u in (-.75,-.25,.25,.75)]
    if k==0: tube(b,[(1.0,0,.9),(2.4,0,.7)],[.9,.45],"cop",12); ring(b,1.3,0,.85,.92,.12,"brass",axis="x",n=14,m=5)
nc=lambda x,y,z:int(np.argmin(np.hypot(Pcc[:,0]-x,Pcc[:,1]-y)+abs(Pcc[:,2]-z)*.6)); cars_(Wc,Tc,Uc,Sc,nc(*f_(-66,-42),26),7,2.7,ccar); cars_(Wc,Tc,Uc,Sc,nc(*f_(50,36),13),7,2.7,ccar)
# ── Age of Industry: the great show hall, with a clock and a big gear over the doors
ax,ay=AGE; b=B(ax,ay); works(b,78,40,13.5,0,0,"bkC","saw",teeth=5,lit=.75); works(b,15,13,23,-32,-17,"bkB","flat"); works(b,22,8,8.6,8,-23,"bk4","barrel",win_=False); [bigwin(b,8+u,1.0,3.6,4.6,-27.1,1.0,3,4) for u in (-7.4,7.4)]; b.box(6.4,.3,.2,5.4,"woodd","woodd",cx=8,cy=-27.2); b.box(5.4,.34,.4,5.0,"ltw","ltw",cx=8,cy=-27.24); cog(b,-32,-24.0,18.0,4.4,17); cog(b,-28,-24.2,12.8,2.0,10,"cop2",.2); smoker(b,26,10,13.5,17,2.0); smoker(b,32,10,13.5,14,1.8); [tank2(b,44+q*5.6,6-q*2,0,2.4,8+q*2) for q in (0,)]; duct(b,[(44,6,9.6),(44,6,12.4),(38,6,14.6)],.5,"cop"); b.box(24,.5,8.0,10.4,"sign","sign",cx=8,cy=-27.0); names_(b); b.done("age"); letter("AGE OF INDUSTRY",ax+8,-ay-27.4,8.5,1.35,0,"bulbg",d=.14,font="rye"); solid+=[sbox(ax-41,ay-21,ax+48,ay+28)]
# ── the Steam Shack: boiler hall, tanks on the roof, tables on the brick terrace, and Copper Chippy's window on the side
sx_,sy_=STM; b=B(sx_,sy_); works(b,46,28,12.4,1,1,"bkA","barrel",lit=.95); works(b,13,23,9.6,-28,-1.5,"bkB","flat",lit=.9); [tank2(b,-28,u,10,2.6,4.6-abs(u)*.1) for u in (-6,1.4)]; tank2(b,-28,7.6,10,1.9,3.4); works(b,11,10,6.6,29,-9,"bkC","flat",win_=False); b.box(6.6,.3,1.3,4.6,"ltw","ltw",cx=29,cy=-14.1); b.box(8.4,1.4,1.0,1.3,"brass","brass",cx=29,cy=-14.7); b.awning((24.4,-14.0),(33.6,-14.0),5.4,2.0,.8,"teal","bone" if "bone" in MATS else "white"); cog(b,17.4,-13.6,7.6,3.4,14); cog(b,12.6,-13.8,4.4,1.7,9,"cop2",.3); smoker(b,18,6,14,12,1.5); duct(b,[(-21.4,-13.6,3.4),(-9,-13.6,3.4),(-9,-13.6,10.4)],.55,"cop"); b.box(5.4,.3,.2,4.2,"woodd","woodd",cx=1,cy=-13.2); b.box(4.4,.34,.4,3.9,"ltw","ltw",cx=1,cy=-13.24); b.box(17,.5,8.2,10.6,"sign","sign",cx=1,cy=-13.2); names_(b); b.done("steam"); letter("THE STEAM SHACK",sx_+1,-sy_-13.6,8.75,1.2,0,"bulbg",d=.14,font="rye"); letter("COPPER CHIPPY",sx_+29,-sy_-14.4,5.65,.78,0,"bulbg",d=.1,font="rye"); solid+=[sbox(sx_-36,sy_-15,sx_+36,sy_+15.4)]
TBL=B(); 
def table(b,x,y,z=0,m="woodd"): b.cyl(.72,z+.78,z+.88,m,"bone",cx=x,cy=-y,n=12); b.cyl(.1,z,z+.8,"iron",cx=x,cy=-y,n=5); [b.box(.42,.42,z,z+.5,"wood","wood",cx=x+1.12*math.cos(a),cy=-y+1.12*math.sin(a)) for a in (0,1.57,3.14,4.71)]
[table(TBL,x,y) for x,y in [(x,y) for x in range(293,360,7) for y in (360.2,366.8)] if not (318<x<332 and y<362) and Point(x,y).distance(Point(*TT))>28]; TBL.done("tables")
# ── Copper Harbor Supply Co., right where you come off the ride
b=B(SUPPLY[0],SUPPLY[1]); works(b,24,11.4,8,0,0,"bk2","barrel",win_=False,frame=False); [bigwin(b,u,.9,3.5,4.2,-5.7,1.0,3,3) for u in (-9.4,-5,5,9.4)]; b.box(3.2,.2,.2,4.0,"woodd","woodd",cy=-5.8); b.awning((-11.6,-5.7),(11.6,-5.7),6.0,2.2,.8,"aw4","bone" if "bone" in MATS else "white"); b.box(15,.4,6.6,8.4,"sign","sign",cy=-5.8); names_(b); b.done("supply"); letter("COPPER HARBOR SUPPLY CO.",SUPPLY[0],-SUPPLY[1]-6.1,7.0,.78,0,"bulbg",d=.1,font="rye"); solid.append(sbox(SUPPLY[0]-13,SUPPLY[1]-6.6,SUPPLY[0]+13,SUPPLY[1]+8.4))
# ── the round plaza from the picture: brick rings, copper rails, dark tile in the middle
b=B(*TT)
for r_,z,mt in ((23.2,.5,"bkC"),(19.4,.36,"bkB")):
    for a0,a1 in ((1.9,4.4),(4.9,7.4)):
        P_=[(r_*math.cos(t),-r_*.86*math.sin(t)) for t in np.linspace(a0,a1,30)]; [tube(b,[(u,v,z+h) for u,v in P_],.1,"cop",5) for h in (.6,1.15)]; [b.cyl(.09,0,z+1.2,"cop",cx=u,cy=v,n=5) for u,v in P_[::2]]
b.cyl(13.2,.02,.14,"dtile","dtile",n=44); b.v=[(x,y*.86,z) for x,y,z in b.v[:0]]+b.v; ring(b,0,0,.16,12.6,.0001,"iron") if False else None
b.done("round") if False else None
b=B(*TT); k0=0; b.cyl(1.7,.0,2.6,"bk3","stonew",n=14); b.cyl(1.2,2.6,4.6,"brass","brass",n=14,r1=.9); cog(b,0,.35,7.4,3.0,15); b.done("roundstatue"); solid.append(Point(*TT).buffer(2.6))
b=B()
for r_ in (23.2,19.4):
    for a0,a1 in ((-.95,.75),(2.2,4.0)):
        P_=[(TT[0]+r_*math.cos(t),-(TT[1]+r_*.86*math.sin(t))) for t in np.linspace(a0,a1,22)]; [tube(b,[(u,v,h) for u,v in P_],.1,"cop",5) for h in (.65,1.2)]; [b.cyl(.1,0,1.3,"cop",cx=u,cy=v,n=5) for u,v in P_[::2]]
b.done("roundrails")
# ── a harbor crane on the lagoon, brick row houses, tanks, freight and cargo
def bigcrane(x,y,yaw,s=1.0):
    b=B(x,y,yaw); b.T=move(0,0,0,0,0,0,s); b.cyl(3.0,0,1.6,"concrete","iron",n=20); b.cyl(2.2,1.6,7.4,"cop2","iron",n=18); [b.cyl(2.35,z,z+.3,"iron","iron",n=18) for z in (2.4,4.4,6.4)]; b.box(5.4,4.4,7.4,11.4,"bkB","iron",cx=-1.4); b.box(3,.2,8.2,10.4,"glassw","glassw",cx=0,cy=-2.25); [stick(b,(1.2,v,9.4),(19,v*.3,20),.34,"iron",6) for v in (-1.3,1.3)]; [stick(b,(1.2+17.8*k/8,-1.3+(.9*k/8),9.4+10.6*k/8),(1.2+17.8*(k+1)/8,1.3-(.9*(k+1)/8),9.4+10.6*(k+1)/8),.13,"brass",4) for k in range(8)]; stick(b,(-3,0,11.4),(-2,0,18),.3,"iron",6); stick(b,(-2,0,18),(19,0,20),.09,"iron2",4); stick(b,(19,0,20),(19,0,8),.08,"iron2",4); b.box(3,3,5,8,"plk" if "plk" in MATS else "wood","woodd",cx=19); b.T=None; b.done("bigcrane"); solid.append(Point(x,y).buffer(3.4*s))
bigcrane(262,364,140,.95)
def brow(x,y,yaw,w,d,H,wall,roof,name=None,k=0):   # a brick shop house, every one a bit different
    b=B(x,y,yaw); T0=move(0,0); b.T=T0; b.box(w,d,0,H,wall,"roof2",cy=d/2); fl=2 if H<9.6 else 3; [win(b,-w/2+w/3*(j+.5),0,4.4+f*(H-4.2)/(fl-1),1.2,1.9,"winlit" if CQ.random()<.5 else "whglass","stonew",1 if (j+k)%2 else 0,True,None,True) for f in range(fl-1) for j in range(3)]
    b.box(w-.5,.4,.2,3.6,"sign" if k%2 else "iron","iron",cy=-.15); [b.box(w*.34,.1,.7,3.0,"ltw","ltw",cx=s*w*.26,cy=-.4) for s in (-1,1)]; b.box(1.1,.12,.2,2.8,"woodd","woodd",cy=-.4)
    if k%3!=2: b.awning((-w/2+.3,-.3),(w/2-.3,-.3),3.9,1.6,.7,("aw4","aw2","aw0")[k%3],"bone" if "bone" in MATS else "white")
    if roof=="flat": b.rim(b.rect(w,d,0,d/2),H,.6,1.0,wall); b.box(w+.5,.5,H+.7,H+1.2,"stonew","stonew",cy=0); tank2(b,w*.2,d*.6,H,1.5,2.6)
    elif roof=="step": b.box(w,d,H,H+.3,"roof2","roof2",cy=d/2); [b.box(w*(1-.24*q),.6,H+.9*q,H+.9*(q+1),wall,"stonew",cy=.2) for q in range(4)]; b.gable(w-.4,d-1,H,2.6,"slateb",wall,0,d/2+.4,axis="y",o=.1,th=.2)
    else: b.gable(w,d,H,w*.34,"slateb" if k%2 else "brnz",wall,0,d/2,axis="y",o=.5,th=.25)
    b.box(1.3,1.1,H,H+4.4,"bk3","stonew",cx=-w*.3,cy=d*.7); [b.cyl(.2,H+4.4,H+5.0,"pots",cx=-w*.3+q,cy=d*.7,n=6) for q in (-.3,.3)]
    if k%2: tube(b,[(w*.42,-.25,.5),(w*.42,-.25,H-.6),(w*.42,.6,H+.6)],.16,"cop",6)
    b.T=None; names_(b,"stonew"); b.done("brow"); solid.append(aff.rotate(sbox(x-w/2-.4,y-d-.4,x+w/2+.4,y+2.0),-yaw,origin=(x,y)))
def workshop(x,y,yaw,w,d,H,wall,k):   # a small works with slanted glass roofs
    b=B(x,y,yaw); b.T=move(0,0); works(b,w,d,H,0,d/2,wall,"saw",teeth=2,lit=.8); b.box(3.4,.2,.2,4.2,"cop2","cop2",cx=w*.2,cy=-.3); smoker(b,-w*.32,d*.7,H,8,1.0,"bk3",.5); b.T=None; names_(b); b.done("brow")
def garage_(x,y,yaw,w,d,H,wall,k):   # a round-roofed engine shed with its big doors open
    b=B(x,y,yaw); b.T=move(0,0); works(b,w,d,H,0,d/2,wall,"barrel",win_=False,frame=True); b.box(w*.5,.3,.2,H*.78,"cavd","cavd",cy=-.3); b.box(w*.44,.34,.3,H*.5,"ltw","ltw",cy=-.3); [b.box(w*.24,.16,.2,H*.78,"tealw","tealw",cx=s*w*.38,cy=-.5) for s in (-1,1)]; cog(b,0,-.9,H*.98,1.7,11); b.T=None; names_(b); b.done("brow")
def domed(x,y,yaw,w,d,H,wall,k):   # a round corner tower with a green copper dome
    b=B(x,y,yaw); r=min(w,d)*.46; b.cyl(r+.3,0,1,"bk3","bk3",cy=d/2,n=24); b.cyl(r,1,H+3,wall,"roof2",cy=d/2,n=24); [b.box(1.2,.2,z,z+2.2,"winlit" if (i+j)%2 else "whglass","iron",cx=(r+.02)*math.sin(a),cy=d/2-(r+.02)*math.cos(a)) for j,z in enumerate((2,5.8,9.4)) if z<H+1 for i,a in enumerate((0,))]; [b.cyl(r+.22,z,z+.4,"stonew","stonew",cy=d/2,n=24) for z in (4.9,H+2.7)]; b.dome(r+.2,H+3.2,r*.95,"copg2",cy=d/2,n=24,k=7); b.cyl(.7,H+3.2+r*.9,H+5+r*.9,"brass","brass",cy=d/2,n=10); b.cyl(.12,H+5+r*.9,H+8+r*.9,"brass",cy=d/2,n=5); b.box(1.8,.4,.2,3.2,"woodd","woodd",cy=d/2-r-.05); b.done("brow")
def gasyard(x,y,yaw,w,d,H,wall,k):   # a copper gas holder in its iron frame
    b=B(x,y,yaw); r=min(w,d)*.44; b.cyl(r,0,H*.8,"cop","cop2",cy=d/2,n=26); b.dome(r,H*.8,1.6,"cop2",cy=d/2,n=26,k=3); [(b.box(.4,.4,0,H+1.6,"iron","iron",cx=(r+.7)*math.cos(a),cy=d/2+(r+.7)*math.sin(a))) for a in np.arange(0,6.2,.785)]; [ring(b,0,d/2,z,r+.7,.16,"iron",n=24,m=5) for z in (H*.45,H+1.5)]; tube(b,[(r*.9,d/2-r*.6,1),(r*.9,-.4,1),(r*.9,-.4,3.4),(r*1.2,-.4,3.4)],.3,"brass",7); b.done("brow")
def pipeyard(x,y,yaw,w,d,H,wall,k):   # boilers and pipes behind a low brick wall
    b=B(x,y,yaw); b.rim(b.rect(w,d,0,d/2),0,.5,1.4,wall); [tank2(b,-w*.28+q*w*.28,d*.62,0,1.5,(5,7.4,4.2)[q]) for q in range(3)]; duct(b,[(-w*.4,d*.3,1.4),(w*.36,d*.3,1.4),(w*.36,d*.3,5.4),(w*.36,d*.8,5.4)],.5,"cop"); duct(b,[(-w*.28,d*.62,6.4),(-w*.28,d*.3,6.4),(-w*.28,d*.3,1.4)],.34,"brass"); b.done("brow")
BP=[]; bbad=U([copper.difference(U([CS2,CST]).buffer(5.7)),PRM,fire,abyss,sbox(cx-62,cy-54,cx+92,cy+20)]+[q for q in solid if q.area<9000]); TRC=TRACKW[-1].buffer(3.6); kk=0; KINDS="hdhgwhphtnhghdwnhptghhwd"
def row_(l,off_,t0,t1,gap=.2):
    global kk
    t=t0
    while t<t1:
        kd=KINDS[kk%len(KINDS)]; w=dict(h=(9.4,8.2,10.6,8.8)[kk%4],d=9.6,g=13,w=14.5,p=12,t=10.4,n=6.8)[kd]; d_=dict(h=(11,10.4,12)[kk%3],d=10,g=12,w=12.6,p=9.6,t=10.4,n=11.4)[kd]; x,y,yw=stand(l,t+w/2,off_); fp=aff.rotate(sbox(x-w/2-.1,y-d_,x+w/2+.1,y+1.0),-yw,origin=(x,y))
        if fp.buffer(-.3).intersects(bbad) or fp.intersects(TRC) or any(fp.buffer(-1.5).intersects(q) for q in BP): t+=.8; continue
        a=(x,y,yw,w,d_); wl=BKS[(kk*5+1)%6]; n0=len(solid)
        if kd=="h": brow(*a,(9.0,11.4,8.4,12.2,10)[kk%5],wl,("gable","flat","step")[(kk*2+1)%3],None,kk)
        elif kd=="n": brow(*a,14.6,wl,"step",None,kk)
        else: dict(d=domed,g=garage_,w=workshop,p=pipeyard,t=gasyard)[kd](*a,dict(d=9,g=6.6,w=7.4,p=1,t=9.4)[kd],wl,kk); solid.append(aff.rotate(sbox(x-w/2-.4,y-d_-.4,x+w/2+.4,y+2.0),-yw,origin=(x,y)))
        BP.append(fp); kk+=1; t+=w+(gap if kk%5 else 5.5)   # a gap with trees every few buildings
row_(CS2,-6.0,12,CS2.length-2,.9); row_(CST,7.2,150,CST.length-10,1.0); row_(CST,-7.2,150,CST.length-10,1.0); print("brick houses",kk)
b=B()
def boxcar2(x,y,yaw,m): b=B(x,y,yaw); b.box(9,2.9,1.0,1.4,"iron","iron"); b.box(8.6,2.7,1.4,4.2,m,"roof2"); vault(b,8.6,2.7,4.2,.7,"roof2",m,axis="x",n=8,over=.12); [b.box(.16,.1,1.4,4.2,"iron","iron",cx=u,cy=-1.4) for u in np.linspace(-4.2,4.2,7)]; [ring(b,u,-1.2,.72,.58,.15,"iron2",axis="y",n=12,m=5) for u in (-3,-1.6,1.6,3)]; [b.box(10.6,.16,0,.2,"iron2","raily" if "raily" in MATS else "alu",cy=v) for v in (-1,1)]; b.done("boxcar2"); solid.append(Point(x,y).buffer(4.6))
boxcar2(440,456,0,"cop2"); boxcar2(430.6,456,0,"patina"); boxcar2(449.6,456,0,"bkB")
engx,engy=352,456.4; b=B(); engine(b,engx,-engy,0,0); b.done("engine"); solid.append(sbox(engx-9,engy-3,engx+9,engy+3))
b=B(); [(lampost(b,x,-y,4.4,3,"iron2"),solid.append(Point(x,y).buffer(.6))) for l,o in ((CST,5.0),(CST,-5.0),(CS2,3.8),(CS2,-3.8)) for t in np.arange(8,l.length-4,21) for x,y,_ in (stand(l,t,o),) if copper.buffer(.6).contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid) and Point(x,y).distance(Point(*TT))>24]
for x,y in ((372,372),(384,373),(414,373),(428,372),(444,370)): b.box(2.2,.8,0,.5,"woodd","wood",cx=x,cy=-y)
b.done("clamps")
