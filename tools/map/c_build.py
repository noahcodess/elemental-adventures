# ═════════ the buildings of Celestial Park, second version: cream stone, tall teal windows, deep blue domes with gold ribs
KW=random.Random(23)
# ── Eclipse: a grand glass room standing in its own pool. Water comes right up to the windows on three sides
ex,ey=EC; b=B(ex,ey); N_=10; ph=math.pi/2-math.pi/N_   # one wide side faces the water and the viewer
dec=lambda r:[(r*math.cos(ph+6.2832*i/N_),r*math.sin(ph+6.2832*i/N_)) for i in range(N_)]
b.prism(dec(ECR+.7),-1,.55,"lime2","trimw"); b.prism(dec(ECR-.5),.5,11.9,"wing1","trimw")
for i in range(N_):   # floor-to-ceiling glass, two levels tall
    p=dec(ECR); u,v=p[i],p[(i+1)%N_]; T0,L=on(b,u,v); n_=6
    for j in range(n_):
        x0=-L/2+L*j/n_; x1=x0+L/n_
        for za,zb in ((.6,4.0),(4.0,7.8),(7.8,11.7)): b.face([(x0,0,za),(x1,0,za),(x1,0,zb),(x0,0,zb)],KW.choice(("wing0","wing0","wing1","bgl2","glsw")))
    with Fine(b): [b.box(.13,.16,.5,11.8,"trimw","trimw",cx=-L/2+L*j/n_,cy=-.05) for j in range(1,n_)]; [b.box(L,.16,z,z+.14,"trimw","trimw",cy=-.05) for z in (.55,3.95,7.75)]; [tube(b,[(-L/2+L*(j+.5)/n_+L/n_*.5*math.cos(t),-.08,10.4+1.1*math.sin(t)) for t in np.linspace(0,math.pi,8)],.07,"tealm",4,False) for j in range(n_)]
    b.box(1.3,1.0,-.6,11.8,"lime1","lime1",cx=-L/2,cy=.05); b.box(.7,.12,1.2,10.6,"tealm","tealm",cx=-L/2,cy=-.5); b.box(1.6,1.3,11.2,11.8,"cgold","cgold",cx=-L/2,cy=.05); b.T=T0
with Fine(b): corn(b,dec(ECR),11.7,1.1,1.5,"trimw",1.6)
b.prism(dec(ECR+.9),12.6,15.6,"bdo1","trimw"); [tube(b,[(*u,z),(*v,z)],.15,"cgold",4,False) for z in (12.85,15.45) for u,v in zip(dec(ECR+1.0),dec(ECR+1.0)[1:]+dec(ECR+1.0)[:1])]; b.prism(dec(ECR+1.25),15.6,16.1,"trimw","trimw")
rr=[(ECR-.6,16.2),(ECR*.74,17.4),(ECR*.50,18.4),(ECR*.31,19.0)]   # a low roof of warm glass panes, and in the middle an eclipse
for (ra,za),(rb,zb) in zip(rr,rr[1:]):
    pa,pb=dec(ra),dec(rb); m_=max(2,round(ra/2.4))
    for i in range(N_):
        j=(i+1)%N_; F=lambda s,t:tuple((pa[i][k]*(1-s)+pa[j][k]*s)*(1-t)+(pb[i][k]*(1-s)+pb[j][k]*s)*t for k in (0,1))+(za*(1-t)+zb*t,)
        for s in range(m_):
            for t in range(2): b.face([F(s/m_,t/2),F((s+1)/m_,t/2),F((s+1)/m_,(t+1)/2),F(s/m_,(t+1)/2)],"cgla" if (s+t+i)%2 else "cgla2")
        with Fine(b): [tube(b,[tuple(Vector(F(s/m_,0))+Vector((0,0,.06))),tuple(Vector(F(s/m_,1))+Vector((0,0,.06)))],.06 if s else .16,"trimw" if s else "cgold",4,False) for s in range(m_)]; [tube(b,[tuple(Vector(F(0,t))+Vector((0,0,.06))),tuple(Vector(F(1,t))+Vector((0,0,.06)))],.06,"trimw",4,False) for t in (0,.5)]
