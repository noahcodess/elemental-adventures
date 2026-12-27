# ═════════ the Capitol
cx0,cy0=CAP; b=B(cx0,cy0)
def capwing(cx,w,d,H,portico=True):
    r=b.rect(w,d,cx,0); b.prism(r,0,3.6,"whr","wh"); b.prism(r,3.6,H,"marble","whroof"); corn(b,r,3.4,.5,.4); corn(b,r,H-1.0,1.3,.9); balus(b,b.rect(w-.3,d-.3,cx,0),H+.3,1.3,"wh",1.0)
    n=max(3,round(w/3.1)); [ (win(b,cx-w/2+w/n*(j+.5),-d/2,.8,1.3,1.8,"whglass","wh"),win(b,cx-w/2+w/n*(j+.5),-d/2,4.6,1.45,2.9,"winlit" if (j*7+int(cx))%5==0 else "whglass","wh",2 if j%2 else 1),win(b,cx-w/2+w/n*(j+.5),-d/2,H-3.6,1.2,1.6,"whglass","wh")) for j in range(n)]; [b.box(.6,.26,3.9,H-1.1,"wh","wh",cx=cx-w/2+w/n*j,cy=-d/2-.12) for j in range(n+1)]; b.wins(r,1,H-1.4,3,3.4,"whglass","wh",.38,.6,only=(1,3))
capwing(-24,17,19,11.8); capwing(24,17,19,11.8); capwing(-40,17,27,13.4); capwing(40,17,27,13.4)
for s in (-1,1):   # each end wing gets its own columned porch and a shallow glass dome
    x=s*40; y=-13.5; b.box(15,2.8,0,3.6,"marbled","marble",cx=x,cy=y-1.3); [col(b,x-6.6+j*1.88,y-2.1,3.6,11.4,.46,"wh",10) for j in range(8)]; b.box(15.4,3.4,11.4,12.6,"wh","wh",cx=x,cy=y-1.2); pedi(b,x-7.4,x+7.4,y-2.6,y+5,12.6,3.3,"wh","lead"); skylt(b,x,3,8,12,13.7,1.8)
    x=s*24; b.cyl(4.7,12.1,13.6,"wh","wh",cx=x,n=32); b.dome(4.4,13.6,2.6,"lead",cx=x,n=32,k=6); b.cyl(1.2,16,17,"wh","glassv",cx=x,n=14); b.dome(1.15,17,.7,"lead",cx=x,n=14,k=3)
r=b.rect(28,31); b.prism(r,0,3.8,"whr","wh"); b.prism(r,3.8,14.6,"marble","whroof"); corn(b,r,13.6,1.4,1.0); balus(b,b.rect(27.6,30.6),15,1.4,"wh",1); y=-15.5
b.box(28,3.2,0,3.8,"marbled","marble",cy=y-1.5); [col(b,-12.6+j*2.52,y-2.4,3.8,13.0,.58,"wh",12) for j in range(11)]; [win(b,-11.3+j*2.52,y,4.6,1.3,4.4,"winlit" if j in (4,5) else "whglass","wh",1) for j in range(10)]; b.box(29,4.2,13.0,14.6,"wh","wh",cy=y-1.2); pedi(b,-8.6,8.6,y-3.0,y+7,14.6,4.4,"wh","lead","marbled")
[ball(b,-5.4+k*1.8,y-3.8,15.6+(2.0-abs(k-3)*.55),.5,.35,.6+(1.0-abs(k-3)*.28),"wh",7,5) for k in range(7)]
yD=1.0   # the great dome, tier by tier
b.box(25,25,14.6,17.0,"wh","whroof",cy=yD); balus(b,b.rect(24.6,24.6,0,yD),17,1.1,"wh",1.0); [b.prism(b.circ(12.6,8,0,yD),17,18.2,"wh","wh")]
b.cyl(11.6,18.2,20.2,"whr","wh",cy=yD,n=48); b.cyl(9.1,20.2,28.4,"marble","wh",cy=yD,n=40)
for i in range(32):
    a=6.28318*(i+.5)/32; x_,y_=10.7*math.cos(a),yD+10.7*math.sin(a); b.cyl(.44,20.2,27.6,"wh",cx=x_,cy=y_,n=8,r1=.38)
    if i%2==0: a+=.098; b.T=move(9.12*math.cos(a),yD+9.12*math.sin(a),0,math.degrees(a)+90); win(b,0,0,21.6,1.05,4.6,"whglass","wh",0,False,None,False); b.T=None
b.cyl(11.5,27.6,28.8,"wh","wh",cy=yD,n=48); balus(b,b.circ(11.1,32,0,yD),28.8,1.1,"wh",1.0); b.cyl(9.3,28.8,33.6,"marble","wh",cy=yD,n=40)
for i in range(16): a=6.28318*i/16; b.T=move(9.32*math.cos(a),yD+9.32*math.sin(a),0,math.degrees(a)+90); win(b,0,0,29.9,1.1,2.5,"whglass","wh",1,False,None,False); b.box(.55,.3,29,33.4,"wh","wh",cx=1.75,cy=-.1); b.T=None
b.cyl(10.0,33.6,34.6,"wh","wh",cy=yD,n=44); dome_n=48
def dz(t): return 9.0*math.cos(t)**.92,34.6+12.6*math.sin(t)
for j in range(12):
    (r0,z0),(r1,z1)=dz(j/12*1.36),dz((j+1)/12*1.36); b.cyl(r0,z0,z1,"marble" if j%2 else "wh",None if False else "wh",cy=yD,n=dome_n,r1=r1)
for i in range(24):
    a=6.28318*i/24; tube(b,[(dz(t)[0]*1.012*math.cos(a),yD+dz(t)[0]*1.012*math.sin(a),dz(t)[1]) for t in np.linspace(0,1.36,9)],.2,"wh",5,False)
    if i%2==0:
        a+=.1309
        for t,s_ in ((.22,.75),(.55,.6),(.86,.45)): r_,z_=dz(t); b.T=move(r_*1.0*math.cos(a),yD+r_*math.sin(a),z_,math.degrees(a)+90,0,-math.degrees(t)*.8); b.box(s_*1.5,.18,-s_,s_,"wh","wh",cy=-.02); b.box(s_*.95,.2,-s_*.7,s_*.7,"whglass","whglass",cy=-.08); b.T=None
