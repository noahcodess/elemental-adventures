# ═════════ parts for Element Fire: flames, glass tanks full of fire, crooked brick houses, iron pipes
FQ=random.Random(31)
_w=open("w_copper.py").read(); exec(_w[_w.index('M("ltc"'):_w.index('BKS=(')].replace('M("ltc"','M("ltc"',1)); exec(_w[_w.index("def xframe("):_w.index("def ccar(")].replace("CQ.","FQ."))
M("flO","#ff6a16",.5,.1,1,0,emit=2.2); M("flY","#ffc23a",.5,.06,1,0,emit=2.4); M("flW","#fff0b8",.5,.03,1,0,emit=2.6); M("flR","#e23a12",.5,.12,1,0,emit=1.5); M("glow","#ff8a2a",.4,.12,1.2,0,emit=1.6); M("glow2","#ffb347",.4,.08,1.2,0,emit=1.5)
for n_,c_ in dict(ab0="#a45a44",ab1="#874638",ab2="#b5694c",ab3="#7a5a56",ab4="#94755f",ab5="#c07f5a",ab6="#6b4c46",ab7="#a88468").items(): M(n_,c_,.95,.24,.8,.5,"course",1.5)
for n_,c_ in dict(apA="#b9a98c",apB="#a39a8a",apC="#c2ad84",apD="#8f8a84").items(): M(n_,c_,.92,.22,.6,.35)
for n_,c_ in dict(as0="#56606e",as1="#6b5f66",as2="#7a6352",as3="#4d5c5c",as4="#8a5f4e").items(): M(n_,c_,.85,.2,.7,.55,"course",1.7)
for n_,c_ in dict(tp="#5a3563",tg="#2c5a45",tt="#2a6670",tr="#8c2b26",tn="#2c3c5e",tm="#b07a26",tb="#2f2723",tw="#7a4a2c").items(): M(n_,c_,.6,.14,.7,.15,spec=.4)
M("hst","#cbc1ae",.92,.2,.35,.3,"course",.8); M("hst2","#b3a894",.92,.24,.35,.3,"course",.8); M("hst3","#ded5c3",.85,.12,.4,.2); M("soot","#4a4340",.95,.3,.5,.3); M("beam","#3c2a20",.85,.2,.9,.3); M("cobr","#8f5a34",.5,.2,.5,.25,metal=.35,spec=.6); M("wfire","#f0a04a",.35,.3,1.1,0,emit=.5); M("wdk","#38444f",.2,.2,.4,0,spec=.8); M("green8","#4f8a72",.7,.22,.3,.35,"seam",.7); M("green7","#3f7a66",.7,.22,.3,.3)
M("pdk","#3a4148",.6,.14,.5,.2,spec=.45); M("pdl","#59626a",.6,.12,.5,.2,spec=.4); M("cnc","#9a9d9d",.93,.18,.25,.45); M("cnc2","#7f8384",.93,.2,.25,.45); M("hexp","#2a2f35",.7,.1); M("ltcy","#7fe3ff",.3,.02,1,0,emit=1.6); M("lith","#dff6ff",.3,.02,1,0,emit=1.5); M("bktk","#33383e",.5,.12,spec=.5); M("trkx","#c94a1a",.45,.1,.4,.05,spec=.55); M("trks","#4a5259",.5,.1,.4,.05,spec=.5); M("jrk","#6f6c6a",1,.36,.35,1.5); M("jrk2","#4f4d4e",1,.36,.35,1.5); M("jrkh","#b8522a",.9,.4,.5,1.0,emit=.35)
def clear_(m,tint,glow,k):   # clean see-through glass
    M(m,"#ffffff"); t=MATS[m].node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputMaterial"); a=t.nodes.new("ShaderNodeAddShader"); q=t.nodes.new("ShaderNodeBsdfTransparent"); q.inputs[0].default_value=(*tint,1); e=t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*glow,1); e.inputs[1].default_value=k; t.links.new(q.outputs[0],a.inputs[0]); t.links.new(e.outputs[0],a.inputs[1]); t.links.new(a.outputs[0],o.inputs[0])
clear_("gfire",(.98,.80,.56),(1.0,.42,.10),.20); clear_("gclr2",(.72,.88,.92),(.30,.62,.75),.12)
for n_,cs in dict(B=("#1747b8","#2f8cff","#8fd4ff"),G=("#12803c","#2fcf62","#b4ffb0"),V=("#5a24c4","#9a5cff","#e0c4ff"),P=("#b01a6a","#ff4fa3","#ffc2e0")).items():
    for i_,c_ in enumerate(cs): M(f"f{n_}{i_}",c_,.5,.08,1,0,emit=(1.5,2.0,2.4)[i_])
FSET={None:("flR","flO","flY"),"O":("flR","flO","flY")}; FSET.update({n_:(f"f{n_}0",f"f{n_}1",f"f{n_}2") for n_ in "BGVP"})
def flame(b,x,y,z,s=1.0,Q=FQ,col=None):   # tongues of fire: dark outside, bright inside. col: None is normal fire, B G V P are the lab's colors
    cs=FSET[col]
    for m,n,r,h in ((cs[0],3,.62,2.2),(cs[1],3,.50,2.0),(cs[2],2,.34,1.5),("flW",1,.2,.9)):
        for k in range(n):
            a=Q.uniform(0,6.28); q=(.42 if n>1 else 0)*s; u,v=x+q*math.cos(a),y+q*math.sin(a)-(.12*s if m in(cs[2],"flW") else 0); H=h*s*Q.uniform(.8,1.2); w=Q.uniform(-.35,.35)*s; tube(b,[(u,v,z),(u+w*.1,v,z+H*.18),(u+w*.5,v,z+H*.42),(u+w,v,z+H*.7),(u+w*.6,v,z+H)],[r*s*.55,r*s*.8,r*s*.62,r*s*.30,.015*s],m,7)
