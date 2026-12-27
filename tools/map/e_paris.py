# ═════════ 1940s Paris: whole blocks of blue-gray roofs around streets that meet at a red-tent crossing, with the tower rising behind the houses
M("glowp","#7a4fd0",.4,.1,1,0,emit=.9); PR_=random.Random(31); PQ=[]
def sub(l,a,b_,n=24): return LineString([l.interpolate(a+(b_-a)*i/n) for i in range(n+1)])
def away(l,cx,cy):   # which side of the line is away from a point
    m=l.interpolate(.5,normalized=True); q=l.interpolate(.52,normalized=True); dx,dy=q.x-m.x,q.y-m.y; s=(m.x-dy*4-cx)**2+(m.y+dx*4-cy)**2-((m.x+dy*4-cx)**2+(m.y-dx*4-cy)**2); return -1 if s>0 else 1
def rowp(l,depth,refx,refy,flip=1,**k):
    b=B(); s=away(l,refx,refy)*flip; r=paris(b,l,depth,s,PR_,**k); b.done("paris"); PQ.extend(r); solid.extend(r); return r
SKY_=[]
def block_(q,H,mh=3.4,m="zinc1",wall="pary",seed=0,stacks=True,sky=True,rows=0):   # the big attached roofs behind a street: one ribbed edge, a flat zinc top, rows of chimneys
    QQ=random.Random(seed+int(q.centroid.x*3)); 
    for z in getattr(q,"geoms",[q]):
        if z.area<20: continue
        p=[(x,-y) for x,y in list(z.exterior.coords)[:-1]]; p=p if PC(p).exterior.is_ccw else p[::-1]; b=B(); b.prism(p,0,H,wall,"zincd"); corn(b,p,H-.4,.7,.5,"parw"); i=moff(p,-2.0); n=len(p)
        for k in range(n): j=(k+1)%n; b.face([(*p[k],H+.3),(*p[j],H+.3),(*i[j],H+mh),(*i[k],H+mh)],"zincf" if k%2==0 else m)
        b.face([(*c,H+mh) for c in i],m); b.rim(i,H+mh-.1,.4,.35,"zincf"); PI_=PC(i).buffer(0); x0,y0,x1,y1=PI_.bounds; zt=H+mh; pi_=prep(PI_.buffer(-1.6))
        with Fine(b):
            for x in np.arange(x0+1.2,x1,1.5):   # standing seams across the zinc
                s=LineString([(x,y0-1),(x,y1+1)]).intersection(PI_); [b.box(.1,abs(t.bounds[3]-t.bounds[1]),zt,zt+.09,"zincf","zincf",cx=x,cy=(t.bounds[1]+t.bounds[3])/2) for t in getattr(s,"geoms",[s]) if t.geom_type=="LineString" and t.length>.5]
        if stacks:
            for x in np.arange(x0+4,x1-2,9.2):
                for y in np.arange(y0+3.4,y1-1,8.6):
                    if pi_.contains(Point(x,y)) and QQ.random()<.72: L_=QQ.uniform(2.6,3.8); b.box(.95,L_,zt,zt+2.5,"pary" if QQ.random()<.6 else "bk4","parw",cx=x,cy=y); [b.cyl(.2,zt+2.5,zt+3.1,"pots",cx=x,cy=y-L_/2+.45+j*(L_-.9)/3,n=7,r1=.15) for j in range(4)]
        if sky:
            for _ in range(int(z.area/170)+1):
                x,y=QQ.uniform(x0+3,x1-3),QQ.uniform(y0+3,y1-3)
                if pi_.contains(Point(x+2.4,y).buffer(2)) and all(abs(x-u)>4 or abs(y-v)>5 for u,v in SKY_) and min(abs((x+2.4-x0-4)%9.2),9.2-abs((x+2.4-x0-4)%9.2))>2.2: SKY_.append((x,y)); b.box(2.4,3.2,zt,zt+.5,"iron2","glassv2",cx=x+2.4,cy=y)
        if rows:   # windows on the side that faces the camera
            for k in range(n):
                a,c=p[k],p[(k+1)%n]
                if c[0]-a[0]>4 and abs(c[1]-a[1])<abs(c[0]-a[0]): b.wins(p,1.0,H-.8,rows,3.0,"whglass","parw",.4,.6,only=(k,))
        b.done("block"); solid.append(z.buffer(.6)); PQ.append(z)
