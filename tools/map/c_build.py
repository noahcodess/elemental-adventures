# ═════════ the buildings of Celestial Park: white iron, glass, deep blue and gold
KW=random.Random(23)
# ── Eclipse: a two-level glass hall standing right in the water. From above it is an eclipse: a dark moon with a gold corona over a dome of glass
def glassdrum(b,r,z0,z1,n,m="cwhi",cx=0,cy=0):   # floor-to-ceiling windows all the way around
    for i in range(n):
        a0,a1=6.2832*i/n,6.2832*(i+1)/n; p=lambda a,q=1:(cx+r*q*math.cos(a),cy+r*q*math.sin(a)); g_=KW.choice(("gls0","gls1","glsw","glsw","gls2")); b.face([(*p(a0),z0),(*p(a1),z0),(*p(a1),z1),(*p(a0),z1)],g_); tube(b,[(*p(a0,1.006),z0),(*p(a0,1.006),z1)],.10,m,4,False)
    [ring(b,cx,cy,z,r*1.008,.09,m,n=n,m=4) for z in (z0+(z1-z0)*.36,z0+(z1-z0)*.70)]
u,v=EC_; b=B(u,v); r_=14.6
b.cyl(r_+.5,-.3,.35,"cst2","cst3",n=60); glassdrum(b,r_,.35,5.0,60); b.cyl(r_+.7,5.0,5.5,"cst3","cst3",n=60); b.cyl(r_+.95,4.3,6.4,"cnv","cst3",n=60); [ring(b,0,0,z,r_+.97,.1,"cgold",n=60,m=5) for z in (4.35,6.4)]; glassdrum(b,r_-.5,5.5,9.4,60); b.cyl(r_+.5,9.4,10.0,"cst3","cst3",n=60); ring(b,0,0,10.0,r_+.35,.2,"cgold",n=60,m=5)
domeroof(b,r_-.1,10.0,7.2,"gls0","gls1","cwhi",n=48,k=7,every=2,tip=False)
b.cyl(6.6,16.0,16.7,"cbrs","cgold",n=48); b.cyl(5.9,16.7,17.0,"cnv2","cnv2",n=48); b.dome(5.9,17.0,1.3,"cnv2",n=40,k=5); Qc=random.Random(4)
for i in range(36): a=i*6.2832/36; L_=(3.2,1.5,2.2)[i%3]; w_=.085; b.face([(6.5*math.cos(a-w_),6.5*math.sin(a-w_),16.72),(6.5*math.cos(a+w_),6.5*math.sin(a+w_),16.72),((6.5+L_)*math.cos(a),(6.5+L_)*math.sin(a),16.35)],"cgold")
[ball(b,q*math.cos(t),q*math.sin(t),17.0+1.3*math.sqrt(max(0,1-(q/5.9)**2))+.03,.13,.13,.07,"starl",6,3) for q,t in ((Qc.uniform(.8,5.2),Qc.uniform(0,6.28)) for _ in range(26))]
b.done("eclipse"); solid.append(Point(u,v).buffer(r_+.7))
b=B(105.6,107.6); b.cyl(7.5,-.3,.35,"cst2","cst3",n=36); glassdrum(b,7.1,.35,5.4,32); b.cyl(7.6,5.4,5.9,"cst3","cst3",n=36); ring(b,0,0,5.9,7.5,.15,"cgold",n=36,m=5); domeroof(b,7.0,5.9,4.0,"gls2","gls0","cgold",n=24,k=5,every=2); b.done("eclipse2"); solid.append(Point(105.6,107.6).buffer(7.8))
b=B(121,75.5); b.box(19,8.6,0,5.6,"cst","cst2"); b.hip(19,8.6,5.6,2.6,"cteal",o=.7,flat=.45); [b.ac(q,0,8.2,2.2,1.8,1) for q in (-4,1,5)]; b.done("kitchen"); solid.append(sbox(111,71,131,80.4))
# the bridge in: from the ring around the Orrery Fountain, over the water, to the doors
A_,Z_=(150.4,124.6),(132.2,105.6); dx,dy=Z_[0]-A_[0],Z_[1]-A_[1]; L_=math.hypot(dx,dy); yw=math.degrees(math.atan2(-dx,-dy)); b=B((A_[0]+Z_[0])/2,(A_[1]+Z_[1])/2,yw)   # local -y points at the walkway
b.box(4.6,L_+1,.0,.5,"cst2","cst3"); b.box(1.5,L_+1,.5,.55,"cnv","cnv"); [(tube(b,[(s*2.2,q,1.5) for q in np.linspace(-L_/2,L_/2,5)],.08,"cgold",5),[b.cyl(.06,.5,1.5,"cwhi",cx=s*2.2,cy=q,n=5) for q in np.linspace(-L_/2,L_/2,12)]) for s in (-1,1)]
yq=-L_/2-.2; [(b.cyl(.6,0,6.4,"cst3","cst3",cx=s*5.0,cy=yq,n=14),ball(b,s*5.0,yq,7.1,.75,.75,.75,"orb",12,8)) for s in (-1,1)]; tube(b,[(5.0*math.cos(t),yq,6.2+3.4*math.sin(t)) for t in np.linspace(0,math.pi,17)],.2,"cgold",6)
b.done("ecbridge"); a_=math.radians(yw); xq,yq2=A_[0]+.5*math.sin(a_),A_[1]+.5*math.cos(a_); signb(b,xq,yq2,10.4,"ECLIPSE",4.7,1.9,yw,k=1.5); arctext("ECLIPSE",EC_[0],EC_[1],r_+1.0,4.55,1.75,82,"orb","cinzel",.2); paths=paths.union(LineString([A_,Z_]).buffer(2.3))
# ── Celestial Gifts: one enormous glass hall by the gate
x0,y0,x1,y1=GFT; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); H=8.4; b.box(w,d,0,.5,"cst2","cst2"); b.box(w-1,d-1,.5,H-.7,"cwhi","cst2")
arcade(b,-w/2+1,-9.4,-d/2+.5,.5,H-.5,8); arcade(b,9.4,w/2-1,-d/2+.5,.5,H-.5,8); b.box(w-.2,d-.2,H-.6,H,"cst3","cst2"); b.box(w+.2,.3,H-.2,H+.1,"cgold","cgold",cy=-d/2)
glassvault(b,w-3,d-5,H,10.6); b.box(w+.4,2.6,H,H+.5,"cst3","cst3",cy=-d/2+1); 
T_=8.6   # a taller glass cross-hall in the middle, with a round window over the doors
b.box(2*T_,d*.5+1.6,.5,H+1.4,"cwhi","cst2",cy=-d*.25-.6); arcade(b,-T_+.6,T_-.6,-d/2-1.5,.5,H+.4,5,lit=.8)
P_=[(-T_*math.cos(t),-d/2-1.4,H+1.4+7.6*math.sin(t)) for t in np.linspace(0,math.pi,25)]
for i in range(24):
    p,q=P_[i],P_[i+1]
    for j in range(7): ya,yb=0+j*(d/2+1)/7,(j+1)*(d/2+1)/7; b.face([(p[0],p[1]+ya,p[2]),(p[0],p[1]+yb,p[2]),(q[0],q[1]+yb,q[2]),(q[0],q[1]+ya,q[2])][::-1],KW.choice(("gls0","gls1","gls2","glsw")))
