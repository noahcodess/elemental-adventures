# ═════════ planting for both resorts
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SH=[shrub(i) for i in range(4)]; FN=[fern(i) for i in range(4)]; FLW=[shrub(20+i,("palm1",)+c) for i,c in enumerate((("red","orange"),("yellow","orange"),("red","white"),("purple","pinkl"),("pink","white")))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal")]
bridges=unary_union([LineString([p,q_]).buffer(2.4) for p,q_,*_z in TRUSS]+[sbox(x-w_/2-1,y,x+w_/2+1,y+rn+3) for x,y,w_,rn,*_z in STEPS]+[sbox(x-w_/2-2,y-5,x+w_/2+2,y+4) for x,y,w_,*_z in FALLS]+[sbox(-49,-31,-46,-28)])
S=unary_union([q_.buffer(0) for q_ in solid]+rocks); hardz=unary_union([p.buffer(1.4).difference(p.buffer(-2.2)) for p in plats]); paved=unary_union([arrive,court,quay,deckE,deckS,front_,deckP,arrA,spaP,stage,gz,terr,beach]); med_=unary_union(med)
pg,pw,pr,ps_,wkq,pbr,pcl=prep(S),prep(water.buffer(1.6)),prep(unary_union([rd,lotp])),prep(paved),prep(unary_union([walkI,walkA,pathsA,linkL])),prep(bridges),prep(hardz)
GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8)
    for i in range(a-2,a+3):
        for j in range(c-2,c+3):
            for u,v,e in GH.get((i,j),()):
                if (x-u)**2+(y-v)**2<max(d,e)**2: return False
    return True
