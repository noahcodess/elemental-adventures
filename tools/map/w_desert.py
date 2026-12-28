# ═════════ Tempest Ridge: the raft ride's loading island, Desert Runoff on its wooden trestles, the old western street, and life on top of the rock
DQ=random.Random(8)
for n_,c in dict(wred="#a8362c",wblu="#3c6f96",wgrn="#3f6b4a",wcrm="#ead9b0",woch="#c98d3a",wtan="#b98a58",wlil="#7f6796",wtea="#3f8583").items(): M(n_,c,.85,.2,.7,.35,"seam",1.0)
M("plk","#8f6640",.88,.24,.9,.45,"seam",1.0); M("plkd","#65452b",.9,.24,.9,.45,"seam",1.0); M("plkr","#7b5232",.9,.22,.9,.45,"row",1.0); M("shk","#7a5a3c",.95,.26,1.0,.6,"course",1.3); M("shkd","#5e4630",.95,.26,1.0,.6,"course",1.3); M("log","#85583a",.9,.2,.9,.4); M("logk","#5a3b27",.9,.2,.9,.4); M("raily","#cdd6da",.4,.06,.4,.05,spec=.6); M("rafty","#eab52c",.45,.08,.4,.05,spec=.5); M("blk","#1b1c1f",.6,.1); M("canvw","#efe4c6",.9,.08,.8,.25,"row",.6); M("sandd","#dcb277",1,.14,1.2,.3); M("cavd","#120c09",1,0,1,0); M("glowo","#ff9a3c",.5,.1,1,0,emit=1.1); M("cact","#5f8f3e",.8,.16,1.2,.3,"seam",2.2); M("tealw","#2f8f8c",.5,.1)
def yaw_to(x,y,tx,ty): return math.degrees(math.atan2(tx-x,ty-y))   # turn a building so its front looks at a point
def stand(l,t,off_):   # a spot beside a path, facing it. off_ > 0 is to the left of the way the line runs, seen on the map
    p=l.interpolate(t); a,c=l.interpolate(max(0,t-.8)),l.interpolate(min(l.length,t+.8)); d=math.hypot(c.x-a.x,c.y-a.y); dx,dy=(c.x-a.x)/d,(c.y-a.y)/d; x,y=p.x+dy*off_,p.y-dx*off_; return x,y,yaw_to(x,y,p.x,p.y)
def boulder(b,x,y,s,z0=0,m=None):
    n=7; a0=DQ.uniform(0,6); m=m or DQ.choice(("rka","rkb","rkc")); R0=[s*DQ.uniform(.8,1.15) for _ in range(n)]; lo=[(x+r*math.cos(a0+6.283*i/n),-y+r*math.sin(a0+6.283*i/n)*.85,z0) for i,r in enumerate(R0)]; hi=[(x+(u-x)*.72+DQ.uniform(-.1,.1)*s,-y+(v+y)*.72,z0+s*DQ.uniform(.55,.95)) for u,v,_ in lo]; [b.face([lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i]],m) for i in range(n)]; b.face(hi,m)
def cavemouth(x,y,w,h,m,glow="glowo",yaw=0,wat=None,deep=3.0):   # a tunnel in the rock: rough stones around a dark opening, with a light on inside
    b=B(x,y,yaw); r=w/2; arch=[(-r,0)]+[(r*math.cos(t),h-r*.9+r*.9*math.sin(t)) for t in np.linspace(math.pi,0,13)]+[(r,0)]
    b.face([(u,0,z) for u,z in arch[::-1]][::-1],"cavd"); b.face([(u*.82,-.05,max(.0,z*.62)) for u,z in arch],glow) if glow else None; b.face([(u*.74,-.1,max(0,z*.52)) for u,z in arch],"cavd")
    if wat: b.box(w*.72,.2,-.6,.12,wat,wat,cy=-.12)
    for k in range(11):
        t=math.pi*k/10; u,z=(r+.75)*math.cos(t),h-r*.9+(r*.9+.75)*math.sin(t); s=DQ.uniform(.95,1.35); b.T=move(u,.6,z,DQ.uniform(-14,14),math.degrees(-t)+90,DQ.uniform(-12,12)); b.box(1.7*s,3.0,-.75*s,.75*s,m,m); b.T=None
    for s in (-1,1):
        for z in np.arange(.2,h-r*.7,1.5): b.box(1.7*DQ.uniform(.9,1.3),3.0,z-.8,z+.9,m,m,cx=s*(r+.8),cy=.5)
    b.done("cave")
def lampw(b,x,y,h=3.6,z=0,m="logk"): b.cyl(.13,z,z+h,m,cx=x,cy=-y,n=6); b.box(.9,.12,z+h-.2,z+h-.05,m,m,cx=x+.3,cy=-y); b.box(.34,.34,z+h-.95,z+h-.35,"lamplit","iron2",cx=x+.65,cy=-y); b.box(.44,.44,z+h-.38,z+h-.25,"iron2","iron2",cx=x+.65,cy=-y)
def rails_(b,P,h=1.15,m="log",step=1.6,z=None):   # post and rail fence along plan points
    l=LineString(P); n=max(1,round(l.length/step)); z=z or (lambda t:0); q=[(l.interpolate(k/n,normalized=True),k/n) for k in range(n+1)]
    for p,t in q: b.cyl(.13,z(t),z(t)+h+.15,m,cx=p.x,cy=-p.y,n=6)
    for f in (.5,1.0): tube(b,[(p.x,-p.y,z(t)+h*f) for p,t in q],.08,m,5,False)
def archbridge(x0,y0,x1,y1,w,rise,z0=.2,z1=.2,m="plk",rail="log"):   # an arched plank bridge
    b=B(); L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux; n=max(8,int(L/.75)); zz=lambda t:z0+(z1-z0)*t+rise*math.sin(math.pi*t); P=lambda t,s,dz=0:(x0+ux*L*t+nx*s,-(y0+uy*L*t+ny*s),zz(t)+dz)
    for i in range(n): a,c=i/n,(i+.86)/n; f=[P(a,-w/2),P(c,-w/2),P(c,w/2),P(a,w/2)]; b.face(f[::-1],m if i%3 else "plkd"); b.face([P(a,-w/2,-.22),P(c,-w/2,-.22),P(c,-w/2),P(a,-w/2)],"plkd"); b.face([P(a,w/2,-.22),P(c,w/2,-.22),P(c,w/2),P(a,w/2)][::-1],"plkd")
    for s in (-1,1):
        tube(b,[P(t,s*w/2,-.35) for t in np.linspace(0,1,13)],.24,"logk",6); [tube(b,[P(t,s*w/2,q) for t in np.linspace(0,1,13)],.1,rail,5) for q in (.65,1.2)]; k=max(4,int(L/2)); [stick(b,P(j/k,s*w/2,-.3),P(j/k,s*w/2,1.35),.12,rail,5) for j in range(k+1)]; [stick(b,P(j/k,s*w/2,0),P((j+1)/k,s*w/2,1.2),.07,rail,4) for j in range(k)]
    b.done("bridge"); return U([LineString([(x0,y0),(x1,y1)]).buffer(w/2+.4)])
