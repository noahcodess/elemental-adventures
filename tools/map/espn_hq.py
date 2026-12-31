# ═════════ the ESPN headquarters and members' lounge: what goes on the ground (S frame)
_n9=len(STALLW); view9=unS(sbox(*G0)); lots_in(FS,[l for l in LOTSS if l.intersects(view9)],lambda x,y:y>355 and y<362 and x>-700,.5); frame(FS); jx=None; print("new spaces",[sum(unS(Point(q[0],q[1])).within((l[0] if isinstance(l,tuple) else l).buffer(1)) for q in STALLW[_n9:]) for l in LOTQ])
GWS=LineString([(-494,440),(-494,640)]); wQ=unary_union([l.buffer(2.3,cap_style=2 if len(l.coords)==2 else 1) for l in QW+[GWS]]).difference(unary_union([rdS.buffer(.4),lotUS.buffer(.4)])); lay(campQ,GRN,mow(6),rim=None); lay(wQ,STONE,grid(2.1,26),rim="#b9b1a4")
apr=QB.buffer(4.2).buffer(3).buffer(-3); crtQ=unary_union([QCOURT,apr]).intersection(campQ)
def pavQ(L,f): grid(2.2,24)(L,f); [dr(L,f,[(QX+u,QY+20),(QX+u,QY+66)],70,int(.8*G_.k)) for u in (-30,-15,15,30)]; [dr(L,f,[(QX-50,QY+v),(QX+50,QY+v)],70,int(.8*G_.k)) for v in (34,52)]
lay(crtQ,PLZ,pavQ,rim="#989187")
lay(QDECK,("#b59674","#c4a785","#d1b796"),grid(1.1,30),rim="#8d7355"); g.lay(QISL,("#6fa444","#86b956"),edge=.15,rim="#e0463f")
AMP=Point(QAMP).buffer(27,48).intersection(QV(-90,-26,18.5)); lay(AMP,("#6fa444","#86b956","#98c768"),None,rim="#d8d3c6"); stg=Point(QAMP).buffer(9,40).intersection(QV(-90,-26,17)); lay(stg,PLZ,grid(1.6,24),rim="#989187")
BEDQ=[cv((QX-88,QY+54),(QX-74,QY+50),(QX-60,QY+58),(QX-58,QY+68),(QX-74,QY+72),(QX-88,QY+68)),cv((QX+69,QY+60),(QX+76,QY+52),(QX+93,QY+56),(QX+96,QY+68),(QX+84,QY+74),(QX+71,QY+71)),cv((QX-66,QY-64),(QX-44,QY-58),(QX-22,QY-52),(QX-10,QY-40),(QX-20,QY-37),(QX-44,QY-50),(QX-64,QY-56)),cv((QX+66,QY-64),(QX+44,QY-58),(QX+22,QY-52),(QX+10,QY-40),(QX+20,QY-37),(QX+44,QY-50),(QX+64,QY-56)),cv((QX-43,QY+50),(QX-34,QY+40),(QX-27,QY+48),(QX-31,QY+60),(QX-41,QY+61)),cv((QX+43,QY+50),(QX+34,QY+40),(QX+27,QY+48),(QX+31,QY+60),(QX+41,QY+61))]
BEDQ=[q.buffer(0).difference(wQ.buffer(.8)) for q in BEDQ]; BEDQ=[max(getattr(q,"geoms",[q]),key=lambda z:z.area) for q in BEDQ]
for q in BEDQ: g.lay(q,("#5d4837","#6d5542"),edge=.2,rim="#e0463f")
[zebra(x_,y_,9.2,o_) for x_,y_,o_ in QXW]; arrow(QX-60,574,180); arrow(QX+62,578,0)
hdQ=unary_union([wQ,crtQ,QDECK,stg])
#@@@
begin(); solid=[QB.buffer(2)]; b=B(); FH_=3.7; Q9=random.Random(31); GTOPQ=[]
def ccw(P): P=[(x,-y) for x,y in list(P.exterior.coords)[:-1]]; a=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))); return P if a>0 else P[::-1]
def off(p,q,t,o,z): d=math.dist(p,q); ux,uy=(q[0]-p[0])/d,(q[1]-p[1])/d; return (p[0]+ux*t+uy*o,p[1]+uy*t-ux*o,z)
def wing(P,H,glow,blade=11.5):   # black panels, tall glass, thin red lines of light and the same red blades the stadium has
    P=ccw(P); n=round((H-1.4)/FH_)
    for p,q in zip(P,P[1:]+P[:1]):
        L=math.dist(p,q)
        if L<4: continue
        b.face([off(p,q,0,0,0),off(p,q,L,0,0),off(p,q,L,0,H),off(p,q,0,0,H)],"eblk"); m_=max(1,round(L/2.5)); w=L/m_
        for f in range(n):
            z=.35 if f==0 else f*FH_+.5; z1=(f+1)*FH_-.25; mt="wdk"
            for i in range(m_):
                if Q9.random()<.6: c=Q9.random(); mt=("wcream" if c<glow else "wtan" if c<glow+.12 else "glassc" if c<glow+.32 else "wdk" if c<.86 else "wblue") if f else ("warmin" if c<.6 else "glasslt")
                b.face([off(p,q,i*w+.14,.1,z),off(p,q,(i+1)*w-.14,.1,z),off(p,q,(i+1)*w-.14,.1,z1),off(p,q,i*w+.14,.1,z1)],mt)
            if f: b.face([off(p,q,0,.35,f*FH_-.1),off(p,q,L,.35,f*FH_-.1),off(p,q,L,.35,f*FH_+.3),off(p,q,0,.35,f*FH_+.3)],"ledr" if f==1 else "eblk2")
        k=max(1,round(L/blade))
        for i in range(k+1):
            t=min(L-.3,max(.3,L*i/k)); b.prism([off(p,q,t-.28,-.2,0)[:2],off(p,q,t-.28,1.5,0)[:2],off(p,q,t+.28,1.5,0)[:2],off(p,q,t+.28,-.2,0)[:2]],0,H+1.5,"ered","ered")