b.cyl(5.6,18.9,19.5,"cgold","cgold",n=48); b.cyl(4.9,19.5,19.8,"cnv2","cnv2",n=48); b.dome(4.8,19.8,1.5,"bdo1",n=40,k=6)
for i in range(40): a=i*6.2832/40; L_=(2.6,1.1,1.8,1.1)[i%4]; b.face([(5.5*math.cos(a-.07),5.5*math.sin(a-.07),19.52),(5.5*math.cos(a+.07),5.5*math.sin(a+.07),19.52),((5.5+L_)*math.cos(a),(5.5+L_)*math.sin(a),19.25)],"cgold")
Qc=random.Random(4); [ball(b,q*math.cos(t),q*math.sin(t),19.8+1.5*math.sqrt(max(0,1-(q/4.8)**2))+.03,.11,.11,.06,"starl",6,3) for q,t in ((Qc.uniform(.5,4.3),Qc.uniform(0,6.28)) for _ in range(22))]
b.done("eclipse"); solid.append(Point(ex,ey).buffer(ECR+1)); fy=(ECR+1.0)*math.cos(math.pi/N_); sgn("ECLIPSE",ex,ey+fy+.06,13.25,1.95,0,"orb","cinzel",.2)
# its terrace: a few wide steps up from the walk, planters, trees in stone tubs and a glass front door
b=B(); [b.box(w_,19-1.0*k,0,.18*(k+1),"lime2","lime1",cx=ex-ECR-12.4+w_*0+k*1.0,cy=-ey) for k,w_ in enumerate((23,21,19))]; x0=ex-ECR
b.box(4.4,8.4,.5,5.2,"lime1","trimw",cx=x0-1.4,cy=-ey); b.box(.1,6.2,.6,4.6,"glsw","glsw",cx=x0-3.66,cy=-ey); [b.box(.16,.12,.6,4.6,"tealm","tealm",cx=x0-3.72,cy=-ey+q) for q in (-3,-1.5,0,1.5,3)]; vault(b,4.8,8.8,5.2,2.2,"teals","trimw",x0-1.4,-ey,axis="x",n=12,over=.2); [b.box(5.2,.9,0,2.0,"lime1","trimw",cx=ex-ECR-9.6+q,cy=-ey+s*8.6) for s in (-1,1) for q in (-5,2)]
b.done("ecterr"); ECPL=[(ex-ECR-9.6+q,ey+s*6.6) for s in (-1,1) for q in (-6.4,-1.6,3.2)]; solid.append(sbox(x0-4,ey-4.6,x0+1,ey+4.6)); b=B(); [(b.cyl(1.05,.4,1.3,"lime1","soil2",cx=x,cy=-y,n=14),b.cyl(1.15,1.2,1.36,"trimw","soil2",cx=x,cy=-y,n=14)) for x,y in ECPL]; b.done("tubs"); solid+=[Point(p).buffer(1.2) for p in ECPL]
# ═════ one entrance building. Gifts and Pizza Star on the left, tickets, Guest Services and Comet Coffee on the right, the gate in the middle
b=B(); HW=9.2
for wp,sx in ((WW,-1),(EW,1)):
    mass(b,wp,HW,bay=3.7)
    X=lambda x:x if sx<0 else 400-x
    # glass gallery along the inside, with two glass domes
    G_=[(X(x),y) for x,y in ((146.5,110.5),(158,110.5),(170,110.5),(176.4,105),(181,97),(187.3,91))]; GO=list(LineString(G_).buffer(4.6,join_style=2,single_sided=False).exterior.coords)
    for (u,v) in zip(G_,G_[1:]):
        p,q=((u[0],-u[1]),(v[0],-v[1])); (p,q)=(p,q) if sx<0 else (q,p); T0,L=on(b,p,q); k=max(1,round(L/2.0))
        for j in range(k):
            xa,xb=-L/2+L*j/k,-L/2+L*(j+1)/k; [b.face([(xa,ya,za),(xb,ya,za),(xb,yb,zb),(xa,yb,zb)],KW.choice(("bgl0","bgl1","bgl1"))) for ya,za,yb,zb in ((-4.6,4.5,-2.3,5.3),(-2.3,5.3,.1,5.9))]
        with Fine(b): [tube(b,[(-L/2+L*j/k,-4.6,4.56),(-L/2+L*j/k,.1,5.96)],.08,"trimw",4,False) for j in range(k+1)]; b.box(L+.6,.34,4.0,4.55,"tealm","trimw",cy=-4.6); [b.cyl(.17,0,4.1,"trimw",cx=-L/2+L*(j+.5)/max(1,k//2),cy=-4.55,n=8) for j in range(max(1,k//2))]
        b.T=T0
    for (x,y,r) in ((148.4,109.8,5.4),(176.2,106.2,5.8)): octo(b,X(x),-y,r,0,4.6,5.2); solid.append(Point(X(x),y).buffer(r*.5))
    # roofs: a seamed teal roof all around the edge, long arched skylights, and a big blue dome over the middle of each wing
    core=wp.buffer(-1.0).difference((PZB if sx<0 else Point(269,104).buffer(9)).buffer(1.2)); core=big(core.buffer(-1).buffer(1)); skirt(b,PC([p for p in core.simplify(.5).exterior.coords]),HW-.2,3.2,1.9)
    if sx<0: bdome(b,163.6,-85,10.6,HW,8.8,n=22,drum=3.0); [glight(b,x,-y,w,d,HW) for x,y,w,d in ((150.6,73.5,11,5.2),(150.2,100.4,8.5,4.6))]
    else: bdome(b,235.4,-85.6,9.0,HW,7.6,n=20,drum=2.8); [glight(b,x,-y,w,d,HW) for x,y,w,d in ((257,76.5,17,5.6),(254,89.5,12,5.2))]
    for x,y in ((169,58.5+9),(150.6,64)): turret(b,X(x),-y,HW,1.9,3.2)
    [b.ac(X(x),-y,HW-.3,2.4,1.9,1.1) for x,y in ((151,86.6),(151,91))]
    for x,y in ((189.4,83),(176,75.4),(163.4,62.6),(110,107),(110,74)): b.box(1.5,1.5,HW,HW+1.6,"trimw","trimw",cx=X(x) if x>112 or sx<0 else 284,cy=-y); ball(b,X(x) if x>112 or sx<0 else 284,-y,HW+2.3,.6,.6,.6,"orb",10,7)
b.done("entry"); solid+=[WW.buffer(.8),EW.buffer(.8)]
# ── Pizza Star: the taller corner on the left, with a blue dome and the biggest star in the park over the door
x0,y0,x1,y1=PZB.bounds; w,d=x1-x0,y1-y0; X_,Y_=(x0+x1)/2,(y0+y1)/2; b=B(X_,Y_); H=12.2
mass(b,aff.translate(sbox(x0+.6,y0+1.2,x1-.4,y1+.7),-X_,-Y_),H,bay=4.6,cor=1.2)
q=b.rect(w-3,d-3,0,-.2); q2=b.rect(w-9,d-9,0,-.2); [b.face([(*q[i],H+.6),(*q[(i+1)%4],H+.6),(*q2[(i+1)%4],H+4.2),(*q2[i],H+4.2)],"teals") for i in range(4)]; b.face([(*p,H+4.2) for p in q2],"rooft2"); b.rim(q2,H+4.2,.5,.6,"cgold"); bdome(b,0,-.2,8.4,H+4.0,7.0,n=20,drum=1.8)
b.box(12.5,2.4,0,H+3.6,"lime1","trimw",cy=-d/2-1.2); [b.box(1.3,.6,.5,H+3.0,"trimw","trimw",cx=s*5.4,cy=-d/2-2.5) for s in (-1,1)]; vault(b,12.5,2.4,H+3.6,2.6,"teals","trimw",0,-d/2-1.2,axis="y",n=14,over=.3)
b.cyl(.1,0,.1,"trimw"); ring(b,0,-d/2-2.5,H-.2,4.4,.24,"cgold",axis="y",n=40,m=6); b.face([(4.3*math.cos(t),-d/2-2.46,H-.2+4.3*math.sin(t)) for t in np.linspace(0,6.2832,40,endpoint=False)],"bdo1"); star3(b,0,-d/2-2.8,H-.2,3.9,.6); [ball(b,4.4*math.cos(t),-d/2-2.8,H-.2+4.4*math.sin(t),.17,.17,.17,"starl",6,4) for t in np.arange(0,6.28,.2618)]
b.box(12.8,3.6,4.0,6.5,"bdo1","tealm",cy=-d/2-3.6); [ball(b,x,-d/2-5.46,z,.13,.13,.13,"starl",6,4) for x in np.arange(-6,6.1,.75) for z in (4.15,6.35)]; b.box(8.4,.3,.3,3.6,"glsw","glsw",cy=-d/2-2.5); [b.box(.2,.4,.3,3.6,"tealm","tealm",cx=x,cy=-d/2-2.6) for x in (-4.2,-2.1,0,2.1,4.2)]
[turret(b,s*(w/2-1.6),-d/2+1.4,H+.8,2.0,3.0) for s in (-1,1)]; b.done("pizza"); sgn("PIZZA STAR",X_,Y_+d/2+5.5,4.55,1.4,0,"orb","cinzel",.16); solid.append(sbox(x0-1,y0-1,x1+1,y1+4.4))
# ── Comet Coffee & Creamery: a round glass room on the right corner, with a gold comet flying over it
X_,Y_=269,104; b=B(X_,Y_); r_=8.4; b.cyl(r_+.4,0,.5,"lime2","trimw",n=40); 
for i in range(24):
    a0,a1=6.2832*i/24,6.2832*(i+1)/24; p=lambda a,q=r_:(q*math.cos(a),q*math.sin(a)); b.face([(*p(a0),.5),(*p(a1),.5),(*p(a1),8.4),(*p(a0),8.4)],KW.choice(("wing0","glsw","bgl2","wing1"))); tube(b,[(*p(a0,r_+.05),.5),(*p(a0,r_+.05),8.4)],.16 if i%3==0 else .08,"trimw" if i%3==0 else "tealm",5,False)
[ring(b,0,0,z,r_+.06,.1,"tealm",n=48,m=4) for z in (3.4,5.8)]; b.cyl(r_+.9,8.4,9.6,"trimw","trimw",n=44); ring(b,0,0,9.6,r_+.85,.14,"cgold",n=44,m=5); b.cyl(r_+.93,8.7,9.2,"tealm","tealm",n=44); b.cyl(r_+.4,9.2,9.6,"trimw","trimw",n=44)
domeroof(b,r_+.5,9.6,5.6,"wing0","bgl1","cgold",n=24,k=6,every=2,tip=False); T0=(1.6,-1.0,17.8); ball(b,*T0,1.35,1.35,1.35,"cgold",16,10); [tube(b,[T0,(T0[0]-3.6-k*.4,T0[1]+1.4+abs(k)*.5,T0[2]+1.0+.6*k),(T0[0]-9.0-k*.6,T0[1]+4.4,T0[2]+1.6+1.5*k)],[.62,.36,.04],"cgold" if k%2 else "cor",6) for k in (-1,0,1,2)]; b.cyl(.2,14.6,17,"cbrs",cx=1.6,cy=-1.0,n=6); marquee(b,0,-r_+1.2,5.2,4.1); b.done("comet"); signb(b,X_,Y_+r_+3.3,11.6,"COMET COFFEE",4.9,1.0,m="bdo1"); solid.append(Point(X_,Y_).buffer(r_+3))
signb(b,160.4,111.6,17.4,"CELESTIAL GIFTS",8.9,1.3,m="bdo1"); signb(b,239.6,111.6,17.4,"GUEST SERVICES",8.9,1.3,m="bdo1")
# ── the gate that ties the two wings together: two towers, a great gold ring with a moon inside it, turnstiles underneath
b=B(200,84.4)
for s in (-1,1):
    p=[(s*10.6+dx,dy) for dx,dy in ((-2.9,-4),(2.9,-4),(2.9,4),(-2.9,4))]; b.prism(p,0,16.4,"lime1","trimw"); b.prism(moff(p,.35),0,1.4,"lime2","lime2"); [corn(b,p,z,.8,.7,"trimw",.4) for z in (8.6,15.8)]; T0,L=on(b,p[0],p[1]); archbay(b,0,0,2.6,1.9,7.8,"bdo2"); archbay(b,0,0,2.6,10.2,15.2,"glsw"); b.T=T0
    b.box(5.0,6.6,16.6,17.6,"tealm","trimw",cx=s*10.6); bdome(b,s*10.6,0,2.9,17.4,3.6,n=12,k=6,drum=1.0,legs=False)
for y_ in (-3.4,3.4): tube(b,[(7.7*math.cos(t),y_,8.0+4.6*math.sin(t)) for t in np.linspace(0,math.pi,25)],.42,"trimw",7,False); tube(b,[(7.1*math.cos(t),y_*1.02,8.0+4.1*math.sin(t)) for t in np.linspace(0,math.pi,25)],.14,"cgold",5,False)
A=np.linspace(0,math.pi,21); [b.face([(7.7*math.cos(a),-3.4,8.2+4.6*math.sin(a)),(7.7*math.cos(a),3.4,8.2+4.6*math.sin(a)),(7.7*math.cos(c),3.4,8.2+4.6*math.sin(c)),(7.7*math.cos(c),-3.4,8.2+4.6*math.sin(c))],KW.choice(("bgl0","bgl1","bgl2","bdo2"))) for a,c in zip(A,A[1:])]; [tube(b,[(7.8*math.cos(a),-3.4,8.25+4.6*math.sin(a)),(7.8*math.cos(a),3.4,8.25+4.6*math.sin(a))],.09,"cgold",4,False) for a in A[::2]]
b.box(4.6,4.2,12.4,14.2,"lime1","trimw"); b.fine=True; ring(b,0,-.6,19.6,5.8,.44,"cgold",axis="y",n=56,m=8); ring(b,0,-.6,19.6,4.9,.13,"tealm",axis="y",n=56,m=5); [b.box(.34,.34,13.8,15.4,"cbrs","cbrs",cx=q,cy=-.6) for q in (-2.6,0,2.6)]; ball(b,.7,-.6,19.6,2.6,2.6,2.6,"moonp",22,14); [tube(b,[(5.8*math.cos(t),-.6,19.6+5.8*math.sin(t)),((7.6 if k%2==0 else 6.8)*math.cos(t),-.6,19.6+(7.6 if k%2==0 else 6.8)*math.sin(t))],[.26,.03],"cgold",5) for k,t in enumerate(np.arange(0,6.28,.3927))]
b.T=move(0,-.6,19.6,24,0,0); ring(b,0,0,0,7.0,.14,"cbrs",axis="y",n=56,m=5); b.T=None; ball(b,-5.9,-.6,22.9,.8,.8,.8,"bdo2",12,8); ball(b,5.0,-.6,16.4,.62,.62,.62,"cred2",10,7)
for q in np.arange(-6.3,6.4,1.8): b.box(.5,2.6,0,1.15,"cirn","cbrs",cx=q); ball(b,q,-1.5,1.4,.2,.2,.2,"cblue",6,4); ball(b,q,1.5,1.4,.2,.2,.2,"cblue",6,4)
b.fine=False; b.done("gate"); sgn("CELESTIAL PARK",200,80.1,13.0,1.05,180,"orb","cinzel",.2); solid+=[sbox(186.4,80,192.2,89),sbox(207.8,80,213.6,89)]
b=B()   # ticket windows on the plaza side, right in the two wings beside the gate
for s in (-1,1):
    for t in (24,33,42): x,y=pol(C0,43.6,s*t); nx_,ny_=(C0[0]-x)/43.6,-(C0[1]-y)/43.6; b.T=move(x,-y,0,math.degrees(math.atan2(nx_,-ny_))); b.box(2.8,.4,1.0,3.0,"glsw","glsw",cy=-.1); b.prism([(2.4*math.cos(a),1.9*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,11)],3.5,4.0,"teals","teals"); b.T=None
b.done("tickets")
# ── Starfield Grill Market: an open market hall in the same style, three roofs, smoke from the grills
x0,y0,x1,y1=MKT; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); mass(b,aff.translate(sbox(*MKT),-(x0+x1)/2,-(y0+y1)/2),7.0,bay=3.4)
for i in range(3):
    c=-w/2+w/6+i*w/3; b.gable(w/3-1.2,d-1,7.0,3.6,"teals" if i%2==0 else "teals2","trimw",c,0,axis="y",o=.35,th=.2); b.box(2.6,d*.66,9.4,10.9,"glsw","trimw",cx=c); b.gable(3.0,d*.66,10.9,1.2,"teals2","trimw",c,0,axis="y",o=.4,th=.15); T0,L=on(b,(c-w/6+.8,-d/2-.65),(c+w/6-.8,-d/2-.65)); archbay(b,0,0,3.4,7.2,9.9,"glsw"); b.T=T0
b.awning((-w/2+.6,-d/2-.4),(w/2-.6,-d/2-.4),4.3,2.4,.9,"umr","trimw"); [b.cyl(.5,8,12.2,"lime2","cbrs",cx=x,cy=y,n=10) for x,y in ((-6.2,6),(6.4,6.4))]; [ball(b,x+.5*k,y+.2*k,13+1.2*k,.7+.26*k,.7+.26*k,.6+.2*k,"smk",8,6) for x,y in ((-6.2,6),(6.4,6.4)) for k in range(4)]; [turret(b,s*(w/2-1.4),-d/2+1.4,7,1.7,2.6) for s in (-1,1)]; b.done("market"); signb(b,(x0+x1)/2,y1+1.2,19.5,"STARFIELD GRILL MARKET",5.0,.98,m="bdo1"); solid.append(sbox(x0-1,y0-1,x1+1,y1+2))
b=B(); T_=[(147,283),(152.4,286),(158,283),(163.6,286),(169.2,283),(174.8,286),(180.4,283),(186,286)]; [rtable(b,x,y) for x,y in T_]; b.done("mkt"); solid+=[Point(x,y).buffer(1.6) for x,y in T_]
b=B(); T2=[(114.6,115.4),(119.4,118.4),(134.4,118.4),(139.4,115.6),(281,113.6),(284.4,117.4),(257.6,117.6),(279.6,119)]; [rtable(b,x,y,"umr" if x<200 else "tealm") for x,y in T2]; b.done("tables"); solid+=[Point(x,y).buffer(1.6) for x,y in T2]
# ── restrooms
def pav(x0,y0,x1,y1,t,h=.9): w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); mass(b,aff.translate(sbox(x0,y0,x1,y1),-(x0+x1)/2,-(y0+y1)/2),5.6,bay=3.2); b.hip(w-1.6,d-1.6,5.8,2.6,"teals",o=.2,flat=.3); turret(b,0,0,7.6,1.4,1.6); b.done("pav"); signb(b,(x0+x1)/2,y1+.5,len(t)*h*.8+1.4,t,3.4,h,m="bdo1"); solid.append(sbox(x0-.9,y0-.9,x1+.9,y1+.9))
pav(*RR1,"RESTROOMS"); pav(*RR2,"RESTROOMS")
# ── the four round pavilions around the Orrery Fountain are in c_water. A few more along the loop
for x,y,r in ((52,232,3.3),(127,300-13.5,2.9),(228,285,3.2),(339,262,2.9),(232,140,3.2),(162,143,3.0),(56,150,2.9),(214+18,226+14,2.6)):
    if not paths.buffer(-.3).intersects(Point(x,y).buffer(r*.9)) and not any(s.intersects(Point(x,y).buffer(r)) for s in solid): pavil(x,y,r,3.2,0,False)
