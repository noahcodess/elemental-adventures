# ═════════ Blackwater Bay: the plank halls of Blackwater Expedition, its two drops, the crooked village, the ships and the Captain's dock
PQ=random.Random(15); M("spw","#e3f3f5",.4,.05,1,0); M("spw2","#b9dfe5",.4,.05,1,0); M("sailk","#3d4149",.9,.12,.8,.3,"row",.5)
if "plk" not in MATS: exec(open("w_desert.py").read().split("def yaw_to")[0]); exec("def yaw_to"+open("w_desert.py").read().split("def yaw_to")[1].split("# ── the loading island")[0])
for i,c in enumerate(("#a97a48","#9a6c3e","#b98a55","#8c6036")): M(f"pk{i}",c,.9,.22,.9,.5,"seam",1.2)
M("thc","#c69c58",.98,.25,1.2,.9,"seam",1.6); M("rtil","#a8392f",.88,.2,.9,.55,"course",1.1); M("rtil2","#8c2f2a",.88,.2,.9,.55,"course",1.1); M("plas","#dcc79c",.95,.12,.6,.25); M("plas2","#c9ab7a",.95,.14,.6,.25); M("stn","#8f877a",1,.26,.5,.9,"course",.9); M("blks","#26282d",.85,.12,.6,.2); M("blkh","#3a332f",.85,.2,.6,.3,"course",.9); M("redc","#a8262c",.85,.1); M("bone","#efe8d6",.7,.06); M("slide","#c9d3d8",.3,.12,.5,.1,spec=.6); M("slidew","#eaf7fa",.25,.05,1,0,emit=.12,spec=.8)
def pkr(): return f"pk{PQ.choice((0,0,1,1,2,3))}"
def skull(b,x,y,z,s,yaw=0):   # a simple white skull and crossed bones, facing the front of whatever it hangs on
    T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move(x,y,z,yaw); F=lambda P_,m,o:b.face([(u*s,-o,v*s) for u,v in P_],m)
    F([(.62*math.cos(t),.25+.55*math.sin(t)) for t in np.linspace(0,6.283,15)[:-1]],"bone",.03); F([(-.32,-.55),(.32,-.55),(.32,0),(-.32,0)],"bone",.032); [F([(c+.17*math.cos(t),.16+.17*math.sin(t)) for t in np.linspace(0,6.283,9)[:-1]],"blks",.045) for c in (-.25,.25)]
    for sg in (-1,1): F([(-1.0*sg-.08,-1.05),(-1.0*sg+.08,-1.2),(1.0*sg+.08,-.42),(1.0*sg-.08,-.27)][::sg],"bone",.028)
    b.T=T0
def flagp(b,x,y,z,h=5,w=2.6,yaw=0,m="blks",sk=True):   # a black flag on a pole
    b.cyl(.1,z,z+h,"logk",cx=x,cy=y,n=6); c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); H=w*.66; P=lambda u,v:(x+u*w*c,y+u*w*s-.25*math.sin(u*5),z+h-v*H-.16*math.sin(u*4))
    for i in range(5):
        for d_ in (1,-1): f=[P(i/5,1),P((i+1)/5,1),P((i+1)/5,0),P(i/5,0)][::d_]; b.face(f,m)
    if sk: q=P(.5,.45); skull(b,q[0]+.05,q[1]-.12,q[2],w*.24,yaw)
def vhall(x,y,yaw,w,L,H,z0=0,rise=.42,front=True,deck=True,posts=True,wall=None,over=1.0):   # a long hall with a round roof of loose planks. Local y runs along it, the open end faces the front
    b=B(x,y,yaw); r=w/2+over; h=(w/2)*rise*2; n=11; zt=z0+H
    if deck: b.box(w,L,z0-.3 if z0 else 0,z0+.3,"plkd","plkr")
    if wall: b.box(w-.8,L-1.2,z0,zt+.2,wall,wall)
    ys=-L/2-over
    while ys<L/2+over:   # one row of planks at a time, every row a little different
        d=PQ.uniform(.55,.85); dz=PQ.uniform(0,.16); dr=PQ.uniform(-.12,.16)
        for i in range(n):
            a0,a1=math.pi*i/n,math.pi*(i+1)/n; p=lambda a,q:((r+dr)*-math.cos(a),q,zt-.35+dz+(h+dr)*math.sin(a)**.9 if math.sin(a)>0 else zt-.35+dz); m=pkr() if i%3 else pkr(); b.face([p(a0,ys),p(a1,ys),p(a1,ys+d*.94),p(a0,ys+d*.94)],m)
            if ys+d>=L/2+over or ys<=-L/2-over+.01: pass
        b.face([(p_[0],ys,p_[2]) for p_ in [((r+dr)*-math.cos(t),0,zt-.35+dz+(h+dr)*max(0,math.sin(t))**.9) for t in np.linspace(0,math.pi,n+1)]][::1],"logk") if ys<=-L/2-over+.01 and False else None
        ys+=d
    for yb in np.arange(-L/2-over*.4,L/2+over,3.4): tube(b,[((r+.14)*-math.cos(t),yb,zt-.25+(h+.16)*max(0,math.sin(t))**.9) for t in np.linspace(0,math.pi,n+1)],.15,"logk",5,False)
    b.face([(-(r-.6)*math.cos(t),-L/2+1.5,zt-.4+(h-.3)*max(0,math.sin(t))) for t in np.linspace(math.pi,0,13)][::-1],"cavd" if not wall else "plkd")
    if posts:
        k=max(2,round(L/4)); [b.cyl(.26,(0 if z0 else 0),zt,"logk",cx=s*(w/2-.3),cy=v,n=7) for s in (-1,1) for v in np.linspace(-L/2+.4,L/2-.4,k+1)]
        if z0>2: [(stick(b,(s*(w/2-.3),v,z0*.15),(s*(w/2-.3),v+L/k,z0*.9),.13,"log",5),stick(b,(-(w/2-.3),v,z0*.2),(w/2-.3,v,z0*.9),.13,"log",5)) for s in (-1,1) for v in np.linspace(-L/2+.4,L/2-.4-L/k,k)]
    for s in (-1,1): tube(b,[(s*(w/2-.1),-L/2,z0+1.2),(s*(w/2-.1),L/2,z0+1.2)],.1,"log",5); [b.box(.12,.12,z0+.2,z0+1.2,"log","log",cx=s*(w/2-.1),cy=v) for v in np.arange(-L/2,L/2,1.1)]
    if front: tube(b,[(-w/2,-L/2-.1,z0+1.2),(w/2,-L/2-.1,z0+1.2)],.1,"log",5); [b.box(.12,.12,z0+.2,z0+1.2,"log","log",cx=u,cy=-L/2-.1) for u in np.arange(-w/2,w/2,.9)]
    return b
def phouse(x,y,yaw,w,d,H,wall="plk",roof="pk",name=None,lean=0,fl=1,base="stn",jet=.5,ch=False,sign_=None,z=0):   # a crooked house: stone or plank below, a timber floor that leans out over the street, a steep roof
    b=B(x,y,yaw,z); q=b.rect(w,d,0,d/2); sh_=math.tan(math.radians(lean)); h1=3.0
    b.prism(q,0,h1,base,"plkd"); w2,d2=w+jet,d+jet; b.prism(b.rect(w2,d2,0,d/2),h1,H,wall,"plkd"); rh=w*.62
    for u in (-w2/2,-w2/6,w2/6,w2/2): b.box(.22,.14,h1,H,"logk","logk",cx=u,cy=-jet/2-.05)
    for z in (h1+.05,H-.12): b.box(w2,.16,z-.1,z+.14,"logk","logk",cy=-jet/2-.06)
    [stick(b,(s*w2/2,-jet/2-.08,h1),(s*w2/6,-jet/2-.08,H),.09,"logk",4) for s in (-1,1)]
    b.box(1.35,.18,.1,2.5,"logk","woodd",cx=-w*.2,cy=-.08); b.box(1.0,.2,.1,2.3,"woodd","woodd",cx=-w*.2,cy=-.1); win(b,w*.24,-.02,.95,1.1,1.3,"winlit","logk",0,True,None,True); [win(b,u,-jet/2-.02,h1+.7,.95,1.4,"winlit" if PQ.random()<.7 else "glassd","logk",0,True,None,True) for u in ((-w*.24,w*.24) if w>5.5 else (0,))]
    if roof=="pk":   # loose planks
        o=.7; sl=math.hypot(w2/2+o,rh); n=max(4,int((d2+1.2)/.62))
        for s in (-1,1):
            for k in range(n): y0=d/2-(d2+1.2)/2+(d2+1.2)*k/n; dz=PQ.uniform(0,.14); ex=PQ.uniform(-.2,.35); m=pkr(); e=(s*(w2/2+o+ex),H-(o+ex)*rh/(w2/2)+dz); t=(0,H+rh+dz); f=[(e[0],y0,e[1]),(e[0],y0+(d2+1.2)/n*.95,e[1]),(t[0],y0+(d2+1.2)/n*.95,t[1]),(t[0],y0,t[1])]; b.face(f if s>0 else f[::-1],m)
        [b.face([(-w2/2,v,H),(w2/2,v,H),(0,v,H+rh)][::(1 if v<d/2 else -1)],wall) for v in (-jet/2,d+jet/2)]; tube(b,[(0,-jet/2-.8,H+rh+.1),(0,d+jet/2+.8,H+rh+.1)],.16,"logk",6)
    else: b.gable(w2,d2,H,rh,roof,wall,0,d/2,axis="y",o=.55,th=.22)
    if ch: b.box(1.1,1.0,H,H+rh+1.2,"stn","blk",cx=w*.3,cy=d*.55)
    [b.box(.3,.3,2.1,2.7,"lamplit","iron2",cx=u,cy=-.5) for u in (-w*.2+1.1,)]
    if name: a=math.radians(yaw); b.box(min(w+.4,len(name)*.52+.8),.16,h1-.55,h1+.45,"logk","logk",cy=-jet/2-.22); letter(name,x+(jet/2+.36)*math.sin(a),-y-(jet/2+.36)*math.cos(a),h1-.32,.56,a,"bone",d=.08,font="rye")
    b.names=["logk" if n_=="trim" else n_ for n_ in b.names]; b.done("phouse"); solid.append(aff.rotate(sbox(x-w/2-.6,y-d-.6,x+w/2+.6,y+1.2),-yaw,origin=(x,y)))
