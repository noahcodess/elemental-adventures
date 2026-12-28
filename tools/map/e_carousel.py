# ── Skyspinner Carousel: a round glass pavilion. Every pane is tinted a different color, golden ribs sweep out past the edge like petals, and winged animals ride underneath
TG=[f"tg{i}" for i in range(9)]
for i,c in enumerate(("#3f93d6","#8a68d2","#f083b2","#f7b13e","#49bfa0","#ec6455","#7fcdf0","#c59be8","#b7d95a")): M(f"tg{i}",c,.07,.10,.3,.03,spec=1,emit=.13)
M("pearl","#f7f3ff",.12,.05,.3,0,spec=1,emit=.1); M("gemb","#2f7fd0",.1,.05,.3,0,spec=1,emit=.2); M("ribg","#c99a3c",.3,.14,.5,.1,metal=.6,spec=.8)
QC=random.Random(12)
def tints(n,k):   # colors for n panes around and k panes out, never the same as a neighbor, never in rainbow order
    t=[[None]*k for _ in range(n)]
    for i in range(n):
        for j in range(k): bad={t[i-1][j] if i else None,t[i][j-1] if j else None,t[0][j] if i==n-1 else None,t[i-1][j-1] if i and j else None}; t[i][j]=QC.choice([c for c in TG if c not in bad])
    return t
def glassdisc(b,cx,cy,R,rc,ze,zc,n,k,ext,rib,orn=True):
    zr=lambda r:ze+(zc-ze)*(1-max(0,(r-rc)/(R-rc))**1.7) if r<=R else ze+(r-R)*.06+max(0,(r-R)/max(ext,.1))**2*.75; sw=lambda r:.20*max(0,(r-rc)/(R-rc))**1.8; P=lambda r,a,o=0:(cx+r*math.cos(a+sw(r)),cy+r*math.sin(a+sw(r)),zr(r)+o); rs=[rc+(R-rc)*q for q in np.linspace(0,1,k+1)]; T_=tints(n,k); st=6.28318/n
    for i in range(n):
        for j in range(k): a0,a1=i*st,(i+1)*st; am=(a0+a1)/2; b.face([P(rs[j+1],a0),P(rs[j+1],am),P(rs[j],am),P(rs[j],a0)],T_[i][j],True); b.face([P(rs[j+1],am),P(rs[j+1],a1),P(rs[j],a1),P(rs[j],am)],T_[i][j],True)
    b.fine=True; [tube(b,[P(r,q,.05) for q in np.linspace(0,6.28318,n*2+1)],.075,"ribg",4,False) for r in rs[1:-1]]; b.fine=False
    for i in range(n):   # the ribs: they start at the crown, follow the glass and curl out past the edge
        a=i*st; q=[P(r,a,.12) for r in list(np.linspace(rc-.2,R,8))+list(np.linspace(R,R+ext,5))[1:]]; m=len(q); tube(b,q,[rib*(1-.62*max(0,(t-6)/(m-7))) for t in range(m)],"ribg",6)
        if orn:   # a white petal with a jewel in it between every two ribs
            am=a+st/2; r0,r1=R-.24*(R-rc),R-.02; w=st*.30; pts=[P(r0,am,.14),P(r0+(r1-r0)*.45,am-w*.62,.14),P(r0+(r1-r0)*.8,am-w*.7,.14),P(r1,am,.14),P(r0+(r1-r0)*.8,am+w*.7,.14),P(r0+(r1-r0)*.45,am+w*.62,.14)]; b.face(pts,"pearl"); b.face(pts[::-1],"pearl"); g_=P(r0+(r1-r0)*.68,am,.2); ball(b,*g_,.34,.34,.16,TG[(i*5)%9],8,5)
