# ═════════ the club: modern Art Deco. Cream stone, tall windows between pillars, black and emerald green, and gold on every edge
from arena import flatsign
M("dcr","#f7efdd",.75,.04,.3,.12,emit=.26); M("dcr2","#e6dabf",.8,.06,.3,.15); M("dst","#fbf8ef",.65,.03,emit=.28); M("dpil","#f7ecd2",.6,.03,emit=.45); M("dblk","#24272d",.4,.1,.3,.05,spec=.6); M("dgreen","#1d6350",.5,.10,.3,.1,spec=.5); M("dgreenr","#2a7a63",.5,.12,.3,.45,"seam",.6,spec=.5); M("dgreenc","#2a7a63",.5,.12,.3,.45,"row",.6,spec=.5)
M("dgold","#e9b341",.32,.10,.4,.05,metal=.15,spec=.8,emit=.16); M("dgold2","#cf9630",.34,.12,.4,.05,metal=.15,spec=.8,emit=.10); M("dgold3","#f8dc8e",.3,.06,.4,.05,spec=.8,emit=.22); M("dglow","#fff0c2",.4,0,1,0,emit=1.1); M("dwin","#2c5668",.08,.18,.4,0,spec=1); M("dwin2","#4d8796",.08,.18,.4,0,spec=1); M("dwarm","#ffd68c",.3,.10,.5,0,emit=.38); M("dgls","#a7dbe0",.05,.12,.3,0,spec=1); M("dgls2","#6fb9c6",.05,.12,.3,0,spec=1)
M("droof","#ded3bb",.9,.08,.3,.2); M("droof2","#c8bc9f",.9,.1,.3,.25); M("dasph","#7b7f86",.92,.12,.3,.2); M("dterr","#d9b98f",.85,.1,.6,.25,"row",.9); M("dturf","#6fb648",1,.2,.8,.5); M("dnavy","#26406b",.55,.1)
solid=[]; DQ=random.Random(21); BC=lambda P:[(x,-y) for x,y in P]
def ccwb(poly): P=BC(list(poly.exterior.coords)[:-1]); a=sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))); return P if a>0 else P[::-1]
def off(p,q,t,o,z): d=math.dist(p,q) or 1; ux,uy=(q[0]-p[0])/d,(q[1]-p[1])/d; return (p[0]+ux*t+uy*o,p[1]+uy*t-ux*o,z)
def slabq(b,p,q,t0,t1,o0,o1,z0,z1,side,top=None): b.prism([off(p,q,t0,o0,0)[:2],off(p,q,t0,o1,0)[:2],off(p,q,t1,o1,0)[:2],off(p,q,t1,o0,0)[:2]],z0,z1,side,top or side)
def dwall(b,p,q,H,fl,z0=0,step=4.4,warm=.42,wall="dcr",pil="dst"):   # pillars, tall glass, gold panels between the floors
    L=math.dist(p,q); b.face([off(p,q,0,0,z0),off(p,q,L,0,z0),off(p,q,L,0,H),off(p,q,0,0,H)],wall)
    if L<2.6:   # on a curve: long ribbons of glass and gold speed lines
        fh=(H-z0)/fl
        for f in range(fl): b.face([off(p,q,0,.06,z0+f*fh+.9),off(p,q,L,.06,z0+f*fh+.9),off(p,q,L,.06,z0+f*fh+fh-.8),off(p,q,0,.06,z0+f*fh+fh-.8)],"dwarm" if DQ.random()<warm else DQ.choice(("dwin","dwin2"))); [b.face([off(p,q,0,.16,z),off(p,q,L,.16,z),off(p,q,L,.16,z+.16),off(p,q,0,.16,z+.16)],"dgold") for z in (z0+f*fh+.5,z0+f*fh+fh-.55)]
        return
    n=max(1,round(L/step)); w=L/n; top=H-1.35; fh=(top-z0-.4)/fl
    for i in range(n):
        a,c=i*w+.62,(i+1)*w-.62
        for f in range(fl):
            y0=z0+.4+f*fh; m="dwarm" if DQ.random()<warm else DQ.choice(("dwin","dwin","dwin2")); b.face([off(p,q,a,.07,y0+.55),off(p,q,c,.07,y0+.55),off(p,q,c,.07,y0+fh),off(p,q,a,.07,y0+fh)],m)
            if f: b.face([off(p,q,a,.12,y0-.02),off(p,q,c,.12,y0-.02),off(p,q,c,.12,y0+.55),off(p,q,a,.12,y0+.55)],"dgold2"); b.face([off(p,q,(a+c)/2-.4,.16,y0+.02),off(p,q,(a+c)/2+.4,.16,y0+.02),off(p,q,(a+c)/2,.16,y0+.5)],"dgold3")
        m_=(a+c)/2; slabq(b,p,q,m_-.07,m_+.07,.05,.2,z0+.5,top,"dblk")
    for i in range(n+1): t=min(L-.42,max(.42,i*w)); slabq(b,p,q,t-.42,t+.42,-.1,.62,z0,H-.7,pil); slabq(b,p,q,t-.5,t+.5,-.1,.74,H-1.15,H-.75,"dgold")
def dmass(b,poly,H,fl=2,z0=0,step=4.4,warm=.42,roof="droof",par=.9,cap="dgold",walls=True,wall="dcr"):
    P=ccwb(poly)
    if walls: [dwall(b,p,q,H,fl,z0,step,warm,wall) for p,q in zip(P,P[1:]+P[:1])]
    else: block(b,poly,z0,H,wall,wall)
    block(b,poly.buffer(.55,join_style=2),H-.72,H,"dst","dst"); plate(b,poly.buffer(.4,join_style=2),H+.03,roof); r=poly.buffer(.6,join_style=2); block(b,r.difference(poly.buffer(-.35,join_style=2)),H-.1,H+par,"dst",cap)
def rl(b,pts,z,w=.35,m="dgold"): plate(b,LineString(pts).buffer(w/2,cap_style=2,join_style=2),z,m)
def frames(b,poly,z,ds,w=.32,m="dgold"):   # gold outlines set in a flat roof
    for d in ds:
        q=poly.buffer(-d,join_style=2)
        for s in polys(q): plate(b,s.difference(s.buffer(-w,join_style=2)),z,m)
