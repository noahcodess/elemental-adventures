# ═════════ the ticket gates, Guest Services, restrooms, and a sign at the way into every land
GQ=random.Random(61); _t=open("e_signs.py").read(); exec("def sletter"+_t.split("def sletter")[1].split("LSB=[]")[0].split("# ── Liberty Square, from Noah's sketch")[0])
if "lamplit" not in MATS: pass
def scanner(b,x,y,c="aglow"): b.box(.5,1.5,0,1.15,"aw","agd",cx=x,cy=y); b.box(.34,.5,1.15,1.35,"agd",c,cx=x,cy=y-.3); b.cyl(.06,1.15,1.75,"aw",cx=x,cy=y+.4,n=5); ball(b,x,y+.4,1.85,.13,.13,.13,c,6,4)
# ── from Element Earth: a plank gate between two ship masts, nine lanes, passes get scanned right here
x,y=GATEE; b=B(x,y); Wd=30
for s in (-1,1): b.box(5.6,6.4,0,6.6,"plk","plkr",cx=s*13.4); b.box(5.9,6.7,0,.9,"stn","stn",cx=s*13.4); win(b,s*13.4,-3.2,1.4,2.6,2.0,"winlit","logk",1,True,None,True); b.hip(5.6,6.4,6.6,4.6,"rtil",cx=s*13.4,o=.9,th=.25); stick(b,(s*13.4,0,10.4),(s*13.4,0,20),.26,"logk",7); b.cyl(.85,15.6,16.4,"plk","plkd",cx=s*13.4,n=10,r1=1.1); stick(b,(s*13.4-3,0,17.6),(s*13.4+3,0,17.6),.13,"logk",5); flagp(b,s*13.4,0,18.6,4.2,3.0,0,"wblu" if s<0 else "blks",s>0); ball(b,s*10.2,-3.6,5.2,.36,.36,.5,"lamplit",8,6)
[b.cyl(.3,0,6.2,"logk",cx=u,cy=v,n=8) for u in (-10,-5,0,5,10) for v in (-2.2,2.2)]
for q in range(4):   # four round plank roofs in a row
    cx0=-7.7+q*5.13; [b.face([(cx0-2.8*math.cos(math.pi*i/8),v,6.1+1.9*math.sin(math.pi*i/8)+dz),(cx0-2.8*math.cos(math.pi*(i+1)/8),v,6.1+1.9*math.sin(math.pi*(i+1)/8)+dz),(cx0-2.8*math.cos(math.pi*(i+1)/8),v+.62,6.1+1.9*math.sin(math.pi*(i+1)/8)+dz),(cx0-2.8*math.cos(math.pi*i/8),v+.62,6.1+1.9*math.sin(math.pi*i/8)+dz)],pkr()) for v in np.arange(-3.8,3.8,.66) for dz in (GQ.uniform(0,.12),) for i in range(8)]; tube(b,[(cx0-2.86*math.cos(t),-3.85,6.15+1.95*math.sin(t)) for t in np.linspace(0,math.pi,9)],.17,"logk",5,False)
