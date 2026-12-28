# ═════════ Tundra Forest: the mountain with its waterfall, The Cave Dweller, Mountain Ranger Rescue, the lodge and the ranger outpost
exec(open("coaster.py").read()); TQ=random.Random(6)
from mathutils import noise as mno
def nz(x,y,s,o=4): return mno.fractal(Vector((x*s,y*s,3.7)),1.0,2.0,o)
def mh(x,y):   # height of the mountain: ridges run down from three peaks, with cliffs and gullies between them
    wx,wy=x+nz(x,y,.028)*13,y+nz(y+90,x,.028)*13; e=((wx-431)/50)**2+((wy-514)/57)**2
    if e>=1: return 0
    pk=0
    for px,py,h,w in ((424,504,50,34),(446,497,37,25),(414,534,30,25),(446,524,24,22),(406,488,27,22),(436,548,14,20)):
        a=math.atan2(wy-py,wx-px); d=math.hypot(wx-px,wy-py)/w*(1+.22*math.cos(a*3+px)+.12*math.cos(a*5+py)); pk=max(pk,h*max(0,1-d)**1.25+max(0,1-d*.72)*7)
    rg=1-abs(nz(x,y,.07)*1.9); z=pk+rg*5.2*min(1,pk/9); fx,fy=FLN(x,y); z-=3.0*max(0,1-fx/4.5)*(1 if fy else 0); st=4.6; zq=math.floor(z/st)*st; f=(z-zq)/st; return max(0,(zq+st*(.35*f+.65*f**3)))*min(1,(1-e)*7)
FALL=[(446.6,521),(452,529),(458,538),(463,545)]; _fl=LineString(FALL); FLN=lambda x,y:(_fl.distance(Point(x,y)),430<x<470 and 508<y<550)
gx_m,gy_m=np.arange(374,492,.48),np.arange(448,580,.48); Zm=[[mh(x,y) for x in gx_m] for y in gy_m]; b=B()
for i in range(len(gy_m)-1):
    for j in range(len(gx_m)-1):
        q=[(j,i+1),(j+1,i+1),(j+1,i),(j,i)]; zs=[Zm[v][u] for u,v in q]
        if max(zs)<=.5: continue
        z=sum(zs)/4; sl=max(zs)-min(zs); x,y=gx_m[j],gy_m[i]; sn=z>25+nz(x,y,.06)*15+sl*2.2; m="snow" if sn else ("moss" if z<20 and sl<.7 and nz(x+50,y,.05)>-.18 else ("rkb" if sl>1.7 else "rkc" if sl<.5 else "rka")); b.face([(float(gx_m[u]),-float(gy_m[v]),float(Zm[v][u])) for u,v in q],m,True)
b.done("mountain"); MTNs=ell(431,514,52,59); solid.append(U([sbox(gx_m[j]-.1,gy_m[i]-.1,gx_m[j]+.6,gy_m[i]+.6) for i in range(0,len(gy_m)-1) for j in range(0,len(gx_m)-1) if Zm[i][j]>.6]).buffer(.4).simplify(.8))
b=B(); np_=28; FP_=[_fl.interpolate(k/np_,normalized=True) for k in range(np_+1)]; zf=[max(mh(p.x,p.y),mh(p.x-1.2,p.y+.8),mh(p.x+1.2,p.y-.8)) for p in FP_]; zf[-1]=.4
for k in range(np_):
    p,q=FP_[k],FP_[k+1]; dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy)
    for w,o,m in ((5.0,.5,"lakes"),(4.0,.85,"foam"),(.35,1.1,"lakes")): sx,sy=-dy/l*w/2,dx/l*w/2; f=[(p.x-sx,-(p.y-sy),zf[k]+o),(q.x-sx,-(q.y-sy),zf[k+1]+o),(q.x+sx,-(q.y+sy),zf[k+1]+o),(p.x+sx,-(p.y+sy),zf[k]+o)]; b.face(f,m); b.face(f[::-1],m)