def barrels(b,x,y,n=3,z=0):
    for k in range(n): u,v=x+PQ.uniform(-1.1,1.1),y+PQ.uniform(-.8,.8); (b.cyl(.42,z,z+1.0,"plk","logk",cx=u,cy=-v,n=9),b.cyl(.45,z+.25,z+.34,"iron2",cx=u,cy=-v,n=9),b.cyl(.45,z+.68,z+.77,"iron2",cx=u,cy=-v,n=9)) if PQ.random()<.6 else b.box(.95,.95,z,z+.9,"plk","plkd",cx=u,cy=-v)
def boat_(x,y,yaw,z=.1,full=True):   # the ride's boats: long plank boats with rows of guests
    b=B(x,y,yaw,z); b.T=move(0,0,1.0); hull(b,3.4,1.15,1.1,(("logk",0,.7),("pk2",.7,1)),"plkd",n=12,m=6,sheer=.28,stern=.9); b.T=None
    for u in (-1.9,-.8,.3,1.4): b.box(.35,1.7,.7,1.25,"plk","plk",cx=u); [(b.cyl(.2,1.0,1.65,PQ.choice(("blue","red","white","yellow","green","orange")),cx=u+.35,cy=v,n=6),ball(b,u+.35,v,1.85,.18,.18,.21,PQ.choice(("peach","woodd","sandy")),6,4)) for v in (-.45,.45) if full]
    b.done("rboat")
def pship(x,y,yaw,S,z=0,sail="blks",body=("blkh","logk","pk1"),wreck=False,deck="plkr",tilt=0,masts=((-11,24),(1.5,29),(13,22))):   # a big old sailing ship. The wreck has torn sails and bare masts
    b=B(x,y,yaw,z); L,W=22*S,5.2*S; TT0=move(0,0,4.4*S,0,0,tilt); b.T=TT0; hull(b,L,W,5.0*S,((body[0],0,.42),(body[1],.42,.52),(body[2],.52,.7),(body[1],.7,.76),(body[0],.76,.95),(body[1],.95,1)),deck,n=26,m=14,sheer=.34,stern=.84)
    b.box(8.4*S,7.4*S,-.4,3.0*S,body[2],deck,cx=-15.4*S); b.wins(b.rect(8.4*S,7.4*S,-15.4*S),.5*S,2.6*S,1,1.9*S,"glassw" if not wreck else "blk","goldh" if not wreck else "logk",.55,.7); b.rim(b.rect(8.4*S,7.4*S,-15.4*S),3.0*S,.24*S,.8*S,body[1])
    if not wreck: b.box(3.6*S,2.6*S,-.4,1.3*S,"plk","plkd",cx=-4.6*S); b.box(3.2*S,2.2*S,-.4,.9*S,"logk","blk",cx=5*S); [(b.box(.9*S,.3*S,-1.25*S,-.5*S,"blk","blk",cx=L*t,cy=s*W*(.98 if t<.35 else .9))) for t in np.linspace(-.55,.55,8) for s in (-1,1)]; [ball(b,-19.4*S,s*3*S,2.2*S,.42*S,.42*S,.6*S,"lamplit",7,5) for s in (-1,1)]; ring(b,-12.6*S,0,4.1*S,.8*S,.12*S,"wood",axis="x",n=14,m=5)
    stick(b,(18*S,0,1.6*S),(30*S,0,6.0*S),.34*S,"logk")
    for mi,(mx_,mh_) in enumerate(masts):
        tl=PQ.uniform(-9,9) if wreck else 0; mh2=mh_*(.62 if wreck and mi!=1 else .86 if wreck else 1); T1=TT0@move(mx_*S,0,0,0,tl); b.T=T1; stick(b,(0,0,-1),(0,0,mh2*S),.36*S,"logk"); 
        if mh2>mh_*.6: b.cyl(.8*S,mh_*.6*S,(mh_*.6+.8)*S,"logk","plk",n=10,r1=1.05*S)
        for k in range(3):
            z0=(4.4+k*(mh_-6.4)/3)*S; hh_=((mh_-6.4)/3-.8)*S; w0=(8.4-k*1.9)*S; w1=(7.2-k*1.9)*S
            if z0+hh_>mh2*S: break
            stick(b,(0,-w1-.8,z0+hh_),(0,w1+.8,z0+hh_),.2*S,"logk",5)
            if wreck and k: continue
            G_=7; P=lambda uu,vv:(.7*S+2.3*S*max(0,math.sin(uu*3.1416))*max(0,math.sin((.1+vv*.9)*3.1416))**.8,(uu*2-1)*(w0+(w1-w0)*vv),z0+hh_*vv)
            for u in range(G_):
                for v in range(4):
                    if wreck and PQ.random()<.45: continue
                    f=[P(u/G_,v/4),P((u+1)/G_,v/4),P((u+1)/G_,(v+1)/4),P(u/G_,(v+1)/4)]; b.face(f,sail); b.face(f[::-1],sail)
        b.T=TT0
        [stick(b,(mx_*S,s*.3,mh2*.56*S),((mx_+d-1)*S,s*W*.97,.4*S),.06*S,"rope",4) for s in (-1,1) for d in (-2.4,-.9,.6)] if not wreck else None
    if not wreck: b.T=TT0@move(masts[1][0]*S,0,masts[1][1]*S-.5); flagp(b,0,0,0,3.4*S,3.4*S,190)
    b.T=None; f=footprint(b); b.done("pship"); return f
# ── Blackwater Expedition. Most of the ride is inside these halls. Guests walk in through the grand entrance on the compass plaza, wait under the sails, and the boats leave from the dock right in front of them
DECK=U([sbox(8,378,63,440.5),sbox(58,380,90,401)]).buffer(1.5).difference(U([FLUME.buffer(3.5),sbox(62,429,80,445),pirate.buffer(.2),PST.buffer(7)])); b=B(); block(b,DECK,0,.45,"plkd","plkr"); b.done("platform"); solid.append(U([sbox(5,376,64,442.5),sbox(58,378,91,401)]))
b=vhall(24,402,0,16,44,7.4,.45,.44,wall=None); b.box(15.4,40,.4,4.2,"plkd","plkr",cy=1.6); b.box(16,.3,4.2,4.5,"logk","logk",cy=-22); [b.box(.14,.14,4.5,5.6,"log","log",cx=u,cy=-21.6) for u in np.arange(-7.6,7.8,.9)]; b.box(16,.16,5.5,5.7,"log","log",cy=-21.6); b.box(10,.3,.5,3.6,"winlit","winlit",cy=-18.6); [b.box(.3,.4,.5,4.2,"logk","logk",cx=u,cy=-18.8) for u in np.linspace(-5,5,5)]; skull(b,0,-23.4,10.2,1.3); b.done("hall1")
b=vhall(49,391,90,14,34,5.6,.45,.42,wall="plk",front=False); b.done("hall2")
b=B(49,391,0); [tube(b,[(-6+dx,-1.6+k*.95+.5*j,11.5+.85*j),(6+dx,-1.6+k*.95+.5*j,11.5+.85*j)],.46,"log",7) for j,cnt in ((0,4),(1,3),(2,2)) for k in range(cnt) for dx in (PQ.uniform(-.4,.4),)]; b.done("logs")
b=vhall(38,392,0,12,14,5.0,9.0,.40,wall="plk",posts=False,over=1.3); b.box(15,17,8.7,9.1,"plkd","plkr"); [win(b,u,-7.5,10.4,1.4,2.0,"winlit","logk",0,True,None,True) for u in (-3.6,0,3.6)]; [b.box(.12,.12,9.1,10.3,"log","log",cx=u,cy=-8.4) for u in np.arange(-7.4,7.5,.95)]; b.box(15,.14,10.2,10.36,"log","log",cy=-8.4); b.done("captain")
b=B(38,394); stick(b,(0,0,14),(0,0,36),.42,"logk",8); b.cyl(1.3,27.6,28.8,"plk","plkd",n=12,r1=1.7); [stick(b,(-7+q,0,z),(7-q,0,z+.6),.22,"logk",6) for q,z in ((0,31.6),(2.6,23.6))]; [stick(b,(s*(7-.3),0,31.9),(s*7.4,s*2,15.5),.05,"rope",4) for s in (-1,1)]; [stick(b,(0,0,34.6),(s*9,-6,13),.05,"rope",4) for s in (-1,1)]; flagp(b,0,0,35,5,4.2,0); b.done("mast")
# the boarding dock: a long shed over the channel, boats lined up and leaving
b=vhall(47,433.6,90,12,25,5.4,.45,.40,wall=None,deck=False,front=False); b.done("boarding")
for x in (62.6,69.4,79.6): boat_(x,433.5 if x<75 else 432.8,0 if x<75 else 6,WL+.9)
b=B(); [b.box(1.2,.22,3.2,3.9,"redc","goldh",cx=x,cy=-427.2) for x in (39,55)]; [b.cyl(.2,.45,4.6,"logk",cx=x,cy=-y,n=7) for x in (62,) for y in (429.4,437.8)]; b.done("dockbits")
# ── the grand entrance: a hall with a giant plank arch, two stone turrets, two ship masts, and one enormous black sail with the skull on it
GX,GY=77,400
b=vhall(GX,GY-6.4,0,20,12.4,7.6,.45,.52,wall="plk",posts=False,front=False); b.box(12.6,.3,.45,7.4,"cavd","cavd",cy=-5.6); [b.box(.8,.9,.45,8.2,"logk","logk",cx=s*6.8,cy=-6.1) for s in (-1,1)]; b.box(15.6,1.0,7.6,8.6,"logk","logk",cy=-6.1); [stick(b,(s*6.6,-6.2,4.6),(s*3.6,-6.2,7.7),.24,"logk",6) for s in (-1,1)]
[b.box(.5,.34,1.0,5.6,"winlit","logk",cx=u,cy=-5.75) for u in (-4.4,-2.2,0,2.2,4.4)]; [b.box(3.0,.4,.45+.0,3.4,"cavd","cavd",cx=u,cy=-5.9) for u in (-2.3,2.3)]; [b.box(20-2*k,.9,.1,.45-.1*k,"plk","plkr",cy=-6.9-.7*k) for k in range(3)]; b.done("grandhall")
b=B(GX,GY)
for s in (-1,1):   # stone turrets with tile caps
    cx=s*12.2; b.cyl(3.0,0,9.2,"stn","stn",cx=cx,cy=2.4,n=18,r1=2.7); b.cyl(3.3,0,1.0,"stn","stn",cx=cx,cy=2.4,n=18); b.cyl(3.4,9.2,10.1,"stn","plkr",cx=cx,cy=2.4,n=18); [b.box(.8,.8,10.1,11.0,"stn","stn",cx=cx+3.0*math.cos(a),cy=2.4+3.0*math.sin(a)) for a in np.arange(0,6.2,.7854)]; b.cyl(2.3,10.1,12.2,"plas2","plk",cx=cx,cy=2.4,n=14); b.cyl(3.4,12.2,16.2,"rtil","rtil",cx=cx,cy=2.4,n=18,r1=.1); flagp(b,cx,2.4,16,3.6,2.4,0,"blks" if s<0 else "redc",True)
    [win(b,cx,-.72,z,.9,1.6,"winlit","logk",0,True,None,True) for z in (2.8,6.2)]; b.cyl(.34,0,3.4,"iron2",cx=s*8.8,cy=-3.4,n=8); b.cyl(.7,3.4,4.0,"iron2","iron2",cx=s*8.8,cy=-3.4,n=10,r1=.95); [ball(b,s*8.8+PQ.uniform(-.2,.2),-3.4,4.3+q*.5,.5-.12*q,.45-.1*q,.6,"glowo",7,5) for q in range(3)]
    stick(b,(s*8.8,-1.0,0),(s*8.8,-1.0,25),.42,"logk",9); b.cyl(1.0,20.8,21.7,"plk","plkd",cx=s*8.8,cy=-1.0,n=10,r1=1.35); [stick(b,(s*8.8,-1.0,20.6),(s*(8.8+q),4.4,9.8),.06,"rope",4) for q in (1.4,3.6)]; ball(b,s*8.8,-1.0,25.2,.5,.5,.6,"goldh",8,6)