for k,(a_,H) in QA.items():
    P=QARM[k]; wing(P,H,.34 if k!="se" else .5); block(b,P,H-.05,H,"eblk","roofk"); block(b,P.buffer(.25).difference(P.buffer(-.55)),H-.2,H+1.0,"eblk","ledr")
    a=math.radians(a_); c,s=math.cos(a),math.sin(a); rp=lambda r,v:(QX+c*r-s*v,QY+s*r+c*v); quad=lambda r0,r1,v0,v1:PC([rp(r0,v0),rp(r1,v0),rp(r1,v1),rp(r0,v1)])
    if k in ("nw","ne"):   # offices: solar panels, skylights and machines
        for r in np.arange(27,76,6.1): block(b,quad(r,r+4.6,-10.2,-2.6),H+.4,H+.8,"eblk","pvn")
        for r in (30,42,54,66): block(b,quad(r,r+6,1.6,5.6),H,H+.8,"eblk2","glassb")
        for r in (28,40,52,64,73): x,y=rp(r,8.7); b.ac(x,-y,H,3.2,2.4,1.5)
    elif k=="sw":   # a roof garden for the people who work here
        block(b,quad(25,77,-10.4,10.4),H,H+.25,"conc","concd")
        for r in np.arange(27,75,12):
            for v0,v1 in ((-9.6,-2.2),(2.2,9.6)): block(b,quad(r,r+9.4,v0,v1),H+.2,H+.9,"conc","turf"); GTOPQ.append((k,r,r+9.4,v0,v1,H+.85))
    else:   # the members' roof terrace: a wood deck, a bar, couches and umbrellas, with the stadium right there
        block(b,quad(25,78,-10.8,10.8),H,H+.3,"conc","deckt"); block(b,quad(27,35,-8,8),H+.3,H+3.4,"eblk","eblk"); block(b,quad(25.6,37.6,-9.4,9.4),H+3.4,H+3.9,"ered","fred"); block(b,quad(35,35.6,-7,7),H+1.2,H+3.0,"warmin","warmin")
        for r in np.arange(42,76,7):
            for v in (-6.4,6.4): block(b,quad(r-1.9,r+1.9,v-1.9,v+1.9).difference(quad(r-1.1,r+1.9,v-1.1,v+1.1)),H+.3,H+1.0,"ered","fred"); GTOPQ.append(("um",*rp(r+.4,v),H+.3))
        [GTOPQ.append(("pl",*rp(r,v),H+.3)) for r in np.arange(38.5,78,7) for v in (-9.6,9.6)]; [GTOPQ.append(("tb",*rp(r,0),H+.3)) for r in np.arange(42,76,7)]