b.cyl(2.9,46.4,47.4,"wh","wh",cy=yD,n=24); b.cyl(1.7,47.4,51.0,"glassd","wh",cy=yD,n=16); [b.cyl(.2,47.4,51,"wh",cx=2.2*math.cos(a),cy=yD+2.2*math.sin(a),n=6) for a in np.arange(0,6.2,.5236)]; b.cyl(2.6,51,51.7,"wh","wh",cy=yD,n=20); b.cyl(1.6,51.7,53.4,"wh","wh",cy=yD,n=14,r1=.8); b.cyl(.55,53.4,56.4,"bronze","bronze",cy=yD,n=10,r1=.42); ball(b,0,yD,56.9,.42,.42,.5,"bronze",8,6); tube(b,[(.4,yD,55.6),(1.1,yD-.2,54.6),(1.2,yD-.2,53.4)],.13,"bronze",5); usflag(b,-13,-9,14.6,6,3.6,8); usflag(b,13,-9,14.6,6,3.6,8)
# the restaurant front: a wide lit doorway at ground level under a red canopy, warm windows, awnings over the patio, and the smokehouse chimney
y=-18.7; b.box(9.4,.3,0,3.7,"marble","marble",cy=y-.1); [b.box(1.9,.12,.15,3.1,"winlit","woodd",cx=x,cy=y-.32) for x in (-3.1,-1.05,1.05,3.1)]; [b.box(.12,.1,.15,3.1,"woodd","woodd",cx=x,cy=y-.42) for x in (-4.1,-2.08,0,2.08,4.1)]
b.awning((-4.9,y-.3),(4.9,y-.3),4.0,3.4,.7,"aw0","aw1"); [b.cyl(.13,0,3.2,"gold2",cx=s*4.6,cy=y-3.6,n=7) for s in (-1,1)]; [ (lantern_(b,s*6.4,y-1.2,3.2),b.box(2.0,1.0,0,.8,"marbled","soil2",cx=s*6.4,cy=y-2.6)) for s in (-1,1)]
for s in (-1,1):
    [b.box(1.5,.12,.9,2.9,"winlit","wh",cx=s*(7.0+k*2.3),cy=y-.2) for k in range(3)]; b.awning(*sorted([(s*6.0,y-.2),(s*13.6,y-.2)]),3.5,1.7,.6,"aw3","aw1"); b.awning((s*24-7.6,-9.7),(s*24+7.6,-9.7),3.5,2.2,.8,"aw0","aw1"); b.awning((s*40-7.0,-16.5),(s*40+7.0,-16.5),3.6,2.2,.8,"aw3","aw1"); [b.box(1.6,.12,.6,2.9,"winlit","wh",cx=s*40+k*2.8,cy=-16.3) for k in (-2,-1,0,1,2)]
x=26.5; b.box(4.4,3.2,11.8,19.4,"bk1","bk0",cx=x,cy=5.6); b.box(5.0,3.8,18.4,19.0,"lime","lime",cx=x,cy=5.6); [b.cyl(.55,19.4,21.0,"pots",cx=x+k*1.2,cy=5.6,n=9,r1=.42) for k in (-1,0,1)]; [ball(b,x+dx,5.6+dy,z,q,q,q*.8,"rockw",9,6) for dx,dy,z,q in ((.2,.3,22.2,.8),(.9,.6,23.8,1.15),(1.9,1.2,25.8,1.5),(3.3,1.6,28.0,1.8))]
b.done("capitol"); letter("THE CAPITOL",cx0,-cy0-19.95,13.35,1.15,0,"sbur",d=.2); solid+=[bldC.buffer(1.5),sbox(cx0-5,cy0+16,cx0+5,cy0+21.6)]
# ═════════ Liberty Square: classic American streets. Every building is its own design
LR_=random.Random(77)
def shell_(b,w,d,H,wall,roof="roof",plinth="marbled",rim=None): r=b.rect(w,d,0,d/2); b.prism(r,0,H,wall,roof); b.prism(b.rect(w+.3,d+.3,0,d/2),0,.7,plinth,plinth); return r
def stoop(b,x,w=1.7,h=1.2,n=5,y=0): [b.box(w,.36,0,h*(n-i)/n,"marbled","marble",cx=x,cy=y-.3-.36*i) for i in range(n)]; [stick(b,(x+s*w/2,y-.1,h+.9),(x+s*w/2,y-.36*n,.95),.05,"iron2",4) for s in (-1,1)]
def doorway(b,x,z,w=1.3,h=2.5,m="sred",fan=True,y=0): b.box(w+.7,.2,z,z+h+.3,"wh","wh",cx=x,cy=y-.08); b.box(w,.24,z,z+h,m,m,cx=x,cy=y-.12); (b.face([(x-w/2*math.cos(t)*1.1,y-.24,z+h+.25+w*.45*math.sin(t)) for t in np.linspace(math.pi,0,9)][::-1],"winlit") if fan else None); [b.box(.24,.3,z,z+h+.3,"wh","wh",cx=x+s*(w/2+.25),cy=y-.16) for s in (-1,1)]; b.box(w+1.2,.5,z+h+(.95 if fan else .3),z+h+(1.2 if fan else .6),"wh","wh",cx=x,cy=y-.2)
def federal(b,w,d,wall,shut,dr,fl=3):   # brick row house: shutters, fanlight, dormers, end chimneys
    H=1.2+3.3*fl; r=shell_(b,w,d,H,wall); n=max(2,round(w/2.5)); fh=3.3; di=0
    for k in range(fl): [win(b,-w/2+w/n*(j+.5),0,1.9+fh*k,1.1,2.0-.15*k,"winlit" if LR_.random()<.25 else "whglass","wh",1,True,shut) for j in range(n) if not(k==0 and j==di)]
    x=-w/2+w/n*(di+.5); stoop(b,x); doorway(b,x,1.2,m=dr); corn(b,r,H-.4,.7,.5); b.T,T0=b.T@move(0,d/2,0),b.T; b.gable(w,d,H+.3,d*.3,"slate",wall,axis="x",o=.4,th=.25); b.T=T0
    for j in range(max(1,n-1)): xx=-w/2+w/max(1,n-1)*(j+.5); b.box(1.3,2.6,H+.9,H+2.5,"wh","slate",cx=xx,cy=1.9); win(b,xx,.6,H+1.15,.8,1.15,"whglass","wh",0,False,None,False); b.T=T0@move(xx,1.9,0); b.gable(1.5,2.8,H+2.5,.6,"slate","wh",axis="y",o=.15,th=.1); b.T=T0
    [chim(b,s*(w/2-.9),d*.5,H+d*.2,3.0,1.4,wall) for s in (-1,1)]
    b.wins(r,1.6,H-.6,fl,3.4,"whglass","wh",.34,.55,only=(1,2,3))
