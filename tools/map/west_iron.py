# ═════════ Ironworks: one building, wound around itself
b=B(); spans=unary_union([l.buffer(w/2+1.2) for l,w in roads2 if l in (entry,exit_)]+[canal.buffer(1.2)]); block(b,wingP.buffer(-.5).difference(spans),-5,ZB,"brickd","iron"); block(b,wingP,ZB,ZT,"brick","iron"); rows=6
facade(b,wingP,ZB+.5,ZT-.5,rows,rib="iron",skip=hall.buffer(-.4)); [band(b,wingP,z,h,o_,mt) for z,h,o_,mt in ((ZB-.5,1,.55,"brass"),(ZT-.2,.9,.8,"iron"),(ZT+.1,.4,.95,"brass"),((ZB+ZT)/2-.2,.4,.35,"cop"))]
TL=wingL.length; ho=None
for s0,s1,mt,rb,k0,k1 in ((0,J1,"patina","brass",True,False),(J1,J2,"cop","iron",False,False),(J2,TL-3,"gun","brass",False,False)): ho=vault_part(b,wingL,s0,s1,WW-.4,ZT+.5,4.2,mt,rb,k0,k1)
for s in (J1,J2): [ho(s+d,.8 if d else .55,.45,m_) for d,m_ in ((-1.1,"iron"),(0,"brass"),(1.1,"iron"))]   # the joints where one roof runs into the next
for a,e in ((14,62),(J1+60,J1+104),(J2+126,J2+164),(TL-60,TL-16)): skylight(b,LineString([wingL.interpolate(t) for t in np.linspace(a,e,24)]),ZT+4.6)
for t in np.arange(92,TL-14,10.4):
    if any(a-3<t<e+3 for a,e in ((J1-4,J1+4),(J2-4,J2+4))): continue
    p=wingL.interpolate(t); q_=wingL.interpolate(t+.3); dx,dy=q_.x-p.x,q_.y-p.y; l=math.hypot(dx,dy); sd=1 if int(t/10.4)%2 else -1; x,y=p.x-dy/l*4*sd,p.y+dx/l*4*sd; b.cyl(.9,ZT+2,ZT+5.6,"iron","iron",cx=x,cy=-y,n=12); b.cyl(1.25,ZT+5.6,ZT+6.1,"brass","iron",cx=x,cy=-y,n=12); b.dome(1.1,ZT+6.1,.7,"cop",cx=x,cy=-y,n=12,k=3)
b.done("wing")
def archway(b,x,y,w,z0,zb,n=14):
    rx=w/2; P=[(x-rx*math.cos(3.1416*i/n),z0+(zb-z0-.5)*max(0,math.sin(3.1416*i/n))**.6) for i in range(n+1)]
    for (xa,za),(xc,zc) in zip(P,P[1:]): b.face([(xa,-y-.25,za),(xc,-y-.25,zc),(xc,-y-.25,zb),(xa,-y-.25,zb)],"ironl")
    tube(b,[(xa,-y-.4,za) for xa,za in P],.42,"brass",7); [b.box(1.6,1.6,z0-1,zb-.4,"iron","iron",cx=x+s*(rx+.6),cy=-y) for s in (-1,1)]
def cross(l,y,x0=-200,x1=100): z=l.intersection(LineString([(x0,y),(x1,y)])); return (z if z.geom_type=="Point" else list(z.geoms)[0]).x
b=B()
for x,y,wd,z0 in ((-122,-465.5,13,0),(-122,-291.5,12,0),(cross(c1,-291.5,-120,-60),-291.5,18,WL),(cross(c1,-395.5,-40,40),-395.5,18.6,WL),(cross(c1,-173.5,-70,-20),-173.5,17,WL)): archway(b,x,y,wd,z0,ZB)
b.done("arches")
b=B(); block(b,hall,-3,31,"brick","iron"); facade(b,hall,1,8.4,1,4.4,"brass",big=True); hx0,hy0,hx1,hy1=hall.bounds; hc=(hx0+hx1)/2; facade(b,hall,10,29,4,3.2,"iron",skip=sbox(hc-16,hy1-3,hc+16,hy1+3)); [band(b,hall,z,h,o_,mt) for z,h,o_,mt in ((8.8,1,.7,"brass"),(30.6,1.2,1,"iron"),(31,.5,1.2,"brass"))]
for i in range(5):
    y0=hy1-3-i*7.8; y1=y0-7.8; X0,X1=hx0+3.4,hx1-3.4; b.face([(X0,-y0,31.6),(X1,-y0,31.6),(X1,-y0-1.7,35.8),(X0,-y0-1.7,35.8)],"winw" if i%2 else "glassb"); b.face([(X0,-y0-1.7,35.8),(X1,-y0-1.7,35.8),(X1,-y1,31.6),(X0,-y1,31.6)],"gun"); [b.face([(X,-y0,31.6),(X,-y0-1.7,35.8),(X,-y1,31.6)][::s],"iron") for X in (X0,X1) for s in (1,-1)]; [stick(b,(X0+k*(X1-X0)/8,-y0-.05,31.6),(X0+k*(X1-X0)/8,-y0-1.75,35.8),.16,"iron",4) for k in range(9)]