stick(b,(-11.4,-1.3,19.6),(11.4,-1.3,19.6),.36,"logk",8); stick(b,(-10.6,-1.3,11.6),(10.6,-1.3,11.6),.24,"logk",7); n=12
for i in range(n):   # the sail, full of wind
    for j in range(5):
        P=lambda u,v:(-8.0+16.0*u,-1.5-2.3*math.sin(math.pi*u)**.7*math.sin(math.pi*(.12+.8*v)),19.4-7.6*v-(.5*abs(math.sin(u*9)) if v==1 else 0)); f=[P(i/n,(j+1)/5),P((i+1)/n,(j+1)/5),P((i+1)/n,j/5),P(i/n,j/5)]; b.face(f,"blks"); b.face(f[::-1],"blks")
skull(b,0,-3.95,17.7,2.1); b.box(23.4,.5,7.7,11.1,"logk","logk",cy=-2.4); b.box(22.8,.56,7.95,10.85,"redc","redc",cy=-2.42); [stick(b,(u,-2.2,11.0),(u,-1.4,11.7),.1,"rope",4) for u in (-8.8,8.8)]; b.done("grandgate"); letter("BLACKWATER EXPEDITION",GX,-GY-2.78,8.55,1.42,0,"goldh",d=.18,font="rye")
b=B()   # cannons looking out over the boats, an anchor on a stone, treasure by the door
for x in (68.5,76,83.5): b.box(1.5,1.1,.1,.75,"plk","plkr",cx=x,cy=-422.6); tube(b,[(x,-421.6,1.1),(x,-424.6,1.35)],[.42,.30],"iron2",9); [ring(b,x+s*.62,-422.4,.45,.38,.11,"logk",axis="x",n=12,m=5) for s in (-1,1)]
rails_(b,[(63.8,424.6),(70,425.6),(88,425.2),(93,421)],1.1,"log",1.6)
ax,ay=66.4,412.5; b.cyl(1.5,0,.8,"stn","stn",cx=ax,cy=-ay,n=12); b.T=move(ax,-ay,.8,0,0,-10); stick(b,(0,0,.2),(0,0,4.6),.24,"iron2",7); stick(b,(-1.2,0,3.8),(1.2,0,3.8),.17,"logk",6); ring(b,0,0,4.95,.4,.1,"iron2",axis="y",n=12,m=5); tube(b,[(1.7*math.cos(t),0,1.9+1.7*math.sin(t)) for t in np.linspace(3.35,6.07,11)],[.1]+[.24]*9+[.1],"iron2",7); b.T=None
for x,y in ((90.6,403.4),(65.4,402.8)): b.box(1.5,1.0,0,.9,"plk","goldh",cx=x,cy=-y); barrels(b,x+(1.2 if x<70 else -1.2),y+1.4,2)
b.done("courtbits"); solid+= [Point(ax,ay).buffer(1.8),sbox(66,421,86,425)]
b=B(); [flagp(b,x,-y,z,h,w,a) for x,y,z,h,w,a in ((24,419,12.2,5.2,3.2,0),(15,382,10,5,2.6,0),(37,433.6,8.4,4.6,2.6,0),(57,433.6,8.4,4.6,2.6,0))]; [lampw(b,x,y,3.4,.4) for x,y in ((14,430),(34,429),(61.4,427),(92,411),(66,419))]; barrels(b,12,428,4,.45); barrels(b,36,439.4,4,.45); barrels(b,16,436,5,.45); b.done("fortbits")
phouse(13.6,379.6,0,8,8,6.4,"plas2","rtil",None,0,1,"stn")
def sailc(x0,y0,x1,y1,z,m,sg=.8):   # a sheet of sailcloth stretched over the line for shade
    b=B(); n=6; P=lambda u,v:(x0+(x1-x0)*u,-(y0+(y1-y0)*v),z-sg*4*u*(1-u)*.5-sg*4*v*(1-v)*.5); [b.face([P(i/n,(j+1)/n),P((i+1)/n,(j+1)/n),P((i+1)/n,j/n),P(i/n,j/n)],m) for i in range(n) for j in range(n)]; [b.cyl(.15,.4,z+.2,"logk",cx=x,cy=-y,n=6) for x,y in ((x0,y0),(x1,y0),(x0,y1),(x1,y1))]; b.done("sailcloth")
# the waiting area: rows of rope with people in them, half in the shade of old sails
sailc(34.4,404,46.4,413.6,5.4,"canvw"); sailc(49.4,415.4,61.4,425,5.0,"redc"); b=B(); QY=np.arange(403.6,426.4,2.05)
for k,y in enumerate(QY):
    x0,x1=(36.4,61.2) if k%2 else (34.4,59.2); xs=np.linspace(x0,x1,9); [b.cyl(.08,.45,1.4,"goldh",cx=x,cy=-y,n=5) for x in xs]; [tube(b,[(u+(v-u)*t,-y,1.3-.2*4*t*(1-t)) for t in np.linspace(0,1,5)],.055,"rope",4,False) for u,v in zip(xs,xs[1:])]
b.done("fortline"); b=B()
for y in QY[:-1]:
    x=35.6
    while x<60:
        x+=PQ.choice((.75,.8,.9,2.6)) if PQ.random()<.93 else 5
        if PQ.random()<.80: yy=y+1.02+PQ.uniform(-.25,.25); b.cyl(.22,.45,1.55,PQ.choice(("blue","red","white","yellow","green","orange","teal")),cx=x,cy=-yy,n=6); ball(b,x,-yy,1.75,.19,.19,.22,PQ.choice(("peach","woodd","sandy","peach")),6,4)
b.done("queue"); TUBS=[(33,416),(11.6,392),(11.6,408),(11.6,422),(92.4,418.6),(32.8,402)]; b=B(); [b.cyl(1.0,.45,1.5,"plk","soil2",cx=x,cy=-y,n=12) for x,y in TUBS]; b.done("tubs")
# the covered bridge: from the halls, over the street, to the house on stilts
HA,HB_=(83,388.4),(137.5,370.5); hl=math.dist(HA,HB_); hyaw=math.degrees(math.atan2(HB_[0]-HA[0],HB_[1]-HA[1])); mxh,myh=(HA[0]+HB_[0])/2,(HA[1]+HB_[1])/2
b=B(mxh,myh,hyaw); w,L,z0=6.4,hl,6.2; r_=w/2+.8; b.box(w,L,z0-.35,z0+.2,"plkd","plkr"); ys=-L/2
while ys<L/2:   # some stretches have a roof, some are open so you see the boats go by
    d_=PQ.uniform(.55,.85); q=(ys+L/2)/L
    if not(.30<q<.42 or .66<q<.77):
        for i in range(9): a0,a1=math.pi*i/9,math.pi*(i+1)/9; dz=PQ.uniform(0,.13); p=lambda a,v:(-r_*math.cos(a),v,z0+2.7+dz+2.3*max(0,math.sin(a))**.9); b.face([p(a0,ys),p(a1,ys),p(a1,ys+d_*.94),p(a0,ys+d_*.94)],pkr())
    ys+=d_