# ── the loading island: rafts curl around it, come out of one tunnel and go back in the other
px,py=166,262; b=B(px,py-1); b.cyl(13.6,-1.4,.55,"logk","plkr",n=40); b.v[-1:]=b.v[-1:]
b.v=[(x,y*.66,z) for x,y,z in b.v]; k0=len(b.v); b.cyl(8.0,.5,.66,"sandd","sandd",n=30); b.v[k0:]=[(x,y*.62,z) for x,y,z in b.v[k0:]]; b.done("island")
b=B(); isl=ell(px,py-1,13.2,8.7); P_=[(px+13.2*math.cos(a),py-1+8.7*math.sin(a)) for a in np.linspace(-1.2,4.34,26)]; rails_(b,P_,1.1,"log",1.7,lambda t:.5); [lampw(b,px+12.6*math.cos(a),py-1+8.2*math.sin(a),3.8,.5) for a in (-.5,.35,1.1,2.0,2.8,3.65)]
[tube(b,[(px+r_[0]*math.cos(a),-(py-1+r_[1]*math.sin(a)),-.75) for a in np.linspace(0,6.283,40)],.5,"logk",7,False) for r_ in ((13.9,9.2),)]
for s in (-1,1):   # timber walls along both sides of the channel
    q=RIVER.parallel_offset(3.5,"left" if s>0 else "right"); q=q if q.geom_type=="LineString" else max(q.geoms,key=lambda z:z.length); tube(b,[(x,-y,-.35) for x,y in q.coords],.42,"log",7); n_=int(q.length/3.4); [b.cyl(.2,-1.4,.75,"logk",cx=q.interpolate(k*3.4).x,cy=-q.interpolate(k*3.4).y,n=6) for k in range(n_)]; tube(b,[(x,-y,.45) for x,y in q.coords],.1,"log",5)
b.done("island2")
b=B(px+4,py-5.6); [b.cyl(.2,.5,4.6,"log",cx=u,cy=v,n=7) for u in (-3,3) for v in (-1.9,1.9)]; b.box(6,3.8,1.6,1.8,"plkd","plkr"); b.box(4,.2,1.8,3.2,"plk","plk",cy=1.7)
for k in range(11): b.box(.62,5.6+DQ.uniform(-.5,.5),4.55+.05*(k%2),4.75+.05*(k%2),"plk" if k%3 else "plkd","plk" if k%3 else "shk",cx=-3.5+k*.7)
[b.box(2.2,.5,.5,.5+.25*(4-k),"plk","plk",cx=0,cy=-2.1-.45*k) for k in range(4)]; b.done("hut"); archbridge(px,py-9.2,px,py-32,5.4,3.0,.55,.1)
def raft(x,y,yaw,z=.1,big=1.0):   # round yellow rafts with black high-backed seats
    b=B(x,y,yaw); b.T=move(0,0,z,0,0,0,big); ring(b,0,0,.35,1.9,.5,"rafty",n=22,m=8); b.cyl(1.6,.1,.4,"blk","blk",n=16); ring(b,0,0,.72,1.95,.12,"blk",n=20,m=5)
    for k in range(6): a=k*1.0472; T0=b.T; b.T=T0@move(1.15*math.cos(a),1.15*math.sin(a),0,math.degrees(a)); b.box(.7,.75,.4,.75,"blk","blk"); b.box(.24,.75,.6,1.75,"blk","blk",cx=.4); ball(b,.05,0,1.35,.2,.2,.24,DQ.choice(("peach","woodd","peach","sandy")),6,4) if k%6!=5 else None; b.cyl(.24,.7,1.2,DQ.choice(("red","blue","white","yellow","green","orange")),cx=.05,cy=0,n=7); b.T=T0
    b.cyl(.3,.4,1.0,"alu","rafty",n=10); b.T=None; b.done("raft")
for t in (.06,.27,.46,.70,.93): p=RIVER.interpolate(t,normalized=True); raft(p.x,p.y,DQ.uniform(0,60))
for t in (.12,.38,.55,.82): p=RAPIDS.interpolate(t,normalized=True); raft(p.x,p.y,DQ.uniform(0,60),.15)
cavemouth(136.6,247.2,9.4,6.2,"cany",wat="lakes",yaw=8); cavemouth(195.4,247.2,9.4,6.2,"cany",wat="lakes",yaw=-8); cavemouth(71.4,128.4,9.6,7.0,"cany",wat="lakes",yaw=-10)
b=B(39.6,194); b.box(12.5,7,0,4.4,"plk","shkd"); b.gable(12.5,7,4.4,2.8,"shkd","plk",axis="x",o=.9,th=.25); b.names=["logk" if q=="trim" else q for q in b.names]; b.done("rapidshed"); solid.append(sbox(32.6,190,46.6,198))   # where the river goes back inside
[solid.append(q) for q in (POOL.buffer(1),sbox(131,243,143,249),sbox(189,243,201,249))]
archbridge(131,262.5,143.5,253,3.0,1.6) ; archbridge(188.5,253,201,262.5,3.0,1.6)
# rocks on the banks of the open rapids and in the shallows
b=B()
for l,o_,n_ in ((RAPIDS,5.2,64),(RIVER,4.6,0)):
    for k in range(n_): t=DQ.uniform(0,l.length); s=DQ.choice((-1,1)); p=l.interpolate(t); q=l.interpolate(min(l.length,t+.5)); d=math.hypot(q.x-p.x,q.y-p.y) or 1; boulder(b,p.x-(q.y-p.y)/d*s*o_*DQ.uniform(.85,1.2),p.y+(q.x-p.x)/d*s*o_*DQ.uniform(.85,1.2),DQ.uniform(.5,1.5),0,"cany")