yf=-hy1-.6; gear(b,hc,yf,19.4,7.2,"gears",20,1.0,spokes=8); gear(b,hc+10.6,yf+.2,12.8,4.2,"ironl",12,.9,turn=.2); gear(b,hc-10.6,yf+.2,24.8,4,"cop",12,.9,turn=.1)
b.T=move(hc,yf-1.2,19.4,0,0,90); b.cyl(4,-.2,.5,"iron","white",n=28); b.box(.4,3.4,.5,.75,"iron",cy=1.4); b.box(2.6,.4,.5,.75,"iron",cx=1); b.T=None
PF=B()
for dx,h in ((-10,26),(-1,31),(8,26)): stack(b,hc+dx,-hy0-5,31,h,2.3); puff(PF,hc+dx,-hy0-5,31+h+1.6,.9)
cy_=(hy0+hy1)/2; b.box(20,16,6.6,7.4,"iron","glassb",cx=-104,cy=-cy_); b.rim(b.rect(20,16,-104,-cy_),7.4,.9,.7,"brass"); [b.box(.3,16,7.4,7.9,"brass",cx=-112+i*4,cy=-cy_) for i in range(5)]; [b.cyl(.45,0,6.6,"iron","iron",cx=x,cy=-cy_+s*7,n=8) for x in (-112.6,-99.6) for s in (-1,1)]; lk=max(getattr(link,"geoms",[link]),key=lambda q:q.area); block(b,lk,-3,26,"brick","iron"); facade(b,lk,4,24,5,3.2,"iron",skip=unary_union([hall.buffer(.5),wingP.buffer(.5)])); band(b,lk,25.6,.8,.5,"brass"); b.done("hall"); solid.append(sbox(-114,cy_-8,-94,cy_+8))
b=B()
def along_wall(z,s0,s1,off,rad,mat): e=wingP.buffer(off).exterior; pipe(b,[(p.x,-p.y,z) for p in [e.interpolate((s0+(s1-s0)*i/70)*e.length) for i in range(71)]],rad,mat,flange=False)
for a in ((25.4,.02,.2,1.2,.5,"cop"),(24,.05,.17,1.1,.34,"brass"),(25.2,.3,.46,1.2,.5,"brass"),(12,.5,.62,1.2,.4,"patina"),(25,.66,.84,1.2,.5,"cop"),(11.6,.86,.97,1.2,.4,"brass")): along_wall(*a)
for x,y,h,p in ((-160,-446,15,1),(-74,-474,17,0),(66,-392,17,1),(66,-292,15,0),(-28,-332,15,1),(-138,-300,15,0),(-156,-206,14,1),(-6,-182,14,0),(-104,-182,14,0)): stack(b,x,-y,ZT+2,h,1.5,mat="cop2" if p else "ironl"); puff(PF,x,-y,ZT+3+h,.55) if p else None
for x,y,rr in ((-142,-474,4),(30,-404,4),(-60,-300,3.9),(-84,-182,3.8),(36,-262,3.8),(8,-222,3.6)): z=ZT+4.6; b.cyl(rr,z-3,z+3.6,"cop","iron",cx=x,cy=-y,n=20); b.dome(rr,z+3.6,2.2,"brass",cx=x,cy=-y,n=20,k=5); [ring(b,x,-y,z+k*2.4,rr+.1,.22,"iron",n=20,m=5) for k in (0,1)]
for x,y,z,rr,mt,n_,t_ in ((-144,465,18.6,6,"gears",16,0),(-135,465,13,3.8,"brass",12,.2),(-54,291,17.4,5.4,"cop",16,0),(-45.6,291,12.8,3.4,"gears",11,.15),(-122,173,17,6,"gears",16,0),(-112.6,173,12.6,3.8,"brass",12,.1),(-131,173,20.6,3.2,"ironl",10,0),(-16,173,17,4.6,"cop",14,.1),(44,253,17,5,"gears",16,0),(51.6,253,13,3.2,"brass",11,.1)): gear(b,x,y,z,rr,mt,n_,.8,turn=t_)
for x,y in ((-38.9,-459),(-138,-311.4),(-74,-311.4),(54.6,-282),(19.2,-204),(-58,-193.2),(-171.4,-402)): elevator(b,x,-y,zat(x,y),ZT+4); solid.append(Point(x,y).buffer(3))
b.box(9,8,4.4,5,"iron","glassb",cx=-174,cy=396.5); b.rim(b.rect(9,8,-174,396.5),5,.7,.5,"brass"); [b.cyl(.3,0,4.4,"iron",cx=-177.8,cy=y,n=6) for y in (393,400)]; solid.append(sbox(-179,-401,-168,-392))
TRUSS=[((-107,-252),(-72,-262),4.4,8.2),((-20,-382),(12,-368),10,8),((-20,-237),(-18,-215),7.4,4.6),((46,-240),(46,-215),7.4,4.6),((-66,-211),(-27,-203),2,5)]
for p,q_,za,zb in TRUSS: truss(b,p,q_,za,3.6,z2=zb)
crane(b,-94,232,0); solid.append(sbox(-97,-235,-91,-229)); engine(b,-136,218.6,0,0); solid.append(sbox(-145,-222,-127,-215)); [b.box(1.8,1.8,0,1.7,"timb2","brass",cx=x,cy=-y) or solid.append(Point(x,y).buffer(1.6)) for x,y in ((-86,-229),(-84,-226.6),(-87.4,-225.8),(-107,-286),(-105,-283.6))]
wheel(b,-30,226.4,1.6,6.6,3); b.done("machinery"); PF.done("puffs").pass_index=1
b=B(); FL=B()
def fall(x,y,w,z0,z1,d=2.4):
    n=9
    for i in range(n):
        f=lambda t:(-y-d*min(1,t*1.6)**.7,z1+(z0-z1)*t**1.5); (ya,za),(yb,zb)=f(i/n),f((i+1)/n); kk=int(w/1.1)
        for k in range(kk): u=x-w/2+k*w/kk; v=u+w/kk; FL.face([(u,yb,zb),(v,yb,zb),(v,ya,za),(u,ya,za)],("fall","sprayw","puff")[(k*2+i//4)%3],True)
    for i in range(46): ball(FL,x+R.uniform(-w*.62,w*.62),-y-d-R.uniform(-.4,1.8),z0+R.uniform(0,.9),.7,.7,.5,"puff",6,4)
    bb=B(x,y); [bb.cyl(1.7,z1-3,z1+1.2,"cliff","cliff2",cx=s*(w/2+1.1),cy=1,n=6,r1=1) for s in (-1,1)]; bb.box(w,4,z1-.1,z1+.12,"pool","pool",cy=2); bb.done()
def bank(x,ya,yb): z=water.intersection(LineString([(x,ya),(x,yb)])); return z.bounds[1]
FALLS=[(-37,bank(-37,-372,-330)-1.6,8,WL,9.2),(30,bank(30,-250,-215)-1.6,9,WL,7.2),(-8,bank(-8,-250,-215)-1.6,7,WL,7.2)]
for a in FALLS: fall(*a)
STEPS=[(-64,-359.6,11,11,WL+1.1,0,0),(-116,-141.6,22,9,WL+1.6,0,0),(22,-157,13,10,0,4,0),(54,-157,13,10,0,4,0)]
for a in STEPS: stairs(b,*a)
None
rocks=[]
for p,h in PLAT:
    for e in [z.buffer(-.4).exterior for z in polys(p)]:
        for i in range(int(e.length/2.1)):
            q_=e.interpolate(i*2.1+R.uniform(-.8,.8)); s=R.uniform(1.1,2.4)
            if canal.buffer(.2).contains(q_) or wingP.buffer(1).contains(q_) or any(Point(x,y).distance(q_)<(wd/2+2.6) for x,y,wd in [(22,-155,13),(54,-155,13)]+[(f_[0],f_[1],f_[2]) for f_ in FALLS]): continue
            bb=B(q_.x,q_.y,R.uniform(0,90),zat(q_.x,q_.y)-1.6); bb.cyl(s,-2,s*.9+R.uniform(0,.8),"cliff" if i%3 else "cliff2","cliff2",n=6,r1=s*.62); bb.done(); rocks.append(q_.buffer(s))
e=max(polys(canal),key=lambda z:z.area).buffer(1.4).exterior
for i in range(int(e.length/2.6)):
    q_=e.interpolate(i*2.6+R.uniform(-1,1)); s=R.uniform(.9,1.9)
    if river.buffer(4).contains(q_) or lagoon.buffer(3).contains(q_) or quay.buffer(4).contains(q_) or water.buffer(.3).contains(q_) or any(sbox(x-wd/2-2,y-2,x+wd/2+2,y+rn+4).contains(q_) for x,y,wd,rn,*_z in STEPS): continue
    bb=B(q_.x,q_.y,R.uniform(0,90),WL-.4); bb.cyl(s,-1,s+1.2,"cliff" if i%3 else "cliff2","cliff2",n=6,r1=s*.6); bb.done()
b.done("stairs"); FL.done("falls").pass_index=1
# quay walls and the four boat stops: lobby, dockyard, pools, lagoon
b=B(); [block(b,water.buffer(2.2).difference(water).intersection(z),WL,.15,"brickd","stand") for z in (quay.buffer(5),sbox(-164,-146,-56,-122))]
def pier(poly,z,step=5,dk="timb2",post="iron"):
    block(b,poly,z-.7,z,post,dk); a,b_,c,d=poly.bounds; [b.cyl(.35,WL,z+.9,post,"brass" if post=="iron" else "deckw",cx=x,cy=-y,n=7) for x in np.arange(a+.4,c,step) for y in (b_+.3,d-.3)]
def bigstop(x,y,z,w,d,side=1,bays=5):
    """a proper boat landing: curved glass and copper roof on brass ribs, clock, benches, ropes for the line, lamps and a big sign"""
    zf=lambda u:z+4.2+2.1*max(0,math.sin(max(0,min(1,u))*3.1415))**.8; n=12
    for i in range(n):
        a,c=i/n,(i+1)/n; ya,yc=-y-d/2+d*a,-y-d/2+d*c
        for k in range(bays*2): xa,xc=x-w/2+w*k/(bays*2),x-w/2+w*(k+1)/(bays*2); b.face([(xa,ya,zf(a)),(xc,ya,zf(a)),(xc,yc,zf(c)),(xa,yc,zf(c))],"cop" if k in (0,bays*2-1) or i in (0,n-1) else "glassb",True)
    for k in range(bays+1):
        X=x-w/2+w*k/bays; tube(b,[(X,-y-d/2+d*i/12,zf(i/12)+.08) for i in range(13)],.2,"brass",5,False); [b.cyl(.2,z,z+4.3,"iron",cx=X,cy=-y+s*(d/2-.15),n=7) or b.cyl(.36,z,z+.7,"brass","brass",cx=X,cy=-y+s*(d/2-.15),n=8) for s in (-1,1)]
    [stick(b,(x-w/2-.3,-y+s*d/2,z+4.25),(x+w/2+.3,-y+s*d/2,z+4.25),.26,"brass",6) for s in (-1,1)]; stick(b,(x-w/2-.3,-y,z+6.4),(x+w/2+.3,-y,z+6.4),.24,"iron",6)
    for k in range(bays): b.box(w/bays*.62,.7,z+.45,z+.72,"timb2","timb2",cx=x-w/2+w*(k+.5)/bays,cy=-y+d/2-1); b.box(w/bays*.62,.15,z+.72,z+1.4,"iron","iron",cx=x-w/2+w*(k+.5)/bays,cy=-y+d/2-.6)
    for r_ in range(2): [b.cyl(.09,z,z+1.05,"brass",cx=x-w*.36+k*w*.12,cy=-y-d*.1+r_*1.5,n=5) for k in range(7)]; stick(b,(x-w*.36,-y-d*.1+r_*1.5,z+1),(x+w*.36,-y-d*.1+r_*1.5,z+1),.06,"cop",4)
    b.cyl(.2,z,z+7.6,"iron",cx=x,cy=-y-d/2-.5,n=7); b.T=move(x,-y-d/2-.9,z+7.4,0,0,90); b.cyl(1.5,-.1,.25,"brass","white",n=24); b.box(.2,1.1,.25,.35,"iron",cy=.5); b.box(.8,.2,.25,.35,"iron",cx=.35); b.T=None; gear(b,x,-y-d/2-.5,z+7.4,2.1,"gears",16,.35)
    X=x+side*(w/2+2); b.cyl(.17,z,z+6.4,"iron",cx=X,cy=-y,n=6); b.T=move(X,-y-.3,z+7,0,0,90); b.cyl(1.7,-.1,.15,"brass","navy",n=24); b.box(1.8,.45,.15,.25,"white",cy=-.5); b.face([(-.05,-.15,.25),(.85,-.15,.25),(-.05,1.05,.25)],"white"); b.T=None
def quaylamps(poly,z,step=6):
    e=poly.buffer(-.5).exterior
    for k in range(int(e.length/step)): p=e.interpolate(k*step); b.cyl(.13,z,z+3.6,"iron",cx=p.x,cy=-p.y,n=5); b.cyl(.42,z+3.6,z+4.4,"lampw","brass",cx=p.x,cy=-p.y,n=8)
# only two stops now, both done properly: the lobby landing on the canal, and the grand dock on the lagoon
LL_=sbox(-76,-350,-51,-342.4); pier(LL_,WL+1.1); bigstop(-64,-347,WL+1.1,18,5.4,1,5); quaylamps(LL_,WL+1.1,9)
GD=unary_union([sbox(-124,-134,-108,-128.6),sbox(-120,-132,-112,-112),sbox(-138,-115,-94,-106)]); pier(GD,-2.4); bigstop(-116,-110.8,-2.4,30,6,1,7); quaylamps(GD,-2.4,8); [b.box(2.2,.9,-2.4,-1.5,"timb2","timb2",cx=x,cy=110) for x in (-134.6,-97.6)]
b.done("docks")
for a in ((-91,-272,92,1.15,"white","orange"),(-58,-338.6,-14,1.15,"white","teal"),(-58,-224,48,1.15,"white","red"),(-40.6,-158,92,1.3,"white","navy"),(6,-389,62,1.1,"white","red"),(-79,-107,2,1.4,"white","teal"),(-152,-107,178,1.3,"white","orange"),(96,-470,92,1,"white","red"),(99,-352,-86,1.15,"white","teal"),(100,-190,92,1,"white","navy"),(20,-104,184,1.2,"white","yellow"),(66,-231,4,.95,"white","green"),(-292,-95,8,1,"white","yellow"),(-226,-97,184,.95,"white","navy"),(-45,-75.6,2,1.3,"white","teal"),(-22,-75.6,178,1.3,"white","orange"),(56,-94,8,1.1,"white","navy")): boat(*a,z=WL)
# ───────── two real pools up on the terrace: a big cog and a long boiler pool, with slides into both
b=B(); z=7
def cog(cx,cy,rx,ry,n=14):
    o=[]
    for i in range(n):
        a=i/n*6.283; d=6.283/n
        for k,rr in ((-.32,.88),(-.22,1),(.22,1),(.32,.88)): o.append((cx+rx*rr*math.cos(a+k*d),cy+ry*rr*math.sin(a+k*d)))
    return PC(o).buffer(.7).buffer(-.7)
C1=cog(16,-304,22,19.6); C2=LineString([(27,-368),(43,-368)]).buffer(12.4)
for Q in (C1,C2):
    block(b,Q.buffer(1.5),z-1,z+.4,"brass","trim"); block(b,Q.buffer(.5),z+.4,z+.5,"brass","brass"); plate(b,Q,z+.52,"pools"); plate(b,Q.buffer(-2.4),z+.54,"poolm"); plate(b,Q.buffer(-5.4),z+.56,"poolb"); solid.append(Q.buffer(1.8))
plate(b,cog(16,-304,9.6,8.8,10).difference(Point(16,-304).buffer(5)).union(Point(16,-304).buffer(2.6)),z+.58,"poolm")   # a cog in the tiles at the bottom
[b.box(.16,2.2,z+.5,z+1.5,"white",cx=x,cy=-y) for x,y in ((-3.6,-309),(-2.4,-309),(35.6,-300),(36.8,-300),(51.6,-371),(52.8,-371))]
tx,ty=47,-333; b.cyl(3.4,z,z+13,"cop","iron",cx=tx,cy=-ty,n=20); [ring(b,tx,-ty,z+k,3.5,.25,"iron",n=20,m=5) for k in (2.4,6,9.6)]; b.cyl(4.2,z+13,z+13.5,"brass","timb2",cx=tx,cy=-ty,n=20); b.rim(b.circ(4.1,18,tx,-ty),z+13.5,.2,1,"brass"); b.dome(3.4,z+17,2,"patina",cx=tx,cy=-ty,n=18,k=5); [b.cyl(.2,z+13.5,z+17,"brass",cx=tx+3*math.cos(k*1.57),cy=-ty+3*math.sin(k*1.57),n=5) for k in range(4)]; solid.append(Point(tx,ty).buffer(5))
pipe(b,smooth3([(tx-1,-ty-3,z+13.6),(tx+2,-ty-8,z+12),(tx+7,-ty-14,z+10),(tx+5,-ty-22,z+7.6),(tx-2,-ty-25,z+5.4),(tx-8,-ty-26.6,z+2.6),(tx-13,-ty-28.6,z+.9)],5),1.2,"cop",flange=False); pipe(b,smooth3([(tx-1,-ty+3,z+13.6),(tx-6,-ty+5,z+12),(tx-12,-ty+3,z+10),(tx-19,-ty+6,z+8),(tx-20,-ty+13,z+5.4),(tx-15,-ty+20,z+2.8),(tx-10,-ty+23,z+.9)],5),1.2,"patina",flange=False)
b.box(11,6.6,z,z+4.2,"brick","iron",cx=0,cy=346); b.wins(b.rect(11,6.6,0,346),z+.5,z+3.6,1,2.4,"winw","brass",.7,.8); b.box(13,9,z+4.2,z+4.8,"cop","cop2",cx=0,cy=346); [b.cyl(.35,z,z+1,"iron","timb2",cx=-4.4+i*2.2,cy=340.4,n=8) for i in range(5)]; solid.append(sbox(-7,-351,7,-339))   # the pool bar
for x,y in ((-14,-318),(-13,-300)): b.cyl(3.4,z,z+1.5,"timb2","brass",cx=x,cy=-y,n=20); b.cyl(2.9,z+1.5,z+1.55,"brass","poolm",cx=x,cy=-y,n=20); solid.append(Point(x,y).buffer(3.8))
hs=prep(unary_union(solid+bedsI))
for Q in (C1,C2):
    e=Q.buffer(3.6).simplify(1).exterior
    for i in range(int(e.length/1.95)):
        p=e.interpolate(i*1.95)
        if not hs.intersects(p.buffer(1.1)) and i%8<6 and deckE.contains(p): b.box(.85,2.1,7.3,7.55,"white","white",cx=p.x,cy=-p.y); b.box(.85,.6,7.55,8.15,("cop2","teal")[i//8%2],cx=p.x,cy=-p.y+.85)
b.done("pools"); solid+=[C1.buffer(4.8),C2.buffer(4.8)]
def fnt(x,y,rr,z=0,gr=True): b=B(x,y,0,z); b.cyl(rr,0,1.1,"brickd" if gr else "lime","brass" if gr else "deckw",n=30); b.cyl(rr*.86,1.1,1.15,"brass","pool",n=30); gear(b,0,0,1.3,rr*.5,"gears",12,.8,flat=True) if gr else (b.cyl(rr*.3,1.1,2.2,"lime","poolm",n=20),b.cyl(rr*.1,2.2,3.4,"lime","deckw",n=10)); [tube(b,[((rr*.1+(rr*.6)*k/6)*math.cos(a),(rr*.1+(rr*.6)*k/6)*math.sin(a),2+2.6*math.sin(k/6*3.1416)) for k in range(7)],.12,"fall",4,False) for a in [i*.6283 for i in range(10)]]; b.done("fountain"); solid.append(Point(x,y).buffer(rr))
fnt(-122,-388,4.4); fnt(-96,-153,4); fnt(46,-184,4.4,4)
def turnshelter(x,y,w,rot,c=None): shelter(x,y,w,rot); solid.append(Point(x,y).buffer(2.4) if rot%180 else sbox(x-w/2,y-1.8,x+w/2,y+1.8))
for y in (-402,-385,-368): turnshelter(-146.6,y,10,90); solid.append(sbox(-148.6,y-5,-144.4,y+5))
bus(-140.6,-402,90,"teal"); bus(-140.6,-385,90,"cop2"); bus(-122+3,-470+3,90,"navy") if False else None
b=B(); b.box(16,1.4,0,1.4,"brickd","stand",cx=-140,cy=516.4); b.box(13,.7,1.4,5,"iron","brass",cx=-140,cy=516.4); b.box(12,.2,1.9,4.5,"cop",cx=-140,cy=515.9); gear(b,-140,515.8,3.2,2.6,"brass",12,.5); solid.append(sbox(-149,-518,-131,-514)); b.done("sign")
