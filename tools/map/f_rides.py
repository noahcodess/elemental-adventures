# ═════════ the bank (Operation Vault Recovery), Project Phoenix, Firestarters, Kessler's
VQ=random.Random(77)
x0,y0,x1,y1=VLT; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; L=lambda X,Y:(X-(x0+x1)/2,y1-Y)
def stonewall(b,x0,x1,y,z0,fl,fh,Q): grandwall(b,x0,x1,y,z0,fl,fh,Q,.55,3.6)
for Y0,Y1,H,mz in ((304,322,17,5),(350,397,18.6,6)):   # the bank's two wings
    (u0,v1),(u1,v0)=L(x0+2,Y0),L(x1,Y1); p=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; b.prism(p,0,H,"hst","soot"); corn(b,p,H,1.0,.9,"hst3"); frus(b,u1-u0-1.4,v1-v0-1.4,H+.6,H+.6+mz,4.0,"green8","as0",(u0+u1)/2,(v0+v1)/2); b.hip(u1-u0-10,v1-v0-10,H+.6+mz,3.2,"as0",(u0+u1)/2,(v0+v1)/2,o=.3,th=.2,flat=0); [dormer(b,u,v0+1.1,H+1.0,VQ,2.2) for u in np.linspace(u0+3.4,u1-3.4,6) if Y1>390 and abs(u-(u0+u1)/2)>8]; [crchim(b,u,v1-4,H+2,9,VQ,f,"hst2") for u,f in ((u0+5,1),(u1-5,2))]
    if Y1>390: [b.box(3.2,3.2,H+5,H+10,"hst","hst3",cx=(u0+u1)/2+s*9,cy=(v0+v1)/2+4) or ftank(b,(u0+u1)/2+s*9,(v0+v1)/2+4,H+10,1.5,6,n=12,fl=1) for s in (-1,1)]
    if Y1>390: grandwall(b,u0+.8,u1-.8,v0,1.2,4,4.3,VQ,.6,3.5); [col(b,u,v0-.7,1.2,H-.4,.6,"hst3") for u in np.linspace(u0+1.2,u1-1.2,10)]; b.box(u1-u0+1,1.8,0,1.2,"hst3","hst3",cx=(u0+u1)/2,cy=v0-.7); b.box(u1-u0+.6,1.4,H-.6,H+.3,"hst3","hst3",cx=(u0+u1)/2,cy=v0-.6)
(u0,v1),(u1,v0)=L(x0+9,320),L(x1,352); b.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,17,"hst","soot"); vault(b,15,26,17.1,5.2,"green7","hst2",(u0+u1)/2+5,(v0+v1)/2,axis="y",n=12,over=.1)
xm=(u0+u1)/2+5; [tube(b,[(xm-7.8*math.cos(a),v0+26*q/7+3,17.1+5.4*math.sin(a)) for a in np.linspace(0,math.pi,13)],.2,"cobr",5,False) for q in range(8)]
(xm,ym),(_,yn)=L(133.7,366),L(0,384); b.box(9.6,17,20,26.6,"hst","hst3",cx=xm,cy=(ym+yn)/2+2.6); b.gable(9.8,17,26.6,3.4,"wfire","hst",xm,(ym+yn)/2+2.6,axis="y",o=.4,th=.24)
for q in range(8): yy=(ym+yn)/2+2.6-8+16*q/7; [stick(b,(xm+s*5.2,yy,26.8),(xm,yy,30.4),.17,"hst3",5) for s in (-1,1)]
[win(b,xm+u,(ym+yn)/2-5.95,22,1.5,3.0,"wfire","hst3",1) for u in (-2.8,0,2.8)]
# the round banking hall on the corner: tall columns, a copper dome with the fire showing through
cx,cy=L(126.4,336.4); r=12.4; b.cyl(r+1.8,0,.5,"hst2","hst3",cx=cx,cy=cy,n=40); b.cyl(r+1.1,.5,1.1,"hst2","hst3",cx=cx,cy=cy,n=40); b.cyl(r-1.1,0,19,"hst","soot",cx=cx,cy=cy,n=40)
for i in range(22):
    a=6.28318*i/22; ca,sa=math.cos(a),math.sin(a)
    if sa>.55: continue
    col(b,cx+(r-.1)*ca,cy+(r-.1)*sa,1.1,16.6,.68,"hst3",12); a2=a+.1428; b.T=move(cx+(r-1.06)*math.cos(a2),cy+(r-1.06)*math.sin(a2),0,math.degrees(a2)+90); [win(b,0,0,z,1.5,h,"wfire" if VQ.random()<.75 else "wdk","hst3",1) for z,h in ((2.4,4.2),(9.2,5.0))]; b.T=None