[tube(b,[(p[0],p[1]+j*(d/2+1)/7,p[2]) for p in P_],.14,"cgold" if j%3==0 else "cwhi",5,False) for j in range(8)]; b.face(P_[::-1],"gls1"); b.face([(p[0],p[1]-.02,p[2]) for p in P_],"gls1"); tube(b,[(p[0],p[1]-.1,p[2]) for p in P_],.32,"cwhi",6,False)
ring(b,0,-d/2-1.6,H+4.6,2.9,.18,"cgold",axis="y",n=30,m=5); [tube(b,[(0,-d/2-1.6,H+4.6),(2.9*math.cos(t),-d/2-1.6,H+4.6+2.9*math.sin(t))],.06,"cwhi",4,False) for t in np.arange(0,6.2,.5236)]; b.cyl(.01,0,.01,"cgold"); star3(b,0,-d/2-1.8,H+4.6,1.5,.2)
star3(b,0,-d/2-1.2,H+10.6,1.7,.35)
for sx in (-1,1):
    X_=sx*(w/2-1.5)
    for Y_ in (-d/2+1.5,d/2-1.5): b.cyl(3.0,0,H+2.2,"cwhi","cst2",cx=X_,cy=Y_,n=16); [b.face([(X_+3.03*math.cos(t-.13),Y_+3.03*math.sin(t-.13),1.2),(X_+3.03*math.cos(t+.13),Y_+3.03*math.sin(t+.13),1.2),(X_+3.03*math.cos(t+.13),Y_+3.03*math.sin(t+.13),H),(X_+3.03*math.cos(t-.13),Y_+3.03*math.sin(t-.13),H)],"glsw") for t in np.arange(-2.75,0,.39)]; ring(b,X_,Y_,H+2.2,3.05,.16,"cgold",n=20,m=5); domeroof(b,3.2,H+2.2,3.0,"cnv","cnv2","cgold",n=16,k=5,cx=X_,cy=Y_)