for s in (-1,1): b.box(.3,L,z0+.1,z0+1.1,"log","log",cx=s*w/2); tube(b,[(s*w/2,-L/2,z0+1.9),(s*w/2,L/2,z0+1.9)],.09,"log",5)
b.box(3.0,L,z0+.2,z0+.34,"lakes","lakes"); b.done("covered"); b=B(); WALKU=prep(U([PST.buffer(5.5),PRM.buffer(.3),FLUME.buffer(3)])); hline=LineString([HA,HB_])
for t in np.arange(2,hl-1,3.7):
    p=hline.interpolate(t); nx,ny=(HB_[1]-HA[1])/hl,-(HB_[0]-HA[0])/hl; pts=[(p.x+nx*s*3.0,p.y+ny*s*3.0) for s in (-1,1)]
    if any(WALKU.contains(Point(q)) for q in pts): 
        [stick(b,(q[0],-q[1],z0+.2),(q[0],-q[1],z0+3.0),.16,"logk",6) for q in pts]; continue
    [stick(b,(q[0]+nx*s*.5,-(q[1]+ny*s*.5),0),(q[0],-q[1],z0+3.0),.22,"logk",7) for q,s in zip(pts,(-1,1))]; stick(b,(pts[0][0],-pts[0][1],.6),(pts[1][0],-pts[1][1],z0-.4),.13,"log",5); stick(b,(pts[1][0],-pts[1][1],.6),(pts[0][0],-pts[0][1],z0-.4),.13,"log",5); solid.append(Point(p.x,p.y).buffer(3.6))
b.done("stilts"); boat_(HA[0]+(HB_[0]-HA[0])*.36,HA[1]+(HB_[1]-HA[1])*.36,-math.degrees(math.atan2(HB_[1]-HA[1],HB_[0]-HA[0])),6.5); boat_(HA[0]+(HB_[0]-HA[0])*.715,HA[1]+(HB_[1]-HA[1])*.715,-math.degrees(math.atan2(HB_[1]-HA[1],HB_[0]-HA[0])),6.5)
# the stilt house: tall legs in the water, steep plank roof, and the first drop
tx,ty=TOWER; b=B(tx,ty); zf=8.6; legs_=[(u,v) for u in (-4.2,-1.4,1.4,4.2) for v in (-3.4,0,3.4)]; [stick(b,(u*1.08,v*1.08,-1.6),(u,v,zf),.3,"logk",7) for u,v in legs_]; [[stick(b,(u0,v,za),(u1,v,za+3.6),.13,"log",5) or stick(b,(u1,v,za),(u0,v,za+3.6),.13,"log",5) for u0,u1 in ((-4.2,-1.4),(1.4,4.2))] for v in (-3.4,3.4) for za in (.4,4.4)]; [b.box(9.4,.24,z,z+.24,"log","log",cy=v) for v in (-3.4,3.4) for z in (3.9,7.9)]; [b.box(.24,7.6,z,z+.24,"log","log",cx=u) for u in (-4.2,4.2) for z in (3.9,7.9)]
b.box(12.4,10,zf,zf+.35,"plkd","plkr"); [b.box(.12,.12,zf+.3,zf+1.4,"log","log",cx=u,cy=v) for v in (-4.9,4.9) for u in np.arange(-6,6.1,.95)]; [b.box(12.4,.14,zf+1.3,zf+1.46,"log","log",cy=v) for v in (-4.9,4.9)]; b.box(9,6.4,zf+.3,zf+4.6,"plk","plkd"); b.box(3.4,.2,zf+.4,zf+3.6,"cavd","cavd",cx=0,cy=-3.25); win(b,-2.9,-3.2,zf+1.6,1.1,1.5,"winlit","logk"); win(b,2.9,-3.2,zf+1.6,1.1,1.5,"winlit","logk"); b.box(.2,3.6,zf+.4,zf+3.8,"cavd","cavd",cx=4.55); n=14; rh=5.6
for s in (-1,1):
    for k in range(n): u0=-5.9+11.8*k/n; dz=PQ.uniform(0,.16); ex=PQ.uniform(-.25,.45); m=pkr(); f=[(u0,s*(4.6+ex),zf+4.4-ex*1.2+dz),(u0+11.8/n*.95,s*(4.6+ex),zf+4.4-ex*1.2+dz),(u0+11.8/n*.95,0,zf+4.6+rh+dz),(u0,0,zf+4.6+rh+dz)]; b.face(f if s<0 else f[::-1],m)
[b.face([(u,-4.0,zf+4.6),(u,4.0,zf+4.6),(u,0,zf+4.4+rh)][::(1 if u>0 else -1)],"plk") for u in (-4.6,4.6)]; tube(b,[(-6.3,0,zf+4.7+rh),(6.3,0,zf+4.7+rh)],.18,"logk",6); flagp(b,5.4,0,zf+4.4+rh,5.4,3.4,0); skull(b,0,-3.35,zf+4.25,.8); b.done("stilthouse"); solid.append(sbox(tx-7,ty-5.5,tx+7,ty+5.5))
def chute(P_,w,side,floor,every=3.2,legs=True,lanes=1,h=.8):   # a slide: P_ is x, y, height
    q=smooth3([(x,-y,z) for x,y,z in P_],9); b=B(); N=len(q); fr=[]
    for i in range(N): a,c=Vector(q[max(0,i-1)]),Vector(q[min(N-1,i+1)]); d=(c-a); d.z=0; d.normalize(); s=Vector((-d.y,d.x,0)); fr.append((Vector(q[i]),s))
    prof=[(-w/2-.25,h),(-w/2,h),(-w/2*.86,.12),(0,0),(w/2*.86,.12),(w/2,h),(w/2+.25,h)]
    for i in range(N-1):
        for k in range(len(prof)-1): f=[fr[i][0]+fr[i][1]*prof[k][0]+Vector((0,0,prof[k][1])),fr[i][0]+fr[i][1]*prof[k+1][0]+Vector((0,0,prof[k+1][1])),fr[i+1][0]+fr[i+1][1]*prof[k+1][0]+Vector((0,0,prof[k+1][1])),fr[i+1][0]+fr[i+1][1]*prof[k][0]+Vector((0,0,prof[k][1]))]; b.face([tuple(v) for v in f],floor if k in (1,2,3,4) else side); 
        for s_ in (-1,1): o=s_*(w/2+.25); f=[fr[i][0]+fr[i][1]*o+Vector((0,0,-.5)),fr[i+1][0]+fr[i+1][1]*o+Vector((0,0,-.5)),fr[i+1][0]+fr[i+1][1]*o+Vector((0,0,h)),fr[i][0]+fr[i][1]*o+Vector((0,0,h))]; f=[tuple(v) for v in f]; b.face(f,side); b.face(f[::-1],side)
    for l_ in range(1,lanes): o=-w/2+w*l_/lanes; tube(b,[tuple(p+s*o+Vector((0,0,.3))) for p,s in fr],.18,side,5)
    b.done("chute"); b=B()
    if legs:
        for i in range(2,N-3,3):
            p,s=fr[i]
            if p.z<1.4: continue
            [stick(b,tuple(p+s*o+Vector((0,0,-.4))),(p.x+s.x*o*1.25,p.y+s.y*o*1.25,-1.6),.2,"logk",6) for o in (-w/2,w/2)]; stick(b,tuple(p+s*w/2+Vector((0,0,-.5))),(p.x-s.x*w/2*1.2,p.y-s.y*w/2*1.2,max(-1.2,p.z-5)),.11,"log",4)
    b.done("chutelegs")
def splash(x,y,s=1.0,dirx=1,diry=0):   # a sheet of white water that fans out in front of the boat, with a few drops in the air
    b=B(); b.fine=True; a0=math.atan2(-diry,dirx)
    for k in range(15):
        a=a0+(k-7)*.17+PQ.uniform(-.05,.05); L=(2.6+1.9*abs(k-7)/7+PQ.uniform(-.3,.6))*s; h=(1.0+1.5*abs(k-7)/7)*s; w=.34*s; c,q=math.cos(a),math.sin(a); P_=[(x+c*L*t,-y+q*L*t,WL+.1+h*4*t*(1-t)) for t in (0,.2,.4,.6,.8,1)]; tube(b,P_,[w*.4,w*.75,w*.8,w*.65,w*.4,.04],"spw" if k%3 else "spw2",6)
    for _ in range(int(20*s)): a=a0+PQ.uniform(-1.2,1.2); r=PQ.uniform(2.2,5.4)*s; ball(b,x+r*math.cos(a),-y+r*math.sin(a),WL+PQ.uniform(.4,2.0)*s,.15*s,.15*s,.17*s,"spw",5,4)
    b.fine=False; b.done("splash")