def fan(b,x,y,r,z,a0=0,a1=180,n=9,c=("dgold","dcr2"),r0=.18):   # half a sun, flat on the roof
    for i in range(n): A=np.radians(np.linspace(a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n,5)); rr=r*(1 if i%2==0 else .86); plate(b,PC([(x+rr*math.cos(t),y+rr*math.sin(t)) for t in A]+[(x+r*r0*math.cos(t),y+r*r0*math.sin(t)) for t in A[::-1]]),z,c[i%2])
def sky(b,x,y,w,d,z,h=1.2,ax="x"):   # a raised glass roof light with gold ribs
    q=sbox(x-w/2,y-d/2,x+w/2,y+d/2); block(b,q.buffer(.35,join_style=2),z,z+.7,"dst","dgold"); n=max(2,int((w if ax=="x" else d)/1.6))
    for i in range(n):
        u0,u1=i/n,(i+1)/n; m="dgls" if i%2 else "dgls2"
        if ax=="x": xa,xb=x-w/2+w*u0+.06,x-w/2+w*u1-.06; b.face([(xa,-y-d/2,z+.75),(xb,-y-d/2,z+.75),(xb,-y,z+.75+h),(xa,-y,z+.75+h)],m); b.face([(xb,-y+d/2,z+.75),(xa,-y+d/2,z+.75),(xa,-y,z+.75+h),(xb,-y,z+.75+h)],m)
        else: ya,yb=-y-d/2+d*u0+.06,-y-d/2+d*u1-.06; b.face([(x+w/2,ya,z+.75),(x+w/2,yb,z+.75),(x,yb,z+.75+h),(x,ya,z+.75+h)],m); b.face([(x-w/2,yb,z+.75),(x-w/2,ya,z+.75),(x,ya,z+.75+h),(x,yb,z+.75+h)],m)
    stick(b,(x-w/2,-y,z+.8+h),(x+w/2,-y,z+.8+h),.13,"dgold",5) if ax=="x" else stick(b,(x,-y-d/2,z+.8+h),(x,-y+d/2,z+.8+h),.13,"dgold",5)
def gdome(b,x,y,r,z,h,n=20,m=("dgls","dgls2"),k=6,rib="dgold"):   # glass dome with gold ribs
    for i in range(n):
        a0,a1=i*2*math.pi/n,(i+1)*2*math.pi/n
        for j in range(k): e0,e1=j/k*1.5708,(j+1)/k*1.5708; p=lambda a,e:(x+r*math.cos(e)*math.cos(a),-y+r*math.cos(e)*math.sin(a),z+h*math.sin(e)); b.face([p(a0,e0),p(a1,e0),p(a1,e1),p(a0,e1)] if j<k-1 else [p(a0,e0),p(a1,e0),p(a0,e1)],m[(i+j)%2],True)
        if i%2==0: tube(b,[(x+r*1.01*math.cos(e)*math.cos(a0),-y+r*1.01*math.cos(e)*math.sin(a0),z+h*1.01*math.sin(e)) for e in np.linspace(0,1.5,8)],.13,rib,5,False)
    ring(b,x,-y,z,r+.1,.28,rib,n=2*n,m=5); b.cyl(.55,z+h-.2,z+h+.5,rib,rib,cx=x,cy=-y,n=12); b.cyl(.22,z+h+.5,z+h+2.6,rib,rib,cx=x,cy=-y,n=8,r1=.04)
PB=B()
def pillar(b,x,y,h,r=.62,z=0): b=PB; b.box(r*2.7,r*2.7,z,z+.6,"dst","dst",cx=x,cy=-y); b.box(r*1.75,r*1.75,z+.6,z+h-.9,"dpil","dpil",cx=x,cy=-y); b.box(r*2.3,r*2.3,z+h-1.1,z+h-.45,"dgold","dgold",cx=x,cy=-y); b.box(r*2.8,r*2.8,z+h-.45,z+h,"dst","dst",cx=x,cy=-y)
JB=B()
def jets(b,x,y,h=2.6,r=1.3,n=8): b=JB; [tube(b,[(x+r*k/6*math.cos(a),-y+r*k/6*math.sin(a),.35+h*math.sin((.32+.68*k/6)*3.1416)) for k in range(7)],.09,"sprayw" if "sprayw" in MATS else "white",4,False) for a in np.arange(0,6.28,6.2832/n)]; tube(b,[(x,-y,.3),(x,-y,h+1.4)],[.18,.05],"sprayw" if "sprayw" in MATS else "white",5,False)
M("sprayw","#f2fbff",.4,0,1,0,emit=.35)
# ── carts and mini trams
def gcart(body,roof):
    b=B(); b.box(2.5,1.25,.35,.85,body,body); b.box(.9,1.2,.85,1.1,"dst","dst",cx=.05); b.box(.18,1.2,1.0,1.6,"dst","dst",cx=-.45); [b.cyl(.05,.8,2.0,"dblk",cx=x,cy=y,n=4) for x in (-.95,.85) for y in (-.55,.55)]; b.box(2.1,1.35,2.0,2.14,roof,roof); [b.box(.42,1.4,.1,.45,"rubber","rubber",cx=x) for x in (-.8,.8)]; b.box(.35,.9,.9,1.6,"dblk","dblk",cx=-1.1); b.cyl(.2,1.1,1.75,DQ.choice(("blue","flred","dst")) if 0 else "dnavy",cx=.05,cy=.3,n=6); return b.done("cart",True)
def tram(body,roof):
    b=B()
    for i in range(3): x=(i-1)*2.75; b.box(2.5,1.6,.35,.95,body,"dst",cx=x); [b.box(.2,1.5,.95,1.55,"dst","dst",cx=x+q) for q in (-.9,.2)]; [b.box(.45,1.7,.1,.45,"rubber","rubber",cx=x+q) for q in (-.7,.7)]; b.box(2.62,1.85,2.15,2.32,roof,roof,cx=x); b.box(2.62,.12,2.1,2.4,"dgold","dgold",cx=x,cy=-.93); b.box(2.62,.12,2.1,2.4,"dgold","dgold",cx=x,cy=.93); [b.cyl(.05,.9,2.15,"dgold",cx=x+q,cy=s*.75,n=4) for q in (-1.1,1.1) for s in (-1,1)]
    return b.done("tram",True)
