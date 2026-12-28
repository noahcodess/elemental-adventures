# ═════════ Ashfall City: crooked brick streets, fire in glass tanks, and the plaza with the Eternal Furnace
Q=random.Random(208)
# the row along the street from Element Water, with the bakery in the middle of it
row((3.6,302),(35,302.6),Q,(8.6,10.4),(12,20),(4.6,7.4)); row((73,303.4),(103,309),Q,(9,11),(11,20),(4.8,7.6))
# the block between Cinder Alley and the station hall: two rows back to back
row((52,270.4),(82,270.4),Q,(8,9),(10,17),(4.8,7.2)); row((82,250),(52,250),Q,(7.6,8.4),(7,10),(5.4,7.6),True)
# behind the yard, up against the trees
row((5,249),(20,245),Q,(8,9),(9,16),(5,7)); row((4,268.6),(17,270.4),Q,(8,9),(9,15),(5,7),True)
# above the plaza on the left, rising toward the gasworks
row((53,205),(84,205.4),Q,(8.6,10),(12,20),(4.8,7.4)); row((55,189.6),(84,189.6),Q,(8,9),(14,21),(5,7.6)); row((58,176),(83,176),Q,(8,9),(13,18),(5,7.6))
# across the street from the bakery, with fronts on Soot Lane
row((14,359.4),(49,359.4),Q,(9,11),(11,18),(4.8,7.4)); row((50,346.4),(85,347),Q,(8.6,9.6),(12,19),(5,7.6)); row((17,344),(48,342),Q,(7,8),(8,12),(5,7.6),True)
print("houses",HN[0])
# restrooms, inside two more old houses
for k,(x_,w_,H_,wl,rf) in enumerate(((56,11.6,7.4,"ab4","as0"),(67.2,10.8,9.6,"ab0","as1"),(78,10.6,8.0,"ab5","as3"))): house(x_,371.4,Q.uniform(-1.6,1.6),w_,13,H_,Q,True,wl,rf,False,None,("side","front","side")[k])
board(67.2,371,7.4,"RESTROOMS",3.9,.8); solid.append(sbox(50,357.6,84,372.8))
# ── Hearthstone Bakehouse: the corner bakery, with the old city's ovens on the back wall
x0,y0,x1,y1=HRT; TUR=False; house(41.4,303.4,1.4,10.6,11.4,12.4,Q,True,"ab5","as2",True,None,"front"); house(66.6,303.2,-1.6,10.6,11.4,14.2,Q,True,"apC","as0",True,None,"front"); TUR=True
b=B(54,303.6); w=15.2; d=12; b.prism(b.rect(w,d,0,d/2),0,7.2,"ab2","as4"); b.rim(b.rect(w,d,0,d/2),7.2,.6,.8,"ab2"); [(b.T.__class__ if False else None) for _ in ()]; b.T=move(-w/4,0); shopw(b,w/2,"tm",Q,None,3.6,-w/4+1.2); b.T=move(w/4,0); shopw(b,w/2,"tm",Q,None,3.6,w/4-1.2); b.T=None; [win(b,u,-.03,4.7,1.6,1.6,"wfire","apD",1) for u in (-5.6,-1.9,1.9,5.6)]
for u in (-3.7,3.7): b.cyl(3.3,7.2,9.8,"ab5","ab5",cx=u,cy=5.6,n=24); b.dome(3.3,9.8,3.0,"ab5",cx=u,cy=5.6,n=24,k=7,ribs="ab2"); f=[(u-1.25*math.cos(t),5.6-3.42,8.0+1.5*math.sin(t)) for t in np.linspace(0,math.pi,11)]; b.face(f,"glow"); [ (b.box(.5,.4,8.0+1.75*math.sin(t)-.2,8.0+1.75*math.sin(t)+.2,"apD","apD",cx=u-1.5*math.cos(t),cy=5.6-3.5)) for t in np.linspace(0,math.pi,8)]; crchim(b,u,9.6,8,8.4,Q,2)
b.awning((-w/2+.4,-.5),(w/2-.4,-.5),4.0,2.2,.8,"tm","aw1"); b.names=["beam" if q=="trim" else q for q in b.names]; b.done("hearthstone"); board(54,303.2,14.6,"HEARTHSTONE",6.35,1.15); solid.append(sbox(x0,y0-1,x1,y1+1.4))
b=B()
def ctable(b,x,y,m="tr",um=True):   # an iron café table
    b.cyl(.62,.72,.8,"woodd","wood",cx=x,cy=-y,n=12); b.cyl(.07,0,.72,"iron2",cx=x,cy=-y,n=5); [b.box(.42,.42,.4,.5,"beam","beam",cx=x+1.05*math.cos(a),cy=-y+1.05*math.sin(a)) for a in (.6,2.2,3.7,5.3)]; [b.box(.42,.08,.5,.95,"beam","beam",cx=x+1.25*math.cos(a),cy=-y+1.25*math.sin(a)) for a in (.6,2.2)]
