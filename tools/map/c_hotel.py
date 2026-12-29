"""Celestia Gardens Resort. Three parts: the roads and lot, the pool and terrace (both painted on the ground), and the building, bridge, pool garden and dock."""
#@@@
_hj=jx; jx=U([hrd.buffer(-3.9).buffer(0),HLOT.buffer(3)]) if 0 else HLOT.buffer(3)
for l in RDH: [stripe(par(l,d),Y_,.18,None,ell(LX,LY,LA_+6,LB_+6)) for d in (-.26,.26)]
_c=ell(LX,LY,LA_,LB_).exterior; g.line(list(_c.coords),W_,.18,(2.4,2.4))
for t in (30,150,250): a=math.radians(t); arrow(LX+LA_*.93*math.cos(a),LY+LB_*.93*math.sin(a),math.degrees(math.atan2(-LB_*math.cos(a),LA_*math.sin(a))),.9)
_n0=len(STALL); lot(HLOT,(),lambda x,y,s:y<HLOT.bounds[1]+12 and x<HLOT.bounds[0]+34 and s<0); HST=STALL[_n0:]; jx=_hj
#@@@
G(DECK,("#b98a70","#c79a7f","#d5ab90"),boards(1.5,40),rim="#e9dfcd",shadow=.1,edge=.08)
pond(HPOOL,("#8fe6ee","#4cc6de","#2aa0cc","#1f86b8"),7,0); pond(SPA,("#a6eef2","#6fd6e4","#48b9d4","#3aa6c8"),4,0)
for q_ in (.35,.62): pass
swirl((HC[0]-(HRR+13 if HL!=3 else 0),HY),1,3,.3) if 0 else None
orbit((TERR.centroid.x,HY),13,15.5,31,.3)
#@@@
# ═════════ Celestia Gardens Resort: cream stone and teal like the park, with a great gold dome
HQ=random.Random(41)
M("gdo0","#e3b14a",.34,.10,.4,.05,metal=.12,spec=.8,emit=.14); M("gdo1","#d39c36",.34,.10,.4,.05,metal=.12,spec=.8,emit=.10); M("gdo2","#f0ca6c",.3,.08,.4,.05,metal=.1,spec=.8,emit=.18); M("gdo3","#fbe7ab",.3,.06,.4,.05,spec=.8,emit=.2); M("hroof","#a9b4c2",.92,.1,.3,.25); M("hroof2","#97a4b4",.92,.1,.3,.25); M("hwin","#3d6c93",.10,.18,.4,0,spec=1); M("hwin2","#5a8fb6",.10,.18,.4,0,spec=1); M("hbal","#d5e6ea",.2,.06,.3,0,spec=.8); M("cop","#c98a5a",.35,.14,.4,.1,metal=.2,spec=.7); M("lng","#f7f5ef",.7,.04); M("navyc","#2c3f66",.8,.08)
GOLDP=("gdo0","gdo1","gdo2","gdo3")
def hfront(b,p,q,fl,kind,ends=False):   # one side of a block: arches at the bottom, rooms with balconies above, taller arched windows on top
    T0,L=on(b,p,q)
    if L<4: b.T=T0; return
    k=max(1,round(L/4.3)); w=L/k; H=GF+FH*(fl-1)
    for j in range(k):
        x=-L/2+w*(j+.5); archbay(b,x,0,w*.62,.5,GF-.7)
        for f in range(1,fl):
            z=GF+FH*(f-1)+.35; top=f==fl-1
            if top: archbay(b,x,0,w*.5,z+.1,z+FH-.55,HQ.choice(("hwin","glsw","hwin2"))); continue
            b.face([(x-w*.30,-.06,z),(x+w*.30,-.06,z),(x+w*.30,-.06,z+2.5),(x-w*.30,-.06,z+2.5)],"glsw" if HQ.random()<.2 else HQ.choice(("hwin","hwin2")))
            with Fine(b): [b.box(.12,.1,z,z+2.5,"tealm","tealm",cx=x+s*w*.30,cy=-.1) for s in (-1,0,1)]; b.box(w*.64,.12,z+2.45,z+2.62,"tealm","tealm",cx=x,cy=-.1)
            if (j+f*(kind==2)+kind)%2==0 or kind==1:
                with Fine(b): b.box(w*.76,1.15,z-.22,z-.04,"trimw","trimw",cx=x,cy=-.6); b.box(w*.76,.06,z,z+.95,"hbal","tealm",cx=x,cy=-1.14)
    with Fine(b):
        [b.box(.42,.3,.3,H-.5,"trimw","trimw",cx=-L/2+w*j,cy=-.08) for j in range(k+1)]; [b.box(L,.4,z,z+.34,"trimw","trimw",cy=-.12) for z in (GF-.35,H-FH-.1)]
    if kind==0 and L>13:   # a round glass bay that runs all the way up
        c=0; r_=min(3.2,L*.17); A=np.linspace(math.pi,2*math.pi,9)
        for f in range(1,fl):
            z=GF+FH*(f-1); [b.face([(c+r_*math.cos(a0),r_*.72*math.sin(a0),z),(c+r_*math.cos(a1),r_*.72*math.sin(a1),z),(c+r_*math.cos(a1),r_*.72*math.sin(a1),z+FH),(c+r_*math.cos(a0),r_*.72*math.sin(a0),z+FH)],HQ.choice(("bgl1","hwin2","bgl0","glsw") if HQ.random()<.4 else ("bgl1","hwin2"))) for a0,a1 in zip(A,A[1:])]
            with Fine(b): tube(b,[(c+r_*1.02*math.cos(a),r_*.74*math.sin(a),z+.05) for a in A],.13,"tealm",4,False)
        with Fine(b): [tube(b,[(c+r_*1.02*math.cos(a),r_*.74*math.sin(a),GF),(c+r_*1.02*math.cos(a),r_*.74*math.sin(a),H)],.08,"trimw",4,False) for a in A[::2]]
        b.prism([(c+r_*1.1*math.cos(a),r_*.8*math.sin(a)) for a in A],H-.05,H+.9,"tealm","teals")
    b.T=T0