GCT=[gcart("dgreen","dst"),gcart("dst","dcr"),gcart("dgreen","dcr"),gcart("dnavy","dst")]; TRM=[tram("dgreen","dst"),tram("dcr","dgreen")]
# ═════════ the parking garage: two levels around a garden, low enough that nobody sees it from the course
b=B(); H=4.4; COURT=sbox(74,100,167,122).buffer(-3).buffer(3); DECK=GAR.difference(COURT); solid.append(GAR.buffer(1.5)); block(b,DECK.buffer(-1.4),0,H-.8,"dark","dark"); block(b,DECK,H-.9,H,"dst","dasph")
for ring_ in (GAR,):
    P=ccwb(GAR.simplify(.05))
    for p,q in zip(P,P[1:]+P[:1]):
        L=math.dist(p,q); b.face([off(p,q,0,.05,H-.95),off(p,q,L,.05,H-.95),off(p,q,L,.05,H+1.1),off(p,q,0,.05,H+1.1)],"dcr"); b.face([off(p,q,L,-.35,H),off(p,q,0,-.35,H),off(p,q,0,-.35,H+1.1),off(p,q,L,-.35,H+1.1)],"dcr"); b.face([off(p,q,0,.12,H+1.1),off(p,q,L,.12,H+1.1),off(p,q,L,-.42,H+1.1),off(p,q,0,-.42,H+1.1)],"dgold")
        if L>6: n=round(L/5.4); [slabq(b,p,q,(i+.5)*L/n-.4,(i+.5)*L/n+.4,-.2,.7,0,H+1.7,"dst","dgold") for i in range(n)]; [b.face([off(p,q,i*L/n+.7,.1,H-.5),off(p,q,(i+1)*L/n-.7,.1,H-.5),off(p,q,(i+1)*L/n-.7,.1,H+.5),off(p,q,i*L/n+.7,.1,H+.5)],"dgreen") for i in range(n)]
block(b,COURT.buffer(.9).difference(COURT),H,H+1.1,"dcr","dgold"); GCARS=[]; NSP=0; ysr=[50.6,68.4,86.2,135.8,153.6,171.4]
for r_,y in enumerate(ysr):   # rows of spaces, with a planted strip down the middle
    x0,x1=34.5,206.5; b.box(x1-x0,1.7,H,H+.55,"dst","hedge",cx=(x0+x1)/2,cy=-y); n=int((x1-x0)/2.75); w=(x1-x0)/n
    for i in range(n+1): [b.box(.16,4.8,H+.01,H+.03,"dst","dst",cx=x0+i*w,cy=-(y+s*3.4)) for s in (-1,1)]
    for i in range(n):
        for s in (-1,1):
            NSP+=1
            if DQ.random()<.58: GCARS.append((x0+(i+.5)*w,y+s*3.3,0 if DQ.random()<.5 else math.pi))
for x in (52,190):   # and beside the garden
    for y in np.arange(103,121,2.75): NSP+=1; b.box(5,.16,H+.01,H+.03,"dst","dst",cx=x,cy=-y); GCARS.append((x,y+1.4,math.pi/2)) if DQ.random()<.6 else None
for y in (68.4,153.6):   # deco shades with solar panels
    for i in range(5): x=52+i*34.4; q=sbox(x-13,y-5.6,x+13,y+5.6).buffer(-3).buffer(3); block(b,q,H+3.2,H+3.5,"dst","dst"); block(b,q.buffer(.2).difference(q.buffer(-.4)),H+3.15,H+3.75,"dgold","dgold"); [b.box(4.4,8.6,H+3.5,H+3.62,"pvn","pvn",cx=x+(k-2)*4.8,cy=-y) for k in range(5)]; [b.cyl(.2,H,H+3.2,"dgold",cx=x+s*9,cy=-y,n=7) for s in (-1,1)]
for x,y in ((40,60),(201,60),(40,162),(201,162),(120.5,52)) and ((33,96),(208,96),(33,126),(208,126)):   # stair and elevator towers
    q=sbox(x-3.4,y-3.4,x+3.4,y+3.4); dmass(b,q,H+5.0,1,H,6,.8); block(b,q.buffer(-1.4,join_style=2),H+5,H+6.6,"dcr","dst"); block(b,q.buffer(-2.3,join_style=2),H+6.6,H+7.8,"dgold","dgold")
b.done("garage"); [put(PM_,x,y,1,x,0,ix=1) for PM_,x,y in ()]
CRG=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal","white","metal")]; [put(DQ.choice(CRG),x,y,1,a,H) for x,y,a in GCARS]; b=B(); block(b,COURT.buffer(-.5),0,.5,"dst","dturf"); b.box(60,2.6,.5,.7,"dst","dcr",cx=120.5,cy=-111); b.cyl(4.2,.5,1.2,"dst","dst",cx=120.5,cy=-111,n=28); b.cyl(3.6,1.2,1.25,"pools","pools",cx=120.5,cy=-111,n=28); b.done("court")
PG=[palm(400+i) for i in range(4)]; SG=[shrub(410+i) for i in range(3)]; [put(PG[i%4],80+i*8.2,105+(i%2)*12,1.0,i,.5,ix=1) for i in range(11) if abs(80+i*8.2-120.5)>6]; [put(SG[i%3],77+i*1.6,103.4 if i%2 else 118.8,.9,i,.5,ix=1) for i in range(54)]; print("garage spaces",NSP*2)
# ═════════ the arrival circle: a golden golf ball on its tee, in a round fountain
x,y=ARC; b=B(); b.cyl(8.4,0,1.0,"dst","dst",cx=x,cy=-y,n=56); ring(b,x,-y,1.02,8.3,.2,"dgold",n=56,m=5); b.cyl(7.6,1.0,1.05,"poolb","poolm",cx=x,cy=-y,n=56); b.cyl(4.2,1,1.9,"dst","dst",cx=x,cy=-y,n=40); ring(b,x,-y,1.92,4.1,.16,"dgold",n=40,m=5); b.cyl(3.7,1.9,1.95,"pools","pools",cx=x,cy=-y,n=40); b.cyl(1.5,1.9,3.0,"dblk","dgold",cx=x,cy=-y,n=20)
b.cyl(.55,3,8.2,"dgold","dgold",cx=x,cy=-y,n=16,r1=.7); b.cyl(.7,8.2,9.6,"dgold","dgold",cx=x,cy=-y,n=20,r1=2.0); ball(b,x,-y,11.6,2.9,2.9,2.9,"dgold3",26,18)
for i in range(1,12):   # dimples
    e=-1.2+i*.22; m_=max(4,int(13*math.cos(e))); [ball(b,x+2.86*math.cos(e)*math.cos(a+i*.3),-y+2.86*math.cos(e)*math.sin(a+i*.3),11.6+2.86*math.sin(e),.26,.26,.26,"dgold2",6,4) for a in np.arange(m_)*2*math.pi/m_]