for a in np.arange(0,6.28,.16): x,y=px+34.4*math.cos(a),py+23.4*math.sin(a); (boulder(b,x,y,DQ.uniform(.5,1.3),-.3,"cany") if not sbox(160,230,172,250).contains(Point(x,y)) else None)
b.done("bankrocks")
# ── the western street. Every building is its own shape and color
def west(x,y,yaw,w,d,H,wall,trim,front="step",name=None,fl=1,porch=True,roof="shk",awn=None,ink="wcrm",nh=.8,balc=False,sidew=None):
    b=B(x,y,yaw); r=b.rect(w,d,0,d/2); b.prism(r,0,H,sidew or wall,roof); b.gable(d,w,H,w*.26,roof,sidew or wall,0,d/2,axis="y",o=.5,th=.25) if False else b.gable(w,d,H,w*.24,roof,sidew or wall,0,d/2+.2,axis="y",o=.45,th=.22); hf=H+{"step":2.6,"flat":2.0,"arch":2.4,"gable":0}[front]; e=.3
    if front!="gable":   # the tall false front
        pr=[(-w/2-e,0),(w/2+e,0),(w/2+e,H+1.2)]; pr+= [(w*.28,H+1.2),(w*.28,hf),(-w*.28,hf),(-w*.28,H+1.2)] if front=="step" else [(w/2+e,hf),(-w/2-e,hf)][0:0] if front=="flat" else [(w*.36*math.cos(t),H+1.2+(hf-H-1.2)*math.sin(t)) for t in np.linspace(0,math.pi,12)]; pr=pr if front!="flat" else [(-w/2-e,0),(w/2+e,0),(w/2+e,hf),(-w/2-e,hf)][:3]; pr+=[(-w/2-e,H+1.2 if front!="flat" else hf)]
        b.face([(u,-.12,z) for u,z in pr],wall); b.face([(u,.35,z) for u,z in pr][::-1],wall); n=len(pr); [b.face([(pr[(i+1)%n][0],-.12,pr[(i+1)%n][1]),(pr[i][0],-.12,pr[i][1]),(pr[i][0],.35,pr[i][1]),(pr[(i+1)%n][0],.35,pr[(i+1)%n][1])],trim) for i in range(n)]
        for i in range(2,n): (u0,z0),(u1,z1)=pr[i],pr[(i+1)%n]; (stick(b,(u0,-.2,z0),(u1,-.2,z1),.16,trim,5) if z0>1 and z1>1 else None)
        b.box(w+.9,.5,H+.75,H+1.1,trim,trim,cy=-.2)
    nw=max(2,round(w/2.6)); st_=w/nw
    for f in range(fl):
        for j in range(nw):
            u=-w/2+st_*(j+.5)
            if f==0 and j==nw//2: b.box(1.5,.16,.2,2.8,trim,trim,cx=u,cy=-.16); b.box(1.15,.2,.2,2.6,"woodd","woodd",cx=u,cy=-.18); b.box(.8,.22,1.3,2.4,"winlit","winlit",cx=u,cy=-.2)
            else: win(b,u,-.12,.9+f*3.6,1.15,1.9,"winlit" if DQ.random()<.55 else "glassd",trim,1 if f else 0,True,None,True)
    if porch:
        zp=3.35; b.box(w+.2,2.5,0,.25,"plkd","plkr",cy=-1.35); [b.cyl(.13,.2,zp,trim,cx=u,cy=-2.4,n=6) for u in np.linspace(-w/2+.3,w/2-.3,max(3,round(w/3.2)+1))]
        if balc: b.box(w+.3,2.7,zp,zp+.25,trim,"plkr",cy=-1.3); b.box(w+.2,.1,zp+1.15,zp+1.3,trim,trim,cy=-2.5); [b.box(.09,.09,zp+.2,zp+1.2,trim,trim,cx=u,cy=-2.5) for u in np.arange(-w/2,w/2+.1,.55)]
        else:
            for k in range(int(w/.9)+1): u=-w/2+k*w/int(w/.9); (b.face([(u,-2.9,zp-.1),(u+w/int(w/.9),-2.9,zp-.1),(u+w/int(w/.9),-.1,zp+.75),(u,-.1,zp+.75)],(awn if k%2 else "wcrm") if awn else ("shk" if k%2 else "shkd")) if k<int(w/.9) else None)
        if DQ.random()<.8: b.cyl(.45,.25,1.15,"plk","logk",cx=-w/2+.9,cy=-1.0,n=9); b.box(1.5,.5,.6,.75,"plk","plk",cx=w/2-1.4,cy=-.8)
    if name: zz=(H+1.35 if front!="gable" else H-.1); a=math.radians(yaw); b.box(min(w-.4,len(name)*nh*.72+.8),.14,zz-.15,zz+nh+.3,trim,trim,cy=-.2); letter(name,x+.34*math.sin(a),-y-.34*math.cos(a),zz+.05,nh,a,ink,d=.1,font="rye")
    if DQ.random()<.7: b.cyl(.28,H,H+w*.24+1.6,"iron2",cx=w*.28,cy=d*.6,n=7)
    b.names=[trim if q=="trim" else q for q in b.names]; b.done("west"); solid.append(aff.rotate(sbox(x-w/2-.3,y-d-.3,x+w/2+.3,y+(2.9 if porch else .6)),-yaw,origin=(x,y)))
# ── the freight car by the river, the billboard, water tower, wagons, hitching posts
x,y,yw=stand(DST,16,-10.4) if False else (124,306,68); b=B(x,y,yw); b.box(10,3.0,1.0,1.4,"logk","logk"); b.box(9.6,2.8,1.4,4.4,"wred","wred"); b.gable(9.6,2.8,4.4,.7,"shkd","wred",axis="x",o=.35,th=.18); [b.box(.16,.1,1.4,4.4,"plkd","plkd",cx=u,cy=v) for u in np.linspace(-4.6,4.6,8) for v in (-1.44,1.44)]; b.box(2.4,.14,1.5,4.0,"plk","plk",cy=-1.45); [ring(b,u,v,.75,.62,.16,"iron2",axis="y",n=14,m=5) for u in (-3.4,-1.9,1.9,3.4) for v in (-1.2,1.2)]; [b.box(14,.16,-.0,.2,"iron2","raily",cy=v) for v in (-1.0,1.0)]; [b.box(.4,3.2,-.05,.1,"logk","logk",cx=-6.6+k*1.1) for k in range(13)]; b.names=["wred" if q=="trim" else q for q in b.names]; b.done("boxcar"); solid.append(Point(x,y).buffer(5.0))
def watertower(x,y,z,s=1.0,m="plk",roof="shkd"):
    b=B(x,y,0,z); b.T=move(0,0,0,0,0,0,s); [stick(b,(sx*2.6,sy*2.6,0),(sx*1.7,sy*1.7,7),.22,"logk",6) for sx in (-1,1) for sy in (-1,1)]
    for z0,z1,r0,r1 in ((0,3.5,2.6,2.15),(3.5,7,2.15,1.7)):
        for sg in (-1,1): stick(b,(-r0,sg*r0,z0),(r1,sg*r1,z1),.1,"logk",4); stick(b,(r0,sg*r0,z0),(-r1,sg*r1,z1),.1,"logk",4); stick(b,(sg*r0,-r0,z0),(sg*r1,r1,z1),.1,"logk",4)
        [b.box(2*r1,.2,z1-.2,z1,"logk","logk",cy=sg*r1) for sg in (-1,1)]
    b.cyl(2.9,7,7.3,"logk","plkr",n=20); b.cyl(2.5,7.3,11.4,m,m,n=20); [b.cyl(2.56,q,q+.18,"iron2","iron2",n=20) for q in (7.9,9.4,10.9)]; b.cyl(2.9,11.4,13.4,roof,roof,n=20,r1=.1); b.T=None; b.done("wtower")