HB=HOT.buffer(-.4); b=B()
for n_,(z,fl,i) in enumerate(HWG):   # i: 0 is a slim tower with a dome, 1 to 3 are the longer wings between them
    z=z.simplify(.12); p=ccw_(loc_(list(z.exterior.coords)[:-1])); H=GF+FH*(fl-1)+(.3 if i==0 else 0); b.prism(p,0,H,"lime1","hroof2" if i==2 else "hroof"); b.prism(moff(p,.2),0,.6,"lime2","lime2")
    q=ccw_([(x,-y) for x,y in list(z.simplify(.9).exterior.coords)[:-1]])
    for u,v in zip(q,q[1:]+q[:1]):
        a=math.atan2(v[1]-u[1],v[0]-u[0]); m=((u[0]+v[0])/2+1.6*math.sin(a),-((u[1]+v[1])/2-1.6*math.cos(a)))
        if not HB.contains(Point(m)): hfront(b,u,v,fl,i if i else 0)
    with Fine(b): corn(b,p,H-.5,1.5,.9,"trimw",.6)
    e=moff(p,.95); [tube(b,[(*u,H+.35),(*v,H+.35)],.16,"tealm",4,False) for u,v in zip(e,e[1:]+e[:1])]
    c=z.centroid; cx,cy=c.x,-c.y; in_=z.buffer(-3.0)
    if i==0: bdome(b,cx,cy,5.6,H+.8,5.4,n=16,k=6,drum=2.6,legs=False,pal=GOLDP if n_%2 else ("bdo0","bdo1","bdo2","bdo3"),gold="gdo3" if n_%2 else "cgold")
    elif i==1: skirt(b,z.buffer(-.8),H-.2,2.8,1.5); mr=z.minimum_rotated_rectangle; c_=list(mr.exterior.coords); a_=max(((math.dist(c_[k],c_[k+1]),math.atan2(-(c_[k+1][1]-c_[k][1]),c_[k+1][0]-c_[k][0])) for k in range(2))); b.T=move(cx,cy,0,math.degrees(a_[1])); b.box(a_[0]*.42,5.4,H,H+1.3,"trimw","hroof2"); [b.ac(q_,0,H+1.3,2.6,2,1.2) for q_ in (-3,1.4)]; b.T=None
    elif i==2:   # a roof garden: lawn, hedge and a few umbrellas
        block(b,in_,H-.1,H+.5,"trimw","deckw"); block(b,in_.buffer(-1.6),H+.4,H+.62,"trimw","grs"); [ball(b,cx+q_*math.cos(n_)+w_,cy+q_*math.sin(n_)+w_,H+1.0,.9,.9,.8,HQ.choice(("leaf0","leaf1","fl1","fl6")),7,5) for q_ in (-6,-3,0,3,6) for w_ in (-1.6,1.6)]
    else: b.prism([(q_[0],q_[1]) for q_ in moff(ccw_(loc_(list(in_.simplify(.5).exterior.coords)[:-1])),0)],H-.1,H+1.5,"cgold","gdo1"); inn=in_.buffer(-1.7).simplify(.5); block(b,inn,H+1.4,H+1.55,"rooft2","rooft2"); b.ac(cx+1.5,cy,H+1.5,2.6,2,1.1); b.ac(cx-2.6,cy,H+1.5,2.2,1.8,1.1)
    solid.append(z.buffer(1.6))