b.awning((-w/2+3,-d/2+.2),(-T_-1,-d/2+.2),4.0,2.0,.8,"cnv","cwhi"); b.awning((T_+1,-d/2+.2),(w/2-3,-d/2+.2),4.0,2.0,.8,"cnv","cwhi"); b.done("gifts"); signb(b,(x0+x1)/2,y1+2.2,17.6,"CELESTIAL GIFTS",7.0,1.35); solid.append(sbox(x0-1.6,y0-1.6,x1+1.6,y1+1.9))
# ── Pizza Star: the old Victorian theater, with the biggest star in the park
X_,Y_,yw=PZ; b=B(X_,Y_,yw); w,d,H=33,23,10.5; b.box(w,d,0,H,"cblk","cst2"); b.box(w+.5,d+.5,0,1.0,"cst2","cst2"); b.box(w+.7,d+.7,H-.9,H,"cst3","cst2"); [b.box(.9,.7,1,H-.9,"cst3","cst3",cx=q,cy=-d/2-.2) for q in (-16.1,-10.6,-6.4,6.4,10.6,16.1)]
f_=lambda x,y,z,ww,h,**k:(b.box(ww+.6,.3,z-.3,z+h+.5,"cst3","cst3",cx=x,cy=y-.06),b.box(ww,.3,z,z+h,"glsw","glsw",cx=x,cy=y-.14),b.box(.1,.1,z,z+h,"cst3","cst3",cx=x,cy=y-.32),b.box(ww,.1,z+h*.6,z+h*.6+.1,"cst3","cst3",cx=x,cy=y-.32))
[f_(q,-d/2,5.6,1.7,2.6) for q in (-14.4,-12.2,-8.5,8.5,12.2,14.4)]; [f_(q,-d/2,1.3,2.0,2.4) for q in (-13.3,-8.5,8.5,13.3)]
q=[(-w/2-.4,-d/2-.4),(w/2+.4,-d/2-.4),(w/2+.4,d/2+.4),(-w/2-.4,d/2+.4)]; q2=[(-w/2+2.6,-d/2+2.6),(w/2-2.6,-d/2+2.6),(w/2-2.6,d/2-2.6),(-w/2+2.6,d/2-2.6)]; [b.face([(*q[i],H),(*q[(i+1)%4],H),(*q2[(i+1)%4],H+4.4),(*q2[i],H+4.4)],"cviole") for i in range(4)]; b.face([(*p,H+4.4) for p in q2],"cst2"); b.rim(q2,H+4.4,.4,.5,"cbrs")
for x in (-11.4,-7.6,7.6,11.4): b.box(1.9,2.2,H+.7,H+3.1,"cst3","cviole",cx=x,cy=-d/2+1.5); b.box(1.2,.2,H+1.0,H+2.7,"glsw","glsw",cx=x,cy=-d/2+.36); b.gable(2.3,2.6,H+3.1,1.0,"cviole","cst3",x,-d/2+1.6,axis="y",o=.2,th=.12)
b.box(11,3.4,0,H+5.6,"cblk2","cst2",cy=-d/2-.4); b.box(11.6,4.0,H+5.0,H+5.8,"cst3","cst2",cy=-d/2-.4); vault(b,11,3.4,H+5.8,3.2,"cviole","cst3",0,-d/2-.4,axis="y",n=12,over=.3); [b.box(.8,.5,1,H+5,"cst3","cst3",cx=s*5.1,cy=-d/2-2.2) for s in (-1,1)]
star3(b,0,-d/2-2.6,H+2.6,3.9,.6); ring(b,0,-d/2-2.4,H+2.6,4.5,.2,"cwhi",axis="y",n=34,m=5); [ball(b,4.5*math.cos(t),-d/2-2.7,H+2.6+4.5*math.sin(t),.2,.2,.2,"starl",6,4) for t in np.arange(0,6.28,.2618)]
b.box(13.6,5.2,3.7,6.5,"cnv2","cnv",cy=-d/2-3.4); [ball(b,x,-d/2-6.06,z,.14,.14,.14,"starl",6,4) for x in np.arange(-6,6.1,.75) for z in (3.85,6.35)]; b.box(8.4,.3,.4,3.4,"glsw","glsw",cy=-d/2-2.2); [b.box(.2,.4,.4,3.4,"cbrs","cbrs",cx=x,cy=-d/2-2.3) for x in (-4.2,-2.1,0,2.1,4.2)]
for sx in (-1,1): b.cyl(2.7,0,H+4.6,"cblk2","cst2",cx=sx*w/2,cy=-d/2+.4,n=14); ring(b,sx*w/2,-d/2+.4,H+4.6,2.8,.2,"cst3",n=18,m=5); b.cyl(3.0,H+4.6,H+10.2,"cviole","cviole",cx=sx*w/2,cy=-d/2+.4,n=14,r1=.12); ball(b,sx*w/2,-d/2+.4,H+10.5,.35,.35,.35,"cgold",8,6)
b.cyl(.6,H+3,H+7.4,"brick","cst3",cx=8,cy=5,n=10); [ball(b,8+.4*k,5+.2*k,H+8.2+1.1*k,.7+.2*k,.7+.2*k,.6+.2*k,"smk",8,6) for k in range(4)]; [b.ac(q_,4,H+4.4,2.4,2,1.1) for q_ in (-9,-4)]
b.done("pizza"); a_=math.radians(yw); c_,s_=math.cos(a_),math.sin(a_); lp=lambda u,v:(X_+u*c_-v*s_*1.0 if False else X_+u*c_-v*s_,Y_-(u*s_+v*c_)); xs,ys=lp(0,-d/2-6.05); sgn("PIZZA STAR",xs,ys,4.35,1.55,yw,"orb","cinzel",.16); solid.append(MultiPoint([lp(u,v) for u in (-w/2-2.6,w/2+2.6) for v in (-d/2-3,d/2+.6)]).convex_hull)
b=B(); [parasol(b,*lp(u,v),"cnv","cor") for u,v in ((-12.6,-17),(-8.6,-19.6),(-14.6,-21.4),(9.4,-18.4),(13.4,-16.6))]; b.done("pzt"); solid+=[Point(*lp(u,v)).buffer(1.7) for u,v in ((-12.6,-17),(-8.6,-19.6),(-14.6,-21.4),(9.4,-18.4),(13.4,-16.6))]
# ── Comet Coffee & Creamery: a small glass café with a comet over the door and a patio on its own pool
x0,y0,x1,y1=CAF; w,d=x1-x0-6,y1-y0-8; b=B((x0+x1)/2-1,(y0+y1)/2-2); b.box(w,d,0,6.2,"cst","cst2"); b.box(w+.6,d+.6,5.6,6.2,"cst3","cst2"); arcade(b,-w/2+.4,w/2-.4,-d/2,.4,5.3,8,lit=.7); [f_(0,0,0,.01,.01) for _ in ()]
b.hip(w,d,6.2,3.4,"cteal",o=.9,flat=.4); b.cyl(7.0,0,5.8,"cst3","cst3",cy=-d/2-1.0,n=36); glassdrum(b,7.05,.4,5.2,36,cx=0,cy=-d/2-1.0); domeroof(b,7.3,5.8,4.4,"gls2","gls0","cgold",n=28,k=5,cy=-d/2-1.0,every=2,tip=False)
T0=(2.0,-d/2-1.6,11.4); ball(b,*T0,1.25,1.25,1.25,"cgold",16,10); [tube(b,[T0,(T0[0]-3.6-k*.5,T0[1]+1.6+abs(k)*.5,T0[2]+1.2+.55*k),(T0[0]-8.0-k*.6,T0[1]+4.6,T0[2]+1.9+1.3*k)],[.55,.32,.03],"cgold" if k%2 else "cor",6) for k in (-1,0,1,2)]; b.cyl(.16,10,11.4,"cbrs",cx=2,cy=-d/2-1.6,n=6)
b.awning((-w/2+.5,-d/2-.1),(-7.6,-d/2-.1),3.6,1.8,.7,"cor","cwhi"); b.awning((7.6,-d/2-.1),(w/2-.5,-d/2-.1),3.6,1.8,.7,"cor","cwhi"); b.done("cafe"); signb(b,(x0+x1)/2-1,(y0+y1)/2-2+d/2+8.4,13.0,"COMET COFFEE",4.2,1.1); solid.append(U([sbox(x0+1,y0,x1-2,y1-5),Point((x0+x1)/2-1,(y0+y1)/2-1+d/2).buffer(8.2)]))
b=B(); [parasol(b,x,y,"cor","cwhi",1.5) for x,y in ((293.4,33.4),(297.4,34.6),(290.6,37.6),(294.6,38.4))]; b.done("cft"); solid+=[Point(x,y).buffer(1.6) for x,y in ((293.4,33.4),(297.4,34.6),(290.6,37.6),(294.6,38.4))]
# ── Starfield Grill Market: an old iron market hall with three roofs and smoke from the grills
x0,y0,x1,y1=MKT; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); b.box(w,d,0,.4,"cst2","cst3"); b.box(w-2,d-2,.4,5.4,"cblk","cst2"); [b.cyl(.16,.4,5.4,"cirn","cirn",cx=x,cy=y,n=7) for x in np.linspace(-w/2+.4,w/2-.4,10) for y in (-d/2+.4,d/2-.4)]
arcade(b,-w/2+1.4,w/2-1.4,-d/2+1,.4,5.0,11,m="cirn",lit=.75); b.box(w+.4,d+.4,5.4,6.0,"cst3","cst2")
for i in range(3):   # three long roofs, each with a glass top that lets the smoke out
    c=-w/2+w/6+i*w/3; b.gable(w/3-.2,d,6.0,3.6,"cteal" if i%2==0 else "cteald","cst3",c,0,axis="y",o=.5,th=.2); b.box(3.0,d*.72,8.6,10.2,"glsw","cst2",cx=c); b.gable(3.4,d*.72,10.2,1.3,"cteald","cst3",c,0,axis="y",o=.4,th=.15); [b.box(.1,d*.72+.1,8.6,10.2,"cirn","cirn",cx=c+s*1.5) for s in (-1,1)]
    b.face([(c-3.0,-d/2-.62,6.3),(c+3.0,-d/2-.62,6.3),(c,-d/2-.62,8.4)],"glsw")