def windpump(x,y,z,s=1.0):
    b=B(x,y,0,z); b.T=move(0,0,0,0,0,0,s); [stick(b,(sx*1.7,sy*1.7,0),(sx*.25,sy*.25,10),.13,"logk",5) for sx in (-1,1) for sy in (-1,1)]
    for q in (2.5,5,7.5): r=1.7-1.45*q/10; [b.box(2*r,.12,q,q+.14,"logk","logk",cy=sg*r) for sg in (-1,1)]; [b.box(.12,2*r,q,q+.14,"logk","logk",cx=sg*r) for sg in (-1,1)]
    ring(b,0,-.7,10.6,2.0,.07,"alu",axis="y",n=22,m=4)
    for k in range(14): a=k*.4488; f=[(.45*math.cos(a),-.7,10.6+.45*math.sin(a)),(2.0*math.cos(a-.1),-.78,10.6+2.0*math.sin(a-.1)),(2.0*math.cos(a+.12),-.6,10.6+2.0*math.sin(a+.12))]; b.face(f,"wcrm" if k%2 else "wred"); b.face(f[::-1],"wcrm" if k%2 else "wred")
    stick(b,(0,-.7,10.6),(0,2.4,10.6),.08,"iron2",5); b.face([(0,1.6,10.0),(0,3.4,9.7),(0,3.4,11.5),(0,1.6,11.2)],"wred"); b.face([(0,1.6,11.2),(0,3.4,11.5),(0,3.4,9.7),(0,1.6,10.0)],"wred"); b.T=None; b.done("windpump")
def wagon(x,y,yaw,z=0):
    b=B(x,y,yaw,z); b.box(4.6,2.2,.9,1.6,"plk","plkr"); vault(b,4.4,2.2,1.6,1.7,"canvw","canvw",axis="x",n=10,over=.12); [ring(b,u,v*1.25,.75,.72,.09,"logk",axis="y",n=16,m=5) for u in (-1.5,1.5) for v in (-1,1)]; [stick(b,(u,v*1.25,.75),(u+.7*math.cos(a),v*1.25,.75+.7*math.sin(a)),.04,"logk",4) for u in (-1.5,1.5) for v in (-1,1) for a in np.arange(0,6.2,.785)]; stick(b,(2.3,0,1.0),(4.6,0,.5),.08,"logk",5); b.done("wagon")