for a in np.arange(0,6.28,.3927): tube(b,[(x+(7.0-3.0*k/6)*math.cos(a),-y+(7.0-3.0*k/6)*math.sin(a),1.1+3.0*math.sin(k/6*3.1416)) for k in range(7)],.12,"sprayw",4,False)
b.done("ball fountain").pass_index=1; solid.append(Point(ARC).buffer(8.8))
# ═════════ the entrance pavilion: a long walk under a glass vault, rows of pillars, water and palms on both sides
b=B(); cx=203.5; y0,y1=211.5,256.0; hp_=9.2; b.box(14,y1-y0,0,.35,"dst","dcr",cx=cx,cy=-(y0+y1)/2); solid.append(sbox(191.5,210,215.5,257))
[b.box(.5,y1-y0-1,.36,.4,"dgold","dgold",cx=cx+s*4.4,cy=-(y0+y1)/2) for s in (-1,1)]
YP_=np.linspace(y0+11.5,y1-3.0,4)
for y in YP_:
    for s in (-1,1): pillar(b,cx+s*11.2,y,hp_+2.4,1.15); ball(b,cx+s*11.2,-y,hp_+3.9,1.35,1.35,1.35,"dgold3",14,9)
for s in (-1,1): b.box(1.7,y1-y0,hp_,hp_+1.1,"dst","dcr",cx=cx+s*6.1,cy=-(y0+y1)/2); b.box(.3,y1-y0+.2,hp_+1.0,hp_+1.35,"dgold","dgold",cx=cx+s*6.95,cy=-(y0+y1)/2); b.box(1.1,y1-y0-4,hp_+.9,hp_+1.7,"dst","dgold",cx=cx+s*10.4,cy=-(y0+y1)/2-1.0) if 0 else None
n=26
for i in range(n):   # the vault
    ya,yb=y0+(y1-y0)*i/n+.08,y0+(y1-y0)*(i+1)/n-.08
    for k in range(8): a0,a1=k/8*math.pi,(k+1)/8*math.pi; b.face([(cx+5.4*math.cos(a0),-ya,hp_+1+3.4*math.sin(a0)),(cx+5.4*math.cos(a1),-ya,hp_+1+3.4*math.sin(a1)),(cx+5.4*math.cos(a1),-yb,hp_+1+3.4*math.sin(a1)),(cx+5.4*math.cos(a0),-yb,hp_+1+3.4*math.sin(a0))][::-1],"dgls" if (i+k)%2 else "dgls2",True)
    if i%3==0: tube(b,[(cx+5.45*math.cos(a),-ya,hp_+1.05+3.45*math.sin(a)) for a in np.linspace(0,math.pi,13)],.16,"dgold",5,False)
tube(b,[(cx,-y0,hp_+4.55),(cx,-y1,hp_+4.55)],.2,"dgold",6)
for s in (-1,1): b.box(4.2,4.2,0,14.6,"dst","dcr",cx=cx+s*11.2,cy=-(y0+1.2)); b.box(4.8,4.8,14.6,15.2,"dgold","dgold",cx=cx+s*11.2,cy=-(y0+1.2)); b.box(2.8,2.8,15.2,17.4,"dst","dcr",cx=cx+s*11.2,cy=-(y0+1.2)); b.cyl(1.0,17.4,20.4,"dgold3","dgold3",cx=cx+s*11.2,cy=-(y0+1.2),n=10,r1=.08)
for w,h_,d in ((18.2,12.4,3.0),(11,14.6,3.0),(5,16.6,3.0)): b.box(w,d,10.2,h_,"dst","dcr",cx=cx,cy=-(y0+1.2)); b.box(w+.3,d+.3,h_-.5,h_,"dgold","dgold",cx=cx,cy=-(y0+1.2)); b.box(w-.8,d-.8,h_,h_+.05,"dst","dcr",cx=cx,cy=-(y0+1.2))
b.done("pavilion"); b=B()
for q in POOLS:
    block(b,q.buffer(.8),0,.55,"dst","dst"); plate(b,q,.6,"pools"); plate(b,q.buffer(-1.0),.62,"poolm"); plate(b,q.buffer(-2.2),.64,"poolb"); solid.append(q.buffer(1.0)); x0,y0_,x1,y1_=q.bounds; frames(b,q.buffer(.75),.58,(0,),.2)
    if y1_-y0_>x1-x0: [jets(b,(x0+x1)/2,y) for y in np.arange(y0_+4,y1_-2,6.4)]
    else: [jets(b,x,(y0_+y1_)/2,2.0,1.0) for x in np.arange(x0+3,x1-1,5)]
