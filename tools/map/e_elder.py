# ═════════ Eldermore: the portal at the end of the Paris street, a crooked lantern-lit village, the castle, and Hagrid's Motorcycle Run in the dark trees
EQ=random.Random(17)
for i,(c,e) in enumerate((("#1b1464",.7),("#3a22b0",1.0),("#6d2fe0",1.3),("#b43ff0",1.6),("#38c6ff",1.8),("#ffd76a",2.2),("#fffbe8",3.0))): M(f"pv{i}",c,.4,.04,1,0,emit=e)
M("estone","#948e85",1,.28,.5,1.0); M("estoned","#6f6a64",1,.28,.5,1.0); M("eslate","#566685",.85,.2,.7,.5,"course",1.3); M("eslate2","#6d5c8c",.85,.2,.7,.5,"course",1.3); M("eslate3","#4c7a72",.85,.2,.7,.5,"course",1.3); M("etim","#4a3222",.85,.2,.9,.4); M("eplas","#e2d0a8",.95,.16,.6,.4); M("dragon","#3f5b4e",.45,.2,.8,.4,metal=.35,spec=.6); M("croof","#3a62a0",.7,.16,.6,.4,"course",1.2)
# ── the portal: a giant ring of rune stones leaning back, a galaxy turning inside it, a fire dragon and an ice dragon climbing its sides
M("dfire","#c8381f",.4,.2,.8,.4,spec=.6); M("dfirew","#ff8a2e",.5,.2,.5,.3,emit=.35); M("dice","#1f7fb8",.4,.2,.8,.4,spec=.6); M("dicew","#6fe0ff",.5,.2,.5,.3,emit=.35)
px,py=PORT; RP=9.0; LEAN=24; b=B(px,py); PT=move(0,0,.6,0,0,-LEAN)@move(0,0,RP+1.4)     # everything on the ring is drawn in its own leaning frame: x across, z up the ring, -y toward you
TX=lambda x,y,z:tuple(PT@Vector((x,y,z)))
nr,na=34,210; dp=lambda r,sd:(1.0*(1-r/RP)**1.5)*(1 if sd==0 else -1)
for sd in (0,1):
    for i in range(nr):
        for j_ in range(na):
            r0,r1=RP*i/nr,RP*(i+1)/nr; a0,a1=6.28318*j_/na,6.28318*(j_+1)/na; rm=(i+.5)/nr; c=((j_/na)*3+rm*1.15)%1
            m="pv6" if rm<.09 else "pv5" if rm<.14 else ("pv6" if c<.05 and rm<.8 else "pv4" if c<.17 else "pv3" if c<.36 else "pv2" if c<.60 else "pv1" if c<.84 else "pv0"); m="pv4" if rm>.955 else m
            f=[TX(r*math.cos(a),dp(r,sd),r*math.sin(a)) for r,a in ((r0,a0),(r1,a0),(r1,a1),(r0,a1))]; b.face(f if sd==0 else f[::-1],m,True)
for k in range(90):   # stars caught in it
    a,r=EQ.uniform(0,6.28),RP*math.sqrt(EQ.uniform(.06,.9)); q=EQ.choice((.07,.09,.14)); p=TX(r*math.cos(a),-.25,r*math.sin(a)); ball(b,*p,q,q,q,EQ.choice(("pv6","pv5","pv6")),5,3)
b.done("vortex"); b=B(px,py); nb=34
for k in range(nb):   # the ring of carved blocks: the crown has broken loose and floats
    a=-math.pi/2+(k+.5)*2*math.pi/nb; u=abs(((a-math.pi/2+math.pi)%(2*math.pi))-math.pi); lift=max(0,1-u/.62)*1.6; rr=RP+1.15+lift; T0=PT@move(rr*math.cos(a),0,rr*math.sin(a),0,-math.degrees(a)+90,0)@move(0,0,0,EQ.uniform(-4,4)*(1+2*lift),EQ.uniform(-3,3)*(1+3*lift),0); b.T=T0
    L=2*math.pi*(RP+1.15)/nb*.94; b.box(L,2.6,-1.05,1.15 if k%4 else 1.7,"estone" if k%2 else "rkc","estone"); g=("pv4","pv3","pv5")[k%3]; b.box(L*.55,.1,-.5,-.28,g,g,cy=-1.34); b.box(.24,.1,-.6,.6,g,g,cy=-1.34); (b.box(L*.4,.1,.34,.56,g,g,cy=-1.34,cx=.2) if k%2 else None); b.T=None