def italianate(b,w,d,wall,shop,aw,name=None,fl=3):   # shopfront with a big bracketed cornice and a flat roof you can use
    H=4.4+3.4*(fl-1); r=shell_(b,w,d,H,wall,"roof2"); b.box(w-.3,.4,.2,4.0,shop,shop,cy=-.15); b.box(w,.8,3.5,4.3,shop,shop,cy=-.25); n=max(2,round(w/2.6)); [b.box(w/n*.76,.1,.8,3.2,"winlit","winlit",cx=-w/2+w/n*(j+.5),cy=-.4) for j in range(n)]; b.box(1.3,.12,.2,3.1,"woodd","woodd",cx=0,cy=-.46); b.awning((-w/2+.4,-.5),(w/2-.4,-.5),3.6,2.0,.9,*aw)
    for k in range(1,fl): [win(b,-w/2+w/n*(j+.5),0,4.9+3.4*(k-1),1.25,2.3,"winlit" if LR_.random()<.2 else "whglass","wh",2,True) for j in range(n)]
    corn(b,r,H-.5,.9,.7,"wh"); b.box(w+1.6,1.5,H+.4,H+1.5,"wh","wh",cy=.1); [b.box(.3,.7,H-.7,H+.4,"wh","wh",cx=-w/2+.4+k*(w-.8)/8,cy=-.55) for k in range(9)]; b.box(3.4,.8,H+1.5,H+2.5,"wh","wh",cy=-.2); b.rim(r,H,.7,1.0,wall)
    g=LR_.randrange(3)
    if g==0: b.box(w*.55,d*.45,H,H+.35,"deck","deck",cy=d*.62); [b.box(w*.5,.8,H+.35,H+.9,"woodd","grs",cy=d*.62+s*d*.2) for s in (-1,1)]; ROOFT.append((b.T@Vector((-1.2,d*.62,H+.35)),0)); ROOFT.append((b.T@Vector((1.6,d*.6,H+.35)),1))
    elif g==1: b.T,T0=b.T@move(w*.18,d*.6,H,20),b.T; [stick(b,(s*.9,t*.9,0),(s*.9,t*.9,2.2),.1,"iron2",4) for s in (-1,1) for t in (-1,1)]; b.cyl(1.35,2.2,4.8,"timber","timber",n=16); b.cyl(1.55,4.8,6.0,"lead","lead",n=16,r1=.1); b.T=T0; b.box(2.4,2,H,H+1.5,"metal","roof",cx=-w*.25,cy=d*.55)
    else: skylight2(b,0,d*.58,w*.5,d*.42,H); chim(b,w*.36,d*.8,H,2.6,1.3,wall)
    b.wins(r,1.4,H-.8,fl,3.4,"whglass","wh",.34,.55,only=(1,2,3))
def skylight2(b,cx,cy,w,d,z): skylt(b,cx,cy,w,d,z,1.4)
def brownstone(b,w,d,wall,fl=3):   # tall stoop, round bay, mansard on top
    H=1.6+3.4*fl; r=shell_(b,w,d,H,wall); bx_=w*.2; n=18; bay=[(bx_+2.1*math.cos(t),2.1*math.sin(t)*.8) for t in np.linspace(math.pi,2*math.pi,n)]; b.prism(bay,0,H-.2,wall,"slate"); b.prism([(bx_+(x-bx_)*1.12,y*1.12) for x,y in bay],H-.5,H+.1,"lime","lime")
    for k in range(fl):
        for t in (math.pi*1.22,math.pi*1.5,math.pi*1.78): T0=b.T; b.T=T0@move(bx_+2.1*math.cos(t),1.68*math.sin(t),0,math.degrees(math.atan2(.8*math.cos(t)*-1,-math.sin(t)))*-1 if False else math.degrees(t)+90); win(b,0,0,2.3+3.4*k,.95,2.1,"winlit" if LR_.random()<.3 else "whglass","lime",0,True,None,True); b.T=T0
        if k: win(b,-w*.3,0,2.3+3.4*k,1.1,2.1,"whglass","lime",1)
    x=-w*.3; stoop(b,x,1.9,1.7,7); doorway(b,x,1.7,1.4,2.6,"woodd"); corn(b,r,H-.4,.8,.6,"lime"); b.prism(r,H+.4,H+.5,wall,"slate"); q=b.rect(w-2.2,d-2.4,0,d/2); z=H+3.4
    for i in range(4): p,s=r[i],r[(i+1)%4]; g_,h_=q[(i+1)%4],q[i]; b.face([(*p,H+.4),(*s,H+.4),(*g_,z),(*h_,z)],"slate")
    b.face([(*p,z) for p in q],"lead"); b.rim(q,z,.4,.35,"copg"); [ (b.box(1.3,1.8,H+.8,H+2.7,"lime","copg",cx=xx,cy=1.0),win(b,xx,.1,H+1.05,.8,1.35,"winlit" if j else "whglass","lime",0,False,None,False)) for j,xx in enumerate((-w*.3,bx_))]; [chim(b,s*(w/2-.8),d*.62,H+2,3.2,1.4,wall) for s in (-1,1)]; b.wins(r,1.8,H-.7,fl,3.3,"whglass","lime",.34,.55,only=(1,2,3))
