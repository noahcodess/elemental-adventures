# ═════════ Element Fire's boat station: exactly the size of Element Water's (six docks, two waiting halls, a tall hall in the middle, 18 lanes at the gate), built like an old brick and iron harbor
M("wtl","#e8f2f4",.5,.06,spec=.5); M("wbl","#1f86b4",.45,.12,.6,.1,spec=.5)
KQ=random.Random(19); b=B(); pier=U([TERM.intersection(sb(270,-70,420,-23))]+FING); block(b,pier,-.6,.35,"timb2" if "timb2" in MATS else "woodd","woodd"); [b.cyl(.5,-3,.0,"beam",cx=x+BX,cy=-(45.6*-1+BY),n=8) for x in range(286,404,7)]; [b.cyl(.36,-3,1.7,"beam","iron2",cx=q.centroid.x+s*1.7,cy=-(y+BY),n=8) for q in FING for s in (-1,1) for y in (-59.6,-54,-49)]
[b.box(3.4,.10,.35,.42,"beam","beam",cx=q.centroid.x,cy=-(v+BY)) for q in FING for v in np.arange(-59.4,-45,1.2)]; [flame(b,q.centroid.x,-(-59.2+BY),2.5,.36) for q in FING]; [ (b.cyl(.1,.35,2.4,"iron2",cx=q.centroid.x,cy=-(-59.2+BY),n=5),b.cyl(.22,2.4,3.1,"gfire","iron2",cx=q.centroid.x,cy=-(-59.2+BY),n=6,r1=.36)) for q in FING]; b.done("pier")
def rail(b,p,q,z=.35): L=math.dist(p,q); n=max(1,int(L/1.6)); [stick(b,(p[0]+(q[0]-p[0])*i/n,-(p[1]+(q[1]-p[1])*i/n),z),(p[0]+(q[0]-p[0])*i/n,-(p[1]+(q[1]-p[1])*i/n),z+1.15),.06,"iron2",4) for i in range(n+1)]; [stick(b,(p[0],-p[1],z+h),(q[0],-q[1],z+h),.06,"iron2",4) for h in (.6,1.15)]
b=B(); _e=[(285,-45)]+[v for q in (290,312,334,354,376,398) for v in ((q-1.8,-45),(q+1.8,-45))]+[(403,-45)]; [rail(b,(_e[k][0]+BX,_e[k][1]+BY),(_e[k+1][0]+BX,_e[k+1][1]+BY)) for k in range(0,len(_e),2) if _e[k+1][0]-_e[k][0]>2]; [rail(b,(x+BX,-44.4+BY),(x+BX,-24.6+BY)) for x in (284.6,403.4)]; b.done("pierrail")
def shed(x,y,w,d,h0,h1,mid=False):   # an iron train-shed roof between brick piers, open at the front, one bay of Element Water's row
    b=B(x+BX,y+BY); n=16; rise=h1-h0; r_=w/2-.2; Y=lambda a:-r_*math.cos(a); Z=lambda a:h0+rise*math.sin(a)
    for i in range(n):
        a0,a1=math.pi*i/n,math.pi*(i+1)/n; nv=6
        for j in range(nv): v0,v1=-d/2+d*j/nv,-d/2+d*(j+1)/nv; g_=i in(5,6,9,10) or (mid and 4<i<11); b.face([(Y(a0),v0,Z(a0)),(Y(a1),v0,Z(a1)),(Y(a1),v1,Z(a1)),(Y(a0),v1,Z(a0))],("wfire" if KQ.random()<.42 else "whglass" if KQ.random()<.6 else "wdk") if g_ else ("brz" if mid else "as0"))
    [tube(b,[(Y(a),v,Z(a)+.05) for a in np.linspace(0,math.pi,17)],.22 if v>-d/2+.1 else .42,"iron2" if v>-d/2+.1 else "cobr",6,False) for v in np.linspace(-d/2,d/2,7)]; [stick(b,(Y(a),-d/2,Z(a)+.08),(Y(a),d/2,Z(a)+.08),.09,"iron2",4) for a in np.linspace(.3,2.84,7)]
    [stick(b,(0,-d/2-.05,h0),(Y(a),-d/2-.05,Z(a)),.13,"iron2",5) for a in np.linspace(.35,2.79,7)]; stick(b,(-r_,-d/2-.05,h0),(r_,-d/2-.05,h0),.18,"iron2",5); tube(b,[(r_*.45*math.cos(a),-d/2-.05,h0+rise*.45*math.sin(a)) for a in np.linspace(0,math.pi,11)],.12,"iron2",5,False)
    [b.cyl(.2,.35,h0,"iron2",cx=s*(w/2-.4),cy=v,n=7) for s in (-1,1) for v in (0,d/2-.5)]
    b.box(w*.76,.3,.35,3.4,"ab2","apD",cy=d/2-1.4); [b.box(1.5,.36,.9,2.8,"wfire","apD",cx=u,cy=d/2-1.42) for u in np.arange(-w*.32,w*.33,2.6)]; [b.box(2.6,.8,.35,.85,"woodd","wood",cx=u,cy=v) for u in np.arange(-w/2+2.6,w/2-2,3.6) for v in (-2.4,.6)]
    b.names=["beam" if q=="trim" else q for q in b.names]; b.done("shed"); solid.append(sbox(x+BX-w/2,y+BY-d/2,x+BX+w/2,y+BY+d/2))