b.done("pools")
# ═════════ the lobby: stepped like a crown around a great glass dome (the chandeliers hang right under it)
b=B(); solid.append(LOB.buffer(1.8)); dmass(b,LOB,11.4,2,warm=.6); ZR=11.45; frames(b,LOB,ZR,(1.6,2.5))
cx,cy=203.5,274.5
for r,z0,z1 in ((19.5,11.4,14.2),(16.2,14.2,16.8),(13.2,16.8,19.0)): q=Point(cx,cy).buffer(r/math.cos(math.pi/8),2) if 0 else aff.rotate(Point(cx,cy).buffer(r,2),22.5); q=q.intersection(sbox(cx-14.3,cy-20,cx+14.3,cy+20)); dmass(b,q,z1,1,z0,3.4,.75,roof="droof",par=.35)
b.cyl(10.8,19,20.2,"dst","dgold",cx=cx,cy=-cy,n=48); gdome(b,cx,cy,10.2,20.2,7.2,n=24)
for k in range(8): a=k*math.pi/4+math.pi/8; x,y=cx+12.2*math.cos(a),cy+12.2*math.sin(a); b.box(1.2,1.2,18.8,22.4,"dst","dgold",cx=x,cy=-y); b.cyl(.5,22.4,24.2,"dgold3","dgold3",cx=x,cy=-y,n=8,r1=.05)
for x in (140,157,174): fan(b,x,291.5,7.6,ZR+.05,180,360,11)
sky(b,157,265,50,7.4,ZR,1.8); [b.ac(134+i*5.2,-258.6,ZR,2.6,2,1.2) for i in range(4)]
[block(b,sbox(x-6,273.4,x+6,278.6).buffer(-2).buffer(2),ZR,ZR+.9,"dst","dturf") for x in (140,157,174)]
b.done("lobby")
# ═════════ The Range: three floors of hitting bays that open to the field
b=B(); HR=13.2; x0,y0,x1,y1=RNG.bounds; solid.append(RNG.buffer(1.5)); b.box(x1-x0,y1-y0-5,0,HR,"dcr","droof",cx=(x0+x1)/2,cy=-(y0+(y1-y0-5)/2)); fh=4.2; NB=60; w=(x1-x0)/NB
for f in range(3):
    z=.3+f*fh; b.box(x1-x0+1,6.6,z-.35,z,"dst","dturf",cx=(x0+x1)/2,cy=-(y1-2.6)); b.box(x1-x0+1.2,.3,z-.4,z+.12,"dgold","dgold",cx=(x0+x1)/2,cy=-(y1+.75))
    for i in range(NB):
        a=x0+i*w; m=DQ.random(); b.face([(a+.12,-(y1-5.0)+-.05,z+.1),(a+w-.12,-(y1-5.0)-.05,z+.1),(a+w-.12,-(y1-5.0)-.05,z+3.5),(a+.12,-(y1-5.0)-.05,z+3.5)],"dwarm" if m<.62 else "dwin"); b.box(.14,4.6,z,z+3.2,"dblk","dblk",cx=a,cy=-(y1-2.6)); b.box(1.1,1.1,z,z+.08,"dgreen","dgreen",cx=a+w/2,cy=-(y1-.9))
        if DQ.random()<.5: b.cyl(.24,z,z+1.2,DQ.choice(("blue","red","white","yellow","navy","teal")),cx=a+w/2+.3,cy=-(y1-1.1),n=6); ball(b,a+w/2+.3,-(y1-1.1),z+1.42,.2,.2,.23,DQ.choice(("peach","woodd","sandy")),6,4)
b.box(x1-x0+2.4,8.6,HR,HR+.7,"dst","droof",cx=(x0+x1)/2,cy=-(y1-3)); b.box(x1-x0+2.6,.35,HR-.1,HR+.95,"dgold","dgold",cx=(x0+x1)/2,cy=-(y1+1.3)); block(b,RNG.buffer(.5,join_style=2).difference(RNG.buffer(-.4,join_style=2)),HR-.1,HR+.9,"dst","dgold")
for i in range(0,NB+1,6): a=x0+i*w; b.box(1.1,1.2,0,HR+2.0,"dst","dgold",cx=a,cy=-(y1+.7)); b.box(.5,1.3,1,HR+1.4,"dgold2","dgold",cx=a,cy=-(y1+.75))
rl(b,[(x0+4,308),(x0+4,300),(x1-4,300),(x1-4,308)],HR+.04); Z=HR+.72
for i in range(33): a=x0+4+i*6; rl(b,[(a,y1+.2),(a+3,y1-5.8),(a+6,y1+.2)],Z+.02,.3) if a+6<x1-2 else None
for i in range(11): a=x0+12+i*17.6; sky(b,a,304.6,9,4.6,HR,1.2) if abs(a-124)>18 else None
q=sbox(108,299.5,140,312); block(b,q,HR,HR+.4,"dst","dterr"); b.box(9,4,HR+.4,HR+3.4,"dblk","dgreen",cx=124,cy=-302.4); b.box(10,5,HR+3.4,HR+3.8,"dgold","dst",cx=124,cy=-302.4); UMD=[umbrella("dgreen","dst"),umbrella("dst","dgold")]; [put(UMD[(i+j)%2],111+i*4.4,306.5+j*3.6,.95,i,HR+.4) for i in range(7) for j in range(2)]
b.done("range"); b=B(); b.box(32,1.0,HR+.5,HR+8.4,"dblk","dgold",cx=124,cy=-(y1+1.0)); flatsign("g_range",124,y1+1.55,31.6,HR+.9,HR+8.2,.4)
for l,st in ((LineString([(22,330),(22,551),(226,551),(226,330)]),17),):   # poles and nets around the field
    P=[l.interpolate(t).coords[0] for t in np.arange(0,l.length+.1,l.length/round(l.length/st))]
    for x,y in P: b.cyl(.22,0,15,"dblk",cx=x,cy=-y,n=6,r1=.14); ball(b,x,-y,15.2,.42,.42,.42,"dgold",8,5)
    for p,q in zip(P,P[1:]): [tube(b,[(p[0],-p[1],z),((p[0]+q[0])/2,-(p[1]+q[1])/2,z-s_),(q[0],-q[1],z)],.05,"dblk",3,False) for z,s_ in ((14.8,.7),(9.6,.4),(4.6,.3))]