[ball(b,464+TQ.uniform(-3.6,3.6),-(548+TQ.uniform(-2,3)),.4,TQ.uniform(.6,1.3),TQ.uniform(.6,1.2),.6,"foam",7,5) for _ in range(22)]; b.done("falls")
# river, ponds, rocks along the banks
def waterbody(q,edge="rkc",m="lakew",rocks=True,gap=2.4):
    b=B()
    for z in getattr(q,"geoms",[q]): p=[(x,-y) for x,y in list(z.exterior.coords)[:-1]]; p=p if PC(p).exterior.is_ccw else p[::-1]; b.face([(*c,.05) for c in p],m); i=[(x,-y) for x,y in list(z.buffer(-1.5).exterior.coords)[:-1]] if z.buffer(-1.5).geom_type=="Polygon" and not z.buffer(-1.5).is_empty else None
    b.done("water"); b=B()
    if rocks:
        for z in getattr(q,"geoms",[q]):
            L=z.exterior.length
            for t in np.arange(0,L,gap):
                p=z.exterior.interpolate(t+TQ.uniform(-.8,.8))
                if any(prepW.contains(p) for prepW in WALKP): continue
                s=TQ.uniform(.45,1.25); boulder(b,p.x,p.y,s)
    b.done("banks"); solid.append(q.buffer(.9))
def boulder(b,x,y,s,z0=0,m=None):
    n=7; a0=TQ.uniform(0,6); m=m or TQ.choice(("rka","rkb","rkc")); R0=[s*TQ.uniform(.8,1.15) for _ in range(n)]; lo=[(x+r*math.cos(a0+6.283*i/n),-y+r*math.sin(a0+6.283*i/n)*.85,z0) for i,r in enumerate(R0)]; hi=[(x+(u-x)*.72+TQ.uniform(-.1,.1)*s,-y+(v+y)*.72,z0+s*TQ.uniform(.55,.95)) for u,v,_ in lo]; [b.face([lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i]],m) for i in range(n)]; b.face(hi,m)
WALKP=[prep(U([trails,gnorth,WLK]).buffer(.6))]; waterbody(river)
def footbridge(x,y,yaw,L,w=5.4,m="woodd"):   # plank bridge with rails
    b=B(x,y); b.T=move(0,0,0,yaw); [b.box(.46,w,.75,.95,"deck" if k%3 else "wood","deck" if k%3 else "wood",cx=-L/2+.25+k*.5) for k in range(int(L/.5))]; [b.box(L,.3,.3,.8,m,m,cy=s*w*.36) for s in (-1,1)]; [(b.box(L,.14,1.75,1.9,m,m,cy=s*w/2),[b.box(.16,.16,.7,1.95,m,m,cx=-L/2+.2+k*(L-.4)/6,cy=s*w/2) for k in range(7)]) for s in (-1,1)]; b.T=None; b.done("bridge")
footbridge(494.6,567,82,13)
# the tram goes right through the foot of the mountain: a stone tunnel mouth on the south side
b=B()
for yv,s in ((571.5,1),(461,-1)):
    x=397.6; [boulder(b,x+u,yv+s*TQ.uniform(-.5,1.5),TQ.uniform(1.6,2.8)) for u in (-6.4,-5.2,5.2,6.6)]
    for k in range(9): a=math.pi*k/8; bx_,bz=x-4.2*math.cos(a),1.6+4.2*math.sin(a); b.T=move(bx_,-yv,bz,0,math.degrees(a)-90,0); b.box(1.6,2.4,-.75,.75,"rka" if k%2 else "rkc","rkc"); b.T=None
    b.box(7,.3,0,5.2,"sblk","sblk",cx=x,cy=-yv+s*.9)
    ph=[(x-13,yv),(x+13,yv)]; 
b.done("tunnel")
for (x0,y0,x1,y1) in ((389,560,406,574),(388,459,405,470)):   # rock over the ends of the tunnel, so the track slips under
    b=B(); 
    for _ in range(26): u,v=TQ.uniform(x0,x1),TQ.uniform(y0,y1); boulder(b,u,v,TQ.uniform(2.2,3.6),TQ.uniform(3.6,5.0))
    b.done("over")