N_=lambda y,x0,x1:LineString([(x1,y),(x0,y)])
# the tower row: two tall houses on each side, and the low brasserie in the middle that you walk through to the garden
rowp(LineString([(504.6,337.4),(476,337.4)]),12.4,490,350,h=(12.4,14),uw=(13,15)); rowp(LineString([(575.6,339.4),(533.4,337.4)]),12.4,550,352,h=(12.2,14.2),uw=(12,15))
block_(PC([(476,325.4),(503.4,325.4),(503.4,312),(492,306),(480,306),(476,310)]),11.6); block_(PC([(535.4,325.6),(575.4,327),(575.4,306),(566,303),(548,309),(535.4,317)]),11.4,seed=3)
# the west end closes the street, with the dark stone arch that leads to Eldermore
rowp(sc((470,334),(469.4,345),(471,357)),9.5,485,346,h=(11.5,13.4),uw=(9,12)); 
# south side of the street, a floor lower so you can look down on the street, and big roofs behind it
rowp(sc((576.6,361.6),(560,358.4),(546,357.2),(520,356.8),(486.4,356.8)),11,530,340,h=(8.0,9.0),uw=(9,13),floors=1,mh=3.4,rearw=False); block_(PC([(486.4,367.4),(546,367.8),(560,369),(577.4,372.4),(577.4,392),(560,396),(486.4,392)]),8.6,3.0,seed=5,rows=2)
# the corner between the circus and the main walkway: Café Montmartre and its neighbors
rowp(sc((647.0,353.0),(646.2,338),(640.4,321.5)),10.5,665,340,h=(12.6,14.4),uw=(9,12)); rowp(LineString([(646.6,354.4),(627,353.6)]),11,636,366,h=(12,13.6),uw=(8.5,11)); block_(PC([(626.6,343),(636.4,343),(634.4,323),(626.6,323)]),11.2,seed=8)
# beside Flyin' Through Europe, along the walkway
rowp(sc((648.6,374.6),(648.2,392),(648.4,410),(650.6,426)),8.4,665,400,h=(10.6,12.4),uw=(9,12))
# the hall behind the circus tent, and the houses that hold the tent between them
rowp(sc((629.6,309.4),(616,302.2),(601,295),(587,286.8)),8.2,615,280,h=(7.6,8.8),floors=2,mh=3.0,uw=(9,12),shops=False); block_(PC([(585.4,293),(600,302),(616,309.6),(628,315.6),(628,324),(585.4,324)]),9.6,3.0,seed=11); rowp(LineString([(586.4,331),(582.8,331)]),12,584,345,h=(11,12),uw=(4,8)); rowp(LineString([(626.4,332),(622.2,332)]),12,624,345,h=(11,12),uw=(4,8))
# ── Flyin' Through Europe, turned around: the grand front now opens onto the crossing
def turned(fn,cx,cy,ang,s=1.0,dx=0,dy=0):
    n0=set(bpy.data.objects); keep=list(solid); exec(open(fn).read(),globals()); solid[:]=keep; M4=Matrix.Translation((cx+dx,-(cy+dy),0))@Matrix.Rotation(math.radians(ang),4,"Z")@Matrix.Scale(s,4)@Matrix.Translation((-cx,cy,0))
    for o in set(bpy.data.objects)-n0: o.matrix_basis=M4@o.matrix_basis
