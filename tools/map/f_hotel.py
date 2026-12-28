# ═════════ the Ember Grand Hotel: a tall old brick hotel at the end of a winding drive, split down the middle by the fire and still burning inside
HQ=random.Random(46); TC=("tcA","tcB","tcC","tcD")
def tcwall(b,x0,x1,y,z0,fl,fh,Q,lit=.45,step=3.3,balc=.2):   # rows of old hotel windows, some with awnings or iron balconies
    n=max(1,round((x1-x0)/step)); st=(x1-x0)/n
    for f in range(fl):
        z=z0+f*fh
        for k in range(n):
            u=x0+st*(k+.5); L=Q.random()<lit; win(b,u,y-.03,z+.7,1.35,fh-1.7,"wfire" if L else "wdk","tcC",1 if f==fl-1 else 0,True)
            if Q.random()<.10: b.box(1.9,.3,z+.6,z+fh-.8,"soot","soot",cx=u,cy=y-.02)
            if Q.random()<balc: b.box(2.2,1.0,z+.1,z+.35,"tcD","tcD",cx=u,cy=y-.55); [stick(b,(u-1.0+2.0*q/6,y-1.0,z+.35),(u-1.0+2.0*q/6,y-1.0,z+1.25),.05,"iron2",4) for q in range(7)]; stick(b,(u-1.1,y-1.0,z+1.25),(u+1.1,y-1.0,z+1.25),.07,"iron2",4)
def cap(b,x,y,z,w,h,m="tile"): b.box(w+.7,w+.7,z,z+.5,"tcC","tcC",cx=x,cy=y); q=b.rect(w+.8,w+.8,x,y); [b.face([(*q[i],z+.5),(*q[(i+1)%4],z+.5),(x,y,z+h)],m) for i in range(4)]; stick(b,(x,y,z+h-.2),(x,y,z+h+1.6),.09,"iron2",4)
def mass(b,cx,y0,w,d,z0,z1,m,corn_=True):   # one block of the building with a tiled edge around its top
    b.box(w,d,z0,z1,m,"soot",cx=cx,cy=y0+d/2)
    if corn_: b.box(w+1.0,d+1.0,z1-.9,z1-.3,"tcC","tcC",cx=cx,cy=y0+d/2); b.rim([(cx-w/2-.3,y0-.3),(cx+w/2+.3,y0-.3),(cx+w/2+.3,y0+d+.3),(cx-w/2-.3,y0+d+.3)],z1-.3,.9,1.3,"tile")
