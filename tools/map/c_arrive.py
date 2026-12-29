# ═════════ getting here: security, the bus loop, rideshare, the parking lot, the long garden walk, and the small gate by the water taxis
AQ=random.Random(31)
def sail(b,x0,x1,y0,y1,z=5.6,rise=2.6,lift=1.8,n=14,m=5):   # a wide curved roof of teal metal on white posts, a little higher at one end, in plan numbers
    P_=lambda i,j:(x0+(x1-x0)*i/n,-(y0+(y1-y0)*j/m+1.6*math.sin(math.pi*i/n)*(1 if y0<30 else -1)),z+rise*math.sin(math.pi*(.12+.76*j/m))+lift*i/n)
    for i in range(n):
        for j in range(m): b.face([P_(i,j),P_(i,j+1),P_(i+1,j+1),P_(i+1,j)],"teals" if i%2 else "teals2")
        tube(b,[tuple(Vector(P_(i,j))+Vector((0,0,.08))) for j in range(m+1)],.09,"trimw",4,False)
    for i in (0,n): tube(b,[P_(i,j) for j in range(m+1)],.24,"trimw",6)
    for j in (0,m): tube(b,[P_(i,j) for i in range(n+1)],.2,"cgold",6)
    for i in (1,5,9,13):
        for j in (0,m): p=P_(i,j); b.cyl(.24,0,p[2],"trimw","trimw",cx=p[0],cy=p[1],n=8)
    for j in (0,m): p=P_(n,j); b.cyl(.3,0,p[2]+2.2,"trimw","trimw",cx=p[0],cy=p[1],n=10); ball(b,p[0],p[1],p[2]+2.8,.6,.6,.6,"orb",10,7)
b=B(); sail(b,134,163,13.6,30.2); sail(b,134,163,35.8,51.0)
for y in list(np.arange(15.6,30,2.9))+list(np.arange(37.4,50.6,2.9)): b.box(3.4,.9,.2,1.0,"cirn","metal",cx=149,cy=-y); [b.box(.2,1.7,0,2.2,"cwhi","cwhi",cx=153,cy=-y-1.45)]
b.done("security"); solid+=[sbox(147,14,154,30),sbox(147,36,154,51)]
# buses: a long curved shelter along the outside of the loop, and one bus at every stop
b=B()
for x in (34,54,74):
    for q in (-1,1): b.cyl(.16,0,3.6,"trimw",cx=x+q*6.4,cy=-61.6,n=7)
    P_=[(x-7.6+15.2*i/10,-(62.4+1.2*math.sin(math.pi*i/10)*0)) for i in range(11)]
    for i in range(10): u,v=P_[i],P_[i+1]; q=lambda p,t,d:(p[0],p[1]+d,3.6+.9*math.sin(math.pi*t)); b.face([q(u,i/10,-2.6),q(v,(i+1)/10,-2.6),q(v,(i+1)/10,2.4),q(u,i/10,2.4)],"teals" if i%2 else "teals2")
    tube(b,[(p[0],p[1]-2.6,3.6+.9*math.sin(math.pi*i/10)) for i,p in enumerate(P_)],.14,"cgold",5); [cbench(b,x+q,60.8,0,2.6) for q in (-3.6,0,3.6)]; b.box(.9,.2,.4,2.6,"tealm","tealm",cx=x+7,cy=-65.4)
b.done("busstop"); solid+=[sbox(x-7,59.6,x+7,63) for x in (34,54,74)]
for t,c in ((236,"teal"),(262,"navy"),(292,"teal"),(20,"white")): a=math.radians(t); r1,r2=31.4,20.8; bus(BL[0]+r1*math.cos(a),BL[1]+r2*math.sin(a),-math.degrees(math.atan2(r2*math.cos(a),-r1*math.sin(a))),c)
bus(-62,117.4,180,"navy"); signb(b,54,57.4,8.6,"BUSES",3.0,.0001) if 0 else None
# rideshare: a glass canopy along the curb
b=B(); [b.cyl(.16,0,3.8,"trimw",cx=x,cy=-1.4,n=7) for x in np.arange(54,95,5.7)]
for i in range(14): x=52.4+i*3.1; b.face([(x,4.6,4.5),(x+3.1,4.6,4.5),(x+3.1,-.4,3.8),(x,-.4,3.8)][::-1],("bgl0","bgl1","bgl2")[i%3]); tube(b,[(x,4.6,4.55),(x,-.4,3.85)],.08,"trimw",4,False)
[b.box(44,.3,z,z+.4,"tealm","trimw",cx=74.1,cy=y) for y,z in ((4.6,4.2),(-.4,3.5))]; [cbench(b,x,1.2,0,2.6) for x in (58,66,74,82,90)]; b.done("ride"); solid.append(sbox(53,-1,96,2.4))
CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
for x in (54,61.5,70,79.5,88): put(AQ.choice(CR),x,-7.0,1,math.pi/2)
for x,y,r in ((66,-11.4,math.pi/2),(104,-30,0),(40.6,-36,math.pi),(-128,117.6,math.pi/2*-1),(-84,122.6,math.pi/2),(-10,117.4,-math.pi/2),(-46.2,104,0),(-133,34,0)): put(AQ.choice(CR),x,y,1,r)
for x,y,bl in STALL:
    if AQ.random()<(.4 if bl else .72): put(AQ.choice(CR),x,y,1,0 if AQ.random()<.5 else math.pi)