fx0,fy0,fx1,fy1=FLY.bounds; FC=((fx0+fx1)/2,(fy0+fy1)/2); turned("e_paris_fly.py",*FC,180); solid+=[FLY.buffer(1.5),sbox(FC[0]-7,fy0-6,FC[0]+7,fy0)]; PQ.append(FLY)
# ── the tower
exec(open("e_paris_tow.py").read()); solid=[q for q in solid if not q.equals(sbox(EIF[0]-14,EIF[1]-14,EIF[0]+14,EIF[1]+13))]+[sbox(EIF[0]+sx*9.4-3.6,EIF[1]+sy*9.4-3.6,EIF[0]+sx*9.4+3.6,EIF[1]+sy*9.4+3.6) for sx in (-1,1) for sy in (-1,1)]
# La Tour Brasserie: one low floor with a glass roof and a lit arch through the middle
x0,y0,x1,y1=LOW_.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2)
for s in (-1,1):
    cx=s*(3.6+(w/2-3.6)/2); ww_=w/2-3.6; r=b.rect(ww_,d,cx,0); b.prism(r,0,5.0,"par1","zincd"); b.box(ww_,.5,.2,4.1,"sgrn","sgrn",cx=cx,cy=-d/2-.1); [b.box(1.9,.1,.8,3.3,"winlit","winlit",cx=cx-ww_/2+ww_/4*(j+.5),cy=-d/2-.4) for j in range(4)]; b.awning((cx-ww_/2+.3,-d/2-.4),(cx+ww_/2-.3,-d/2-.4),4.0,2.3,.9,"aw0","sgld")
b.box(1.2,d,0,5.4,"parw","parw",cx=-3.4); b.box(1.2,d,0,5.4,"parw","parw",cx=3.4); r=b.rect(w,d); b.prism(r,5.0,6.2,"par1","zincd"); corn(b,r,5.8,.7,.6,"parw"); q=b.rect(w-3.6,d-3.2); [b.face([(*r[i],6.5),(*r[(i+1)%4],6.5),(*q[(i+1)%4],9.6),(*q[i],9.6)],"zinc0") for i in range(4)]; b.face([(*p,9.6) for p in q],"zinc2"); b.rim(q,9.6,.3,.6,"iron2"); vault(b,w-8,3.4,9.6,1.5,"glassv","glassv2",axis="x",n=10,over=.1,ribs="zincf",every=2)
b.face([(-2.7*math.cos(t),-d/2-.12,2.6+2.7*math.sin(t)) for t in np.linspace(0,math.pi,15)][::-1]+[(2.7,-d/2-.12,.1),(-2.7,-d/2-.12,.1)][::1],"sblk") if False else None
[(b.box(1.6,2,7.0,9.0,"parw","zincf",cx=x,cy=-d/2+1.4),win(b,x,-d/2+.4,7.2,1,1.5,"winlit","parw",0,False,None,False)) for x in (-11,-7.6,7.6,11)]; b.box(15,.4,6.4,8.2,"sgrn","sgrn",cy=-d/2-.5); b.box(15.4,.5,8.1,8.35,"gold2","gold2",cy=-d/2-.5); b.done("brasserie"); letter("LA TOUR BRASSERIE",(x0+x1)/2,-y1-.78,6.72,1.16,0,"sgld",d=.18); solid+=[sbox(x0-.6,y0-.6,516,y1+1.6),sbox(522,y0-.6,x1+.6,y1+1.6)]; PQ.append(LOW_)
# ── Le Cirque Fantastique: built once on its old spot, then set in front of its hall and turned to face the crossing
CIRN=CIR; CIR=(562,304,21.5); cn0=(CIRN[0]-562,CIRN[1]-304); turned("e_paris_cir.py",562,304,14,.86,*cn0); CIR=CIRN; [setattr(o,"matrix_basis",Matrix.Translation((-7.3,0,0))@o.matrix_basis) for o in bpy.data.objects if o.name.startswith("marquee") or (o.type=="FONT" and o.data.body.startswith("LE CIRQUE"))]; solid+=[Point(CIR[:2]).buffer(CIR[2]+1.4),sbox(CIR[0]-8.4,CIR[1]+14,CIR[0]+8.4,CIR[1]+25)]
# ── life in the street: the big red tent in the middle of the crossing, poster columns, the metro arch, flower carts and old cars
b=B()
def kiosk(x,y,r=2.4,m="aw0",m2="tent"):
    b.cyl(r*.8,0,2.6,"sgrn","sgrn",cx=x,cy=-y,n=8); b.wins(b.circ(r*.8,8,x,-y),.9,2.4,1,1,"winlit","sgld",.7,.8); [b.face([(x+r*1.45*math.cos(a),-y+r*1.45*math.sin(a),2.6),(x+r*1.45*math.cos(a+.785),-y+r*1.45*math.sin(a+.785),2.6),(x,-y,4.9)],m if i%2 else m2) for i,a in enumerate(np.arange(.39,6.4,.7854))]; ball(b,x,-y,5.1,.25,.25,.3,"gold2",6,5); solid.append(Point(x,y).buffer(r*1.3))