wagon(88,216,20); solid.append(Point(88,216).buffer(3)); wagon(219,232,-32) if False else None
def onrock(fn,x,y,*a,**k): z=zrock(x,y); fn(x,y,*a,z=z-.1,**k) if fn is wagon else fn(x,y,z-.1,*a,**k)
onrock(watertower,188,160,1.0); onrock(windpump,170,176,1.0); onrock(windpump,67,274,1.0); onrock(wagon,122,196,14)
b=B(147,297.6,0); [b.cyl(.2,0,8.4,"logk",cx=u,n=6) for u in (-4,0,4)]; b.box(9.6,.3,3.0,8.2,"wred","wred",cy=-.2); b.box(9.0,.34,3.3,7.9,"woch","woch",cy=-.22); b.done("board"); a=0; [letter(t,147+.5*math.sin(a),-297.6-.5*math.cos(a),z,h,a,m,d=.08,font="rye") for t,z,h,m in (("TEMPEST RIVER",6.0,.86,"wred"),("RAPIDS",4.0,1.35,"wblu"))]; solid.append(Point(147,297.6).buffer(4.6))
b=B(); [(b.cyl(.13,0,1.1,"log",cx=x+u,cy=-y,n=6),) for x,y in ((151,226.2),(184,226.4)) for u in (-1.4,1.4)]; [stick(b,(x-1.7,-y,1.0),(x+1.7,-y,1.0),.1,"log",5) for x,y in ((151,226.2),(184,226.4))]; [(b.cyl(.5,0,1.0,"plk","logk",cx=x,cy=-y,n=9),b.cyl(.52,.3,.4,"iron2",cx=x,cy=-y,n=9)) for x,y in ((144.6,227.4),(145.8,227.8),(191,227),(103.4,300),(84,222))]; b.done("street")
# ── Desert Runoff: station, then up and around the whole canyon on wooden trestles. The track always clears the rock under it
mx,my,mw,md=MINE
TRX=[(74,188.6),(92,188.6),(110,188),(128,180),(143,166),(146,148),(134,131),(112,124),(94,130),(92,146),(106,157),(128,156),(152,150),(170,142),(186,130),(200,134),(205,152),(201,172),(207,196),(202,224),(176,236.6),(146,235.6),(122,227),(100,229),(80,236),(60,250),(48,270),(56,292),(76,294),(86,276),(76,254),(58,238),(47,220),(47,203),(58,190)]   # it climbs, curls around and crosses over itself twice
def spline2(P,step=1.1):
    P=np.array(P,float); n=len(P); o=[]
    for i in range(n):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]; t=np.linspace(0,1,26,endpoint=False)[:,None]; o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    q=np.vstack(o); q=np.vstack([q,q[:1]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; m=int(s[-1]/step); u=np.linspace(0,s[-1],m,endpoint=False); return np.stack([np.interp(u,s,q[:,0]),np.interp(u,s,q[:,1])],1)
TW=spline2(TRX); nT=len(TW); hh=np.array([max(zrock(x+dx,y+dy) for dx in (-2.6,0,2.6) for dy in (-2.6,0,2.6)) for x,y in TW]); zt=hh+2.2; ist=[i for i,(x,y) in enumerate(TW) if 74<=x<=110 and 186<y<191]
DSTp=prep(U([DST.buffer(13),MYARD.buffer(3)])); zt=np.array([max(z,8.8) if DSTp.contains(Point(x,y)) and not(74<=x<=110 and 186<y<191) else max(z,2.2) for z,(x,y) in zip(zt,TW)])
for i in ist: zt[i]=2.2
DD_=np.hypot(TW[:,None,0]-TW[None,:,0],TW[:,None,1]-TW[None,:,1]); IX_=np.arange(nT); GAP_=np.abs(IX_[:,None]-IX_[None,:]); GAP_=np.minimum(GAP_,nT-GAP_); XO=[(i,j) for i in range(nT) for j in range(i+20,nT) if GAP_[i,j]>20 and DD_[i,j]<.9]; XOVER=[]
for i,j in XO:   # where the track meets itself, one of the two goes over the other
    if not any(abs(i-p)<14 for p,_,_ in XOVER): XOVER.append((i,j,1 if i<nT*.4 else 0))
print("crossings",[(tuple(np.round(TW[i]).astype(int).tolist()),k) for i,j,k in XOVER])
for _ in range(6):   # never steeper than a mine train should be
    for i,j,k in XOVER:
        o_,u_=(j,i) if k else (i,j)
        for q in range(-7,8): zt[(o_+q)%nT]=max(zt[(o_+q)%nT],zt[(u_-3)%nT:(u_+4)%nT].max()+7.6)
    for i in range(nT*2): j=i%nT; zt[j]=max(zt[j],zt[j-1]-.52*1.1) if j not in ist else zt[j]
    for i in range(nT*2,0,-1): j=i%nT; zt[j]=max(zt[j],zt[(j+1)%nT]-.62*1.1) if j not in ist else zt[j]
ker=np.hanning(23); ker/=ker.sum(); zs=np.convolve(np.r_[zt[-40:],zt,zt[:40]],ker,"same")[40:-40]; zs=np.maximum(zs,np.where(hh>.5,hh+1.3,0)); ker=np.hanning(9); ker/=ker.sum(); zs=np.convolve(np.r_[zs[-20:],zs,zs[:20]],ker,"same")[20:-20]
print("clear",[round(float(abs(zs[i]-zs[j])),1) for i,j,_ in XOVER],"top",round(float(zs.max()),1),"length",nT*1.1); Wm=np.stack([TW[:,0],-TW[:,1],zs],1); TRACKW.append(LineString([tuple(p) for p in TW]+[tuple(TW[0])]))
def frames_(W,bank=.9):
    n=len(W); T_=np.array([W[(i+1)%n]-W[i-1] for i in range(n)]); T_/=np.linalg.norm(T_,axis=1)[:,None]; C_=np.array([T_[(i+3)%n]-T_[i-3] for i in range(n)]); Up=np.array([0,0,1.0])+C_*bank*np.array([1,1,0]); Up-=(Up*T_).sum(1)[:,None]*T_; Up/=np.linalg.norm(Up,axis=1)[:,None]; return T_,Up,np.cross(T_,Up)
Tm,Um,Sm=frames_(Wm,1.1); V3=lambda v:tuple(float(q) for q in v); b=B(); b.fine=True
for i0 in range(0,nT,40): [tube(b,[V3(Wm[k%nT]+Sm[k%nT]*s*.62) for k in range(i0,min(nT,i0+40)+1)],.19,"raily",6,False) for s in (-1,1)]; [tube(b,[V3(Wm[k%nT]+Sm[k%nT]*s*.95-Um[k%nT]*.42) for k in range(i0,min(nT,i0+40)+1)],.22,"logk",4,False) for s in (-1,1)]
b.done("rails"); b=B()
for i in range(0,nT):   # ties
    c,s,u,t=Wm[i]-Um[i]*.18,Sm[i],Um[i],Tm[i]; q=[c+s*a*1.35+t*e*.2 for a,e in ((-1,-1),(1,-1),(1,1),(-1,1))]; b.face([V3(p) for p in q],"wtan" if i%4 else "log"); b.face([V3(q[0]-u*.18),V3(q[1]-u*.18),V3(q[1]),V3(q[0])],"logk"); b.face([V3(q[2]-u*.18),V3(q[3]-u*.18),V3(q[3]),V3(q[2])],"logk")
b.done("ties"); b=B(); b.fine=True; RAPp=prep(RAPIDS.buffer(4.4)); POLp=prep(U([RIVER.buffer(3.4),sbox(162.6,222,169.4,262)])); STRp=prep(desert); STRq=prep(U([DST.buffer(4.6),PASS.buffer(4)])); prev=None
for i in range(0,nT,3):   # trestle: a wooden frame every few meters, braced both ways, all the way down to the rock
    x,y,z=TW[i][0],TW[i][1],zs[i]
    if i in ist or POLp.contains(Point(x,y)) or (STRp.contains(Point(x,y)) and (i%12 or STRq.contains(Point(x,y)))) or ((GAP_[i]>14)&(DD_[i]<3.7)&(zs<zs[i])).any(): prev=None; continue
    s=np.array([Sm[i][0],Sm[i][1],0]); s/=np.linalg.norm(s); c=np.array([x,-y,0]); feet=[]; zb=z-.75
    wt=RAPp.contains(Point(x,y)); g_=min(zrock(x+s[0]*k,y-s[1]*k) for k in (-1.8,1.8)); H_t=zb-g_; 
    if H_t<.5: prev=None; continue
    sp=1.0+min(3.4,H_t*.14); ft=[c+s*sg*(1.0+(sp-1.0)) for sg in (-1,1)]; zf_=[zrock(p[0],-p[1])-.2 for p in ft]; [stick(b,V3(c+s*sg*1.0+np.array([0,0,zb])),(float(p[0]),float(p[1]),zq),.17,"logk",5) for sg,p,zq in zip((-1,1),ft,zf_)]
    stick(b,V3(c-s*1.5+np.array([0,0,zb])),V3(c+s*1.5+np.array([0,0,zb])),.18,"log",5); g0=max(zf_); lv=max(1,int((zb-g0)/4.2)); wd=lambda z_:1.0+(sp-1.0)*(zb-z_)/max(.1,zb-min(zf_))
    for k in range(lv):
        za,zc_=g0+(zb-g0)*k/lv,g0+(zb-g0)*(k+1)/lv; a0,a1=wd(za),wd(zc_); (stick(b,V3(c-s*a0+np.array([0,0,za+.2])),V3(c+s*a0+np.array([0,0,za+.2])),.11,"log",4) if k else None); stick(b,V3(c-s*a0+np.array([0,0,za+.2])),V3(c+s*a1+np.array([0,0,zc_])),.09,"log",4); stick(b,V3(c+s*a0+np.array([0,0,za+.2])),V3(c-s*a1+np.array([0,0,zc_])),.09,"log",4)
    cur=(c,s,zb,g0,wd,lv)
    if prev is not None:
        for sg in (-1,1):
            for k in range(1,min(lv,prev[5])+1): f=lambda q,kk:V3(q[0]+q[1]*sg*q[4](q[3]+(q[2]-q[3])*kk/q[5])+np.array([0,0,q[3]+(q[2]-q[3])*kk/q[5]])); (stick(b,f(prev,k),f(cur,k),.1,"log",4) if k<min(lv,prev[5]) else None); stick(b,f(prev,k-1) if k>1 else V3(prev[0]+prev[1]*sg*prev[4](prev[3])+np.array([0,0,prev[3]])),f(cur,k),.08,"log",4) if k%2 else stick(b,f(prev,k),f(cur,k-1),.08,"log",4)
    prev=cur
b.done("trestle")
def minecar(b,k):
    m="wred" if k else "iron2"
    if k==0: tube(b,[(-1.6,0,1.1),(1.2,0,1.1)],.62,"iron2",10); b.cyl(.2,1.6,2.6,"iron2","blk",cx=.8,n=8,r1=.34); b.cyl(.25,1.5,2.0,"goldh",cx=-.1,n=8); b.box(1.2,1.5,.4,2.4,"wred","blk",cx=-1.2); b.prism([(1.2,-.7),(1.9,-.2),(1.9,.2),(1.2,.7)],.2,.7,"wred","wred"); return
    b.box(2.5,1.5,.3,1.15,m,"blk"); b.box(2.6,1.6,1.0,1.18,"woch","woch"); [(b.cyl(.2,1.0,1.7,DQ.choice(("blue","white","yellow","green","orange","red")),cx=u,cy=v,n=6),ball(b,u,v,1.9,.18,.18,.21,DQ.choice(("peach","woodd","sandy")),6,4)) for u in (-.75,0,.75) for v in (-.38,.38)]
def train_(W,T_,Up,S_,i0,n,gap,fn,name="car"):
    for k in range(n):
        i=int(i0-k*gap)%len(W); b=B(); fn(b,k); o=b.done(name); o.matrix_basis=Matrix(((T_[i][0],-S_[i][0],Up[i][0],W[i][0]),(T_[i][1],-S_[i][1],Up[i][1],W[i][1]),(T_[i][2],-S_[i][2],Up[i][2],W[i][2]),(0,0,0,1)))
near_=lambda x,y:int(np.argmin(np.hypot(TW[:,0]-x,TW[:,1]-y))); train_(Wm,Tm,Um,Sm,near_(188,232),7,2.6,minecar); train_(Wm,Tm,Um,Sm,near_(112,124),7,2.6,minecar); train_(Wm,Tm,Um,Sm,near_(100,188),7,2.6,minecar)
# the station: a mine building with a headframe and an open platform
b=B(mx,my-2); b.box(mw,md-4,0,1.4,"logk","plkr",cy=-1); [b.cyl(.26,1.4,6.2,"logk",cx=u,cy=v,n=7) for u in np.linspace(-mw/2+.8,mw/2-.8,8) for v in (-md/2+2.4,md/2-4)]; b.gable(mw,md-4,6.1,3.6,"tinred" if False else "shkd","plk",0,-1,axis="x",o=1.4,th=.3); b.gable(9,8,6.4,3.4,"shkd","plk",0,-md/2+3.2,axis="y",o=.9,th=.3); b.box(11.6,.4,5.0,7.0,"wred","wred",cy=-md/2-1.0); [b.box(3,2.2,9.3,11.0,"plk","shkd",cx=u,cy=-1) for u in (-9,9)]; b.names=["logk" if q=="trim" else q for q in b.names]; b.done("mstation"); letter("DESERT RUNOFF",mx,-(my-2)-md/2-1.24,5.55,1.0,0,"wcrm",d=.1,font="rye"); solid.append(sbox(mx-mw/2-1,my-md/2-3,mx+mw/2+1,my+md/2+1))
def headframe(x,y,z,s=1.0):
    b=B(x,y,0,z); b.T=move(0,0,0,0,0,0,s); [stick(b,(sx*2.4,sy*2.4,0),(sx*1.1,sy*1.1,13),.26,"logk",6) for sx in (-1,1) for sy in (-1,1)]; [stick(b,(sx*1.1,-1.1,12.6),(sx*2.0,-7.4,0),.24,"logk",6) for sx in (-1,1)]
    for k in range(4): z0,z1=k*3.25,(k+1)*3.25; r0,r1=2.4-.325*k,2.4-.325*(k+1); [stick(b,(-r0,sg*r0,z0),(r1,sg*r1,z1),.1,"log",4) or stick(b,(r0,sg*r0,z0),(-r1,sg*r1,z1),.1,"log",4) for sg in (-1,1)]; [stick(b,(-r1,sg*r1,z1),(r1,sg*r1,z1),.14,"log",5) for sg in (-1,1)]
    b.box(3.4,3.4,13,13.3,"logk","plkr"); [ring(b,sx*.6,0,14.6,1.3,.12,"iron2",axis="x",n=20,m=5) for sx in (-1,1)]; b.gable(3.6,3.6,15.9,1.0,"shkd","plk",axis="x",o=.3,th=.15); [b.cyl(.12,13.2,15.9,"logk",cx=sx*1.6,cy=sy*1.6,n=5) for sx in (-1,1) for sy in (-1,1)]; b.names=["logk" if q=="trim" else q for q in b.names]; b.T=None; b.done("headframe")
hx_,hy_=70,204; onrock(headframe,120,170,1.1); solid.append(Point(120,170).buffer(3.6))
HO=DSW+3.3; TRL_=TRACKW[-1].buffer(3.2)   # the fronts stand behind a boardwalk on the upper side of the street
# ── the heart of Tempest Ridge: one long connected block along the top of the street. The restaurants, the trading post and the restrooms all share a covered boardwalk
HT0=DST.project(Point(130.6,227.5)); HT1=DST.project(Point(203.5,221)); HUB=[("TRADING POST",11.2,10,5.8,"wgrn","wcrm","step",1,"woch",.8),("TUMBLEWEED TACOS",11.0,9.5,5.2,"wtea","woch","arch",1,"wtea",.62),("DUST DEVIL SALOON",17.5,11.5,8.6,"wred","wcrm","step",2,"wred",.95),("PRICKLY PEAR SWEETS",12.6,9.5,5.6,"wlil","wcrm","flat",1,"wlil",.62),("RESTROOMS",9.6,9,5.0,"wtan","wblu","arch",1,"wblu",.78)]
_tw=sum(u[1] for u in HUB); print("hub",round(HT0,1),round(HT1,1),"room",round(HT1-HT0,1),"used",round(_tw,1)); hs_=min(1.08,(HT1-HT0)*.965/_tw); t_=HT0+((HT1-HT0)-_tw*hs_)/2; HTA=t_; WPOS={}; HUBP={}
dbn=lambda t0,t1,o0,o1,n=26:PC([stand(DST,t,o0)[:2] for t in np.linspace(t0,t1,n)]+[stand(DST,t,o1)[:2] for t in np.linspace(t1,t0,n)]).buffer(0); HTB=t_+_tw*hs_
b=B(); q_=dbn(HTA+.5,HTB-.5,HO+1.0,HO+9.6); block(b,q_,0,4.5,"wtan","shkd"); block(b,q_.buffer(.35),4.5,4.8,"logk","shkd"); solid.append(q_); q_=dbn(HTA-.6,HTB+.6,HO-5.0,HO+.4); block(b,q_,-.1,.28,"plkd","plkr"); b.done("hubback")
for nm,w,dd,H,wl,tr,fr,fl,aw,nh in HUB:
    w*=hs_; x,y,yw=stand(DST,t_+w/2,HO); west(x,y,yw,w+.25,dd,H,wl,tr,fr,nm,fl,False,"shk" if fl==1 else "shkd",None,"wcrm" if tr!="wcrm" else "wred",nh*(hs_**.5),False); HUBP[nm]=(round(x,1),round(y,1)); a_=math.radians(yw); b=B(x,y,yw)
    n=max(4,int(w/.85))   # the arcade roof changes color with every building, but it never stops
    for k in range(n): u0,u1=-w/2+w*k/n,-w/2+w*(k+1)/n; b.face([(u0,-5.2,3.05),(u1,-5.2,3.05),(u1,-.1,4.15),(u0,-.1,4.15)],aw if k%2 else "wcrm"); b.face([(u0,-5.2,2.95),(u1,-5.2,2.95),(u1,-.1,4.05),(u0,-.1,4.05)][::-1],"plkd")
    b.box(w,.2,2.8,3.1,tr,tr,cy=-5.05); [(b.cyl(.15,.28,2.9,tr,cx=u,cy=-4.9,n=7),stick(b,(u,-4.9,2.2),(u+.6,-4.9,2.85),.08,tr,4),stick(b,(u,-4.9,2.2),(u-.6,-4.9,2.85),.08,tr,4)) for u in np.linspace(-w/2,w/2,max(3,round(w/3.4)+1))]
    if nm=="DUST DEVIL SALOON":   # the big one: a balcony over the arcade and a bell tower
        b.box(w-1,2.3,4.15,4.4,"wcrm","plkr",cy=-1.2); b.box(w-1,.12,5.4,5.55,"wcrm","wcrm",cy=-2.3); [b.box(.1,.1,4.4,5.4,"wcrm","wcrm",cx=u,cy=-2.3) for u in np.arange(-w/2+.6,w/2-.4,.55)]; cy_=6.0; b.box(4.2,4.2,H,H+5.0,"wred","shk",cy=cy_); b.box(4.6,4.6,H+4.8,H+5.2,"wcrm","plkr",cy=cy_); [b.cyl(.17,H+5.2,H+8.0,"wcrm",cx=sx*1.8,cy=cy_+sy*1.8,n=6) for sx in (-1,1) for sy in (-1,1)]; b.cyl(.75,H+5.7,H+6.9,"goldh" if "goldh" in MATS else "brass",cy=cy_,n=12,r1=.3); b.hip(4.4,4.4,H+8.0,3.2,"shkd",cy=cy_,o=.5,th=.2); b.cyl(.06,H+11,H+12.6,"iron2",cy=cy_,n=4); win(b,0,cy_-2.12,H+1.2,1.4,2.2,"winlit","wcrm",0,True,None,True); [b.box(1.4,1.2,H-1,H+3.4,"cany","logk",cx=s_*(w/2-1.6),cy=8.6) for s_ in (-1,1)]
    if nm=="TUMBLEWEED TACOS": b.box(w-3,.3,1.2,2.7,"winlit","winlit",cy=-.35); b.box(w-2.6,.9,1.0,1.2,"plk","plkr",cy=-.6)
    if nm=="PRICKLY PEAR SWEETS": [ball(b,u,v,z,r_,r_*.6,r_*1.2,"cact",10,7) for u,v,z,r_ in ((0,3,8.6,1.5),(-1.4,3,10.2,1.0),(1.3,3,10.4,1.1))]; [ball(b,u,3,z,.36,.36,.5,"pinkl" if "pinkl" in MATS else "fl1",7,5) for u,z in ((-1.7,11.3),(-1.0,11.4),(1.1,11.7),(1.8,11.4),(.2,10.5))]
    b.cyl(.45,.28,1.2,"plk","logk",cx=-w/2+1.2,cy=-1.2,n=9); b.box(1.9,.55,.7,.85,"plk","plk",cx=w/2-2.0,cy=-1.0); b.names=[tr if q=="trim" else q for q in b.names]; b.done("hubfront"); t_+=w
solid.append(dbn(HTA,HTB,HO-.3,HO+11)); PRICKLY=HUBP["PRICKLY PEAR SWEETS"]
b=B()   # strings of lights zigzag over the street in front of it
_z=[]; ts_=np.arange(HTA+4,HTB-3,8.6)
for k,t in enumerate(ts_): o=(-DSW+.7) if k%2 else (HO-5.0); x,y,_=stand(DST,t,o); _z.append((x,y)); (b.cyl(.16,0,5.6,"logk",cx=x,cy=-y,n=7) if k%2 else b.cyl(.1,3.0,5.6,"logk",cx=x,cy=-y,n=6))
for (x0_,y0_),(x1_,y1_) in zip(_z,_z[1:]):
    P_=[(x0_+(x1_-x0_)*t,-(y0_+(y1_-y0_)*t),5.5-1.5*4*t*(1-t)*.6) for t in np.linspace(0,1,9)]; tube(b,P_,.03,"iron2",3,False); [ball(b,*p,.36,.36,.4,"lamplit",6,4) for p in P_[1:-1]]
b.done("lights")
# the rest of the old town, on both ends
WLST=[(9.5,9,5.6,"wtan","wcrm","step","ASSAY",1,False,"wblu"),(9.0,9.5,5.2,"wlil","wcrm","flat","BATHS",1,False,"wlil"),(10.5,10,5.4,"wgrn","woch","gable","HATS",1,False,None),(9.4,10,5.8,"woch","wcrm","arch","SADDLES",1,False,"wred"),(9.4,9.5,5.4,"wtan","wred","step","TELEGRAPH",1,False,None),(9.6,10,7.8,"wtea","wcrm","step","HOTEL",2,True,None),(9,9,5.4,"wred","wcrm","arch","BARBER",1,False,"wblu"),(9,9,5.2,"wblu","wcrm","gable","BANK",1,False,"wblu"),(9,9,5.4,"wtan","wred","arch","SHERIFF",1,False,None)]
t_=12.0; pathD=U([desert.difference(DST.buffer(DSW+.1)),PRM,dbn(HTA-.5,HTB+.5,HO-2,HO+11)])
for w,dd,H,wl,tr,fr,nm,fl,ba,aw in WLST:
    while t_<DST.length-3:
        x,y,yw=stand(DST,t_+w/2,HO); fp=aff.rotate(sbox(x-w/2-.2,y-dd,x+w/2+.2,y+2.6),-yw,origin=(x,y))
        if fp.intersects(TRL_) or fp.buffer(-.5).intersects(pathD) or any(fp.buffer(-1.4).intersects(q) for q in WPOS.values()): t_+=.8; continue
        west(x,y,yw,w,dd,H,wl,tr,fr,nm,fl,True,"shk" if fl==1 else "shkd",aw,"wcrm" if tr!="wcrm" else "wred",.8 if len(nm)<9 else .62 if len(nm)<14 else .46,ba); WPOS[nm]=fp; t_+=w+.5; break
print("town",list(WPOS),"hub",HUBP)
# ── natural arches, and rocks that fell off the cliffs
def rockarch(x,y,L,H,yaw):
    z=max(0,min(zrock(x+u*L/2*math.cos(math.radians(yaw)),y-u*L/2*math.sin(math.radians(yaw))) for u in (-1,1)))-.8; b=B(x,y,yaw,z); n=13
    for k in range(n+1): t=math.pi*k/n; s=1.0+.55*abs(math.cos(t))**2; b.T=move(-L/2*math.cos(t),DQ.uniform(-.4,.4),H*max(0,math.sin(t))**.8,DQ.uniform(-20,20),math.degrees(-(t-math.pi/2)) if 0<k<n else 0,DQ.uniform(-10,10)); q=L/n*1.05*s; b.box(q*1.5,q*1.5,-q*.75,q*.75,"cany","cany"); b.T=None
    b.done("arch")
rockarch(174,156,15,9,14); rockarch(62,214,12,8,-24)
b=B(); nb=0
for _ in range(2600):
    x,y=DQ.uniform(24,216),DQ.uniform(104,336); z=zrock(x,y)
    if nb<190 and z>2 and max(abs(zrock(x+u,y+v)-z) for u,v in ((1.6,0),(-1.6,0),(0,1.6),(0,-1.6)))<.7: boulder(b,x,y,DQ.choice((.5,.7,.9,1.3,2.0)),z-.15,"cany"); nb+=1
b.done("toprocks")
SHK_=[(80,316,0),(66,322,8),(92,294,-10),(50,322,0),(74,304,0),(58,308,-6)]   # pirate lookouts climb the desert cliffs right beside the village: this is where the two lands mix

# ── life up on the plateau: a prospectors' camp by the edge, an old shaft with its cart track, and a lookout over the river
def tent(x,y,yaw,z,s=1.0,m="canvw"):
    b=B(x,y,yaw,z); b.T=move(0,0,0,0,0,0,s); [b.face(f,m) for f in ([(-2.2,-2.6,0),(-2.2,2.6,0),(0,2.6,2.9),(0,-2.6,2.9)],[(2.2,2.6,0),(2.2,-2.6,0),(0,-2.6,2.9),(0,2.6,2.9)],[(2.2,2.6,0),(0,2.6,2.9),(-2.2,2.6,0)])]; b.face([(-2.2,-2.6,0),(-.5,-2.6,0),(0,-2.6,2.9)],m); b.face([(.5,-2.6,0),(2.2,-2.6,0),(0,-2.6,2.9)],m); b.face([(-.5,-2.5,0),(.5,-2.5,0),(0,-2.5,2.6)],"cavd"); stick(b,(0,-3.0,2.9),(0,3.0,2.9),.08,"logk",5); b.T=None; b.done("tent")
def shackr(x,y,yaw,z,w=6,d=5,m="plk",r="tinred"): b=B(x,y,yaw,z); b.box(w,d,0,3,m,"shkd"); b.gable(w,d,3,1.7,r,m,axis="x",o=.6,th=.18); b.box(1.2,.14,0,2.2,"woodd","woodd",cx=-w*.2,cy=-d/2-.06); b.box(1.2,.14,1.1,2.2,"winlit","logk",cx=w*.24,cy=-d/2-.06); b.names=["logk" if q=="trim" else q for q in b.names]; b.done("shack")
CAMP=[]
def flatz(x,y): z=zrock(x,y); return z if z>3 and max(abs(zrock(x+u,y+v)-z) for u,v in ((2.4,0),(-2.4,0),(0,2.4),(0,-2.4)))<1.2 else None
for fn,x,y,yw,kw in ((tent,108,142,14,{}),(tent,116,138,-20,{"s":.9}),(tent,104,136,30,{"s":.85,"m":"wcrm"}),(shackr,122,146,-8,{}),(shackr,160,178,12,{"m":"wtan"}),(tent,176,186,-16,{}),(shackr,66,268,10,{"w":7}),(tent,58,276,-24,{}),(tent,70,284,12,{"s":.9})):
    for dx,dy in [(0,0)]+[(u,v) for u in (-4,4,-8,8) for v in (-4,4,0)]:
        z=flatz(x+dx,y+dy)
        if z and not TRACKW[0].buffer(5).contains(Point(x+dx,y+dy)) and all(math.dist((x+dx,y+dy),q)>6.5 for q in CAMP): fn(x+dx,y+dy,yw,z-.15,**kw); CAMP.append((x+dx,y+dy)); break
b=B()
for x,y in ((111,146),(182,178)):
    z=flatz(x,y)
    if z: [boulder(b,x+1.1*math.cos(a),y+1.0*math.sin(a),.34,z-.05) for a in np.arange(0,6.2,.7)]; [stick(b,(x-.7*math.cos(a),-y-.7*math.sin(a),z+.1),(x+.7*math.cos(a),-y+.7*math.sin(a),z+.45),.13,"logk",5) for a in (0,1,2)]; ball(b,x,-y,z+.55,.4,.4,.6,"glowo",7,5); CAMP.append((x,y))
b.done("campfire"); print("camp",len(CAMP))

# ── room to sit down: shade roofs with picnic tables all over the plaza, benches, people-sized things
def ramada(x,y,yaw,w=7.4,d=5.6,m="wtan"):
    b=B(x,y,yaw); [b.cyl(.2,0,3.3,"logk",cx=sx*(w/2-.4),cy=sy*(d/2-.4),n=7) for sx in (-1,1) for sy in (-1,1)]; [b.box(w+1.0,.24,3.2,3.45,"logk","logk",cy=v) for v in (-d/2+.4,d/2-.4)]; n=int((w+1.2)/.55)
    for k in range(n): b.box(.40,d+1.2+DQ.uniform(-.4,.3),3.45+.05*(k%2),3.6+.05*(k%2),m if k%4 else "plk",m if k%4 else "plk",cx=-(w+1.2)/2+.55*k+.27)
    for u in (-w/4,w/4): b.box(2.4,.95,.78,.92,"plk","plkr",cx=u); [b.box(2.4,.34,.44,.54,"plk","plkr",cx=u,cy=s*.95) for s in (-1,1)]; [b.box(.14,.9,0,.8,"logk","logk",cx=u+q) for q in (-.8,.8)]
    b.done("ramada"); solid.append(Point(x,y).buffer(max(w,d)/2+.3))
RAMS=[(200,291,-18),(131,284,16),(174.6,298.4,4),(208.6,257,-60),(97.4,217.6,0),(125,244,40)]
for q in RAMS: ramada(*q)
def ptab(b,x,y): b.box(2.2,.9,.78,.92,"plk","plkr",cx=x,cy=-y); [b.box(2.2,.32,.44,.54,"plk","plkr",cx=x,cy=-y+s*.92) for s in (-1,1)]; [b.box(.14,.86,0,.8,"logk","logk",cx=x+q,cy=-y) for q in (-.75,.75)]
b=B(); [ptab(b,*q) for q in ((133,304),(158,300.4),(197,304),(214,294),(108,222),(91,223.4),(116,268),*[stand(DST,t,.6)[:2] for t in (HTA+18,HTA+24,HTA+30,HTA+36)])]; [lampw(b,x,y,3.8) for x,y in ((135,276),(150,304.6),(186,307.6),(205,284),(217,262),(112,212),(84,210),(140,315),(172,316),(204,312))]
[lampw(b,*stand(PASS,t,o)[:2],3.8) for t in np.arange(14,PASS.length-8,15) for o in (5.0,)]; b.done("plazabits")
for q in BEDS:   # a ring of red stones around every bed
    b=B(); [boulder(b,p.x,p.y,DQ.uniform(.45,.8),0,"cany") for t in np.arange(0,q.exterior.length,.85) for p in (q.exterior.interpolate(t),)]; b.done("bedrocks")