b.done("wings")
# ── the lobby: three floors of curved glass looking at the park, rooms above it, the rooftop bar, and the gold dome
hx,hy=HC; b=B(hx,hy); r=HRR; ZB=GF+FH*(FL[0][0]-1)+2.0
b.cyl(r+.8,0,.6,"lime2","trimw",n=64); b.cyl(r-.3,.6,14.4,"wing1","trimw",n=64)
for i in range(48):
    a0,a1=6.2832*i/48,6.2832*(i+1)/48; P=lambda a,q=r:(q*math.cos(a),q*math.sin(a))
    for za,zb in ((.6,5),(5,9.6),(9.6,14.2)): b.face([(*P(a0),za),(*P(a1),za),(*P(a1),zb),(*P(a0),zb)],HQ.choice(("wing0","wing1","glsw","bgl2","wing0")))
    with Fine(b): tube(b,[(*P(a0,r+.08),.6),(*P(a0,r+.08),14.2)],.3 if i%4==0 else .09,"trimw",5,False)
[ring(b,0,0,z,r+.1,.13,"tealm",n=64,m=4) for z in (5,9.6)]; b.cyl(r+1.5,14.2,15.4,"trimw","trimw",n=64); ring(b,0,0,15.4,r+1.45,.18,"cgold",n=64,m=5); b.cyl(r-1.2,15.4,ZB,"lime1","trimw",n=64)
for f in range(int((ZB-16.4)/FH)):
    z=16.2+FH*f
    for i in range(32): a=6.2832*(i+.5)/32; u,v=(r-1.12)*math.cos(a),(r-1.12)*math.sin(a); T0=getattr(b,"T",None); b.T=move(u,v,0,math.degrees(a)+90); b.face([(-1.05,-.05,z),(1.05,-.05,z),(1.05,-.05,z+2.4),(-1.05,-.05,z+2.4)],"glsw" if HQ.random()<.3 else "hwin2"); b.fine=True; [b.box(.11,.1,z,z+2.4,"tealm","tealm",cx=q,cy=-.1) for q in (-1.05,0,1.05)]; b.box(2.4,.8,z-.2,z-.04,"trimw","trimw",cy=-.4); b.box(2.4,.06,z,z+.9,"hbal","tealm",cy=-.8); b.fine=False; b.T=T0