b.T=move(CR_[0],-CR_[1],0,0,0,0,1.55); [b.cyl(.14,0,3.0,"gold2",cx=3.2*math.cos(a),cy=3.2*math.sin(a),n=6) for a in np.arange(.39,6.4,.7854)]; b.cyl(2.2,0,1.1,"woodd","marble",n=16); b.cyl(1.5,1.1,2.4,"winlit","sgld",n=10)
for i,a in enumerate(np.arange(0,6.28,.3927)):
    P=lambda r,t,z:(r*math.cos(t),r*math.sin(t),z); m_="tent" if i%2 else "tent2"; b.face([P(3.7,a,2.9),P(3.7,a+.3927,2.9),P(2.0,a+.3927,4.1),P(2.0,a,4.1)],m_); b.face([P(2.0,a,4.1),P(2.0,a+.3927,4.1),P(.15,a+.3927,6.0),P(.15,a,6.0)],m_); b.face([P(3.7,a,2.35),P(3.7,a+.3927,2.35),P(3.7,a+.3927,2.9),P(3.7,a,2.9)],"tentg" if i%2 else "tent")
ball(b,0,0,6.3,.3,.3,.36,"gold2",8,6); b.T=None; solid.append(Point(CR_).buffer(5.8))
kiosk(566,343.5,1.8,"aw2","aw1"); 
def morris(x,y): b.cyl(.85,0,.6,"sgrn",cx=x,cy=-y,n=14); b.cyl(.72,.6,3.2,"scrm",cx=x,cy=-y,n=14); [b.face([(x+.74*math.cos(a),-y+.74*math.sin(a),z),(x+.74*math.cos(a+.75),-y+.74*math.sin(a+.75),z),(x+.74*math.cos(a+.75),-y+.74*math.sin(a+.75),z+1.7),(x+.74*math.cos(a),-y+.74*math.sin(a),z+1.7)],m_) for a,z,m_ in ((3.9,1.0,"fl4"),(4.75,1.1,"fl6"),(5.6,1.0,"steal"))]; b.cyl(1.0,3.2,3.6,"sgrn","sgrn",cx=x,cy=-y,n=14); b.dome(.95,3.6,1.0,"sgrn",cx=x,cy=-y,n=14,k=5); ball(b,x,-y,4.8,.18,.18,.24,"gold2",6,4); solid.append(Point(x,y).buffer(1.3))
morris(603,344.4); morris(500,341.4); morris(546,352.6); morris(642,358.4)
def oldcar(x,y,yaw,m): b.T=move(x,-y,0,yaw); b.box(4.2,1.35,.45,1.15,m,m); b.box(2.0,1.4,1.1,1.75,m,m,cx=-.75); b.box(1.8,1.44,1.2,1.62,"glassd",m,cx=-.75); b.box(1.5,.95,1.1,1.3,m,m,cx=1.2); [ (ring(b,sx*1.35,sy*.78,.42,.3,.14,"rubber",axis="y",n=14,m=5),b.box(1.3,.35,.75,.95,m,m,cx=sx*1.35,cy=sy*.82)) for sx in (-1,1) for sy in (-1,1)]; [ball(b,2.1,s*.5,.95,.17,.17,.17,"bulbs",6,4) for s in (-1,1)]; b.T=None; solid.append(Point(x,y).buffer(2.6))
oldcar(558,348,-10,"sblk"); oldcar(628,361.6,-3,"sbur"); oldcar(532,349.6,2,"steal"); oldcar(497,344.4,-2,"sred")
def metro(x,y,yaw=0):   # curling green iron arch over a stairway
    b.T=move(x,-y,0,yaw); b.box(3.2,5.4,0,.08,"sblk","sblk"); [b.box(3.0,.5,.08,.12+.0*k,"marbled","marbled",cy=-2.3+k*.9) for k in range(3)]; [b.box(.16,5.4,0,1.1,"green9","copg",cx=s*1.7) for s in (-1,1)]; b.box(3.5,.16,0,1.1,"green9","copg",cy=2.7); [tube(b,[(s*1.7,-2.6,0),(s*1.75,-2.6,2.2),(s*1.5,-2.75,3.2),(s*.9,-3.0,3.5)],[.14,.11,.09,.05],"copg",6) for s in (-1,1)]; [ball(b,s*.85,-3.05,3.3,.24,.24,.34,"neono",7,5) for s in (-1,1)]; b.box(2.6,.12,2.3,3.0,"sgld","sgld",cy=-2.6); b.T=None; solid.append(Point(x,y).buffer(3.2))
