# ═════════ Ashfall City: crooked brick streets, fire in glass tanks, and the plaza with the Eternal Furnace. Every house faces the street or the plaza it stands on
Q=random.Random(208)
# the plaza is closed in: houses follow its curve, with gaps for the hotel drive, Kessler's, Project Phoenix, Cinder Alley and the main street
rowarc(214,261,Q,4,(8.6,9.8),(13,20),(4.8,7)); rowarc(281,366,Q,4,(8.4,9.4),(11,19),(4.8,7)); rowarc(104,131,Q,4,(7.6,8.4),(9,14),(4.8,6.6))
row((148,263.5),(131.5,281.4),Q,(7.4,8.6),(10,16),(4.8,6.8))   # the far side of the small square, up to Cinder & Co.
# behind the plaza on the left, rising toward the gasworks
row((58,199),(76,199),Q,(8,9),(13,19),(5,7)); row((62,186),(98,186),Q,(8,9),(14,21),(5,7.6)); row((72,173.6),(99,173.6),Q,(8,9),(12,17),(5,7.6))
# the street from Element Water: the bakery's row on one side, backs of Soot Lane on the other
row((3.6,302),(35,302.6),Q,(8.6,10.4),(12,20),(4.6,7.4)); row((73,302.4),(88.6,305),Q,(9,10.4),(11,18),(4.8,7.2)); row((96.4,302),(98.4,283),Q,(8.6,9.4),(12,19),(4.8,6.8))
# Cinder Alley, both sides
row((52,270.4),(92,270.4),Q,(7.6,8.4),(9,15),(4.8,7.2)); row((79,250.4),(52,250.4),Q,(7.2,8),(7,10),(5.4,7.6)); row((101.4,271),(102.2,260.6),Q,(7.6,8.2),(10,15),(4.8,6))
row((6,251.6),(19,247.4),Q,(8,9),(9,16),(5,7)); row((4,268.6),(17,270.4),Q,(8,9),(9,15),(5,7))
row((7,283.6),(40,281.6),Q,(6,6.8),(7,10),(5,7)) if False else None
# Soot Lane: shops facing each other across it. The blocks behind are solid, back to back, so there is no empty middle
low=WST.parallel_offset(8.4,"left"); yl=lambda x:low.interpolate(low.project(Point(x,330))).y
row((45.8,360.2),(45.8,yl(46)+1.4),Q,(7.6,8.2),(8.4,12),(4.8,6.4)); row((61.8,yl(62)+1.6),(61.8,360.2),Q,(7,7.6),(8.4,12),(4.8,6.4))
row((37.6,yl(37)),(10,yl(10)),Q,(17.4,18.4),(11,17),(4.8,7)); row((10,360.2),(37.8,360.2),Q,(18.6,19.8),(12,19),(5,7.4))
row((86,yl(86)+1.0),(69.2,yl(69)+.6),Q,(10.4,11.2),(11,17),(5,6.6)); row((94.6,360.2),(95.4,346),Q,(8.6,9.2),(12,18),(4.8,6.8))
row((117.6,406),(113.4,431.6),Q,(9,10),(11,18),(4.8,6.8))   # from Forno Ashfall down to the city gate, facing the street
print("houses",HN[0])
# restrooms, inside two of the old houses on the theater's square
for k,(x_,w_,H_,wl,rf) in enumerate(((73.4,8.7,9.6,"ab0","as1"),(81.9,8.5,7.8,"ab5","as3"))): house(x_,360.2,Q.uniform(-1.4,1.4),w_,10.4,H_,Q,True,wl,rf,False,None,("front","side")[k])
board(77.6,361.5,10.6,"RESTROOMS",3.9,1.0); solid.append(sbox(69,349,86.4,361.6))
# ── Hearthstone Bakehouse: the corner bakery, with the old city's ovens on the back wall
x0,y0,x1,y1=HRT; TUR=False; house(41.4,303.4,1.4,10.6,11.4,12.4,Q,True,"ab5","as2",True,None,"front"); house(66.6,303.2,-1.6,10.6,11.4,14.2,Q,True,"apC","as0",True,None,"front"); TUR=True
b=B(54,303.6); w=15.2; d=12; b.prism(b.rect(w,d,0,d/2),0,7.2,"ab2","as4"); b.rim(b.rect(w,d,0,d/2),7.2,.6,.8,"ab2"); [(b.T.__class__ if False else None) for _ in ()]; b.T=move(-w/4,0); shopw(b,w/2,"tm",Q,None,3.6,-w/4+1.2); b.T=move(w/4,0); shopw(b,w/2,"tm",Q,None,3.6,w/4-1.2); b.T=None; [win(b,u,-.03,4.7,1.6,1.6,"wfire","apD",1) for u in (-5.6,-1.9,1.9,5.6)]
for u in (-3.7,3.7): b.cyl(3.3,7.2,9.8,"ab5","ab5",cx=u,cy=5.6,n=24); b.dome(3.3,9.8,3.0,"ab5",cx=u,cy=5.6,n=24,k=7,ribs="ab2"); f=[(u-1.25*math.cos(t),5.6-3.42,8.0+1.5*math.sin(t)) for t in np.linspace(0,math.pi,11)]; b.face(f,"glow"); [ (b.box(.5,.4,8.0+1.75*math.sin(t)-.2,8.0+1.75*math.sin(t)+.2,"apD","apD",cx=u-1.5*math.cos(t),cy=5.6-3.5)) for t in np.linspace(0,math.pi,8)]; crchim(b,u,9.6,8,8.4,Q,2)
b.awning((-w/2+.4,-.5),(w/2-.4,-.5),4.0,2.2,.8,"tm","aw1"); b.names=["beam" if q=="trim" else q for q in b.names]; b.done("hearthstone"); board(54,303.2,14.6,"HEARTHSTONE",6.35,1.15); solid.append(sbox(x0,y0-1,x1,y1+1.4))
b=B(); [ctable(b,x_,y_) for x_,y_ in ((66,307.6),(72,309.4),(78,311),(85,313.6),(70,314),(77.4,316))]; b.done("tables")
# ── Cinder & Co.: the ironmonger's shop, with a lantern as big as a room on the roof
x0,y0,x1,y1=CIN; TUR=False; house(124.4,299.4,2.2,9.6,15,13,Q,True,"ab1","as0",True,None,"front"); house(143.4,299.4,-2.4,9.2,15,15.6,Q,True,"ab0","as1",True,None,"step"); TUR=True
b=B((x0+x1)/2,y1); w=10.4; d=15; b.prism(b.rect(w,d,0,d/2),0,10.4,"ab6","tb"); shopw(b,w,"tr",Q,None,4.0,0); [win(b,u,-.03,5.6,1.7,3.0,"wfire","apD",1) for u in (-3.3,0,3.3)]; b.box(w+.5,.5,10.1,10.6,"apD","apD",cy=0); b.rim(b.rect(w,d,0,d/2),10.4,.5,.7,"ab6"); u_,v_=0,5.4
b.box(5.6,5.6,10.4,12.6,"iron2","cobr",cx=u_,cy=v_); b.cyl(2.2,12.6,18.4,"gfire","gfire",cx=u_,cy=v_,n=6,r1=3.3); [stick(b,(u_+2.25*math.cos(a),v_+2.25*math.sin(a),12.6),(u_+3.35*math.cos(a),v_+3.35*math.sin(a),18.4),.17,"iron2",5) for a in np.arange(0,6.2,1.0472)]; flame(b,u_,v_,12.8,1.9); b.cyl(3.9,18.4,20.8,"iron2","cobr",cx=u_,cy=v_,n=6,r1=.7); ring(b,u_,v_,21.8,.9,.16,"iron2",axis="y",n=16,m=5)
b.names=["beam" if q=="trim" else q for q in b.names]; b.done("cinder"); board((x0+x1)/2,y1-.2,10,"CINDER & CO.",8.75,.82); solid.append(sbox(x0-.6,y0-.6,x1+.6,y1+1.2))
# ── Forno Ashfall: smaller now, built against the bank, facing the main street. One enormous brick oven still burns through the roof, and the tables are out back under glass
x0,y0,x1,y1=FRN; b=B(x0,(y0+y1)/2,-90); w,d=y1-y0,x1-x0; b.prism(b.rect(w,d,0,d/2),0,8.4,"ab2","as4"); b.rim(b.rect(w,d,0,d/2),8.4,.7,1.0,"apD")
def ovenarch(b,u,r_=2.0,lit=True):
    P_=[(u-r_,.3)]+[(u-r_*math.cos(t),3.2+r_*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(u+r_,.3)]; b.face([(p,-.12,z) for p,z in P_],"glow" if lit else "wfire"); T0=getattr(b,"T",None); T1=T0 if T0 is not None else Matrix.Identity(4)
    for q in range(11): t=math.pi*(q+.5)/11; b.T=T1@move(u-(r_+.3)*math.cos(t),-.22,3.2+(r_+.3)*math.sin(t),0,math.degrees(t)-90); b.box(.7,.5,-.28,.28,"apD" if q%2 else "ab5","apD")
    b.T=T0
    with Fine(b): [b.box(.12,.1,.3,3.2+math.sqrt(max(0,r_*r_-q*q)),"tb","tb",cx=u+q,cy=-.2) for q in (-1,0,1)]
[ovenarch(b,u,2.0,k%2==1) for k,u in enumerate((-9.6,-4.8,0,4.8,9.6))]; b.awning((-w/2+.6,-.5),(w/2-.6,-.5),6.3,2.0,.8,"tr","aw1")
b.T=move(w/2,d/2,0,90); [ovenarch(b,u,1.9,k%2==0) for k,u in enumerate((-9.4,-4.7,0,4.7,9.4))]; b.box(d,.3,6.0,6.4,"apD","apD",cy=-.08); b.T=None
cy_=d*.50; b.cyl(6.6,8,11.2,"ab5","ab5",cy=cy_,n=32); b.dome(6.6,11.2,5.6,"ab5",cy=cy_,n=32,k=9,ribs="ab2"); [ring(b,0,cy_,z,r_,.2,"cobr",n=32,m=5) for z,r_ in ((11.2,6.7),(14.4,5.4))]
b.T=move(6.3,cy_,0,90); mz=10.4; P_=[(-2.3*math.cos(t),mz+2.5*math.sin(t)) for t in np.linspace(0,math.pi,15)]; b.face([(p,-.7,z) for p,z in P_],"glow"); b.box(6,1.6,8.4,mz,"ab2","apD",cy=-.2); [flame(b,u,-.9,mz,.85) for u in (-1.2,0,1.2)]
for q in range(13): t=math.pi*(q+.5)/13; b.T=move(6.3,cy_,0,90)@move(-2.65*math.cos(t),-.7,mz+2.85*math.sin(t),0,math.degrees(t)-90); b.box(.8,.7,-.32,.32,"apD","apD")
b.T=None; b.box(2.4,2.4,15,21,"ab2","tb",cx=-2.4,cy=cy_+1.6); b.box(2.9,2.9,21,21.6,"apD","tb",cx=-2.4,cy=cy_+1.6); flame(b,-2.4,cy_+1.6,21.4,1.4); [ftank(b,s*w*.36,d*.84,8.6,1.2,5.0,n=12) for s in (-1,1)]; b.names=["beam" if q=="trim" else q for q in b.names]; b.done("forno"); solid.append(sbox(x0-1.2,y0,x1+.4,y1+1.2))
sgn("FORNO ASHFALL",x0-2.4,(y0+y1)/2,7.0,1.3,-90); board((x0+x1)/2,y1+.35,14,"FORNO ASHFALL",6.7,1.1)
# the covered tables behind it: an iron and glass roof with lanterns hanging from it
x0,y0,x1,y1=141.6,373,165.4,398; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; [b.box(.36,.36,0,5.2,"iron2","iron2",cx=u,cy=v) for u in np.linspace(-w/2+.4,w/2-.4,5) for v in (0,d/2,d)]
for s_ in (0,1):   # two glass gables side by side
    v0=d*s_/2; mid=v0+d/4; [b.face(f,"gclr2") for f in ([(-w/2,v0,5.2),(w/2,v0,5.2),(w/2,mid,8.0),(-w/2,mid,8.0)],[(-w/2,mid,8.0),(w/2,mid,8.0),(w/2,v0+d/2,5.2),(-w/2,v0+d/2,5.2)])]
    for u in np.linspace(-w/2,w/2,9): tube(b,[(u,v0,5.25),(u,mid,8.05),(u,v0+d/2,5.25)],.13,"iron2",4,False)
    for v,z in ((v0,5.25),(mid,8.08),(v0+d/2,5.25),(v0+d/8,6.6),(v0+3*d/8,6.6)): stick(b,(-w/2,v,z),(w/2,v,z),.14 if z>8 or z<6 else .08,"iron2",4)
[(ball(b,u,v,4.6,.24,.24,.3,"orl",7,5),stick(b,(u,v,4.8),(u,v,7),.03,"iron2",3)) for u in (-8,-2.7,2.7,8) for v in (d/4,3*d/4)]; [ctable(b,u,-v) for u in (-9,-4.6,0,4.6,9) for v in (3,7.6,12.4,17,21.6)]; b.done("patio"); solid.append(sbox(x0-.3,y0-.3,x1+.3,y1+.3))
# ── the Eternal Furnace, in the middle of the plaza: the fire the whole city ran on
b=B(px_,py_); b.cyl(9.4,0,.7,"ab6","apD",n=40); b.cyl(8.0,.7,1.3,"ab1","coal",n=40); ring(b,0,0,1.4,8.1,.26,"cobr",n=44,m=6); b.cyl(4.2,1.2,3.4,"iron2","iron2",n=24); ftank(b,0,0,3.2,3.4,11.4,n=24,fl=3); flame(b,-.5,0,3.8,2.7); flame(b,0,0,16.2,2.6)
for a in np.arange(.3927,6.28,.7854): c_,s_=math.cos(a),math.sin(a); brazier(b,6.6*c_,6.6*s_,1.2,1.15); gpipe(b,[(8.6*c_,8.6*s_,.3),(8.6*c_*.62,8.6*s_*.62,2.6),(3.4*c_,3.4*s_,4.6)],.3,1.6)
b.done("furnace"); solid.append(ell(px_,py_,10,9.6))
# small burning wells in the squares, and the big tank tower in the yard
for (x_,y_),s_ in (((103,336),1.0),((118,126),.8),((129,263.6),.62)): b=B(x_,y_); b.cyl(3.4*s_,0,.9,"ab1","coal",n=26); ring(b,0,0,.98,3.4*s_,.22,"apD",n=28,m=6); [flame(b,1.5*s_*math.cos(a),1.5*s_*math.sin(a),.8,1.15*s_) for a in (0,2.1,4.2)]; flame(b,0,0,.9,1.7*s_); [stick(b,(3.2*s_*math.cos(a),3.2*s_*math.sin(a),1),(0,0,6.6*s_),.13,"iron2",5) for a in (.785,2.356,3.927,5.498)]; ball(b,0,0,6.8*s_,.5,.5,.5,"cobr",9,6); b.done("firewell"); solid.append(Point(x_,y_).buffer(3.9*s_))
b=B(33,256.4); ftank(b,0,0,0,3.0,15,n=20,fl=3,legs_=True); b.done("yardtank"); solid.append(Point(33,256.4).buffer(3.4))
# the gasworks behind the houses: three glass towers of fire feeding the pipes
b=B()
for x_,y_,r_,h_ in ((26,150,6.2,19),(43,140,7.4,25),(61,152,6.0,17)): ftank(b,x_,-y_,0,r_,h_,n=30,fl=3); flame(b,x_-.4*r_,-y_-.3*r_,h_*.14,r_*.75); flame(b,x_+.45*r_,-y_+.1,h_*.14,r_*.8); flame(b,x_,-y_,h_*1.14,1.6); solid.append(Point(x_,y_).buffer(r_+1.4))
gpipe(b,[(26,-150,3),(26,-162,3),(61,-164,3),(61,-152,3)],.5,3.4); gpipe(b,[(43,-140,4),(43,-163,3)],.5,3.4); gpipe(b,[(61,-164,3),(66,-178,3),(66,-181,9)],.5,3.4); b.done("gasworks")
# pipes over the street, lamps, carts, barrels, crates
def pipebridge(x,y,yaw,w,z=7.4):
    b=B(x,y,yaw); [b.box(.8,.8,0,z+.6,"ab1","apD",cx=s*w/2) for s in (-1,1)]; [b.box(1.1,1.1,0,.8,"apD","apD",cx=s*w/2) for s in (-1,1)]; gpipe(b,[(-w/2,0,z),(w/2,0,z)],.36,2.0); gpipe(b,[(-w/2,.6,z+.9),(w/2,.6,z+.9)],.24,2.6); [tube(b,[(-w/2*math.cos(t),0,z-2.6+2.4*math.sin(t)) for t in np.linspace(0,math.pi,15)],.1,"iron2",5,False)]; [ (stick(b,(u,0,z-.3),(u,0,z-1.3),.05,"iron2",4),b.cyl(.26,z-2.0,z-1.3,"gfire","iron2",cx=u,n=6),flame(b,u,0,z-1.96,.24)) for u in (-w*.25,0,w*.25)]; b.done("pipebridge"); a=math.radians(yaw); [solid.append(Point(x+s*w/2*math.cos(a),y-s*w/2*math.sin(a)).buffer(.9)) for s in (-1,1)]
for x_,y_ in ((107.4,292),(104.6,385)): X,Y,A=across(MAIN,x_,y_); pipebridge(X,Y,A,12.6)
LMP=[(88,214,2),(131,214,2),(84,232,2),(134,234,2),(97,247,2),(122,246,2),(113.4,270,1),(101.4,276,1),(112,296,1),(97.8,318,1),(116,322,1),(86,342,2),(113,352,1),(98.4,372,1),(113,374,1),(98,392,1),(112.4,408,1),(98,420,1),(20,307.6,1),(34,323.4,1),(48,313.4,1),(60,331.4,1),(76,322,2),(24,250,1),(43,262,1),(66,276.6,1),(90,276.6,1),(62,242.6,1),(47.6,334,1),(60,341,1),(47.6,349,1),(60,357,1),(20,364,1),(34,363.4,1),(66,363.4,1),(90,363.4,1),(18,380,2),(28,387,1),(90,404,2),(84,424,1),(138,258,2),(120,274,1),(146,401.6,1),
(103.8,186,1),(116,186,1),(108.6,174.6,1),(121,176,1),(122,162.6,1),(135.6,168,1),(130,152,1),(142,152,1),(74,124,2),(92,130,2),(108,120,2),(136,120,2),(150,130,2),(164,121,2),(178,127,1),(198,113,1),(214,117,1),(224,99,1),(240,100,1),(236,82,1),(250,80,1)]
for x_,y_,n_ in LMP:
    if paths.buffer(.4).contains(Point(x_,y_)) and not any(q.contains(Point(x_,y_)) for q in solid): flamp(x_,y_,0,4.2,n_)
b=B()
for x_,y_ in ((95,207),(127,207),(80,226),(139,220),(90,243),(150,130),(80,121),(98,118),(120,268),(142,250),(94,312),(28,266.6),(41,250),(117,402),(103,420),(47.8,342),(59.8,350),(17,366),(160,118),(112,160),(140,146)):
    if any(q.contains(Point(x_,y_)) for q in solid): continue
    k=FQ.randrange(4)
    if k==0: [ (b.cyl(.5,0,1.2,"woodd","wood",cx=x_+u,cy=-y_+v,n=11),ring(b,x_+u,-y_+v,.9,.52,.05,"iron2",n=11,m=4)) for u,v in ((0,0),(1.05,.1),(.5,.95))]
    elif k==1: ftank(b,x_,-y_,0,.7,3.0,n=10,fl=1)
    elif k==2: b.box(1.4,1.1,0,1.0,"wood","woodd",cx=x_,cy=-y_); b.box(1.0,.9,1.0,1.8,"wood","woodd",cx=x_+.1,cy=-y_); b.box(1.2,1.2,0,1.1,"woodd","wood",cx=x_+1.5,cy=-y_-.2)
    else: brazier(b,x_,-y_,0,.95)
b.done("streetbits")
def cart(x,y,yaw,m,z=0):
    b=B(x,y,yaw,z); b.box(2.6,1.4,.7,1.3,"woodd","wood"); [b.cyl(.06,1.3,2.7,"iron2",cx=sx*1.2,cy=sy*.6,n=5) for sx in (-1,1) for sy in (-1,1)]; n=6; [(b.face([(-1.6+3.2*i/n,-1.1,2.6),(-1.6+3.2*(i+1)/n,-1.1,2.6),(-1.6+3.2*(i+1)/n,0,3.2),(-1.6+3.2*i/n,0,3.2)],m if i%2 else "aw1"),b.face([(-1.6+3.2*(i+1)/n,1.1,2.6),(-1.6+3.2*i/n,1.1,2.6),(-1.6+3.2*i/n,0,3.2),(-1.6+3.2*(i+1)/n,0,3.2)],m if i%2 else "aw1")) for i in range(n)]; [ring(b,s*.8,v*.8,.55,.5,.07,"iron2",axis="y",n=12,m=4) for s in (-1,1) for v in (-1,1)]; b.done("cart"); solid.append(Point(x,y).buffer(1.7))
for q in ((88,222,30,"tr"),(130,232,-20,"tp"),(95,204,0,"tg"),(52,317,-12,"tr"),(107.6,412,80,"tm"),(36,264,40,"tt"),(100,126,8,"tn"),(146,121,-10,"tr"),(180,124,-20,"tm")): cart(*q)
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
X,Y,dx,dy=way(WST,*GATEW); gate(X,Y,-90,None,8.2)
# the old gates at the bottom of the hotel drive: stone posts, open iron leaves and a sign that still burns
b=B(109.6,199); [(b.box(2.4,2.4,0,6.4,"bst","bst3",cx=s*8.2),b.box(2.9,2.9,6.4,7.0,"bst3","bst3",cx=s*8.2),brazier(b,s*8.2,0,7.0,1.1,False)) for s in (-1,1)]
for s in (-1,1): [stick(b,(s*(6.8-.28*k),.4*k*.9,0.3),(s*(6.8-.28*k),.4*k*.9,4.6+.9*math.sin(k/9*3.14)),.07,"iron2",4) for k in range(10)]; stick(b,(s*6.9,0,.5),(s*4.2,3.4,.5),.08,"iron2",4); stick(b,(s*6.9,0,4.4),(s*4.2,3.4,4.4),.08,"iron2",4)
tube(b,[(-8.0*math.cos(t),0,6.6+3.0*math.sin(t)) for t in np.linspace(0,math.pi,17)],.2,"iron2",6,False); b.box(11.6,.34,7.0,8.9,"tb","tb",cy=-.2); [b.box(11.9,.44,z,z+.16,"cobr","cobr",cy=-.2) for z in (6.9,8.85)]; b.done("drivegate"); sgn("EMBER GRAND HOTEL",109.6,199.5,7.45,.95); [solid.append(Point(109.6+s*8.2,199).buffer(1.9)) for s in (-1,1)]
b=B()   # iron railings along the drive
for s_ in (-1,1):
    l=WALK.parallel_offset(6.5,"left" if s_>0 else "right"); l=l if l.geom_type=="LineString" else max(l.geoms,key=lambda z:z.length); a_,z_=l.project(Point(109.6,196)),l.project(Point(126,140)); a_,z_=min(a_,z_),max(a_,z_); P_=[l.interpolate(t) for t in np.arange(a_,z_,1.1)]
    for i,p in enumerate(P_): stick(b,(p.x,-p.y,0),(p.x,-p.y,1.7 if i%6 else 2.3),.05 if i%6 else .12,"iron2",4)
    [tube(b,[(p.x,-p.y,z) for p in P_],.06,"iron2",4,False) for z in (.4,1.4)]
b.done("driverail")
for q_ in ((109,226,20,15,130,PLZ),(104,330,6,30,70,city),(104,395,4,18,40,city),(50,316,26,4,60,city),(60,277,20,3,26,city),(33,257,7,6,16,YARD),(116,126,26,5,56,HFC),(124,165,10,20,40,city),(130,260,8,7,30,PSQ),(54,344,3,14,34,city),(58,368,24,4,40,city),(92,408,7,12,36,city),(200,112,26,10,34,city)): people(*q_)
# the lane: lanterns on wires from house to house, benches, and a few carts. Trees and benches at the quiet end of the square
b=B()
for v in np.arange(330,360,6.0):
    P_=[(46.4+14.8*t,-v,7.6-1.3*math.sin(math.pi*t)) for t in np.linspace(0,1,9)]; tube(b,P_,.05,"iron2",4,False); [ball(b,x_,y_,z_-.35,.26,.26,.32,"orl",7,5) for x_,y_,z_ in P_[1:-1:2]]
b.done("lanewires"); cart(56.6,335,80,"tr"); cart(50.8,353,95,"tt")
b=B()
for x_,y_,r_ in ((22,370,0),(28,370,0),(16.6,376,90),(24,384,160),(40,364,180),(70,364,180),(76,364,180),(94,390,90),(95,400,90)): b.T=move(x_,-y_,0,r_); b.box(2.4,.7,.42,.55,"woodd","wood"); b.box(2.4,.12,.55,1.15,"woodd","wood",cy=.32); [b.box(.14,.7,0,.42,"iron2","iron2",cx=s*.95) for s in (-1,1)]; b.T=None
b.done("benches")
# the way in, right across from the bakery: an iron arch on two brick posts
X_,Y_=53.8,yl(53.8)+.6; b=B(X_,Y_); [(b.box(1.7,1.7,0,5.2,"ab0","apD",cx=s*6.6),b.box(2.1,2.1,5.2,5.7,"apD","apD",cx=s*6.6),brazier(b,s*6.6,0,5.7,.8,False)) for s in (-1,1)]; tube(b,[(-6*math.cos(t),0,5.4+2.6*math.sin(t)) for t in np.linspace(0,math.pi,17)],.18,"iron2",6,False); b.box(8.6,.34,6.0,7.9,"tb","tb",cy=-.2); [b.box(8.9,.44,z,z+.16,"cobr","cobr",cy=-.2) for z in (5.9,7.85)]; b.done("lanearch"); sgn("SOOT LANE",X_,Y_+.5,6.45,1.05)