b.cyl(r+1.2,ZB,ZB+1.0,"trimw","deckw",n=64); ring(b,0,0,ZB+2.0,r+.9,.10,"cgold",n=64,m=5); [b.cyl(.06,ZB+1,ZB+2.0,"trimw",cx=(r+.9)*math.cos(a),cy=(r+.9)*math.sin(a),n=4) for a in np.arange(0,6.28,.13)]; ring(b,0,0,ZB+.5,r+1.25,.2,"tealm",n=64,m=4)
rb=r-6.0; b.cyl(rb,ZB+1,ZB+5.2,"glsw","trimw",n=48); [tube(b,[(rb*1.01*math.cos(a),rb*1.01*math.sin(a),ZB+1),(rb*1.01*math.cos(a),rb*1.01*math.sin(a),ZB+5.2)],.16,"trimw",5,False) for a in np.arange(0,6.28,.2618)]; b.cyl(rb+1.0,ZB+5.2,ZB+6.0,"trimw","trimw",n=48)
bdome(b,0,0,rb+.4,ZB+5.8,8.4,n=26,k=8,drum=.8,pal=GOLDP,gold="gdo3"); T_=[(r-2.6,a) for a in np.arange(.2,6.3,.52)]; [parasol(b,q*math.cos(a),q*math.sin(a),"navyc","trimw",1.25) if 0 else (b.cyl(.05,ZB+1,ZB+3.3,"trimw",cx=q*math.cos(a),cy=q*math.sin(a),n=4),b.cyl(1.25,ZB+3.1,ZB+3.7,("tealm","navyc")[k%2],cx=q*math.cos(a),cy=q*math.sin(a),n=8,r1=.05)) for k,(q,a) in enumerate(T_)]
b.cyl(r+1.3,ZB-1.4,ZB+.7,"bdo1","deckw",n=64); [ring(b,0,0,z,r+1.35,.14,"cgold",n=64,m=4) for z in (ZB-1.35,ZB+.65)]; b.done("rotunda"); solid.append(ROT.buffer(2)); arctext("CELESTIA GARDENS",hx,hy,r+1.5,ZB-.98,1.35,92,"orb","cinzel",.2)
# the canopy where cars, buses and rideshare arrive, and the terrace on the park side
sx_h=1; x0=hx+HRR+.5; xe=LX-LA_-3.4; b=B()
if xe-x0>4: b.box(xe-x0,15,5.0,5.8,"trimw","trimw",cx=(x0+xe)/2,cy=-hy+(hy-LY)*.35 if HL!=3 else -hy); b.hip(xe-x0-.6,14.4,5.8,2.4,"teals",cx=(x0+xe)/2,cy=-hy+(hy-LY)*.35 if HL!=3 else -hy,o=0,flat=.4); [b.cyl(.35,0,5.0,"trimw","trimw",cx=xe-1.2,cy=-hy+(hy-LY)*.35*(HL!=3)+q,n=10) for q in (-6,-2,2,6)]
for t,L_ in ((-62,13),(62,13)):   # bus stop on one side, rideshare on the other
    a=math.radians(t); x,y=LX+(LA_+6.9)*math.cos(a),LY+(LB_+6.9)*math.sin(a); b.T=move(x,-y,0,-23 if t<0 else 23); b.box(L_,3,3.4,3.7,"tealm","teals"); [b.cyl(.13,0,3.4,"trimw",cx=q*(L_/2-1),cy=0,n=6) for q in (-1,1)]; b.box(L_-4,.7,.4,.55,"wood","wood"); b.T=None; solid.append(Point(x,y).buffer(5))
b.done("arrive"); [put(HQ.choice(CR),LX+(LA_-.4+1.6*s)*math.cos(math.radians(t)),LY+(LB_-.4+1.6*s)*math.sin(math.radians(t)),1,math.radians(-t)) for t,s in ((160,1),(182,1),(205,1),(60,-1),(118,-1),(330,-1))]; a=math.radians(-66); bus(LX+(LA_+1.6)*math.cos(a),LY+(LB_+1.6)*math.sin(a),-math.degrees(math.atan2(LB_*math.cos(a),-LA_*math.sin(a))),"teal")
for x,y,bl in HST:
    if HQ.random()<(.4 if bl else .66): put(HQ.choice(CR),x,y,1,0 if HQ.random()<.5 else math.pi)
