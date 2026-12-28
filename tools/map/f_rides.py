# ═════════ the bank (Operation Vault Recovery), Project Phoenix, Firestarters, Kessler's
VQ=random.Random(77)
BANKC={"hst":"bst","hst2":"bst2","hst3":"bst3","green8":"brz","green7":"brz","trim":"bst3","wh":"bst3","whs":"bst3"}   # the bank wears the city's colors: sooty warm stone, dark bronze and slate
x0,y0,x1,y1=VLT; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; L=lambda X,Y:(X-(x0+x1)/2,y1-Y)
for Y0,Y1,H,mz in ((304,322,17,5),(350,371.4,18.6,6)):   # the two wings
    (u0,v1),(u1,v0)=L(x0+2,Y0),L(x1,Y1); p=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; b.prism(p,0,H,"hst","soot"); corn(b,p,H,1.0,.9,"hst3"); frus(b,u1-u0-1.4,v1-v0-1.4,H+.6,H+.6+mz,3.6,"as0","as0",(u0+u1)/2,(v0+v1)/2); b.hip(u1-u0-9,v1-v0-9,H+.6+mz,2.6,"as1",(u0+u1)/2,(v0+v1)/2,o=.3,th=.2,flat=0)
    [crchim(b,u,v1-4,H+2,9,VQ,f,"hst2") for u,f in ((u0+5,1),(u1-5,2))]
    if Y1>360: grandwall(b,u0+.8,u1-.8,v0,1.2,4,4.3,VQ,.6,3.5); [b.box(.9,.5,1.2,H-.4,"hst3","hst3",cx=u,cy=v0-.15) for u in np.linspace(u0+1.2,u1-1.2,9)]; b.box(u1-u0+.6,1.0,H-.6,H+.3,"hst3","hst3",cx=(u0+u1)/2,cy=v0-.4)
(u0,v1),(u1,v0)=L(x0+9,320),L(x1,352); b.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,17,"hst","soot"); xm=(u0+u1)/2+5; vault(b,15,v1-v0-6,17.1,5.2,"green7","hst2",xm,(v0+v1)/2,axis="y",n=12,over=.1); [tube(b,[(xm-7.8*math.cos(a),v0+3.4+(v1-v0-6.8)*q/7,17.1+5.4*math.sin(a)) for a in np.linspace(0,math.pi,13)],.2,"cobr",5,False) for q in range(8)]
# the round banking hall on the corner. The way in is on the street side, under the big letters, and the lower beam between the columns shows the wait
cx,cy=L(126.4,336.4); r=12.4; b.cyl(r+3.4,0,.3,"hst2","hst2",cx=cx,cy=cy,n=48); b.cyl(r+2.5,.3,.65,"hst2","hst3",cx=cx,cy=cy,n=48); b.cyl(r+1.6,.65,1.1,"hst2","hst3",cx=cx,cy=cy,n=48); b.cyl(r-1.1,0,19,"hst","soot",cx=cx,cy=cy,n=48)
for i in range(22):
    a=6.28318*i/22; ca,sa=math.cos(a),math.sin(a)
    if sa>.62 or ca>.5: continue
    col(b,cx+(r-.1)*ca,cy+(r-.1)*sa,1.1,16.6,.72,"hst3",12); a2=a+.1428; west=math.cos(a2)<-.80; b.T=move(cx+(r-1.06)*math.cos(a2),cy+(r-1.06)*math.sin(a2),0,math.degrees(a2)+90)
    if west: b.box(2.3,.3,1.1,6.6,"tb","tb",cy=-.1); b.box(1.8,.34,1.3,6.2,"wfire","wfire",cy=-.12)
    else: win(b,0,0,2.4,1.5,4.2,"wfire" if VQ.random()<.75 else "wdk","hst3",1)
    win(b,0,0,9.8,1.5,4.4,"wfire" if VQ.random()<.75 else "wdk","hst3",1); b.T=None