D1=[(146.4,369,9.0),(149.5,368.6,8.7),(154,367.4,6.0),(158.4,365.8,2.6),(163.4,364.0,-.2),(170,361.8,-1.0)]; chute(D1,4.0,"pk2","slidew",legs=True); splash(171,361.4,1.1,1,-.3); boat_(155.6,366.9,20,4.9) if False else None; boat_(182,357.6,16,WL+.1)
# ── the dark rock: a cave high up, the second drop, a broken ship lying against it, and coral at the waterline
RX,RY=ROCK; b=B(RX+4.6,RY-2.0); b.done("n_") if False else None; cavemouth(RX+4.6,RY-1.9,6.8,6.4,"slat2",glow=None) if False else None
b=B(RX+4.6,RY-2.3); zc=13.4
for k in range(9): t=math.pi*k/8; u,z=4.2*math.cos(t),zc+2.4+3.6*math.sin(t); b.T=move(u,1.2,z,PQ.uniform(-14,14),math.degrees(-t)+90,PQ.uniform(-12,12)); b.box(2.2,4.2,-1.0,1.0,"slat2","slat2"); b.T=None
b.box(6.6,.4,zc-1,zc+5.6,"cavd","cavd",cy=1.0); [b.box(2.4,3.4,2,zc+2.6,"slat2","slat2",cx=s*4.6,cy=1.2) for s in (-1,1)]; b.done("rockcave")
D2=[(RX+4.6,RY-1.2,zc-.2),(RX+4.7,RY+1.2,zc-.6),(RX+5.2,RY+5.5,9.2),(RX+6.0,RY+10.5,4.2),(RX+6.8,RY+15.0,.2),(RX+7.8,RY+19.6,-1.0)]; chute(D2,5.8,"iron2","slide",legs=False,lanes=2); splash(RX+8,RY+20.6,1.25,0,1); boat_(RX+5.0,RY+4.0,-88,10.2) if False else None
def onchute(P_,k,off=0):   # a boat partway down
    q=smooth3([(x,-y,z) for x,y,z in P_],9); i=int(k*(len(q)-1)); a,c=Vector(q[i-1]),Vector(q[i+1]); d=(c-a).normalized(); s=Vector((-d.y,d.x,0)).normalized(); u=d.cross(s)*-1; u=s.cross(d)*-1 if False else d.cross(s); p=Vector(q[i])+s*off
    b=B(0,0); b.T=move(0,0,1.0); hull(b,2.9,1.05,1.0,(("logk",0,.7),("pk2",.7,1)),"plkd",n=12,m=6,sheer=.28,stern=.9); b.T=None
    for x_ in (-1.5,-.5,.5,1.5): b.box(.3,1.6,.7,1.2,"plk","plk",cx=x_); [(b.cyl(.2,1.0,1.6,PQ.choice(("blue","red","white","yellow","green")),cx=x_+.3,cy=v,n=6),ball(b,x_+.3,v,1.8,.18,.18,.21,"peach",6,4),stick(b,(x_+.3,v,1.5),(x_+.3,v*1.25,2.35),.06,"peach",4)) for v in (-.42,.42)]
    o=b.done("dropboat"); o.matrix_basis=Matrix(((d.x,s.x,u.x,p.x),(d.y,s.y,u.y,p.y),(d.z,s.z,u.z,p.z+.1),(0,0,0,1)))
onchute(D2,.44,-1.45); onchute(D1,.46)
pship(RX-9,RY+14.5,10,.66,WL-.6,"blks",("blkh","logk","blkh"),True,"plkd",9,((-9,20),(2,26),(12,18)))
b=B()
for _ in range(110):   # coral in every color, sponges and fans
    a=PQ.uniform(.1,3.3); r=PQ.uniform(1.0,1.16); x,y=RX+22.5*r*math.cos(a),RY+15.6*r*math.sin(a)
    if abs(x-RX-6.4)<5 and y>RY: continue
    c=PQ.choice(("fl1","fl2","fl4","fl6","rb4","rb5","fl0","rb3")); k=PQ.random(); s=PQ.uniform(.4,1.0)
    if k<.4: [b.cyl(.16*s,WL,WL+1.6*s+PQ.uniform(0,.8),c,c,cx=x+PQ.uniform(-.5,.5)*s,cy=-y+PQ.uniform(-.4,.4)*s,n=6,r1=.22*s) for _ in range(4)]
    elif k<.7: ball(b,x,-y,WL+.3*s,.75*s,.75*s,.7*s,c,8,6)
    else: [stick(b,(x,-y,WL),(x+math.cos(q)*1.0*s,-y+math.sin(q)*.5*s,WL+1.7*s),.09*s,c,4) for q in np.arange(0,6.2,.9)]
for _ in range(46): a=PQ.uniform(0,6.28); boulder(b,RX+24*PQ.uniform(.96,1.14)*math.cos(a),RY+16.6*PQ.uniform(.96,1.14)*math.sin(a),PQ.uniform(.6,1.7),WL-.2,"slat2") if not(abs(RX+24*math.cos(a)-RX-6.4)<5 and math.sin(a)>0) else None
b.done("coral")
# ── the village: thirteen buildings, no two alike, on the street and on Barrel Lane behind it
def pkroof(b,w,d,cy,H,rh,o=.7,step=.62):   # a gable roof of loose planks
    n=max(4,int((d+1.2)/step))
    for s in (-1,1):
        for k in range(n): y0=cy-(d+1.2)/2+(d+1.2)*k/n; dz=PQ.uniform(0,.14); ex=PQ.uniform(-.2,.35); e=(s*(w/2+o+ex),H-(o+ex)*rh/(w/2)+dz); t=(0,H+rh+dz); f=[(e[0],y0,e[1]),(e[0],y0+(d+1.2)/n*.95,e[1]),(t[0],y0+(d+1.2)/n*.95,t[1]),(t[0],y0,t[1])]; b.face(f if s>0 else f[::-1],pkr())
    tube(b,[(0,cy-d/2-.7,H+rh+.1),(0,cy+d/2+.7,H+rh+.1)],.16,"logk",6)
def endw(b,w,H,rh,v,m,front=True): f=[(-w/2,v,H),(w/2,v,H),(0,v,H+rh)]; b.face(f if front else f[::-1],m)
def tag(name,x,y,yaw,z,h,off,ink="bone"): a=math.radians(yaw); letter(name,x+off*math.sin(a),-y-off*math.cos(a),z,h,a,ink,d=.09,font="rye")
def door(b,u,v=-.08,m="logk",w=1.4,h=2.5): b.box(w,.18,.1,h,m,m,cx=u,cy=v); b.box(w-.35,.22,.1,h-.2,"woodd","woodd",cx=u,cy=v-.02)
def fin(b,x,y,yaw,w,d,n): b.names=["logk" if q=="trim" else q for q in b.names]; b.done(n); fp=aff.rotate(sbox(x-w/2-.5,y-d-.5,x+w/2+.5,y+1.4),-yaw,origin=(x,y)); solid.append(fp); return fp
def back(b,d,W_,frame="logk"):   # windows on the back wall too, since that's the side you see from some streets
    b.T=move(0,d,0,180); [win(b,u,-.05,z,w_,h_,"winlit" if PQ.random()<.6 else "glassd",frame,0,True,None,True) for u,z,w_,h_ in W_]; b.T=None
def tables(b,P):
    for u,v in P: b.cyl(.62,0,1.0,"plk","plkr",cx=u,cy=v,n=10); [b.cyl(.27,0,.6,"pk1",cx=u+1.05*math.cos(a),cy=v+1.05*math.sin(a),n=7) for a in (.4,1.97,3.5,5.1)]
def v_pine(x,y,yaw):   # The Pineapple Plank: the pineapple is the roof
    w,d=10.4,8.6; M("pina","#eab02e",.7,.2,1.2,.4); M("pinad","#c98a1e",.7,.2,1.2,.4); b=B(x,y,yaw); b.box(w,d,0,3.9,"pk2","plkr",cy=d/2); b.box(w+.3,d+.3,0,.5,"stn","stn",cy=d/2); b.box(w+1.4,d+1.2,3.9,4.3,"logk","plkr",cy=d/2); [b.cyl(.2,0,3.9,"log",cx=s*(w/2+.4),cy=-.5,n=7) for s in (-1,1)]; b.box(w-1.6,.24,1.15,3.3,"winlit","winlit",cy=-.06); b.box(w-1.0,1.0,.1,1.15,"plk","plkr",cy=-.4); [b.box(.2,.3,1.1,3.4,"logk","logk",cx=u,cy=-.1) for u in np.linspace(-4.2,4.2,5)]; b.awning((-w/2+.2,-.1),(w/2-.2,-.1),3.7,2.0,.7,"fl2","white"); cy=d/2; R_,Z_c=3.7,8.0
    ball(b,0,cy,Z_c,R_,R_*.96,4.2,"pina",20,13)
    for j in range(9):
        z=Z_c-3.2+j*.8; rr=R_*1.02*math.sqrt(max(.02,1-((z-Z_c)/4.26)**2)); [ball(b,rr*math.cos(a),cy+rr*.96*math.sin(a),z,.4,.4,.34,"pinad",5,3) for a in np.arange((j%2)*.24,6.28,.48)]
    for k in range(26): t=k//9; a=k*.698+t*.35; l_=(3.4,2.5,1.4)[t]; q=(.7,.45,.2)[t]; up=(2.2,4.0,5.2)[t]; f=[(q*math.cos(a-.5),cy+q*math.sin(a-.5),Z_c+3.8),(q*math.cos(a+.5),cy+q*math.sin(a+.5),Z_c+3.8),(l_*.66*math.cos(a),cy+l_*.66*math.sin(a),Z_c+3.8+up)]; b.face(f,"leaf0"); b.face(f[::-1],"leaf2")
    tables(b,((-3.4,-3.2),(3.4,-3.2))); return fin(b,x,y,yaw,w,d,"pineapple")