b=B()   # tall lights in the lot
for y in (-28,-10.4,7.2,52,69.6,87.2):
    for x in [q-d_ for d_ in ((0,)+SH if LOTS else (0,)) for q in (-104,-76,-48)]: b.cyl(.16,0,8.4,"cirn",cx=x,cy=-y,n=6); [b.box(1.5,.36,8.3,8.6,"cirn","cirn",cx=x+s*.9,cy=-y) for s in (-1,1)]
b.done("lights")
# the long walk: lamps in pairs, benches, and tall banner poles every few steps
b=B()
for i,x in enumerate(list(np.arange(-122,130,12))+([x-d_ for d_ in SH for x in np.arange(-122,-16,12)] if LOTS else [])):
    w_=5.6 if x<-10 else 8.8; yc=30 if x<-10 else 30+4*(x+12)/178
    for s in (-1,1):
        p=Point(x,yc+s*w_)
        if paths.buffer(-.2).contains(p) or rd.contains(p) or lots.contains(p): continue
        mlamp(p.x,p.y,0,4.8)
        if x>-10 and i%2==0 and not paths.contains(Point(x+6,yc+s*w_)): cbench(b,x+6,yc+s*(w_+.2),0 if s<0 else 180,2.6); solid.append(Point(x+6,yc+s*(w_+.2)).buffer(1.3))
for i,x in enumerate((-2.5+14.5,43.5,76.5,109.5)):
    for s in (-1,1): y=30+4*(x+12)/178+s*6.9; b.cyl(.11,0,8.2,"trimw",cx=x,cy=-y,n=6); ball(b,x,-y,8.5,.3,.3,.3,"cgold",8,6); b.box(1.5,.08,3.6,7.8,("bdo1","tealm","cviole","bdo1")[i],None,cx=x+.9,cy=-y); star3(b,x+.9,-y-.08,6.4,.5,.06)
b.done("walk")
for x in np.arange(-430 if LOTS else -150,16,14): mlamp(x,108.0,0,4.4) if not rd.buffer(1.4).contains(Point(x,108)) and not lots.buffer(1).contains(Point(x,108)) else None
# ── the water taxi gate: a small domed ticket booth and three lanes, with a railing so nobody slips around it
b=B(200,TGY); 
for s in (-1,1): b.box(1.7,2.6,0,5.4,"lime1","trimw",cx=s*6.9); b.box(2.1,3.0,5.4,5.9,"tealm","trimw",cx=s*6.9); ball(b,s*6.9,0,6.7,.75,.75,.75,"orb",12,8)
tube(b,[(6.2*math.cos(t),0,4.9+2.8*math.sin(t)) for t in np.linspace(0,math.pi,21)],.3,"cgold",7,False); [b.face([(6.2*math.cos(a),-1.6,4.9+2.6*math.sin(a)),(6.2*math.cos(a),1.6,4.9+2.6*math.sin(a)),(6.2*math.cos(c),1.6,4.9+2.6*math.sin(c)),(6.2*math.cos(c),-1.6,4.9+2.6*math.sin(c))],AQ.choice(("bgl0","bgl1","bgl2"))) for a,c in zip(np.linspace(0,math.pi,15),np.linspace(0,math.pi,15)[1:])]
[(b.box(.45,2.2,0,1.1,"cirn","cbrs",cx=q),ball(b,q,-1.3,1.35,.18,.18,.18,"cblue",6,4)) for q in (-4.6,-2.3,0,2.3,4.6)]; b.done("tgate"); solid+=[sbox(191.6,TGY-1.6,194.4,TGY+1.6),sbox(205.6,TGY-1.6,208.4,TGY+1.6)]
b=B(214.6,TGY); b.cyl(3.4,0,3.6,"lime1","trimw",n=8); [b.face([(3.2*math.cos(a-.26),3.2*math.sin(a-.26),1.2),(3.2*math.cos(a+.26),3.2*math.sin(a+.26),1.2),(3.2*math.cos(a+.26),3.2*math.sin(a+.26),2.9),(3.2*math.cos(a-.26),3.2*math.sin(a-.26),2.9)],"glsw") for a in np.arange(.3927,6.4,.7854)]; b.cyl(4.4,3.6,4.0,"tealm","trimw",n=24); bdome(b,0,0,3.3,3.9,2.9,n=12,k=6,drum=.7,legs=False); b.done("tbooth"); solid.append(Point(214.6,TGY).buffer(4)); signb(b,214.6,TGY+4.5,6.4,"TICKETS",3.0,.0001) if 0 else sgn("TICKETS",214.6,TGY+3.6,3.02,.62,0,"cgold","cinzel",.1)
b=B()
for xa,xb in ((165.4,191.4),(218.4,234.2)):
    X_=np.arange(xa,xb+.1,2.2); [b.box(.5,.5,0,1.9,"trimw","cgold",cx=x,cy=-TGY) if k%3==0 else b.cyl(.06,0,1.5,"cirn",cx=x,cy=-TGY,n=5) for k,x in enumerate(X_)]; [tube(b,[(X_[0],-TGY,z),(X_[-1],-TGY,z)],.06,m,5) for z,m in ((1.5,"cgold"),(.4,"cirn"))]; [b.cyl(.035,.3,1.5,"cirn",cx=x,cy=-TGY,n=4) for x in np.arange(xa,xb,.55)]
