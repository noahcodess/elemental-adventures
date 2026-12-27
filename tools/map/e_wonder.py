# ═════════ Wonder Gardens: a garden for little kids where everything is giant. Toy-block gate, carousel, teacup glasshouse, tulip kiosk, storybook house, Rainbow Run
WQ=random.Random(41); M("wpk","#f2a0c0",.6,.08,.4,.1); M("wcr","#fff4dc",.6,.06,.4,.1); M("wmint","#9ddcc4",.6,.08,.4,.1); M("stem","#4f9d3f",.7,.15,.6,.2); M("stemd","#3a7d34",.7,.15,.6,.2); M("wgls","#c9eef0",.1,.1,.3,.05,spec=.95); M("bulbA","#fff0b8",.4,.03,1,0,emit=2)
RB=[f"rb{i}" for i in range(6)]
def flower(b,x,y,h,r,m,c="rb2",kind=0,z=0):   # flowers taller than you
    tube(b,[(x,-y,z),(x+.12*h*math.sin(x),-y+.05*h,z+h*.55),(x+.08*h*math.sin(x),-y,z+h)],[.09*r+.05,.08*r+.04,.07*r+.04],"stem",6); X,Yy,Z=x+.08*h*math.sin(x),-y,z+h
    for s in (-1,1): P_=[(x,-y,z+h*.22),(x+s*r*.9,-y-.3*r,z+h*.42),(x+s*r*1.5,-y-.1*r,z+h*.36),(x+s*r*.8,-y+.25*r,z+h*.24)]; b.face(P_,"stemd"); b.face(P_[::-1],"stemd")
    if kind==0:   # daisy, tipped toward you
        T0=getattr(b,"T",None); b.T=move(X,Yy,Z,0,0,24); n=9
        for k in range(n): a=6.283*k/n; u,v=math.cos(a),math.sin(a); f=[(u*r*.25-v*r*.16,v*r*.25+u*r*.16,.02),(u*r*.25+v*r*.16,v*r*.25-u*r*.16,.02),(u*r*.7+v*r*.30,v*r*.7-u*r*.30,.1),(u*r,v*r,.06),(u*r*.7-v*r*.30,v*r*.7+u*r*.30,.1)]; b.face(f,m); b.face(f[::-1],m)
        ball(b,0,0,.1,r*.34,r*.34,r*.22,c,9,6); b.T=T0
    else:   # tulip
        for k in range(6): a=1.047*k; u,v=math.cos(a),math.sin(a); f=[(X+u*r*.2,Yy+v*r*.2,Z),(X+(u*.72-v*.42)*r*.7,Yy+(v*.72+u*.42)*r*.7,Z+r*.6),(X+u*r*.62,Yy+v*r*.62,Z+r*1.5),(X+(u*.72+v*.42)*r*.7,Yy+(v*.72-u*.42)*r*.7,Z+r*.6)]; b.face(f,m); b.face(f[::-1],m)
def shroom(b,x,y,h,r,m="rb0"): b.cyl(r*.32,0,h,"wcr",cx=x,cy=-y,n=10,r1=r*.24); b.dome(r,h-.1,r*.72,m,cx=x,cy=-y,n=18,k=5); [ (lambda a,q:ball(b,x+r*q*math.cos(a),-y+r*q*math.sin(a),h-.05+r*.72*math.sqrt(max(0,1-q*q)),r*.14,r*.14,r*.07,"wcr",6,4))(k*1.05+x,.62 if k%2 else .3) for k in range(6)]
# ── the gate of toy blocks across the rainbow path
b=B(828,403.4); T_="WONDER"; cols=RB
for s in (-1,1):
    for k in range(3): b.T=move(s*8.6,0,k*2.6,(-8,6,-4)[k]*s); b.box(2.5,2.5,.02,2.58,cols[(k*2+(s>0))%6],"wcr"); [b.box(1.9,.1,.35,2.25,"wcr","wcr",cy=o*1.26) for o in (-1,)]; b.T=None