def v_hook(x,y,yaw):   # The Rusty Hook: the tavern, half timbered, with a cross gable and a hook as big as a door
    w,d=16,9.6; b=B(x,y,yaw); b.box(w,d,0,3.4,"stn","plkr",cy=d/2); b.box(w+1.0,d+1.0,3.4,7.0,"plas","plkr",cy=d/2); [b.box(.24,.16,3.4,7.0,"logk","logk",cx=u,cy=-.58) for u in np.linspace(-w/2-.4,w/2+.4,9)]; [b.box(w+1.1,.18,z,z+.26,"logk","logk",cy=-.6) for z in (3.35,6.85)]; [stick(b,(u,-.62,3.6),(u+1.9,-.62,6.8),.1,"logk",4) for u in (-8.2,-4.2,2.2,6.2)]
    b.gable(w+1.0,d+1.0,7.0,5.2,"rtil","plas",0,d/2,axis="x",o=.9,th=.28); b.gable(6.4,5.4,7.0,4.6,"rtil","plas",0,1.6,axis="y",o=.7,th=.26); b.box(6.4,1.9,3.4,3.75,"logk","plkr",cy=-1.3); [b.box(.1,.1,3.7,4.8,"log","log",cx=u,cy=-2.15) for u in np.arange(-3.1,3.2,.62)]; b.box(6.4,.14,4.75,4.9,"log","log",cy=-2.15); [b.cyl(.2,0,3.4,"logk",cx=s*3.0,cy=-2.0,n=7) for s in (-1,1)]
    door(b,0,-.1,w=2.0,h=2.8); [win(b,u,-.02,1.0,1.6,1.7,"winlit","logk",0,True,None,True) for u in (-6,-3.4,3.4,6)]; [win(b,u,-.62,4.4,1.2,1.7,"winlit","logk",0,True,None,True) for u in (-6.7,-3.8,3.8,6.7,-1.4,1.4)]; win(b,0,-1.16,8.0,1.2,1.4,"winlit","logk",0,True,None,True)
    [(b.box(1.5,1.3,6,z,"stn","blk",cx=u,cy=v)) for u,v,z in ((-6.4,6.2,14.2),(6.9,3.6,12.8))]; [puff(b,-6.4,6.2,14.9,.30)]
    b.box(9.4,.24,2.62,3.9,"logk","logk",cy=-2.3); hx_=w/2+1.6; stick(b,(w/2-.2,-.9,5.9),(hx_+.7,-.9,5.9),.16,"iron2",6); tube(b,[(hx_,-.9,5.8),(hx_,-.9,4.2)]+[(hx_-1.0+1.0*math.cos(t),-.9,4.1+1.15*math.sin(t)) for t in np.linspace(0,-3.7,12)],[.2]*13+[.05],"coprust" if "coprust" in MATS else "cop",7); tables(b,((-6.2,-3.0),(6.2,-3.0),(-3.4,-4.0),(3.4,-4.0))); fp=fin(b,x,y,yaw,w,d,"hook"); tag("THE RUSTY HOOK",x,y,yaw,2.9,.78,2.48); return fp
def v_stern(x,y,yaw):   # somebody lives in the back half of a galleon
    w,d=7.6,12.5; b=B(x,y,yaw)
    for v0,v1 in ((0,d*.5),(d*.5,d)):
        q=lambda v:1-.36*max(0,(v/d-.45)/.55)**2; pr=[(.40,0),(.52,1.6),(.55,4.2),(.47,7.6)]
        for (a0,z0),(a1,z1) in zip(pr,pr[1:]):
            m="blkh" if z1<=4.2 else "redc"
            for s in (-1,1): f=[(s*w*a0*q(v0),v0,z0),(s*w*a0*q(v1),v1,z0),(s*w*a1*q(v1),v1,z1),(s*w*a1*q(v0),v0,z1)]; b.face(f if s>0 else f[::-1],m)
        b.face([(-w*.47*q(v0),v0,7.0),(w*.47*q(v0),v0,7.0),(w*.47*q(v1),v1,7.0),(-w*.47*q(v1),v1,7.0)],"plkr")
    b.face([(-w*.4,0,0),(w*.4,0,0),(w*.52,0,1.6),(w*.55,0,4.2),(w*.47,0,7.6),(0,0,8.7),(-w*.47,0,7.6),(-w*.55,0,4.2),(-w*.52,0,1.6)],"redc"); b.face([(-w*.47*.64,d,0),(w*.47*.64,d,0),(w*.47*.64,d,7.6),(-w*.47*.64,d,7.6)][::-1],"blkh")
    for z in (3.0,5.6): b.box(w*1.04,.5,z-.55,z-.3,"goldh","goldh",cy=-.2); [win(b,u,-.1,z,1.0,1.5,"winlit","goldh",2,True,None,True) for u in (-2.6,-1.3,0,1.3,2.6)]
    door(b,0,-.12,"goldh",1.5,2.3); tube(b,[(-w*.47,-.1,7.6),(-1.8,-.1,8.4),(0,-.1,8.8),(1.8,-.1,8.4),(w*.47,-.1,7.6)],.22,"goldh",6); [ball(b,u,-.4,9.0+(.8 if u==0 else 0),.42,.42,.6,"lamplit",7,5) for u in (-3,0,3)]; [tube(b,[(s*w*.47,0,7.8),(s*w*.44,d*.6,7.8)],.14,"goldh",5) for s in (-1,1)]; stick(b,(0,d*.6,7),(0,d*.6,17),.26,"logk",7); stick(b,(-2.8,d*.6,13),(2.8,d*.6,13),.14,"logk",5); stick(b,(0,d*.6,13.1),(0,d*.6,13.4),.3,"canvw",6); flagp(b,0,d*.6,16.4,2.8,2.2,0); return fin(b,x,y,yaw,w,d,"sternhouse")
def v_tower(x,y,yaw):   # an old round watchtower. Maps are sold at the bottom
    b=B(x,y,yaw); cy=3.8; b.cyl(4.0,0,1.0,"stn","stn",cy=cy,n=20); b.cyl(3.7,1.0,9.4,"stn","stn",cy=cy,n=20,r1=3.3); b.cyl(4.4,9.4,9.9,"logk","plkr",cy=cy,n=20); [b.cyl(.1,9.9,11.1,"log",cx=4.2*math.cos(a),cy=cy+4.2*math.sin(a),n=5) for a in np.arange(0,6.2,.45)]; ring(b,0,cy,11.1,4.2,.1,"log",n=24,m=5); b.cyl(2.5,9.9,12.4,"plas2","plk",cy=cy,n=14); b.cyl(3.7,12.2,17.0,"thc","thc",cy=cy,n=18,r1=.12); door(b,0,.0,w=1.5); [win(b,u,.06,z,.95,1.5,"winlit","logk",0,True,None,True) for u,z in ((-1.9,2.0),(1.9,4.0),(0,6.6))]; [b.box(.9,.2,10.4,11.8,"winlit","logk",cx=u,cy=cy-2.45) for u in (0,)]; b.box(2.8,.2,2.9,3.7,"logk","logk",cy=-.12); fp=fin(b,x,y,yaw,8,8,"tower"); tag("MAPS",x,y,yaw,3.02,.6,.26); return fp
def v_loft(x,y,yaw):   # a tall skinny net loft with nets drying on it
    w,d=5.6,7.4; b=B(x,y,yaw); b.box(w,d,0,9.6,"wtea","plkd",cy=d/2); pkroof(b,w,d,d/2,9.6,3.0); [endw(b,w,9.6,3.0,v,"wtea",f) for v,f in ((0,True),(d,False))]; door(b,-1.2); [win(b,u,-.05,z,1.0,1.4,"winlit","logk",0,True,None,True) for u,z in ((1.3,1.1),(-1.3,4.4),(1.3,7.0))]; b.box(1.6,.2,6.9,9.0,"logk","woodd",cx=-1.2,cy=-.06); stick(b,(0,.4,11.6),(0,-2.4,11.6),.18,"logk",6); stick(b,(0,-2.2,11.5),(0,-2.2,7.2),.05,"rope",4); b.box(.9,.9,6.3,7.2,"plk","plkd",cy=-2.2)
    for k in range(9): stick(b,(-2.6+k*.38,-.5,6.4),(-2.6+k*.38-.3*math.sin(k),-.7,2.9),.03,"rope",3); 
    [stick(b,(-2.6,-.6,z),(.5,-.6,z),.03,"rope",3) for z in np.arange(3.1,6.4,.42)]; [ball(b,-2.5+k*.6,-.75,3.0+.3*(k%3),.24,.24,.28,("redc","white","fl2","orange")[k%4],7,5) for k in range(6)]; [b.box(1.4,.26,k*.42,k*.42+.12,"plk","plk",cx=w/2+.8,cy=.6+k*.42) for k in range(12)]; tube(b,[(w/2+1.5,.4,1.0),(w/2+1.5,5.6,6.0)],.09,"log",5); back(b,d,[(-1.2,1.2,1.0,1.4),(1.3,3.8,1.0,1.4),(-1.2,6.6,1.0,1.4)]); return fin(b,x,y,yaw,w+1.4,d,"loft")
def v_smith(x,y,yaw):   # the blacksmith: low, stone, wide open and glowing
    w,d=9.6,7.6; b=B(x,y,yaw); [b.box(1.2,d,0,3.4,"stn","stn",cx=s*(w/2-.6),cy=d/2) for s in (-1,1)]; b.box(w,1.0,0,3.4,"stn","stn",cy=d-.5); b.box(w-2.4,.3,.05,2.9,"glowo","glowo",cy=d-1.3); b.box(w-2.4,.36,.05,2.0,"cavd","cavd",cx=2.6,cy=d-1.4) if False else None; b.box(w,.5,2.9,3.5,"logk","logk",cy=.2); b.gable(w,d,3.4,2.6,"slateb" if "slateb" in MATS else "shkd","stn",0,d/2,axis="x",o=.8,th=.26); b.box(2.2,2.0,0,8.8,"stn","blk",cx=-2.6,cy=d-1.6); puff(b,-2.6,d-1.6,9.5,.36); b.box(.9,.45,.7,1.1,"iron2","iron2",cx=1.2,cy=.6); b.cyl(.36,0,.7,"logk",cx=1.2,cy=.6,n=8); [stick(b,(3.4+.35*k,-.4,0),(3.4+.35*k,.1,2.4),.06,"iron2",4) for k in range(3)]; b.box(6.4,.24,3.3,4.4,"logk","logk",cy=-.75); ring(b,-3.9,-.9,1.0,.7,.14,"iron2",axis="y",n=16,m=5); fp=fin(b,x,y,yaw,w,d,"smith"); tag("IRON & ANCHOR",x,y,yaw,3.52,.6,.92); return fp