for x in (165.4,234.2): Y_=np.arange(TGY,356,2.2); [b.cyl(.06,0,1.5,"cirn",cx=x,cy=-y,n=5) for y in Y_]; tube(b,[(x,-Y_[0],1.5),(x,-Y_[-1],1.5)],.06,"cgold",5)
b.done("tfence")
# ── the landing: only boats and river water out here
b=B(200,348); 
for x in (-20,0,20): b.box(3.4,18,WL-.2,.12,"wood","deck",cx=x,cy=-18); [b.cyl(.2,WL-1,1.0,"woodd","cgold",cx=x+s*1.8,cy=-y,n=7) for s in (-1,1) for y in (11,17,23,26.6)]; b.cyl(.09,0,3.6,"cirn",cx=x,cy=-26.6,n=6); ball(b,x,-26.6,4.0,.42,.42,.42,"orb",9,6)
b.box(63,2.6,WL,.14,"lime2","trimw",cy=-9.4)
for s in (-1,1): [b.cyl(.15,0,3.6,"trimw",cx=s*19+dx,cy=dy,n=7) for dx in (-7,7) for dy in (-2,2.4)]; vault(b,17,6.4,3.6,1.7,"teals","trimw",s*19,.2,axis="x",n=10,over=.3); [cbench(b,s*19+q,-.6,0,2.6) for q in (-4.4,0,4.4)]
b.done("dock"); signb(b,200,358.4,13,"WATER TAXI",2.6,1.05,m="bdo1"); solid+=[sbox(173,345,189,351),sbox(211,345,227,351)]; [boat(200+x,370+y,90,.78,c_,t_,z=WL) for x,y,c_,t_ in ((-25.2,0,"white","navy"),(-14.8,1,"white","teal"),(5.2,.6,"white","navy"),(25.2,0,"white","orange"))]; boat(60,392,4,1.05,"white","teal",z=WL); boat(300,388,184,1.05,"white","red",z=WL)
if HOTEL: pass
else:
  # ── the arch where the path to the hotel begins. The hotel has its own ticket scan inside, so there is no booth here
  b=B(334.6,106.4,62); [(b.box(1.9,1.9,0,5.4,"lime1","trimw",cx=s*5.8),b.box(2.4,2.4,5.4,5.9,"tealm","trimw",cx=s*5.8),ball(b,s*5.8,0,6.7,.8,.8,.8,"orb",12,8)) for s in (-1,1)]; tube(b,[(5.4*math.cos(t),0,5.0+3.4*math.sin(t)) for t in np.linspace(0,math.pi,21)],.3,"cgold",7,False); star3(b,0,0,8.9,1.0,.25); b.done("hgate"); solid+=[Point(334.6+s*5.8*math.cos(math.radians(62)),106.4-s*5.8*math.sin(math.radians(62))).buffer(1.6) for s in (-1,1)]