for x,w,h1 in ((292.5,13.5,7.4),(306.5,14.5,8.8),(321.5,15.5,10.2),(366.5,15.5,10.2),(381.5,14.5,8.8),(395.5,13.5,7.4)): shed(x,-37.4,w,12.5,3.7,h1)
shed(344,-36.6,29,14.5,5.2,15.0,True)
b=B()
for u,h in ((285.8,3.7),(299.3,3.7),(313.8,3.7),(374.2,3.7),(388.7,3.7),(402.2,3.7)): X_,Y_=u+BX,-(-37.4+BY)-6.0; b.box(1.4,1.6,.35,h+1.0,"ab0","apD",cx=X_,cy=Y_); b.box(1.7,1.9,h+1.0,h+1.5,"apD","apD",cx=X_,cy=Y_); brazier(b,X_,Y_,h+1.5,.66,False)
b.done("piers")
b=B(344+BX,-36.6+BY); [ (b.box(3.6,3.6,.35,19,"ab0","apD",cx=s*15.6,cy=-6.4),b.box(4.2,4.2,18.2,18.9,"apD","apD",cx=s*15.6,cy=-6.4),[win(b,s*15.6,-8.24,z,1.2,2.4,"wfire","apD",1) for z in (3,8,13)],frus(b,4.2,4.2,19,24,1.9,"brz","iron2",s*15.6,-6.4),brazier(b,s*15.6,-6.4,24,1.0,False)) for s in (-1,1)]; b.box(17.4,.4,6.0,8.9,"tb","tb",cy=-7.6); [b.box(17.8,.5,z,z+.18,"cobr","cobr",cy=-7.6) for z in (5.9,8.85)]; b.names=["beam" if q=="trim" else q for q in b.names]; b.done("taxisign"); sgn("WATER TAXI",344+BX,-36.6+BY+7.95,6.6,1.65)
[boat(x+BX,y+BY,r,s,c,t) for x,y,r,s,c,t in ((296.6,-53,90,.92,"white","orange"),(305.6,-52.4,-90,.92,"white","navy"),(318.4,-53,90,.92,"white","red"),(327.6,-52.6,90,.92,"white","teal"),(360.4,-53,-90,.92,"white","navy"),(369.6,-52.6,90,.92,"white","orange"),(382.4,-53,90,.92,"white","teal"),(391.4,-52.4,-90,.92,"white","red"))]; solid.append(U(FING+[TERM.intersection(sb(280,-46,410,-30))]))
# the back entrance: three brick arches with fire along them, 18 lanes
x,y=BGATE; b=B(x,y)
for c_,hw_,ht in ((0,8.6,5.4),(-14.2,5.4,3.4),(14.2,5.4,3.4)):
    A=np.linspace(0,math.pi,15)
    for t0,t1 in zip(A,A[1:]): o=lambda t,k,v:(c_-(hw_+k)*math.cos(t),v,4.6+(ht+k*.9)*math.sin(t)); b.face([o(t0,.1,-.9),o(t1,.1,-.9),o(t1,1.3,-.9),o(t0,1.3,-.9)],"ab2" if int(t0*10)%2 else "ab0"); b.face([o(t0,1.3,-.9),o(t1,1.3,-.9),o(t1,1.3,5),o(t0,1.3,5)],"as0")
    tube(b,[(c_-(hw_+.05)*math.cos(t),-1.0,4.6+ht*math.sin(t)) for t in A],.2,"orl",5,False)