# ── the bridge: wide at both ends, narrow over the water, with a round lookout in the middle, all of it along one long curve
b=B(); X_=np.linspace(0,BLN,60); PR_=[(-.5,BCL.project(Point(375.5,158.4))),(BCL.project(Point(375.5,158.4)),BCL.project(Point(408,160))),(BCL.project(Point(408,160)),BLN)]
S_=lambda t,s,o=0,z=.08:(lambda p:(p[0],-p[1],BZ(t)+z))(bpt(t,s*(BWD(t)+o))); Q2=lambda t,q,z:(lambda p:(p[0],-p[1],z))(bpt(min(BLN,max(0,t)),q))
for u,v in zip(X_,X_[1:]):
    b.face([S_(u,1),S_(v,1),S_(v,-1),S_(u,-1)],"lime1")
    for q0,q1,m in ((-.80,-.70,"tealm"),(.70,.80,"tealm"),(-.09,.09,"bdo1"),(-.13,-.09,"cgold"),(.09,.13,"cgold")): b.face([Q2(u,q1*BWD(u),BZ(u)+.12),Q2(v,q1*BWD(v),BZ(v)+.12),Q2(v,q0*BWD(v),BZ(v)+.12),Q2(u,q0*BWD(u),BZ(u)+.12)],m)
    for s in (-1,1): b.face([S_(u,s),S_(v,s),S_(v,s,0,-.9),S_(u,s,0,-.9)][::(1 if s<0 else -1)],"trimw")
for (xa,xb) in PR_:   # stone arches under it
    n_=22; za=lambda x:WL-.3+(max(.2,BZ((xa+xb)/2)-1.5)-WL)*math.sin(math.pi*min(1,max(0,(x-xa-1.1)/(xb-xa-2.2))))**.55 if xa+1.1<x<xb-1.1 else WL-.3
    for i in range(n_):
        u,v=xa+(xb-xa)*i/n_,xa+(xb-xa)*(i+1)/n_
        for s in (-1,1):
            w_=lambda x:s*(BWD(max(0,x))-.35); q=[Q2(u,w_(u),min(za(u),BZ(u)-.85)),Q2(v,w_(v),min(za(v),BZ(v)-.85)),Q2(v,w_(v),BZ(v)-.8),Q2(u,w_(u),BZ(u)-.8)]; b.face(q if s>0 else q[::-1],"lime1")
            with Fine(b): tube(b,[Q2(u,w_(u)+s*.06,min(za(u),BZ(u)-.85)),Q2(v,w_(v)+s*.06,min(za(v),BZ(v)-.85))],.16,"trimw",4,False)
with Fine(b):
    for s in (-1,1):   # the curving rail: white posts, a wavy gold line and a thick white top
        R_=[S_(x,s,-.25) for x in np.linspace(0,BLN,112)]; tube(b,[(x,y,z+1.15) for x,y,z in R_],.17,"trimw",6,False); tube(b,[(x,y,z+.62+.26*math.sin(i*.7)) for i,(x,y,z) in enumerate(R_)],.07,"cgold",4,False); [b.box(.2,.2,z,z+1.15,"trimw","trimw",cx=x,cy=y) for x,y,z in R_[::2]]
for t in np.linspace(1.2,BLN-1.4,8):
    for s in (-1,1): q=S_(t,s,-.1); b.box(.9,.9,q[2]-.1,q[2]+1.7,"trimw","trimw",cx=q[0],cy=q[1]); b.cyl(.09,q[2]+1.7,q[2]+4.0,"cirn",cx=q[0],cy=q[1],n=6); ball(b,q[0],q[1],q[2]+4.5,.5,.5,.5,"orb",10,7); ring(b,q[0],q[1],q[2]+4.5,.76,.07,"cgold",axis="y",n=16,m=4)