for (x,y,r_),c_ in zip(TGT,TC_): [ring(b,x,-y,.18,r_*k,.2,"dglow",n=36,m=4) for k in (1.0,.54)]; b.cyl(.1,0,4.4,"white",cx=x,cy=-y,n=5); b.face([(x,-y,4.4),(x+2.2,-y,3.8),(x,-y,3.1)],"dgold"); b.face([(x,-y+.02,4.4),(x,-y+.02,3.1),(x+2.2,-y+.02,3.8)],"dgold")
b.done("range field")
# ═════════ the clubhouse
b=B(); solid+=[CLB.buffer(2.2),PRO.buffer(1.6),CART.buffer(1.6),TER.buffer(1.6)]; HW=9.6
for s,xa,xb in ((-1,303,336),(1,380,413)):   # two wings with round ends
    q=sbox(xa,162,xb,199); c_=(xa if s<0 else xb); e=aff.scale(Point(c_+(-s)*18.5,180.5).buffer(1,24),18.5,18.5); w_=U([sbox(min(c_-s*18.5,xb if s<0 else xa),162,max(c_-s*18.5,xb if s<0 else xa),199),e]).buffer(0); dmass(b,w_,HW,2,warm=.5); z=HW+.05; frames(b,w_,z,(1.4,2.1)); fan(b,c_-s*17,180.5,12.6,z+.02,90 if s<0 else -90,270 if s<0 else 90,13); sky(b,c_-s*26.5,180.5,7,22,HW,1.6,"y"); [b.ac(c_-s*(20+i*3.4),-165.8,HW,2.4,1.8,1.1) for i in range(3)]
MID_=sbox(334,156,382,201); dmass(b,MID_,14.6,3,warm=.55); z=14.65; frames(b,MID_,z,(1.4,2.3))
for i,(w,d,h0,h1) in enumerate(((34,30,14.6,18.2),(25,22,18.2,21.6),(17,15,21.6,24.6))): q=sbox(358-w/2,176-d/2,358+w/2,176+d/2).buffer(-1.6).buffer(1.6,join_style=1); dmass(b,q,h1,1,h0,3.2,.7,roof="droof",par=.35)
b.cyl(6.8,24.6,25.8,"dst","dgold",cx=358,cy=-176,n=40); gdome(b,358,176,6.3,25.8,5.4,n=20,m=("dgold","dgold2"),rib="dgold3"); [(b.box(1,1,24,28,"dst","dgold",cx=358+sx*7.4,cy=-176+sy*6.4),b.cyl(.42,28,30,"dgold3","dgold3",cx=358+sx*7.4,cy=-176+sy*6.4,n=8,r1=.05)) for sx in (-1,1) for sy in (-1,1)]
fan(b,358,199.6,8.2,z+.03,180,360,11)
for i in range(9): pillar(b,338+i*5,206.4,11.6,.85)   # the great porch over the terrace
b.box(46,6.4,11.6,12.9,"dst","dcr",cx=358,cy=-204.2); b.box(46.5,.4,12.6,13.2,"dgold","dgold",cx=358,cy=-207.4); 
b.box(9,24,6.2,7.0,"dst","dcr",cx=297.6,cy=-180); b.box(9.4,24.4,6.9,7.3,"dgold","droof",cx=297.6,cy=-180); b.box(8.6,23.6,7.3,7.33,"dgold","droof",cx=297.6,cy=-180); fan(b,301.6,180,7.6,7.4,90,270,9); [pillar(b,294.2,y,6.2,.5) for y in (170,176.6,183.4,190)]; solid.append(sbox(292.8,167,302,193))
b.done("clubhouse"); letter("VALLÉE RESERVE",358,-207.7,13.1,1.5,mat="dgold",d=.3,font="limelight") if 0 else None
b=B(); b.box(44,1.0,13.0,20.8,"dblk","dgold",cx=358,cy=-206.9); b.done("base"); flatsign("g_main",358,207.5,43.4,13.2,20.6,.4)
b=B(); dmass(b,PRO,7.6,1,step=4.8,warm=.75); frames(b,PRO,7.65,(1.2,2.0)); [sky(b,x,121,11,9,7.6,1.8) for x in (320,335,350)]; [fan(b,x,138,5.4,7.68,180,360,9) for x in (320,335,350)]
dmass(b,CART,7.0,1,step=6.2,warm=.3,roof="dgreenr",wall="dcr"); [sky(b,x,122,4,18,7.0,1.4,"y") for x in (377,387,397,407)]
b.done("shops"); flatsign("g_pro",335,141.0,16,7.4,11.2,.4); flatsign("g_cart",393,141.0,18.6,6.8,10.5,.4)
# the terrace restaurant: low, all glass, a green roof with a scalloped gold edge, tables outside
b=B(); q=U([sbox(314,220,395,243),Point(314,231.5).buffer(11.5,24),Point(395,231.5).buffer(11.5,24)]).intersection(sbox(303,219,406,244)); HT=5.8; [dwall(b,p,q_,HT,1,0,3.4,.9) for p,q_ in zip(ccwb(q),ccwb(q)[1:]+ccwb(q)[:1])]; block(b,q.buffer(1.6),HT,HT+.6,"dst","dst"); r=q.buffer(1.5); block(b,r,HT+.6,HT+.75,"dgold","dgreen"); frames(b,q.buffer(1.6),HT+.8,(0,1.6),.35); sky(b,354.5,231.5,58,7,HT+.75,2.0); [fan(b,x,231.5,7.8,HT+.82,a,a+180,9) for x,a in ((316,90),(393,-90))]; b.done("terrace")
b=B(); solid.append(q.buffer(1.6)); UMB=[umbrella("dgreen","dst"),umbrella("dst","dgold")]; [put(UMB[i%2],308+i*5.6,249.4,1.0,i,0) for i in range(17)]; [put(UMB[i%2],407.6,218+i*5.4,1.0,i,0) for i in range(6)]; [put(UMB[i%2],x,211,1.0,i,0) for i,x in enumerate((305,311,317,323,393,399,405,411))]
# ═════════ the colonnade that joins the lobby and the clubhouse
l=WALKS[3]; n=round(l.length/6.4)
for i in range(n):
    p,q_=l.interpolate((i+.5)*l.length/n),l.interpolate((i+.5)*l.length/n+.4); ux,uy=q_.x-p.x,q_.y-p.y; d=math.hypot(ux,uy); ux/=d; uy/=d; [pillar(b,p.x-uy*s*2.9,p.y+ux*s*2.9,4.4,.42) for s in (-1,1)]