b.box(18.6,.5,6.0,8.5,"logk","logk",cy=-4.2); b.box(18.0,.56,6.2,8.3,"wblu","wblu",cy=-4.2); [scanner(b,u,-.4) for u in np.arange(-9,9.1,2.0)]; b.names=["logk" if q=="trim" else q for q in b.names]; b.done("gateE"); letter("ELEMENT WATER",x,-y-4.56,6.55,1.45,0,"bone",d=.16,font="rye"); solid.append(sbox(x-17,y-4,x+17,y+4.6))
b=B(x+28,y-1.5); b.box(17,8,0,4.6,"plas","plkr"); b.box(17.3,8.3,0,.8,"stn","stn"); b.gable(17,8,4.6,3.4,"rtil","plas",axis="x",o=.9,th=.25); [b.box(2.6,.2,1.2,3.4,"winlit","logk",cx=u,cy=-4.1) for u in (-6,-2,2,6)]; [b.box(3.0,.8,1.0,1.2,"logk","plk",cx=u,cy=-4.4) for u in (-6,-2,2,6)]; [b.box(.3,.2,0,4.6,"logk","logk",cx=u,cy=-4.1) for u in (-8.4,-4,0,4,8.4)]; b.box(10,.3,4.0,5.3,"logk","logk",cy=-4.3); b.awning((-8.2,-4.1),(8.2,-4.1),4.0,1.5,.6,"wblu","bone"); b.names=["logk" if q=="trim" else q for q in b.names]; b.done("guest"); letter("GUEST SERVICES",x+28,-(y-1.5)-5.0,4.25,.72,0,"bone",d=.1,font="rye"); solid.append(sbox(x+18.6,y-6.4,x+37.4,y+4.4)); GUEST=(x+28,y)
# ── from Element Fire: two brick towers, an iron arch, and the same scanners
x,y=GATEF; b=B(x,y)
for s in (-1,1):
    b.box(6.4,5.2,0,8.6,"bkA","roof2",cy=s*11); b.box(6.8,5.6,0,.9,"bk3","bk3",cy=s*11); b.box(6.9,5.7,8.6,9.2,"iron","roof2",cy=s*11); b.hip(6.4,5.2,9.2,2.6,"copg",cy=s*11,o=.4,th=.2); [win(b,u,s*11-2.6,3.0,1.2,2.6,"winlit","stonew",1,True,None,True) for u in (-1.5,1.5)]; cog(b,0,s*11-2.8,7.4,1.25,11); b.cyl(.14,11.6,14,"brass",cy=s*11,n=6)
for u in (-1.8,1.8): tube(b,[(u,-8.6*math.cos(t),5.4+3.6*math.sin(t)) for t in np.linspace(0,math.pi,17)],.34,"ltc",7,False); tube(b,[(u,-8.6,5.4),(u,8.6,5.4)],.22,"ltc",6)
[stick(b,(-1.8,-8.6*math.cos(t),5.4+3.6*math.sin(t)),(1.8,-8.6*math.cos(t),5.4+3.6*math.sin(t)),.16,"ltl",5) for t in np.linspace(.2,2.94,9)]; [b.box(1.5,.5,0,1.15,"aw","agd",cx=0,cy=v) or b.box(.5,.34,1.15,1.35,"agd","orn",cx=.3,cy=v) for v in np.arange(-6.4,6.5,1.85)]; b.names=["stonew" if q=="trim" else q for q in b.names]; b.done("gateF"); solid.append(sbox(x-4.4,y-15,x+4.4,y+15))
b=B(x-38,y-11.4); [b.box(.5,.5,0,6.0,"ltc","ltc",cx=s*6.2) for s in (-1,1)]; b.box(13.6,.5,3.4,6.2,"sign","sign"); b.box(13.9,.4,3.2,3.4,"brass","brass"); b.box(13.9,.4,6.2,6.4,"brass","brass"); b.done("fsign"); letter("TO ELEMENT FIRE",x-38,-(y-11.4)-.32,4.1,1.0,0,"orn",d=.12,font="rye"); solid.append(sbox(x-45,y-12.6,x-31,y-10.4)); SGN.append(sbox(x-46,y-13,x-30,y-6))
# ── the back gate by the water taxis: a white arch with a line of light
x,y=344,-14; b=B(x,y); [b.box(2.6,3.2,0,5.0,"aw","aw",cx=s*8.4) for s in (-1,1)]; tube(b,[(-8.6*math.cos(t),0,4.8+3.6*math.sin(t)) for t in np.linspace(0,math.pi,21)],.7,"aw",9,False); tube(b,[(-8.6*math.cos(t),-.72,4.8+3.6*math.sin(t)) for t in np.linspace(0,math.pi,21)],.16,"aglow",5,False); b.box(13.6,.5,4.9,7.0,"agd","agd",cy=-.2); [scanner(b,u,0) for u in np.arange(-6,6.1,2.0)]; b.done("gateB"); letter("ELEMENT WATER",x,-y-.52,5.35,1.05,0,"tankl",d=.12); solid.append(sbox(x-10.4,y-2.6,x+10.4,y+2.8))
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
shipsign(*across(ENT,170.6,433),17); shipsign(*beside(PST,137,446,6.4),14.6,h=1.0) if False else None
ranchsign(*across(DST,117.4,314),15.0); ranchsign(*across(DST,229.6,247.4),14.4)
ironsign(*across(CST,283,360),15.4); ironsign(*across(CST,478,270),15.4)
glowsign(*across(LineString(polys(PRC.buffer(0))[0].exterior.coords),272,206),14.6); glowsign(*across(LineString(polys(PRC.buffer(0))[0].exterior.coords),330,216) if False else across(sc((452,178),(470,206),(478,246)),474.6,226),15.6)
# ── restrooms in every land, each in that land's style
def rest(x,y,yaw,wall,roof,trim,base="stn",ink="bone",font="rye"):
    b=B(x,y,yaw); b.box(12,6.4,0,3.6,wall,"roof2",cy=3.2); b.box(12.3,6.7,0,.6,base,base,cy=3.2); b.gable(12,6.4,3.6,2.6,roof,wall,0,3.2,axis="x",o=.7,th=.22) if roof!="aw" else vault(b,12,6.4,3.6,2.0,"aw","awd",cy=3.2,axis="x",n=12,over=.3); [b.box(1.8,.2,.2,2.8,"winlit" if roof!="aw" else "tankl",trim,cx=s*3.4,cy=-.1) for s in (-1,1)]; b.box(6.8,.24,2.9,3.8,trim,trim,cy=-.2); b.names=[trim if q=="trim" else q for q in b.names]; b.done("rest"); a=math.radians(yaw); letter("RESTROOMS",x+.4*math.sin(a),-y-.4*math.cos(a),3.05,.56,a,ink,d=.08,font=font); solid.append(aff.rotate(sbox(x-6.6,y-7.2,x+6.6,y+.9),-yaw,origin=(x,y)))