for z0_,z1_,q in ((16.6,17.1,.8),(17.1,19.3,1.0),(19.3,19.9,1.7)): b.cyl(r+q-.2,z0_,z1_,"hst3" if z1_<19 or z1_>19.5 else "tb","hst3",cx=cx,cy=cy,n=48)
for i in range(30): a=6.28318*i/30; b.box(.3,.3,19.9,21.1,"hst3","hst3",cx=cx+(r+.9)*math.cos(a),cy=cy+(r+.9)*math.sin(a))
ring(b,cx,cy,21.2,r+.9,.2,"hst3",n=44,m=5); b.cyl(r-2.2,19.8,23.6,"hst","hst3",cx=cx,cy=cy,n=40); [b.box(1.0,.3,20.8,23.0,"glow","glow",cx=cx+(r-2.15)*math.cos(a),cy=cy+(r-2.15)*math.sin(a)) for a in np.linspace(2.9,6.3,13)]
b.dome(r-1.8,23.6,9.4,"green8",cx=cx,cy=cy,n=40,k=10,ribs="cobr"); b.cyl(2.7,32.6,36,"gfire","cobr",cx=cx,cy=cy,n=10); flame(b,cx,cy,32.5,1.7,VQ); [stick(b,(cx+2.75*math.cos(a),cy+2.75*math.sin(a),32.6),(cx+2.75*math.cos(a),cy+2.75*math.sin(a),36),.18,"hst3",5) for a in np.arange(0,6.2,.628)]; b.dome(3.1,36,2.2,"cobr",cx=cx,cy=cy,n=18,k=5); stick(b,(cx,cy,38),(cx,cy,41.6),.14,"iron2",5)
CX,CY=126.4,336.4; ox,oy=(x0+x1)/2,y1; arcband(b,CX-ox,CY-oy,r+.75,6.9,8.9,112,232,"tb",.6); [arcband(b,CX-ox,CY-oy,r+.95,z,z+.2,111,233,"cobr",.9) for z in (6.75,8.85)]   # the lower beam
for a in (132,150,168): arcband(b,CX-ox,CY-oy,r+.86,7.25,8.55,a-6,a+6,"lblk",.3)
[ (b.box(.14,.14,.65,1.75,"cobr","cobr",cx=cx+R_*math.cos(a),cy=cy+R_*math.sin(a))) for R_ in (r+4.2,) for a in np.linspace(2.75,3.95,9)]
# the great round vault door, blown off and left standing on the front of the roof
vx,vy=L(133.7,371.4); b.T=move(vx,vy+1.6,25.0,0,0,84); R_=5.8; b.cyl(R_+1.0,-1.6,-.6,"hst3","hst3",n=40); b.cyl(R_,-1.1,0,"steelg","steelg",n=40); ring(b,0,0,.05,R_-.5,.34,"cobr",n=40,m=6); b.cyl(R_*.62,0,.5,"pdk","pdk",n=32); ring(b,0,0,.6,R_*.6,.16,"cobr",n=32,m=5); [b.cyl(.42,0,.7,"cobr","cobr",cx=R_*.79*math.cos(a),cy=R_*.79*math.sin(a),n=10) for a in np.arange(0,6.28,.5236)]; [stick(b,(0,0,1.2),(2.5*math.cos(a),2.5*math.sin(a),1.2),.2,"cobr",6) for a in np.arange(.2,6.4,1.0472)]; ring(b,0,0,1.2,2.5,.22,"cobr",n=26,m=6); b.cyl(.7,.4,1.7,"pdk","cobr",n=14); b.T=None
b.names=[BANKC.get(q,q) for q in b.names]; b.names=["as0" if q=="whroof" else q for q in b.names]; b.done("bank"); solid.append(sbox(x0+1.6,304,x1,371.8)); solid.append(Point(126.4,336.4).buffer(15.2))
arctext("OPERATION VAULT RECOVERY",CX,CY,r+1.0,17.45,1.5,171,"glow2","cinzel",.2); arctext("WAIT TIME",CX,CY,r+1.0,7.5,.78,150,"orl",None,.1)
showbox(*VSH,15.5,"ab1","mroof","apD",True,4,VQ)   # where the ride really is
# ── Project Phoenix: a round glass and copper hall set into the corner of the small square, a wing that turns, then the ride building straight on the grid
x0,y0,r=PDR; b=B(x0,y0); H=11; b.cyl(r+.5,0,1.1,"apD","apD",n=44); b.cyl(r,1.1,H,"ab0","apD",n=44); b.cyl(r+.5,H,H+.7,"apD","apD",n=44); b.cyl(r+.15,H+.7,H+2.0,"cobr","cobr",n=44)
for i in range(26):
    a=6.28318*i/26; pa=(-math.degrees(a))%360   # pa: the same angle the way the plan counts it
    if math.sin(a)>.35: continue
    if abs(pa-150)<34: continue
    b.T=move(r*math.cos(a),r*math.sin(a),0,math.degrees(a)+90); win(b,0,-.06,2.0,1.9,6.4,"wfire" if VQ.random()<.65 else "wdk","apD",1); b.T=None; a+=.1208; b.T=move(r*math.cos(a),r*math.sin(a),0,math.degrees(a)+90); b.box(.8,.5,1.1,H,"ab1","apD",cy=-.15); b.T=None