def bank(b,w,d):   # limestone temple with a stained glass dome
    H=11.5; r=shell_(b,w,d,H,"marble","whroof"); steps(b,w*.8,2.6,1.4,5,"marble",0,-2.6); b.box(w*.84,2.8,0,1.4,"marbled","marble",cy=-1.3); [col(b,-w*.33+j*w*.66/3,-2.1,1.4,9.6,.62,"wh",12) for j in range(4)]; doorway(b,0,1.4,2.2,4.2,"bronze",False); [win(b,s*w*.36,0,2.6,1.6,5,"winlit","wh",1) for s in (-1,1)]; b.box(w*.86,3.2,9.6,11,"wh","wh",cy=-1.2); pedi(b,-w*.42,w*.42,-2.7,3.6,11,3.0,"wh","copg"); corn(b,r,H-.8,1.2,.8); balus(b,b.rect(w-.3,d-.3,0,d/2),H+.4,1.1,"wh",1); b.cyl(4.0,H,H+1.6,"wh","wh",cy=d*.62,n=28); b.dome(3.7,H+1.6,2.7,"glassv2",cy=d*.62,n=28,k=6,ribs="gold2"); b.cyl(.6,H+4.2,H+5,"gold2","gold2",cy=d*.62,n=10); b.wins(r,2,H-1.6,2,3.6,"whglass","wh",.35,.6,only=(1,2,3)); usflag(b,-w*.4,1,H,6.5,3.6)
def statehall(b,w,d):   # brick hall with the white steeple and clocks
    H=9.4; r=shell_(b,w,d,H,"bk0","slate"); n=5; [ (win(b,-w/2+w/n*(j+.5),0,1.6,1.4,2.7,"winlit" if j%2 else "whglass","wh",1),win(b,-w/2+w/n*(j+.5),0,5.5,1.4,2.5,"whglass","wh",1)) for j in range(n) if j!=2]; stoop(b,0,2.4,1.0,4); doorway(b,0,1.0,1.7,3.0,"wh"); win(b,0,0,5.6,2.0,2.7,"whglass","wh",2); b.box(w+.2,.25,4.8,5.1,"wh","wh",cy=-.05); corn(b,r,H-.5,.9,.7); b.hip(w,d,H+.4,3.4,"slate",cy=d/2,o=.7,flat=.3); balus(b,b.rect(w*.6,d*.42,0,d/2),H+3.8,1,"wh",1); [chim(b,s*(w/2-1),d/2+q,H+.6,4.4,1.8,"bk0",3) for s in (-1,1) for q in (-3,3)]
    y=d/2; b.box(5.4,5.4,H,H+7.4,"bk0","wh",cy=y); corn(b,b.rect(5.4,5.4,0,y),H+7,.8,.6); balus(b,b.rect(5.2,5.2,0,y),H+7.8,.9,"wh",.9); [ (setattr(b,"T",b.T),win(b,0,y-2.7,H+4.2,1.3,2.2,"whglass","wh",1))]; b.box(4.4,4.4,H+7.8,H+11.6,"wh","wh",cy=y); corn(b,b.rect(4.4,4.4,0,y),H+11.3,.7,.5)
    for a in (0,90,180,270): T0=b.T; b.T=T0@move(0,y,0,a)@move(0,-2.25,H+9.7,0,0,90); b.cyl(1.45,-.05,.12,"sblk","sblk",n=24); b.cyl(1.25,.12,.18,"fl3","fl3",n=24); b.box(.12,.95,.18,.24,"sblk","sblk",cy=.4); b.box(.7,.12,.18,.24,"sblk","sblk",cx=-.28); b.T=T0
    b.cyl(2.1,H+12,H+16,"glassd","wh",cy=y,n=8); [b.cyl(.28,H+12,H+16,"wh",cx=2.25*math.cos(a),cy=y+2.25*math.sin(a),n=6) for a in np.arange(.39,6.4,.785)]; b.cyl(2.7,H+16,H+16.6,"wh","wh",cy=y,n=8); b.dome(2.3,H+16.6,1.9,"copg",cy=y,n=16,k=5); b.cyl(1.0,H+18.2,H+20,"wh","wh",cy=y,n=8); b.cyl(1.2,H+20,H+27,"copg","copg",cy=y,n=8,r1=.08); ball(b,0,y,H+27.2,.4,.4,.4,"gold2",8,6); b.box(1.8,.1,H+28,H+28.15,"gold2","gold2",cy=y); b.cyl(.07,H+27.4,H+29,"gold2",cy=y,n=5); b.wins(r,1.4,H-.9,2,3.4,"whglass","wh",.34,.55,only=(1,2,3))
def theater(b,w,d):   # old movie palace with a lit marquee and a tall blade sign
    H=13; r=shell_(b,w,d,H,"par2","roof2"); b.box(w*.9,.3,.2,4.0,"sblk","sblk",cy=-.1); [b.box(1.5,.1,.3,3.3,"winlit","winlit",cx=-w*.3+k*w*.15,cy=-.3) for k in range(5)]; b.box(w*.86,4.4,4.2,5.8,"fl4","sbur",cy=-2.0); b.box(w*.78,.1,4.45,5.55,"bulbs","bulbs",cy=-4.24); [b.box(.1,3.6,4.45,5.55,"bulbs","bulbs",cx=s*(w*.43+.02),cy=-2.0) for s in (-1,1)]; [ball(b,-w*.42+k*w*.84/14,-4.2,z,.16,.16,.16,"bulbs",5,4) for k in range(15) for z in (4.15,5.85)]; [b.box(1.5,.35,6.4,11.4,"sgld","sgld",cx=x,cy=-.1) for x in (-w*.4,-w*.2,w*.2,w*.4)]; [win(b,x,0,6.8,1.6,3.8,"winlit","parw",0,False,None,True) for x in (-w*.3,0,w*.3)]
    b.box(1.1,3.0,6.2,17.4,"fl4","fl4",cx=0,cy=-1.7); [b.box(1.3,.3,z,z+.3,"bulbs","bulbs",cx=0,cy=-3.2) for z in np.arange(6.6,17.2,.9)]; [b.box(1.2,2.0,7.2+k*2.1,8.6+k*2.1,"fl6","fl6",cx=0,cy=-1.7) for k in range(5)]; [b.box(w-k*2.4,1.2,H+k*.9,H+.9+k*.9,"par2" if k%2 else "sgld","par0",cy=.6) for k in range(4)]; b.rim(r,H,.7,1,"par2"); vault(b,w-2,d*.66,H,2.6,"lead","par2",cy=d*.62,axis="x",n=10,over=0); [b.ac(s*w*.3,d*.92,H,2.2,1.5) for s in (-1,1)]
