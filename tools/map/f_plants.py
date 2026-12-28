# ═════════ planting: dark pines and red maples around the burned city, jungle and big leaves around the paddocks
for n_,c_ in dict(cact="#5f8a4a",slat2="#8a8a88").items():
    if n_ not in MATS: M(n_,c_,.85,.2)
_w2=open("w_plants.py").read(); exec(_w2[:_w2.index("DZ=prep(")]); PINE_=[fir(i) for i in range(5)]; MAPR=[retint(t,"map") for t in TR[:4]]; REDS=[shrub(400+k,("map0","map1","leaf0")) for k in range(3)] if "map0" in MATS else SHR
def zone(x,y):
    if x<16 and y<300: return "edge"
    if y>574: return "edgeS"
    if (y>436 and x<104) or y>454 or (x<56 and y>404): return "labs"
    if x>170 or y<130: return "woods"
    return "ash"
GROVE={"ash":[ELM,MAPR,PINE_,LIN,PINE_+MAPR],"woods":[ELM,PINE_,LIN,PINE_,TR,MAPR+PINE_,ELM+LIN],"labs":[PM,JGL,PM+BAN,JGL,PM,PINE_+JGL],"edge":[PM,JGL,PINE_,ELM,PM],"edgeS":[TR,PM,JGL,LIN,PM]}
SHZ={"ash":SHR*2+REDS*2+FLS["fl2"],"woods":SHR*3+REDS+FRN,"labs":FRN*3+BAN*2+SHR+JGL[:0],"edge":SHR*2+FRN*2+BAN,"edgeS":SHR*3+FRN*2+BOU}
KE={"ash":FLS["fl2"]+REDS*2+SHR,"woods":SHR+REDS+FLS["fl2"],"labs":FRN*2+BAN,"edge":SHR+FRN,"edgeS":SHR+BOU}; ROWT={"ash":ELM+MAPR,"woods":LIN+MAPR,"labs":PM,"edge":PM,"edgeS":PM}; GAP={"ash":4.6,"woods":4.9,"labs":4.8,"edge":4.9,"edgeS":4.9}
def add(k,x,y,s,d,z=0,rot=None): rem(x,y,d); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28) if rot is None else rot,z,ix=1)
GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
SQ=[q.buffer(.2) for q in solid]; pS=prep(U(SQ)); hard=U([paths,XYD,SEA.buffer(1.4),YDS.buffer(-1.4)]); pH=prep(hard); XTR=prep(XYD.buffer(-2.5))
TRKF=prep(U([aff.translate(q,0,d) for q in (paths,XYD) for d in (0,2,4,5.5)]+[Point(-999,0).buffer(1)]))
front_=prep(U([aff.translate(q,0,8.5).union(q).convex_hull for q in SQ if q.area>40 and q.convex_hull.area<q.area*2.4 and q.area<12000]))
can=lambda x,y,r,wall,hardok=False:(lambda p:not(pS.intersects(p.buffer(wall)) or (not hardok and pH.intersects(p.buffer(r)))))(Point(x,y))
for q_ in polys(paths.buffer(1.0)):   # low flowers and leaves along every walkway
    for l_ in [q_.exterior]+list(q_.interiors):
        for t in np.arange(0,l_.length,1.2):
            p=l_.interpolate(t); z=zone(p.x,p.y)
            if can(p.x,p.y,.55,.8) and far(p.x,p.y,1.05): add(KE[z],p.x,p.y,R.uniform(.7,.95),1.05)
for q_ in polys(paths.buffer(4.2)):
    for l_ in [q_.exterior]+list(q_.interiors):
        for t in np.arange(0,l_.length,7.2):
            p=l_.interpolate(t); z=zone(p.x,p.y)
            if can(p.x,p.y,1.8,2.4) and far(p.x,p.y,5) and not front_.contains(p): add(ROWT[z],p.x,p.y,R.uniform(.62,.85),4.6)
b=B()   # trees in round iron-edged beds on the plazas and courts
for x_,y_ in ((86,212),(132,212),(86,240),(131,240),(89,166),(109,182),(90,182),(109,156),(145.6,163),(163,163.6),(170,278.6),(195,280),(170,293),(196,292.6),(92,325),(66,320),(154.6,429),(173,432),(27,250),(40,264),(62,507),(16.6,499),(56,499)):
    if not paths.contains(Point(x_,y_)) or any(q.contains(Point(x_,y_)) for q in solid): continue
    lab=y_>440; b.cyl(1.7,0,.6,"pdk" if lab else "ab1","soot",cx=x_,cy=-y_,n=16); ring(b,x_,-y_,.62,1.7,.12,"pdl" if lab else "cobr",n=18,m=5); put(R.choice(PM if lab else MAPR if R.random()<.6 else ELM),x_,y_,.5 if not lab else .62,R.uniform(0,6),.5,ix=1); [put(R.choice(FRN if lab else REDS),x_+1.0*math.cos(a),y_+1.0*math.sin(a),.5,a,.5,ix=1) for a in (0,1.57,3.14,4.71)]; rem(x_,y_,2)
b.done("planters")
IN_X=[(x,y) for x,y in ((116,458),(140,458),(228,458),(228,544),(112,544),(150,545),(196,516),(130,502),(176,476),(206,528),(144,530),(166,520))]
for x,y in IN_X:   # tufts of jungle left standing inside the test yard
    for _ in range(9):
        X,Y=x+R.gauss(0,2.6),y+R.gauss(0,1.8)
        if XYD.buffer(-1).contains(Point(X,Y)) and far(X,Y,1.3) and not pS.contains(Point(X,Y).buffer(1)): add(FRN*2+BAN+SHR,X,Y,R.uniform(.7,1.1),1.3)
b=B()   # charred trunks by the walls of the city, still smoking a little
for x_,y_ in ((6,284),(-6,330),(100,120),(188,150),(200,120),(262,290),(255,420),(20,390),(196,412),(240,430)):
    if can(x_,y_,1.5,2.5): h=R.uniform(5,8); w=R.uniform(-.8,.8); tube(b,[(x_,-y_,0),(x_+w*.3,-y_,h*.4),(x_+w,-y_,h*.8),(x_+w*1.3,-y_,h)],[.5,.36,.2,.04],"soot",7); [tube(b,[(x_+w*q,-y_,h*q),(x_+w*q+s*1.4,-y_-.2,h*q+1.3),(x_+w*q+s*1.8,-y_,h*q+2.3)],[.18,.11,.02],"soot",5) for q,s in ((.45,1),(.6,-1),(.75,1))]; rem(x_,y_,5)
b.done("charred")
for _ in range(90000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(20,VIEW[3]+10); p=Point(x,y); z=zone(x,y)
    if not can(x,y,2.4,2.8) or TRKF.contains(p) or not far(x,y,GAP[z]) or front_.contains(p): continue
    L=GROVE[z]; k=max(range(len(L)),key=lambda q:grv(x,y,q)+R.uniform(-.09,.09)) if R.random()<.86 else R.randrange(len(L)); add(L[k],x,y,R.uniform(.8,1.15),R.uniform(4.2,5.4))
for _ in range(120000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(20,VIEW[3]+10); z=zone(x,y)
    if not can(x,y,.7,.9) or not far(x,y,1.7): continue
    add(SHZ[z],x,y,R.uniform(.8,1.3),1.5)
print("plants",len(bpy.data.objects),flush=True)