for z0_,z1_,q in ((16.6,17.6,.8),(17.6,18.6,1.3),(18.6,19.1,1.7)): b.cyl(r+q-.2,z0_,z1_,"hst3","hst3",cx=cx,cy=cy,n=40)
for i in range(26): a=6.28318*i/26; b.box(.3,.3,19.1,20.4,"hst3","hst3",cx=cx+(r+.9)*math.cos(a),cy=cy+(r+.9)*math.sin(a))
ring(b,cx,cy,20.5,r+.9,.2,"hst3",n=40,m=5); b.cyl(r-2.2,19,23,"hst","hst3",cx=cx,cy=cy,n=36); [b.box(1.0,.3,20,22.4,"glow","glow",cx=cx+(r-2.15)*math.cos(a),cy=cy+(r-2.15)*math.sin(a)) for a in np.linspace(3.3,6.12,9)]
b.dome(r-1.8,23,9.4,"green8",cx=cx,cy=cy,n=36,k=10,ribs="cobr"); b.cyl(2.7,32,35.4,"gfire","cobr",cx=cx,cy=cy,n=10); flame(b,cx,cy,31.9,1.7,VQ); [stick(b,(cx+2.75*math.cos(a),cy+2.75*math.sin(a),32),(cx+2.75*math.cos(a),cy+2.75*math.sin(a),35.4),.18,"hst3",5) for a in np.arange(0,6.2,.628)]; b.dome(3.1,35.4,2.2,"cobr",cx=cx,cy=cy,n=18,k=5); stick(b,(cx,cy,37.4),(cx,cy,41),.14,"iron2",5)
crack(b,[(L(140,397)[0],L(140,397)[1]-.2,17.4),(L(138.4,397)[0],L(0,397)[1]-.2,13.6),(L(140.6,397)[0],L(0,397)[1]-.2,10.2),(L(139,397)[0],L(0,397)[1]-.2,6.4)],.4)
# the great round vault door, blown off and left leaning on the bank
vx,vy=L(133.7,397); b.T=move(vx,vy+1.6,25.4,0,0,84); R_=6.6; b.cyl(R_+1.0,-1.6,-.6,"hst3","hst3",n=40); b.cyl(R_,-1.1,0,"steelg","steelg",n=40); ring(b,0,0,.05,R_-.5,.34,"cobr",n=40,m=6); b.cyl(R_*.62,0,.5,"pdk","pdk",n=32); ring(b,0,0,.6,R_*.6,.16,"cobr",n=32,m=5); [b.cyl(.42,0,.7,"cobr","cobr",cx=R_*.79*math.cos(a),cy=R_*.79*math.sin(a),n=10) for a in np.arange(0,6.28,.5236)]; [stick(b,(0,0,1.2),(2.7*math.cos(a),2.7*math.sin(a),1.2),.2,"cobr",6) for a in np.arange(.2,6.4,1.0472)]; ring(b,0,0,1.2,2.7,.22,"cobr",n=26,m=6); b.cyl(.7,.4,1.7,"pdk","cobr",n=14); b.T=None
b.names=["hst3" if q in("trim","wh","whs") else "as0" if q=="whroof" else q for q in b.names]; b.done("bank"); solid.append(sbox(x0,304,x1,397)); solid.append(Point(126.4,336.4).buffer(12)); board(133.6,398.6,30,"OPERATION VAULT RECOVERY",15.6,1.42,k=1.7)
# the ride building behind the bank: brick halls, and one that has fallen in
x0,y0,x1,y1=VSH; b=B(); cr=(208,352,20)
b.prism([(153,-396),(260,-396),(260,-308),(153,-308)],0,8.6,"ab1","soot")
for (ya,xa,xb,H_) in ((321,153,206,(12,18)),(321,232,261,(12,18)),(336,153,180,(12,17)),(336.6,206,261,(11,14)),(351.5,153,176,(12,18)),(351.5,244,261,(12,18)),(367,153,176,(12,18)),(367,244,261,(12,18)),(382,153,186,(12,18)),(382,214,261,(12,18)),(397.4,153,261,(13,20))): row((xa,ya),(xb,ya),VQ,(13.6,14.6),H_,(5.6,9.6),True,0,False)
def hall_(x0_,y0_,x1_,y1_,H,rf,wl):   # a foundry hall with a round iron roof between the houses
    w,d=x1_-x0_,y1_-y0_; cx,cy=(x0_+x1_)/2,-(y0_+y1_)/2; b.prism([(x0_,-y1_),(x1_,-y1_),(x1_,-y0_),(x0_,-y0_)],0,H,wl,"soot"); vault(b,w-.6,d-.6,H+.1,6.2,rf,wl,cx,cy,axis="x",n=14,over=.3); [tube(b,[(u,cy-(d/2+.05)*math.cos(a),H+6.35*math.sin(a)) for a in np.linspace(0,math.pi,13)],.17,"cobr",5,False) for u in np.linspace(x0_+.6,x1_-.6,max(4,int(w/3)))]; b.box(w*.72,2.0,H+5.6,H+7.7,"iron2","as0",cx=cx,cy=cy); [b.box(1.5,.2,H+6.0,H+7.3,"wfire","wfire",cx=u,cy=cy-1.06) for u in np.linspace(cx-w*.31,cx+w*.31,max(4,int(w/3.4)))]; [win(b,u,-y1_-.05,H-4.4,2.4,3.2,"wfire","apD",1) for u in np.linspace(x0_+2.4,x1_-2.4,max(3,int(w/4)))]