for x_,y_ in ((66,307.6),(72,309.4),(78,311),(85,313.6),(70,314),(77.4,316)): ctable(b,x_,y_)
b.done("tables")
# ── Cinder & Co.: the ironmonger's shop, with a lantern as big as a room on the roof
x0,y0,x1,y1=CIN; TUR=False; house(124.4,299.4,2.2,9.6,15,13,Q,True,"ab1","as0",True,None,"front"); house(143.4,299.4,-2.4,9.2,15,15.6,Q,True,"ab0","as1",True,None,"step"); TUR=True
b=B((x0+x1)/2,y1); w=10.4; d=15; b.prism(b.rect(w,d,0,d/2),0,10.4,"ab6","tb"); shopw(b,w,"tr",Q,None,4.0,0); [win(b,u,-.03,5.6,1.7,3.0,"wfire","apD",1) for u in (-3.3,0,3.3)]; b.box(w+.5,.5,10.1,10.6,"apD","apD",cy=0); b.rim(b.rect(w,d,0,d/2),10.4,.5,.7,"ab6"); u_,v_=0,5.4
b.box(5.6,5.6,10.4,12.6,"iron2","cobr",cx=u_,cy=v_); b.cyl(2.2,12.6,18.4,"gfire","gfire",cx=u_,cy=v_,n=6,r1=3.3); [stick(b,(u_+2.25*math.cos(a),v_+2.25*math.sin(a),12.6),(u_+3.35*math.cos(a),v_+3.35*math.sin(a),18.4),.17,"iron2",5) for a in np.arange(0,6.2,1.0472)]; flame(b,u_,v_,12.8,1.9); b.cyl(3.9,18.4,20.8,"iron2","cobr",cx=u_,cy=v_,n=6,r1=.7); ring(b,u_,v_,21.8,.9,.16,"iron2",axis="y",n=16,m=5)
b.names=["beam" if q=="trim" else q for q in b.names]; b.done("cinder"); board((x0+x1)/2,y1-.2,10,"CINDER & CO.",8.75,.82); solid.append(sbox(x0-.6,y0-.6,x1+.6,y1+1.2))
# ── Forno Ashfall: a fire-scarred bakery with one enormous brick oven still burning through the roof
x0,y0,x1,y1=FRN; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; b.prism(b.rect(w,d,0,d/2),0,7.8,"ab2","tb"); b.box(w+.5,d+.5,7.7,8.2,"apD","as4",cy=d/2); b.rim(b.rect(w,d,0,d/2),8.2,.7,1.0,"ab2")
for k in range(5):
    u=-w/2+w*(k+.5)/5; r_=2.4; P_=[(u-r_,.3)]+[(u-r_*math.cos(t),3.2+r_*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(u+r_,.3)]; b.face([(p,-.12,z) for p,z in P_],"glow" if k in(1,3) else "wfire")
    for q in range(11): t=math.pi*(q+.5)/11; b.T=move(u-(r_+.32)*math.cos(t),-.22,3.2+(r_+.32)*math.sin(t),0,math.degrees(t)-90); b.box(.8,.5,-.3,.3,"apD" if q%2 else "ab5","apD"); b.T=None
    with Fine(b): [b.box(.12,.1,.3,3.2+math.sqrt(max(0,r_*r_-q*q)),"tb","tb",cx=u+q,cy=-.2) for q in (-1.2,0,1.2)]
cy_=d*.52; b.cyl(8.2,8,11.4,"ab5","ab5",cy=cy_,n=34); b.dome(8.2,11.4,6.6,"ab5",cy=cy_,n=34,k=9,ribs="ab2"); [ring(b,0,cy_,z,r_,.2,"cobr",n=34,m=5) for z,r_ in ((11.4,8.3),(14.9,7.0))]
mz=12.0; P_=[(-3.0*math.cos(t),mz-1.4+3.4*math.sin(t)) for t in np.linspace(0,math.pi,15)]; b.box(8,3,8.2,10.6,"ab2","apD",cy=cy_-8.0); b.face([(p,cy_-8.6,z) for p,z in P_],"glow"); [flame(b,u,cy_-8.7,10.6,1.0) for u in (-1.5,0,1.5)]
for q in range(13): t=math.pi*(q+.5)/13; b.T=move(-3.4*math.cos(t),cy_-8.7,mz-1.4+3.8*math.sin(t),0,math.degrees(t)-90); b.box(.98,.9,-.42,.42,"apD","apD"); b.T=None
b.box(3.0,2.6,16,22.4,"ab2","tb",cy=cy_+2.6); b.box(3.5,3.1,22.4,23,"apD","tb",cy=cy_+2.6); flame(b,0,cy_+2.6,22.8,1.5); [ftank(b,s*w*.38,d*.72,8.4,1.4,5.6,n=12) for s in (-1,1)]; gpipe(b,[(-w*.38,d*.72-1.4,9.4),(-w*.38,cy_-4,9.4),(-8,cy_-4,9.4)],.3); gpipe(b,[(w*.38,d*.72-1.4,9.4),(w*.38,cy_-4,9.4),(8,cy_-4,9.4)],.3); b.names=["beam" if q=="trim" else q for q in b.names]; b.done("forno"); board((x0+x1)/2,y1-.1,17,"FORNO ASHFALL",6.4,1.25); solid.append(sbox(x0-.6,y0-.4,x1+.6,y1+1.0))
b=B(); [ctable(b,x_,y_) for x_,y_ in ((157,406),(163,407.4),(169.6,406),(158.6,412.6),(165,414),(171,413),(157,419.4),(163.6,421),(170,420),(122,432),(129,433.4),(136,432),(143,433.6),(150,432.2),(160,430),(168,431.6))]; b.done("tables")
# ── the Eternal Furnace, in the middle of the plaza: the fire the whole city ran on
b=B(px_,py_); b.cyl(9.4,0,.7,"ab6","apD",n=40); b.cyl(8.0,.7,1.3,"ab1","coal",n=40); ring(b,0,0,1.4,8.1,.26,"cobr",n=44,m=6); b.cyl(4.2,1.2,3.4,"iron2","iron2",n=24); ftank(b,0,0,3.2,3.4,11.4,n=24,fl=3); flame(b,-.5,0,3.8,2.7); flame(b,0,0,16.2,2.6)
for a in np.arange(.3927,6.28,.7854): c_,s_=math.cos(a),math.sin(a); brazier(b,6.6*c_,6.6*s_,1.2,1.15); gpipe(b,[(8.6*c_,8.6*s_,.3),(8.6*c_*.62,8.6*s_*.62,2.6),(3.4*c_,3.4*s_,4.6)],.3,1.6)
b.done("furnace"); solid.append(ell(px_,py_,10,9.6))
# small burning wells in the squares, and the big tank tower in the yard
for (x_,y_),s_ in (((103,336),1.0),((182,285.6),.9),((99.4,176),1.0)): b=B(x_,y_); b.cyl(3.4*s_,0,.9,"ab1","coal",n=26); ring(b,0,0,.98,3.4*s_,.22,"apD",n=28,m=6); [flame(b,1.5*s_*math.cos(a),1.5*s_*math.sin(a),.8,1.15*s_) for a in (0,2.1,4.2)]; flame(b,0,0,.9,1.7*s_); [stick(b,(3.2*s_*math.cos(a),3.2*s_*math.sin(a),1),(0,0,6.6*s_),.13,"iron2",5) for a in (.785,2.356,3.927,5.498)]; ball(b,0,0,6.8*s_,.5,.5,.5,"cobr",9,6); b.done("firewell"); solid.append(Point(x_,y_).buffer(3.9*s_))
b=B(33,256.4); ftank(b,0,0,0,3.0,15,n=20,fl=3,legs_=True); b.done("yardtank"); solid.append(Point(33,256.4).buffer(3.4))
# the gasworks behind the houses: three glass towers of fire feeding the pipes
b=B()
for x_,y_,r_,h_ in ((26,150,6.2,19),(43,140,7.4,25),(61,152,6.0,17)): ftank(b,x_,-y_,0,r_,h_,n=30,fl=3); flame(b,x_-.4*r_,-y_-.3*r_,h_*.14,r_*.75); flame(b,x_+.45*r_,-y_+.1,h_*.14,r_*.8); flame(b,x_,-y_,h_*1.14,1.6); solid.append(Point(x_,y_).buffer(r_+1.4))
gpipe(b,[(26,-150,3),(26,-162,3),(61,-164,3),(61,-152,3)],.5,3.4); gpipe(b,[(43,-140,4),(43,-163,3)],.5,3.4); gpipe(b,[(61,-164,3),(66,-178,3),(66,-181,9)],.5,3.4); b.done("gasworks")
# pipes over the street, lamps, carts, barrels, crates
def pipebridge(x,y,yaw,w,z=7.4):
    b=B(x,y,yaw); [b.box(.8,.8,0,z+.6,"ab1","apD",cx=s*w/2) for s in (-1,1)]; [b.box(1.1,1.1,0,.8,"apD","apD",cx=s*w/2) for s in (-1,1)]; gpipe(b,[(-w/2,0,z),(w/2,0,z)],.36,2.0); gpipe(b,[(-w/2,.6,z+.9),(w/2,.6,z+.9)],.24,2.6); [tube(b,[(-w/2*math.cos(t),0,z-2.6+2.4*math.sin(t)) for t in np.linspace(0,math.pi,15)],.1,"iron2",5,False)]; [ (stick(b,(u,0,z-.3),(u,0,z-1.3),.05,"iron2",4),b.cyl(.26,z-2.0,z-1.3,"gfire","iron2",cx=u,n=6),flame(b,u,0,z-1.96,.24)) for u in (-w*.25,0,w*.25)]; b.done("pipebridge"); a=math.radians(yaw); [solid.append(Point(x+s*w/2*math.cos(a),y-s*w/2*math.sin(a)).buffer(.9)) for s in (-1,1)]
for x_,y_ in ((107.6,290),(104.6,385)): X,Y,A=across(MAIN,x_,y_); pipebridge(X,Y,A,12.6)
LMP=[(88,214,2),(131,214,2),(84,232,2),(134,234,2),(97,247,2),(122,246,2),(113.4,268,1),(101.6,282,1),(112,300,1),(97.6,318,1),(116,322,1),(86,342,2),(113,352,1),(95.4,362,1),(113,374,1),(100,392,1),(112.4,408,1),(98,424,1),(20,309.4,1),(34,322,1),(48,314.6,1),(60,330.4,1),(76,322,2),(134,202,1),(149,184,1),(145,162,2),(166,163,2),(90,158,2),(109,166,2),(90,190,2),(109,192,2),(24,250,1),(43,262,1),(66,276.6,1),(92,276.6,1),(62,242,1),(136,266,1),(160,281.4,2),(200,286,2),(182,295,1),(80,380,1),(58,379,1),(26,368,1),(10,346,1),(120,436,1),(140,437.6,1),(160,437,2),(173,428,1)]
for x_,y_,n_ in LMP:
    if paths.buffer(.4).contains(Point(x_,y_)) and not any(q.contains(Point(x_,y_)) for q in solid): flamp(x_,y_,0,4.2,n_)
b=B()
for x_,y_ in ((95,207),(127,205),(80,226),(139,226),(90,243),(150,162),(89,152),(110,151),(120,263),(170,280),(194,291),(88,308),(28,266.6),(41,250),(98,349),(117,427.8),(104,421),(15,322),(41,379),(22,362.6)):
    if any(q.contains(Point(x_,y_)) for q in solid): continue
    k=FQ.randrange(4)
    if k==0: [ (b.cyl(.5,0,1.2,"woodd","wood",cx=x_+u,cy=-y_+v,n=11),ring(b,x_+u,-y_+v,.9,.52,.05,"iron2",n=11,m=4)) for u,v in ((0,0),(1.05,.1),(.5,.95))]
    elif k==1: ftank(b,x_,-y_,0,.7,3.0,n=10,fl=1)
    elif k==2: b.box(1.4,1.1,0,1.0,"wood","woodd",cx=x_,cy=-y_); b.box(1.0,.9,1.0,1.8,"wood","woodd",cx=x_+.1,cy=-y_); b.box(1.2,1.2,0,1.1,"woodd","wood",cx=x_+1.5,cy=-y_-.2)
    else: brazier(b,x_,-y_,0,.95)
b.done("streetbits")
def cart(x,y,yaw,m,z=0):
    b=B(x,y,yaw,z); b.box(2.6,1.4,.7,1.3,"woodd","wood"); [b.cyl(.06,1.3,2.7,"iron2",cx=sx*1.2,cy=sy*.6,n=5) for sx in (-1,1) for sy in (-1,1)]; n=6; [(b.face([(-1.6+3.2*i/n,-1.1,2.6),(-1.6+3.2*(i+1)/n,-1.1,2.6),(-1.6+3.2*(i+1)/n,0,3.2),(-1.6+3.2*i/n,0,3.2)],m if i%2 else "aw1"),b.face([(-1.6+3.2*(i+1)/n,1.1,2.6),(-1.6+3.2*i/n,1.1,2.6),(-1.6+3.2*i/n,0,3.2),(-1.6+3.2*(i+1)/n,0,3.2)],m if i%2 else "aw1")) for i in range(n)]; [ring(b,s*.8,v*.8,.55,.5,.07,"iron2",axis="y",n=12,m=4) for s in (-1,1) for v in (-1,1)]; b.done("cart"); solid.append(Point(x,y).buffer(1.7))
for q in ((88,222,30,"tr"),(130,232,-20,"tp"),(95,196,0,"tg"),(106,158,10,"tn"),(52,319,-12,"tr"),(107.6,412,80,"tm"),(168,290,10,"tp"),(36,264,40,"tt")): cart(*q)
# the city gate from Ignition Labs: two crooked towers with fire bowls and an iron arch
def gate(x,y,yaw,name,half=8.6):
    b=B(x,y,yaw)
    for s,h,w in ((-1,12.4,4.6),(1,14.6,5.0)):
        u=s*(half+w/2); b.box(w,w,0,h,"ab0","apD",cx=u); b.box(w+.7,w+.7,0,1.2,"apD","apD",cx=u); [b.box(w+.35,w+.35,z,z+.4,"apD","apD",cx=u) for z in (5.4,h-.6)]; win(b,u,-w/2-.04,2.0,1.4,2.4,"wfire","apD",1); win(b,u,-w/2-.04,7.0,1.3,2.2,"wfire","apD",1); b.rim([(u-w/2-.2,-w/2-.2),(u+w/2+.2,-w/2-.2),(u+w/2+.2,w/2+.2),(u-w/2-.2,w/2+.2)],h,.6,1.0,"ab0"); brazier(b,u,0,h+.2,1.9,False); ring(b,u,0,h+1.3,1.7,.12,"cobr",n=18,m=5); gpipe(b,[(u-s*(w/2+.3),-w/2-.2,.2),(u-s*(w/2+.3),-w/2-.2,h-1)],.22,2)
    for y_ in (-.7,.7): tube(b,[(-half*math.cos(t),y_,6.2+3.4*math.sin(t)) for t in np.linspace(0,math.pi,21)],.22,"iron2",6,False); tube(b,[(-half,y_,9.9),(half,y_,9.9)],.2,"iron2",6); [stick(b,(-half*math.cos(t),y_,6.2+3.4*math.sin(t)),(-half*math.cos(t),y_,9.9),.1,"iron2",4) for t in np.linspace(.3,2.84,12)]
    if name: b.box(half*2-1.2,.4,10.0,12.7,"tb","tb",cy=-.8); [b.box(half*2-.8,.55,z,z+.2,"cobr","cobr",cy=-.8) for z in (9.9,12.6)]; [flame(b,u,0,12.8,.7) for u in np.linspace(-half+1.6,half-1.6,5)]
    b.done("gate"); a=math.radians(yaw); [solid.append(Point(x+s*(half+2.4)*math.cos(a),y-s*(half+2.4)*math.sin(a)).buffer(3.4)) for s in (-1,1)]
    if name: sgn(name,x+1.1*math.sin(a),y+1.1*math.cos(a),10.65,1.35,yaw)
X,Y,A=across(MAIN,*GATEC); gate(X,Y,A,"ASHFALL CITY",8.0)
X,Y,dx,dy=way(WST,*GATEW); gate(X,Y,-90,None,7.8); print("gates",round(A,1))
for q_ in ((109,226,20,15,120,PLZ),(104,330,6,30,70,city),(104,395,4,24,46,city),(50,316,26,4,56,city),(60,277,20,3,26,city),(33,257,7,6,16,YARD),(99,172,7,14,24,HCT),(152,158,8,6,26,city),(182,286,12,6,26,PXC),(60,376,20,3,20,city),(140,434,20,3,30,city)): people(*q_)
