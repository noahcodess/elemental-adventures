# ═════════ the front of the park: a celebration of what people have done
WORLD=["iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii","......###.###iiii........#.######...","#.##########.iii.#..###############.",".....########....#.################.",".....########....####.##########....","......######.......#..#.########.#..",".......###.......######.#.#####.....",".........##.....#######.#.#.##......","..........###...######....#.###.....","..........#####....####......#####..","...........####....#####.......##...","...........###.....###........####..","...........##.......#.........#.##..","...........##......................#","...........#........................","....i......i...iiiiiiiiiiiiiiiiii...","iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii","iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii"]
def earthball(b,cx,cy,cz,r,yaw=-10,tilt=20):
    T0=getattr(b,"T",None); b.T=move(cx,cy,cz,0,0,tilt)@move(yaw=yaw)
    g=lambda la,lo,q:(q*math.cos(la)*math.cos(lo),q*math.cos(la)*math.sin(lo),q*math.sin(la)); r_=math.radians
    for i in range(18):
        for j in range(72):
            la0,la1=r_(90-i*10),r_(80-i*10); lo0,lo1=r_(-180+j*5),r_(-175+j*5); c=WORLD[i][j//2]; q=r*(1.018 if c=="#" else 1.012 if c=="i" else 1); b.face([g(la1,lo0,q),g(la1,lo1,q),g(la0,lo1,q),g(la0,lo0,q)],{"#":"land","i":"fl3"}.get(c,"ocean"),True)
    b.T=T0
gx_,gy_,gr=GLOBE; b=B(); y_=-gy_
b.cyl(10.4,0,.9,"marbled","seatst",cx=gx_,cy=y_,n=48); b.cyl(9.5,.9,.95,"poolt","poolt",cx=gx_,cy=y_,n=48); ring(b,gx_,y_,.95,9.6,.22,"marble",n=48,m=6); b.cyl(3.4,.9,2.2,"marble","marbled",cx=gx_,cy=y_,n=28,r1=2.6); b.cyl(1.9,2.2,3.4,"gold2","gold2",cx=gx_,cy=y_,n=20,r1=1.0)
earthball(b,gx_,y_,3.2+gr,gr)
for ax,rl,pt in ((0,0,0),(0,66,0),(0,90,38),(40,24,0)): b.T=move(gx_,y_,3.2+gr,ax,pt,rl); ring(b,0,0,0,gr+1.25,.24,"gold2",n=52,m=6)
b.T=None; tube(b,[(gx_,y_,2.2),(gx_-2.5,y_+3.2,3.2+gr*2+2.6)],.2,"gold2",6) if False else None
b.fine=True
for k in range(24): a=k*.2618; tube(b,[(gx_+(9-5.6*t)*math.cos(a),y_+(9-5.6*t)*math.sin(a),1+3.4*math.sin(t*3.1416)) for t in np.linspace(0,1,8)],.11,"jetw",4,False)
b.done("globe"); solid.append(Point(gx_,gy_).buffer(11))
# ── the moon: a real curved piece of it, with craters, and the Apollo landing on top
mx,my,mr=MOON; Q=random.Random(12); CR=[]
for _ in range(400):
    a,d=Q.uniform(0,6.283),mr*.95*math.sqrt(Q.random()); c=(d*math.cos(a),d*math.sin(a),Q.choice((.5,.7,.9,1.3,1.9,2.8,.5,.6)))
    if (c[0]**2+(c[1]+.5)**2)**.5>4.6+c[2] and all(math.hypot(c[0]-u,c[1]-v)>(c[2]+w)*1.02 for u,v,w in CR): CR.append(c)
    if len(CR)>58: break
def mz(x,y):
    d=math.hypot(x,y)/mr; z=10.5*max(0,1-d*d)**.62
    for u,v,w in CR:
        t=math.hypot(x-u,y-v)/w
        if t<2: z+=(-.55*w*(1-t*t) if t<1 else 0)+.26*w*math.exp(-((t-1.02)/.24)**2)
    return max(z,.02)
b=B(mx,my); nr_,ns_=46,132; P_=[[(mr*i/nr_*math.cos(6.28318*j/ns_),mr*i/nr_*math.sin(6.28318*j/ns_)) for j in range(ns_)] for i in range(nr_+1)]; ZZ=[[mz(*p) for p in r] for r in P_]
for i in range(nr_):
    for j in range(ns_):
        j2=(j+1)%ns_; c=P_[i][j]; ins=min((math.hypot(c[0]-u,c[1]-v)/w for u,v,w in CR),default=9); m_="moond" if ins<.62 else ("moonl" if .8<ins<1.25 or Q.random()<.12 else "moonr"); f=[(*P_[i][j],ZZ[i][j]),(*P_[i+1][j],ZZ[i+1][j]),(*P_[i+1][j2],ZZ[i+1][j2]),(*P_[i][j2],ZZ[i][j2])]; b.face(f if i else f[:1]+f[1:3],m_,True)
b.cyl(mr+.7,0,.7,"marble","sblk",n=64); ring(b,0,0,.75,mr+.45,.13,"bulbs",n=64,m=5)
def lander(b,x,y,z,s=1.7,yaw=22):
    b.T=move(x,y,z,yaw,0,0,s); o=[(2.05*math.cos(math.radians(22.5+45*i)),2.05*math.sin(math.radians(22.5+45*i))) for i in range(8)]; b.prism(o,1.1,2.75,"foil","foild"); b.cyl(.75,.35,1.1,"foild","sblk",n=14,r1=.4)
    for i in range(4):
        a=math.radians(90*i); c,s_=math.cos(a),math.sin(a); tube(b,[(1.9*c,1.9*s_,2.5),(3.9*c,3.9*s_,.35)],.13,"foil",6); [tube(b,[(1.7*c-k*.9*s_,1.7*s_+k*.9*c,1.3),(3.4*c,3.4*s_,.8)],.07,"alu",5) for k in (-1,1)]; b.cyl(.55,.05,.22,"foil","alu",cx=3.95*c,cy=3.95*s_,n=12)
    [b.box(.08,.5,.5+k*.33,.56+k*.33,"alu",cx=2.6+(-k*.09),cy=0) for k in range(6)]; b.box(1.5,1.2,2.7,2.85,"alu","alu",cx=1.9)
    b.prism([(-1.5,-1.3),(1.2,-1.5),(1.6,-.6),(1.6,.6),(1.2,1.5),(-1.5,1.3)],2.95,4.5,"alu","alu"); b.box(1.5,2.2,4.5,5.0,"alu","rockw",cx=-.2); b.box(1.2,1.1,3.1,4.3,"foild","sblk",cx=-1.9); b.cyl(.55,5,5.4,"alu","sblk",cx=-.1,n=12)
    for k in (-1,1): b.face([(1.62,k*.95,3.6),(1.62,k*.35,3.6),(1.62,k*.8,4.25)][::k],"sblk"); [ball(b,.9-1.7*(1-u),k*1.6,3.9,.28,.28,.28,"sblk",7,5) for u in (0,1)]
    b.T=b.T@move(.8,1.2,5.2,30,-35); b.cyl(.1,0,.5,"alu",n=5); b.cyl(.15,.5,.8,"alu","alu",n=14,r1=.62); b.T=None
lander(b,-.6,.6,mz(0,0)-.12)
fx_,fy_=6.4,-2.6; fz=mz(fx_,fy_); usflag(b,fx_,fy_,fz-.2,4.8,3.6,4)
def rover(b,x,y,yaw):
    z=mz(x,y)+.05; b.T=move(x,y,z,yaw,0,0,1.5); b.box(3.1,1.5,.55,.72,"alu","alu"); [(ring(b,sx*1.25,sy*.95,.45,.36,.12,"metal",axis="y",n=14,m=5),b.box(.7,.5,.85,.95,"foil","foil",cx=sx*1.25,cy=sy*.95)) for sx in (-1,1) for sy in (-1,1)]
    [(b.box(.6,.5,.75,.95,"canv","canv",cx=-.1,cy=s*.4),b.box(.1,.5,.95,1.5,"canv","canv",cx=-.45,cy=s*.4)) for s in (-1,1)]; b.box(.7,1.3,.72,1.3,"foil","rockw",cx=-1.15); b.cyl(.05,.7,1.9,"alu",cx=1.3,n=5); b.cyl(.12,1.9,2.15,"foil","gold2",cx=1.3,n=16,r1=.7); b.T=None
rover(b,-6.8,-5.2,28)
def moonwalker(b,x,y,yaw,arm=0):
    z=mz(x,y); b.T=move(x,y,z,yaw,0,0,1.6); [b.box(.24,.3,0,.85,"rockw","rockw",cx=s*.17) for s in (-1,1)]; b.box(.7,.45,.8,1.5,"rockw","rockw"); b.box(.62,.36,.85,1.72,"canv","canv",cy=.38); ball(b,0,-.03,1.75,.29,.29,.3,"rockw",10,7); ball(b,0,-.16,1.76,.22,.2,.2,"goldh",9,6); tube(b,[(-.38,0,1.4),(-.62,-.2,1.1),(-.5,-.42,1.0)],.12,"rockw",6); tube(b,[(.38,0,1.4),(.66,-.1,1.55 if arm else 1.1),(.55,-.25,2.0 if arm else .95)],.12,"rockw",6); b.T=None
moonwalker(b,4.4,-5.2,-20,1); moonwalker(b,-2.6,-7.0,15)
for i in range(46):   # footprints and rover tracks
    t=i/46; x,y=(3.4-7*t+.4*math.sin(t*9)),(-3.4-2.2*math.sin(t*3)-.6*t); z=mz(x,y)+.05; b.face([(x-.13,y-.2,z),(x+.13,y-.2,z),(x+.13,y+.2,z+.02),(x-.13,y+.2,z+.02)],"moond")
b.box(.9,.6,mz(1.2,-5.6),mz(1.2,-5.6)+.8,"foil","alu",cx=1.2,cy=-5.6); b.box(1.8,1.8,mz(-1.2,-7.2)+.5,mz(-1.2,-7.2)+.62,"glassd","glassd",cx=-1.2,cy=-7.2); b.done("moon"); solid.append(Point(mx,my).buffer(mr+.8))
# ── the moon rocket on its pad, with the red launch tower
px_,py_=PAD; b=B(px_,py_); b.box(12.6,12.6,0,.8,"concrete","asph"); b.box(8,8,.8,2.2,"concrete","metal"); b.cyl(2.6,2.2,2.5,"sblk","sblk",n=24)
b.T=move(1.6,-.6,2.3); [ (b.cyl(.62,0,1.5,"sblk","sblk",cx=u*1.0,cy=v*1.0,n=14,r1=.3)) for u,v in ((0,0),(-1,-1),(1,-1),(-1,1),(1,1))]
def seg_(r0,r1,z0,z1,m="rockw",stripes=0):
    n=32
    for i in range(n):
        a0,a1=6.28318*i/n,6.28318*(i+1)/n; mm="rockb" if stripes and ((i//4)%2==(stripes%2)) else m; b.face([(r0*math.cos(a0),r0*math.sin(a0),z0),(r0*math.cos(a1),r0*math.sin(a1),z0),(r1*math.cos(a1),r1*math.sin(a1),z1),(r1*math.cos(a0),r1*math.sin(a0),z1)],mm,True)
for r0,r1,z0,z1,m_,s_ in ((1.95,1.95,1.2,3.6,"rockw",1),(1.95,1.95,3.6,6.2,"rockw",0),(1.95,1.95,6.2,8.4,"rockw",2),(1.95,1.95,8.4,12.8,"rockw",0),(1.95,1.95,12.8,14.2,"rockw",1),(1.95,1.95,14.2,14.7,"sblk",0),(1.95,1.95,14.7,22.4,"rockw",0),(1.95,1.95,22.4,23.2,"rockw",2),(1.95,1.32,23.2,24.6,"rockw",0),(1.32,1.32,24.6,29.6,"rockw",0),(1.32,1.32,29.6,30.2,"sblk",0),(1.32,.82,30.2,32.6,"rockw",0),(.82,.82,32.6,34.2,"alu",0),(.82,.2,34.2,35.6,"alu",0)): seg_(r0,r1,z0,z1,m_,s_)
tube(b,[(0,0,35.4),(0,0,38.6)],.13,"rockw",6); b.cyl(.2,37.3,38.6,"rockw","fl4",n=8,r1=.05); [b.prism([(1.9*c-.08*s,1.9*s+.08*c),(3.0*c-.05*s,3.0*s+.05*c),(3.0*c+.05*s,3.0*s-.05*c),(1.9*c+.08*s,1.9*s-.08*c)],.9,2.6,"rockw","rockw") for a in (.785,2.356,3.927,5.498) for c,s in ((math.cos(a),math.sin(a)),)]
for z,t_ in ((16.4,"USA"),): [b.box(.5,.06,z+1.9-k*1.5,z+2.9-k*1.5,"fl4","fl4",cx=0,cy=-1.98) for k in range(3)]
b.T=move(-3.0,1.5,2.2)
for sx in (-1,1):
    for sy in (-1,1): stick(b,(sx*1.3,sy*1.3,0),(sx*1.3,sy*1.3,33),.17,"locor",5)
for k in range(12): z=k*2.75; [b.box(2.9,.14,z+2.6,z+2.8,"locor","locor",cy=s*1.3) for s in (-1,1)]; [b.box(.14,2.9,z+2.6,z+2.8,"locor","locor",cx=s*1.3) for s in (-1,1)]; [stick(b,(-1.3*q,s*1.3,z),(1.3*q,s*1.3,z+2.7),.08,"locor",4) for s in (-1,1) for q in (1,-1)]; b.box(2.4,2.4,z+2.55,z+2.6,"metal","metal")
[(b.box(3.0,.5,z,z+.6,"locor","locor",cx=2.6,cy=-1.1)) for z in (6,12.5,18.5,24,28.6)]; stick(b,(0,0,33),(0,0,38),.1,"metal",5); b.box(5,.4,34,34.5,"locor","locor",cx=1.6); b.T=None; b.done("rocket"); solid.append(sbox(px_-7,py_-7,px_+7,py_+7))
# ── the first airplane, flying over the garden on one thin arm
ax_,ay_=FLYER; b=B(ax_,ay_); b.cyl(2.5,0,.7,"marbled","marble",n=26); b.cyl(.3,.7,6.6,"iron2",n=8,r1=.17); b.T=move(0,0,7.6,18,-7,11,1.08)
for z in (0,1.9):
    for i in range(12): x0,x1=-6.2+12.4*i/12,-6.2+12.4*(i+1)/12; cz=lambda x:-.05*abs(x)*.6; b.face([(x0,-1,z+cz(x0)),(x1,-1,z+cz(x1)),(x1,.0,z+cz(x1)+.16),(x0,.0,z+cz(x0)+.16)],"canv"); b.face([(x0,0,z+cz(x0)+.16),(x1,0,z+cz(x1)+.16),(x1,1,z+cz(x1)),(x0,1,z+cz(x0))],"canv"); b.box(.07,2,z+.12,z+.2,"spruce",cx=x0)
    tube(b,[(-6.2,-1,z-.18),(0,-1,z),(6.2,-1,z-.18)],.07,"spruce",5); tube(b,[(-6.2,1,z-.18),(0,1,z),(6.2,1,z-.18)],.07,"spruce",5)
[stick(b,(x,y,-.03*abs(x)),(x,y,1.9-.03*abs(x)),.06,"spruce",5) for x in (-5.8,-3.5,-1.3,1.3,3.5,5.8) for y in (-.95,.95)]; [stick(b,(x,-.9,0),(x+2.2,-.9,1.85),.025,"iron2",3) for x in (-5.8,-3.5,1.3,3.5)]
for z in (.35,1.05): b.box(4.0,.9,z,z+.07,"canv","canv",cy=-3.6)
[stick(b,(x,-.9,z),(x*.8,-3.6,.7),.05,"spruce",4) for x in (-1,1) for z in (0,1.9)]; [b.box(.06,.8,.3,2.1,"canv","canv",cx=x,cy=3.5) for x in (-.35,.35)]; [stick(b,(x,.9,z),(x*.4,3.4,1.2),.05,"spruce",4) for x in (-.8,.8) for z in (0,1.9)]
for s in (-1,1): T0=b.T; b.T=T0@move(s*1.7,1.35,1.0,0,0,0)@move(0,0,0,0,32*s+20,0); b.box(2.5,.07,-.13,.13,"wood","wood"); b.T=T0; b.box(.15,1.2,.95,1.05,"iron2",cx=s*1.7,cy=.8)
b.box(.9,.8,.2,.75,"alu","iron2",cx=.5); b.box(.5,1.8,.2,.5,"sblk","brown",cx=-.5); ball(b,-.5,-1,.55,.2,.24,.2,"peach",7,5); [b.box(.1,5.2,-.75,-.62,"spruce","spruce",cx=s*1.1,cy=-1.2) for s in (-1,1)]; b.T=None; b.done("flyer"); solid.append(Point(ax_,ay_).buffer(2.8))
# ── a steam locomotive and its tender on a stretch of track
lx,ly=LOCO; b=B(lx,ly); b.box(27,5.4,0,.35,"stone","coal"); [b.box(.5,3.4,.35,.5,"woodd","woodd",cx=-12.6+i*1.05) for i in range(25)]; [b.box(26,.14,.5,.72,"metal","metal",cy=s*.95) for s in (-1,1)]
b.T=move(-2.4,0,.72); b.cyl(0.01,0,0.01,"loco")
def hcyl(b,x0,x1,z,r,mat,n=20,r1=None,y=0,cap=None): tube(b,[(x0,y,z),(x1,y,z)],[r,r1 or r],mat,n,True); (b.face([(x0-.02,y+r*.9*math.cos(6.28*i/n),z+r*.9*math.sin(6.28*i/n)) for i in range(n)],cap) if cap else None)
hcyl(b,-6.3,2.6,2.35,1.02,"loco",22); hcyl(b,-7.1,-6.3,2.35,1.08,"rockb",22); hcyl(b,-7.18,-7.1,2.35,.75,"gold2",18); [hcyl(b,x,x+.14,2.35,1.06,"gold2",22) for x in (-5.6,-3.4,-1.2,1.0)]
b.cyl(.42,3.2,4.5,"rockb","rockb",cx=-6.6,n=14,r1=.36); b.cyl(.36,4.5,5.2,"rockb","sblk",cx=-6.6,n=14,r1=.72); b.cyl(.45,3.2,3.75,"gold2","gold2",cx=-4.4,n=14); b.dome(.45,3.75,.4,"gold2",cx=-4.4,n=14,k=4); b.cyl(.5,3.2,3.8,"gold2","gold2",cx=-1.9,n=14); b.dome(.5,3.8,.45,"gold2",cx=-1.9,n=14,k=4); tube(b,[(-.4,0,3.3),(-.4,0,3.9)],.1,"gold2",6)
b.box(2.7,2.7,.9,3.3,"locor","locor",cx=3.9); b.box(2.9,2.75,3.3,4.2,"locor","locor",cx=3.9); [b.box(.95,.08,2.3,3.5,"glassd","glassd",cx=3.35+k*1.1,cy=-1.4) for k in (0,1)]; vault(b,3.6,3.0,4.2,.55,"rockb","rockb",cx=3.9,axis="x",n=8,over=.2)
b.box(9.4,1.9,.75,1.35,"locor","rockb",cx=-1.6); [b.box(10.6,.5,1.75,1.85,"gold2","rockb",cx=-1.5,cy=s*1.25) for s in (-1,1)]
for x,r in ((-3.0,.98),(-.75,.98),(1.5,.98),(-6.4,.5),(-5.1,.5)):
    for s in (-1,1): ring(b,x,s*1.12,r+.02,r-.1,.12,"locor",axis="y",n=22,m=5); [stick(b,(x,s*1.12,r),(x+(r-.12)*math.cos(a),s*1.12,r+(r-.12)*math.sin(a)),.05,"gold2",4) for a in np.arange(0,6.2,.785)]; b.T,Tq=b.T@move(x,s*1.12,r,0,0,90),b.T; b.cyl(.2,-.1,.1,"gold2","gold2",n=8); b.T=Tq
[(stick(b,(-3.0,s*1.3,.7),(1.5,s*1.3,.7),.09,"alu",5),b.box(1.5,.6,.75,1.45,"rockb","gold2",cx=-5.7,cy=s*1.3),stick(b,(-4.9,s*1.3,1.05),(-.75,s*1.3,.75),.07,"alu",5)) for s in (-1,1)]
for i in range(9): y=-1.2+i*.3; stick(b,(-7.3,y*.9,.95),(-8.9+abs(y)*.95,y,.12),.06,"locor",4)
b.box(.4,2.5,.85,1.2,"locor","locor",cx=-7.4); b.box(.55,.55,3.35,4.0,"gold2","gold2",cx=-7.3); b.face([(-7.6,-.2,3.45),(-7.6,.2,3.45),(-7.6,.2,3.9),(-7.6,-.2,3.9)],"bulbs")
b.box(6.2,2.6,.9,2.9,"loco","coal",cx=9.0); b.box(6.3,2.7,2.7,2.95,"gold2","gold2",cx=9.0); b.box(5.7,2.2,2.9,3.05,"coal","coal",cx=9.0); [ball(b,7+Q.uniform(0,4),Q.uniform(-.7,.7),3.05,.5,.5,.4,"coal",6,4) for _ in range(12)]; [ring(b,x,s*1.05,.5,.4,.12,"locor",axis="y",n=16,m=5) for x in (7,8.2,9.9,11.1) for s in (-1,1)]
b.T=None; b.done("loco"); solid.append(sbox(lx-14,ly-3,lx+14,ly+3))
# ── the light bulb, the double helix, and the space telescope
x,y=BULB; b=B(x,y); b.T=move(s=1.25); b.cyl(2.9,0,.6,"marbled","marble",n=28); b.cyl(2.2,.6,1.3,"marble","marbled",n=28); b.cyl(1.0,1.3,1.7,"sblk","sblk",n=18)
for k in range(6): b.cyl(1.05,1.7+k*.36,1.88+k*.36,"gold2",n=20,r1=1.18); b.cyl(1.18,1.88+k*.36,2.06+k*.36,"gold2",n=20,r1=1.05)
prof=[(1.05,3.9),(1.15,4.4),(1.6,5.3),(2.2,6.3),(2.55,7.3),(2.5,8.3),(2.05,9.2),(1.3,9.8),(.5,10.05),(.02,10.1)]
for (r0,z0),(r1,z1) in zip(prof,prof[1:]): b.cyl(r0,z0,z1,"bulbg",None,n=26,r1=r1) if r1>.05 else b.cyl(r0,z0,z1,"bulbg","bulbg",n=26,r1=.02)
[tube(b,[(2.6*math.cos(a),2.6*math.sin(a)-.0,7.3),(3.7*math.cos(a),3.7*math.sin(a),7.3)],.12,"gold2",5) for a in np.arange(0,6.28,.5236)]; tube(b,[(-.5,-2.62,5.9),(-.62,-2.66,7.4),(-.25,-2.62,8.0),(0,-2.62,7.3),(.25,-2.6,8.0),(.62,-2.66,7.4),(.5,-2.62,5.9)],.1,"neono",5); b.T=None; b.done("bulb"); solid.append(Point(x,y).buffer(3.4))
x,y=HELIX; b=B(x,y); b.cyl(2.3,0,.7,"marbled","marble",n=26); N_=52; H2=11.5; A=lambda t,k:(1.35*math.cos(t*9.2+k),1.35*math.sin(t*9.2+k),.9+H2*t)
for k,m_ in ((0,"gold2"),(3.1416,"snav")): tube(b,[A(i/N_,k) for i in range(N_+1)],.24,m_,7)
for i in range(1,N_,2): t=i/N_; p,q=A(t,0),A(t,3.1416); c=tuple((u+v)/2 for u,v in zip(p,q)); m1,m2=(("fl4","fl6"),("steal","fl2"),("fl6","fl4"),("fl2","steal"))[(i//2)%4]; stick(b,p,c,.11,m1,5); stick(b,c,q,.11,m2,5)
b.done("helix"); solid.append(Point(x,y).buffer(2.6))
x,y=SCOPE; b=B(x,y); b.cyl(2.2,0,.7,"marbled","marble",n=26); b.cyl(.28,.7,2.6,"iron2",n=8)
for k in range(5): b.T=move(0,.4,2.6+k*.26,8,0,14,1-.03*k); b.prism([(-5.2,0),(-2.4,-2.3),(2.4,-2.3),(5.2,0),(2.4,2.3),(-2.4,2.3)],0,.05,"silk" if k%2 else "alu","alu" if k%2 else "silk")
b.T=move(0,.5,6.3,8,0,48); 
for q in range(-2,3):
    for r in range(-2,3):
        if abs(q+r)>2 or (q,r)==(0,0): continue
        u,v=1.02*(q+r/2)*1.04,.9*r*1.02; b.prism([(u+.56*math.cos(math.radians(60*i+30)),v+.56*math.sin(math.radians(60*i+30))) for i in range(6)],-.12,.06,"sblk","goldh")
[stick(b,(1.9*math.cos(a),1.9*math.sin(a),0),(0,0,3.4),.06,"sblk",4) for a in (1.57,3.7,5.7)]; b.cyl(.34,3.3,3.45,"goldh","goldh",n=8); b.box(1.5,1.2,-1.6,-.2,"sblk","sblk"); b.T=None; stick(b,(0,.4,3.6),(0,.9,5.4),.25,"sblk",6); b.done("scope"); solid.append(Point(x,y).buffer(2.6))
# ── All Elements: an old world's fair hall, stone below, iron and glass above, with an observatory on the corner
sx0,sy0,sx1,sy1=STORE.bounds; W_s,D_s=sx1-sx0,sy1-sy0; cx,cy=(sx0+sx1)/2,(sy0+sy1)/2; b=B(cx,cy); H=9.2; R_=b.rect(W_s,D_s)
b.prism(R_,0,H,"par2","whroof"); b.prism(b.rect(W_s+.8,D_s+.8),0,1.0,"marbled","marbled"); corn(b,R_,H-.4,1.0,.8,"parw"); balus(b,b.rect(W_s-.6,D_s-.6),H+.6,1.1,"parw",1.1)
n=9; stp=W_s/n
for j in range(n):   # tall arched windows across the front
    x=-W_s/2+stp*(j+.5); w=stp*.66; dr_=j==4 or j==3 or j==5; z0=.2 if dr_ else 1.6; zs=5.2; A=[(x-w/2,z0)]+[(x-w/2*math.cos(t),zs+w/2*math.sin(t)) for t in np.linspace(0,math.pi,13)]+[(x+w/2,z0)]
    yf=-D_s/2-.08; g_=[(x+(u-x)*1.14,zs+(z-zs)*1.14 if z>zs else z) for u,z in A]; b.face([(u,yf,z) for u,z in g_][::-1],"parw"); b.face([(u,yf-.05,z) for u,z in A][::-1],"winlit" if dr_ else "glassd"); [b.box(.1,.08,z0,zs+w*.42,"green9",cx=x+k*w/6,cy=yf-.1) for k in (-1,1)]; b.box(w,.08,zs-.1,zs+.1,"green9",cx=x,cy=yf-.1); b.box(.8,.5,0,H-.4,"parw","parw",cx=x-stp/2,cy=-D_s/2-.2)
b.box(stp*3.2,3.0,6.1,6.4,"green9","glassv",cx=0,cy=-D_s/2-1.6); [stick(b,(k*stp*1.5,-D_s/2-2.9,0),(k*stp*1.5,-D_s/2-2.9,6.1),.14,"green9",6) for k in (-1,-.34,.34,1)]
b.wins(R_,1.6,6.6,1,4.6,"glassd","parw",.5,.8,only=(1,3)); vault(b,W_s-6,11.5,H+.5,6.2,"glassv","glassv2",cx=2.4,cy=0,axis="x",n=16,over=.3); [tube(b,[(2.4-(W_s-6)/2,-5.95*math.cos(t),H+.55+6.3*math.sin(t)),(2.4+(W_s-6)/2,-5.95*math.cos(t),H+.55+6.3*math.sin(t))],.1,"green9",4,False) for t in (.45,.9,1.3,1.84,2.24,2.7)]
for k in range(12): xx=2.4-(W_s-6)/2+k*(W_s-6)/11; tube(b,[(xx,-6.05*math.cos(t),H+.5+6.3*math.sin(t)) for t in np.linspace(0,math.pi,15)],.17,"green9",5,False)
b.box(W_s-6,.7,H+6.6,H+7.4,"green9","copg",cx=2.4); b.box(W_s-6.4,12.4,H,H+.6,"green9","green9",cx=2.4); [b.box(5.6,3.2,H,H+1.6,"copg2","copg",cx=xx,cy=s*(D_s/2-3)) for xx in (-5,5,15) for s in (-1,1)]
b.prism([(-9.2,-D_s/2-.5),(9.2,-D_s/2-.5),(9.2,-D_s/2+.5),(-9.2,-D_s/2+.5)],H,H+3.0,"parw","parw"); vault(b,18.4,1.0,H+3.0,1.0,"parw","parw",cx=0,cy=-D_s/2,axis="x",n=6,over=0); b.done("store"); letter("ALL ELEMENTS",cx,-sy1-.75,H+.75,1.9,0,"sgrn",d=.25)
b=B(cx,cy); [(b.cyl(1.0,H+3.2,H+3.2,"gold2",cx=k,cy=0),) for k in ()]; 
for k,m_ in ((-12.6,"land"),(-14.9,"ocean"),(12.6,"neono"),(14.9,"sprayw")): b.T=move(k,-D_s/2-.75,H+1.5,0,0,90); b.cyl(1.0,-.1,.25,"gold2","gold2",n=20); b.cyl(.78,.25,.32,m_,m_,n=20)
b.T=None; b.done("medals")
ox_,oy_,or_=OBS; b=B(ox_,oy_); b.cyl(or_,0,11.2,"par0","whroof",n=44); b.cyl(or_+.5,0,1.0,"marbled","marbled",n=44); [b.cyl(or_+o,z,z+h_,"parw","parw",n=44) for o,z,h_ in ((.55,6.0,.5),(.8,10.8,.9))]
for i in range(16):
    a=6.28318*i/16; b.T=move(or_*math.cos(a),or_*math.sin(a),0,math.degrees(a)+90); win(b,0,0,1.6,1.5,3.6,"winlit" if i%3 else "glassd","parw",1,False); win(b,0,0,7.2,1.3,2.5,"glassd","parw",0,False); b.T=move((or_+.25)*math.cos(a+.196),(or_+.25)*math.sin(a+.196),0,math.degrees(a)+101); b.box(.6,.5,1,10.8,"parw","parw"); b.T=None
b.cyl(or_-.4,11.7,12.7,"copg2","copg2",n=44); dm=or_-.5
for j in range(9):
    for i in range(48):
        a0,a1=6.28318*i/48,6.28318*(i+1)/48; e0,e1=j/9*1.5708,(j+1)/9*1.5708; mid=math.atan2(math.sin((a0+a1)/2+1.15),math.cos((a0+a1)/2+1.15))
        if abs(mid)*math.cos((e0+e1)/2)<.17 and j<8: continue
        g_=lambda e,a:(dm*math.cos(e)*math.cos(a),dm*math.cos(e)*math.sin(a),12.7+dm*.92*math.sin(e)); b.face([g_(e0,a0),g_(e0,a1),g_(e1,a1),g_(e1,a0)],"copg" if (i//4)%2 else "copg2",True)
b.cyl(dm-.6,12.6,12.75,"woodd","woodd",n=30); d9=(math.cos(-1.15),math.sin(-1.15)); [tube(b,[(d9[0]*dm*math.cos(t)*1.01-s*1.35*d9[1],d9[1]*dm*math.cos(t)*1.01+s*1.35*d9[0],12.75+dm*.93*math.sin(t)) for t in np.linspace(.02,1.35,9)],.17,"gold2",5) for s in (-1,1)]
tube(b,[(-d9[0]*2,-d9[1]*2,13.6),(d9[0]*6.6,d9[1]*6.6,18.4)],[.75,.95],"rockw",14); tube(b,[(d9[0]*6.5,d9[1]*6.5,18.32),(d9[0]*7.1,d9[1]*7.1,18.75)],1.05,"gold2",14); b.done("observatory"); solid+=[STORE.buffer(1.5),Point(ox_,oy_).buffer(or_+1)]
# ── the gates: three iron and glass arches between two clock towers
gx0,gy0=GATE; b=B(gx0,gy0)
for i in range(-3,4):
    if i==0: continue
    x=i*7.4-(3.7 if i>0 else -3.7)
for c_,w_,h_ in ((0,17,9.4),(-16.6,14.6,6.4),(16.6,14.6,6.4)):
    vault(b,w_,7.6,h_-1.2,w_*.21,"glassv","glassv2",cx=c_,axis="y",n=14,over=.35); [tube(b,[(c_-(w_/2+.35)*math.cos(t),-3.9,h_-1.2+(w_*.21+.08)*math.sin(t)),(c_-(w_/2+.35)*math.cos(t),3.9,h_-1.2+(w_*.21+.08)*math.sin(t))],.1,"green9",4,False) for t in np.linspace(.3,2.84,9)]
    for y in (-3.9,-1.3,1.3,3.9): tube(b,[(c_-(w_/2+.35)*math.cos(t),y,h_-1.2+(w_*.21+.1)*math.sin(t)) for t in np.linspace(0,math.pi,17)],.2,"green9",6,False); b.box(w_+.6,.3,h_-1.5,h_-1.15,"green9","green9",cx=c_,cy=y)
    [b.box(.36,8,h_-1.6,h_-1.1,"green9","green9",cx=c_+s*(w_/2+.2)) for s in (-1,1)]; tube(b,[(c_-(w_/2)*math.cos(t),-4.05,h_-1.2+(w_*.21-.5)*math.sin(t)) for t in np.linspace(0,math.pi,17)],.13,"gold2",5,False); [stick(b,(c_-(w_/2)*math.cos(t),-4.05,h_-1.2+(w_*.21-.5)*math.sin(t)),(c_-(w_/2+.3)*math.cos(t),-4.0,h_-1.2+(w_*.21)*math.sin(t)),.08,"gold2",4) for t in np.linspace(.2,2.94,13)]
for x in (-24,-16.6,-9,9,16.6,24): [ (b.box(.9,.9,0,1,"marble","marble",cx=x,cy=y),b.cyl(.24,1,5.2 if abs(x)>10 else 8.2,"green9","green9",cx=x,cy=y,n=8),b.box(.8,.8,4.9 if abs(x)>10 else 7.9,5.2 if abs(x)>10 else 8.3,"green9","gold2",cx=x,cy=y)) for y in (-3.7,3.7)]
for i in range(17): x=-22.8+i*2.85; b.box(.6,2.4,0,1.15,"alu","green9",cx=x,cy=0); b.box(.25,.25,1.15,1.7,"sblk","fl6" if i%4==0 else "neonc",cx=x,cy=-.7); stick(b,(x+.3,0,.85),(x+1.5,0,.85),.06,"alu",4)
for s in (-1,1):   # clock towers
    x=s*28.4; b.box(6,6,0,1,"marbled","marbled",cx=x); b.box(5.2,5.2,1,12.6,"par2","par2",cx=x); q=b.rect(5.2,5.2,x,0); corn(b,q,5.2,.6,.45,"parw"); corn(b,q,12.4,.9,.8,"parw"); [win(b,x,-2.6,z,1.5,2.4,"winlit","parw",1,True) for z in (1.6,6.6)]
    b.T=move(x,-2.65,10.7,0,0,90); b.cyl(1.35,-.05,.18,"gold2","gold2",n=24); b.cyl(1.1,.18,.24,"fl3","fl3",n=24); b.box(.12,.85,.24,.3,"sblk","sblk",cy=.35); b.box(.65,.12,.24,.3,"sblk","sblk",cx=.25); b.T=None
    b.hip(5.4,5.4,13.3,2.6,"copg",cx=x,o=.6,flat=.35); b.cyl(1.25,15.6,17.6,"parw","parw",cx=x,n=12); [b.box(.5,.12,15.9,17.2,"glassd","glassd",cx=x+1.22*math.cos(a),cy=1.22*math.sin(a)) for a in (4.71,)]; b.dome(1.5,17.6,1.6,"copg2",cx=x,n=16,k=5); b.cyl(.09,19.1,21.4,"gold2",cx=x,n=5); ball(b,x,0,19.4,.3,.3,.3,"gold2",7,5)
b.box(19,.6,9.6,12.3,"green9","green9",cy=-4.3); b.box(18.4,.1,9.8,12.1,"sgrn","sgrn",cy=-4.62); [b.box(19.2,.7,z,z+.22,"gold2","gold2",cy=-4.3) for z in (9.5,12.2)]; b.done("gate"); letter("ELEMENT EARTH",gx0,-gy0-4.72,10.3,1.75,0,"bulbs",d=.2)
b=B(gx0,gy0); earthball(b,0,-4.1,14.2,1.75,0,18); ring(b,0,-4.1,14.2,2.2,.13,"gold2",axis="x",n=26,m=5); [tube(b,[(s*.4,-4.1,12.4),(s*2.6,-4.1,13.1),(s*4.8,-4.1,12.5)],[.3,.55,.08],"land",7) for s in (-1,1)]; b.done("emblem"); solid.append(sbox(gx0-32,gy0-4.5,gx0+32,gy0+4.8))
for i,q in enumerate(WING):   # guest services and lockers
    x0,y0,x1,y1=q.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); r_=b.rect(w,d); b.prism(b.rect(w+.6,d+.6),0,.8,"marbled","marbled"); b.prism(r_,.8,6.2,"par0","whroof"); corn(b,r_,5.8,.8,.7,"parw"); n=6
    for j in range(n): x=-w/2+w/n*(j+.5); win(b,x,-d/2,1.4,2.0,2.7,"winlit" if j%2==0 else "glassd","parw",1,True)
    b.awning((-w/2+.6,-d/2-.1),(w/2-.6,-d/2-.1),5.2,1.9,.8,"sgrn","aw1"); b.hip(w,d,6.6,3.0,"copg",o=.9,flat=.25); b.box(3.4,3.4,8.6,10.6,"parw","parw"); b.wins(b.rect(3.4,3.4),8.9,10.3,1,1.1,"glassd",None,.6,.8); b.hip(3.4,3.4,10.6,1.7,"copg2",o=.5); b.cyl(.08,12.2,13.8,"gold2",n=5); [b.box(1.6,1.2,6.6+1.0,6.6+2.0,"parw","copg2",cx=s*w*.3,cy=-d*.33) for s in (-1,1)]; b.done("wing"); solid.append(q.buffer(1.4))
x0,y0,x1,y1=tix.bounds; w,d=x1-x0,y1-y0; b=B((x0+x1)/2,(y0+y1)/2); b.box(w,d*.62,0,3.6,"par2","whroof"); b.box(w+.4,d*.62+.4,0,.7,"marbled","marbled"); n=12
for j in range(n):
    x=-w/2+w/n*(j+.5); b.box(w/n*.72,.12,1.15,3.0,"winlit" if j%3 else "glassd","sblk",cx=x,cy=-d*.31-.06); b.box(w/n*.8,.6,.95,1.12,"parw","parw",cx=x,cy=-d*.31-.2); b.box(w/n*.5,.05,3.02,3.35,"sgrn","sgrn",cx=x,cy=-d*.31-.1)
[ (b.cyl(.2,0,4.1,"green9",cx=-w/2-.2+(w+.4)/8*j,cy=s*(d/2+.6),n=8)) for j in range(9) for s in (-1,1)]; b.hip(w+1,d+1.6,4.1,2.6,"copg",o=.7,flat=.2); [ (b.box(3,3,5.6,7.4,"parw","parw",cx=x),b.wins(b.rect(3,3,x,0),5.9,7.1,1,1,"winlit",None,.6,.8),b.hip(3,3,7.4,1.5,"copg2",cx=x,o=.45),b.cyl(.07,8.8,10.2,"gold2",cx=x,n=5)) for x in (-w*.33,0,w*.33)]; b.done("tickets"); solid.append(tix.buffer(1.2))
# the tram stop by the front plaza, for the Omni tram
x,y=STOP; b=B(x,y+.6); [b.cyl(.16,0,3.6,"green9",cx=u,cy=0,n=7) for u in (-9,-3,3,9)]; vault(b,20,3.6,3.5,.9,"glassv","glassv2",axis="x",n=8,over=.2,ribs="green9",every=2); [bench(b,u,.2) for u in (-6,0,6)]; b.box(20.5,.3,3.3,3.6,"green9","green9",cy=-1.9); b.done("tramstop"); solid.append(sbox(x-10,y-2,x+10,y+2.6)); 
b=B()
for i in range(3): b.box(6.8,2.4,.4,2.7,"gldl2" if "gldl2" in MATS else "glassd","roofw",cx=849+i*7.4,cy=-660); b.box(6.9,2.5,.4,1.25,"sgrn","sgrn",cx=849+i*7.4,cy=-660); b.box(7,2.6,2.7,3.05,"scrm","scrm",cx=849+i*7.4,cy=-660)
b.done("tramcars")