hall_(207,309,231,322,13,"green8","ab0"); hall_(187,370,213,383,13,"as0","ab2")
xc,yc,rc=cr[0],-cr[1]+1,cr[2]   # the crater: broken roof, glowing coals, bent beams
n=30; o_=[(xc+rc*VQ.uniform(.82,1.1)*1.12*math.cos(6.283*i/n),yc+rc*VQ.uniform(.8,1.06)*.66*math.sin(6.283*i/n)) for i in range(n)]; zt=18.6
b.prism([(177,-367),(243.6,-367),(243.6,-337),(177,-337)],15,17.0,"ab1","soot"); b.face([(x,y,17.12) for x,y in o_],"coal")
[b.box(VQ.uniform(1.2,3.4),VQ.uniform(.8,2.2),17.1,17.3+VQ.uniform(.2,1.2),VQ.choice(("soot","ab1","ab6","apD","jrkh")),VQ.choice(("soot","ab6","jrkh")),cx=xc+rc*q*math.cos(a),cy=yc+rc*.58*q*math.sin(a)) for a,q in [(VQ.uniform(0,6.28),VQ.uniform(.1,.98)) for _ in range(70)]]
for i in range(16): a,q=VQ.uniform(0,6.28),VQ.uniform(.05,.85); X,Y,r_=xc+rc*q*math.cos(a),yc+rc*.6*q*math.sin(a),VQ.uniform(1.0,2.4); [b.face([(X+r_*e*VQ.uniform(.8,1.15)*math.cos(t),Y+r_*e*.7*VQ.uniform(.8,1.15)*math.sin(t),17.2+.05*j) for t in np.linspace(0,6.28,12)[:-1]],m) for j,(e,m) in enumerate(((1,"flR"),(.7,"flO"),(.36,"flY")))]
for i in range(n): (ax,ay),(bx_,by_)=o_[i],o_[(i+1)%n]; h=VQ.uniform(.5,1.7); b.face([(ax,ay,17),(bx_,by_,17),(bx_+(bx_-xc)*.10,by_+(by_-yc)*.10,17+h),(ax+(ax-xc)*.10,ay+(ay-yc)*.10,17+h)],"soot"); b.face([(ax+(ax-xc)*.10,ay+(ay-yc)*.10,17+h),(bx_+(bx_-xc)*.10,by_+(by_-yc)*.10,17+h),(bx_+(bx_-xc)*.3,by_+(by_-yc)*.3,17.0),(ax+(ax-xc)*.3,ay+(ay-yc)*.3,17.0)],VQ.choice(("ab0","ab1","as1")))
for i in range(9): a=VQ.uniform(0,6.28); q=VQ.uniform(.7,1.05); stick(b,(xc+rc*1.15*math.cos(a),yc+rc*.7*math.sin(a),17.6),(xc+rc*.35*math.cos(a+VQ.uniform(-.4,.4)),yc+rc*.2*math.sin(a),17.3+VQ.uniform(.6,4)),.26,"iron2",5)
[flame(b,xc+VQ.uniform(-.6,.6)*rc,yc+VQ.uniform(-.36,.36)*rc,17,VQ.uniform(1.3,2.7),VQ) for _ in range(11)]; [b.box(VQ.uniform(1,2.6),VQ.uniform(.8,1.6),17,17.4+VQ.uniform(.3,1.0),"ab0","ab1",cx=xc+VQ.uniform(-.8,.8)*rc,cy=yc+VQ.uniform(-.5,.5)*rc) for _ in range(22)]
[ftank(b,x_,-y_,17.6,3.2,10,n=18,fl=2) for x_,y_ in ((182,342),(236,341),(238,362))]; b.names=["beam" if q=="trim" else q for q in b.names]; b.done("vaultride"); solid.append(sbox(x0,y0,x1+1,y1+1))
# ── Project Phoenix: the old hall of science, and the machine that keeps the bird alive
x0,y0,x1,y1=PHX; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; H=14; ux=184-(x0+x1)/2
b.prism(b.rect(w,d,0,d/2),0,H,"ab0","soot"); b.rim(b.rect(w,d,0,d/2),H,.9,1.2,"apD"); b.box(w+.6,.5,0,1.2,"apD","apD",cy=-.1); b.box(w+.5,.4,7.0,7.5,"apD","apD",cy=-.1)
for k in range(17):
    u=-w/2+w*(k+.5)/17
    if abs(u-ux)<8.4: continue
    win(b,u,-.04,1.6,2.9,4.6,"wfire" if VQ.random()<.6 else "wdk","apD",1); win(b,u,-.04,8.4,2.9,4.0,"wfire" if VQ.random()<.5 else "wdk","apD",1); b.box(.9,.5,0,H,"ab1","apD",cx=u-w/34,cy=-.14)