b.box(20.4,2.3,7.8,8.5,"rb4","rb2"); b.done("gate"); 
for row,(tx,z,hh) in enumerate((("WONDER",8.5,2.7),)):
    b=B(828,403.4)
    for k,ch in enumerate(tx): X=-7.6+k*3.04; b.T=move(X,0,z,(-7,4,-3,6,-5,3)[k]); b.box(2.7,2.4,0,hh,cols[k%6],cols[(k+2)%6]); b.box(2.2,.1,.25,hh-.25,"wcr","wcr",cy=-1.22); b.T=None; letter(ch,828+X,-403.4-1.3,z+.42,2.3,0,cols[k%6],d=.12)
    b.done("blocks")
letter("GARDENS",828,-403.4-1.3,7.86,.66,0,"wcr",d=.1); [solid.append(Point(828+s*8.6,403.4).buffer(2)) for s in (-1,1)]
# ── Skyspinner Carousel: striped flower canopy on a golden center, horses, birds and bees two by two
x,y,R_=CARO; r=13.0; b=B(x,y); b.cyl(r+.9,0,.45,"wpk","wcr",n=48); b.cyl(r+.2,.45,.7,"gold2","wood",n=48); ns=24; zc,zt=8.4,14.2
for k in range(ns):
    a0,a1=6.28318*k/ns,6.28318*(k+1)/ns; m=RB[(k//2)%6] if k%2==0 else "wcr"; pr=[(r+1.0,zc),(r*.72,zc+2.6),(r*.40,zc+4.1),(r*.17,zt)]
    for (ra,za),(rb_,zb) in zip(pr,pr[1:]): b.face([(ra*math.cos(a0),ra*math.sin(a0),za),(ra*math.cos(a1),ra*math.sin(a1),za),(rb_*math.cos(a1),rb_*math.sin(a1),zb),(rb_*math.cos(a0),rb_*math.sin(a0),zb)],m,True)
    am=(a0+a1)/2; b.face([((r+1.0)*math.cos(a0),(r+1.0)*math.sin(a0),zc),((r+1.0)*math.cos(a0),(r+1.0)*math.sin(a0),zc-.5),((r+1.1)*math.cos(am),(r+1.1)*math.sin(am),zc-1.3),((r+1.0)*math.cos(a1),(r+1.0)*math.sin(a1),zc-.5),((r+1.0)*math.cos(a1),(r+1.0)*math.sin(a1),zc)],"wpk" if k%2 else "rb2"); ball(b,(r+1.05)*math.cos(a0),(r+1.05)*math.sin(a0),zc+.1,.24,.24,.24,"bulbA",6,4)
b.cyl(r*.17+.3,zt-.1,zt+1.7,"gold2","gold2",n=18); [b.box(.7,.7,zt+.2,zt+1.3,"winlit","winlit",cx=2.4*math.cos(a),cy=2.4*math.sin(a)) for a in np.arange(-2.6,-.4,.42)]; b.cyl(2.8,zt+1.7,zt+4.2,"wpk","wpk",n=18,r1=.2); b.cyl(3.4,.7,zc,"wmint","wmint",n=16); [b.box(1.2,.1,2,5,"winlit","gold2",cx=3.4*math.cos(a),cy=3.4*math.sin(a)) for a in np.arange(0,6.28,.785)]; b.cyl(.1,zt+4,zt+6,"gold2",n=5); b.done("carousel"); b=B(x,y); flower(b,0,0,.7,1.9,"wpk","rb2",0,zt+4.4)
for k in range(16):   # the ride-on animals around the open edge
    a=k*.3927+.1; q=(r-1.4) if k%2 else r-3.4; u,v=q*math.cos(a),q*math.sin(a); m=("wcr","wpk","wmint","rb2","rb4")[k%5]; b.cyl(.08,.7,zc,"gold2",cx=u,cy=v,n=5); b.T=move(u,v,2.0+.5*math.sin(k*2.1),math.degrees(a)+90); ball(b,0,0,0,1.0,.42,.46,m,9,6); tube(b,[(.7,0,.2),(1.15,0,.95)],[.3,.24],m,7); ball(b,1.4,0,1.05,.42,.2,.22,m,7,5); [b.cyl(.09,-1.1,-.2,m,cx=c,cy=e,n=5) for c in (-.6,.6) for e in (-.2,.2)]; tube(b,[(-.9,0,.2),(-1.3,0,-.3)],[.14,.05],RB[k%6],5); b.box(.6,.7,.3,.5,RB[(k+2)%6],RB[(k+2)%6]); b.T=None
b.done("horses"); solid.append(Point(x,y).buffer(r+1.2)); b=B(); [flower(b,x+18.6*math.cos(a),y+17.4*math.sin(a),WQ.uniform(2.0,3.0),WQ.uniform(.9,1.25),RB[k%6] if k%2 else "wpk","rb2" if k%6!=2 else "rb5",k%3==0) for k,a in enumerate(np.arange(0,6.2,.4)) if not wring.buffer(4.6).contains(Point(x+18.6*math.cos(a),y+17.4*math.sin(a)))]; b.done("flowers1")
# ── Teacup Garden Café: a glasshouse with a teapot on its dome, and giant cups for planters
x0,y0,x1,y1=TEA.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; b=B(cx,cy); w,d=x1-x0,y1-y0-2; b.box(w,d,0,1.1,"wcr","wmint"); b.box(w-.6,d-.6,1.1,5.4,"wgls","wmint"); b.fine=True; [b.box(.22,.22,1.1,5.5,"wcr","wcr",cx=-w/2+w*k/14,cy=-d/2+.2) for k in range(15)]; [b.box(w,.24,z,z+.2,"wcr","wcr",cy=-d/2+.2) for z in (2.9,5.3)]; b.fine=False
def vaultg(xa,xb,rr,z,n=10):
    m=int((xb-xa)/2.4)
    for i in range(m):
        for k in range(n): a0,a1=math.pi*k/n,math.pi*(k+1)/n; u0,u1=xa+(xb-xa)*i/m,xa+(xb-xa)*(i+1)/m; b.face([(u0,-rr*math.cos(a0),z+rr*.55*math.sin(a0)),(u1,-rr*math.cos(a0),z+rr*.55*math.sin(a0)),(u1,-rr*math.cos(a1),z+rr*.55*math.sin(a1)),(u0,-rr*math.cos(a1),z+rr*.55*math.sin(a1))],"wgls",True)
    b.fine=True; [tube(b,[(xa+(xb-xa)*i/m,-rr*math.cos(a),z+rr*.55*math.sin(a)+.05) for a in np.linspace(0,math.pi,12)],.13,"wcr",5) for i in range(m+1)]; [tube(b,[(xa,-rr*math.cos(a),z+rr*.55*math.sin(a)+.05),(xb,-rr*math.cos(a),z+rr*.55*math.sin(a)+.05)],.1,"wcr",5) for a in (.5,1.05,1.57,2.1,2.64)]; b.fine=False
vaultg(-w/2+.2,-7.5,d/2-.5,5.4); vaultg(7.5,w/2-.2,d/2-.5,5.4); b.box(15.4,d+1.6,0,7.0,"wcr","wmint"); [b.box(1.9,.2,.6,5.8,"winlit","wcr",cx=u,cy=-d/2-.9) for u in (-5.6,-2.9,2.9,5.6)]; b.box(2.8,.2,.1,4.6,"wmint","wcr",cy=-d/2-.9); b.dome(6.6,7.0,5.6,"wgls",n=20,k=7,ribs="wcr") if True else None; b.cyl(6.9,6.8,7.3,"gold2",n=24)
zt=12.4; b.dome(2.0,zt+1.0,1.3,"wpk",n=16,k=5); b.cyl(1.4,zt,zt+1.05,"wpk",n=16,r1=2.0); ball(b,0,0,zt+2.5,.35,.35,.35,"gold2",7,5); tube(b,[(1.7,0,zt+.8),(2.7,0,zt+1.2),(3.1,0,zt+2.2)],[.4,.28,.2],"wpk",7); ring(b,-2.2,0,zt+1.1,.8,.18,"wpk",axis="y",n=14,m=5); b.done("teahouse"); letter("TEACUP GARDEN",cx,-cy-d/2-1.2,5.95,.92,0,"rb5",d=.12); solid.append(sbox(x0-1,y0-1,x1+1,y1+1)); b=B()
for k,(X,Y) in enumerate(((923,390),(931,393.4),(957,393.4),(967,390),(975,384),(919,383))):   # giant teacups full of flowers
    m=("wpk","wmint","rb2","wcr","rb4","wpk")[k]; b.cyl(2.3,0,.25,"wcr","wcr",cx=X,cy=-Y,n=20); b.cyl(1.1,.25,1.9,m,"soil2",cx=X,cy=-Y,n=20,r1=1.75); b.cyl(1.8,1.75,1.95,"gold2",cx=X,cy=-Y,n=20); ring(b,X+2.0,-Y,1.1,.55,.15,m,axis="y",n=12,m=5); [ball(b,X+1.1*math.cos(a),-Y+1.1*math.sin(a),2.2,.5,.5,.45,RB[(k+j)%6],7,5) for j,a in enumerate(np.arange(0,6.2,.9))]; solid.append(Point(X,Y).buffer(2.4))
UW=[umbrella(a,"white") for a in ("rb0","rb4","rb2","rb5")]; [put(UW[k%4],X,Y,.9,k) for k,(X,Y) in enumerate(((937,390.4),(942.6,392.6),(948,390.4),(952.6,392.4)))]; solid.append(sbox(934,388,955,395)); b.done("cups")
# ── Petal Pops: a giant tulip you order from. Sprout House: a storybook cottage under a mushroom roof
X,Y=PETAL; b=B(X,Y); b.cyl(3.0,0,3.0,"wcr","wmint",n=16); b.box(3.4,.3,1.0,2.6,"winlit","wcr",cy=-2.95); b.box(3.8,.9,.85,1.0,"wpk","wpk",cy=-3.2)
for ring_,(R1,hp,m) in enumerate(((5.0,8.4,"rb0"),(4.2,9.6,"wpk"))):
    for k in range(6):
        a=1.0472*k+ring_*.52; n=8; L_=[]; 
        for j in range(n+1): t=j/n; rr=2.2+(R1-2.2)*math.sin(t*2.1)*1.1-(t**4)*1.0; hw=1.9*math.sin(max(.12,min(1,t*1.0))*math.pi*.86+.35)*1.25; z=2.8+hp*.62*t; L_.append(((rr*math.cos(a)-hw*math.sin(a)*1,rr*math.sin(a)+hw*math.cos(a),z),(rr*1.05*math.cos(a),rr*1.05*math.sin(a),z),(rr*math.cos(a)+hw*math.sin(a),rr*math.sin(a)-hw*math.cos(a),z)))
        for j in range(n):
            for e in (0,1): f=[L_[j][e],L_[j][e+1],L_[j+1][e+1],L_[j+1][e]]; b.face(f,m,True); b.face(f[::-1],m,True)
[ (lambda a:(b.face([(3*math.cos(a),3*math.sin(a),.2),(6.6*math.cos(a-.3),6.6*math.sin(a-.3),1.8),(8.6*math.cos(a),8.6*math.sin(a),1.0),(6.6*math.cos(a+.3),6.6*math.sin(a+.3),1.8)],"stem")))(a_) for a_ in (.5,2.2,3.5,5.6)]; ball(b,0,0,7.4,1.5,1.5,1.6,"rb2",10,7); b.done("tulip"); letter("PETAL POPS",X,-Y-3.4,2.7,.7,0,"rb5",d=.12); solid.append(Point(X,Y).buffer(5.6))
X,Y=SPROUT; b=B(X,Y); b.cyl(6.2,0,8.4,"wcr","wmint",n=24); b.dome(8.6,8.0,5.6,"rb0",n=30,k=8); b.cyl(8.6,7.8,8.1,"wcr","wcr",n=30); [ (lambda a,q,s:ball(b,8.6*q*math.cos(a),8.6*q*math.sin(a),8.0+5.6*math.sqrt(1-q*q),s,s,s*.4,"wcr",10,6))(a_,q_,s_) for a_,q_,s_ in ((-1.6,.62,1.25),(-.6,.7,1.0),(-2.7,.7,1.05),(.5,.6,1.1),(1.6,.55,1.2),(2.7,.45,.9),(-1.0,.25,.8))]; b.box(2.4,.4,0,3.6,"rb4","rb4",cy=-6.15); b.face([(-1.2,-6.36,3.6),(1.2,-6.36,3.6)]+[(1.2*math.cos(t),-6.36,3.6+1.1*math.sin(t)) for t in np.linspace(.2,2.94,8)],"rb4"); [ (b.box(1.7,.5,2.2,4.6,"winlit","rb2",cx=6.1*math.cos(a),cy=5.9*math.sin(a))) for a in (-2.25,-.9)]; b.box(1.2,1.2,8,15,"rb2","rb1",cx=3.6,cy=1.6); [ball(b,3.6+.5*q,1.6+.3*q,15.6+1.3*q,.4+.22*q,.4+.22*q,.4+.18*q,"rockw",8,6) for q in range(4)]; b.done("sprout"); letter("SPROUT HOUSE",X,-Y-6.5,5.6,.72,0,"rb3",d=.14); solid.append(Point(X,Y).buffer(9.4))
# ── Rainbow Run: a launched caterpillar over the garden, the track painted in six colors on red supports
exec(open("coaster.py").read())
RR=[(1034,398,2.6),(1022,398,2.6),(1008,398,2.6),(996,401,3),(984,410,4.6),(970,420,8),(954,428,11),(936,431,9),(920,430,5),(906,434,4),(893,442,6),(880,440,10),(873,428,13),(877,416,13),(890,414,10),(906,419,7),(921,419,8),(938,416,12),(955,415,12.5),(970,429,9),(976,441,6),(966,451,4),(950,453,5),(934,447,8),(922,440,11),(908,447,10),(909,457,7),(926,461,5),(950,463,5),(975,461,8),(995,452,12),(1008,438,13),(1020,425,9),(1036,421,6),(1050,428,7),(1060,420,11),(1062,404,12),(1056,392,8),(1047,392,4),(1041,397,2.8)]
Prr=cat_(RR); Wr,Tr_,Ur,Sr=track(Prr,True,"rb0","rb0","tri","rb0",v0=12,every=8,colors=RB,skip=[(1022,398,16)],scale=1.1,rr=.27,fins=((.0,.04),))
def cater(b,k):
    m=("rb3","rb1","rb2","rb4","rb5","rb0")[k%6]; ball(b,0,0,.75,1.25,.95,.75,m,12,7); [(ball(b,-.1,u,1.75,.2,.2,.24,WQ.choice(("peach","woodd")),6,4),b.cyl(.2,1.2,1.6,RB[(k+2)%6],cx=-.1,cy=u,n=6)) for u in (-.4,.4)]
    if k==0: ball(b,1.5,0,1.2,.95,.95,.9,"rb3",12,8); [ball(b,2.2,u,1.6,.22,.22,.26,"wcr",7,5) for u in (-.4,.4)]; [ball(b,2.38,u,1.62,.1,.1,.13,"sblk",6,4) for u in (-.4,.4)]; [(tube(b,[(1.4,u,2.0),(1.7,u*1.6,2.9)],.07,"sblk",4),ball(b,1.7,u*1.6,2.95,.18,.18,.18,"rb2",6,4)) for u in (-.4,.4)]
[cars_(Wr,Tr_,Ur,Sr,i0,8,2.5,cater) for i0 in (int(np.argmin(np.hypot(Prr[:,0]-930,Prr[:,1]-431))),int(np.argmin(np.hypot(Prr[:,0]-1016,Prr[:,1]-430))))]
x0,y0,x1,y1=RRST.bounds; b=B((x0+x1)/2,(y0+y1)/2); w,d=x1-x0,y1-y0; b.box(w,d,0,1.6,"wmint","wood"); [b.cyl(.25,1.6,6.0,RB[k%6],cx=u,cy=v,n=8) for k,u in enumerate(np.linspace(-w/2+.8,w/2-.8,7)) for v in (-d/2+.6,d/2-.6)]; n=14
for k in range(n):   # a roof that bends like a rainbow
    a0,a1=math.pi*k/n,math.pi*(k+1)/n
    for j in range(6): u0,u1=-w/2-.8+(w+1.6)*j/6,-w/2-.8+(w+1.6)*(j+1)/6; q=lambda a:(-(d/2+.8)*math.cos(a),6+3.4*math.sin(a)); (v0_,z0_),(v1_,z1_)=q(a0),q(a1); b.face([(u0,v0_,z0_),(u1,v0_,z0_),(u1,v1_,z1_),(u0,v1_,z1_)],RB[j],True)
b.box(16,.5,6.0,8.2,"wcr","wcr",cy=-d/2-1.2); b.done("rrstation"); letter("RAINBOW RUN",(x0+x1)/2,-y1-1.5,6.3,1.35,0,"rb0",d=.15); solid.append(sbox(x0-1,y0-1,x1+1,y1+3))
# a red toy fence around the coaster lawn, giant flowers and mushrooms everywhere, and strings of colored lights
FEN=LineString([(870,412),(866,430),(872,450),(900,466),(950,470),(996,464),(1018,446),(1050,440),(1070,424),(1068,398)]); b=B(); b.fine=True
for t in np.arange(0,FEN.length,1.5): p=FEN.interpolate(t); b.cyl(.16,0,1.35,"rb0" if int(t/1.5)%2 else "wcr",cx=p.x,cy=-p.y,n=6); ball(b,p.x,-p.y,1.45,.2,.2,.2,"rb2",5,4)
[tube(b,[(p.x,-p.y,z) for p in (FEN.interpolate(t) for t in np.arange(0,FEN.length,3))],.08,"rb0",4,False) for z in (.5,1.1)]; b.done("fence"); trk=LineString([(p[0],p[1]) for p in Prr]+[(Prr[0][0],Prr[0][1])]); HW=U([wonder,trk.buffer(2.2),tramw.buffer(2)]+[q for q in solid[-60:]]); b=B(); PLW=[]
for _ in range(6000):
    a_,c_=WQ.uniform(836,1066),WQ.uniform(330,468); p=Point(a_,c_)
    if len(PLW)>74 or HW.distance(p)<1.7 or wonder.distance(p)>46 or any(math.hypot(a_-u,c_-v)<7.5 for u,v in PLW): continue
    if fiesta.distance(p)<6 or c_<336 and a_<905: continue
    PLW.append((a_,c_)); k=len(PLW); h=WQ.uniform(3.0,6.2)
    if k%5==0: shroom(b,a_,c_,WQ.uniform(1.8,3.4),WQ.uniform(1.5,2.5),RB[k%6] if k%2 else "rb0")
    else: flower(b,a_,c_,h,h*WQ.uniform(.30,.40),(RB+["wpk","wcr"])[k%8],"rb2" if k%8!=2 else "rb1",k%3==1); (flower(b,a_+1.6,c_+.9,h*.6,h*.24,(RB+["wpk"])[(k+3)%7],"rb2" if (k+3)%7!=2 else "rb5",k%2) if k%2 else None)
    solid.append(Point(a_,c_).buffer(1.6))
b.done("giants"); solid.append(trk.buffer(1.9)); b=B(); b.fine=True
q=[off(wring,s*5.6) for s in (-1,1)]; nl=22
for k in range(nl):   # posts with strings of colored bulbs across the rainbow path
    t=wring.length*k/nl; p=wring.interpolate(t); a1,a2=[l.interpolate(l.project(p)) for l in q]
    for e in (a1,a2): b.cyl(.13,0,5.2,"wcr",cx=e.x,cy=-e.y,n=6); ball(b,e.x,-e.y,5.4,.35,.35,.35,RB[k%6],7,5)
    P_=[(a1.x+(a2.x-a1.x)*u,-(a1.y+(a2.y-a1.y)*u),5.2-1.0*4*u*(1-u)) for u in np.linspace(0,1,11)]; tube(b,P_,.03,"iron2",3,False); [ball(b,u,v,z-.15,.17,.17,.2,RB[(k+j)%6],6,4) for j,(u,v,z) in enumerate(P_[1:-1])]
b.done("bulbs_")