b.awning((-w/2+.6,-d/2+.3),(w/2-.6,-d/2+.3),4.2,2.4,.9,"cred2","cwhi"); [b.cyl(.55,8,12.4,"brick","cst3",cx=x,cy=y,n=10) for x,y in ((-10,8),(5,9),(14.6,6))]; [ball(b,x+.5*k,y+.2*k,13.2+1.2*k,.7+.26*k,.7+.26*k,.6+.2*k,"smk",8,6) for x,y in ((-10,8),(5,9),(14.6,6)) for k in range(4)]; b.done("market"); signb(b,(x0+x1)/2,y1+1.0,21.6,"STARFIELD GRILL MARKET",6.3,1.15); solid.append(sbox(x0-.6,y0-.6,x1+.6,y1+1.6))
b=B(); T_=[(127,240.4),(132.6,242),(138,240),(143.6,242),(149,240.2),(154.6,242),(160,240.4)]; [parasol(b,x,y,"cred2","cwhi",1.55) for x,y in T_]
[(b.box(1.8,1.1,0,.8,"woodd","wood",cx=x,cy=-y),[ball(b,x+KW.uniform(-.7,.7),-y+KW.uniform(-.4,.4),.9,.2,.2,.2,m,6,4) for m in ("red","orange","lime","yellow") for _ in range(4)]) for x,y in ((126.6,237.6),(135.4,237.6),(155.6,237.6),(164.4,237.6))]; b.done("mkt"); solid+=[Point(x,y).buffer(1.6) for x,y in T_]
# ── small round pavilions: Guest Services and the restrooms
def pav(x0,y0,x1,y1,t,yaw=0,h=.95,c="cteal"):
    w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2,yaw); (w,d)=(d,w) if yaw in (90,-90) else (w,d); b.box(w,d,0,.4,"cst2","cst2"); b.box(w-1,d-1,.4,4.8,"cst","cst2"); arcade(b,-w/2+1.2,w/2-1.2,-d/2+.5,.4,4.4,max(4,round(w/3.4)),lit=.5); b.box(w+.2,d+.2,4.8,5.4,"cst3","cst2"); b.hip(w,d,5.4,3.2,c,o=.6,flat=.35); b.cyl(d*.24,8.0,9.0,"cwhi","cst2",n=16); domeroof(b,d*.26,9.0,d*.18,"cnv","cnv2","cgold",n=14,k=4); b.done("pav"); a=math.radians(yaw); signb(b,(x0+x1)/2+(d/2+.3)*math.sin(a),(y0+y1)/2+(d/2+.3)*math.cos(a),len(t)*h*.78+1.2,t,4.0,h,yaw); solid.append(sbox(x0-.7,y0-.7,x1+.7,y1+.7))