xc,yc,zc=Q2(TC,0,BZ(TC)+.16); b.cyl(4.6,zc,zc+.03,"bdo1","bdo1",cx=xc,cy=yc,n=40); ring(b,xc,yc,zc+.05,4.6,.16,"cgold",n=44,m=4); star3(b,xc,yc,zc+.08,4.0,.08,"gdo2",flat=True,k=8,q=.45)
PLB=[Q2(t,s*(BWD(t)-1.6),BZ(t)) for t in (20,BLN-24) for s in (-1,1)]; [b.cyl(1.0,z,z+.9,"lime1","soil2",cx=x,cy=y,n=12) for x,y,z in PLB]; b.done("bridge"); b=B(); [ball(b,x+HQ.uniform(-.7,.7),y+HQ.uniform(-.7,.7),z+1.15+HQ.uniform(0,.4),.42,.42,.4,m,7,5) for x,y,z in PLB for m in ('fl1','fl6','leaf0','fl3','fl0','leaf1','fl1')]; b.done('bfl')
b=B(); Q_=random.Random(6)   # people on the bridge, at the right height
for _ in range(40): t=Q_.uniform(2,BLN-2); x,y,z=Q2(t,Q_.uniform(-.8,.8)*(BWD(t)-1),BZ(t)+.1); b.cyl(.22,z,z+1.15,Q_.choice(("blue","red","white","yellow","green","orange","teal")),cx=x,cy=y,n=6); ball(b,x,y,z+1.36,.19,.19,.22,Q_.choice(("peach","woodd","sandy")),6,4)
b.done("bpeople"); solid+=[BRG.buffer(1.0)]
# ── the park gate: tickets are scanned here, before anybody steps on the bridge. Two small towers with gold domes, five lanes under one long blue sign, and a rail to both sides
b=B(GTX,GTY)
for s in (-1,1):
    x=s*9.2; b.cyl(2.7,0,.5,"lime2","trimw",cx=x,cy=0,n=8); b.cyl(2.4,.5,6.0,"lime1","trimw",cx=x,cy=0,n=8); [b.face([(x+2.42*math.cos(a-.2),2.42*math.sin(a-.2),1.3),(x+2.42*math.cos(a+.2),2.42*math.sin(a+.2),1.3),(x+2.42*math.cos(a+.2),2.42*math.sin(a+.2),4.4),(x+2.42*math.cos(a-.2),2.42*math.sin(a-.2),4.4)],"glsw") for a in np.arange(.3927,6.4,.7854)]; b.cyl(3.1,6.0,6.6,"trimw","trimw",cx=x,cy=0,n=24); ring(b,x,0,6.3,3.1,.14,"cgold",n=24,m=4); bdome(b,x,0,2.5,6.5,2.9,n=14,k=6,drum=.7,legs=False,pal=GOLDP,gold="gdo3")
b.box(14.6,2.6,4.6,7.3,"bdo1","tealm"); b.box(14.8,2.7,7.3,7.6,"trimw","teals"); b.box(14.8,2.9,4.45,4.65,"cgold","cgold")
[(b.box(.5,2.4,0,1.15,"cirn","cbrs",cx=q),ball(b,q,-1.4,1.42,.2,.2,.2,"cblue",6,4)) for q in (-5.6,-3.4,-1.15,1.15,3.4,5.6)]; b.done("pgate"); sgn("CELESTIAL PARK",GTX,GTY+1.4,5.35,1.25,0,"orb","cinzel",.12)
b=B()
for xa,xb in ((410.2,GTX-11.6),(GTX+11.6,443.5)):
    X9=np.arange(xa,xb+.1,1.6); [b.box(.4,.4,0,1.8,"trimw","cgold",cx=x,cy=-GTY) for x in X9[::2]]; [tube(b,[(xa,-GTY,z),(X9[-1],-GTY,z)],.07,m,5) for z,m in ((1.5,"cgold"),(.4,"cirn"))]; [b.cyl(.04,.3,1.5,"cirn",cx=x,cy=-GTY,n=4) for x in np.arange(xa,X9[-1],.5)]
