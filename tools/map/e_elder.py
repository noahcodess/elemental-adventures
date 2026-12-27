# ═════════ Eldermore: the portal at the end of the Paris street, a crooked lantern-lit village, the castle, and Hagrid's Motorcycle Run in the dark trees
EQ=random.Random(17)
for i,(c,e) in enumerate((("#1b1464",.7),("#3a22b0",1.0),("#6d2fe0",1.3),("#b43ff0",1.6),("#38c6ff",1.8),("#ffd76a",2.2),("#fffbe8",3.0))): M(f"pv{i}",c,.4,.04,1,0,emit=e)
M("estone","#948e85",1,.28,.5,1.0); M("estoned","#6f6a64",1,.28,.5,1.0); M("eslate","#566685",.85,.2,.7,.5,"course",1.3); M("eslate2","#6d5c8c",.85,.2,.7,.5,"course",1.3); M("eslate3","#4c7a72",.85,.2,.7,.5,"course",1.3); M("etim","#4a3222",.85,.2,.9,.4); M("eplas","#e2d0a8",.95,.16,.6,.4); M("dragon","#3f5b4e",.45,.2,.8,.4,metal=.35,spec=.6); M("croof","#3a62a0",.7,.16,.6,.4,"course",1.2)
# ── the portal: a short stone tunnel under a mossy hill. You walk in from Paris, and it glows softly on the Eldermore side
M("pt0","#2c2470",.5,.04,1,0,emit=.55); M("pt1","#4b3fb0",.5,.04,1,0,emit=.9); M("pt2","#7d74e6",.5,.04,1,0,emit=1.25); M("pt3","#cfd4ff",.5,.04,1,0,emit=1.9); M("moss2","#5f8347",1,.3,.8,1.0)
px,py=PORT; b=B(); YS,YN=399.4,381.8; RT=5.7   # the mouth faces south, the way in from Paris is on the north
def hillh(x,y): u=(x-px)/15.6; v=(y-390.4)/10.6; e=u*u+v*v; return max(0,(1-e))**.52*13.8+nz(x,y,.16)*1.5*(1 if e<.9 else .2) if e<1 else 0
hx_,hy_=np.arange(px-16,px+16.1,.6),np.arange(380,399.7,.6); Hh=[[hillh(x,y) for x in hx_] for y in hy_]
for a in range(len(hy_)-1):
    for c in range(len(hx_)-1):
        q=[(c,a+1),(c+1,a+1),(c+1,a),(c,a)]; z=[Hh[v][u] for u,v in q]
        if max(z)<=.1: continue
        X,Y=hx_[c]-px,hy_[a]
        if abs(X)<RT+1.6 and (Y>YS-1.9 or Y<YN+1.9): continue
        sl=max(z)-min(z); b.face([(float(hx_[u]),-float(hy_[v]),float(Hh[v][u])) for u,v in q],"moss2" if sl<.85 else ("rka" if sl<1.5 else "rkb"),True)