def near2(x,y,ra,rb):
    a,c=int(x//8),int(y//8)
    for i in range(a-1,a+2):
        for j in range(c-1,c+2):
            for u,v,e in GH.get((i,j),()):
                if (x-u)**2+(y-v)**2<(ra if e<3 else rb)**2: return False
    return True
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def can(x,y,r,wall,pave=True):
    p=Point(x,y); return not(pr.intersects(p.buffer(r)) or pg.intersects(p.buffer(wall)) or pw.intersects(p.buffer(r)) or wkq.intersects(p.buffer(r)) or pbr.intersects(p.buffer(min(r,1.5))) or pcl.intersects(p.buffer(min(r,1))) or (pave and ps_.intersects(p.buffer(r))))
def add(kind,x,y,s,d,z=None): rem(x,y,d); put(R.choice(kind),x,y,s,R.uniform(0,6.28),zat(x,y) if z is None else z,ix=1)
def fill(q,palms,flowers,dens=2.4,tall=(.6,.78),z=None,gap=7.5,hard=True):
    a,b_,c,d=q.bounds; inn=prep(q.buffer(-1.6)); pk=prep(q.buffer(-1.0)); pal=R.sample(range(5),2); ok=(lambda x,y,r,w:can(x,y,r,w,False)) if hard else (lambda *k:True)
    for _ in range(int(40*max(1,q.area/120))):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if inn.contains(Point(x,y)) and ok(x,y,1,3.6) and far(x,y,gap): add(palms,x,y,R.uniform(*tall),gap,z)
    for _ in range(int(q.area*dens)):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if pk.contains(Point(x,y)) and ok(x,y,.8,1.1) and near2(x,y,1.35,1.6): rem(x,y,1.3); put(FLW[pal[_%2]] if R.random()<flowers else R.choice(SH),x,y,R.uniform(.62,.85),R.uniform(0,6),zat(x,y) if z is None else z,ix=1)
for q_ in bedsI: fill(q_,TR+PM[:3],.42)
for q_ in med: fill(q_,PM,.3,1.6,(.8,1),gap=11,hard=False)
for q_ in bedsA: fill(q_,PM,.3,2.2,(.7,.95),gap=6.5)
for x,y,rr in AISL: fill(Point(x,y).buffer(rr),PM,.22,3,(.72,.95),z=1.2,gap=6,hard=False)
# the tropical garden: palms close together, broad leaves and flowers underneath
jp=prep(jung); JWu=unary_union(JW)
for q_ in polys(gard):
    if q_.area<14: continue
    a,b_,c,d=q_.bounds; pk=prep(q_.buffer(-.9)); inn=prep(q_.buffer(-1.8)); N1=int(q_.area/9)
    for _ in range(N1*3):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        J=jp.contains(Point(x,y)); sp_=5.2 if J else 7.4
        if J and x>-52 and LineString([(x,y-15),(x,y+1)]).distance(JWu)<4.4: continue   # tall trees stay clear of the three paths, so you can see them
        if inn.contains(Point(x,y)) and can(x,y,1,3.8,False) and far(x,y,sp_):   # the jungle behind the infinity pool and along the parking lot is taller and thicker
            hi=J and (y>165 or x>-49); add(PM if R.random()<(.7 if J else .9) else TR,x,y,R.uniform(1.25,1.75) if hi else R.uniform(.78,1.12),sp_)
    for _ in range(int(q_.area*1.15)):
        x,y=R.uniform(a,c),R.uniform(b_,d)
        if pk.contains(Point(x,y)) and can(x,y,.8,1.2,False) and near2(x,y,1.75,1.3):
            rem(x,y,1.7); k=R.random(); v=math.sin(x*.11+y*.07)+math.cos(y*.13); put(R.choice(FN) if k<.42 else (FLW[int((v+2)*1.2)%5] if v>.5 and k<.7 else R.choice(SH)),x,y,R.uniform(.8,1.25),R.uniform(0,6),0,ix=1)
print("garden",len(bpy.data.objects))
for q_ in GREEN: c=q_.centroid; rem(c.x,c.y,3); put(R.choice(TR if c.y<0 else PM),c.x,c.y-1.6,.62 if c.y<0 else .72,R.uniform(0,6),ix=1); [put(R.choice(SH),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
def along(line,step,kind,s,r,wall,off=0,jit=.4,d=3.5,pave=True):
    if line.geom_type!='LineString' and hasattr(line,'geoms'): [along(z,step,kind,s,r,wall,off,jit,d,pave) for z in line.geoms if z.length>step*2]; return
    for i in range(int(line.length/step)):
        p=line.interpolate((i+.5)*step); q_=line.interpolate((i+.5)*step+.3); dx,dy=q_.x-p.x,q_.y-p.y; l=math.hypot(dx,dy) or 1; x,y=p.x-dy/l*off+R.uniform(-jit,jit),p.y+dx/l*off+R.uniform(-jit,jit)
        if can(x,y,r,wall,pave) and far(x,y,d): add(kind,x,y,s*R.uniform(.88,1.12),d)
rg=lambda p:[z.exterior for z in polys(p) if z.area>30]
for e in rg(W.buffer(1.8))+rg(azpave.buffer(1.7)): along(e,1.7,SH,1.1,1.2,1.35,jit=.15,d=1.3)
for q_ in (arrive,court,front_,quay,arrA,spaP):
    for e in rg(q_.buffer(1.8)): along(e,1.7,SH,1.05,1.3,1.4,jit=.12,d=1.3)
    for e in rg(q_.buffer(5)): along(e,9,PM if q_ in (arrA,spaP) else TR,.8,1.5,4.6,jit=.6,d=6.5)
for l,o_,s_ in [(l,d_*s_,s_) for l,d_ in ((ironway,10.4),(exit_,8.6),(palmsdr,10.6),(entry,9.6)) for s_ in (-1,1)]: along(l,10,PM if (l is palmsdr or s_>0) else TR,.84,1.6,4.6,off=o_,d=7)
along(LineString([(BV-15.6,-640),(BV-15.6,300)]),12,PM,1,1.6,4.8,jit=.5,d=8); along(LineString([(BV+17.6,-640),(BV+17.6,300)]),12,PM,1,1.4,4.6,jit=.4,d=8)
for q_ in JW: along(q_,2.2,FLW,.8,.9,1.4,off=3.6,jit=.1,d=1.2,pave=False); along(q_,2.2,FLW,.8,.9,1.4,off=-3.6,jit=.1,d=1.2,pave=False)
for l in lots: along(l.buffer(3.4).exterior,1.8,SH,1.05,1.3,1.5,jit=.1,d=1.3); along(l.buffer(6.4).exterior,11,TR if l is not lotA else PM,.82,2,5,jit=.4,d=8)
along(river.buffer(5).exterior,9,PM,.9,1.5,5,jit=1.4,d=6); along(river.buffer(3.8).exterior,2.6,SH,1.15,1.4,1.7,jit=.9,d=1.7); along(lagoon.buffer(3.8).exterior.difference(beach.buffer(7)),3,SH,1.1,1.4,1.7,jit=.7,d=1.7); along(lagoon.buffer(7).exterior.difference(beach.buffer(7)),10,PM,.95,1.5,4.6,jit=1.6,d=7)
for i,x in enumerate(np.arange(-312,-78,17)): add(PM,x+4,-25.4+(i%2)*1.2,R.uniform(.85,1.05),7,None) if all(abs(x+4-c)>5 for c in (-284,-116)) else None
for _ in range(16000):   # open ground: woods at the edges, groves with grass between them near the hotels
    x,y=R.uniform(-448,136),R.uniform(-632,258); v=math.sin(x*.035+1.3)*math.cos(y*.041+.6)+.55*math.sin(x*.09+y*.07); woods=x<-416 or (-196<y<-128 and x<-196) or x>90 or y>200 or y<-516 or (x>-34 and y<-6); trop=y>-60
    if (y>-62 and x>97) or y>203: continue   # kept clear: the Lunar Dunes picture takes over here
    if (v>.34 or woods and v>-.55) and can(x,y,4.2,4.8) and far(x,y,6.8): add(TR if R.random()<(.5 if trop else .84) else PM,x,y,R.uniform(.8,1.15),R.uniform(6,7.3))
    elif R.random()<.05 and can(x,y,4.2,4.8) and far(x,y,12): add(PM if trop else TR,x,y,R.uniform(.75,1.05),8)
b=B(); LP={}
def lamp(x,y,az=False):
    if can(x,y,.3,1,False) and all((x-u)**2+(y-v)**2>81 for u,v in LP): LP[(x,y)]=1; z=zat(x,y); b.cyl(.36,z,z+.8,"lime" if az else "iron",cx=x,cy=-y,n=8); b.cyl(.14,z+.8,z+4.6,"teak" if az else "iron",cx=x,cy=-y,n=5); b.cyl(.5,z+4.6,z+5.5,"lampw","brass",cx=x,cy=-y,n=8); b.cyl(.72,z+5.5,z+6,"azroof" if az else "cop",cx=x,cy=-y,n=8,r1=.15)
for q_,s,az in ((arrive,14,0),(court,14,0),(quay,13,0),(front_,14,0),(deckE,14,0),(deckS,14,0),(arrA,13,1),(spaP,13,1),(deckP,15,1)):
    for e in rg(q_.buffer(-2 if not az else -1.1)): [lamp(e.interpolate(i*s).x,e.interpolate(i*s).y,az) for i in range(int(e.length/s))]
for q_ in JW: [lamp(p.x,p.y+3.1*(-1)**k,1) for k,p in enumerate([q_.interpolate(4+k*9) for k in range(4)])]
for x,y in ((-104,-226),(-101,-206),(-95,-204),(-89,-205),(-83,-204),(-79,-212),(-74,-216),(-72,-224),(-100,-240),(-40,-284),(-24,-256),(26,-262),(30,-250),(44,-252),(50,-246),(62,-256),(66,-262),(28,-182),(24,-190),(56,-172),(64,-188),(-130,-150),(-108,-150),(-70,-153),(-12,-330),(-14,-344),(10,-388),(56,-392)):
    if can(x,y,.3,1.8,False): put(UM[R.randrange(3)],x,y,.95,R.uniform(0,.7),zat(x,y))
for x,y in ((-352,110),(-308,132),(-308,140),(-352,146),(-230,28),(-206,27),(-190,28),(-174,27),(-160,28),(-100,36),(-106,38)):
    if can(x,y,.3,1.8,False): put(UA[R.randrange(2)],x,y,1,R.uniform(0,.7),0)
b.done("lamps")
for x,y,bl in STALL:
    if R.random()<(.4 if bl else (.74 if not(x<-196 and y>-280) else .45)): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
Hr=math.pi/2
for x,y,r_ in ((-409,-470,math.pi),(-404.6,-420,math.pi),(-409,-300,math.pi),(-404.8,-210,math.pi),(-409,-90,math.pi),(-409,110,math.pi),(-395.2,-440,0),(-390.8,-380,0),(-395.2,-250,0),(-391,-160,0),(-395.2,-40,0),(-391,120,0),(-340,-502.6,Hr),(-240,-507.6,-Hr),(-80,-502.6,Hr),(-60,-507.6,-Hr),(-124.6,-452,math.pi),(-119.4,-478,0),(-103.8,-402,0),(-103.8,-408.6,0),(-103.8,-372,0),(-107.6,-386,0),(-136,-420,math.pi),(-124.6,-330,math.pi),(-119.4,-276,0),(-176,-242.6,-Hr),(-382,42.6,Hr),(-338,23.2,-Hr),(-331.4,23.2,-Hr),(-319.6,36,0),(-319.6,44,0),(-346,53,Hr),(-300,192.6,Hr),(-200,187.4,-Hr),(-90,192.6,Hr),(-20,187.4,-Hr)): put(R.choice(CR),x,y,1,r_)
bus(-404.8,-160,90,"navy"); bus(-391,-280,90,"teal"); bus(-290,-507.6,180,"cop2")