T_=move(r*math.cos(math.radians(-150)),r*math.sin(math.radians(-150)),0,-60)   # the front doors, turned to the square
b.T=T_; b.box(13.4,3.4,0,12.6,"ab1","apD",cy=.6); P_=[(-4.6*math.cos(t),-1.18,5.6+4.8*math.sin(t)) for t in np.linspace(0,math.pi,17)]; b.face(P_+[(4.6,-1.18,.3),(-4.6,-1.18,.3)],"wfire"); tube(b,[(x,y-.1,z) for x,y,z in P_],.5,"cobr",6,False); [stick(b,(0,-1.3,5.6),(-4.6*math.cos(t),-1.3,5.6+4.8*math.sin(t)),.14,"iron2",5) for t in np.linspace(0,math.pi,9)]; [b.box(.18,.2,.3,5.6,"iron2","iron2",cx=q,cy=-1.3) for q in (-3,-1.5,0,1.5,3)]; [(b.box(1.4,1.4,0,12.6,"bst3","bst3",cx=s*6.4,cy=-1.3),brazier(b,s*6.4,-1.3,12.8,1.2,False)) for s in (-1,1)]; b.box(14.8,.5,10.7,12.9,"tb","tb",cy=-1.7); [b.box(15.1,.6,z,z+.18,"cobr","cobr",cy=-1.7) for z in (10.6,12.85)]; b.T=None
N=24; hh=10.6; dr_=r-.4   # the dome, orange inside
for i in range(N):
    a0,a1=6.28318*i/N,6.28318*(i+1)/N
    for k in range(7): e0,e1=k/8*1.5708,(k+1)/8*1.5708; q=lambda a,e:(dr_*math.cos(e)*math.cos(a),dr_*math.cos(e)*math.sin(a),H+2+hh*math.sin(e)); b.face([q(a0,e0),q(a1,e0),q(a1,e1),q(a0,e1)],"cobr" if k in(2,6) else "wfire" if k<2 and VQ.random()<.75 else "whglass" if VQ.random()<.45 else "wdk" if VQ.random()<.5 else "wfire",True)
    tube(b,[((dr_+.1)*math.cos(e)*math.cos(a0),(dr_+.1)*math.cos(e)*math.sin(a0),H+2+(hh+.1)*math.sin(e)) for e in np.linspace(0,1.38,10)],.2,"cobr",5,False)