# the round glass lobby where the four wings meet
HD_=27.; b.cyl(20,0,HD_,"eblk","roofk",cx=QX,cy=-QY,n=64); m_=60
for f in range(7):
    z0,z1=f*FH_+.4,(f+1)*FH_-.2
    for i in range(m_): a0,a1=(i+.06)*2*math.pi/m_,(i+.94)*2*math.pi/m_; b.face([(QX+20.12*math.cos(a0),-QY+20.12*math.sin(a0),z0),(QX+20.12*math.cos(a1),-QY+20.12*math.sin(a1),z0),(QX+20.12*math.cos(a1),-QY+20.12*math.sin(a1),z1),(QX+20.12*math.cos(a0),-QY+20.12*math.sin(a0),z1)],("warmin" if f<2 else ("glasslt","glassc","wcream","glassc","glasslt","wblue")[Q9.randrange(6)]))
    ring(b,QX,-QY,(f+1)*FH_,20.3,.22,"ledr" if f in (1,6) else "eblk2",n=64,m=5)
ring(b,QX,-QY,HD_+.6,20.2,.7,"ledr",n=64,m=6); b.cyl(13.4,HD_,HD_+1.2,"eblk2","glassb",cx=QX,cy=-QY,n=48); ring(b,QX,-QY,HD_+1.3,13.4,.35,"ered",n=48,m=5); [stick(b,(QX,-QY,HD_+3.6),(QX+13.2*math.cos(a),-QY+13.2*math.sin(a),HD_+1.4),.22,"eblk",5) for a in np.arange(0,6.28,.5236)]
for i in range(48):   # the glass roof, a low cone of panes
    a0,a1=i*math.pi/24,(i+1)*math.pi/24; b.face([(QX+13.2*math.cos(a0),-QY+13.2*math.sin(a0),HD_+1.3),(QX+13.2*math.cos(a1),-QY+13.2*math.sin(a1),HD_+1.3),(QX,-QY,HD_+3.7)],"glasslt" if i%4<2 else "glassc")
# the big ESPN sign on the lobby, facing the drive
b.box(35,1.6,HD_-1.2,HD_+8.6,"eblk","eblk2",cx=QX,cy=-QY-20.8); [b.box(35.6,1.9,z,z+.6,"ledr","ledr",cx=QX,cy=-QY-20.8) for z in (HD_-1.5,HD_+8.4)]; [stick(b,(QX+u,-QY-19.8,HD_+6),(QX+u,-QY-12,HD_),.3,"eblk",5) for u in (-12,12)]
# the folded red canopy, the same family as the hotel's
cz=8.2; X0_,X1_=QX-25,QX+25; Yb,Yf=-(QY+19),-(QY+42); fold=[(X0_,Yb-4,cz+1),(QX-13,Yb,cz+2.8),(QX,Yb,cz+1.2),(QX+13,Yb,cz+2.8),(X1_,Yb-4,cz+1)]; fr=[(X0_+3,Yf+6,cz+1.6),(QX-12,Yf+2,cz-.4),(QX,Yf,cz+2.8),(QX+12,Yf+2,cz-.4),(X1_-3,Yf+6,cz+1.6)]
for i in range(4):
    A,C_,D_,E_=fr[i],fr[i+1],fold[i+1],fold[i]
    for tri,mt in (((A,C_,D_),("ered","ereddk","fcor","ered")[i]),((A,D_,E_),("fcor","ered","ereddk","fcor")[i])): b.face(tri,mt); b.face([(p[0],p[1],p[2]-.8) for p in tri][::-1],"ereddk")
    b.face([(A[0],A[1],A[2]-1),(C_[0],C_[1],C_[2]-1),C_,A],"ered"); tube(b,[(A[0],A[1]-.1,A[2]+.1),(C_[0],C_[1]-.1,C_[2]+.1)],.2,"ledr",5)
for x in (QX-15,QX+15): [stick(b,(x,Yf+4,0),(x+s*4,Yf+6,cz+.4),.6,"ered",6) for s in (-1,1)]
solid.append(sbox(QX-25,QY+18,QX+25,QY+43)); b.done("hq"); flatsign("hqb",QX,QY+21.75,34.4,HD_-.8,HD_+8.3,.6)
# grounds: the pool deck for members, the outdoor meeting steps with a screen, flags, the sign and the fountain in the loop
b=B(); block(b,QPOOL.buffer(1.1),-.1,.5,"conc","fwhite"); plate(b,QPOOL,.55,"pools"); plate(b,QPOOL.buffer(-1.6),.58,"poolm"); plate(b,QPOOL.buffer(-3.6),.6,"poolb"); solid.append(QPOOL.buffer(1.6))
for s in (-1,1):   # red and black cabanas along both sides
    for i,u in enumerate((64,71,78,85,92) if s<0 else (78,85,92)): x,y=QX+u,QY-.5+s*13.6; b.box(4.6,3.6,2.7,3.0,"ered" if i%2 else "eblk","fred" if i%2 else "eblk2",cx=x,cy=-y); [b.cyl(.12,0,2.7,"fwhite",cx=x+a_*2,cy=-y+c_*1.5,n=5) for a_ in (-1,1) for c_ in (-1,1)]; b.box(3.2,2,.2,.8,"fwhite","fwhite",cx=x,cy=-y); solid.append(sbox(x-2.6,y-2.2,x+2.6,y+2.2))