x0,y0,x1,y1=HOTEL; hx=(x0+x1)/2; b=B(hx,y1); fh=3.9
# the base, with an arcade along the front
mass(b,0,0,64,40,0,13,"tcA"); b.box(64.4,.6,0,1.1,"tcD","tcD",cy=-.05)
for k in range(13):
    u=-29+58*k/12
    if abs(u)<8: continue
    P_=[(u-1.7*math.cos(t),-.12,5.4+1.7*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(u+1.7,-.12,.6),(u-1.7,-.12,.6)]; b.face(P_,"wfire" if HQ.random()<.55 else "wdk"); tube(b,P_[:13],.3,"tcC",5,False); [b.box(.12,.1,.6,6.8,"iron2","iron2",cx=u+q,cy=-.2) for q in (-.8,0,.8)]; win(b,u,-.03,8.9,1.4,2.2,"wfire" if HQ.random()<.4 else "wdk","tcC")
# the wings step up toward the middle, not the same on both sides
mass(b,-22.5,2.5,17,33,12,29,"tcB"); tcwall(b,-30.4,-14.6,2.5,13.2,4,fh,HQ,.45); mass(b,22.0,3.5,18,31,12,24.6,"tcA"); tcwall(b,13.6,30.4,3.5,13.2,3,fh,HQ,.5)
for u in (-28,-24.2,-20.4,-16.6): P_=[(u-1.2*math.cos(t),2.42,30.7-3.4+.0+1.2*math.sin(t)) for t in np.linspace(0,math.pi,9)]
b.gable(16,24,29.6,4.2,"tile","tcB",-22.5,20,axis="y",o=.5,th=.3); b.hip(17,24,25.2,4.6,"tile2",22,20,o=.5,th=.3,flat=0)
# the tower
tw=30; mass(b,0,1.0,tw,31,12,48,"tcA"); tcwall(b,-tw/2+.7,-6.4,1.0,13.4,8,4.2,HQ,.42,2.9,.25); tcwall(b,6.4,tw/2-.7,1.0,13.4,8,4.2,HQ,.42,2.9,.25)
[b.box(1.5,1.2,0,48,"tcC","tcC",cx=s*(tw/2-.2),cy=.8) for s in (-1,1)]
mass(b,0,5.5,20,21,48,55,"tcB"); [(b.face([(u-1.2*math.cos(t),5.42,52.2+1.2*math.sin(t)) for t in np.linspace(0,math.pi,9)]+[(u+1.2,5.42,49.6),(u-1.2,5.42,49.6)],"glow"),tube(b,[(u-1.35*math.cos(t),5.3,52.2+1.35*math.sin(t)) for t in np.linspace(0,math.pi,9)],.2,"tcC",5,False)) for u in (-7,-3.5,0,3.5,7)]
b.cyl(6.4,55,60.4,"tcA","tcC",cy=16,n=8); [b.box(2.0,.3,56,59.4,"glow","glow",cx=6.0*math.cos(a),cy=16+6.0*math.sin(a)) for a in (-1.963,-1.178)]; b.cyl(7.4,60.4,61,"tcC","tcC",cy=16,n=8); b.cyl(7.2,61,66.4,"tile","iron2",cy=16,n=8,r1=2.2); b.cyl(1.9,66.4,69.4,"gfire","iron2",cy=16,n=8); flame(b,0,16,66.4,1.5,HQ); b.cyl(2.3,69.4,71.4,"brz","brz",cy=16,n=8,r1=.1)
for sx,sy,h in ((-1,2.6,55),(1,2.6,52),(-1,29,53),(1,29,56)): b.box(4.6,4.6,44,h,"tcB","tcB",cx=sx*(tw/2-1.4),cy=sy+1.4); [win(b,sx*(tw/2-1.4),sy-.95,h-5.4+0*q,1.2,3.4,"wfire","tcC",1) for q in (0,)]; cap(b,sx*(tw/2-1.4),sy+1.4,h,4.6,5.4)
for sx in (-1,1): b.box(3.6,3.6,29,34,"tcA","tcA",cx=sx*29-1.0*sx,cy=5); cap(b,sx*29-1.0*sx,5,34 if sx<0 else 30,3.6,4.2,"tile2")
# the split: the whole middle of the front is gone, floors hanging in the air and fire on every one
edge=lambda s:[(s*(5.6+HQ.uniform(-.9,.9)),z) for z in np.linspace(13.6,45.6,12)]; eL,eR=edge(-1),edge(1); P_=[(u,.92,z) for u,z in eL]+[(u,.92,z) for u,z in eR[::-1]]
b.face(P_[::-1],"coal"); b.face(P_,"coal"); [tube(b,[(u,.8,z) for u,z in e],.5,"tcD",5,False) for e in (eL,eR)]
for f in range(8):
    z=14.4+f*4.0; b.box(HQ.uniform(8.6,10.4),1.4,z,z+.36,"soot","tcD",cx=HQ.uniform(-.4,.4),cy=.5); b.face([(-4.6,.86,z+.5),(4.6,.86,z+.5),(4.6,.86,z+2.2+HQ.uniform(-.4,.6)),(-4.6,.86,z+2.0)],("flR","clh","glow","flR")[f%4])
    [flame(b,HQ.uniform(-4.4,4.4),.2,z+.4,HQ.uniform(.7,1.2),HQ) for _ in range(2)]; [stick(b,(HQ.uniform(-5,5),0,z+.4),(HQ.uniform(-5,5),-.3,z+4.2),.13,"iron2",4) for _ in range(2)]
flame(b,-3,1.4,45.4,2.0,HQ); flame(b,2.4,1.4,45.8,1.7,HQ)
# the sign across the split
zs=31.6; b.box(37,.3,zs-1.0,zs+4.9,"iron2","iron2",cy=-1.3) if False else None; [stick(b,(u,-1.4,zs-1.4),(u,-1.4,zs+5.2),.13,"iron2",4) for u in np.linspace(-17.6,17.6,15)]; [stick(b,(-18.2,-1.4,z),(18.2,-1.4,z),.17,"iron2",4) for z in (zs-1.2,zs+5.1)]; [stick(b,(u,-1.4,zs+(2 if i%2 else 4)),(u,1.2,zs+(2 if i%2 else 4)),.12,"iron2",4) for i,u in enumerate(np.linspace(-17,17,10))]; b.box(36.4,.24,zs-.9,zs+4.8,"tb","tb",cy=-1.25)
b.box(15,.3,zs-5.2,zs-1.6,"tb","tb",cx=9.4,cy=-1.3)
# the front doors
b.box(18,6.4,0,.4,"bst2","bst3",cy=-3.0); b.box(16,5.0,.4,.8,"bst2","bst3",cy=-2.4); [(b.box(3.0,.3,.8,6.0,"tb","tb",cx=u,cy=-.16),b.box(2.3,.34,1.0,5.6,"wfire","wfire",cx=u,cy=-.18)) for u in (-4.6,0,4.6)]; b.box(17.6,6.4,7.0,7.5,"iron2","brz",cy=-3.1); b.box(18.2,.34,6.7,8.5,"tb","tb",cy=-6.35); [b.box(18.4,.44,z,z+.16,"cobr","cobr",cy=-6.35) for z in (6.6,8.45)]; [(b.cyl(.3,0,7,"iron2",cx=u,cy=-5.8,n=8),brazier(b,u,-5.8,8.2,1.0,False)) for u in (-8.4,8.4)]; [b.box(.12,.12,.8,1.8,"cobr","cobr",cx=u,cy=v) for u in (-6.6,-2.3,2.3,6.6) for v in (-5,-3.4,-1.8)]
[crchim(b,u,v,z,7,HQ,f,"tcD") for u,v,z,f in ((-27,30,28,1),(-18,33,28,2),(27,30,24,2),(17,32,24,1))]
b.names=["tcC" if q in("trim","wh") else q for q in b.names]; b.done("hotel"); solid.append(sbox(x0-1,y0,x1+1,y1+1)); solid.append(sbox(hx-9,y1,hx+9,y1+4))
sgn("EMBER GRAND",hx,y1+1.75,zs+.2,3.7,0,"glow2","cinzel",.4); sgn("HOTEL",hx+9.4,y1+1.75,zs-4.4,2.3,0,"glow2","cinzel",.3); sgn("FALL OF THE FORGOTTEN",hx,y1+6.75,7.05,.95,0,"orl","cinzel",.12)
# ── the gift shop, right next door: the hotel's old shopping arcade
x0,y0,x1,y1=GIFT; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; mass(b,0,0,w,d,0,9.6,"tcB"); b.box(w+.3,.5,0,1,"tcD","tcD")
for k in range(5):
    u=-w/2+w*(k+.5)/5; P_=[(u-2.4*math.cos(t),-.12,3.9+2.2*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(u+2.4,-.12,.5),(u-2.4,-.12,.5)]; b.face(P_,"wfire"); tube(b,P_[:13],.28,"tcC",5,False)
    with Fine(b): [b.box(.12,.1,.5,5.8,"tb","tb",cx=u+q,cy=-.2) for q in (-1.2,0,1.2)]
b.awning((-w/2+.6,-.4),(w/2-.6,-.4),6.6,2.0,.7,"tr","aw1"); vault(b,w-9,d-7,9.4,5.4,"brz","wfire",0,d/2+.5,axis="x",n=12,over=.3); [tube(b,[(u,d/2+.5-(d-7)/2*math.cos(a)*1.03,9.4+5.5*math.sin(a)) for a in np.linspace(0,math.pi,13)],.16,"cobr",5,False) for u in np.linspace(-w/2+4.6,w/2-4.6,8)]
for q in range(8): b.box(1.5,.2,12.0,13.2,"wfire","wfire",cx=-w/2+6+q*(w-12)/7,cy=d/2+.5-(d-7)/2*.83)
[cap(b,s*(w/2-2),2.0,9.8,3.4,4.6) for s in (-1,1)]; b.names=["tcC" if q=="trim" else q for q in b.names]; b.done("gift"); board((x0+x1)/2,y1+.1,19,"EMBER GRAND GIFTS",7.4,1.05); solid.append(sbox(x0-.4,y0,x1+.4,y1+2))
showbox(*HSHOW,13,"tcD","mroof2","tcC",True,2,HQ)   # the ride itself, tucked away behind the hotel
b=B()
for x_ in np.arange(44,176,4.6):
    ya,yb=shore(x_)+2.0,shore(x_+4.6)+2.0; b.prism([(x_,-ya-.6),(x_+4.6,-yb-.6),(x_+4.6,-yb+.6),(x_,-ya+.6)],-2,1.6,"ab4","apD")
b.done("quay")