for s in (-1,1):
    [b.box(5.4-i*1.3,5.4-i*1.2,i*.9,(i+1)*.9,"estoned" if i%2 else "estone","rkc",cx=s*8.4,cy=.4) for i in range(3)]
    dm,dw=("dfire","dfirew") if s<0 else ("dice","dicew"); n=70; body=[]
    for k in range(n):   # the dragon winds around the ring from its foot to the crown
        t=k/(n-1); a=-math.pi/2+s*(-1)*0+ (math.pi/2-s*(math.pi*.86-t*math.pi*.74))+math.pi; w=t*15.5; R_=RP+1.15+1.95*math.cos(w); body.append(TX(s*abs(R_*math.sin(math.pi*.86-t*math.pi*.70)),-2.0*math.sin(w)-.3,-R_*math.cos(math.pi*.14+t*math.pi*.70)))
    tube(b,body,[.12+.95*math.sin(min(1,.08+t_*1.15)*math.pi*.5)*(1-.15*t_) for t_ in np.linspace(0,1,n)],dm,10); [ (lambda p,q:(b.face([p,q,((p[0]+q[0])/2,(p[1]+q[1])/2,(p[2]+q[2])/2+1.5)],dw),b.face([q,p,((p[0]+q[0])/2,(p[1]+q[1])/2,(p[2]+q[2])/2+1.5)],dw)))(body[k],body[k+1]) for k in range(6,n-4,2)]
    h=body[-1]; h2=(h[0]-s*1.6,h[1]-1.7,h[2]+1.5); hd=(h[0]-s*3.2,h[1]-3.3,h[2]+1.0); tube(b,[h,h2,hd],[.85,.85,.75],dm,9); ball(b,*hd,1.15,1.15,.95,dm,12,8); tube(b,[hd,(hd[0]-s*1.5,hd[1]-1.5,hd[2]-.7)],[.85,.42],dm,9); [tube(b,[(hd[0]+u*.55,hd[1]+.3,hd[2]+.6),(hd[0]+u*1.0+s*.9,hd[1]+2.0,hd[2]+2.2)],[.28,.04],"parw",6) for u in (-1,1)]; [ball(b,hd[0]+u*.6-s*.35,hd[1]-.65,hd[2]+.55,.24,.24,.24,"pv5",7,5) for u in (-1,1)]
    root=body[int(n*.60)]; tips=[(root[0]+s*L_*math.cos(g_),root[1]-.6+.5*k_,root[2]+L_*math.sin(g_)) for k_,(L_,g_) in enumerate(((8.6,1.25),(9.0,.85),(8.2,.42),(6.6,-.02),(4.6,-.5)))]
    for p,q in zip(tips,tips[1:]): mid=tuple((p[z]+q[z])/2*.80+root[z]*.20 for z in range(3)); [b.face(f_,dw) for f_ in ([root,p,mid],[root,mid,p],[root,mid,q],[root,q,mid])]
    [tube(b,[root,p],[.34,.08],dm,6) for p in tips]
b.done("arch_"); b=B(px,py)
for k in range(22):   # crystals drifting around it
    a=EQ.uniform(.1,3.04); r=EQ.uniform(12.6,15.6); p=TX(r*math.cos(a)*.92,EQ.uniform(-2,2),r*math.sin(a)); q=EQ.uniform(.5,1.15); g=("pv4","pv3","pv5","pv2")[k%4]; b.T=move(*p,EQ.uniform(0,90),EQ.uniform(-40,40),0,q); b.cyl(.5,0,1.3,g,n=5,r1=.02); b.cyl(.02,-.8,0,g,n=5,r1=.5); b.T=None