def library(b,w,d):   # granite and red tile, arched windows, green roof ridge
    H=11; r=shell_(b,w,d,H,"lime","tile"); n=5
    for j in range(n): x=-w/2+w/n*(j+.5); wd_=w/n*.6; A=[(x-wd_/2,4.6)]+[(x-wd_/2*math.cos(t),8.2+wd_/2*math.sin(t)) for t in np.linspace(0,math.pi,11)]+[(x+wd_/2,4.6)]; b.face([(u*1.0,-.08,z) for u,z in A][::-1],"winlit" if j%2==0 else "whglass"); b.box(.3,.35,4.3,9.6,"wh","wh",cx=x-w/n/2,cy=-.1)
    b.box(w+.3,.3,3.9,4.3,"wh","wh",cy=-.05); [win(b,-w/2+w/n*(j+.5),0,1.4,1.2,1.8,"whglass","wh") for j in (0,4)]; [ (b.box(1.7,.2,.3,3.3,"bronze","bronze",cx=x,cy=-.1)) for x in (-w/n,0,w/n)]; steps(b,w*.62,2.0,.9,4,"marble",0,0); corn(b,r,H-.5,1,.8,"wh"); b.hip(w,d,H+.5,3.6,"tile",cy=d/2,o=.8,flat=0); b.box(w-d*.92 if w>d else 2,.5,H+3.9,H+4.4,"copg","copg",cy=d/2)
    for s in (-1,1): x=s*w*.36; b.box(1.5,2.6,0,1.5,"marbled","marble",cx=x,cy=-1.9); b.T,T0=b.T@move(x,-1.9,1.5),b.T; ball(b,0,.25,.65,.5,.95,.55,"marble",10,7); ball(b,0,-.75,1.1,.45,.45,.5,"marble",9,6); ball(b,0,-.7,1.1,.62,.3,.66,"marbled",10,6); [b.box(.3,1.0,0,.3,"marble","marble",cx=k*.3,cy=-.8) for k in (-1,1)]; b.T=T0
    b.wins(r,1.4,H-1,2,3.4,"whglass","wh",.36,.56,only=(1,2,3))
def tavern(b,w,d,wall="par2"):   # corner tavern with a two-floor porch and a round tower
    H=8.4; r=shell_(b,w,d,H,wall); n=max(3,round(w/2.6)); [win(b,-w/2+w/n*(j+.5),0,1.0+3.9*k,1.2,2.4,"winlit" if (j+k)%2 else "whglass","wh",1,True,"sgrn") for k in (0,1) for j in range(n) if not(k==0 and j==1)]; doorway(b,-w/2+w/n*1.5,.4,1.4,2.6,"sgrn"); b.box(w+.4,2.8,3.9,4.25,"wh","deck",cy=-1.4); b.box(w+.8,3.2,8.0,8.4,"wh","copg",cy=-1.4); b.box(w,2.8,0,.4,"deck","deck",cy=-1.4)
    for j in range(6): x=-w/2+.2+j*(w-.4)/5; b.cyl(.17,.4,3.9,"wh",cx=x,cy=-2.6,n=8); b.cyl(.15,4.25,8,"wh",cx=x,cy=-2.6,n=8)
    balus(b,[(-w/2,-2.6),(w/2,-2.6)],4.25,1,"wh",.7,False); b.T,T0=b.T@move(0,d/2,0),b.T; b.hip(w,d,H,3.4,"tileg",o=.6); b.T=T0; x=w/2-1.4; b.cyl(2.7,0,H+2.6,wall,"wh",cx=x,cy=.6,n=22); b.cyl(3.0,H+2.3,H+2.9,"wh","wh",cx=x,cy=.6,n=22); b.cyl(3.1,H+2.9,H+8.2,"tileg","tileg",cx=x,cy=.6,n=22,r1=.06); ball(b,x,.6,H+8.4,.3,.3,.3,"gold2",7,5)
    for z in (1.2,5.1,8.6):
        for t in (-2.5,-1.57,-.64): T0=b.T; b.T=T0@move(x+2.7*math.cos(t),.6+2.7*math.sin(t),0,math.degrees(t)+90); win(b,0,0,z,.95,1.9,"winlit","wh",0,False,None,True); b.T=T0
    chim(b,-w*.3,d*.55,H+1.6,3.4,1.6,"bk1",3); b.wins(r,1.2,H-.6,2,3.2,"whglass","wh",.34,.55,only=(1,2,3))
def firehouse(b,w,d):
    H=9; r=shell_(b,w,d,H,"bk2","roof2"); [ (b.box(3.6,.3,.1,4.0,"fl4","fl4",cx=s*w*.23,cy=-.1),[b.box(3.6,.05,z,z+.08,"sbur","sbur",cx=s*w*.23,cy=-.28) for z in (1,2,3)],b.box(3.2,.06,3.0,3.7,"winlit","winlit",cx=s*w*.23,cy=-.3),b.box(4.4,.5,4.0,4.5,"lime","lime",cx=s*w*.23,cy=-.15)) for s in (-1,1)]; n=4; [win(b,-w/2+w/n*(j+.5),0,5.3,1.3,2.2,"whglass","wh",2) for j in range(n)]; corn(b,r,H-.4,.9,.7,"lime"); b.rim(r,H,.7,.9,"bk2"); b.box(3.4,3.4,H,H+7.5,"bk2","wh",cx=-w*.3,cy=d*.6); b.wins(b.rect(3.4,3.4,-w*.3,d*.6),H+4,H+7,1,2,"sblk","lime",.6,.8); b.hip(3.4,3.4,H+7.5,2.4,"copg",cx=-w*.3,cy=d*.6,o=.6); skylight2(b,w*.18,d*.55,w*.4,d*.4,H); b.box(2.2,5.6,.4,1.4,"fl4","fl4",cx=w*.23,cy=-4.6); b.box(2.1,2.0,1.4,2.5,"fl4","fl4",cx=w*.23,cy=-6.2); b.box(2.0,.1,1.6,2.3,"glassd","glassd",cx=w*.23,cy=-7.22); [b.box(.2,4.6,2.4+k*.0,2.55,"wood","wood",cx=w*.23+s*.5,cy=-4.0) for s in (-1,1) for k in (0,)]; [b.cyl(.45,0,.9,"rubber","gold2",cx=w*.23+s*1.1,cy=y,n=12) for s in (-1,1) for y in (-6.4,-3.0)]