ax,ay=QAMP
for i,r in enumerate((11.5,14.5,17.5,20.5,23.5)): sg=Point(ax,ay).buffer(r+1.1,48).difference(Point(ax,ay).buffer(r,48)).intersection(QV(-90,-26,20)).intersection(sbox(ax-40,ay-40,ax-1,ay+40)); (block(b,sg,0,.5+.35*i,"conc","conc"),solid.append(sg.buffer(.4))) if not sg.is_empty else None
b.box(1.2,13,1.2,8.6,"eblk","eblk2",cx=QX-29,cy=-QY); [b.cyl(.3,0,1.4,"eblk",cx=QX-29,cy=-QY+u,n=7) for u in (-4,4)]; solid.append(sbox(QX-31,QY-7,QX-28,QY+7))
sx_,sy_,w,h=QX+54,0,22,8.4
sy_=QY+66; b.prism([(sx_-w/2-1.4,-sy_-1.3),(sx_+w/2+1.4,-sy_-1.3),(sx_+w/2+1.4,-sy_+1.3),(sx_-w/2-1.4,-sy_+1.3)],0,.8,"conc","conc"); b.box(w,1.4,.8,h+.8,"eblk","eblk",cx=sx_,cy=-sy_); b.box(w+.3,1.7,.8,1.1,"ledr","ledr",cx=sx_,cy=-sy_); solid.append(sbox(sx_-w/2-2,sy_-3,sx_+w/2+2,sy_+4)); flatsign("hqr",sx_,sy_+.75,w-.6,1.2,h+.6,.5)
FX_,FY_=QX,QY+86.5-8; FY_=QISL.centroid.y; b.cyl(7.4,0,1,"conc","fwhite",cx=QX,cy=-FY_,n=44); b.cyl(6.7,1,1.05,"pool","pool",cx=QX,cy=-FY_,n=44); ring(b,QX,-FY_,1.02,7.4,.2,"ledr",n=44,m=5)
for i,(rr_,t1,t2) in enumerate(((5.2,62,20),(4.3,-58,70),(3.4,20,-60))): b.T=move(QX,-FY_,6.4,t1,t2); ring(b,0,0,0,rr_,.42,"ered" if i%2 else "ledr","z",44,7); b.T=None
b.cyl(.5,1,3,"eblk",cx=QX,cy=-FY_,n=10); [tube(b,[(QX+(6.2-2.6*k/6)*math.cos(a),-FY_+(6.2-2.6*k/6)*math.sin(a),1.1+2.6*math.sin(k/6*3.1416)) for k in range(7)],.12,"sprayw",4,False) for a in np.arange(0,6.28,.42)]; solid.append(Point(QX,FY_).buffer(8))
for i in range(6): x,y=QX-88+i*3.6,QY+76.4; b.cyl(.14,0,9.4,"fwhite",cx=x,cy=-y,n=5); b.box(2.4,.08,6.8,9.2,"ered" if i%2 else "eblk","ered",cx=x+1.3,cy=-y); solid.append(Point(x,y).buffer(.7))
planters([(QX-22,QY+58,2.1),(QX+22,QY+58,2.1),(QX-12,QY+62.5,1.9),(QX+12,QY+62.5,1.9),(QX+94,QY-26,2.0),(QX+94,QY+26,2.0),(QX+94,QY-13,1.9),(QX+94,QY+13,1.9)],b,solid); b.done("hq grounds")
for a_,nm in ((30,"hqm"),(150,"hq")):   # a name on the wall of each front wing
    a=math.radians(a_); c,s=math.cos(a),math.sin(a); P=[(QX+c*r-s*v,-(QY+s*r+c*v)) for r,v in (((35,14.2),(67,14.2)) if a_<90 else ((67,-14.2),(35,-14.2)))]; decal(nm,[(*P[0],8.2),(*P[1],8.2),(*P[1],16.2),(*P[0],16.2)],.5)