q=l.buffer(3.4,cap_style=2); block(b,q,4.4,4.95,"dpil","dcr"); block(b,q.buffer(.12,join_style=2).difference(q.buffer(-.4,join_style=2)),4.8,5.15,"dgold","dgold")
for t in np.arange(2.2,l.length-4,5.2): z_=LineString([l.interpolate(t+u).coords[0] for u in (0,1.8,3.6)]).buffer(1.35,cap_style=2); block(b,z_.buffer(.3,join_style=2),4.95,5.1,"dgold","dgold"); plate(b,z_,5.14,"dgls" if int(t/5.2)%2 else "dgls2")
b.done("colonnade")
# ═════════ the cart barn: the biggest building nobody visits. Four long green vaults, open doors, and rows of carts
b=B(); x0,y0,x1,y1=BARN.bounds; solid.append(BARN.buffer(1.5)); HB=6.4; b.box(x1-x0,y1-y0,0,HB,"dcr","droof2",cx=(x0+x1)/2,cy=-(y0+y1)/2); w=(x1-x0)/4
for i in range(4):
    c_=x0+(i+.5)*w; vault(b,w-1.0,y1-y0+1.2,HB,5.0,"dgreenc","dcr2",c_,-(y0+y1)/2,"y",14,.4); sky(b,c_,(y0+y1)/2,3.6,y1-y0-10,HB+4.55,.9,"y"); [tube(b,[(c_+(w/2-.5)*math.cos(a),-y,HB+.1+5.05*math.sin(a)) for a in np.linspace(0,math.pi,13)],.22,"dgold",5,False) for y in np.linspace(y0-.4,y1+.5,6)]
    b.face([(c_-8.2,-y1-.08,.1),(c_+8.2,-y1-.08,.1),(c_+8.2,-y1-.08,5.0),(c_-8.2,-y1-.08,5.0)],"dark"); b.box(17,.4,5.0,5.5,"dgold","dgold",cx=c_,cy=-y1-.2); [b.box(.8,.7,0,HB+1,"dst","dgold",cx=x0+i*w+k*w,cy=-y1-.2) for k in (0,1)]; [put(GCT[(i+k)%4],c_-6+k*3,y1+.6,1.1,math.pi/2,0) for k in range(5)]; fan(b,c_,0,1,0) if 0 else None
b.done("barn"); flatsign("g_barn",(x0+x1)/2,y1+1.2,21,HB+.2,HB+5.2,.4)
for x in np.arange(427.5,454,2.0):
    for y in (110.6,115.4,122.6,127.4): put(GCT[int(x+y)%4],x,y,1.05,math.pi/2,0) if DQ.random()<.86 else None
