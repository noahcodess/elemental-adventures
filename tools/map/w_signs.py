# ═════════ the ticket gates, Guest Services, restrooms, and a sign at the way into every land
GQ=random.Random(61); _t=open("e_signs.py").read(); exec("def sletter"+_t.split("def sletter")[1].split("LSB=[]")[0].split("# ── Liberty Square, from Noah's sketch")[0])
if "lamplit" not in MATS: pass
def scanner(b,x,y,c="aglow"): b.box(.5,1.5,0,1.15,"aw","agd",cx=x,cy=y); b.box(.34,.5,1.15,1.35,"agd",c,cx=x,cy=y-.3); b.cyl(.06,1.15,1.75,"aw",cx=x,cy=y+.4,n=5); ball(b,x,y+.4,1.85,.13,.13,.13,c,6,4)
# ── from Element Earth: a long plank gate house between four ship masts, 22 lanes, passes get scanned right here
x,y=GATEE; b=B(x,y); WD=27
for s in (-1,1):
    u=s*(WD+1.6); b.box(5.8,7.0,0,6.8,"plk","plkr",cx=u); b.box(6.1,7.3,0,.9,"stn","stn",cx=u); win(b,u,-3.5,1.4,2.8,2.0,"winlit","logk",1,True,None,True); b.hip(5.8,7.0,6.8,4.8,"rtil",cx=u,o=.9,th=.25); stick(b,(u,0,10.6),(u,0,20.6),.26,"logk",7); b.cyl(.85,16.2,17.0,"plk","plkd",cx=u,n=10,r1=1.1); stick(b,(u-3,0,18.2),(u+3,0,18.2),.13,"logk",5); flagp(b,u,0,19.2,4.2,3.0,0,"wblu" if s<0 else "blks",s>0)
    m_=s*10.6; stick(b,(m_,-1.2,0),(m_,-1.2,24),.42,"logk",9); b.cyl(1.2,0,1.6,"stn","stn",cx=m_,cy=-1.2,n=12); b.cyl(1.0,19.6,20.5,"plk","plkd",cx=m_,cy=-1.2,n=10,r1=1.35); flagp(b,m_,-1.2,23.4,4.0,3.0,0,"wblu",False); [ball(b,m_+q,-3.6,5.2,.36,.36,.5,"lamplit",8,6) for q in (-1.4,1.4)]
[b.cyl(.3,0,6.2,"logk",cx=u,cy=v,n=8) for u in np.linspace(-WD+1.4,WD-1.4,11) for v in (-2.6,2.6)]; nq=9; wq=2*(WD-1.2)/nq
for q in range(nq):   # a row of round plank roofs, the three in the middle stand taller
    cx0=-(WD-1.2)+wq*(q+.5); mid=abs(q-4)<=1; z0=8.6 if mid else 6.1; rr=wq/2+.02; hh=2.9 if mid else 2.0
    for v in np.arange(-4.4,4.4,.66):
        dz=GQ.uniform(0,.12); [b.face([(cx0-rr*math.cos(math.pi*i/8),v,z0+hh*math.sin(math.pi*i/8)+dz),(cx0-rr*math.cos(math.pi*(i+1)/8),v,z0+hh*math.sin(math.pi*(i+1)/8)+dz),(cx0-rr*math.cos(math.pi*(i+1)/8),v+.62,z0+hh*math.sin(math.pi*(i+1)/8)+dz),(cx0-rr*math.cos(math.pi*i/8),v+.62,z0+hh*math.sin(math.pi*i/8)+dz)],pkr()) for i in range(8)]
    tube(b,[(cx0-rr*math.cos(t),-4.45,z0+.05+hh*math.sin(t)) for t in np.linspace(0,math.pi,9)],.18,"logk",5,False)