metro(489,350.4,0)
for x,y,m1,m2 in ((577,356.4,"fl1","fl6"),(610,350.4,"fl4","fl3"),(541,341.8,"fl0","fl3")):   # flower carts
    b.box(3.0,1.5,.5,1.0,"sgrn","soil2",cx=x,cy=-y); [ball(b,x-1.2+.4*(k%7),-y-.5+.5*(k//7),1.25,.28,.28,.26,(m1,m2,"fl0","fl3")[k%4],6,4) for k in range(21)]; [ring(b,x+s,-y-.85,.5,.42,.07,"woodd",axis="y",n=14,m=4) for s in (-1,1)]; solid.append(Point(x,y).buffer(2.1))
b.done("streetlife")
# the dark stone arch to Eldermore, half hidden at the end of the street
b=B(480,362.4); [b.box(2.0,2.4,0,6.4,"slate","slate",cx=s*3.2) for s in (-1,1)]; tube(b,[(-3.2*math.cos(t),0,6.0+2.4*math.sin(t)) for t in np.linspace(0,math.pi,13)],1.1,"slate",8); [ball(b,s*3.2,0,6.9,.4,.4,.5,"lamplit",7,5) for s in (-1,1)]; b.box(4.6,.3,.2,5.8,"glowp","glowp",cy=.5); b.done("portal"); solid+=[sbox(475,360.6,478.4,364.4),sbox(481.8,360.6,485,364.4)]
# the garden pond, and strings of lights over the street
b=B(519,282); b.cyl(5.4,0,.6,"marbled","marbled",n=36); b.cyl(4.9,.6,.64,"poolt","poolt",n=36); b.cyl(1.0,.6,1.6,"marble","marble",n=14,r1=.6); b.cyl(1.9,1.6,1.9,"marble","poolt",n=20); tube(b,[(0,0,1.9),(0,0,4.6)],[.25,.05],"jetw",6); b.done("pond"); solid.append(Point(519,282).buffer(5.8))
b=B(); b.fine=True
for t in list(np.arange(8,28,8))+list(np.arange(84,S1.length-14,9)):
    p=S1.interpolate(t); q=S1.interpolate(t+.5); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy); nx_,ny_=-dy/l,dx/l; A_=(p.x+nx_*9.4,-(p.y+ny_*9.4)); C_=(p.x-nx_*9.4+dx/l*4,-(p.y-ny_*9.4+dy/l*4)); P2=[(A_[0]+(C_[0]-A_[0])*u,A_[1]+(C_[1]-A_[1])*u,7.6-1.7*4*u*(1-u)) for u in np.linspace(0,1,19)]; tube(b,P2,.03,"iron2",3,False); [ball(b,*w_[:2],w_[2]-.18,.15,.15,.18,"bulbs",5,4) for w_ in P2[1:-1]]
b.done("strings")