# ── The Cave Dweller: launched coaster with a green box track on white columns. It drops inside the mountain and blasts out of the south side
inside=lambda x,y,z:mh(x,y)>z+1.5
CD=[(486,606,3.6),(498,606,3.6),(510,607,3.8),(522,604,5),(526,594,8),(518,585,11),(502,580,12),(486,573,12),(470,566,13),(456,556,15),(444,546,17),(430,548,14),(424,560,6),(422,572,4.2),(420,584,4.2),(421,597,4.5),(428,609,4.6),(438,614,4.6)]+loop_(450,615.5,4.4,8.6,1,5.0)+[(462,622,4.6),(474,622,6),(488,622,17),(500,621,20),(514,618,14),(528,612,6),(538,601,7),(538,588,15),(528,578,22),(512,574,20),(497,585,11),(480,590,8),(462,588,13),(447,590,17),(436,600,10),(431,618,6),(436,630,8),(450,633.5,11),(466,632,7),(480,630.5,4.6),(494,629.5,5.2),(502,623,6),(498,614.5,4.2),(488,613.5,3.6),(472,612.5,3.6),(463,609.5,3.6),(468,606.3,3.6),(476,606,3.6)]
Pcd=cat_(CD); W,T,Up_,S_=track(Pcd,True,"cgrn","cgrn","bm","cwht",v0=18,every=10,skip=[(488,606,19),(494,567,6),(503,592,9),(510,641,6)],fins=((.0,.02),(.262,.30)),hide=inside)
def cdcar(b,k):
    b.box(2.2,1.9,.25,1.0,"sblk","rockb"); b.box(2.3,2.0,.5,.75,"cgrn","cgrn"); [(b.box(.55,.55,.9,2.0,"sblk","sblk",cx=-.35,cy=u),ball(b,.05,u,1.75,.2,.2,.24,TQ.choice(("peach","woodd","peach")),6,4)) for u in (-.75,-.25,.25,.75)]
    if k==0: b.prism([(1.1,-.95),(2.2,-.35),(2.2,.35),(1.1,.95)],.25,1.05,"cgrn","cgrn")