for x in np.arange(372,416,2.1): put(GCT[int(x*3)%4],x,143.3,1.05,math.pi/2,0) if DQ.random()<.8 else None
# ═════════ the boat dock on the lagoon
b=B(); q=DOCK.buffer(-1); solid.append(DOCK); [b.box(3.2,26,WL-.2,.15,"wood","deck",cx=x,cy=-5) for x in (256,274)]; [b.cyl(.24,WL-1,1.2,"woodd","dgold",cx=x+s*1.7,cy=-y,n=7) for x in (256,274) for s in (-1,1) for y in (-6,0,6,12)]; b.box(62,3,WL,.16,"dst","dcr",cx=273,cy=-17.4)
[b.cyl(.36,0,4.4,"dst","dgold",cx=x,cy=-y,n=10) for x in np.linspace(248.5,299.5,9) for y in (20.4,33.4)]; block(b,sbox(246,18.6,302,35.4).buffer(-4).buffer(4),4.4,5.0,"dst","dcr"); block(b,sbox(247.4,20,300.6,34).buffer(-4).buffer(4),5.0,5.5,"dgold","dgreen"); frames(b,sbox(247.4,20,300.6,34).buffer(-4).buffer(4),5.54,(0,1.6)); b.cyl(6,5.5,6.6,"dst","dgold",cx=274,cy=-27,n=32); gdome(b,274,27,5.4,6.6,4.2,n=16,m=("dgold","dgold2"),rib="dgold3",k=5); [cb_ for cb_ in ()]; b.done("dock"); flatsign("g_dock",274,36.2,17.5,3.4,6.4,.4)
[boat(x,y,90,.8,"white",t,z=WL) for x,y,t in ((251.4,-1,"teal"),(260.8,3,"navy"),(269.4,-2,"orange"),(278.8,2,"teal"))]
# ═════════ the maintenance barn and the storage sheds hidden in the trees
def shed(b,x,y,w,d,h,rh,a=0): b.T=move(x,-y,0,a); b.box(w,d,0,h,"dcr2","dcr2"); b.gable(w,d,h,rh,"dgreenr","dcr2",o=.5); b.box(w*.5,.12,.1,h*.8,"dgreen","dgreen",cy=-d/2-.08); b.T=None
b=B(); solid.append(MAINT.buffer(1)); shed(b,210,703,50,22,6,4.4); shed(b,252,701,28,18,5,3.6); [b.box(11.4,.2,.1,5,"dark","dark",cx=194+i*16,cy=-714.2) for i in range(3)]; [b.cyl(1.7,0,3.2,"dst","dgold",cx=250+i*5,cy=-723,n=18) for i in range(3)]; [b.box(5,4,0,1.4,"dcr2",m,cx=194+i*7,cy=-725) for i,m in enumerate(("sandy","dturf","woodd","sandy"))]; [(b.box(3.2,1.7,.4,1.4,"dgreen","dgreen",cx=x,cy=-y),b.box(1.2,1.5,1.4,2.3,"dwin","dst",cx=x-.5,cy=-y),[b.box(.8,2,.1,.9,"rubber","rubber",cx=x+q,cy=-y) for q in (-1,1)]) for x,y in ((224,722),(231,727),(238,721))]; b.done("maintenance")
b=B(); [(shed(b,x,y,8.6,5.6,2.9,2.1,(0,8,-8)[i%3]),solid.append(Point(x,y).buffer(5.4))) for i,(x,y) in enumerate(SHED)]; b.done("sheds")
# ═════════ the halfway house and the snack bar
b=B(); q=HALF.buffer(-5).buffer(5,16); solid.append(HALF.buffer(1.5)); dmass(b,q,6.0,1,step=4.2,warm=.7,roof="dgreen"); frames(b,q,6.06,(1.0,1.8)); b.cyl(7.4,6,8.2,"dcr","dst",cx=848,cy=-337,n=32); ring(b,848,-337,8.25,7.3,.22,"dgold",n=32,m=5); gdome(b,848,337,6.4,8.3,3.8,n=16); [fan(b,x,337,6.6,6.1,a,a+180,9) for x,a in ((836,90),(860,-90))]
solid.append(SNK.buffer(1)); dmass(b,SNK,4.6,1,step=4,warm=.8); frames(b,SNK,4.66,(1.0,1.7)); sky(b,848,287.4,16,4.4,4.6,1.2); b.awning((834,-300.2),(862,-300.2),4.0,2.4,.9,"dgreen","dst"); fan(b,848,299,6.6,4.66,180,360,9); b.done("halfway"); flatsign("g_half",848,352.9,18.6,5.6,8.8,.4); flatsign("g_snack",848,301.4,13,4.2,7.0,.4)
[put(UMB[i%2],x,y,1.0,i,0) for i,(x,y) in enumerate([(828+j*6.6,307+k*5.4) for j in range(7) for k in range(2)]+[(820+j*7,356.6) for j in range(9)])]
# ═════════ mini golf: small gold and green things to putt around
b=B()
for i,(q,p,e) in enumerate(MG):
    block(b,q.buffer(.18).difference(q.buffer(-.12)),0,.35,"dst","dgold"); c=q.centroid; k=i%6; b.cyl(.06,0,2.0,"dst",cx=e[0],cy=-e[1],n=4); b.face([(e[0],-e[1],2.0),(e[0]+1,-e[1],1.6),(e[0],-e[1],1.2)],"dgold"); b.face([(e[0],-e[1]+.02,2.0),(e[0],-e[1]+.02,1.2),(e[0]+1,-e[1]+.02,1.6)],"dgold"); x,y=c.x,-c.y
    if k==0: b.cyl(1.1,.1,3.2,"dcr","dgold",cx=x,cy=y,n=12,r1=.7); [b.box(.3,2.6,2.4,2.8,"dgold","dgold",cx=x,cy=y-1.0) if 0 else tube(b,[(x,y-1.1,2.8),(x+1.7*math.cos(a),y-1.1,2.8+1.7*math.sin(a))],.16,"dgreen",4) for a in (.6,2.17,3.74,5.31)]
    elif k==1: ring(b,x,y,.2,1.5,.28,"dgold",axis="x",n=18,m=5)
    elif k==2: [b.box(.5,.5,0,1.4+j*.5,"dst","dgold",cx=x+(j-1)*1.1,cy=y) for j in range(3)]
    elif k==3: b.prism([(x-1.2,y-.9),(x+1.2,y-.9),(x+1.2,y+.9),(x-1.2,y+.9)],.05,1.0,"dcr","dgold"); b.cyl(.8,1.0,2.4,"dgold","dgold",cx=x,cy=y,n=4,r1=.05)
    elif k==4: ball(b,x,y,1.1,1.0,1.0,1.0,"dgold3",14,9)
    else: b.box(.5,3.0,0,1.6,"dgreen","dgold",cx=x,cy=y)
jets(b,70,241,3.0,2.0,10); b.done("mini golf"); solid.append(MPOND.buffer(.5)); solid+=[q.buffer(.4) for q,_a,_b in MG]
# ═════════ the gold sundial in the garden
b=B(); x,y=150,236.5; b.cyl(3.4,0,.5,"dst","dcr",cx=x,cy=-y,n=32); ring(b,x,-y,.52,3.3,.14,"dgold",n=32,m=4); b.cyl(1.1,.5,1.6,"dst","dgold",cx=x,cy=-y,n=20); b.T=move(x,-y,3.4,0,0,0); [ring(b,0,0,0,1.8,.14,"dgold",axis=ax,n=28,m=5) for ax in ("x","y","z")]; b.T=None; ball(b,x,-y,3.4,.5,.5,.5,"dgold3",10,7); b.done("sundial"); solid.append(Point(x,y).buffer(3.8))
# ═════════ tram stops: a small green roof with a gold edge, a bench, and a mini tram waiting
b=B(); STOP={"tr-garage":(-90,(231,79)),"tr-circle":(0,(286.5,153)),"tr-lobby":(0,(172,208.6)),"tr-range":(-90,(238.6,325)),"tr-club":(0,(424,209.4)),"tr-short":(0,(392,30.5)),"tr-half":(-90,(886,340)),"tr-turn":(0,(800,683.5))}
for k,(a,(x,y)) in STOP.items():
    b.T=move(x,-y,0,a); b.box(8.6,3.4,0,.18,"dst","dcr"); [b.cyl(.13,0,2.9,"dgold",cx=sx*3.8,cy=sy*1.3,n=6) for sx in (-1,1) for sy in (-1,1)]; b.box(9.4,4.2,2.9,3.2,"dst","dgold"); b.box(8.8,3.6,3.2,3.4,"dgold","dgreen"); b.box(5.6,.6,.3,.65,"dst","dst",cy=.8); b.box(1.6,.3,3.4,4.5,"dgold","dgold"); b.T=None; solid.append(Point(x,y).buffer(5))
b.done("stops"); JB.done("jets").pass_index=1; PB.done("pillars").pass_index=1; print("club",round(time.time()-T0_),flush=True)