for u in (-20.6,-8.9,8.9,20.6): b.box(2.5,6.2,0,7.2,"ab0","apD",cx=u,cy=1.6); b.box(2.9,6.6,7.2,7.8,"apD","apD",cx=u,cy=1.6); brazier(b,u,-.4,7.8,.9,False)
b.box(14.6,.5,5.6,8.2,"tb","tb",cy=-1.3); [b.box(14.9,.6,z,z+.16,"cobr","cobr",cy=-1.3) for z in (5.5,8.15)]; [scanner(b,u,0) for u in list(np.arange(-7,7.1,2.0))+[s*q for s in (-1,1) for q in (10.9,12.9,14.9,16.9,18.8)]]; b.names=["apD" if q=="trim" else q for q in b.names]; b.done("backgate"); sgn("ELEMENT FIRE",x,y+1.7,6.2,1.45); solid.append(sbox(x-22,y-5.8,x+22,y+2.8))
# ═════════ the ring: one way in to Element Fire, one way in to Element Water, and a bowl in the middle where fire and water meet
b=B(RX,RY); b.cyl(6.6,0,.8,"apD","apB",n=40); b.cyl(5.9,.8,1.0,"soot","dwat" if "dwat" in MATS else "tt",n=40); ring(b,0,0,.95,6.3,.3,"cobr",n=40,m=6)
for i in range(24):   # half the bowl burns, half of it is fountains
    a=6.28318*i/24+.1; x,y=4.6*math.cos(a),4.6*math.sin(a)
    if x>0: flame(b,x,y,1.0,.95)
    else: tube(b,[(x,y,1),(x*.86,y*.86,3.2),(x*.62,y*.62,4.0),(x*.40,y*.40,3.0),(x*.28,y*.28,1.0)],[.14,.12,.13,.16,.2],"foam" if "foam" in MATS else "aglow2",5)
for k in (0,1):   # two ribbons twist up around each other, one copper fire, one blue glass
    P_=[(2.2*(1-.35*t)*math.cos(6.0*t+3.1416*k),2.2*(1-.35*t)*math.sin(6.0*t+3.1416*k),1+9.4*t) for t in np.linspace(0,1,40)]; tube(b,P_,[.55*(1-.45*t) for t in np.linspace(0,1,40)],"flO" if k==0 else "ltcy",8)