[ring(b,0,0,H+2+hh*math.sin(e),dr_*math.cos(e)+.1,.17,"iron2",n=44,m=5) for e in (.39,.785,1.17)]; b.cyl(3.6,H+11.4,H+14,"iron2","cobr",n=24); ring(b,0,0,H+14,3.7,.28,"cobr",n=28,m=6)
_o=open("old8/f_rides.py").read(); exec(_o[_o.index("def phoenix("):_o.index("phoenix(b,dx,dy")]); phoenix(b,0,0,H+13.8,1.22); [flame(b,u,v,H+14,1.05) for u,v in ((-2.1,-1.5),(2.1,-1.5),(0,-2.7))]
b.done("phoenixhall"); solid.append(Point(x0,y0).buffer(r+1.4)); a=math.radians(150); tx,ty=x0+(r+2.05)*math.cos(a),y0+(r+2.05)*math.sin(a); sgn("PROJECT PHOENIX",tx,ty,11.15,1.25,-60)
b=B()   # the turning wing: it leaves the round hall at an angle and ends square against the ride building
W1=[(165,-236.4),(181,-199),(181,-244),(168,-256.4)]; b.prism(W1[::-1],0,12,"ab0","as1"); b.rim(W1[::-1],12,.7,1.0,"apD"); [stick(b,(W1[0][0]+(W1[3][0]-W1[0][0])*t,W1[0][1]+(W1[3][1]-W1[0][1])*t,12.3),(W1[1][0]+(W1[2][0]-W1[1][0])*t,W1[1][1]+(W1[2][1]-W1[1][1])*t,12.3),.16,"iron2",4) for t in np.linspace(.12,.88,7)]
u0,u1=Vector((168,-256.4,0)),Vector((181,-244,0)); L_=(u1-u0).length; ya=math.degrees(math.atan2((u1-u0).y,(u1-u0).x)); b.T=move(u0.x,u0.y,0,ya); [win(b,L_*(q+.5)/5,-.05,2.4,2.0,5.4,"wfire" if q%2 else "wdk","apD",1) for q in range(5)]; b.box(L_,.4,8.6,9.1,"apD","apD",cx=L_/2); b.T=None; b.names=["beam" if q=="trim" else q for q in b.names]; b.done("turnwing"); solid.append(PC([(165,236),(181,199),(181,246),(168,258)]))
showbox(*PHX,14.5,"ab0","mroof","apD",True,4,VQ)
# ── Firestarters
fx,fy,fa,fb=FTE; b=B(fx,fy); CQ_=random.Random(80)
# an old arena: two tiers of brick arches all the way around, and a third and fourth still standing on the left, where the wall didn't come down
E_=lambda q,t:(fa*q*math.cos(math.radians(t)),-fb*q*math.sin(math.radians(t))); NB=52; TZ=(0.8,7.0,13.0,18.8,24.4)
def tops(t):
    t%=360
    if 104<=t<=214: return 24.4
    if 92<=t<104 or 214<t<=244: return 18.8
    return 13.0