[b.box(.3,8.6,5.9,8.8,"plk","plkd",cx=s*wq*1.5) for s in (-1,1)]; b.box(20.4,.6,5.9,9.2,"logk","logk",cy=-4.9); b.box(19.8,.66,6.15,8.95,"wblu","wblu",cy=-4.92); [scanner(b,u,-.4) for u in np.arange(-24.2,24.3,2.2)]; [b.box(5.0,.3,4.6,5.6,"logk","logk",cx=u,cy=-4.6) for u in (-20,-14.4,14.4,20)]; b.names=["logk" if q=="trim" else q for q in b.names]; b.done("gateE"); letter("ELEMENT WATER",x,-y-5.32,6.55,1.95,0,"bone",d=.18,font="rye"); [letter("ENTER",x+u,-y-4.8,4.82,.6,0,"bone",d=.08,font="rye") for u in (-20,-14.4,14.4,20)]; solid.append(sbox(x-WD-5,y-4.6,x+WD+5,y+5.2))
for s in (-1,1):   # ticket booths out front, off to both sides so the lanes stay clear
    for k in range(3): u=s*(20.4+k*4.4); v=17.6-k*3.0; b=B(x+u,y+v); b.cyl(1.7,0,3.0,"plas","plk",n=8); b.cyl(1.8,0,.9,"stn","stn",n=8); b.box(1.6,.2,1.2,2.4,"winlit","logk",cy=-1.62); b.cyl(2.5,3.0,5.2,"rtil" if k%2==0 else "wblu","rtil",n=8,r1=.12); b.box(2.2,.16,2.5,3.1,"logk","logk",cy=-1.75); b.done("booth"); letter("TICKETS",x+u,-(y+v)-1.86,2.6,.42,0,"bone",d=.06,font="rye"); solid.append(Point(x+u,y+v).buffer(2.2))
gx9,gy9=x+44.5,y+.5; b=B(gx9,gy9); b.box(17,8,0,4.6,"plas","plkr"); b.box(17.3,8.3,0,.8,"stn","stn"); b.gable(17,8,4.6,3.4,"rtil","plas",axis="x",o=.9,th=.25); [b.box(2.6,.2,1.2,3.4,"winlit","logk",cx=u,cy=-4.1) for u in (-6,-2,2,6)]; [b.box(3.0,.8,1.0,1.2,"logk","plk",cx=u,cy=-4.4) for u in (-6,-2,2,6)]; [b.box(.3,.2,0,4.6,"logk","logk",cx=u,cy=-4.1) for u in (-8.4,-4,0,4,8.4)]; b.box(10,.3,4.0,5.3,"logk","logk",cy=-4.3); b.awning((-8.2,-4.1),(8.2,-4.1),4.0,1.5,.6,"wblu","bone"); b.names=["logk" if q=="trim" else q for q in b.names]; b.done("guest"); letter("GUEST SERVICES",gx9,-gy9-5.0,4.25,.72,0,"bone",d=.1,font="rye"); solid.append(sbox(gx9-9.4,gy9-5,gx9+9.4,gy9+5.8)); GUEST=(gx9,gy9)
# ── from Element Fire: two brick towers, an iron arch, and the same scanners
x,y=GATEF; b=B(x,y)
for s in (-1,1):
    b.box(6.4,5.2,0,8.6,"bkA","roof2",cy=s*11); b.box(6.8,5.6,0,.9,"bk3","bk3",cy=s*11); b.box(6.9,5.7,8.6,9.2,"iron","roof2",cy=s*11); b.hip(6.4,5.2,9.2,2.6,"copg",cy=s*11,o=.4,th=.2); [win(b,u,s*11-2.6,3.0,1.2,2.6,"winlit","stonew",1,True,None,True) for u in (-1.5,1.5)]; cog(b,0,s*11-2.8,7.4,1.25,11); b.cyl(.14,11.6,14,"brass",cy=s*11,n=6)