ball(b,0,0,11.0,1.25,1.25,1.25,"brass",14,9); b.done("bowl"); solid.append(ell(RX,RY,7.0,6.6))
def meetgate(ang,name,fire):   # a gate that spans one side of the ring, from the bowl to the outer edge, with seven lanes and its own ticket windows
    a=math.radians(ang); mx,my=RX+13.4*math.cos(a),RY+13.4*.93*math.sin(a); yaw=-ang+(180 if False else 0); yaw={True:-45,False:45}[fire]; b=B(mx,my,yaw); hw=6.5
    if fire:
        for s in (-1,1): u=s*(hw+1.3); b.box(3.0,4.2,0,8.6,"ab0","apD",cx=u); b.box(3.5,4.7,8.6,9.2,"apD","apD",cx=u); win(b,u,-2.14,2.4,1.2,2.6,"wfire","apD",1); brazier(b,u,0,9.2,1.35,False)
        for v in (-1.7,1.7): tube(b,[(-hw*math.cos(t),v,5.4+3.0*math.sin(t)) for t in np.linspace(0,math.pi,17)],.3,"cobr",6,False)
        A=np.linspace(0,math.pi,13); [b.face([(-hw*math.cos(t0),-1.8,5.5+3.0*math.sin(t0)),(-hw*math.cos(t1),-1.8,5.5+3.0*math.sin(t1)),(-hw*math.cos(t1),1.8,5.5+3.0*math.sin(t1)),(-hw*math.cos(t0),1.8,5.5+3.0*math.sin(t0))],"wfire" if i in(4,5,6,7) else "as0") for i,(t0,t1) in enumerate(zip(A,A[1:]))]; b.box(2*hw+2,.4,9.3,11.7,"tb","tb",cy=-1.0); [b.box(2*hw+2.3,.5,z,z+.16,"cobr","cobr",cy=-1.0) for z in (9.2,11.65)]; [b.cyl(.16,7.8,9.4,"iron2",cx=u,cy=-1.0,n=6) for u in (-4.6,0,4.6)]
    else:
        for s in (-1,1): u=s*(hw+1.3); b.cyl(1.7,0,8.2,"wtl","wtl",cx=u,n=20); ring(b,u,0,2.4,1.75,.12,"ltcy",n=20,m=4); ring(b,u,0,6.0,1.75,.12,"ltcy",n=20,m=4); b.dome(1.8,8.2,1.7,"wbl",cx=u,n=20,k=5)
        A=np.linspace(-1,1,19); wv=lambda t:7.6+1.15*math.sin(t*4.7+.8); [b.face([(hw*t0,-2.2,wv(t0)),(hw*t1,-2.2,wv(t1)),(hw*t1,2.2,wv(t1)+.5),(hw*t0,2.2,wv(t0)+.5)],"wbl" if i%3 else "ltcy") for i,(t0,t1) in enumerate(zip(A,A[1:]))]; tube(b,[(hw*t,-2.25,wv(t)) for t in A],.24,"wtl",6,False); b.box(2*hw+2,.4,9.3,11.7,"wbl","wbl",cy=-1.0); [b.box(2*hw+2.3,.5,z,z+.16,"wtl","wtl",cy=-1.0) for z in (9.2,11.65)]; [b.cyl(.16,7.4,9.4,"wtl",cx=u,cy=-1.0,n=6) for u in (-4.6,0,4.6)]
    [scanner(b,u,.2,"orl" if fire else "ltcy","lblk" if fire else "wtl") for u in np.linspace(-hw+1,hw-1,7)]; b.names=["apD" if q=="trim" else q for q in b.names]; b.done("meetgate"); ar=math.radians(yaw); sgn(name,mx+1.35*math.sin(ar),my+1.35*math.cos(ar),9.9,1.35,yaw,"glow2" if fire else "lith","cinzel" if fire else None,.16); solid.append(aff.rotate(sbox(mx-hw-3,my-2.4,mx+hw+3,my+2.4),-yaw,origin=(mx,my)))
#M("wtl","#e8f2f4",.5,.06,spec=.5); M("wbl","#1f86b4",.45,.12,.6,.1,spec=.5)
meetgate(45,"ELEMENT FIRE",True); meetgate(-45,"ELEMENT WATER",False)
for x,y in ((RX-14,RY-14.6),(RX-3,RY-17.6),(RX+3,RY+17.6),(RX-13,RY+14.6)): flamp(x,y,0,4.2,1)
people(RX,RY,14,13,70,RGW); people(-44,312,6,4,10,RGW)
# the name you see when you walk out of Ashfall City toward Element Water
b=B(-7.2,303.0,6); [b.cyl(.3,0,3.4,"wtl",cx=s*4.6,n=10) for s in (-1,1)]; b.box(12.4,.5,2.6,6.0,"wbl","wbl"); [b.box(12.8,.62,z,z+.2,"wtl","wtl") for z in (2.45,5.95)]; tube(b,[(6.3*t,-.1,6.4+.45*math.sin(t*7)) for t in np.linspace(-1,1,25)],.22,"ltcy",6); b.done("watersign"); sgn("ELEMENT WATER",-7.2+.33*math.sin(math.radians(6)),303.0+.33,3.75,1.15,6,"lith",None,.14)