def crown(b,cx,cy,r,z,h,n=12,pearl=1.1):
    b.cyl(r+.35,z-.35,z+.35,"ribg","ribg",cx=cx,cy=cy,n=32); T_=tints(n,4); k=4
    for j in range(k):
        a,c=j/k*1.4,(j+1)/k*1.4
        for i in range(n*2): t0,t1=6.28318*i/(n*2),6.28318*(i+1)/(n*2); f=lambda t,q:(cx+r*math.cos(q)*math.cos(t),cy+r*math.cos(q)*math.sin(t),z+.3+h*math.sin(q)); b.face([f(t0,a),f(t1,a),f(t1,c),f(t0,c)],T_[i//2][j],True)
    [tube(b,[(cx+r*math.cos(q)*math.cos(t),cy+r*math.cos(q)*math.sin(t),z+.36+h*math.sin(q)) for q in np.linspace(0,1.4,6)],.12,"ribg",5) for t in np.arange(0,6.28,6.28318/n)]
    b.cyl(r*.22,z+h*.95,z+h+.9,"ribg","ribg",cx=cx,cy=cy,n=14,r1=r*.13); ball(b,cx,cy,z+h+.7+pearl,pearl,pearl,pearl,"pearl",16,10); b.cyl(.13,z+h+.6+pearl*2,z+h+2.6+pearl*2,"goldh",cx=cx,cy=cy,n=6,r1=.03)
def daisyface(b,x,y,z,a,r,m,c):   # a big flower hung on the rim, facing out
    ta,tb=-math.sin(a),math.cos(a); [ball(b,x+ta*r*.62*math.cos(q),y+tb*r*.62*math.cos(q),z+r*.62*math.sin(q),r*.36,r*.36,r*.36,m,7,5) for q in np.arange(0,6.2,.785)]; ball(b,x+math.cos(a)*.25,y+math.sin(a)*.25,z,r*.34,r*.34,r*.34,c,8,6)
x,y,R_=CARO; b=B(x,y); b.cyl(R_+1.0,0,.45,"wcr","deck",n=56); b.cyl(R_+1.05,.40,.52,"goldh","goldh",n=56); b.cyl(R_+.4,.52,.62,"rb5","deck",n=56)
ze=8.0; glassdisc(b,0,0,R_,6.0,ze,12.4,24,4,3.7,.30); crown(b,0,0,5.8,12.4,3.5); b.done("skyspinner")
b=B(x,y); n=48
for k in range(n):   # the painted rim: waves of purple, teal and pink, a gold edge, and light bulbs all the way around
    a0,a1=6.28318*k/n,6.28318*(k+1)/n; am=(a0+a1)/2; r=R_+.25; m=("rb5","tg4","tg2")[(k//2)%3]; dz=.42*abs(math.sin(k*math.pi/4)),.42*abs(math.sin((k+1)*math.pi/4)); f=[(r*math.cos(a0),r*math.sin(a0),6.0-dz[0]),(r*math.cos(a1),r*math.sin(a1),6.0-dz[1]),(r*math.cos(a1),r*math.sin(a1),ze+.1),(r*math.cos(a0),r*math.sin(a0),ze+.1)]; b.face(f,m); b.face(f[::-1],m)
    tube(b,[(r*math.cos(a0)*1.004,r*math.sin(a0)*1.004,6.0-dz[0]),(r*math.cos(a1)*1.004,r*math.sin(a1)*1.004,6.0-dz[1])],.13,"goldh",5); [ball(b,(r+.12)*math.cos(q),(r+.12)*math.sin(q),z,.15,.15,.15,"bulbA",6,4) for q in (a0,am) for z in (6.28,7.75)]
    if k%4==1: daisyface(b,(r+.2)*math.cos(am),(r+.2)*math.sin(am),7.0,am,1.05,RB[(k//4*3)%6] if k%8==1 else "wpk","rb2" if (k//4*3)%6!=2 else "rb0")
    if k%2==0: b.cyl(.1,.6,ze,"goldh",cx=(R_-.7)*math.cos(a0),cy=(R_-.7)*math.sin(a0),n=6)
b.cyl(3.2,.6,ze+2,"goldh","goldh",n=16); [b.box(.9,.12,1.2,6.8,"winlit","goldh",cx=3.25*math.cos(a),cy=3.25*math.sin(a)) for a in np.arange(0,6.28,.785)]; b.done("rim_")
b=B(x,y)
for k in range(22):   # gryphons, sea horses and little dragons, two by two
    a=k*.2856+.1; q=(R_-1.7) if k%2 else R_-4.0; u,v=q*math.cos(a),q*math.sin(a); m=("rb5","wpk","tg4","rb4","rb2","tg7")[k%6]; b.cyl(.08,.6,ze,"goldh",cx=u,cy=v,n=5); b.T=move(u,v,2.1+.5*math.sin(k*2.1),math.degrees(a)+90); ball(b,0,0,0,1.05,.46,.5,m,9,6); tube(b,[(.7,0,.2),(1.2,0,1.05)],[.32,.24],m,7); ball(b,1.45,0,1.15,.42,.22,.24,m,7,5); [b.cyl(.1,-1.1,-.2,m,cx=c,cy=e,n=5) for c in (-.6,.6) for e in (-.2,.2)]; tube(b,[(-.9,0,.2),(-1.5,0,.5)],[.16,.05],RB[k%6],5); b.box(.6,.7,.3,.5,"goldh","goldh")
    for s in (-1,1): w_=[(-.5,s*.3,.4),(.5,s*.3,.5),(.2,s*1.5,1.5),(-.6,s*1.7,1.3)]; b.face(w_,RB[(k+2)%6]); b.face(w_[::-1],RB[(k+2)%6])
    b.T=None
b.done("riders"); solid.append(Point(x,y).buffer(R_+1.2)); SKYR=R_
# the round hall on the side where the line waits, and a little ticket turret between the two
lx,ly,lr=LOBE; b=B(lx,ly); b.cyl(lr+.5,0,.4,"wcr","deck",n=40); [b.cyl(.16,.4,5.6,"goldh",cx=(lr-.5)*math.cos(a),cy=(lr-.5)*math.sin(a),n=7) for a in np.arange(.2,6.4,.5236)]; [ball(b,(lr+.1)*math.cos(a),(lr+.1)*math.sin(a),5.35,.14,.14,.14,"bulbA",6,4) for a in np.arange(0,6.28,.1309)]; tube(b,[((lr+.05)*math.cos(a),(lr+.05)*math.sin(a),5.6) for a in np.linspace(0,6.2832,41)],.2,"goldh",5,False)
glassdisc(b,0,0,lr,2.9,5.7,8.3,14,3,1.5,.2); crown(b,0,0,2.7,8.3,1.7,8,.62); b.done("lobe"); solid.append(Point(lx,ly).buffer(lr+1.0))
tx_,ty_=883.4,355.8; b=B(tx_,ty_); b.cyl(2.5,0,5.6,"wcr","wcr",n=16); b.cyl(2.6,0,.8,"rb5","rb5",n=16); [b.box(1.3,.2,1.6,3.8,"winlit","goldh",cx=2.45*math.cos(a),cy=2.45*math.sin(a)) for a in (-1.57,-.6,-2.5)]; glassdisc(b,0,0,3.2,.7,5.6,8.6,10,2,.7,.12,False); ball(b,0,0,9.2,.6,.6,.6,"pearl",10,7); b.cyl(.08,9.6,10.9,"goldh",n=5,r1=.02); b.done("turret_"); solid.append(Point(tx_,ty_).buffer(3.4))
# the red mesh fence with gear-topped posts, the way it looks in the picture, with the flower beds inside it
FR_=23.6; b=B(); b.fine=True; opn=U([CENT.buffer(3.9),CEXT.buffer(3.5),Point(lx,ly).buffer(lr+1.4),Point(tx_,ty_).buffer(3.6),TEA.buffer(.6)]); pts=[(a,x+FR_*math.cos(a),y+FR_*math.sin(a)) for a in np.arange(0,6.28318,6.28318/52)]
for i,(a,u,v) in enumerate(pts):
    if opn.contains(Point(u,v)): continue
    m=("rb4","rb2","rb3","rb5")[i%4]; b.cyl(.17,0,1.7,m,cx=u,cy=-v,n=7); T0=move(u,-v,1.75,0,0,0); b.cyl(.42,1.6,2.05,m,m,cx=u,cy=-v,n=10); [b.box(.2,.2,1.66,2.0,m,m,cx=u+.48*math.cos(q),cy=-v+.48*math.sin(q)) for q in np.arange(0,6.2,1.047)]
    a2,u2,v2=pts[(i+1)%52]
    if opn.contains(Point(u2,v2)) or opn.contains(Point((u+u2)/2,(v+v2)/2)): continue
    [tube(b,[(u,-v,z),(u2,-v2,z)],.09,"rb0",5,False) for z in (.35,1.35)]; f=[(u,-v,.4),(u2,-v2,.4),(u2,-v2,1.3),(u,-v,1.3)]; b.face(f,"cred"); b.face(f[::-1],"cred")
b.done("meshfence"); solid.append(Point(x,y).buffer(FR_+.35).difference(Point(x,y).buffer(FR_-.35)).difference(opn))