b.done("pfence"); solid+=[sbox(GTX-12,GTY-3.4,GTX+12,GTY+2.6)]; people(GTX,GTY+8,8,5,16,GATEP)
boat(372,236,90,.78,"white","teal",z=WL); boat(386,316,70,.78,"white","navy",z=WL)
# ── the pool garden
px,py=PBAR.x,PBAR.y; b=B(px,py); PR=6.6 if HL!=2 else 5.4
b.cyl(PR+1.6,0,.3,"trimw","lime1",n=36); b.cyl(PR*.72,.3,3.6,"glsw","trimw",n=28); [b.cyl(.17,.3,3.7,"trimw",cx=(PR+.8)*math.cos(a),cy=(PR+.8)*math.sin(a),n=7) for a in np.arange(.26,6.3,.5236)]; b.cyl(PR*.94,.3,1.35,"lime2","wood",n=32); b.cyl(PR+1.5,3.7,4.3,"trimw","trimw",n=40); ring(b,0,0,4.3,PR+1.45,.13,"cgold",n=40,m=4); domeroof(b,PR+.9,4.3,3.0,"cop","gdo1","gdo2",n=28,k=6,every=2); b.done("pbar"); solid.append(Point(px,py).buffer(PR+1.8))
b=B()
if HL!=2:   # the long white building behind the bar: showers, towels, the gym
    q=prt(Point(0,-30)); mass(b,sbox(q.x-17,q.y-5.4,q.x+17,q.y+4.6),5.4,roof="hroof",bay=3.6); b.box(12,5,5.4,6.6,"trimw","teals",cx=q.x-6,cy=-q.y); solid.append(sbox(q.x-18,q.y-6.4,q.x+18,q.y+6.4))
sb_=lambda x,y,a:(setattr(b,"T",move(x,-y,0,a)),b.box(.75,1.3,.25,.38,"lng","lng",cy=-.3),b.face([(-.375,.35,.38),(.375,.35,.38),(.375,.95,.85),(-.375,.95,.85)],"lng"),setattr(b,"T",None))
free=DECK.buffer(-1.0).difference(U([HPOOL.buffer(1.2),SPA.buffer(1.4),Point(px,py).buffer(PR+3)])+[] if 0 else U([HPOOL.buffer(1.2),SPA.buffer(1.4),Point(px,py).buffer(PR+3)]+[s for s in solid if s.distance(DECK)<1]))
for d,st in ((2.5,1.35),(6.6,1.35)):
    for z in polys(HPOOL.buffer(d)):
        l=z.exterior
        for k,t in enumerate(np.arange(0,l.length,st)):
            if k%9 in (7,8): continue
            p,q=l.interpolate(t),l.interpolate((t+.3)%l.length); dx,dy=q.x-p.x,q.y-p.y; n=math.hypot(dx,dy) or 1; nx,ny=dy/n,-dx/n
            if HPOOL.buffer(d+.2).contains(Point(p.x+nx,p.y+ny)): nx,ny=-nx,-ny
            if free.contains(Point(p.x,p.y).buffer(.9)): sb_(p.x,p.y,math.degrees(math.atan2(-nx,-ny))+180 if 0 else math.degrees(math.atan2(nx,-ny)*-1)+180*0)
            if k%9==3 and free.contains(Point(p.x+nx*1.6,p.y+ny*1.6)): parasol(b,p.x+nx*1.6,p.y+ny*1.6,"tealm" if k%2 else "navyc","trimw",1.5,2.3)