def v_gov(x,y,yaw):   # the governor's house: cream walls, blue shutters, arches and a long balcony
    w,d=13,8.6; b=B(x,y,yaw); b.box(w,d,0,7.4,"plas","plkr",cy=d/2); b.box(w+.3,.3,7.1,7.5,"bone","bone",cy=-.1); b.hip(w,d,7.4,3.6,"rtil",cy=d/2,o=.9,th=.26); b.box(w,2.4,3.5,3.8,"bone","plkr",cy=-1.2); [b.cyl(.26,0,3.5,"bone",cx=u,cy=-2.1,n=9) for u in np.linspace(-w/2+.4,w/2-.4,6)]; [tube(b,[(u0+1.22-1.22*math.cos(t),-2.1,2.5+1.0*math.sin(t)) for t in np.linspace(0,math.pi,9)],.16,"bone",5,False) for u0 in np.linspace(-w/2+.4,w/2-.4,6)[:-1]]; [b.box(.08,.08,3.8,4.8,"iron2","iron2",cx=u,cy=-2.3) for u in np.arange(-w/2+.1,w/2,.5)]; b.box(w,.12,4.78,4.92,"iron2","iron2",cy=-2.3)
    [win(b,u,-.02,4.0,1.2,2.4,"winlit" if k%2 else "glassd","bone",2,False,None,True) or [b.box(.5,.16,4.0,6.4,"wblu","wblu",cx=u+s*.95,cy=-.08) for s in (-1,1)] for k,u in enumerate((-4.8,-1.6,1.6,4.8))]; door(b,0,-.1,"bone",1.7,2.8); [win(b,u,-.02,1.0,1.3,1.7,"winlit","bone",0,True,None,True) for u in (-4.4,4.4)]; b.cyl(1.4,10.2,12.0,"plas","bone",cy=d/2,n=8); b.cyl(1.9,12.0,13.4,"rtil","rtil",cy=d/2,n=8,r1=.1); flagp(b,0,d/2,13.2,2.8,2.2,0,"wblu",False); back(b,d,[(u,z,1.2,1.8) for u in (-4.8,-1.6,1.6,4.8) for z in (1.0,4.3)],"bone"); b.box(w+.3,.3,3.45,3.75,"bone","bone",cy=d+.1); return fin(b,x,y,yaw,w,d,"governor")
def v_hut(x,y,yaw):   # a round thatched rum hut, open all the way around
    b=B(x,y,yaw); cy=4.2; b.cyl(3.9,0,.3,"plk","plkr",cy=cy,n=20); b.cyl(2.7,.3,1.35,"pk0","plkr",cy=cy,n=16); [b.cyl(.16,0,3.0,"log",cx=3.6*math.cos(a),cy=cy+3.6*math.sin(a),n=6) for a in np.arange(.2,6.3,.7854)]; b.cyl(5.2,2.7,4.7,"thc","thc",cy=cy,n=22,r1=3.0); b.cyl(3.5,4.6,8.2,"thc","thc",cy=cy,n=18,r1=.12); [b.cyl(.26,.3,1.0,"redc",cx=3.35*math.cos(a),cy=cy+3.35*math.sin(a),n=7) for a in np.arange(3.5,6.2,.45)]; [b.cyl(.12,1.35,1.9,("fl2","leaf0","redc","goldh")[k%4],cx=2.3*math.cos(a),cy=cy+2.3*math.sin(a),n=6) for k,a in enumerate(np.arange(3.4,6.2,.3))]; b.box(3.4,.18,2.5,3.35,"logk","logk",cy=cy-5.0); fp=fin(b,x,y,yaw,10,8.6,"hut"); tag("GROG",x,y,yaw,2.64,.6,.98); return fp
def v_boat(x,y,yaw):   # a shop under an overturned boat
    w,d=7.0,12.0; b=B(x,y,yaw); b.box(w,d,0,3.3,"wcrm","plkd",cy=d/2); [b.cyl(.2,0,3.4,"logk",cx=s*w/2,cy=v,n=6) for s in (-1,1) for v in np.linspace(.2,d-.2,4)]; b.T=move(0,d/2,7.3,90,0,180); hull(b,7.6,4.1,4.2,(("redc",0,.34),("bone",.34,.42),("wgrn",.42,.9),("logk",.9,1)),"logk",n=20,m=10,sheer=.08,stern=.8); b.T=None; tube(b,[(0,-1.2,7.35),(0,d+.8,7.35)],.2,"logk",6); door(b,-1.5,-.1); win(b,1.4,-.05,1.0,2.0,1.5,"winlit","logk",0,True,None,True); [stick(b,(u,-.9,0),(u*.6,-.4,3.6),.07,"log",4) for u in (3.6,3.9)]; ring(b,2.9,-.3,2.6,.5,.15,"white",axis="y",n=14,m=6); back(b,d,[(-1.6,1.1,1.3,1.4),(1.6,1.1,1.3,1.4)]); return fin(b,x,y,yaw,8,d,"boathouse")
def v_crook(x,y,yaw):   # three floors, each one put on a little crooked
    b=B(x,y,yaw); z=0
    for k,(w,d,h,m,yw) in enumerate(((6.4,6.8,3.1,"wblu",0),(7.4,7.6,2.9,"plas",3.5),(6.2,6.8,2.8,"wred",-4))):
        b.T=move(0,3.6,0,yw,1.2*(-1)**k); b.box(w,d,z,z+h,m,"plkd"); b.box(w+.3,.2,z+h-.2,z+h+.1,"logk","logk",cy=-d/2-.05); [win(b,u,-d/2-.02,z+.8,1.1,1.5,"winlit","logk",0,True,None,True) for u in ((-1.8,1.8) if k else (1.6,))]; (door(b,-1.4,-d/2-.08) if k==0 else None); z+=h
        if k==2: pkroof(b,w,d,0,z,4.6); [endw(b,w,z,4.6,v,m,f) for v,f in ((-d/2,True),(d/2,False))]
    b.box(1.0,1.0,z-1,z+5.4,"stn","blk",cx=2.2,cy=1.4); b.T=None; return fin(b,x,y,yaw,7.6,7.6,"crooked")
def v_barn(x,y,yaw):   # the sea chest warehouse, with a barn roof and a hoist
    w,d=9.4,9.0; b=B(x,y,yaw); H=4.6; b.box(w,d,0,H,"redc","plkd",cy=d/2); pr=[(-w/2-.5,H-.1),(-w*.36,H+3.0),(0,H+4.6),(w*.36,H+3.0),(w/2+.5,H-.1)]
    for (a0,z0),(a1,z1) in zip(pr,pr[1:]): b.face([(a0,-.8,z0),(a0,d+.8,z0),(a1,d+.8,z1),(a1,-.8,z1)][::-1],"shk"); b.face([(a0,-.8,z0-.2),(a0,d+.8,z0-.2),(a1,d+.8,z1-.2),(a1,-.8,z1-.2)],"shkd")
    [b.face([(-w/2,v,H),(w/2,v,H),(w*.36,v,H+2.9),(0,v,H+4.4),(-w*.36,v,H+2.9)][::(1 if v==0 else -1)],"redc") for v in (0,d)]; [b.box(1.9,.2,.1,3.4,"bone","redc",cx=s*1.0,cy=-.06) for s in (-1,1)]; [stick(b,(s*.15,-.2,.3),(s*1.85,-.2,3.2),.09,"bone",4) for s in (-1,1)]; b.box(1.8,.2,H+.7,H+2.5,"bone","woodd",cy=-.06); stick(b,(0,.2,H+3.7),(0,-2.6,H+3.7),.2,"logk",6); stick(b,(0,-2.4,H+3.6),(0,-2.4,3.6),.05,"rope",4); b.box(1.3,1.0,2.6,3.6,"plk","goldh",cy=-2.4); [win(b,s*3.5,-.02,1.2,1.0,1.4,"winlit","bone",0,True,None,True) for s in (-1,1)]; b.box(6.4,.2,H-.7,H+.35,"logk","logk",cy=-.16); fp=fin(b,x,y,yaw,w,d,"barn"); tag("SEA CHESTS",x,y,yaw,H-.52,.62,.3); return fp
def v_plain(w,d,H,wl,rf): return lambda x,y,yaw:(phouse(x,y,yaw,w,d,H,wl,rf,None,0,1,"stn",.6,True),aff.rotate(sbox(x-w/2-.6,y-d-.6,x+w/2+.6,y+1.2),-yaw,origin=(x,y)))[1]
PO=[]; pbad=U([pirate,PRM,ent,hline.buffer(5.2),FLUME.buffer(3.8),DECK,canyon.buffer(1)]); VP={}
VLIST=[("hook",v_hook,PST,27,-1,16,9.6),("pine",v_pine,PST,43,-1,10.4,8.6),   # the side of the street that faces you
 ("gov",v_gov,PST,27.5,1,13,8.6),("boat",v_boat,PST,40.5,1,8,12),("loft",v_loft,PST,50.6,1,7,7.4),
 ("crook",v_crook,LANE,29.0,1,7.6,7.6),("tower",v_tower,LANE,38.0,1,8,8),("smith",v_smith,ENT,113,-1,9.6,7.6),
 ("barn",v_barn,LANE,16.5,-1,9.4,9),("stern",v_stern,LANE,27.6,-1,7.6,12.5),("hut",v_hut,LANE,39,-1,10,8.6),
 ("up1",v_plain(6.8,7,6.4,"plas2","rtil2"),ENT,102.5,-1,6.8,7),("up2",v_plain(6.2,7,7.4,"wgrn","shkd"),PST,104.5,1,6.2,7)]
for nm,fn,l,t,sd,w,d in VLIST:
    best=None
    for dt in (0,-1,1,-2,2,-3,3,-4,4,-5,5,-6,6):
        x,y,yw=stand(l,t+dt,sd*((7.0 if l is PST and t<60 else 5.6 if l is PST else 9.2 if l is ENT else 3.9)+(2.9 if nm=="gov" else .9))); fp=aff.rotate(sbox(x-w/2-.2,y-d,x+w/2+.2,y+.3),-yw,origin=(x,y)); bad=fp.buffer(-.3).intersection(pbad).area+sum(fp.buffer(-.2).intersection(q).area for q in PO)
        if best is None or bad<best[0]-.01: best=(bad,x,y,yw,fp,dt)
        if bad<.05: break
    bad,x,y,yw,fp,dt=best; fn(x,y,yw); PO.append(fp); VP[nm]=(round(x,1),round(y,1),round(yw)); print("  ",nm,VP[nm],"moved",dt,"clash",round(bad,1))