for u in (-1.8,1.8): tube(b,[(u,-8.6*math.cos(t),5.4+3.6*math.sin(t)) for t in np.linspace(0,math.pi,17)],.34,"ltc",7,False); tube(b,[(u,-8.6,5.4),(u,8.6,5.4)],.22,"ltc",6)
[stick(b,(-1.8,-8.6*math.cos(t),5.4+3.6*math.sin(t)),(1.8,-8.6*math.cos(t),5.4+3.6*math.sin(t)),.16,"ltl",5) for t in np.linspace(.2,2.94,9)]; [b.box(1.5,.5,0,1.15,"aw","agd",cx=0,cy=v) or b.box(.5,.34,1.15,1.35,"agd","orn",cx=.3,cy=v) for v in np.arange(-6.4,6.5,1.85)]; b.names=["stonew" if q=="trim" else q for q in b.names]; b.done("gateF"); solid.append(sbox(x-4.4,y-15,x+4.4,y+15))
b=B(x-66,y-11.4); [b.box(.5,.5,0,6.0,"ltc","ltc",cx=s*6.2) for s in (-1,1)]; b.box(13.6,.5,3.4,6.2,"sign","sign"); b.box(13.9,.4,3.2,3.4,"brass","brass"); b.box(13.9,.4,6.2,6.4,"brass","brass"); b.done("fsign"); letter("TO ELEMENT FIRE",x-66,-(y-11.4)-.32,4.1,1.0,0,"orn",d=.12,font="rye"); solid.append(sbox(x-73,y-12.6,x-59,y-10.4)); SGN.append(sbox(x-74,y-13,x-58,y-6))
# ── the back gate by the water taxis: three white arches with lines of light, 18 lanes
x,y=GATEB; b=B(x,y)
for c_,hw_,ht in ((0,8.6,5.4),(-14.2,5.4,3.4),(14.2,5.4,3.4)):
    tube(b,[(c_-(hw_+.2)*math.cos(t),0,4.6+ht*math.sin(t)) for t in np.linspace(0,math.pi,21)],.78 if c_==0 else .6,"aw",9,False); tube(b,[(c_-(hw_+.2)*math.cos(t),-.8,4.6+ht*math.sin(t)) for t in np.linspace(0,math.pi,21)],.17,"aglow",5,False); [b.face([(c_-hw_*math.cos(t0),1.4,4.6+ht*math.sin(t0)),(c_-hw_*math.cos(t1),1.4,4.6+ht*math.sin(t1)),(c_-hw_*math.cos(t1),5.2,4.4+ht*.9*math.sin(t1)),(c_-hw_*math.cos(t0),5.2,4.4+ht*.9*math.sin(t0))],"aw") for t0,t1 in zip(np.linspace(0,math.pi,15),np.linspace(0,math.pi,15)[1:])]
[b.box(2.4,5.6,0,4.8,"aw","aw",cx=u,cy=1.2) for u in (-20.6,-8.9,8.9,20.6)]; b.box(14.6,.5,5.2,8.0,"agd","agd",cy=-.3); b.box(14.8,.44,5.05,5.22,"aglow","aglow",cy=-.3); [scanner(b,u,0) for u in list(np.arange(-7,7.1,2.0))+[s*q for s in (-1,1) for q in (10.9,12.9,14.9,16.9,18.8)]]; b.names=["aw" if q=="trim" else q for q in b.names]; b.done("gateB"); letter("ELEMENT WATER",x,-y-.64,5.75,1.35,0,"tankl",d=.14); solid.append(sbox(x-22,y-5.4,x+22,y+2.8))
# ── a sign at the way into every land
def shipsign(x,y,yaw,span,t="BLACKWATER BAY",h=1.15):   # two ship masts, a torn black sail, a carved board
    b=B(x,y); b.T=move(0,0,0,yaw); w=len(t)*h*.74+1.6
    for s in (-1,1): stick(b,(s*span/2,0,0),(s*span/2,0,12.4),.34,"logk",8); b.cyl(.9,0,1.2,"plk","logk",cx=s*span/2,n=10); b.cyl(.8,9.6,10.3,"plk","plkd",cx=s*span/2,n=10,r1=1.0); ball(b,s*span/2,-.8,5.2,.34,.34,.46,"lamplit",8,6)
    stick(b,(-span/2-1.6,0,8.9),(span/2+1.6,0,8.9),.26,"logk",7); n=9
    for k in range(n): u0,u1=-w/2+w*k/n,-w/2+w*(k+1)/n; d0=1.5+.5*math.sin(k*2.1); f=[(u0,.2,8.8-d0),(u1,.2,8.8-1.5-.5*math.sin((k+1)*2.1)),(u1,.2,8.8),(u0,.2,8.8)]; b.face(f,"blks"); b.face(f[::-1],"blks")
    b.box(w,.44,4.6,4.6+h+1.0,"plkd","plkd"); b.box(w-.4,.5,4.75,4.45+h+1.0,"redc","redc"); [stick(b,(u,0,4.6+h+1),(u,0,8.9),.06,"rope",4) for u in (-w/2+.6,w/2-.6)]; b.T=None; b.done("shipsign"); sletter(t,x,y,5.1,h,yaw,"bone",.14,.3,"rye"); clear_(x,y,yaw,span)