l=DECK.buffer(-3.5).exterior; CB=[]
for t in np.arange(0,l.length,5.4):   # cabanas around the edge, open toward the water
    p=l.interpolate(t); c=HPOOL.centroid
    if not free.contains(p.buffer(2.0)) or any(p.distance(q)<5 for q in CB): continue
    if HL!=2 and abs(p.x-prt(Point(0,-30)).x)<20 and p.y<prt(Point(0,-20)).y: continue
    CB.append(p); b.T=move(p.x,-p.y,0,math.degrees(math.atan2(c.x-p.x,(c.y-p.y)))); b.box(3.6,3.2,2.5,2.65,"trimw","navyc"); b.hip(3.6,3.2,2.65,1.0,"navyc" if len(CB)%2 else "tealm",o=.1,flat=.1); [b.box(.14,.14,0,2.5,"trimw","trimw",cx=sx*1.65,cy=sy*1.45) for sx in (-1,1) for sy in (-1,1)]; b.box(2.4,1.2,.2,.6,"lng","lng",cy=.6); b.T=None
b.done("poolside"); solid.append(HPOOL); people(HPOOL.centroid.x,HPOOL.centroid.y,24,13,40,DECK.difference(HPOOL.buffer(1)))
b=B(); Q_=random.Random(9)
for _ in range(60):   # swimmers
    x0_,y0_,x1_,y1_=HPOOL.bounds; p=Point(Q_.uniform(x0_,x1_),Q_.uniform(y0_,y1_))
    if HPOOL.buffer(-1.2).contains(p): ball(b,p.x,-p.y,.12,.24,.24,.22,Q_.choice(("peach","woodd","sandy")),6,4); (ring(b,p.x,-p.y,.08,.62,.2,Q_.choice(("red","yellow","cpk","white")),n=12,m=5) if Q_.random()<.3 else None)
b.done("swim")
# ── the hotel's own boat dock
b=B(456,349)
for x in (-12,6): b.box(3.2,17,WL-.2,.12,"wood","deck",cx=x,cy=-17); [b.cyl(.2,WL-1,1.0,"woodd","cgold",cx=x+s*1.7,cy=-y,n=7) for s in (-1,1) for y in (10.4,16,22,25)]; b.cyl(.09,0,3.6,"cirn",cx=x,cy=-25,n=6); ball(b,x,-25,4.0,.42,.42,.42,"orb",9,6)
b.box(43,2.4,WL,.14,"lime2","trimw",cy=-8.9); [b.cyl(.15,0,3.6,"trimw",cx=dx,cy=dy,n=7) for dx in (-10,-3.4,3.4,10) for dy in (-2,3)]; vault(b,24,6.8,3.6,1.8,"teals","trimw",0,.5,axis="x",n=10,over=.3); bdome(b,0,.5,2.6,4.8,2.4,n=12,k=5,drum=.6,legs=False,pal=GOLDP); [cbench(b,q,-.6,0,2.6) for q in (-7,7)]; b.done("hdock"); signb(b,456,358.8,12,"WATER TAXI",2.4,1.0,m="bdo1"); solid.append(sbox(443,345,469,352)); [boat(456+x,369+y,90,.76,c_,t_,z=WL) for x,y,c_,t_ in ((-16.8,0,"white","teal"),(-7,.8,"white","navy"),(1.4,.4,"white","orange"),(10.8,0,"white","teal"))]
b=B(); l=RPM   # lamps and a white rail along the river
for i,t in enumerate(np.arange(4,l.length-6,11)):
    p,q=l.interpolate(t),l.interpolate(t+.5); dx,dy=q.x-p.x,q.y-p.y; n=math.hypot(dx,dy); x,y=p.x+dy/n*3.6,p.y-dx/n*3.6
    if not any(s.contains(Point(x,y)) for s in solid) and not SEA.contains(Point(x,y)): mlamp(x,y,0,4.2)
b.done("rlamps")
for l,n_ in [(RPM,60)]+[(l,16) for l in HP]:
    for k in range(int(n_/5)): p=l.interpolate(HQ.uniform(0,l.length)); people(p.x,p.y,3,3,HQ.choice((2,3,4)),hpaths)
people(TERR.centroid.x,HY,9,12,34,TERR.buffer(3))