[boulder(b,px+s*EQ.uniform(8,14),YS+EQ.uniform(-2.6,.9),EQ.uniform(.9,2.0)) for s in (-1,1) for _ in range(7)]; [boulder(b,px+EQ.uniform(-12,12),EQ.uniform(384,396),EQ.uniform(.7,1.3),8.4) for _ in range(5)]; b.done("hill")
b=B(px,0)
for yy_f,face_ in ((YS,1),(YN,-1)):   # a clean arch of cut stone at each end, with one line of light around it
    n=17
    for k in range(n): a=math.pi*(k+.5)/n; r=RT+.95; b.T=move(r*math.cos(a),-yy_f,3.0+r*math.sin(a),0,-math.degrees(a)+90,0); b.box(2*math.sin(math.pi/n/2)*r*1.02,2.8,-.95,.95 if k!=n//2 else 1.7,"estone" if k%2 else "rkc","estone"); b.T=None
    for s in (-1,1): [b.box(1.95,2.8,z*1.02,z*1.02+.98,"rkc" if z%2 else "estone","estone",cx=s*(RT+.95),cy=-yy_f) for z in range(3)]; b.box(2.7,3.6,0,.7,"estoned","estone",cx=s*(RT+.95),cy=-yy_f)
    P_=[(RT*math.cos(t)*1.0,-yy_f-face_*1.46,3.0+RT*math.sin(t)) for t in np.linspace(0,math.pi,25)]; tube(b,[(RT,-yy_f-face_*1.46,.2)]+P_+[(-RT,-yy_f-face_*1.46,.2)],.13,"pt3",5)
for k,(q,m) in enumerate(((1.0,"pt0"),(.84,"pt1"),(.60,"pt2"),(.26,"pt3"))):   # soft light, brighter toward the middle
    y0=-YS-1.2-k*.05; pts=[(RT*q*math.cos(t),y0,3.0*q+.3+RT*q*math.sin(t)) for t in np.linspace(0,math.pi,23)]; pts=pts+[(-RT*q,y0,.1),(RT*q,y0,.1)]; b.face(pts,m)
[ball(b,RT*.86*q*math.cos(t),-YS-1.46,3.2+RT*.86*q*math.sin(t),.12,.1,.12,"pt3",5,3) for q,t in ((.9,.3),(.8,.9),(.95,1.4),(.7,2.0),(.9,2.5),(.6,.6),(.75,2.9),(.5,1.6))]
[tube(b,[(RT*.8*(.25+.75*t)*math.cos(a0+t*2.2),-YS-1.46,3.3+RT*.8*(.25+.75*t)*math.sin(a0+t*2.2)) for t in np.linspace(0,.8,12)],.07,"pt3",4) for a0 in (.2,2.3)]
for s in (-1,1):   # two blue-flame lanterns, and ivy down the stones
    b.box(1.3,1.3,0,.6,"estoned","estone",cx=s*9.4,cy=-YS-2.6); b.cyl(.42,.6,3.5,"estone","estone",cx=s*9.4,cy=-YS-2.6,n=8,r1=.3); b.cyl(.55,3.5,3.8,"iron2",cx=s*9.4,cy=-YS-2.6,n=8); ball(b,s*9.4,-YS-2.6,4.35,.34,.34,.62,"pt3",8,6); solid.append(Point(px+s*9.4,YS+2.6).buffer(1.2))
    for k in range(16): a=EQ.uniform(.1,1.4); r=RT+EQ.uniform(1.1,2.2); ball(b,s*r*math.cos(a),-YS-1.3,3.0+r*math.sin(a)-EQ.uniform(0,.9),.42,.26,.4,EQ.choice(("leaf1","leaf2","stemd" if "stemd" in MATS else "leaf0")),6,4)
b.done("tunnel_"); solid.append(sbox(px-15,381,px+15,399.8)); solid.append(sbox(px-5,399,px+5,408))
for ox,oy,oz,en,co in ((0,-7,4,700,(.5,.48,1)),(0,17,5,300,(.55,.5,1))): lt=bpy.data.lights.new("pl","POINT"); lt.energy=en; lt.color=co; lt.shadow_soft_size=2.5; o=bpy.data.objects.new("pl",lt); o.location=(px+ox,-YS+oy,oz); bpy.context.scene.collection.objects.link(o)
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
def turretv(x,y,r,H,rh,wall="estone",roof="eslate2"):   # a round corner tower with a tall bent hat, the kind that ties two houses together
    b=B(x,y); b.cyl(r,0,H,wall,"estoned",n=18); b.cyl(r+.2,0,1.0,"estoned","estoned",n=18); b.cyl(r,H-1.4,H-.5,"etim",n=18,r1=r+.45); b.cyl(r+.45,H-.5,H+.1,"etim","etim",n=18); [b.box(.75,.5,z,z+1.5,"winlit","etim",cx=(r+.02)*math.cos(a),cy=(r+.02)*math.sin(a)) for z in np.arange(2.2,H-2,3.2) for a in (-2.2,-1.35,-.6)]
    n=6; P_=[(0,0,H)]+[(.05*k*k*.5*r*.5,.02*k*k,H+rh*k/n) for k in range(1,n+1)]; [b.cyl((r+.8)*(1-k/n)**.9,P_[k][2],P_[k+1][2],roof,roof,cx=P_[k][0],cy=P_[k][1],n=18,r1=max(.05,(r+.8)*(1-(k+1)/n)**.9)) for k in range(n)]; ball(b,P_[-1][0],P_[-1][1],H+rh+.3,.28,.28,.34,"gold2",7,5); b.done("turret"); solid.append(Point(x,y).buffer(r+.8))
def vrow(line,units,lean=.7,base="estone"):   # houses shoulder to shoulder along a curved street: every wall touches the next one
    s=.0; tot=sum(u[0] for u in units); k_=line.length/tot; EV=[]
    for (w,d,H,roof,wall,tw,name,shop,rs) in units:
        w_=w*k_; p,q=line.interpolate(s),line.interpolate(min(line.length,s+w_)); L=math.hypot(q.x-p.x,q.y-p.y); yaw=math.degrees(math.atan2(-(q.y-p.y),q.x-p.x)); mx_,my_=(p.x+q.x)/2,(p.y+q.y)/2; crook(mx_,my_,L+.25,d,H,yaw,roof,wall,tw,name,shop,lean,True,rs); EV.append((p.x,p.y)); s+=w_
    qd=off(line,3.2 if True else 0); b=B(); P_=[line.interpolate(t) for t in np.linspace(0,line.length,26)]; nx=[(lambda a,c:((c.y-a.y)/max(.01,math.hypot(c.x-a.x,c.y-a.y)),-(c.x-a.x)/max(.01,math.hypot(c.x-a.x,c.y-a.y))))(P_[max(0,i-1)],P_[min(25,i+1)]) for i in range(26)]
    for i in range(25):   # one solid body behind the fronts, so no gap shows between two houses
        A,C=P_[i],P_[i+1]; g=[(A.x+nx[i][0]*.5,-(A.y+nx[i][1]*.5)),(C.x+nx[i+1][0]*.5,-(C.y+nx[i+1][1]*.5)),(C.x+nx[i+1][0]*6.5,-(C.y+nx[i+1][1]*6.5)),(A.x+nx[i][0]*6.5,-(A.y+nx[i][1]*6.5))]; g=g if PC(g).exterior.is_ccw else g[::-1]; b.prism(g,0,5.2,base,"eslate")
    b.done("rowbody"); return EV
# north side of the street: Sweetroot under the clock tower, the tavern next door. South side: Curios, then homes, all in one bending row
NL=sc((497,419.4),(507,422.6),(519,427),(533,430.4)); vrow(NL,[(7,10,9.6,"eslate","estone",1,None,False,1.6),(15,12,8.8,"eslate2","eplas",0,"THE LANTERN & CAULDRON",False,1.15),(8.6,10.5,8.0,"eslate3","eplas",1,"SWEETROOT",True,1.5),(6.8,10.5,9.4,"eslate","eplas",1,None,True,1.7)])
SLN=sc((469,439.6),(479,443),(491,448),(505,452),(520,455),(536,457),(546,458)); vrow(SLN,[(10,9,7.6,"eslate3","eplas",0,"CURIOS",True,1.15),(8,8.8,8.8,"eslate","estone",1,None,False,1.65),(11,9,7.4,"eslate2","eplas",0,None,False,1.15),(8,8.8,8.8,"eslate3","eplas",1,None,True,1.65),(10.5,9,7.6,"eslate","estone",0,None,False,1.15),(8,8.8,9.0,"eslate2","eplas",1,None,False,1.7),(10.5,9,7.4,"eslate3","eplas",0,None,True,1.15),(8,8.8,8.6,"eslate","eplas",1,None,False,1.6)])
turretv(469.4,436.6,2.6,9.4,7.6,"estone","eslate2"); turretv(505.6,449.4,2.5,10.4,8.4,"eplas","eslate"); turretv(496.4,415.6,2.6,11.4,8.6,"estone","eslate3"); crook(465.2,412,9.4,8.8,8.2,22,"eslate","eplas",0,None,False,1.2,True,1.2); turretv(470.6,409,2.3,9.6,7.4,"estone","eslate3")
b=B(526.4,419.6); b.box(5.0,5.0,0,16,"estone","estoned"); corn(b,b.rect(5.0,5.0),15.6,.7,.5,"estoned"); b.T=move(0,0,16,3,0,1.0); b.box(4.4,4.4,0,4.6,"eplas","etim")
for a in (0,90,180,270): T0=b.T; b.T=T0@move(0,0,0,a)@move(0,-2.25,2.3,0,0,90); b.cyl(1.7,-.05,.14,"gold2","gold2",n=22); b.cyl(1.45,.14,.2,"winlit","winlit",n=22); b.box(.12,1.05,.2,.27,"sblk","sblk",cy=.4); b.box(.8,.12,.2,.27,"sblk","sblk",cx=.3); b.T=T0
b.cyl(3.6,4.6,13.2,"eslate2","eslate2",n=8,r1=.05); ball(b,0,0,13.6,.38,.38,.38,"gold2",7,5); b.T=None; b.done("clock"); solid.append(Point(526.4,419.6).buffer(3.4))
# ── the castle: a great keep and hall on the north, and a wall with towers that swings around the whole east end of the village
def turret(x,y,r,h,rh,roof="croof",wn=3,flagc="pv2"):
    b=B(); b.cyl(r,0,h,"estone","estoned",cx=x,cy=-y,n=26); b.cyl(r+.35,0,2.0,"estoned","estoned",cx=x,cy=-y,n=26); b.cyl(r,h-2.6,h-1.2,"estoned",cx=x,cy=-y,n=26,r1=r+.9); b.cyl(r+.9,h-1.2,h+.4,"estone","estoned",cx=x,cy=-y,n=26); m=int(r*3.6)
    [b.box(.8,.55,h+.4,h+1.5,"estone","estone",cx=x+(r+.65)*math.cos(6.283*k/m),cy=-y+(r+.65)*math.sin(6.283*k/m)) for k in range(m)]; b.cyl(r+.3,h+.3,h+rh*.34,roof,roof,cx=x,cy=-y,n=26,r1=r*.62); b.cyl(r*.62,h+rh*.34,h+rh,roof,roof,cx=x,cy=-y,n=26,r1=.06); b.cyl(.1,h+rh-.3,h+rh+3.0,"gold2",cx=x,cy=-y,n=5); f=[(x,-y,h+rh+2.9),(x+2.6,-y-.2,h+rh+2.2),(x,-y,h+rh+1.5)]; b.face(f,flagc); b.face(f[::-1],flagc)
    for k in range(wn): z=3.4+k*(h-7)/wn; [b.box(.9,.8,z,z+2.2,"winlit","winlit",cx=x+(r-.2)*math.cos(a),cy=-y+(r-.2)*math.sin(a)) for a in ((-2.2,-1.57,-.94) if r>2.6 else (-1.57,))]
    b.done("tower"); solid.append(Point(x,y).buffer(r+1))
def hallc(x0,y0,x1,y1,H,rh,rows,step=3.0,butt=3.4):
    w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); r=b.rect(w,d); b.prism(r,0,H,"estone","croof"); b.prism(b.rect(w+.8,d+.8),0,2.2,"estoned","estoned"); n=max(3,round(w/butt))
    for j in range(n):
        u=-w/2+w/n*(j+.5)
        for q in range(rows): z=3.2+q*(H-5)/rows; hh=(H-5)/rows*.66; pts=[(u-.75,-d/2-.07,z),(u+.75,-d/2-.07,z)]+[(u+.75*math.cos(t),-d/2-.07,z+hh+.9*math.sin(t)) for t in np.linspace(0,math.pi,9)]; b.face(pts,"winlit"); b.box(.12,.1,z,z+hh+.6,"etim","etim",cx=u,cy=-d/2-.12)
    [ (b.box(1.0,1.8,0,H*.86,"estoned","estone",cx=-w/2+w*j/n,cy=-d/2-.8),b.box(.8,1.0,H*.86,H+1.6,"estone","estone",cx=-w/2+w*j/n,cy=-d/2-.4),b.cyl(.5,H+1.6,H+3.6,"croof",cx=-w/2+w*j/n,cy=-d/2-.4,n=6,r1=.04)) for j in range(n+1)]
    b.box(w+.8,.7,H-.5,H+.5,"estone","estone",cy=-d/2-.1); b.T=move(0,0,0); b.gable(w,d,H,rh,"croof","estone",axis="x",o=.5,th=.35); b.T=None; [b.cyl(.35,H+rh-.4,H+rh+2.6,"gold2",cx=u,n=6,r1=.04) for u in np.linspace(-w/2+1,w/2-1,max(3,int(w/7)))]
    for j in range(max(1,n//2)): u=-w/2+w/(n//2)*(j+.5); b.box(2.0,3.0,H-.2,H+rh*.42,"estone","estone",cx=u,cy=-d*.30); win(b,u,-d*.30-1.5,H+rh*.10,1.1,1.6,"winlit","estoned",0,False,None,True); b.T=move(u,-d*.30,0); b.gable(2.4,3.4,H+rh*.40,2.4,"croof","estone",axis="y",o=.3,th=.2); b.T=None
    b.names=["estoned" if q=="trim" else q for q in b.names]; b.done("hallc"); solid.append(sbox(x0-1.5,y0-1,x1+1.5,y1+2.2))
kx0,ky0,kx1,ky1=KEEP.bounds; gx0,gy0,gx2,gy2=GHALL.bounds; hallc(gx0,gy0,gx2,gy2,19,10,2); hallc(kx0,ky0,kx1,ky1,31,13,3); hallc(604,427.5,620,441,43,11,4,3,3.6)
turret(589,434,6.2,54,25,wn=6); turret(633,435,5.2,45,21,wn=5); turret(612,431,3.0,60,19,wn=5); turret(601.6,447.4,2.7,33,13,wn=4); turret(622.4,447.4,2.7,33,13,wn=4); turret(546,405,4.0,29,15,wn=4); turret(546,417,3.2,21,12,wn=3); turret(577.6,416.6,4.4,34,17,wn=4); turret(580,428,3.4,27,13,wn=3); turret(561.5,404,2.4,36,13,wn=4); turret(570,407,1.8,31,10,wn=3)
# the grand door of the keep, with purple banners
b=B(612,448.6); b.box(9.4,2.6,0,14,"estone","estoned"); [b.box(1.2,.7,14,15.2,"estone","estone",cx=u,cy=-1.0) for u in np.linspace(-4.1,4.1,5)]; b.face([(-2.6,-1.36,.1),(2.6,-1.36,.1)]+[(2.6*math.cos(t),-1.36,4.6+3.0*math.sin(t)) for t in np.linspace(0,math.pi,13)],"winlit"); [b.box(.16,.12,.2,7.2,"etim","etim",cx=u,cy=-1.42) for u in (-1.7,-.85,0,.85,1.7)]; [b.box(5.2,.12,z,z+.14,"etim","etim",cy=-1.42) for z in (1.8,3.8)]
for s in (-1,1): f=[(s*3.6-.9,-1.42,12.8),(s*3.6+.9,-1.42,12.8),(s*3.6+.9,-1.42,5.6),(s*3.6,-1.42,4.4),(s*3.6-.9,-1.42,5.6)]; b.face(f[::-1],"pv2"); b.face(f,"pv2")
[b.box(11-k*.8,.7,0,(4-k)*.32,"estoned","estone",cy=-1.6-k*.7) for k in range(4)]; b.done("keepdoor")
for x in (554,566): b=B(x,417.4); f=[(-1.3,-1.9,17),(1.3,-1.9,17),(1.3,-1.9,8),(0,-1.9,6.4),(-1.3,-1.9,8)]; b.face(f,"pv2"); b.face(f[::-1],"pv2"); b.done("banner")
b=B(); CWs=CWALL.difference(Point(CGATE).buffer(4.8)); Hw=9.6
for l in getattr(CWs,"geoms",[CWs]):
    n=max(2,int(l.length/1.5)); P_=[l.interpolate(l.length*k/n) for k in range(n+1)]; N_=[]
    for i in range(n+1): a,c=P_[max(0,i-1)],P_[min(n,i+1)]; q=math.hypot(c.x-a.x,c.y-a.y); N_.append(((c.y-a.y)/q*1.35,-(c.x-a.x)/q*1.35))
    Q=lambda i,s,z:(P_[i].x+N_[i][0]*s,-(P_[i].y+N_[i][1]*s),z)
    for i in range(n):
        g=[Q(i,-1,0)[:2],Q(i+1,-1,0)[:2],Q(i+1,1,0)[:2],Q(i,1,0)[:2]]; g=g if PC(g).exterior.is_ccw else g[::-1]; b.prism(g,0,Hw,"estone","rkc"); a_=math.degrees(math.atan2(-(P_[i+1].y-P_[i].y),P_[i+1].x-P_[i].x))
        for s in (-1,1): c=Q(i,s*.86,0); b.T=move(c[0],c[1],Hw,a_); b.box(.9,.42,0,1.15,"estone","estone",cx=.4); b.T=None
        if i%4==2: c=Q(i,-1.04,0); b.T=move(c[0],c[1],0,a_); b.box(.5,.2,4.4,6.8,"winlit","winlit"); b.T=None
b.done("curtain"); solid.append(CWs.buffer(2.0))
for x,y,r,h,rh in ((549.6,463,3.4,16,10),(558.6,476,2.9,13.5,9),(601,479,2.7,13.5,8.6),(618,477.4,3.2,15.5,10),(634.6,470.6,3.0,14.5,9),(643.4,454,3.6,18,11)): turret(x,y,r,h,rh,wn=2)
for s in (-1,1): turret(CGATE[0]+s*5.6,CGATE[1],2.7,15,9.4,wn=2)
b=B(*CGATE); b.box(9.0,3.4,7.4,12.4,"estone","estoned"); [b.box(1.0,.6,12.4,13.6,"estone","estone",cx=u,cy=s*1.4) for u in np.linspace(-3.6,3.6,5) for s in (-1,1)]; n=9
for k in range(n): a0,a1=math.pi*k/n,math.pi*(k+1)/n; q=lambda a,z=None:(3.4*math.cos(a),-1.72,4.4+3.2*math.sin(a) if z is None else z); b.face([q(a1),q(a0),q(a0,7.7),q(a1,7.7)],"estone")
b.done("backgate")
# the court: a round fountain, clipped yews and rose beds, where the Queen meets everyone
b=B(566,449); b.cyl(4.2,0,.8,"estoned","estone",n=26); b.cyl(3.7,.8,.86,"lakes","lakes",n=26); b.cyl(1.0,.8,3.0,"estone","estone",n=12,r1=.6); b.cyl(1.9,3.0,3.3,"estone","lakes",n=18); b.cyl(.4,3.3,4.6,"estone",n=8); ball(b,0,0,4.9,.5,.5,.5,"gold2",8,6); b.done("courtfount"); solid.append(Point(566,449).buffer(4.8))
for x,y,w_,d_ in ((598,460,14,5),(624,459.6,12,5)): bq=ell(x,y,w_/2,d_/2); solid.append(bq.buffer(.4)); b=B(x,y); b.prism([(w_/2*math.cos(t),d_/2*math.sin(t)) for t in np.linspace(0,6.283,25)[:-1]],0,.5,"estoned","soil2"); [ball(b,w_*.40*math.cos(t)*q,d_*.38*math.sin(t)*q,.8,.5,.5,.42,("fl1","lav","fl5","fl3")[int(t*3+q*4)%4],6,4) for q in (.45,.95) for t in np.arange(0,6.2,.5 if q>.5 else 1.0)]; b.done("rosebed")
# a few strings of lanterns over the street, and lantern posts along it
b=B(); EL=ELS
for t in np.arange(16,EL.length-10,11.5):
    p,q=EL.interpolate(t),EL.interpolate(t+.4); l=math.hypot(q.x-p.x,q.y-p.y); n_=(-(q.y-p.y)/l,(q.x-p.x)/l); A_,C_=(p.x+n_[0]*6,-(p.y+n_[1]*6)),(p.x-n_[0]*6,-(p.y-n_[1]*6)); P2=[(A_[0]+(C_[0]-A_[0])*u,A_[1]+(C_[1]-A_[1])*u,6.4-1.1*4*u*(1-u)) for u in np.linspace(0,1,13)]; tube(b,P2,.04,"iron2",3,False)
    for w_ in P2[2:-1:2]: b.cyl(.36,w_[2]-1.0,w_[2]-.2,("lamplit","bulbs")[EQ.randrange(2)],cx=w_[0],cy=w_[1],n=6,r1=.26); b.cyl(.38,w_[2]-.2,w_[2]-.05,"iron2",cx=w_[0],cy=w_[1],n=6,r1=.04)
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
