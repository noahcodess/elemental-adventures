# ═════════ planting: dark pines and red maples around the burned city, jungle and big leaves around the paddocks
for n_,c_ in dict(cact="#5f8a4a",slat2="#8a8a88").items():
    if n_ not in MATS: M(n_,c_,.85,.2)
_w2=open("w_plants.py").read(); exec(_w2[:_w2.index("DZ=prep(")]); PINE_=[fir(i) for i in range(5)]; MAPR=[retint(t,"map") for t in TR[:4]]; REDS=[shrub(400+k,("map0","map1","leaf0")) for k in range(3)] if "map0" in MATS else SHR
USE=prep(U([PLANTED.buffer(24),sbox(233,540,345,720)]))
def zone(x,y):
    if y>574: return "edgeS"
    if x<8 and y<306: return "edge"
    if x<2 and y<430: return "west"
    if x<-4 and y<574: return "west"
    if (y>440 and x<112) or y>540: return "labs"
    if y>430: return "labw"
    if y<186 and not (60<x<176 and y>100): return "woods"
    if x>150: return "woods"
    return "ash"
GROVE={"ash":[ELM,MAPR,PINE_,LIN,PINE_+MAPR],"woods":[ELM,PINE_,LIN,PINE_,TR,MAPR+PINE_,ELM+LIN],"west":[LIN,PINE_,ELM,TR,PINE_],"labs":[PM,JGL,PM+BAN,JGL,PM],"labw":[JGL,PINE_,PM,PINE_+JGL],"edge":[PM,JGL,PM,JGL],"edgeS":[TR,PM,JGL,LIN,PM]}
SHZ={"ash":SHR*2+REDS*2+FLS["fl2"],"woods":SHR*3+REDS+FRN,"west":SHR*3+FRN,"labs":FRN*3+BAN*2+SHR,"labw":FRN*2+SHR+BAN,"edge":SHR*2+FRN*2+BAN,"edgeS":SHR*3+FRN*2+BOU}
KE={"ash":FLS["fl2"]+REDS*2+SHR,"woods":SHR+REDS+FLS["fl2"],"west":SHR+LAV+FLS["fl2"],"labs":FRN*2+BAN,"labw":FRN,"edge":SHR+LAV+FLS["fl2"],"edgeS":SHR+BOU}; ROWT={"ash":ELM+MAPR,"woods":LIN+MAPR,"west":LIN,"labs":PM,"labw":PM,"edge":PM,"edgeS":PM}; GAP={"ash":4.6,"woods":4.9,"west":4.9,"labs":4.8,"labw":4.8,"edge":4.9,"edgeS":4.9}
def add(k,x,y,s,d,z=0,rot=None): rem(x,y,d); put(R.choice(k) if isinstance(k,list) else k,x,y,s,R.uniform(0,6.28) if rot is None else rot,z,ix=1)
GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
SQ=[q.buffer(.2) for q in solid]; pS=prep(U(SQ)); hard=U([paths,ZONE,HILLZ,RAV,SEA.buffer(1.4),YDS.buffer(-1.4)]); pH=prep(hard)
TRKF=prep(U([aff.translate(q,0,d) for q in (paths,) for d in (0,2,4,5.5)]+[Point(-999,0).buffer(1)]))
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
for x_,y_ in ((86,212),(132,212),(86,240),(131,240),(92,325),(66,320),(27,250),(40,264),(76,126),(98,131),(140,128),(156,124),(138,250),(116,268),(230,71),(258,71),(224,60),(264,60),(-14,512),(-10,524),(32,524),(-2,560),(27,560),(-14,556),(39,556)):
    if not paths.contains(Point(x_,y_).buffer(1.6)) or any(q.contains(Point(x_,y_)) for q in solid): continue
    lab=y_>440; b.cyl(1.7,0,.6,"pdk" if lab else "ab1","soot",cx=x_,cy=-y_,n=16); ring(b,x_,-y_,.62,1.7,.12,"orl" if lab else "cobr",n=18,m=5); put(R.choice(PM if lab else MAPR if R.random()<.6 else ELM),x_,y_,.5 if not lab else .62,R.uniform(0,6),.5,ix=1); [put(R.choice(FRN if lab else REDS),x_+1.0*math.cos(a),y_+1.0*math.sin(a),.5,a,.5,ix=1) for a in (0,1.57,3.14,4.71)]; rem(x_,y_,2)
b.done("planters")
for q_ in polys(U([ZONE,HILLZ]).buffer(1.4)):   # ferns and big leaves growing back in around the coal
    l_=q_.exterior
    for t in np.arange(0,l_.length,1.9):
        p=l_.interpolate(t); x,y=p.x+R.uniform(-.6,1.0),p.y+R.uniform(-.4,1.2)
        if not paths.buffer(.6).contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid[:-3]) and far(x,y,1.4): add(FRN*3+BAN+SHR,x,y,R.uniform(.7,1.15),1.5)
for _ in range(500):   # and a few tufts inside, where there is room
    x,y=R.uniform(-6,214),R.uniform(428,536); p=Point(x,y)
    if (ZONE.contains(p) or HILLZ.contains(p)) and not bl.contains(p) and room(x,y,3)>2.6 and all((x-a)**2+(y-c)**2>(e*.95)**2 for a,c,e in PLC) and far(x,y,2.4): add(FRN*2+BAN,x,y,R.uniform(.6,1.0),2.4)
b=B()   # charred trunks in the woods by the city and on the hotel's lawn
for x_,y_ in ((-1,284),(58,60),(80,150),(158,160),(186,160),(176,280),(250,210),(250,300),(196,400),(180,414),(150,186),(90,146),(74,70),(200,60)):
    if can(x_,y_,1.5,2.5): h=R.uniform(5,8); w=R.uniform(-.8,.8); tube(b,[(x_,-y_,0),(x_+w*.3,-y_,h*.4),(x_+w,-y_,h*.8),(x_+w*1.3,-y_,h)],[.5,.36,.2,.04],"soot",7); [tube(b,[(x_+w*q,-y_,h*q),(x_+w*q+s*1.4,-y_-.2,h*q+1.3),(x_+w*q+s*1.8,-y_,h*q+2.3)],[.18,.11,.02],"soot",5) for q,s in ((.45,1),(.6,-1),(.75,1))]; rem(x_,y_,5)
b.done("charred")
for _ in range(130000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(20,VIEW[3]+10); p=Point(x,y); z=zone(x,y)
    if not USE.contains(p) or not can(x,y,2.4,2.8) or TRKF.contains(p) or not far(x,y,GAP[z]) or front_.contains(p): continue
    L=GROVE[z]; k=max(range(len(L)),key=lambda q:grv(x,y,q)+R.uniform(-.09,.09)) if R.random()<.86 else R.randrange(len(L)); add(L[k],x,y,R.uniform(.8,1.15),R.uniform(4.2,5.4))
for _ in range(190000):
    x,y=R.uniform(VIEW[0]-10,VIEW[2]+10),R.uniform(20,VIEW[3]+10); z=zone(x,y)
    if not USE.contains(Point(x,y)) or not can(x,y,.7,.9) or not far(x,y,1.7): continue
    add(SHZ[z],x,y,R.uniform(.8,1.3),1.5)
print("plants",len(bpy.data.objects),flush=True)
for o_ in [o for o in bpy.data.objects if o.pass_index==1 and -15.5<o.location.x<1.5 and 296<-o.location.y<303.3]: bpy.data.objects.remove(o_)   # nothing grows through the Element Water sign