def nrm(t): nx,ny=math.cos(math.radians(t))/fa,math.sin(math.radians(t))/fb; l=math.hypot(nx,ny); return nx/l,ny/l
GT=40   # the way in: turned to the main street, right inside the gate from Ignition Labs
for i in range(NB):
    t0,t1=360*i/NB,360*(i+1)/NB; tm=(t0+t1)/2; H_=tops(tm); q=[E_(1,t0),E_(1,t1),E_(.93,t1),E_(.93,t0)][::-1]; b.prism(q,0,H_,"ab5" if H_<14 else "ab7","bst2")
    nx,ny=nrm(tm); bw=math.dist(E_(1,t0),E_(1,t1))
    if ny>-.35 and not abs((tm-GT+180)%360-180)<15:
        x_,y_=E_(1,tm); b.T=move(x_,y_,0,math.degrees(math.atan2(nx,ny)))
        for k in range(4):
            if TZ[k+1]>H_+.1: break
            z0,z1=TZ[k],TZ[k+1]; hh=z1-z0
            if k<3:   # an arch with light stone around it
                r_=bw*.30; za=z0+hh*.52; P_=[(-r_*math.cos(a),-.10,za+r_*math.sin(a)) for a in np.linspace(0,math.pi,11)]; u=CQ_.random(); b.face(P_+[(r_,-.10,z0+.5),(-r_,-.10,z0+.5)],"glow" if u<.20 else "wfire" if u<.42 else "coal"); tube(b,[(x*1.10,y-.06,z+.08) for x,y,z in P_],.24,"bst3",5,False); b.box(bw,.5,z0+.1,z0+.55,"bst2","bst3",cy=-.12)
            else: b.box(1.0,.2,z0+2.0,z0+3.2,"coal","bst3",cy=-.06); [b.box(.3,.5,z1-1.3,z1-.8,"bst3","bst3",cx=v,cy=-.2) for v in (-bw*.3,0,bw*.3)]
            b.box(.72,.62,z0,z1,"bst3" if k!=1 else "bst","bst3",cx=-bw/2,cy=-.18); b.box(bw+.3,.8,z1-.55,z1-.1,"bst3","bst3",cy=-.22)
        b.T=None
    if abs(tops(t1+.1)-H_)>1:   # the torn edge, stepping down in brick
        lo,hi=sorted((tops(t1+.1),H_)); up=tops(t1+.1)>H_
        for j in range(4): d_=(j+.5)*2.6/4; tt=t1-(d_ if up else -d_); f_=1-(j+.5)/4*(1) ; h_=lo+(hi-lo)*(1-(j+.6)/4.2)+CQ_.uniform(-.5,.5); x_,y_=E_(.965,tt); n2=nrm(tt); b.T=move(x_,y_,0,math.degrees(math.atan2(*n2))); b.box(.95,2.0,lo-.2,h_,"ab2" if j%2 else "ab0","soot"); b.T=None
for t in range(0,360,3):   # the inside of the tall wall, scorched, seen over the roof
    if tops(t+1.5)>14: q=[E_(.932,t),E_(.932,t+3)]; b.face([(*q[0],13),(*q[1],13),(*q[1],tops(t+1.5)-.2),(*q[0],tops(t+1.5)-.2)],"soot")
[ (lambda p,z:brazier(b,p[0],p[1],z,.85,False))(E_(.965,t),tops(t)) for t in (112,128,144,160,176,192,206,222,238,262,60,75,-10,8,-30,-60) if not abs(t-GT)<16]
# the slate roof, copper seams, and the furnace that runs the whole show
rz=lambda q:13.1+8.6*(.93-q)/.60; NR=60
for i in range(NR):
    a0,a1=360*i/NR,360*(i+1)/NR
    for q0,q1,m in ((.93,.72,"as0"),(.72,.52,"as1" if i%2 else "as0"),(.52,.33,"as0")): p=[E_(q0,a0),E_(q0,a1),E_(q1,a1),E_(q1,a0)]; b.face([(*p[0],rz(q0)),(*p[1],rz(q0)),(*p[2],rz(q1)),(*p[3],rz(q1))][::-1],m)
    if i%4==0: tube(b,[(*E_(.92,a0),rz(.92)+.1),(*E_(.34,a0),rz(.34)+.1)],.2,"cobr",5)