b.box(17,4.4,0,18.4,"hst","soot",cx=ux,cy=1.6); corn(b,b.rect(17,4.4,ux,1.6),18.4,.9,.8,"hst3"); P_=[(ux-6.2*math.cos(t),-.72,7.4+6.6*math.sin(t)) for t in np.linspace(0,math.pi,19)]; b.face(P_+[(ux+6.2,-.72,.3),(ux-6.2,-.72,.3)],"wfire"); tube(b,[(x,y-.1,z) for x,y,z in P_],.55,"cobr",6,False); [stick(b,(ux,-.85,7.4),(ux-6.2*math.cos(t),-.85,7.4+6.6*math.sin(t)),.16,"iron2",5) for t in np.linspace(.0,math.pi,9)]; [b.box(.2,.2,.3,7.4,"iron2","iron2",cx=ux+q,cy=-.85) for q in (-4.1,-2,0,2,4.1)]
[(b.box(1.5,1.5,0,18.4,"hst3","hst3",cx=ux+s*7.6,cy=-1.0),brazier(b,ux+s*7.6,-1.0,18.6,1.5,False)) for s in (-1,1)]
dx,dy,dr_=ux,27,17; b.cyl(dr_+1.2,H,H+3.4,"ab2","apD",cx=dx,cy=dy,n=44); b.cyl(dr_+.4,H+3.4,H+5.2,"cobr","cobr",cx=dx,cy=dy,n=44); [b.box(1.7,.3,H+.7,H+2.9,"glow","glow",cx=dx+(dr_+1.15)*math.cos(a),cy=dy+(dr_+1.15)*math.sin(a)) for a in np.linspace(3.3,6.12,13)]
N=24; hh=13.5   # a glass and copper dome, orange inside
for i in range(N):
    a0,a1=6.28318*i/N,6.28318*(i+1)/N
    for k in range(7):
        e0,e1=k/8*1.5708,(k+1)/8*1.5708; q=lambda a,e:(dx+dr_*math.cos(e)*math.cos(a),dy+dr_*math.cos(e)*math.sin(a),H+5.2+hh*math.sin(e)); b.face([q(a0,e0),q(a1,e0),q(a1,e1),q(a0,e1)],("cobr" if k in(2,6) else "wfire" if k<2 and VQ.random()<.75 else "whglass" if VQ.random()<.5 else "wdk" if VQ.random()<.55 else "wfire"),True)
    tube(b,[(dx+(dr_+.1)*math.cos(e)*math.cos(a0),dy+(dr_+.1)*math.cos(e)*math.sin(a0),H+5.2+(hh+.1)*math.sin(e)) for e in np.linspace(0,1.38,10)],.24,"cobr",5,False)