ROOFT=[]; b=B()
def plant_(kind,x,y,yaw,*a,**k):   # stand a building at plan point x,y with its front facing yaw (0 = south)
    b.T=move(x,-y,0,yaw); kind(b,*a,**k); w,d=a[0],a[1]; c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); q=PC([(x+c*u-s*v,y-(s*u+c*v)) for u,v in ((-w/2,-1),(w/2,-1),(w/2,d+.6),(-w/2,d+.6))]); solid.append(q); BLD.append(q); b.T=None
AW,AR,AB_=("sgrn","aw1"),("aw0","aw1"),("aw3","aw1")
def lemonade(b,w,d):   # Founders' Frozen Lemonade: a sunny yellow Federal house with white columns and a lemon on the cupola
    H=9.6; r=shell_(b,w,d,H,"lemy","slate"); n=5
    [ (win(b,-w/2+w/n*(j+.5),0,1.1,1.35,2.6,"winlit","wh",1) if j not in (1,2,3) else None,win(b,-w/2+w/n*(j+.5),0,5.6,1.35,2.5,"winlit" if j%2 else "whglass","wh",2 if j==2 else 1,True,"sgrn" if j!=2 else None)) for j in range(n)]
    [b.box(.8,.35,0,H-.4,"wh","wh",cx=s*(w/2-.3),cy=-.05) for s in (-1,1)]; b.box(w+.2,.25,4.5,4.85,"wh","wh",cy=-.05); b.box(w*.56,.2,.5,3.4,"winlit","winlit",cy=-.12); [b.box(.14,.1,.5,3.4,"wh","wh",cx=x,cy=-.28) for x in np.linspace(-w*.28,w*.28,7)]; b.box(w*.58,.9,.95,1.15,"wh","marble",cy=-.5)
    b.box(w*.72,3.0,4.1,4.6,"wh","deck",cy=-1.5); [col(b,x,-2.6,.3,4.1,.26,"wh",9) for x in np.linspace(-w*.33,w*.33,5)]; b.box(w*.74,3.2,0,.3,"marbled","marble",cy=-1.5); balus(b,[(-w*.35,-2.8),(w*.35,-2.8)],4.6,.95,"wh",.7,False); b.awning((-w*.34,-2.9),(w*.34,-2.9),3.9,1.7,.7,"fl6","fl3")
    corn(b,r,H-.5,1.0,.8); b.hip(w,d,H+.4,3.4,"lemr",cy=d/2,o=.7,flat=.34); balus(b,b.rect(w*.5,d*.4,0,d/2),H+3.8,.9,"wh",.9); [chim(b,s*(w/2-1),d*.62,H+1,3.6,1.6,"bk4") for s in (-1,1)]
    b.gable(w*.42,2.4,H+.3,1.9,"slate","lemy",cy=.4,axis="y",o=.25) if False else pedi(b,-w*.2,w*.2,-.3,3.6,H+.2,2.1,"wh","lemr"); y=d/2; b.cyl(1.9,H+3.7,H+6.6,"winlit","wh",cy=y,n=8); [b.cyl(.22,H+3.7,H+6.6,"wh",cx=2.0*math.cos(a),cy=y+2.0*math.sin(a),n=6) for a in np.arange(.39,6.4,.785)]; b.cyl(2.5,H+6.6,H+7.1,"wh","wh",cy=y,n=16); b.dome(2.1,H+7.1,1.7,"gold2",cy=y,n=18,k=5)
    b.T,T0=b.T@move(0,y,H+10.5,20,0,0),b.T; ball(b,0,0,0,2.1,1.55,1.55,"lemon",18,12); ball(b,1.95,0,0,.5,.42,.42,"lemon",9,6); ball(b,-1.95,0,0,.5,.42,.42,"lemon",9,6); [b.face(q,"leaf2") or b.face(q[::-1],"leaf2") for q in ([(-1.6,0,.9),(-2.3,.8,1.9),(-3.4,.6,2.0),(-2.6,-.2,1.3)],[(-1.6,0,.9),(-1.2,-1.0,1.9),(-1.8,-1.9,2.2),(-2.1,-.8,1.4)])]; b.T=T0
    b.wins(r,1.4,H-.9,2,3.2,"whglass","wh",.36,.56,only=(1,2,3))
def mercantile(b,w,d):   # the Liberty Square gift shop: red brick, big shop windows, and a stepped front with a star
    H=9.4; r=shell_(b,w,d,H,"bk1","roof2"); n=4; b.box(w-.4,.4,.2,4.0,"snav","snav",cy=-.15); [b.box(w/n*.76,.1,.7,3.3,"winlit","winlit",cx=-w/2+w/n*(j+.5),cy=-.4) for j in range(n)]; b.box(w,.8,3.6,4.9,"snav","snav",cy=-.25); b.awning((-w/2+.4,-.6),(w/2-.4,-.6),3.7,2.3,.9,"aw3","aw1"); [win(b,-w/2+w/n*(j+.5),0,5.7,1.5,2.4,"winlit" if j%2 else "whglass","wh",2) for j in range(n)]
    corn(b,r,H-.5,1.0,.8); [b.box(w*q,1.0,H+z,H+z+1.1,"bk1","lime",cy=.2) for q,z in ((.62,.4),(.42,1.4),(.24,2.4))]; b.T,T0=b.T@move(0,-.34,H+2.0,0,0,90),b.T; b.prism([((1.15 if k%2==0 else .46)*math.sin(k*.62832),(1.15 if k%2==0 else .46)*math.cos(k*.62832)) for k in range(10)][::-1],0,.2,"gold2","gold2"); b.T=T0; b.rim(r,H,.7,1.0,"bk1"); skylight2(b,0,d*.6,w*.56,d*.44,H); usflag(b,-w*.36,1.4,H,6,3.8); usflag(b,w*.36,1.4,H,6,3.8); b.wins(r,1.6,H-.9,2,3.2,"whglass","wh",.36,.56,only=(1,2,3))