for cy_,rr,g in ((-9.4,5.6,"pv3"),(-9.4,4.2,"pv4"),(-9.4,1.5,"pv5")): ring(b,0,cy_,.12,rr,.14,g,n=44,m=4)
for i in range(12): a=i*.5236; x,y=4.9*math.cos(a),-9.4+4.9*math.sin(a); b.box(.8,.22,.06,.16,"pv5","pv5",cx=x,cy=y); b.box(.22,.8,.06,.16,"pv5","pv5",cx=x,cy=y)
for i in range(6): a=i*1.0472+.52; tube(b,[(1.6*math.cos(a),-9.4+1.6*math.sin(a),.12),(4.1*math.cos(a+.35),-9.4+4.1*math.sin(a+.35),.12)],.12,"pv4",4)
for k in range(9):   # glowing cracks running out of the foot of the ring
    a=-math.pi*(k+.5)/9; x,y=2.5*math.cos(a),-2.2; pts=[(x,y,.08)]; [pts.append((pts[-1][0]+math.cos(a)*1.5+EQ.uniform(-.6,.6),pts[-1][1]+math.sin(a)*1.0+EQ.uniform(-.4,.4),.08)) for _ in range(4)]; tube(b,pts,[.16,.13,.1,.07,.03],("pv3","pv4")[k%2],4)
for s in (-1,1):
    for y in (17,27,-8,): b.box(1.5,1.5,0,.7,"estoned","estone",cx=s*8.2,cy=y); b.cyl(.6,.7,4.4,"estone","estone",cx=s*8.2,cy=y,n=6,r1=.38); b.T=move(s*8.2,y,5.2,20,8,0); b.cyl(.6,0,1.5,("pv4","pv3")[s>0],n=5,r1=.03); b.cyl(.03,-1.0,0,("pv4","pv3")[s>0],n=5,r1=.6); b.T=None; solid.append(Point(px+s*8.2,py-y).buffer(1.2))