[ring(b,dx,dy,H+5.2+hh*math.sin(e),dr_*math.cos(e)+.1,.2,"iron2",n=44,m=5) for e in (.39,.785,1.17)]; b.cyl(4.4,H+17.6,H+20.6,"iron2","cobr",cx=dx,cy=dy,n=24); ring(b,dx,dy,H+20.6,4.5,.3,"cobr",n=28,m=6)
def phoenix(b,x,y,z,s=1.0,Q=VQ):   # a great metal bird with fire under its feathers, wings up, facing the street
    P=lambda u,v,h:(x+u*s,y+v*s,z+h*s)
    [stick(b,P(q*.7,0,0),P(q*.5,0,3),.34*s,"iron2",6) for q in (-1,1)]
    tube(b,[P(0,.6,2.0),P(0,.2,4),P(0,-.1,6.4),P(0,-.3,8.6),P(.1,-.7,10.4),P(.5,-1.2,11.9),P(1.2,-1.7,12.8)],[v*s for v in (.7,1.7,1.9,1.35,.85,.72,.66)],"cobr",12); ball(b,*P(1.5,-1.9,13.0),1.0*s,.8*s,.8*s,"cobr",12,8); tube(b,[P(2.2,-2.1,13.0),P(3.0,-2.3,12.8),P(3.5,-2.4,12.2)],[.42*s,.26*s,.04*s],"brass",8); ball(b,*P(1.8,-2.6,13.2),.2*s,.14*s,.2*s,"flW",8,6); [tube(b,[P(1.0,-1.6,13.6),P(.4-.35*k,-1.4,14.6+.2*k),P(-.5-.6*k,-1.2,15.1-.3*k)],[.24*s,.2*s,.03*s],"glow" if k%2 else "brass",5) for k in range(4)]
    for S in (-1,1):   # wings: three layers of feathers fanned out from the shoulder
        arm=[P(S*1.3,.2,7.2),P(S*3.8,.5,9.6),P(S*6.6,.8,11.4),P(S*9.4,1.0,13.4)]; tube(b,arm,[.95*s,.8*s,.6*s,.25*s],"cobr",9)
        for lay,(n,ln,wd,m1,m2,off) in enumerate(((13,8.6,.62,"glow","flO",.35),(11,6.2,.60,"cobr","glow2",0),(9,3.8,.58,"brass","brass",-.35))):
            for k in range(n):
                t=k/(n-1); i=min(2,int(t*3)); f=t*3-i; ax=[arm[i][q]+(arm[i+1][q]-arm[i][q])*f for q in range(3)]; ang=math.radians(-78+118*t); L_=ln*(.72+.5*math.sin(t*2.6))*s; ex,ez=S*math.cos(ang),math.sin(ang); mid=(ax[0]+ex*L_*.55+S*.0,ax[1]+off*s,ax[2]+ez*L_*.55); tip=(ax[0]+ex*L_,ax[1]+off*s+.1,ax[2]+ez*L_+.5*s*t); nx_,nz=-ez,ex; w0,w1=wd*.55*s,wd*s
                base=(ax[0],ax[1]+off*s,ax[2]); q=[(base[0]-nx_*w0,base[1],base[2]-nz*w0),(mid[0]-nx_*w1,mid[1],mid[2]-nz*w1),tip,(mid[0]+nx_*w1,mid[1],mid[2]+nz*w1),(base[0]+nx_*w0,base[1],base[2]+nz*w0)]; m=m1 if k%2 else m2; b.face(q if S>0 else q[::-1],m); b.face([(a,c+.05,e) for a,c,e in (q[::-1] if S>0 else q)],m)
    for k in range(7): t=(k-3)/3; tube(b,[P(t*.6,.8,2.6),P(t*2.0,.6,.6),P(t*3.8,-.2,-1.8),P(t*4.6,-1.0,-4.0-(1-abs(t))*1.4)],[.5*s,.5*s,.4*s,.05*s],("glow","cobr","flO","brass")[k%4],6)