pav(*GSV,"GUEST SERVICES"); pav(*RR2,"RESTROOMS"); pav(*RR1,"RESTROOMS",0,.9)
# ── the front gate: two domed towers, a glass roof over the lanes, and rings around a star in the middle. The entrance itself comes in part two
gx_,gy_=169,7; b=B(gx_,gy_)
for s in (-1,1):
    b.cyl(6.2,0,10.6,"cst","cst2",cx=s*36,n=28); b.cyl(6.6,0,1.0,"cst2","cst2",cx=s*36,n=28); ring(b,s*36,0,10.6,6.4,.3,"cgold",n=34,m=6); [b.face([(s*36+6.24*math.cos(t-.14),6.24*math.sin(t-.14),z),(s*36+6.24*math.cos(t+.14),6.24*math.sin(t+.14),z),(s*36+6.24*math.cos(t+.14),6.24*math.sin(t+.14),z+h_),(s*36+6.24*math.cos(t-.14),6.24*math.sin(t-.14),z+h_)],"glsw") for t in np.arange(-2.95,0,.42) for z,h_ in ((1.6,3.0),(6.0,3.2))]
    domeroof(b,6.9,10.6,5.4,"cnv","cnv2","cgold",n=24,k=6,cx=s*36); [b.cyl(.42,0,6.2,"cst3","cst3",cx=s*q,cy=y,n=12) for q in (9,15,21,27) for y in (-3.4,3.4)]
    b.box(20.6,9.6,6.2,6.9,"cst3","cst2",cx=s*19.4); glassvault(b,20.4,8.6,6.9,2.8,cx=s*19.4,bay=2.6,n=10); [(b.box(.5,2.4,0,1.2,"cirn","cbrs",cx=s*q),ball(b,s*q,-1.4,1.45,.2,.2,.2,"cblue",6,4)) for q in np.arange(10.5,29,2.2)]