def pavilion(b,w,d):   # half outdoors: a roofed stage with a starry blue dome at the back, and an open terrace in front under white beams. Mr. America meets everyone here
    H=6.4; dy=6.6; b.box(w,d,0,.5,"marbled","marble",cy=d/2); b.box(w-1.6,dy-1.0,.5,.54,"lime","lime",cy=dy/2); q=[(( 2.3 if k%2==0 else .95)*math.sin(k*.62832),3.0+(2.3 if k%2==0 else .95)*math.cos(k*.62832)) for k in range(10)][::-1]; b.cyl(2.7,.54,.58,"snav","snav",cy=3.0,n=30); b.prism(q,.58,.62,"fl3","fl3")
    [b.box(1.4 if False else w*.3,.36,0,.25*(2-i),"marbled","marble",cy=-.2-.36*i) for i in range(2)]
    r=b.rect(w,d-dy,0,(d+dy)/2); b.box(w,.6,.5,H,"marble","wh",cy=d-.3); [b.box(.7,d-dy,.5,H,"marble","wh",cx=s*(w/2-.35),cy=(d+dy)/2) for s in (-1,1)]; b.box(w*.66,2.4,.5,1.1,"sbur","sbur",cy=d-1.9); [b.box(1.12,.12,1.1,H-.4,("fl4","fl3")[k%2],("fl4","fl3")[k%2],cx=-w*.30+k*1.1,cy=d-.7) for k in range(10)]
    [col(b,x,dy+.5,.5,H,.36,"wh",12) for x in np.linspace(-w/2+.8,w/2-.8,6)]; b.prism(r,H,H+1.2,"wh","whroof"); corn(b,r,H+1.0,.8,.6); [b.box(.55,.12,H+.3,H+.85,"snav","snav",cx=x,cy=dy-.07) for x in np.linspace(-w/2+1.2,w/2-1.2,11)]; yy=(d+dy)/2+.1
    b.cyl(2.9,H+1.2,H+2.6,"wh","wh",cy=yy,n=26); [b.box(.7,.3,H+1.5,H+2.4,"winlit","wh",cx=2.85*math.cos(a),cy=yy+2.85*math.sin(a)) for a in np.arange(-2.7,-.3,.6)]; b.dome(2.8,H+2.6,2.3,"snav",cy=yy,n=26,k=8); [ball(b,2.84*math.cos(t)*math.cos(e_),yy+2.84*math.sin(t)*math.cos(e_),H+2.6+2.34*math.sin(e_),.24,.24,.18,"fl3",6,4) for e_,n_ in ((.3,10),(.75,7),(1.15,4)) for t in np.arange(0,6.28,6.283/n_)]; b.cyl(.38,H+4.7,H+5.5,"gold2","gold2",cy=yy,n=10); usflag(b,0,yy,H+5.3,5,3.4)
    for s in (-1,1):   # the open terrace: slim white columns and beams, with bunting along the front
        [(b.box(.9,.9,.5,1.3,"wh","wh",cx=s*x,cy=.7),b.cyl(.2,1.3,5.2,"wh",cx=s*x,cy=.7,n=9)) for x in (w/2-.7,w/2-5.0)]; b.box(.24,dy,5.2,5.5,"wh","wh",cx=s*(w/2-.7),cy=dy/2); b.box(.24,dy,5.2,5.5,"wh","wh",cx=s*(w/2-5.0),cy=dy/2); balus(b,[(s*(w/2-.4),.5),(s*(w/2-.4),dy)],.5,.8,"wh",.7,False)
        pts=[(s*(w/2-.7)+(-s*(w/2-5.0)+0-s*(-.0)-0)*0-s*t*(4.3),.5,5.15-1.0*4*t*(1-t)*.6) for t in np.linspace(0,1,7)]; [b.face(f,("fl4","fl3","snav")[k%3]) for k,(p,q_) in enumerate(zip(pts,pts[1:])) for f in ([p,q_,(q_[0],q_[1],q_[2]-.6),(p[0],p[1],p[2]-.6)],[p,q_,(q_[0],q_[1],q_[2]-.6),(p[0],p[1],p[2]-.6)][::-1])]
    b.box(w-1.0,.24,5.2,5.5,"wh","wh",cy=.7); [b.box(w-1.0,.12,5.5,5.62,"wh","wh",cy=y_) for y_ in (2.1,3.5,4.9)]
    x,y=0,2.6; [b.cyl(.17,.6,1.7,("fl4","fl3")[k%2],cx=x+(k-.5)*.46,cy=y,n=7) for k in range(2)]; b.cyl(.46,1.7,3.0,"snav",cx=x,cy=y,n=10,r1=.36); ball(b,x,y,3.3,.3,.3,.34,"peach",8,6); b.cyl(.62,3.5,3.58,"fl3","fl3",cx=x,cy=y,n=14); b.cyl(.36,3.58,3.85,"snav",cx=x,cy=y,n=12); b.cyl(.34,3.85,4.7,"fl4","fl3",cx=x,cy=y,n=12)
    [ (b.cyl(.2,.55,1.3,m,cx=u,cy=v,n=7,r1=.15),ball(b,u,v,1.5,.15,.15,.17,"peach",6,4)) for u,v,m in ((-1.6,1.4,"sgrn"),(-.9,1.0,"fl6"),(1.5,1.3,"steal"),(3.4,1.2,"sbur"),(4.2,1.5,"fl5"),(5.0,1.2,"sgrn"))]