# Blackwater Outfitters: the shop is the back end of an old ship
ox,oy,ow,od=OUTF; b=B(ox,oy); b.box(ow,od-4,0,4.4,"plk","plkr",cy=1); b.box(ow+1.2,od-2.6,4.4,8.6,"redc","plkr",cy=.8); [b.box(ow+1.5,.3,z,z+.35,"goldh","goldh",cy=-od/2+1.9) for z in (4.3,8.5)]; b.gable(ow+1.0,od-2.6,8.7,4.4,"rtil2","plk",0,.8,axis="x",o=1.0,th=.3); [win(b,-ow/2+2.4+k*4.2,-od/2+2.05,5.5,2.2,2.2,"winlit","goldh",2,True,None,True) for k in range(7)]
b.box(ow-1,.3,.5,3.6,"winlit","winlit",cy=-od/2+2.9); [b.box(.3,.5,.2,4.3,"logk","logk",cx=-ow/2+1+k*(ow-2)/8,cy=-od/2+2.7) for k in range(9)]; b.awning((-ow/2+.4,-od/2+2.6),(ow/2-.4,-od/2+2.6),4.1,2.4,.8,"blks","woch"); b.box(13,.4,8.9,10.9,"logk","logk",cy=-od/2+1.2); [ball(b,s*(ow/2+.8),-od/2+2,9.6,.6,.6,.9,"lamplit",8,6) for s in (-1,1)]; [b.cyl(.35,0,10.4,"logk",cx=s*(ow/2+.8),cy=-od/2+2,n=8) for s in (-1,1)]; flagp(b,ow/2-3,0,12.6,5,3.2,0); b.names=["logk" if q=="trim" else q for q in b.names]; b.done("outfitters"); letter("BLACKWATER OUTFITTERS",ox,-oy-od/2+.94,9.35,.92,0,"goldh",d=.12,font="rye"); solid.append(sbox(ox-ow/2-1.4,oy-od/2-1,ox+ow/2+1.4,oy+od/2+1))
# ── the Captain's dock and his ship, a second jetty with rowboats
def jetty(P_,w=5.0,z=.55,rail=True):
    l=LineString(P_); b=B(); n=int(l.length/.62)
    for k in range(n):
        p,q=l.interpolate(k*l.length/n),l.interpolate((k+.9)*l.length/n); dx,dy=q.x-p.x,q.y-p.y; d=math.hypot(dx,dy); nx,ny=-dy/d*w/2,dx/d*w/2; e=PQ.uniform(-.2,.25); s=1+e/w*2; f=[(p.x-nx*s,-(p.y-ny*s),z),(q.x-nx*s,-(q.y-ny*s),z),(q.x+nx*s,-(q.y+ny*s),z),(p.x+nx*s,-(p.y+ny*s),z)]; b.face(f[::-1],pkr()); [b.face([(u[0],u[1],z-.25),(v[0],v[1],z-.25),v,u],"plkd") or b.face([(u[0],u[1],z-.25),(v[0],v[1],z-.25),v,u][::-1],"plkd") for u,v in ((f[0],f[1]),(f[2],f[3]))]
    for t in np.arange(1,l.length,3.2):
        p,q=l.interpolate(t),l.interpolate(min(l.length,t+.4)) if t+.4<l.length else l.interpolate(t-.4); dx,dy=q.x-p.x,q.y-p.y; d=math.hypot(dx,dy); nx,ny=-dy/d*w/2,dx/d*w/2; [b.cyl(.24,-2.2,z+1.3,"logk","log",cx=p.x+s*nx,cy=-(p.y+s*ny),n=7) for s in (-1,1)]
    b.done("jetty"); solid.append(l.buffer(w/2+.5)); return l
jetty([(224.4,372.4),(223.4,367),(220.6,356),(219.4,349)],6.0); jetty([(208,352.6),(231,346.4)],4.6); pship(237.4,331.6,58,.74,WL+.1,"sailk"); b=B(237.4,331.6,58,WL+3.2); [skull(b,1.1*.74-1.2,0,14.0,2.0,-90+0) for _ in (0,)]; b.done("sailskull")
b=B(); [lampw(b,x,y,3.4,.55) for x,y in ((226,370),(222.8,361),(210,354),(230,348))]; barrels(b,213,351,4,.55); barrels(b,221.8,365,3,.55); b.cyl(.2,.55,1.55,"blks",cx=218,cy=-357.6,n=7); b.cyl(.44,1.4,2.5,"redc",cx=218,cy=-357.6,n=9,r1=.5); ball(b,218,-357.6,2.8,.27,.27,.32,"peach",8,6); b.cyl(.66,2.98,3.06,"blks",cx=218,cy=-357.6,n=14); b.cyl(.32,3.05,3.36,"blks",cx=218,cy=-357.6,n=8,r1=.24); [b.cyl(.07,.55,1.5,"goldh",cx=x,cy=-y,n=5) for x,y in ((216.4,360),(219.6,359.4),(215.8,363),(219.6,362.4))]; b.done("captaindock")
def rowb(x,y,yaw,z=WL,c="pk1"): b=B(x,y,yaw,z+.55); hull(b,2.2,.8,.7,(("logk",0,.6),(c,.6,1)),"plkd",n=10,m=5,sheer=.25,stern=.9); [b.box(.3,1.3,.0,.12,"plk","plk",cx=u) for u in (-.8,.4)]; b.done("rowb")
[rowb(*q) for q in ((17,433.4,24,.45,"redc"),(24.6,435.4,-10,.45,"wblu"),(27,429.4,70,.45))]; b=B(); barrels(b,20,428.6,5,.45); barrels(b,31,436.6,5,.45); [stick(b,(10.6+k*.7,-431.4,.6),(10.6+k*.7,-438.6,.6),.24,"log",6) for k in range(5)]; b.done("yard"); [rowb(*q) for q in ((206,361,30),(214,345.6,-20),(196,366,70,WL,"redc"))]; boat_(168,373,185,WL+.1); boat_(126,391.4,145,WL+1.2) if False else None
# bridges where the street and the promenade cross the boats' channel
def crossing(l,x,y,w,span=9.4,rise=1.0):
    t=l.project(Point(x,y)); a,c=l.interpolate(t-span/2),l.interpolate(t+span/2); archbridge(a.x,a.y,c.x,c.y,w,rise,.12,.12)
cr1=FLUME.intersection(PST); crossing(PST,cr1.x,cr1.y,12.6); pmid=LG.buffer(8.8).exterior; cr2=FLUME.intersection(pmid); cr2=cr2 if cr2.geom_type=="Point" else list(cr2.geoms)[0]; pl_=LineString(list(pmid.coords)); crossing(pl_,cr2.x,cr2.y,9.0)
b=B()
for s in ("left","right"):
    q=FLUME.parallel_offset(3.1,s); tube(b,[(x,-y,.1) for x,y in q.coords],.34,"log",7); [b.cyl(.2,-.8,.8,"logk",cx=q.interpolate(t).x,cy=-q.interpolate(t).y,n=6) for t in np.arange(1,q.length,3)]
b.done("flumewall"); boat_(*FLUME.interpolate(.62,normalized=True).coords[0],24,.12) if False else None; solid.append(FLUME.buffer(3.6))
# lanterns, stalls and barrels along the street, and lookouts that climb the desert cliffs next door
b=B(); l1,l2=PST.parallel_offset(5.4,"left"),PST.parallel_offset(5.4,"right"); PB=prep(pbad)
for k,t in enumerate(np.arange(4,PST.length,9)):
    for s,l in ((0,l1),(1,l2)): p=l.interpolate(min(l.length,t+s*4.5)); lampw(b,p.x,p.y,3.2); (barrels(b,p.x+1,p.y+.6,3) if (k+s)%3==0 else None)
b.done("streetbits")
def stall(x,y,yaw,c1,c2="bone"):
    b=B(x,y,yaw); b.box(3.4,1.6,0,1.0,"plk","plkr"); [b.cyl(.08,1,2.9,"log",cx=u,cy=v,n=5) for u in (-1.6,1.6) for v in (-.7,.7)]; [b.face([(-1.9+k*.633,-1.3,2.5),(-1.9+(k+1)*.633,-1.3,2.5),(-1.9+(k+1)*.633,1.0,3.3),(-1.9+k*.633,1.0,3.3)],c1 if k%2 else c2) for k in range(6)]; [ball(b,-1.2+k*.5,-.3+.3*(k%2),1.15,.2,.2,.2,PQ.choice(("fl2","fl4","fl6","leaf0")),6,4) for k in range(6)]; b.done("stall"); solid.append(Point(x,y).buffer(1.8))
[stall(*q) for q in ((146.6,456,60,"redc"),(183.6,441,-30,"woch"),(184.4,459.6,-60,"teal"))]
for x,y,yw in SHK_:
    z=zrock(x,y)
    if z>2: phouse(x,y,yw,5.0,4.6,5.2,"plk","pk",None,0,1,"plk",.3,z=z-.4); solid.pop()

# the night show's fountains, out in the big lagoon
b=B(); b.fine=True
for x,y,h,kd in FNTS:
    s_=1.35 if kd=="c" else 1.0; b.cyl(.3,WL-.3,WL+.25,"iron2",cx=x,cy=-y,n=7); tube(b,[(x,-y,WL),(x,-y,WL+h*.6),(x,-y,WL+h)],[.32*s_,.22*s_,.06],"spw",6); n=9 if kd=="c" else 7 if kd=="r" else 5
    for k in range(n): a=k*6.2832/n+x; r=h*(.24 if kd!="r" else .2); tube(b,[(x+r*t*math.cos(a),-y+r*t*math.sin(a),WL+h*(.97-.25*t-.72*t**2.4)) for t in np.linspace(0,1,6)],[.07,.13*s_,.15*s_,.13*s_,.1,.05],"spw",4)
b.fine=False; b.done("fountains")