phoenix(b,dx,dy,H+20.4,1.42); [flame(b,dx+u,dy+v,H+20.6,1.2) for u,v in ((-2.6,-1.8),(2.6,-1.8),(0,-3.2))]
for (cx,cy,ww,dd,rf,ax) in ((33,16,28,28,"as0","x"),(33,64,28,16,"as3","x"),(9,62,18,20,"as2","y"),(-9,64,18,16,"as0","x"),(-32,62,28,18,"as1","y"),(-36,37,20,26,"as3","x"),(-36,13,20,20,"as0","y"),(14,6.4,9,9,"as1","y")): b.box(ww-.6,dd-.6,H,H+2.4,"ab1","apD",cx=cx,cy=cy); b.gable(ww-.6,dd-.6,H+2.4,5.4,rf,"ab1",cx,cy,axis=ax,o=.4,th=.28); (b.box(ww*.5,2.6,H+6.6,H+8.4,"wfire","as0",cx=cx,cy=cy) if ax=="x" else b.box(2.6,dd*.5,H+6.6,H+8.4,"wfire","as0",cx=cx,cy=cy))
[ (b.box(6,4.4,H,H+3,"ab2","apD",cx=u,cy=v),b.gable(6,4.4,H+3,2.4,"as0","ab2",u,v,axis="x",o=.3,th=.2)) for u,v in ((10,10),(-18,8),(-20,50),(16,38))]; gpipe(b,[(12,16,H+1),(12,48,H+1),(-12,48,H+1),(-22,48,H+1),(-22,14,H+1)],.4,2.4)
for a in (3.9,4.7,5.5,.6,2.5): u,v=dx+24*math.cos(a),dy+21*math.sin(a); ftank(b,u,v,H,2.3,8.6,n=16); gpipe(b,[(u,v,H+2.2),(dx+18*math.cos(a),dy+18*math.sin(a),H+2.2)],.34,2)
b.cyl(12,H,H+5.6,"ab2","apD",cx=33.4,cy=44,n=36); [b.box(1.5,.3,H+1.2,H+4.2,"wfire","apD",cx=33.4+12*math.cos(a),cy=44+12*math.sin(a)) for a in np.linspace(3.4,6.02,9)]; b.dome(12,H+5.6,7.4,"green8",cx=33.4,cy=44,n=36,k=9,ribs="cobr"); b.cyl(2.4,H+12.6,H+15.6,"gfire","cobr",cx=33.4,cy=44,n=10); flame(b,33.4,44,H+12.6,1.5,VQ); b.dome(2.8,H+15.6,1.8,"cobr",cx=33.4,cy=44,n=16,k=4)
[crchim(b,u,v,H+1,10,VQ,f) for u,v,f in ((42,30,2),(-42,50,1),(24,56,2))]; b.names=["beam" if q=="trim" else "hst3" if q=="wh" else q for q in b.names]; b.done("phoenix"); solid.append(sbox(x0-1,y0-1,x1+1,y1+1)); board(184,y1+2.2,16.6,"PROJECT PHOENIX",15.2,1.42)
# ── Firestarters: a round brick theater wrapped in burning pipes, with a furnace for a roof
fx,fy,fr=FTH; b=B(fx,fy); fr-=1.0; b.cyl(fr+.5,0,1.2,"apD","apD",n=48); b.cyl(fr,1.2,13,"ab0","soot",n=48)
for i in range(30):
    a=6.28318*i/30
    if math.sin(a)>.3: continue
    b.T=move(fr*math.cos(a),fr*math.sin(a),0,math.degrees(a)+90); b.box(.9,.5,1.2,12.6,"ab1","apD",cy=-.2); b.T=None; a+=.1047; b.T=move(fr*math.cos(a),fr*math.sin(a),0,math.degrees(a)+90); win(b,0,-.06,6.6,1.9,4.2,"wfire" if VQ.random()<.7 else "wdk","apD",1); b.T=None