b.face([(*E_(.34,t),rz(.34)-.05) for t in range(0,360,8)][::-1],"iron2")
_f=_o[_o.index("zf=rz(.42); "):_o.index("for k in range(3): z0_=3.0+3.1*k")]; rz0=rz; b.T=move(0,0,0,0,0,0,1.0); zf_=rz(.36); exec(_f.replace("zf=rz(.42)","zf=zf_")); b.T=None
[ftank(b,*E_(.66,t),rz(.70),1.7,6.4,n=14,fl=1) for t in (18,70,112,150)]
[gpipe(b,[(*E_(1.035,t),13.5) for t in np.linspace(a,c,9)],.30,2.2) for a,c in ((-36,20),(60,90))]; [gpipe(b,[(*E_(1.03,t),7.0) for t in np.linspace(a,c,12)],.26,2.2) for a,c in ((-30,18),(62,150))]
# the front doors: three tall arches, the name over them, a fire bowl on each side
nx,ny=nrm(GT); ya=math.degrees(math.atan2(nx,ny)); x_,y_=E_(1,GT); b.T=move(x_,y_,0,ya); b.box(17.4,5.0,0,15.4,"bst","bst3",cy=.4); b.box(18.2,5.6,0,.9,"bst2","bst3",cy=.3); b.box(18.2,5.8,14.9,15.6,"bst3","soot",cy=.4)
for u in (-5.4,0,5.4): r_=2.1; za=5.6; P_=[(u-r_*math.cos(a),-2.2,za+r_*math.sin(a)) for a in np.linspace(0,math.pi,13)]; b.face(P_+[(u+r_,-2.2,.3),(u-r_,-2.2,.3)],"wfire"); tube(b,[(x,y-.08,z) for x,y,z in P_],.34,"bst3",6,False); [b.box(.16,.14,.3,za,"tb","tb",cx=u+q,cy=-2.3) for q in (-1,0,1)]
[b.box(1.0,.8,.9,9.4,"bst3","bst3",cx=u,cy=-2.2) for u in (-8.1,-2.7,2.7,8.1)]; b.box(17.8,.9,9.2,9.9,"bst3","bst3",cy=-2.3); b.box(16.6,.5,10.3,13.6,"tb","tb",cy=-2.4); [b.box(17.0,.62,z,z+.2,"cobr","cobr",cy=-2.4) for z in (10.1,13.5)]; [ball(b,u,-2.72,z,.17,.17,.17,"flW",6,4) for u in np.linspace(-8.2,8.2,20) for z in (10.2,13.6)]; [brazier(b,s*7.6,.4,15.5,1.5,False) for s in (-1,1)]; b.box(11.6,3.2,8.0,8.5,"iron2","brz",cy=-3.8); [stick(b,(s*5.4,-5.2,0),(s*5.4,-5.2,8),.16,"iron2",6) for s in (-1,1)]; b.T=None
b.names=["beam" if q=="trim" else q for q in b.names]; b.done("firestarters"); ar=math.radians(ya); sgn("FIRESTARTERS",fx+x_+2.72*math.sin(ar),fy-y_+2.72*math.cos(ar),11.05,1.9,ya); solid.append(ell(fx,fy,fa+1.6,fb+1.6)); solid.append(Point(fx+x_+1.5*math.sin(ar),fy-y_+1.5*math.cos(ar)).buffer(7))
# ── Kessler's Rotisserie Hall: the old station hall. Its front, with the clock towers and the big arched window, looks straight at the Eternal Furnace
x0,y0,x1,y1=KES; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; b.prism(b.rect(w,d,0,d/2),0,9,"ab2","soot"); b.box(w+.6,.6,0,1.2,"apD","apD"); b.box(w+.6,.6,8.3,9.1,"apD","apD")
for k in range(9):   # the long side
    u=-w/2+w*(k+.5)/9; P_=[(u-1.8*math.cos(t),-.1,5.0+1.8*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(u+1.8,-.1,1.6),(u-1.8,-.1,1.6)]; b.face(P_,"wfire" if k%3 else "wdk"); tube(b,P_[:13],.26,"apD",5,False)
    with Fine(b): [b.box(.13,.1,1.6,6.4,"tb","tb",cx=u+q,cy=-.2) for q in (-.6,.6)]; b.box(3.6,.1,3.6,3.76,"tb","tb",cx=u,cy=-.2)
    b.box(.9,.5,0,8.6,"ab1","apD",cx=u-w/18,cy=-.1)
rv=(d-3)/2; cyv=d/2; Zv=lambda a:9.2+10.4*math.sin(a); Yv=lambda a:cyv-rv*math.cos(a); nk=15
for q in range(24):
    xa,xb=-w/2+1+(w-3)*q/24,-w/2+1+(w-3)*(q+1)/24
    for k in range(nk): a0,a1=math.pi*k/nk,math.pi*(k+1)/nk; r_=VQ.random(); m="wfire" if r_<(.55 if q>16 and k<10 else .12) else "wdk" if r_<.40 else "whglass"; b.face([(xa,Yv(a0),Zv(a0)),(xb,Yv(a0),Zv(a0)),(xb,Yv(a1),Zv(a1)),(xa,Yv(a1),Zv(a1))],m if k<nk-3 else "brz")
    if q%2==0 or q==23: tube(b,[(xa,Yv(a)-.02,Zv(a)+.06) for a in np.linspace(0,math.pi,17)],.24,"iron2",5,False)
[stick(b,(-w/2+1,Yv(a),Zv(a)+.1),(w/2-2,Yv(a),Zv(a)+.1),.13,"iron2",4) for a in np.linspace(.21,2.93,8)]; b.box(w-6,2.6,18.8,21.2,"iron2","brz",cy=cyv); [b.box(2.0,.2,19.3,20.8,"wfire","wfire",cx=u,cy=cyv-1.35) for u in np.linspace(-w/2+5,w/2-5,12)]
b.T=move(w/2,cyv,0,90); P_=[(-(rv+.4)*math.cos(t),-.3,9.2+10.9*math.sin(t)) for t in np.linspace(0,math.pi,25)]; b.face(P_,"wfire"); tube(b,P_,.6,"cobr",7,False); [stick(b,(0,-.5,9.2),(-(rv)*math.cos(t),-.5,9.2+10.6*math.sin(t)),.18,"iron2",5) for t in np.linspace(.26,2.88,9)]   # the great arched window on the front
for s in (-1,1): b.box(5.2,5.2,0,18.4,"ab0","apD",cx=s*(d/2-2.2),cy=1.4); b.box(5.8,5.8,17.4,18.2,"apD","apD",cx=s*(d/2-2.2),cy=1.4); frus(b,5.6,5.6,18.4,24.8,2.5,"brz","iron2",s*(d/2-2.2),1.4); b.cyl(1.6,13.0,13.3,"flW","flW",cx=s*(d/2-2.2),cy=-1.3,n=4) if False else None
b.box(15,.5,0,6,"tb","tb",cy=-.3); b.box(13.6,.6,.3,5.4,"wfire","wfire",cy=-.3); [b.box(.3,.8,0,6,"iron2","iron2",cx=q,cy=-.4) for q in np.linspace(-7,7,7)]; b.awning((-9.4,-.7),(9.4,-.7),7.4,3.0,.9,"tr","aw1"); b.box(20,.5,8.0,10.2,"tb","tb",cy=-1.2); [b.box(20.4,.6,z,z+.18,"cobr","cobr",cy=-1.2) for z in (7.9,10.15)]; b.T=None
T1=move(w/2-2.2+.6,.0,0,0); [ (ring(b,w/2-1.4,-.62,14.6,1.5,.2,"cobr",axis="y",n=20,m=5),b.face([(w/2-1.4+1.4*math.cos(a),-.64,14.6+1.4*math.sin(a)) for a in np.linspace(0,6.28,19)[:-1]],"flW"),stick(b,(w/2-1.4,-.75,14.6),(w/2-1.4,-.75,15.7),.09,"tb",4),stick(b,(w/2-1.4,-.75,14.6),(w/2-.6,-.75,14.2),.09,"tb",4))]
[crchim(b,u,d-2.6,9,15,VQ,2,"ab5") for u in (-16,-4,8)]; b.names=["beam" if q=="trim" else q for q in b.names]; b.done("kessler"); sgn("KESSLER’S",x1+1.5,(y0+y1)/2,8.4,1.4,90); board((x0+x1)/2-2,y1-.3,22,"KESSLER’S ROTISSERIE HALL",9.2,1.05); solid.append(sbox(x0-.6,y0-.6,x1+3.6,y1+1.0))