decal("board",[(QX-29.7,-QY+6.2,1.6),(QX-29.7,-QY-6.2,1.6),(QX-29.7,-QY-6.2,8.3),(QX-29.7,-QY+6.2,8.3)],.5)
ground(FS,solid,hdQ); F_,LL,STR,TRI=PARKG[0]; parkplant(LL,STR,TRI)
for it in GTOPQ:
    if it[0]=="um": put(UM[int(abs(it[1]))%2],it[1],it[2],1.0,0,it[3])
    elif it[0]=="pl": put(R.choice(SHR),it[1],it[2],1.0,it[1],it[3],ix=1)
    elif it[0]=="tb": put(UM[1],it[1],it[2],.8,0,it[3])
    else:
        k,r0,r1,v0,v1,z=it; a=math.radians(QA[k][0]); c,s=math.cos(a),math.sin(a)
        for _ in range(26): r,v=R.uniform(r0+.8,r1-.8),R.uniform(v0+.8,v1-.8); put(R.choice(SHR+FLW[0]+FLW[1]),QX+c*r-s*v,QY+s*r+c*v,R.uniform(.6,.85),r,z,ix=1)
        r,v=(r0+r1)/2,(v0+v1)/2; put(TR[int(r)%5],QX+c*r-s*v,QY+s*r+c*v,.62,r,z,ix=1)
for i,q in enumerate(BEDQ): bedfill(q,i,n=int(q.area*9)); [put(PM[j%5],p.x,p.y,1.0,j,0,ix=1) for j in range(3) for p in [LineString([(q.bounds[0]+4,q.centroid.y),(q.bounds[2]-4,q.centroid.y)]).interpolate((j+.5)/3,normalized=True)] if q.buffer(-2).contains(p)]
e=LineString(QISL.buffer(-1).exterior.coords); row(e,0,1.5,FLW[0]+FLW[1]+SHR,.8,1.2,1,.4); row(LineString(QISL.buffer(-3).exterior.coords),0,8,PM,.8,4,2,.8)
row(LineString(QB.buffer(5.6).exterior.coords),0,1.6,SHR+FLW[0],.9,1.2,1,.5); row(LineString(QB.buffer(8.4).exterior.coords),0,9.5,PM,.95,5,3,1.0)
e=LineString(campQ.buffer(-1.6).exterior.coords); row(e,0,1.5,SHR,1.0,1.2,1,.5); row(LineString(campQ.buffer(-4.4).exterior.coords),0,9.6,PM,1.02,5,3,1.0)
[(row(l,s*3.4,1.5,FLW[0]+FLW[1]+SHR,.8,1.2,1,.5),row(l,s*4.8,9.5,PM,.95,4,2,.8)) for l in QW[:7] for s in (-1,1)]
[row(LineString([(-938,y),(-842,y)]),s*3.4,1.5,FLW[0]+SHR,.8,1.2,1,.5) for y in (388.6,484.1) for s in (-1,1)]; [row(LineString([(-494,441),(-494,543)]),s*3.4,1.5,FLW[0]+SHR,.8,1.2,1,.5) for s in (-1,1)]
for _ in range(1500):
    x,y=R.uniform(-822,-628),R.uniform(402,570); w=Point(x,y)
    if campQ.buffer(-3).contains(w) and can(x,y,2.2,3.6) and far(x,y,7.2) and not AMP.buffer(1).contains(w) and not sbox(QX+36,QY+56,QX+70,QY+92).contains(w): add(TR if R.random()<.5 else PM,x,y,R.uniform(.8,1.05),6.6)
for _ in range(900):
    x,y=R.uniform(-822,-628),R.uniform(402,570)
    if campQ.buffer(-2).contains(Point(x,y)) and can(x,y,1,1.6) and far(x,y,2.2) and not sbox(QX+41,QY+64,QX+67,QY+72).contains(Point(x,y)) and not AMP.contains(Point(x,y)) and R.random()<.45: rem(x,y,1.5); put(R.choice(SHR+FLW[R.randrange(3)]),x,y,R.uniform(.7,.95),x,ix=1)
b=B(); LP=[]; [lamp(b,q.interpolate(t).x,q.interpolate(t).y) for l in QW for q in (par(l,2.2),) for t in np.arange(5,q.length,17)]; b.done("lamps")
Q8=random.Random(8); b=B(); hp=prep(hdQ.difference(unary_union(solid)).buffer(-.6))
for _ in range(900):
    x,y=Q8.uniform(-940,-505),Q8.uniform(385,570)
    if hp.contains(Point(x,y)): b.cyl(.22,0,1.15,Q8.choice(("blue","red","white","yellow","navy","ered","teal")),cx=x,cy=-y,n=6); ball(b,x,-y,1.36,.19,.19,.22,Q8.choice(("peach","woodd","sandy")),6,4)
b.done("hq people"); solS=list(solid); finish(FS); print("headquarters",round(time.process_time()),len(bpy.data.objects))