il=int(np.argmin(np.hypot(Pcd[:,0]-452,(Pcd[:,2]-20)*1.0)+abs(Pcd[:,1]-618)*3)); cars_(W,T,Up_,S_,int(np.argmin(np.hypot(Pcd[:,0]-497,Pcd[:,1]-621))),8,2.7,cdcar)
# the lab: gray concrete station, pale tile gate, steel pipes and tanks
x0,y0,x1,y1=CDST.bounds; b=B((x0+x1)/2,(y0+y1)/2); w,d=x1-x0+2,y1-y0+5; r_=b.rect(w,d); [b.cyl(.35,0,6.6,"concd2" if "concd2" in MATS else "concrete",cx=u,cy=v,n=8) for u in np.linspace(-w/2+1,w/2-1,6) for v in (-d/2+.8,d/2-.8)]; b.prism(r_,6.4,7.6,"concrete","roof2"); b.rim(r_,7.6,.6,.8,"concrete"); skylt(b,-3,0,14,6,7.7,1.6); [b.box(3,2.4,7.6,9.0,"metal","metal",cx=u,cy=5) for u in (9,13)]; b.cyl(1.7,7.6,11.6,"alu","alu",cx=11,cy=-3.6,n=18); b.dome(1.7,11.6,.9,"alu",cx=11,cy=-3.6,n=18,k=3); [ring(b,11,-3.6,z,1.75,.12,"cgrn",n=18,m=4) for z in (8.6,10.4)]; b.box(w+.1,.12,6.7,7.3,"cgrn","cgrn",cy=-d/2-.05); b.done("station"); solid.append(sbox(x0-1.5,y0-3.5,x1+1.5,y1+3.5))
b=B(507.5,598.4,0); [b.box(2.6,2.4,0,6.6,"glasslab" if "glasslab" in MATS else "lime","concrete",cx=u) for u in (-5.2,)]; b.box(3.2,3.0,0,1.2,"concrete","concrete",cx=-5.2); b.box(11,2.0,5.6,7.4,"concrete","metal",cx=.4); b.box(2.2,2.2,0,5.8,"concrete","metal",cx=4.9); b.box(2.4,1.4,7.4,9.4,"concrete","metal",cx=-5.2); b.box(1.5,.1,7.8,8.9,"winlit","winlit",cx=-5.2,cy=-.8); b.done("gate"); solid+=[sbox(500,596.6,504.4,600),sbox(511,596.8,514,600)]
b=B(); [boulder(b,519+u,597+v,s,z) for u,v,s,z in ((0,0,3.0,0),(4,.6,2.6,0),(2,-.6,2.7,2.0),(-2.4,1,1.8,0),(6.6,1.4,1.7,0))]; b.done("signrock"); letter("CAVE DWELLER",521,-600.4,3.0,1.35,0,"alu",d=.4); solid.append(Point(521,597.4).buffer(6))
b=B(); [(b.cyl(1.5,0,5.2,"alu","alu",cx=x,cy=-y,n=16),b.dome(1.5,5.2,.8,"alu",cx=x,cy=-y,n=16,k=3)) for x,y in ((466,598),(462,600.6))]; tube(b,[(466,-598,4),(470,-598,5.4),(476,-600,5.4)],.3,"cgrn",7); b.done("tanks"); solid.append(sbox(459,596,468,603))
# ── Mountain Ranger Rescue, in the middle of the forest: a big timber lodge, dirt roads through the trees, and the white rescue trucks
def lodge(cx,cy,w,d,H,name=None,roof="shingg",wall="logw",stone=True,nd=5,porch=4.0,rise=.3,dorm=3,sgn=1.2,chims=1,yaw=0):   # timber frame lodge: stone base, log walls, steep roof, big front gable with glass, deep porch
    b=B(cx,cy,yaw); r=b.rect(w,d); b.prism(r,0,H,wall,roof); b.prism(b.rect(w+.6,d+.6),0,1.5 if stone else .5,"rkc","rkc"); n=max(4,round(w/3.6))
    for j in range(n): x=-w/2+w/n*(j+.5); b.box(1.7,.12,2.0,H-1.0,"winlit" if j%3 else "glassd","logd",cx=x,cy=-d/2-.08); [b.box(.14,.2,1.8,H-.8,"logd","logd",cx=x+u,cy=-d/2-.12) for u in (-.95,0,.95)]
    [b.cyl(.34,0,H+.3,"logd",cx=-w/2+w*k/n,cy=-d/2-.2,n=7) for k in range(n+1)]; b.gable(w,d,H,d*rise,roof,wall,axis="x",o=1.5,th=.4)
    gw=min(w*.42,13); gy=-d/2-porch*.5; gd=porch+d*.42; zt=H+gw*.34; b.gable(gw,gd,H-.3,gw*.42,roof,wall,cx=0,cy=-d/2-porch+gd/2,axis="y",o=1.1,th=.4); yf=-d/2-porch; b.face([(-gw/2+.5,yf-.03,H-.2),(gw/2-.5,yf-.03,H-.2),(0,yf-.03,H-.3+gw*.38)],"winlit"); [stick(b,(0,yf-.1,H-.2),(0,yf-.1,H+gw*.36),.16,"logd",5),stick(b,(-gw/2,yf-.1,H-.2),(gw/2,yf-.1,H-.2),.26,"logd",6)]; [stick(b,(s*gw*.02,yf-.1,H+gw*.3),(s*gw*.46,yf-.1,H-.1),.2,"logd",5) for s in (-1,1)]; [stick(b,(0,yf-.1,H-.2),(s*gw*.24,yf-.1,H+gw*.17),.12,"logd",5) for s in (-1,1)]
    for s in (-1,1): b.cyl(.45,1.6,H-.2,"logd",cx=s*(gw/2-.5),cy=yf+.4,n=9); b.box(1.7,1.7,0,1.9,"rka","rkc",cx=s*(gw/2-.5),cy=yf+.4)
    b.box(gw-2,.16,.3,H-1.0,"winlit","logd",cy=-d/2-.2); [b.box(.2,.3,.3,H-1,"logd","logd",cx=u,cy=-d/2-.3) for u in np.linspace(-gw/2+1.6,gw/2-1.6,5)]; b.box(w*.96,porch,.0,.35,"deck","deck",cy=-d/2-porch/2)
    for k in range(dorm):
        x=(-1)**k*(gw/2+3.2+(k//2)*5.2)
        if abs(x)<w/2-2: b.T,T0=b.T@move(x,-d*.26,0) if getattr(b,"T",None) else move(x,-d*.26,0),getattr(b,"T",None); b.box(3.0,3.4,H+.4,H+d*rise*.5+1.0,wall,wall); win(b,0,-1.7,H+d*rise*.22+.4,1.7,1.7,"winlit","logd",0,False,None,True); b.gable(3.4,3.8,H+d*rise*.5+.9,1.3,roof,wall,axis="y",o=.4,th=.25); b.T=T0
    for k in range(chims): x=(w*.34)*(1 if k==0 else -1); z=H+d*rise; b.box(2.6,2.2,0,z+2.6,"rkc","rka",cx=x,cy=d*.08); b.box(3.0,2.6,z+2.4,z+2.9,"rka","rkb",cx=x,cy=d*.08); [ball(b,x+.6*q+.3,d*.08+.2*q,z+3.6+q*1.5,.45+.28*q,.45+.28*q,.4+.2*q,"rockw",8,6) for q in range(4)]
    if name: b.box(len(name)*sgn*.68+1.6,.4,H-1.9,H-.35,"logd","logd",cy=yf-.35)
    b.names=["logd" if q=="trim" else q for q in b.names]; b.done("lodge")
    if name: a=math.radians(yaw); lx,ly=0,yf-.62; letter(name,cx+lx*math.cos(a)-ly*math.sin(a),-cy+lx*math.sin(a)+ly*math.cos(a),H-1.65,sgn,a,"tentg",d=.2)
    solid.append(aff.rotate(sbox(cx-w/2-1,cy-d/2-1,cx+w/2+1,cy+d/2+porch+1),-yaw,origin=(cx,cy)))
lodge(546,513,43,24,6.6,"MOUNTAIN RANGER RESCUE","shingg","logw",nd=5,porch=4.4,rise=.30,dorm=4,sgn=1.0,chims=0)
b=B(536,506); b.box(7,5,11,13.4,"logw","shingg"); b.hip(7,5,13.4,2.2,"shingg",o=.8); b.cyl(.12,15.4,20,"alu",n=5); [ring(b,0,0,z,.9-.2*i,.05,"alu",n=12,m=4) for i,z in enumerate((17,18,19))]; b.box(6,.1,11.5,12.9,"winlit","winlit",cy=-2.55); b.done("lookout")
def jeep_(x,y,yaw,m="rockw"):
    b=B(x,y); b.T=move(0,0,0,yaw); b.box(4.6,2.0,.5,1.25,m,m); b.box(1.5,1.9,1.25,1.5,m,m,cx=1.4); b.box(2.6,1.7,1.25,1.4,"sblk","sblk",cx=-.6); [b.box(.35,.6,1.3,2.1,"sblk","sblk",cx=u,cy=v) for u in (.2,-.8,-1.7) for v in (-.45,.45)]; b.box(.1,1.7,1.3,2.0,"glassd","glassd",cx=.75); [stick(b,(-2.0,v*.85,1.2),(-2.0,v*.85,2.5),.07,"sblk",4) for v in (-1,1)]; b.box(.3,1.9,2.4,2.6,"sblk","sblk",cx=-2.0); [ball(b,-1.8,v,2.75,.16,.16,.16,"bulbs",5,4) for v in (-.7,-.25,.25,.7)]; [ring(b,u,v*1.0,.5,.36,.17,"rubber",axis="y",n=14,m=5) for u in (-1.5,1.5) for v in (-1,1)]; b.box(.1,1.6,.8,1.05,"sblk","sblk",cx=2.32); b.T=None; b.done("jeep")
jeep_(581,504,-20); jeep_(586.6,519,-105); jeep_(575,534,190); jeep_(512,506,60); jeep_(515,523.4,200)
b=B()
for l in (jeep,jeep2):   # stones along the dirt roads
    for s in (-1,1):
        q=off(l,s*2.7)
        for t in np.arange(1,q.length,1.9): p=q.interpolate(t); boulder(b,p.x,p.y,TQ.uniform(.3,.6))
b.done("roadstones"); solid+=[jeep.buffer(3.2),jeep2.buffer(3.2)]
# ── Timberline Grill: the mountain lodge on the pond, with a deck that looks at the falls. Ranger Outpost Provisions is the little hut by the trail
tx,ty,tw,td=TIMB; lodge(tx,ty-2,tw,td-3,6.8,"TIMBERLINE GRILL","shing","logw",porch=4.2,rise=.36,dorm=4,sgn=1.15,chims=2)
b=B(592,575.6); b.box(9.5,12,.2,.9,"woodd","deck"); [stick(b,(u,v,0),(u,v,2.0),.09,"logd",5) for u in np.linspace(-4.6,4.6,5) for v in (-5.8,5.8)]+[stick(b,(-4.7,v,0),(-4.7,v,2.0),.09,"logd",5) for v in np.linspace(-5.8,5.8,6)]; stick(b,(-4.7,-5.8,1.9),(-4.7,5.8,1.9),.09,"logd",5); [stick(b,(-4.7,v,1.9),(4.7,v,1.9),.09,"logd",5) for v in (-5.8,5.8)]; b.cyl(1.1,.9,1.5,"rka","coal",cx=0,n=12); ball(b,0,0,1.7,.5,.5,.6,"fl2",7,5); b.done("deck_"); UT=umbrella("sgrn","sgrn"); [put(UT,x,y,.9,x,.9) for x,y in ((589.6,571.6),(594.4,571.8),(589.6,579.6),(594.4,579.4))]; solid.append(sbox(587,569.4,597.4,582))
lodge(OUTP[0],OUTP[1]-5,12,8,4.4,"RANGER OUTPOST","shingg","logw",porch=3.0,rise=.42,dorm=0,sgn=.62,chims=1)
# the pavilion built onto its left side: a log roof on thick posts, open all around, where Jack meets guests in the shade while the line waits under it too
JPX,JPY,JW,JD=616.6,531.0,15.4,9.6; b=B(JPX,JPY); b.box(JW,JD,0,.3,"rkc","deck"); H=4.5
for u in np.linspace(-JW/2+.5,JW/2-.5,5):
    for v in (-JD/2+.5,JD/2-.5): b.cyl(.36,.3,H,"logw",cx=u,cy=v,n=9); b.box(1.2,1.2,.3,1.2,"rka","rkc",cx=u,cy=v); [stick(b,(u,v,H-1.1),(u+s*1.1,v,H-.1),.14,"logd",5) for s in (-1,1) if abs(u+s*1.1)<JW/2]
[stick(b,(-JW/2-.4,v,H),(JW/2+.2,v,H),.32,"logd",7) for v in (-JD/2+.5,0,JD/2-.5)]; b.gable(JW,JD,H+.1,3.5,"shingg","logd",cx=0,axis="x",o=1.2,th=.35); [stick(b,(-JW/2-.1,v,H+.2),(-JW/2-.1,0,H+3.5),.2,"logw",6) for v in (-JD/2+.4,JD/2-.4)]
b.gable(7.4,6.0,H+.3,2.9,"shingg","logw",cx=-1.2,cy=-JD/2+1.7,axis="y",o=.8,th=.3); b.box(9.2,.4,H-1.15,H+.35,"logd","logd",cx=-1.2,cy=-JD/2-1.3); [stick(b,(-1.2+s*4.0,-JD/2-1.1,H+.3),(-1.2+s*4.0,-JD/2+.5,H+.3),.16,"logd",5) for s in (-1,1)]
for s in (-1,1): stick(b,(-1.2-s*1.5,-JD/2-1.55,H+.75),(-1.2+s*1.3,-JD/2-1.55,H+2.5),.13,"spruce",5); b.box(.95,.16,H+2.15,H+2.75,"alu","alu",cx=-1.2+s*1.45,cy=-JD/2-1.58)   # crossed axes on the front gable
for k in range(4): [b.cyl(.07,.3,1.3,"iron2",cx=2.0+k*1.5,cy=v,n=5) for v in (-3.2,-1,1.2)]; tube(b,[(2.0+k*1.5,-3.2,1.2),(2.0+k*1.5,1.2,1.2)],.05,"mred" if "mred" in MATS else "rope",4,False)   # ropes for the line
[b.cyl(.34,.35+.55*j,.35+.55*j+.01,"logw","spruce",cx=0,cy=0,n=6) for j in ()]
for j in range(4):
    for k in range(5-j): b.T=move(-JW/2+1.0,2.2-(k+.5*j)*.72,.62+.6*j,0,90,0); b.cyl(.34,-.9,.9,"logw","spruce",n=9); b.T=None   # stacked firewood
b.cyl(.75,0,1.0,"logw","spruce",cx=-4.6,cy=-JD/2-2.6,n=12); stick(b,(-4.4,-JD/2-2.6,1.0),(-3.7,-JD/2-2.5,2.5),.08,"spruce",5); b.box(.6,.14,.95,1.4,"alu","alu",cx=-4.5,cy=-JD/2-2.6)   # the chopping stump and his axe
X_=-1.2; Yj=-JD/2-2.7; [b.cyl(.2,0,1.0,"navy",cx=X_+s*.24,cy=Yj,n=7) for s in (-1,1)]; b.cyl(.5,1.0,2.0,"cred",cx=X_,cy=Yj,n=10,r1=.58); [ball(b,X_+s*.72,Yj,1.55,.2,.24,.5,"cred",7,5) for s in (-1,1)]; ball(b,X_,Yj,2.4,.34,.34,.38,"peach",9,6); ball(b,X_,Yj-.18,2.2,.32,.24,.34,"fl2",8,5)   # Jack himself, big red beard and all
b.names=["logd" if q=="trim" else q for q in b.names]; b.done("jackpav"); letter("MEET JACK",JPX-1.2,-JPY-JD/2-1.54,H-.86,.95,0,"tentg",d=.14,font="rye"); solid.append(sbox(JPX-JW/2-1.2,JPY-JD/2-1.2,JPX+JW/2+1,JPY+JD/2+3.6))
b=B(); 
for x,y in ((641,531),(644,527),(613,544.6),(622,544.6),(632,544.6)): b.box(2.0,.8,.7,.85,"wood","wood",cx=x,cy=-y); [b.box(2.0,.35,.4,.5,"wood","wood",cx=x,cy=-y+s*.8) for s in (-1,1)]; b.box(.2,1.4,0,.7,"logd","logd",cx=x,cy=-y); solid.append(Point(x,y).buffer(1.4))
for x,y in ((608,517),(503,562),(526,470)): b.cyl(.22,0,5.6,"logd",cx=x,cy=-y,n=7); [b.box(3.4,.18,z,z+.7,"wood","wood",cx=x+.6*s,cy=-y-.2) for z,s in ((4.6,1),(3.7,-1),(2.8,1))]; solid.append(Point(x,y).buffer(1.0))
b.done("signs")