WCS=[(122,471.6),(233,206.4),(497,447)]; rest(122,472,0,"plk","rtil","logk"); rest(233,205.6,-30,"wtan","shk","wcrm",ink="wred"); rest(499,449.6,-50,"bkA","slateb","iron","bk3")
b=B()   # lanterns and benches along the promenade, with a rope rail on the water side
RAIL=PRC.buffer(-4.1); bad_=U([q for q in solid if q.area<9000]+[abyss,hring,FLUME.buffer(4.5),LineString([(224.4,372.4),(219.4,349)]).buffer(4),LineString([(233,245),(307,263.4)]).buffer(6),SLATE.buffer(-30)])
l=LineString(RAIL.exterior.coords).difference(bad_.buffer(.6)); RP=[z for z in getattr(l,"geoms",[l]) if z.length>4]
for z in RP:
    n=max(2,int(z.length/2.6)); p_=[z.interpolate(k/n,normalized=True) for k in range(n+1)]; [b.cyl(.16,0,1.15,"log",cx=p.x,cy=-p.y,n=6) for p in p_]
    for p,q in zip(p_,p_[1:]): tube(b,[(p.x+(q.x-p.x)*t,-(p.y+(q.y-p.y)*t),1.05-.45*4*t*(1-t)*.6) for t in np.linspace(0,1,5)],.06,"rope",4,False)
PLN_=[]; OUTL=LineString(PRC.buffer(3.9).exterior.coords)
for t in np.arange(0,OUTL.length,13):
    p=OUTL.interpolate(t)
    if prom.contains(p) and not bad_.contains(p) and not any(q.contains(p) for q in solid): lampw(b,p.x,p.y,3.8); PLN_.append((p.x,p.y))
for t in np.arange(9,ENT.length-10,13):
    for o in (-6.0,6.0):
        x,y,_=stand(ENT,t,o)
        if not any(q.contains(Point(x,y)) for q in solid): lampw(b,x,y,3.8)
for t in np.arange(8,FIRE.length-4,14):
    for o in (-5.2,5.2):
        x,y,_=stand(FIRE,t,o)
        if fire.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid): lampost(b,x,-y,4.2,1)
for x,y,yw in ((158,455,90),(176.4,444,-90),(160,445,60),(174,456,-120)): bench(b,x,-y,yw,"plk")
b.done("promenade")