def ranchsign(x,y,yaw,span,t="TEMPEST RIDGE",h=1.1):   # two stacks of canyon rock, a log across the top, long horns
    b=B(x,y); b.T=move(0,0,0,yaw); w=len(t)*h*.74+1.4
    for s in (-1,1):
        for k in range(6): b.box(2.8-k*.24+GQ.uniform(-.2,.2),2.4-k*.2+GQ.uniform(-.2,.2),k*1.15,(k+1)*1.15,"cany","cany",cx=s*span/2+GQ.uniform(-.15,.15))
        b.cyl(.3,6.6,8.6,"log",cx=s*span/2,n=7)
    stick(b,(-span/2-1.8,0,8.3),(span/2+1.8,0,8.3),.36,"log",8); b.box(w,.44,5.2,5.2+h+.9,"plkd","plkd"); b.box(w-.3,.5,5.34,5.04+h+.9,"woch","woch"); [stick(b,(u,0,5.2+h+.9),(u,0,8.3),.07,"iron2",4) for u in (-w/2+.6,w/2-.6)]; ball(b,0,-.35,9.1,.5,.4,.75,"bone",10,7); [tube(b,[(s*.35,-.35,9.5),(s*1.6,-.35,9.7),(s*2.4,-.35,10.7)],[.2,.14,.04],"bone",6) for s in (-1,1)]; b.T=None; b.done("ranch"); sletter(t,x,y,5.62,h,yaw,"wred",.14,.3,"rye"); clear_(x,y,yaw,span,1.8)
def ironsign(x,y,yaw,span,t="COPPER HARBOR",h=1.15):   # brick posts, an iron arch, turning gears
    b=B(x,y); b.T=move(0,0,0,yaw); w=len(t)*h*.74+1.6
    for s in (-1,1): b.box(2.0,2.0,0,6.2,"bkA","stonew",cx=s*span/2); b.box(2.4,2.4,0,.9,"bk3","bk3",cx=s*span/2); b.box(2.4,2.4,6.2,6.7,"stonew","stonew",cx=s*span/2); ball(b,s*span/2,0,7.4,.5,.5,.6,"lamplit",9,6); b.cyl(.2,6.7,7.0,"iron",cx=s*span/2,n=6)
    A=lambda t_,o:(-(span/2-.6)*math.cos(t_),0,6.0+(2.6+o)*math.sin(t_)); [tube(b,[A(t_,o) for t_ in np.linspace(0,math.pi,21)],.2,m,7,False) for o,m in ((0,"iron"),(.9,"brass"))]; [stick(b,A(t_,0),A(t_,.9),.1,"iron",4) for t_ in np.linspace(.2,2.94,14)]
    b.box(w,.5,4.7,4.7+h+1.0,"sign","sign"); b.box(w+.3,.4,4.55,4.7,"cop","cop"); b.box(w+.3,.4,5.7+h,5.86+h,"cop","cop"); T0=b.T
    for u,zz,R_ in ((0,10.2,1.5),(1.9,9.6,.8),(-1.9,9.6,.8)): p=T0@Vector((u,-.2,zz)); gear(b,p.x,p.y,p.z,R_,"brass",12,.35,yaw=yaw)
    b.T=None; b.done("ironsign"); sletter(t,x,y,5.2,h,yaw,"bulbg",.14,.32,"rye"); clear_(x,y,yaw,span)
def glowsign(x,y,yaw,span,t="ABYSSAL POINT",h=1.05):   # a white fin that leans over the path, with light along its edge
    b=B(x,y); b.T=move(0,0,0,yaw); w=len(t)*h*.76+1.6
    for s in (-1,1): b.cyl(1.2,0,.5,"agd","aw",cx=s*span/2,n=18); tube(b,[(s*(span/2),0,.3),(s*(span/2+.7),0,3.2),(s*(span/2+.2),0,6.4),(s*(span/2-2.2),0,8.4)],[.75,.62,.5,.3],"aw",10); tube(b,[(s*(span/2),-.66,.6),(s*(span/2+.7),-.6,3.2),(s*(span/2+.2),-.5,6.4),(s*(span/2-2.2),-.3,8.4)],.13,"aglow",5)
    tube(b,[(-span/2+2.2,0,8.4),(-span/5,0,9.2),(span/5,0,9.2),(span/2-2.2,0,8.4)],[.3,.42,.42,.3],"aw",9); b.box(w,.5,5.6,5.6+h+1.0,"agd","agd"); [b.box(w+.2,.4,z,z+.14,"aglow","aglow") for z in (5.46,6.6+h)]; [b.cyl(.09,6.6+h,9.1,"aw",cx=u,n=5) for u in (-w*.3,w*.3)]; b.T=None; b.done("glowsign"); sletter(t,x,y,6.1,h,yaw,"tankl",.12,.32); clear_(x,y,yaw,span,1.6)