def brazier(b,x,y,z=0,s=1.0,leg=True):   # an iron fire bowl
    if leg: b.cyl(.5*s,z,z+.3*s,"iron2",cx=x,cy=y,n=10); b.cyl(.16*s,z+.3*s,z+1.7*s,"iron2",cx=x,cy=y,n=7); z+=1.6*s
    b.cyl(.28*s,z,z+.55*s,"iron2","coal",cx=x,cy=y,n=14,r1=.85*s); ring(b,x,y,z+.58*s,.86*s,.08*s,"cobr",n=16,m=5); flame(b,x,y,z+.45*s,.95*s)
def ftank(b,x,y,z,r,h,cap="cobr",n=16,fl=2,legs_=False,col=None):   # a glass tank with fire burning inside, in an iron cage
    if legs_: [stick(b,(x+r*.8*math.cos(a),y+r*.8*math.sin(a),z),(x+r*.8*math.cos(a),y+r*.8*math.sin(a),z+h*.3),.09*r+.05,"iron2",5) for a in (.785,2.356,3.927,5.498)]; z+=h*.28; h*=.74
    b.cyl(r*1.12,z,z+h*.12,"iron2",cap,cx=x,cy=y,n=n); b.cyl(r*.94,z+h*.13,z+h*.17,"glow","glow2",cx=x,cy=y,n=n)
    for k in range(fl): flame(b,x+(k-(fl-1)/2)*r*.62,y+(.15*r if k%2 else -.1*r),z+h*.14,min(h*.27,r*(.72 if fl==1 else .5)),FQ,col)
    for i in range(n): a0,a1=6.28318*i/n,6.28318*(i+1)/n; b.face([(x+r*math.cos(a0),y+r*math.sin(a0),z+h*.12),(x+r*math.cos(a1),y+r*math.sin(a1),z+h*.12),(x+r*math.cos(a1),y+r*math.sin(a1),z+h*.86),(x+r*math.cos(a0),y+r*math.sin(a0),z+h*.86)],"gfire",True)
    [stick(b,(x+r*1.04*math.cos(a),y+r*1.04*math.sin(a),z+h*.1),(x+r*1.04*math.cos(a),y+r*1.04*math.sin(a),z+h*.88),.05*r+.03,"iron2",5) for a in np.arange(0,6.28,6.2832/max(6,n//2))]; [ring(b,x,y,z+h*q,r*1.05,.045*r+.03,cap,n=n,m=5) for q in (.36,.62)]
    b.cyl(r*1.14,z+h*.86,z+h*.94,"iron2",cap,cx=x,cy=y,n=n); b.dome(r*1.02,z+h*.94,r*.55,cap,cx=x,cy=y,n=n,k=4); b.cyl(r*.2,z+h*.94+r*.5,z+h*.94+r*.5+h*.12,"iron2",cx=x,cy=y,n=8)
def gpipe(b,pts,r=.28,every=3.2):   # copper pipe with stretches of glowing glass in it
    P=[Vector(p) for p in pts]
    for a,c in zip(P,P[1:]):
        L=(c-a).length; d=(c-a)/max(L,1e-6); n=max(1,int(L/every))
        for k in range(n): p,q=a+d*L*k/n,a+d*L*(k+1)/n; tube(b,[tuple(p),tuple(q)],r*(.8 if k%2 else 1.0),"glow" if k%2 else "cobr",8,False); tube(b,[tuple(p-d*.12),tuple(p+d*.12)],r*1.4,"iron2",8)
    [ball(b,*p,r*1.35,r*1.35,r*1.35,"cobr",8,6) for p in P[1:-1]]
def warp(b,lean=0.0,fwd=0.0,fat=.004,wob=.22,ph=0.0,sag=.0):   # nothing here stands up straight
    b.v=[(x*(1+fat*z)+lean*z+wob*math.sin(z*.32+ph)*min(1,z/4),y-fwd*z*(1 if y<0 else .4)+wob*.4*math.sin(z*.27+ph*1.7)*min(1,z/4),z-sag*math.cos(x*.35)*(z>5)) for x,y,z in b.v]
def bayw(b,x,z,w,h,m,y=0,lit=True,out=.95):   # a bay window with small panes and its own little roof
    p=[(x-w/2,y),(x-w/2+.35,y-out),(x+w/2-.35,y-out),(x+w/2,y)]; b.prism(p,z-.5,z,m,m); b.prism(p,z,z+h,"wfire" if lit else "wdk",m); b.prism([(q[0]*1+(.12 if q[0]>x else -.12),q[1]-.12) for q in p],z+h,z+h+.35,m,m)
    b.face([(x-w/2-.2,y,z+h+1.1),(x-w/2-.1,y-out-.25,z+h+.35),(x+w/2+.1,y-out-.25,z+h+.35),(x+w/2+.2,y,z+h+1.1)],"as0")
    with Fine(b): [b.box(.1,.1,z,z+h,m,m,cx=x-w/2+.35+(w-.7)*k/4,cy=y-out-.02) for k in range(5)]; [b.box(w-.6,.1,z+h*q,z+h*q+.1,m,m,cx=x,cy=y-out-.02) for q in (.34,.67)]
def shopw(b,w,m,Q,name=None,H=3.5,door=None,lit=True):   # an old wooden shop front: a wide window with small panes, a door, a deep sign board
    b.box(w-.3,.34,0,.7,m,m,cy=-.2); b.box(w-.3,.5,H-.75,H,m,m,cy=-.26); b.box(w-.1,.7,H,H+.18,"tb","tb",cy=-.3); dx=(w/2-1.0)*(1 if Q.random()<.5 else -1) if door is None else door; ww=w-2.6; cx=-math.copysign(1.05,dx) if w>4 else 0
    if w>4: b.box(ww,.22,.7,H-.8,"wfire" if lit else "wdk","tb",cx=cx,cy=-.12)
    b.box(1.35,.3,0,H-.85,"tb","tb",cx=dx,cy=-.14); b.box(.8,.34,1.2,H-1.2,"wfire","wfire",cx=dx,cy=-.15); [b.box(.24,.42,0,H-.7,m,m,cx=u,cy=-.22) for u in (-w/2+.25,w/2-.25,cx-ww/2,cx+ww/2)]
    if w>4:
        with Fine(b): n=max(3,int(ww/.75)); [b.box(.09,.1,.7,H-.8,m,m,cx=cx-ww/2+ww*k/n,cy=-.27) for k in range(n+1)]; [b.box(ww,.1,z,z+.09,m,m,cx=cx,cy=-.27) for z in (1.35,2.0)]
    b.box(w*.66,.12,H-.62,H-.16,"tm" if m!="tm" else "tb","tb",cy=-.56)
def hsign(b,x,z,Q,s=1.0):   # a sign hanging from a curled iron arm
    m=Q.choice(("tr","tn","tg","tp","tm","tt")); stick(b,(x,0,z),(x,-1.9*s,z),.06,"iron2",4); tube(b,[(x,-.1,z-.7),(x,-.6*s,z-.5),(x,-.9*s,z-.1)],.045,"iron2",4,False); k=Q.randrange(3)
    if k==0: b.cyl(.0+.62*s,z-1.45*s,z-.25,m,m,cx=x,cy=-1.35*s,n=12) if False else ball(b,x,-1.3*s,z-.85*s,.1,.62*s,.55*s,m,10,8)
    else: b.box(.14,1.15*s,z-1.35*s,z-.2,m,m,cx=x,cy=-1.3*s); b.box(.18,.8*s,z-1.0*s,z-.55*s,"tm","tm",cx=x,cy=-1.3*s)
def crchim(b,x,y,z,h,Q,fire=0,m=None):   # a tall crooked chimney, sometimes with fire coming out
    m=m or Q.choice(("ab5","ab2","ab0","ab7")); u=Q.uniform(-.5,.5); n=3
    for k in range(n): dx,dx2=u*math.sin(k/n*3.14),0; b.box(1.25-.1*k,1.05-.08*k,z+h*k/n,z+h*(k+1)/n+.05,m,"tb",cx=x+dx,cy=y)
    b.box(1.5,1.3,z+h,z+h+.3,"apD","tb",cx=x,cy=y); [b.cyl(.2,z+h+.3,z+h+1.1,"pots",cx=x+q,cy=y,n=7) for q in (-.32,.32)]
    if fire==1: flame(b,x,y,z+h+.7,.75,Q)
    elif fire==2: [ball(b,x+.35*k+Q.uniform(-.2,.2),y+.2*k,z+h+1.5+k*.95,.45+.17*k,.45+.17*k,.4+.15*k,"puff",7,5) for k in range(5)]
HN=[0]; TUR=True
def house(x,y,yaw,w,d,H,Q,shop=True,wall=None,roof=None,back=True,name=None,kind=None,sides=(0,0)):
    """one crooked old city house. The front is local -y. H is the height of the walls"""
    b=B(x,y,yaw); HN[0]+=1; wall=wall or Q.choice(("ab0","ab1","ab2","ab3","ab4","ab5","ab6","ab7","ab0","ab2","apA","apB","apC","ab5")); tim=wall[:2]=="ap"; roof=roof or Q.choice(("as0","as1","as2","as3","as0","as4")); tr_=Q.choice(("tp","tg","tt","tr","tn","tm","tb","tb")); kind=kind or Q.choice(("front","front","side","step","hipd","front")); gh=3.7 if shop else 3.2; fl=max(1,round((H-gh)/3.3)); fh=(H-gh)/fl; j=0
    b.prism(b.rect(w,d,0,d/2),0,gh,wall if not tim else "ab6","tb")
    for f in range(fl):   # every floor leans out a bit more than the one below
        z0=gh+f*fh; j+=Q.choice((0,.28,.42)); p=[(-w/2-.06*f,-j),(w/2+.06*f,-j),(w/2+.06*f,d+j*.5),(-w/2-.06*f,d+j*.5)]; b.prism(p,z0,z0+fh+.02,wall,"tb"); b.box(w+.3,.3,z0-.12,z0+.16,"beam" if tim else "apD","beam",cy=-j-.05)
        if tim:
            n=max(2,round(w/1.7)); [b.box(.22,.12,z0,z0+fh,"beam","beam",cx=-w/2+.1+(w-.2)*k/n,cy=-j-.05) for k in range(n+1)]; [stick(b,(-w/2+.1+(w-.2)*k/n,-j-.07,z0+.2),(-w/2+.1+(w-.2)*(k+1)/n,-j-.07,z0+fh-.1),.09,"beam",4) for k in (0,n-1)]; [b.box(.22,.12,z0,z0+fh,"beam","beam",cx=-w/2+.1+(w-.2)*k/n,cy=d+j*.5+.05) for k in range(n+1)]
        nw=max(1,round(w/2.5)); bay=(f==0 or Q.random()<.25) and w>4.4 and Q.random()<.62
        if bay: bayw(b,Q.choice((-.18,0,.18))*w,z0+.9,min(3.4,w*.5),fh-1.6,tr_,-j,Q.random()<.8)
        else:
            for k in range(nw): u=-w/2+w*(k+.5)/nw; win(b,u,-j-.03,z0+.75,1.15,fh-1.5,"wfire" if Q.random()<.42 else "wdk","apD" if not tim else "beam",Q.choice((0,0,1)),True,tr_ if Q.random()<.25 else None)
        if back:
            T0=b.T if hasattr(b,"T") else None; b.T=move(0,d+j*.5,0,180); [win(b,-w/2+w*(k+.5)/nw,-.03,z0+.75,1.1,fh-1.5,"wfire" if Q.random()<.4 else "wdk","apD",0,True) for k in range(nw)]; b.T=T0
    for s_,on in zip((-1,1),sides):
        if not on: continue
        nw=max(1,round(d/2.7))
        for f in range(fl): b.T=move(s_*(w/2+.06*f+.02),d/2,0,90*s_); [win(b,-d/2+d*(q+.5)/nw,-.03,gh+f*fh+.75,1.1,fh-1.5,"wfire" if Q.random()<.42 else "wdk","apD" if not tim else "beam",0,True) for q in range(nw)]; b.box(d,.12,gh+f*fh-.1,gh+f*fh+.16,"beam" if tim else "apD","beam")
        b.T=move(s_*(w/2+.02),d/2,0,90*s_); [win(b,-d/2+d*(q+.5)/nw,-.03,1.1,1.3,1.6,"wfire" if Q.random()<.5 else "wdk","apD") for q in range(nw)]; b.T=None
    if back: T0=getattr(b,"T",None); b.T=move(0,d,0,180); b.box(1.2,.2,0,2.4,"tb","tb",cx=-w*.2,cy=-.05); win(b,w*.2,-.03,1.1,1.2,1.4,"wdk","apD"); b.T=T0
    if shop: shopw(b,w,tr_,Q,None,gh-.1,None,Q.random()<.92); hsign(b,Q.choice((-1,1))*(w/2-.3),gh+1.7,Q) if Q.random()<.75 else None
    else: b.box(1.3,.24,0,2.5,tr_,tr_,cx=-w*.22,cy=-.08); win(b,w*.2,-.03,1.1,1.5,1.5,"wfire","apD")
    yb0,yb1=-j,d+j*.5; D=yb1-yb0; cy=(yb0+yb1)/2; rh=Q.uniform(.62,.95)*(w/2 if kind in("front","step") else D/2); rh=min(rh*1.15,6.4)
    if kind in("front","step"):
        b.gable(w+.1,D,H,rh,roof,wall,0,cy,axis="y",o=.45,th=.22)
        win(b,0,yb0-.04,H+rh*.18,1.0,min(1.5,rh*.42),"wfire" if Q.random()<.6 else "wdk","apD" if not tim else "beam")
        if kind=="step": n=5; [b.box(w*(1-k/n)+.3,.5,H+rh*k/n,H+rh*(k+1)/n+.35,wall,"apD",cy=yb0+.1) for k in range(n)]; win(b,0,yb0-.16,H+rh*.12,1.0,min(1.4,rh*.4),"wfire","apD")
    elif kind=="side":
        b.gable(w+.1,D,H,rh,roof,wall,0,cy,axis="x",o=.4,th=.22)
        for k in range(max(1,round(w/3.4))): u=-w/2+w*(k+.5)/max(1,round(w/3.4)); zz=H+rh*.22; b.box(1.5,1.7,zz,zz+1.7,wall,"tb",cx=u,cy=yb0+D*.16); b.gable(1.6,1.9,zz+1.7,.9,roof,wall,u,yb0+D*.16,axis="y",o=.2,th=.14); win(b,u,yb0+D*.16-.86,zz+.3,.85,1.1,"wfire" if Q.random()<.6 else "wdk","apD")
    else: b.hip(w,D,H,rh*1.15,roof,0,cy,o=.35,th=.24,flat=.12)
    b.names=["beam" if q=="trim" else q for q in b.names]
    nr=Q.choice((1,1,2)); 
    for k in range(nr): u=Q.choice((-1,1))*w*Q.uniform(.22,.40); v=cy+Q.uniform(-.05,.32)*D; crchim(b,u,v,H-.3,rh+Q.uniform(1.2,3.6),Q,Q.choice((1,0,2,0,1)))
    if Q.random()<.24 and kind!="step": ftank(b,Q.choice((-1,1))*w*.18,cy+D*.1,H+rh*(.55 if kind=="hipd" else .35),.8,3.4+rh*.45,n=10,fl=1)
    if Q.random()<.35: s_=Q.choice((-1,1)); gpipe(b,[(s_*(w/2-.25),-j-.35,.2),(s_*(w/2-.25),-j-.35,H-.6),(s_*(w/2-.25),yb0+D*.3,H+.6)],.17,2.0)
    if TUR and Q.random()<.26:   # a round corner turret with a bent witch's hat
        s_=Q.choice((-1,1)); r_=Q.uniform(1.35,1.75); u=s_*(w/2-r_*.55); zt=H+Q.uniform(1.4,3.6); zb=gh+.2; b.cyl(.3,zb-1.3,zb,"beam",cx=u,cy=-j-.2,n=14,r1=r_*1.05); b.cyl(r_,zb,zt,wall,"tb",cx=u,cy=-j-.2,n=16)
        for zz in np.arange(zb+.9,zt-1.6,2.7): [ (b.cyl(r_+.03,zz,zz+1.5,"wfire" if Q.random()<.5 else "wdk",cx=u,cy=-j-.2,n=16) if False else None) ]; [b.box(.62,.16,zz,zz+1.5,"wfire" if Q.random()<.6 else "wdk","apD",cx=u+q*r_*.55,cy=-j-.2-r_*(.99 if q==0 else .86)) for q in (-1,0,1)]; ring(b,u,-j-.2,zz-.25,r_+.05,.09,"apD",n=16,m=4)
        hh=Q.uniform(4.2,6.4); bd=Q.uniform(-.9,.9); tube(b,[(u,-j-.2,zt-.1),(u,-j-.2,zt+.25),(u+bd*.2,-j-.1,zt+hh*.4),(u+bd*.6,-j,zt+hh*.72),(u+bd*1.3,-j,zt+hh)],[r_*1.3,r_*1.22,r_*.66,r_*.3,.05],roof,16)
    a_=Q.uniform(.03,.115)*Q.choice((-1,1)); warp(b,a_,Q.uniform(-.01,.045),Q.uniform(0,.012),Q.uniform(.15,.45),Q.uniform(0,6)); return b.done("house")
def row(P0,P1,Q,d=(9,11),H=(8,15),w=(5,8.4),shop=True,off=0,back=True,jit=.55,walls=None):
    """houses side by side from P0 to P1 along the street, fronts on the right side of travel (as seen on the plan: down when going left to right)"""
    (x0,y0),(x1,y1)=P0,P1; L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux; yaw=math.degrees(math.atan2(-uy,ux)); t=0; last=None; ws=[]
    while t<L-3: a=min(Q.uniform(*w),L-t); a=L-t if L-t-a<3.6 else a; ws.append(a); t+=a
    t=0
    for i,a in enumerate(ws):
        h=Q.uniform(*H); h=h if last is None or abs(h-last)>1.6 else h+(2.4 if h<(H[0]+H[1])/2 else -2.4); last=h; D=Q.uniform(*d); o=Q.uniform(-jit,jit)+off; c=t+a/2; X,Y=x0+ux*c+nx*o,y0+uy*c+ny*o
        house(X,Y,yaw+Q.uniform(-4.2,4.2),a+.3,D,h,Q,shop,back=back,wall=walls[i%len(walls)] if walls else None,sides=(i==0,i==len(ws)-1)); t+=a
    solid.append(PC([(x0+nx*1.2,y0+ny*1.2),(x1+nx*1.2,y1+ny*1.2),(x1-nx*d[1],y1-ny*d[1]),(x0-nx*d[1],y0-ny*d[1])]))
def flamp(x,y,z=0,h=4.2,arms=1):   # street lamps burn real fire here
    b=B(); b.cyl(.36,z,z+.6,"iron2",cx=x,cy=-y,n=8,r1=.2); b.cyl(.11,z+.6,z+h,"iron2",cx=x,cy=-y,n=6); q_=[(0,0)] if arms==1 else [(-.85,0),(.85,0)]
    if arms>1: b.box(1.9,.1,z+h-.5,z+h-.38,"iron2",cx=x,cy=-y)
    for u,v in q_: zz=z+h-(.35 if arms>1 else 0); b.cyl(.2,zz,zz+.8,"gfire","gfire",cx=x+u,cy=-y,n=6,r1=.36); flame(b,x+u,-y,zz+.06,.30); b.cyl(.46,zz+.8,zz+1.15,"iron2",cx=x+u,cy=-y,n=6,r1=.07); b.cyl(.26,zz-.1,zz,"cobr",cx=x+u,cy=-y,n=8)
    b.done("flamp")
def people(cx,cy,sx,sy,n,area,z=0):
    b=B(); k=0
    for _ in range(n*4):
        x,y=FQ.gauss(cx,sx),FQ.gauss(cy,sy); p=Point(x,y)
        if k>=n: break
        if area.contains(p) and not any(q.contains(p) for q in solid): k+=1; b.cyl(.22,z,z+1.15,FQ.choice(("blue","red","white","yellow","green","orange","teal")),cx=x,cy=-y,n=6); ball(b,x,-y,z+1.36,.19,.19,.22,FQ.choice(("peach","woodd","sandy")),6,4)
    b.done("people")
def way(l,x,y): t=l.project(Point(x,y)); a,c=l.interpolate(max(0,t-1.5)),l.interpolate(min(l.length,t+1.5)); m=l.interpolate(t); d=math.hypot(c.x-a.x,c.y-a.y); return m.x,m.y,(c.x-a.x)/d,(c.y-a.y)/d
def across(l,x,y): X,Y,dx,dy=way(l,x,y); px_,py_=-dy,dx; s_=1 if px_>=0 else -1; return X,Y,math.degrees(math.atan2(-py_*s_,px_*s_))
def sgn(t,x,y,z,h,yaw=0,mat="glow2",font="cinzel",d=.14): return letter(t,x,-y,z,h,math.radians(yaw),mat,d=d,font=font)
def board(x,y,w,t,z,h,yaw=0,m="tb",mat="glow2",font="cinzel",k=1.75,rim="cobr"):
    b=B(x,y,yaw); b.box(w,.4,z,z+h*k,m,m,cy=-.3); [b.box(w+.35,.52,q,q+.18,rim,rim,cy=-.3) for q in (z-.08,z+h*k)]; b.done("board"); a=math.radians(yaw); sgn(t,x+.56*math.sin(a),y+.56*math.cos(a),z+h*.38,h,yaw,mat,font)
for n_,c_ in dict(steelg="#7d868c",brass="#c9a04a",flamex="#ff8a2a").items():
    if n_ not in MATS: M(n_,c_,.45,.12,.5,.1,metal=.3,spec=.6)
def frus(b,w,d,z0,z1,ins,m,top=None,cx=0,cy=0):   # a sloping mansard roof
    p,q=b.rect(w,d,cx,cy),b.rect(w-2*ins,d-2*ins,cx,cy)
    for i in range(4): j=(i+1)%4; b.face([(*p[i],z0),(*p[j],z0),(*q[j],z1),(*q[i],z1)],m)
    b.face([(*k,z1) for k in q],top or m)
def grandwall(b,x0,x1,y,z0,fl,fh,Q,lit=.6,step=3.4,cols=True):   # rows of tall stone windows on a wall facing the street
    n=max(1,round((x1-x0)/step)); st=(x1-x0)/n
    for f in range(fl):
        z=z0+f*fh; b.box(x1-x0+.3,.34,z-.16,z+.18,"hst3","hst3",cx=(x0+x1)/2,cy=y-.1)
        for k in range(n):
            u=x0+st*(k+.5); L=Q.random()<lit; win(b,u,y-.03,z+.7,1.55,fh-1.6,"wfire" if L else "wdk","hst3",1 if f%2==0 else 2 if False else 0,True)
            if not L and Q.random()<.3: stick(b,(u-.8,y-.3,z+.9),(u+.8,y-.3,z+fh-1.2),.09,"beam",4)
            if Q.random()<.16: b.box(2.3,.9,z+.1,z+.4,"hst3","hst3",cx=u,cy=y-.5); [stick(b,(u-1.1+2.2*q/6,y-.92,z+.4),(u-1.1+2.2*q/6,y-.92,z+1.25),.05,"iron2",4) for q in range(7)]; stick(b,(u-1.1,y-.92,z+1.25),(u+1.1,y-.92,z+1.25),.07,"iron2",4)
        if cols:
            for k in range(n+1): b.box(.5,.3,z,z+fh,"hst3","hst3",cx=x0+st*k,cy=y-.08)
def crack(b,pts,w=.34):   # a crack in the stone with fire behind it
    n=len(pts)-1; Pp=lambda o:[(x,y-o,z) for x,y,z in pts]; tube(b,Pp(-w*.7),[w*(1.1+.9*math.sin(3.1*i/n)) for i in range(n+1)],"soot",5,False); tube(b,Pp(w*.75),[w*(.45+.45*math.sin(3.1*i/n)) for i in range(n+1)],"flO",5,False); tube(b,Pp(w*1.35),[w*.4*(.4+.6*math.sin(3.1*i/n)) for i in range(n+1)],"flW",5,False)
def dormer(b,u,y,z,Q,w=1.9): b.box(w,2.4,z,z+2.5,"hst","hst3",cx=u,cy=y+1.0); b.gable(w+.2,2.7,z+2.5,1.2,"green8","hst",u,y+1.0,axis="y",o=.25,th=.16); win(b,u,y-.23,z+.4,1.05,1.7,"wfire" if Q.random()<.7 else "wdk","hst3",0)

# ═════════ second version: curved rows, signs that follow a round wall, plain ride buildings, coal rock, the land's fence
for n_,c_ in dict(bst="#a78d6c",bst2="#8f785c",bst3="#c9b08a",tcA="#c0693f",tcB="#a85634",tcC="#d08a58",tcD="#8c4a30").items(): M(n_,c_,.92,.22,.35,.3,"course",.8)
M("tile","#9a4a2e",.85,.2,.7,.5,"row",.9); M("tile2","#7d3f2c",.85,.2,.7,.5,"row",.9); M("brz","#5b4a3c",.5,.2,.5,.25,"seam",.8,.5,.3); M("mroof","#474d55",.7,.12,.3,.25,"seam",.55); M("mroof2","#565047",.7,.12,.3,.25,"seam",.55)
M("cl0","#24262b",.55,.35,.5,1.4,spec=.5); M("cl1","#33363d",.55,.35,.5,1.4,spec=.5); M("cl2","#44484f",.6,.3,.5,1.2,spec=.5); M("clh","#d9531c",.8,.4,.6,.8,emit=1.0); M("lbw","#c3c8ca",.8,.1,.3,.2); M("lbg","#8b9296",.85,.14,.3,.3); M("lbd","#4b5258",.7,.12,.4,.2); M("hzy","#e0a92e",.6,.12,.5,.1); M("orl","#ff7a22",.4,.05,1,0,emit=1.7); M("grl","#46e07a",.4,.05,1,0,emit=1.5); M("vil","#9a6cff",.4,.05,1,0,emit=1.6); M("lblk","#2b2f34",.5,.12,spec=.5)
def rowarc(a0,a1,Q,e=4,d=(8.4,9.6),H=(11,18),w=(4.8,7),shop=True,walls=None):   # houses that follow the curve of the plaza and face the fire in the middle
    t=np.radians(np.linspace(a0,a1,200)); P_=[(PLX+(36+e)*math.cos(q),PLY+(28+e)*math.sin(q)) for q in t]; l=LineString(P_); L=l.length; ws=[]; s=0
    while s<L-3: a=min(Q.uniform(*w),L-s); a=L-s if L-s-a<3.6 else a; ws.append(a); s+=a
    s=0; last=None
    for i,a in enumerate(ws):
        p,q=l.interpolate(s+.1),l.interpolate(min(L,s+a-.1)); D=math.hypot(q.x-p.x,q.y-p.y); ux,uy=(q.x-p.x)/D,(q.y-p.y)/D; h=Q.uniform(*H); h=h if last is None or abs(h-last)>1.6 else h+(2.6 if h<sum(H)/2 else -2.6); last=h; dd=Q.uniform(*d)
        house((p.x+q.x)/2,(p.y+q.y)/2,math.degrees(math.atan2(-uy,ux))+Q.uniform(-2,2),a+.5,dd,h,Q,shop,back=True,sides=(i==0,i==len(ws)-1)); nx,ny=-uy,ux; solid.append(PC([(p.x+nx,p.y+ny),(q.x+nx,q.y+ny),(q.x-nx*dd,q.y-ny*dd),(p.x-nx*dd,p.y-ny*dd)])); s+=a
from PIL import ImageFont as _IF
def arctext(t,cx,cy,r,z,h,mid,mat="glow2",font="cinzel",d=.14,sp=1.05):   # a sign on a round wall. mid is where its middle points: 0 right, 90 down, 180 left (plan)
    f=_IF.truetype(f"tex/{font}.ttf" if font else "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",200); k=h*1.42/200; W_=[f.getlength(c)*k*sp for c in t]; s=-sum(W_)/2
    for c,w in zip(t,W_):
        a=math.radians(mid-math.degrees((s+w/2)/r)); s+=w
        if c!=" ": sgn(c,cx+r*math.cos(a),cy+r*math.sin(a),z,h,90-math.degrees(a),mat,font,d)
def arcband(b,cx,cy,r,z0,z1,a0,a1,m,th=.4,n=None):   # a curved beam. Angles like arctext; cx, cy are plan numbers relative to b
    n=n or max(3,int(abs(a1-a0)/5)); A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]
    for p,q in zip(A,A[1:]): b.prism([(cx+r*math.cos(q),-(cy+r*math.sin(q))),(cx+r*math.cos(p),-(cy+r*math.sin(p))),(cx+(r-th)*math.cos(p),-(cy+(r-th)*math.sin(p))),(cx+(r-th)*math.cos(q),-(cy+(r-th)*math.sin(q)))][::(1 if a1>a0 else -1)],z0,z1,m,m)
def showbox(x0,y0,x1,y1,H,wall="ab1",roof="mroof",trim="apD",win_=True,mon=2,Q=FQ):   # a ride building: a big plain box, with just enough of the land on it
    b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; b.prism(b.rect(w,d,0,d/2),0,H,wall,roof); b.rim(b.rect(w,d,0,d/2),H,.8,1.1,trim); n=max(3,round(w/6.2)); b.box(w+.4,.4,0,1.0,trim,trim,cy=-.05); b.box(w+.4,.36,H*.62,H*.62+.35,trim,trim,cy=-.06)
    for i in range(n+1): b.box(1.0,.6,0,H,wall,trim,cx=-w/2+w*i/n,cy=-.1)
    if win_:
        for i in range(n):
            u=-w/2+w*(i+.5)/n; r_=w/n*.30; P_=[(u-r_*math.cos(t),-.05,H*.36+r_*math.sin(t)) for t in np.linspace(0,math.pi,9)]; b.face(P_+[(u+r_,-.05,1.2),(u-r_,-.05,1.2)],trim)
            for q in (-1,0,1): b.box(w/n*.17,.14,H*.72,H*.88,"wdk" if Q.random()<.7 else "wfire","iron2",cx=u+q*w/n*.24,cy=-.06)
    for k in range(mon):   # long low roof vents, broken up so it doesn't read as one slab
        v=d*(k+.5)/mon
        for u,ww in ((-w*.24,w*.30),(w*.17,w*.40)) if k%2 else ((-w*.16,w*.44),(w*.26,w*.24)): b.box(ww,2.6,H,H+1.5,"iron2","iron2",cx=u,cy=v); b.gable(ww,3.0,H+1.5,1.0,roof,"iron2",u,v,axis="x",o=.3,th=.16); [b.box(1.3,.12,H+.4,H+1.2,"wdk","wdk",cx=u-ww/2+ww*(q+.5)/6,cy=v-1.34) for q in range(6)]
    [b.box(.34,d-1.8,H,H+.5,trim,trim,cx=-w/2+w*q/4,cy=d/2) for q in (1,2,3)]   # fire walls across the roof
    for q in range(3): u,v=-w*.38+w*.38*q,d*(.30+.2*((q*2)%3)); b.box(1.5,1.3,H,H+5.4,wall,"tb",cx=u,cy=v); b.box(1.9,1.7,H+5.4,H+5.8,trim,"tb",cx=u,cy=v)
    [b.ac(sx*w*.41,d*q,H+.1,2.6,2.2,1.4) for sx in (-1,1) for q in (.25,.5,.75)]; b.names=["beam" if q=="trim" else q for q in b.names]; b.done("showbox"); solid.append(sbox(x0-.6,y0-.6,x1+.6,y1+1))
def crag(x,y,r,h,seed,z=0,hot=None):   # one sharp blade of coal, leaning, sometimes with fire in its cracks
    q_=random.Random(seed); b=B(x,y); m=q_.choice((5,6,6,7)); lx,ly=q_.uniform(-.45,.45)*r,q_.uniform(-.25,.35)*r; ph=q_.uniform(0,6); f=[q_.uniform(.78,1.18) for _ in range(m)]; g_=[q_.uniform(.8,1.15) for _ in range(m)]; hot=q_.random()<.34 if hot is None else hot
    o=[(r*f[k]*math.cos(ph+6.283*k/m),r*f[k]*.86*math.sin(ph+6.283*k/m),z-1.0) for k in range(m)]; w=[(lx*.4+r*.80*g_[k]*math.cos(ph+.2+6.283*k/m),ly*.4+r*.70*g_[k]*math.sin(ph+.2+6.283*k/m),z+h*q_.uniform(.30,.52)) for k in range(m)]; e=[(lx+r*.34*g_[k]*math.cos(ph+.3+6.283*k/m),ly+r*.30*g_[k]*math.sin(ph+.3+6.283*k/m),z+h*q_.uniform(.70,.90)) for k in range(m)]; tp=(lx*1.5+q_.uniform(-.1,.1)*r,ly*1.5,z+h); hk=q_.randrange(m)
    for k in range(m):
        j=(k+1)%m; mt=("cl0","cl1","cl2")[(k*2+seed)%3]; b.face([o[k],o[j],w[j]],mt); b.face([o[k],w[j],w[k]],("cl1","cl2","cl0")[(k+seed)%3]); b.face([w[k],w[j],e[j]],("cl2","cl0","cl1")[(k+seed)%3]); b.face([w[k],e[j],e[k]],mt); b.face([e[k],e[j],tp],("cl1","cl2")[k%2])
    if hot:   # the glowing seam runs down the side you can see
        for k in range(m):
            a=ph+6.283*k/m
            if math.sin(a)<-.1 and q_.random()<.75: P_=[Vector(e[k]),Vector(w[k]),Vector(o[k])]; c_=Vector((lx*.5,ly*.5,0)); P_=[p+(p-Vector((c_.x,c_.y,p.z))).normalized()*.06 for p in P_]; tube(b,[tuple(p) for p in P_],[.07*r**.5,.17*r**.5,.10*r**.5],"clh",5)
    b.done("crag")
def sfence(line,H=2.9,step=4.2,lc="orl"):   # the land's fence: a small version of the main gates
    line=line if hasattr(line,"length") else LineString(line); n=max(1,round(line.length/step)); P_=[line.interpolate(line.length*i/n) for i in range(n+1)]; b=B()
    for i,p in enumerate(P_): b.box(.42,.42,0,H+.3,"pdk","pdk",cx=p.x,cy=-p.y); b.box(.8,.8,0,.5,"cnc2","cnc",cx=p.x,cy=-p.y)
    for i,(p,q) in enumerate(zip(P_,P_[1:])):
        a,c=(p.x,-p.y),(q.x,-q.y); [stick(b,(*a,z),(*c,z),r,"pdk",4) for z,r in ((.55,.10),(H-.1,.13),(H*.62,.08))]; stick(b,(*a,.34),(*c,.34),.07,lc,4)
        if i%3==1: stick(b,(*a,.6),(*c,H*.62),.09,"pdl",4); stick(b,(*c,.6),(*a,H*.62),.09,"pdl",4)
        else: [stick(b,(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t,.55),(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t,H-.1),.045,"pdl",4) for t in np.linspace(.08,.92,8)]
    b.done("sfence")
def scanner(b,x,y,c="orl",m="lblk",yaw=0):
    T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move(x,y,0,yaw); b.box(.5,1.5,0,1.15,m,"steelg"); b.box(.34,.5,1.15,1.35,"steelg",c,cy=-.3); b.cyl(.06,1.15,1.75,m,cy=.4,n=5); ball(b,0,.4,1.85,.13,.13,.13,c,6,4); b.T=T0
def ctable(b,x,y,m="tr",um=True):   # an iron cafe table
    b.cyl(.62,.72,.8,"woodd","wood",cx=x,cy=-y,n=12); b.cyl(.07,0,.72,"iron2",cx=x,cy=-y,n=5); [b.box(.42,.42,.4,.5,"beam","beam",cx=x+1.05*math.cos(a),cy=-y+1.05*math.sin(a)) for a in (.6,2.2,3.7,5.3)]; [b.box(.42,.08,.5,.95,"beam","beam",cx=x+1.25*math.cos(a),cy=-y+1.25*math.sin(a)) for a in (.6,2.2)]
