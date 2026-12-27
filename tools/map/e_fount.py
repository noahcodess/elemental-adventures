# ═════════ the fountain: a big teal pool with green terrace seating all the way around, like the entrance photo
b=B(FX,FY); RT=[66.0,63.2,60.4,57.6,54.8]; ZT=[-.05,-.6,-1.15,-1.7,-2.25]; ZF=-2.35; STA=[math.radians(22.5+45*i) for i in range(8)]
def sector(r0,r1,a0,a1,z0,z1,side,top,n=10):
    A=[a0+(a1-a0)*i/n for i in range(n+1)]; P=lambda r,a,z:(r*math.cos(a),r*math.sin(a),z)
    for u,v in zip(A,A[1:]): b.face([P(r0,u,z1),P(r1,u,z1),P(r1,v,z1),P(r0,v,z1)],top); b.face([P(r0,v,z0),P(r0,u,z0),P(r0,u,z1),P(r0,v,z1)],side); b.face([P(r1,u,z0),P(r1,v,z0),P(r1,v,z1),P(r1,u,z1)],side)
    for a,s in ((a0,1),(a1,-1)): q=[P(r0,a,z0),P(r1,a,z0),P(r1,a,z1),P(r0,a,z1)]; b.face(q if s>0 else q[::-1],side)
for i in range(8):
    a0,a1=STA[i]+.052,STA[(i+1)%8]+(6.28318 if i==7 else 0)-.052
    for k in range(5):
        r1=RT[k]; r0=r1-2.8; z=ZT[k]; sector(r0+.85,r1,a0,a1,ZF-.4,z,"seatst","grs" if k%2 else "grs2",16); sector(r0,r0+.85,a0,a1,ZF-.4,z+.12,"seatst","seatst",16)
    a=STA[i]; c,s=math.cos(a),math.sin(a)
    for k in range(14):   # wide stone steps
        r=66-14*k/14; z=-.02-2.3*(k+.5)/14; w=3.3; b.T=move(r*c-.5*c,r*s-.5*s,0,math.degrees(a)); b.box(1.0,2*w,ZF-.4,z,"marbled","marble" if k%2 else "seatst")
    [ (b.box(.7,.7,ZF,z_,"marble","marble",cx=q-r+0,cy=sd*(w+.35)) ) for q,z_ in ((66.2,1.0),(52.8,-1.2)) for sd in (-1,1)]; b.T=None
    [ball(b,q*c-sd*(w+.35)*s,q*s+sd*(w+.35)*c,z_+.45,.42,.42,.42,"lamplit",9,6) for q,z_ in ((65.7,1.0),(52.3,-1.2)) for sd in (-1,1)]
b.T=None
b.cyl(52.2,ZF-.4,ZF+.05,"paver","paver",n=96) if False else None
def annul(r0,r1,z0,z1,m,t,n=112): sector(r0,r1,0,6.28318,z0,z1,m,t,n)
annul(45.6,48.8,ZF-.3,-1.85,"seatst","soil2"); annul(48.6,49.1,ZF-.3,-1.7,"marble","marble"); annul(43.6,45.6,ZF-.3,-1.45,"marble","marble"); b.cyl(43.7,ZF-.3,-1.85,"poold2","poold2",n=96)
for r,m_ in ((43.5,"poolt"),(38,"poolm2"),(30,"poold2")): b.cyl(r,-1.85,-1.84+.004*(44-r),m_,m_,n=96)
for i in sorted(range(16),key=lambda i:-(i%4!=0)-(i%2)):   # a compass star in lighter tile on the pool floor
    a=i*math.pi/8; L=27 if i%4==0 else (20 if i%2==0 else 12); w=2.6 if i%4==0 else 1.7; c,s=math.cos(a),math.sin(a); z=-1.76+.03*(2 if i%4==0 else 1 if i%2==0 else 0)+.0008*i; b.face([(0,0,z),(L*.22*c+w*s,L*.22*s-w*c,z),(L*c,L*s,z)],"poolt"); b.face([(0,0,z),(L*c,L*s,z),(L*.22*c-w*s,L*.22*s+w*c,z)],"glassv2")
for r in (13.5,28,39): ring(b,0,0,-1.72,r,.2,"marble",n=96,m=5)
# black iron fence with stone posts
for i in range(96):
    a=6.28318*i/96; near=min(abs(math.atan2(math.sin(a-s),math.cos(a-s))) for s in STA)
    x,y=49.5*math.cos(a),49.5*math.sin(a)
    if i%6==3: b.T=move(x,y,0,math.degrees(a)); b.box(.8,.8,ZF,-.85,"marble","seatst"); b.T=None
    b.T=move(49.5*math.cos(a+.0327),49.5*math.sin(a+.0327),0,math.degrees(a+.0327)+90); [b.box(3.24,.08,z,z+.1,"iron2","iron2") for z in (ZF+.3,ZF+1.15)]; [b.box(.08,.08,ZF+.1,ZF+1.3,"iron2","iron2",cx=-1.5+k*.33) for k in range(10)]; b.T=None
b.fine=True
# the water: rings of jets, two giant ones, and a crown in the middle
def plume(x,y,h,r=.34): Z0=-1.8; tube(b,[(x,y,Z0),(x,y,Z0+h*.55),(x,y,Z0+h*.88),(x,y,Z0+h)],[r*.75,r*.6,r*.42,r*.06],"jetw",7); [tube(b,[(x+r*.3*math.cos(a),y+r*.3*math.sin(a),Z0+h*.9),(x+(r*1.6+h*.03)*math.cos(a),y+(r*1.6+h*.03)*math.sin(a),Z0+h*.78),(x+(r*2.2+h*.05)*math.cos(a),y+(r*2.2+h*.05)*math.sin(a),Z0+h*.42)],[r*.2,r*.16,r*.05],"jetw",4,False) for a in np.arange(0,6.2,.9)]; b.cyl(r*2.3,-1.75,-1.7,"jetw","jetw",cx=x,cy=y,n=12)
[plume(39*math.cos(a),39*math.sin(a),2.6,.2) for a in np.arange(0,6.28,6.28318/40)]; [plume(28*math.cos(a),28*math.sin(a),5.2+3.4*(i%2),.3) for i,a in enumerate(np.arange(0.01,6.28,6.28318/20))]; [plume(13.5*math.cos(a),13.5*math.sin(a),9,.38) for a in np.arange(0.01,6.28,6.28318/10)]
plume(-20,4,23,.62); plume(20,4,23,.62); plume(0,0,17,.66)
for k in range(28): a=k*6.28318/28; tube(b,[((42.5-22*t)*math.cos(a),(42.5-22*t)*math.sin(a),-1.6+8.5*t*(1-t)*2) for t in np.linspace(0,1,12)],.09,"jetw",4,False)
b.done("fountain"); solid.append(Point(FX,FY).buffer(66.4)); 
FNT=Q=random.Random(8); FBED=[]
for i in range(1500):
    a,r=Q.uniform(0,6.283),Q.uniform(46,48.5); FBED.append((FX+r*math.cos(a),FY+r*math.sin(a),-1.85))