shipsign(*across(ENT,171.2,427),19.6); shipsign(*beside(PST,137,446,6.4),14.6,h=1.0) if False else None
ranchsign(*across(DST,118.6,317),18.6); ranchsign(*across(DST,230,249.4),17.6); ranchsign(*across(PASS,221,134),13.4,"TEMPEST RIDGE",.95)
ironsign(*across(CST,283,360),15.4); ironsign(*across(CST,478,270),15.4)
glowsign(*across(LineString(polys(PRC.buffer(0))[0].exterior.coords),272,206),14.6); glowsign(*across(LineString(polys(PRC.buffer(0))[0].exterior.coords),316,231),14.6); glowsign(498,146,0,12.4,"ABYSSAL POINT",.8) if False else None
# ── restrooms in every land, each in that land's style
def rest(x,y,yaw,wall,roof,trim,base="stn",ink="bone",font="rye"):
    b=B(x,y,yaw); b.box(12,6.4,0,3.6,wall,"roof2",cy=3.2); b.box(12.3,6.7,0,.6,base,base,cy=3.2); b.gable(12,6.4,3.6,2.6,roof,wall,0,3.2,axis="x",o=.7,th=.22) if roof!="aw" else vault(b,12,6.4,3.6,2.0,"aw","awd",cy=3.2,axis="x",n=12,over=.3); [b.box(1.8,.2,.2,2.8,"winlit" if roof!="aw" else "tankl",trim,cx=s*3.4,cy=-.1) for s in (-1,1)]; b.box(6.8,.24,2.9,3.8,trim,trim,cy=-.2); b.names=[trim if q=="trim" else q for q in b.names]; b.done("rest"); a=math.radians(yaw); letter("RESTROOMS",x+.4*math.sin(a),-y-.4*math.cos(a),3.05,.56,a,ink,d=.08,font=font); solid.append(aff.rotate(sbox(x-6.6,y-7.2,x+6.6,y+.9),-yaw,origin=(x,y)))
WCS=[(122,471.6),(238,203),(497,447)]; rest(122,472,0,"plk","rtil","logk"); rest(236.4,203,-62,"wtan","shk","wcrm",ink="wred"); rest(499,449.6,-50,"bkA","slateb","iron","bk3")
b=B()   # lanterns and benches along the promenade, with a rope rail on the water side
RAIL=PRC.buffer(-4.1); bad_=U([q for q in solid if q.area<9000]+[abyss,hring,FLUME.buffer(4.5),LineString([(224.4,372.4),(219.4,349)]).buffer(4),desert.buffer(-1),WCOV,ell(262,150,19,20),LineString([(233,245),(307,263.4)]).buffer(6),SLATE.buffer(-30)])
l=LineString(RAIL.exterior.coords).difference(bad_.buffer(.6)); RP=[z for z in getattr(l,"geoms",[l]) if z.length>4]
for z in RP:
    n=max(2,int(z.length/2.6)); p_=[z.interpolate(k/n,normalized=True) for k in range(n+1)]; [b.cyl(.16,0,1.15,"log",cx=p.x,cy=-p.y,n=6) for p in p_]
    for p,q in zip(p_,p_[1:]): tube(b,[(p.x+(q.x-p.x)*t,-(p.y+(q.y-p.y)*t),1.05-.45*4*t*(1-t)*.6) for t in np.linspace(0,1,5)],.06,"rope",4,False)
PLN_=[]; OUTL=LineString(PRC.buffer(3.9).exterior.coords)
for t in np.arange(0,OUTL.length,13):
    p=OUTL.interpolate(t)
    if prom.contains(p) and not bad_.contains(p) and not any(q.contains(p) for q in solid): lampw(b,p.x,p.y,3.8); PLN_.append((p.x,p.y))
for t in np.arange(9,ENT.length-10,13):
    for o in (-8.0,8.0):
        x,y,_=stand(ENT,t,o)
        if not any(q.contains(Point(x,y)) for q in solid): lampw(b,x,y,3.8)
for t in np.arange(8,FIRE.length-4,14):
    for o in (-5.2,5.2):
        x,y,_=stand(FIRE,t,o)
        if fire.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid): lampost(b,x,-y,4.2,1)
for x,y,yw in ((146,458,60),(184,447,-90),(150,441,30),(180,459,-120)): bench(b,x,-y,yw,"plk")
b.done("promenade")