M("lemr","#f3c63e",.6,.12,.4,.35,"seam",.55); M("lemy","#f7c935",.85,.07,.5,.18,"course",1.1); M("lemon","#ffd92e",.5,.08,1.2,.3,spec=.5)
# one row on each side of the avenue. West faces east (yaw 90), east faces west (yaw -90)
XW,XE=723.8,746.2
for kind,y,a in ((library,231.8,(14.4,15)),(statehall,246.8,(15.4,15)),(bank,261.6,(13.6,15)),(brownstone,272.0,(7,14.4,"brown")),(federal,279.2,(7,14,"bk4","sgrn","sblk"))): plant_(kind,XW-(2.9 if kind is bank else 0),y,90,*a)
for kind,y,a in ((theater,231.4,(13.4,16)),(italianate,243.1,(9.8,15,"bk5","snav",AB_)),(brownstone,251.7,(7.2,14.4,"bk3")),(mercantile,261.8,(12.6,14.4)),(federal,271.9,(7.2,14,"bk0","snav","sred")),(italianate,279.7,(7.8,14.6,"par1","sgrn",AW))): plant_(kind,XE,y,-90,*a)
# the two corners look south at the White House: lemonade on the left, the gift shop on the right
plant_(lemonade,715.2,299.6,0,16.6,14.4); b.done("av1"); letter("FOUNDERS' FROZEN LEMONADE",715.2,-299.6-2.95,5.0,.86,0,"sgrn",d=.18); b=B()
plant_(tavern,754.8,299.6,0,16.6,14,"par4"); b.done("av2")
b=B(754.6,261.4); b.box(13.2,.35,12.6,15.0,"snav","snav"); b.box(13.6,.42,12.4,12.65,"gold2","gold2"); b.box(13.6,.42,14.95,15.2,"gold2","gold2"); [ (b.box(.22,.22,9.4,12.5,"iron2","iron2",cx=u),stick(b,(u,0,12.4),(u,2.0,9.6),.09,"iron2",5)) for u in (-5.6,-1.9,1.9,5.6)]; b.done("roofsign"); letter("LIBERTY MERCANTILE",754.6,-261.4-.24,13.2,1.0,0,"gold2",d=.16,font="cinzel"); b=B()
# along the top street, north side, facing south where every front shows
YT=204.8; X=686.4
for kind,a in ((italianate,(9.6,12.5,"bk3","sgrn",AW)),(federal,(7.4,12,"bk0","sblk","sred")),(brownstone,(7.6,12.5,"brown")),(firehouse,(12.4,13)),(federal,(7.2,12,"bk4","snav","sgrn")),(italianate,(8.4,12,"par1","sbur",AR))): X-=a[0]/2+.05; plant_(kind,X,YT,0,*a); X-=a[0]/2
X=783.6
for kind,a in ((pavilion,(16.9,12.4)),(brownstone,(7.6,12.5,"bk5")),(tavern,(12.6,12)),(federal,(7,12,"bk0","snav","sred")),(italianate,(8.6,12,"par4","sgrn",AW))): X+=a[0]/2+.05; plant_(kind,X,YT,0,*a); X+=a[0]/2
b.done("avenue")
# the avenue itself: a general on horseback, flags on lines, lemonade cart, benches and lamps
b=B(735,262); b.box(5.2,3.4,0,.6,"marbled","marbled"); b.box(4.0,2.3,.6,3.2,"marble","marbled"); b.box(4.4,2.7,3.2,3.6,"marble","marble"); b.T=move(0,0,3.6,-14); ball(b,0,0,1.75,1.25,.5,.55,"bronze",12,8); tube(b,[(-1.0,0,2.0),(-1.55,0,2.7),(-1.75,0,3.15)],[.42,.3,.24],"bronze",8); tube(b,[(-1.65,0,3.15),(-2.25,0,2.85)],[.24,.15],"bronze",7); [tube(b,[(x_,y_,1.5),(x_+q,y_,.8),(x_+q*.6,y_,0)],[.2,.13,.12],"bronze",6) for x_,y_,q in ((.85,.28,.1),(.85,-.28,-.1),(-.8,.28,-.15))]; tube(b,[(-.8,-.28,1.5),(-1.5,-.28,1.35),(-1.45,-.28,.8)],[.2,.13,.11],"bronze",6); tube(b,[(1.2,0,1.9),(1.65,0,1.5),(1.7,0,.7)],[.16,.14,.05],"bronze",6); b.box(.5,.45,2.1,3.2,"bronze","bronze",cx=.1); ball(b,.08,0,3.55,.25,.25,.3,"bronze",8,6); b.cyl(.42,3.72,3.82,"bronze","bronze",cx=.08,n=10); tube(b,[(-.1,-.25,3.0),(-.8,-.5,3.5),(-1.5,-.55,4.1)],.08,"bronze",5); b.T=None; b.done("statue"); solid.append(Point(735,262).buffer(3.4))
def cart(x,y,c1,c2,yaw=0,lem=True):
    b=B(x,y,yaw); b.box(2.9,1.5,.6,1.7,c1,c2); b.box(3.1,1.7,1.7,1.85,"wood","wood"); [ring(b,s*1.0,-.85,.55,.45,.07,"woodd",axis="y",n=16,m=4) for s in (-1,1)]; [stick(b,(s*1.35,t*.7,1.8),(s*1.35,t*.7,3.2),.05,"wh",4) for s in (-1,1) for t in (-1,1)]
    for i in range(8): b.face([(-1.7+i*.425,-1.2,3.0),(-1.7+(i+1)*.425,-1.2,3.0),(-1.7+(i+1)*.425,0,3.7),(-1.7+i*.425,0,3.7)],c1 if i%2 else c2); b.face([(-1.7+(i+1)*.425,1.2,3.0),(-1.7+i*.425,1.2,3.0),(-1.7+i*.425,0,3.7),(-1.7+(i+1)*.425,0,3.7)],c1 if i%2 else c2)
    if lem: [ball(b,-.9+k*.45,-.2,2.05,.2,.2,.2,"fl6",7,5) for k in range(5)]
    b.done("cart"); solid.append(Point(x,y).buffer(2.2))

b=B(); b.fine=True
for y in range(232,304,9):
    Pa,Pb=(724.8,-y,8.4),(745.2,-y,8.4); pts=[(Pa[0]+(Pb[0]-Pa[0])*t,-y,8.4-2.0*4*t*(1-t)) for t in np.linspace(0,1,23)]; tube(b,pts,.035,"iron2",3,False); [b.face([(p[0],p[1]-.02,p[2]),(q[0],q[1]-.02,q[2]),((p[0]+q[0])/2,p[1]-.02,p[2]-.75)],("fl4","fl3","fl5")[k%3]) for k,(p,q) in enumerate(zip(pts,pts[1:]))]
b.done("bunting")