for q,z in ((.55,5.4),(.6,12.6)): b.cyl(fr+q,z,z+.6,"apD","apD",n=48)
rz=lambda q:13.2+7.6*(1-q)   # the slate cone, with copper seams
for i in range(48):
    a0,a1=6.28318*i/48,6.28318*(i+1)/48
    for q0,q1,m in ((1.04,.72,"as0"),(.72,.40,"as1" if i%2 else "as0")): b.face([(fr*q0*math.cos(a0),fr*q0*math.sin(a0),rz(q0)),(fr*q0*math.cos(a1),fr*q0*math.sin(a1),rz(q0)),(fr*q1*math.cos(a1),fr*q1*math.sin(a1),rz(q1)),(fr*q1*math.cos(a0),fr*q1*math.sin(a0),rz(q1))],m)
    if i%4==0: stick(b,(fr*1.04*math.cos(a0),fr*1.04*math.sin(a0),rz(1.04)+.1),(fr*.4*math.cos(a0),fr*.4*math.sin(a0),rz(.4)+.1),.2,"cobr",5)
zf=rz(.42); b.cyl(7.6,zf-1,zf+8.6,"iron2","iron2",n=30); [ring(b,0,0,z,7.7,.32,"cobr",n=34,m=6) for z in (zf+.3,zf+4.4,zf+8.5)]; b.dome(7.6,zf+8.6,3.4,"cobr",n=30,k=6,ribs="iron2"); P_=[(-3.3*math.cos(t),-7.75,zf+3.2+3.3*math.sin(t)) for t in np.linspace(0,math.pi,15)]+[(3.3,-7.75,zf+.9),(-3.3,-7.75,zf+.9)]; b.face(P_,"glow"); tube(b,P_+P_[:1],.34,"cobr",6,False); [stick(b,(u,-7.95,zf+.9),(u,-7.95,zf+3.2+math.sqrt(max(.1,10.9-u*u))),.14,"iron2",5) for u in (-2,-.7,.7,2)]; [flame(b,u,-8.0,zf+.9,1.15,VQ) for u in (-1.6,0,1.6)]
b.cyl(2.3,zf+11.6,zf+17.4,"ab2","iron2",n=18); b.cyl(2.8,zf+17.4,zf+18.2,"apD","coal",n=18); flame(b,0,0,zf+17.8,2.4,VQ)
for k in range(3): z0_=3.0+3.1*k; gpipe(b,[((fr+1.0)*math.cos(a),(fr+1.0)*math.sin(a),z0_+1.1*(a-3.0)) for a in np.linspace(3.0,6.45,16)],.36,2.4)
[ftank(b,fr*.80*math.cos(a),fr*.80*math.sin(a),rz(.92),1.5,6.0,n=12,fl=1) for a in (3.75,4.71,5.67)]
b.T=move(fr*math.cos(5.5),fr*math.sin(5.5),0,math.degrees(5.5)+90); b.box(12.6,4.8,4.4,5.0,"iron2","cobr",cy=-2.4); b.box(12.8,.6,5.0,7.8,"tb","tb",cy=-4.6); [ball(b,u,-5.05,z,.17,.17,.17,"flW",6,4) for u in np.linspace(-6.2,6.2,16) for z in (5.1,7.7)]; [(b.box(1.7,.3,0,3.8,"tb","tb",cx=u,cy=-.6),b.box(1.3,.34,.4,3.4,"wfire","wfire",cx=u,cy=-.62)) for u in (-4.4,-2.2,0,2.2,4.4)]; [stick(b,(u,-4.4,0),(u,-4.4,4.4),.16,"iron2",6) for u in (-5.8,5.8)]; b.T=None
b.names=["beam" if q=="trim" else q for q in b.names]; b.done("firestarters"); a_=math.degrees(5.5)+90-360; ar=math.radians(a_); X_,Y_=fx+(fr+4.98)*math.cos(5.5),-(-fy+(fr+4.98)*math.sin(5.5)); sgn("FIRESTARTERS",X_,Y_,5.75,1.35,a_); solid.append(Point(fx,fy).buffer(fr+1.6))
# ── Kessler's Rotisserie Hall: the old city's station hall, with its cracked iron and glass roof
x0,y0,x1,y1=KES; b=B((x0+x1)/2,y1); w,d=x1-x0,y1-y0; b.prism(b.rect(w,d,0,d/2),0,9,"ab2","soot"); b.box(w+.6,.6,0,1.2,"apD","apD"); b.box(w+.6,.6,8.3,9.1,"apD","apD")
for k in range(9):
    u=-w/2+w*(k+.5)/9; P_=[(u-1.8*math.cos(t),-.1,5.0+1.8*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(u+1.8,-.1,.9 if k!=4 else .1),(u-1.8,-.1,.9 if k!=4 else .1)]; b.face(P_,"wfire"); tube(b,P_[:13],.26,"apD",5,False)
    with Fine(b): [b.box(.13,.1,.9,6.4,"tb","tb",cx=u+q,cy=-.2) for q in (-.6,.6)]; b.box(3.6,.1,3.2,3.36,"tb","tb",cx=u,cy=-.2)
    b.box(.9,.5,0,8.6,"ab1","apD",cx=u-w/18,cy=-.1)
rv=(d-3)/2; cyv=d/2; Zv=lambda a:9.2+10.4*math.sin(a); Yv=lambda a:cyv-rv*math.cos(a); nk=15
for q in range(24):
    xa,xb=-w/2+1+(w-2)*q/24,-w/2+1+(w-2)*(q+1)/24
    for k in range(nk):
        a0,a1=math.pi*k/nk,math.pi*(k+1)/nk; r_=VQ.random(); m="wfire" if r_<(.62 if 8<q<16 and k<9 else .10) else "wdk" if r_<.40 else "whglass"; b.face([(xa,Yv(a0),Zv(a0)),(xb,Yv(a0),Zv(a0)),(xb,Yv(a1),Zv(a1)),(xa,Yv(a1),Zv(a1))],m if k<nk-3 else "green7")
    if q%2==0 or q==23: tube(b,[(xa,Yv(a)-.02,Zv(a)+.06) for a in np.linspace(0,math.pi,17)],.24,"iron2",5,False)
[stick(b,(-w/2+1,Yv(a),Zv(a)+.1),(w/2-1,Yv(a),Zv(a)+.1),.13,"iron2",4) for a in np.linspace(.21,2.93,8)]; b.box(w-4,2.6,18.8,21.2,"iron2","green7",cy=cyv); [b.box(2.0,.2,19.3,20.8,"wfire","wfire",cx=u,cy=cyv-1.35) for u in np.linspace(-w/2+4,w/2-4,12)]
for s in (-1,1): b.box(5.4,5.4,0,17.4,"ab0","apD",cx=s*(w/2-2.2),cy=2.4); b.box(6.0,6.0,16.4,17.2,"apD","apD",cx=s*(w/2-2.2),cy=2.4); frus(b,5.8,5.8,17.4,23.6,2.6,"green8","iron2",s*(w/2-2.2),2.4); win(b,s*(w/2-2.2),-.36,11,2.0,3.4,"wfire","apD",1)
ring(b,-w/2+2.2,-.4,8.1,1.5,.2,"cobr",axis="y",n=20,m=5); f=[(-w/2+2.2+1.4*math.cos(a),-.42,8.1+1.4*math.sin(a)) for a in np.linspace(0,6.28,19)[:-1]]; b.face(f,"flW"); stick(b,(-w/2+2.2,-.55,8.1),(-w/2+2.2,-.55,9.2),.09,"tb",4); stick(b,(-w/2+2.2,-.55,8.1),(-w/2+3.0,-.55,7.7),.09,"tb",4)
[crchim(b,u,d-2.6,9,15,VQ,2,"ab5") for u in (-12,0,12)]; b.awning((-w/2+6,-.6),(w/2-6,-.6),7.2,2.4,.9,"tr","aw1"); b.names=["beam" if q=="trim" else q for q in b.names]; b.done("kessler"); board((x0+x1)/2,y1-.3,24,"KESSLER’S ROTISSERIE HALL",9.3,1.15); solid.append(sbox(x0-.6,y0-.6,x1+.6,y1+1.3))