b.done("runes")
for ox,oy,oz,en,co in ((0,-6,6,3600,(.62,.35,1)),(-9,-4,9,900,(1,.5,.2)),(9,-4,9,900,(.3,.75,1)),(0,9,10,1800,(.5,.45,1))): lt=bpy.data.lights.new("pl","POINT"); lt.energy=en; lt.color=co; lt.shadow_soft_size=3; o=bpy.data.objects.new("pl",lt); o.location=(px+ox,-py+oy,oz); bpy.context.scene.collection.objects.link(o)
solid+=[sbox(px-13,py-8,px-4.4,py+3.6),sbox(px+4.4,py-8,px+13,py+3.6),sbox(px-9,py-24,px+9,py)]
# ── crooked houses
def crook(x,y,w,d,H,yaw=0,roof="eslate",wall="eplas",tw=0,name=None,shop=False,lean=3,ch=True,rs=1.25):
    b=B(x,y,yaw); r=b.rect(w,d,0,d/2); b.prism(r,0,3.3,"estone","etim"); n=max(2,round(w/2.7)); [b.box(1.4,.12,.9 if j!=n//2 else .1,2.7,"winlit" if (j+int(x))%3 else "glassd","etim",cx=-w/2+w/n*(j+.5),cy=-.08) for j in range(n)]
    if shop: b.box(w*.9,.5,2.8,3.2,"etim","etim",cy=-.3); b.awning((-w*.42,-.3),(w*.42,-.3),2.9,1.5,.5,"sbur" if int(x)%2 else "sgrn","etim")
    b.T=move(0,d/2,3.3,EQ.uniform(-lean,lean),0,EQ.uniform(-1.2,1.2)); w2,d2=w+1.1,d+1.1; h2=H-3.3; q=b.rect(w2,d2); b.prism(q,0,h2,wall,roof)
    for j in range(n+1): xx=-w2/2+w2*j/n; b.box(.24,.14,0,h2,"etim","etim",cx=xx,cy=-d2/2-.05)
    for j in range(n):
        xx=-w2/2+w2/n*(j+.5); b.box(1.25,.1,.9,2.5,"winlit" if (j+int(y))%3!=1 else "glassd","etim",cx=xx,cy=-d2/2-.08)
        if j%2==0: stick(b,(xx-w2/n*.45,-d2/2-.06,.1),(xx+w2/n*.45,-d2/2-.06,.8),.09,"etim",4)
    b.box(w2,.14,h2-.25,h2,"etim","etim",cy=-d2/2-.06); b.gable(w2,d2,h2,d2*.5*rs,roof,wall,axis="y" if tw else "x",o=.7,th=.3) if not tw else b.gable(w2,d2,h2,w2*.5*rs,roof,wall,axis="y",o=.7,th=.3); zt=h2+(w2 if tw else d2)*.5*rs
    if not tw: b.T,T0=b.T@move(w2*.18,-d2*.26,0),b.T; b.box(1.9,2.4,h2,h2+zt*.3,wall,wall); win(b,0,-1.2,h2+.7,1.0,1.2,"winlit","etim",0,False,None,True); b.gable(2.3,2.8,h2+zt*.28,1.6,roof,wall,axis="y",o=.35,th=.2); b.T=T0
    if ch: b.box(1.3,1.1,h2,zt+1.6,"estone","estoned",cx=-w2*.32,cy=d2*.12); [b.cyl(.22,zt+1.6,zt+2.3,"pots",cx=-w2*.32+k*.35,cy=d2*.12,n=6) for k in (-1,1)]
    b.T=None; b.names=["etim" if q_=="trim" else q_ for q_ in b.names]; b.done("crook"); solid.append(aff.rotate(sbox(x-w/2-1,y-d-1,x+w/2+1,y+.6),-yaw,origin=(x,y)))
    if name: a=math.radians(yaw); letter(name,x+.55*math.sin(a),-y-.62*math.cos(a),3.35,.62,a,"tentg",d=.12)
# The Lantern & Cauldron on the north side of the square, Sweetroot under the clock tower, Curios next door, cottages all around
crook(511,421,17,12,8.6,-6,"eslate2","eplas",0,"THE LANTERN & CAULDRON",False,1.2,True,1.15); crook(502.6,417,7,9,9.4,4,"eslate","estone",1,None,False,2,False,1.7)
crook(526.5,428,9.4,9,7.8,-8,"eslate3","eplas",1,"SWEETROOT",True,1.5,False,1.5); crook(533.6,429.6,6.6,9,9.6,-3,"eslate","eplas",1,None,True,2.5,True,1.8)
crook(465.6,412,9.4,8.6,8.2,22,"eslate","eplas",0,None,False,3); crook(474,440.6,10,8.6,7.2,-18,"eslate3","eplas",0,"CURIOS",True,2); crook(485.4,446.6,9,8,8.4,-10,"eslate","estone",1,None,False,2.5,True,1.6); crook(499,452.6,11,8.6,7.0,-9,"eslate2","eplas",0,None,False,2); crook(511.4,456,8.4,8,8.2,3,"eslate","eplas",1,None,False,3,True,1.7); crook(535,459,10,8.6,7.0,-3,"eslate3","estone",0,None,False,2); crook(547,460,8.6,8,8.6,5,"eslate2","eplas",1,None,False,3,True,1.6); crook(558.6,459,10.4,8.6,7.2,2,"eslate","eplas",0,None,False,2); crook(570,456.6,8,8,8.0,-6,"eslate3","estone",1,None,False,2,True,1.6)
b=B(521.6,419.4); b.box(4.6,4.6,0,15,"estone","estoned"); corn(b,b.rect(4.6,4.6),14.6,.7,.5,"estoned"); b.T=move(0,0,15,3,0,1.5); b.box(4.0,4.0,0,4.4,"eplas","etim"); 
for a in (0,90,180,270): T0=b.T; b.T=T0@move(0,0,0,a)@move(0,-2.05,2.2,0,0,90); b.cyl(1.6,-.05,.14,"gold2","gold2",n=22); b.cyl(1.35,.14,.2,"winlit","winlit",n=22); b.box(.12,1.0,.2,.27,"sblk","sblk",cy=.4); b.box(.75,.12,.2,.27,"sblk","sblk",cx=.3); b.T=T0
b.cyl(3.3,4.4,12.4,"eslate2","eslate2",n=8,r1=.05); ball(b,0,0,12.8,.35,.35,.35,"gold2",7,5); b.T=None; b.done("clock"); solid.append(Point(521.6,419.4).buffer(3.2))
# ── the castle
b=B(); cx0_,cy0_,cx1_,cy1_=CASTLE.bounds
def turret(x,y,r,h,rh,roof="croof",wn=3):
    b.cyl(r,0,h,"estone","estoned",cx=x,cy=-y,n=22); b.cyl(r+.25,0,1.6,"estoned","estoned",cx=x,cy=-y,n=22); b.cyl(r,h-2.2,h-1.0,"estoned",cx=x,cy=-y,n=22,r1=r+.7); b.cyl(r+.7,h-1.0,h+.4,"estone","estoned",cx=x,cy=-y,n=22); m=int(r*4)
    [b.box(.7,.5,h+.4,h+1.3,"estone","estone",cx=x+(r+.5)*math.cos(6.283*k/m),cy=-y+(r+.5)*math.sin(6.283*k/m)) for k in range(m)]; b.cyl(r+.2,h+.3,h+rh,roof,roof,cx=x,cy=-y,n=22,r1=.06); b.cyl(.08,h+rh-.3,h+rh+2.2,"gold2",cx=x,cy=-y,n=5); f=[(x,-y,h+rh+2.1),(x+1.9,-y-.2,h+rh+1.6),(x,-y,h+rh+1.1)]; b.face(f,"pv2"); b.face(f[::-1],"pv2")
    for k in range(wn): z=3+k*(h-5)/wn; [ (lambda a:b.box(.7,.7,z,z+1.7,"winlit","winlit",cx=x+(r-.2)*math.cos(a),cy=-y+(r-.2)*math.sin(a)))(a_) for a_ in (-2.2,-1.57,-.94)]
def wallc(x0,y0,x1,y1,h,t=2.2,gate=False):
    b.box(abs(x1-x0)+(t if x0==x1 else 0),abs(y1-y0)+(t if y0==y1 else 0),0,h,"estone","estoned",cx=(x0+x1)/2,cy=-(y0+y1)/2); L=abs(x1-x0) or abs(y1-y0); m=int(L/1.7)
    for k in range(m):
        u=(k+.5)/m; X,Y=x0+(x1-x0)*u,y0+(y1-y0)*u; [b.box(.85,.5,h,h+.95,"estone","estone",cx=X+(0 if y0==y1 else q*t/2),cy=-(Y+(q*t/2 if y0==y1 else 0))) for q in (-1,1)]
wallc(542,426,571,426,7.4); wallc(542,404,571,404,7.4); wallc(542,404,542,426,7.4); wallc(571,404,571,426,7.4); [turret(x,y,2.9,11.5,7.4,"croof",2) for x,y in ((542,426),(571,426),(542,404),(571,404))]
b.box(19,11,0,15.5,"estone","croof",cx=556.5,cy=-411.5); b.wins([(547,-417),(566,-417),(566,-406),(547,-406)],2,14.6,3,2.6,"winlit","estoned",.4,.66,only=(0,1,3)); b.T=move(556.5,-411.5,0); b.gable(19,11,15.5,7.4,"croof","estone",axis="x",o=.6,th=.3); [b.box(1.0,1.6,0,14.8,"estoned","estoned",cx=u,cy=-6.1) for u in np.linspace(-9,9,6)]; b.T=None
turret(549.4,406.4,3.4,24,12,"croof",5); turret(563.6,407,2.7,19.5,10,"croof",4); turret(556.5,404.6,2.1,28.5,12.5,"croof",5); turret(552.4,418.4,1.7,17,7.4,"croof",3); turret(566.4,416.6,1.9,14.6,7,"croof",3)
b.box(9,4.4,0,9.4,"estone","estoned",cx=556.5,cy=-426.6); [b.box(.9,.6,9.4,10.4,"estone","estone",cx=556.5+u,cy=-428.6) for u in np.linspace(-4,4,5)]; b.face([(556.5-2.2*math.cos(t),-428.86,3.2+2.6*math.sin(t)) for t in np.linspace(0,math.pi,13)][::-1]+[(554.3,-428.86,.1),(558.7,-428.86,.1)],"winlit"); [b.box(.14,.1,.2,5.6,"etim","etim",cx=556.5+u,cy=-428.95) for u in (-1.5,-.75,0,.75,1.5)]; [b.box(4.4,.1,z,z+.12,"etim","etim",cx=556.5,cy=-428.95) for z in (1.4,2.8)]
for s in (-1,1): f=[(556.5+s*3.3-.8,-428.9,8.6),(556.5+s*3.3+.8,-428.9,8.6),(556.5+s*3.3+.8,-428.9,4.6),(556.5+s*3.3,-428.9,3.8),(556.5+s*3.3-.8,-428.9,4.6)]; b.face(f[::-1],"pv2"); b.face(f,"pv2")
b.names=["estoned" if q=="trim" else q for q in b.names]; b.done("castle"); solid.append(sbox(538.6,400,575,430))
b=B(556.5,439); b.cyl(2.6,0,.8,"estoned","estone",n=20); b.cyl(2.2,.8,.86,"pv4","pv4",n=20); b.cyl(.7,.8,2.6,"estone","estone",n=10,r1=.4); b.cyl(1.1,2.6,2.9,"estone","pv4",n=14); ball(b,0,0,3.5,.4,.4,.4,"pv6",7,5); b.done("well"); solid.append(Point(556.5,439).buffer(3))
# strings of lanterns across the lane, big old lanterns on posts
b=B(); EL=sc((482,410),(486,422),(498,431),(516,436),(540,439),(566,438))
for t in np.arange(3,EL.length-3,6.4):
    p,q=EL.interpolate(t),EL.interpolate(t+.4); l=math.hypot(q.x-p.x,q.y-p.y); n_=(-(q.y-p.y)/l,(q.x-p.x)/l); A_,C_=(p.x+n_[0]*6,-(p.y+n_[1]*6)),(p.x-n_[0]*6,-(p.y-n_[1]*6)); P2=[(A_[0]+(C_[0]-A_[0])*u,A_[1]+(C_[1]-A_[1])*u,6.6-1.3*4*u*(1-u)) for u in np.linspace(0,1,13)]; tube(b,P2,.04,"iron2",3,False)
    for w_ in P2[1:-1:2]: b.cyl(.34,w_[2]-1.0,w_[2]-.2,("lamplit","bulbs","fl2")[EQ.randrange(3)],cx=w_[0],cy=w_[1],n=6,r1=.24); b.cyl(.36,w_[2]-.2,w_[2]-.05,"iron2",cx=w_[0],cy=w_[1],n=6,r1=.04)
b.done("lanterns")
# ── Hagrid's Motorcycle Run: low launch track through the trees, a stone hut for a station, motorbikes with sidecars
hx,hy=HAGS; b=B(hx,hy); b.cyl(7.2,0,5.0,"estone","estoned",n=26); b.cyl(8.6,4.6,12.6,"shing","shing",n=26,r1=.5); b.cyl(4.6,0,4.4,"estone","estoned",cx=8.6,cy=-1.6,n=20); b.cyl(5.8,4.2,9.8,"shing","shing",cx=8.6,cy=-1.6,n=20,r1=.4); b.box(2.0,1.8,4,13.4,"estoned","estone",cx=-3.4,cy=2.6); [ball(b,-3.4+.5*q,2.6+.3*q,14.2+q*1.4,.4+.25*q,.4+.25*q,.4+.2*q,"rockw",8,6) for q in range(4)]; [b.box(1.5,.6,1.2,3.0,"winlit","etim",cx=7.05*math.cos(a),cy=7.05*math.sin(a)) for a in (-2.2,-1.57,-.9)]; b.box(2.2,.5,0,3.4,"etim","etim",cx=8.6,cy=-6.1); b.done("hut"); solid+=[Point(hx,hy).buffer(8.6),Point(hx+8.6,hy+1.6).buffer(6)]
exec(open("coaster.py").read())
HG=[(451,433,2),(446,424,2),(441,412,2),(437,398,2.2),(434,382,2.4),(432,364,2.6),(430,348,3),(431,332,7),(437,318,11),(448,310,12),(456,300,9),(455,288,5),(446,280,3),(434,276,3),(421,276,7),(410,282,12),(403,293,13),(402,306,8),(408,318,3.4),(418,326,2.6),(424,338,2.6),(420,352,3),(410,358,6),(401,366,9),(399,379,7),(405,390,3.6),(416,394,2.8),(425,402,3),(424,413,5),(414,418,8),(404,424,7),(402,435,3.6),(410,443,2.6),(424,446,2.4),(438,445,2.2),(449,441,2)]
Phg=cat_(HG); Wh,Th,Uh,Sh=track(Phg,True,"rustd","rust","flat","rustd",v0=12,every=7,skip=[(451,430,5)],fins=((.10,.19),(.44,.49),(.90,.95)))
def bike(b,k): b.box(1.7,.36,.45,1.0,"sblk","rust"); [ring(b,u,0,.45,.36,.13,"rubber",axis="y",n=12,m=4) for u in (-.75,.75)]; b.box(1.3,.7,.45,1.05,"sbur","sblk",cy=-.95); ball(b,-.15,0,1.65,.2,.2,.24,"peach",6,4); ball(b,-.2,-.95,1.5,.2,.2,.24,"woodd",6,4); b.box(.4,.42,1.0,1.5,"sgrn","sgrn",cx=-.2); ball(b,.85,0,1.0,.15,.15,.15,"bulbs",6,4)
[cars_(Wh,Th,Uh,Sh,i0,5,2.6,bike) for i0 in (int(np.argmin(np.hypot(Phg[:,0]-431,Phg[:,1]-352))),int(np.argmin(np.hypot(Phg[:,0]-402,Phg[:,1]-300))))]
b=B(); 
for x,y,s in ((444,296,3.2),(414,302,3.8),(441,349,2.6),(411,372,3.0),(436,424,2.4),(392,408,3.4)):   # old ruins and standing stones between the loops of track
    for k in range(7): a=k*.9; boulder(b,x+s*math.cos(a),y+s*math.sin(a),EQ.uniform(.7,1.3))
    if s>3: [ (b.box(1.0,1.2,0,EQ.uniform(3.0,5.4),"estone","estoned",cx=x+u,cy=-y+v)) for u,v in ((-1.6,.6),(1.4,-.4),(0,1.6))]
    solid.append(Point(x,y).buffer(s+1))
b.done("ruins"); solid.append(LineString([(p[0],p[1]) for p in Phg]+[(Phg[0][0],Phg[0][1])]).buffer(1.7)); solid.append(LineString([(p[0],p[1]) for p in Pcd if not inside(*p) and p[2]<6]).buffer(1.4) if "Pcd" in globals() else Point(-9000,0).buffer(1))