[b.cyl(1.0,0,9.6,"cst3","cst3",cx=s*7.4,cy=y,n=16) for s in (-1,1) for y in (-3,3)]; b.box(17.4,8.6,9.6,10.6,"cst3","cst2"); b.box(17.8,.4,9.9,10.2,"cgold","cgold",cy=-4.4)
for r_,t_,p_ in ((5.6,0,0),(4.7,58,12),(3.9,-52,-14)): b.T=move(0,0,16.4,t_,0,90+p_); ring(b,0,0,0,r_,.2,"cgold",n=50,m=6); b.T=None
ball(b,0,0,16.4,1.7,1.7,1.7,"orb",18,12); b.cyl(.5,10.6,11.0,"cbrs","cbrs",n=10); b.cyl(1.8,10.6,11.2,"cst2","cst3",n=20); [b.box(.45,2.4,0,1.2,"cirn","cbrs",cx=q) for q in np.arange(-5.4,5.5,2.16)]; b.done("gate"); signb(b,gx_,gy_+4.9,15.4,"CELESTIAL PARK",7.4,1.35); solid+=[sbox(gx_-43,gy_-7,gx_-6.4,gy_+7),sbox(gx_+6.4,gy_-7,gx_+43,gy_+7)]
# the small gate to the hotel, and the landing where the boats come in
b=B(326,38.4,62); [(b.cyl(1.0,0,5.4,"cst3","cst3",cx=s*5.6,n=14),ball(b,s*5.6,0,6.2,.85,.85,.85,"orb",12,8)) for s in (-1,1)]; tube(b,[(5.4*math.cos(t),0,5.0+3.4*math.sin(t)) for t in np.linspace(0,math.pi,21)],.3,"cgold",7,False); tube(b,[(4.6*math.cos(t),0,5.0+2.7*math.sin(t)) for t in np.linspace(0,math.pi,21)],.14,"cwhi",5,False); star3(b,0,0,8.9,1.0,.25); b.done("hgate"); solid+=[Point(326+s*5.6*math.cos(math.radians(62)),38.4-s*5.6*math.sin(math.radians(62))).buffer(1.2) for s in (-1,1)]
b=B(170,352); b.cyl(6.4,0,.35,"cst2","cst3",n=32); [b.cyl(.22,.35,4.6,"cwhi",cx=5.5*math.cos(a),cy=5.5*math.sin(a),n=8) for a in np.arange(.2618,6.3,.5236)]; ring(b,0,0,4.6,5.9,.25,"cgold",n=36,m=6); domeroof(b,6.9,4.6,4.2,"cteal","cteald","cgold",n=24,k=5)
for x in (-18,0,18): b.box(3.4,18,WL-.2,.12,"wood","deck",cx=x,cy=-14); [b.cyl(.2,WL-1,1.0,"woodd","cgold",cx=x+s*1.8,cy=-y,n=7) for s in (-1,1) for y in (7,13,19,22.6)]; b.cyl(.09,0,3.6,"cirn",cx=x,cy=-22.6,n=6); ball(b,x,-22.6,4.0,.42,.42,.42,"orb",9,6)
b.box(56,3.2,WL,.14,"cst2","cst3",cy=-5.6); b.done("dock"); signb(b,170,358.6,13,"WATER TAXI",4.0,1.05); solid.append(Point(170,352).buffer(5.6)); [boat(170+x,366+y,90,.78,c_,t_,z=WL) for x,y,c_,t_ in ((-22.6,0,"white","navy"),(-13.4,1,"white","teal"),(4.6,.6,"white","navy"),(13.4,0,"white","orange"))]
