"""The double parking lot south of Azure Palms, its two bridges, and The Hub: Elemental's support center. See hub_plan.py."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
import shapely.affinity as aff
from arena import letter, flatsign; from steam import metals, edge_pts, wall_at; from dunes import *; from hub_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "h1"; GN="gh"; PLAT=[]; water=Point(-9999,0).buffer(1)
R=random.Random(33); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=31); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
def mow(s,v=16): return lambda L,f:[cv2.fillPoly(L,[np.array([f(p) for p in ((x,BB[1]),(x+s,BB[1]),(x+s-26,BB[3]),(x-26,BB[3]))],np.int32)],v,cv2.LINE_AA,4) for x in np.arange(BB[0]-26,BB[2]+30,2*s)]
GRN=("#6fa444","#82b653","#95c462"); PLZ=("#d2ccc1","#ded9cf","#eae6dd")
lay(sbox(-470,160,90,216).difference(rd.buffer(.5)).difference(lots.buffer(1)),GRN,None,rim=None); lay(rd.buffer(13).intersection(W0.buffer(-1)).difference(lots).difference(plaza),GRN,None,rim=None); lay(sbox(-196,398,6,528).buffer(-10).buffer(10).difference(rd.buffer(.5)).difference(lots),GRN,mow(5),rim=None)
# ═════════ paving: pale stone, with rings around the pool like ripples
def ripple(L,f):   # big square stones, with darker bands that run between the buildings
    grid(3.2,30)(L,f)
    for y in (446,455,473.5,511): dr(L,f,[(-172,y),(-4,y)],74,int(.9*g.k))
    for x in (-121,-103,-85,-68): dr(L,f,[(x,442),(x,513)],74,int(.9*g.k))
lay(plaza,PLZ,ripple,rim="#c2bbae"); walk=unary_union([sbox(-200,418,-171,423)]).difference(plaza).difference(lots).difference(rd.buffer(.4)); lay(walk,PLZ,grid(2.4,24),rim="#c2bbae")
for q in GREENS: lay(q,GRN,None,rim="#fbfaf6")
# ═════════ roads and lots
g.lay(rd.intersection(W0),("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd")
for q in lots.geoms: g.lay(q.buffer(1.5),("#767a80","#868a8f"),(22,4),edge=.08,rim="#d6d3c8")
g.lay(unary_union([l.buffer(3.9,cap_style=2) for l in lk]+[LineString([(-203,433),(-198,433)]).buffer(3.6,cap_style=2)]).intersection(lots.buffer(1.6)),("#72757b","#80838a"),(18,4),edge=0,shadow=0)
for q in polys(med)+[rbC.buffer(10),Point(RL).buffer(11),Point(HL).buffer(6.6)]: g.lay(q.intersection(W0),("#7fa84f","#9bbf66"),edge=.2,rim="#e6e3d8",shadow=.2)
jx=unary_union([Point(RL).buffer(24),rbC.buffer(26),OP,OP2,Point(BV,190).buffer(18)]+[l.buffer(5,cap_style=2) for l in lk])
for l in (mW,mE,sW,sE,mW2,mE2,*bvs): stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
for c_,r_ in ((RB,16),(RL,17)): stripe(LineString(Point(c_).buffer(r_).exterior.coords),W_,.2,(2,2.4),None)
stripe(LineString(Point(HL).buffer(11.2).exterior.coords),W_,.18,(2,2.4),None)
for a in ((-100,295.2,180),(-100,299.4,180),(-60,308.6,0),(-60,313,0),(-330,295.2,180),(-330,299.4,180),(-290,308.6,0),(-290,313,0),(11,380,90),(15.4,376,90),(24.6,400,-90),(29,396,-90),(11,490,90),(29,496,-90),(0,449.8,180),(0,454.2,0)): arrow(*a)
lot(lotS,(-36,20),lambda x,y,s:y<228 and -52<x<-20); lot(LU,mid2,lambda x,y,s:y<228 and abs(x+190)<14); lot(LD,mid2,lambda x,y,s:y<330 and abs(x+190)<16); lot(LV,(),lambda x,y,s:x>-216 and y<432)
g.save("/tmp/"+GN); print("ground",round(time.process_time())); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); space(); lunar2(); canal=water; CUTS=[]
M("lime","#d9d0c1",.95,.13,.8,.5,"course",.75); M("limes","#cbc6bf",.9,.1,.6,.35); M("limel","#ece8e1",.8,.05,.3,.1); M("wsid","#9c5633",.65,.24,.5,.3,"course",.62); M("blkf","#22262b",.5,.06); M("rfd","#b9b2a7",.95,.1,.5,.4); M("dkw","#a8693f",.8,.18,.6,.3,"row",.8); M("rfm","#4c5055",.7,.1,.4,.3,"seam",.5); M("gls3","#5e93ab",.06,.2,.3,0,spec=1); M("efire","#ff6f2c",.4,.03,emit=.35); M("ewater","#1fa4f2",.4,.03,emit=.35); M("eearth","#5bbb45",.4,.03,emit=.25); M("eblk","#1d2026",.6,.1); M("ledw2","#fffdf5",.4,0,1,0,emit=.8); M("shg","#eef1f1",.5,.04)
exec(open("common_terrain.py").read()); solid=[bld.buffer(1.4),RPOOL.buffer(1.5),LPOOL.buffer(1.5)]+[q.buffer(1.2) for q in SPOOLS]; CX,CY=C
# ═════════ The Hub: black flat roofs that reach past walls of pale stone and warm wood, tall framed windows, and leaning stone slabs over the lobby
WR=random.Random(4)
def vol(b,x0,y0,x1,y1,h,wall,nf,over=1.7,garden=0,z0=0):
    P=sbox(x0,y0,x1,y1); block(b,P,z0,h,wall,"rfd"); fh=(h-z0)/nf; other="wsid" if wall=="lime" else "lime"
    for (ax,ay),(cx_,cy_) in (((x0,y1),(x1,y1)),((x0,y0),(x0,y1)),((x1,y0),(x1,y1))):   # the front and the two sides
        L_=math.dist((ax,ay),(cx_,cy_)); front=ay==cy_; ux,uy=(1,0) if front else ((0,-1) if ax==x0 else (0,1)); t=1.4
        while t<L_-2.4:
            w=WR.choice((2.6,3.6,5.2,6.4)); w=min(w,L_-1.2-t); m=t+w/2; X,Y=ax+(cx_-ax)*m/L_,-(ay+(cy_-ay)*m/L_)
            if wall=="wsid":   # one tall window over all the floors
                if w>2.4 and WR.random()<.75: wall_at(b,X,Y,ux,uy,min(w,3.4)+.5,z0+1.2,h-1.3,"blkf",.1); [wall_at(b,X,Y,ux,uy,min(w,3.4),z0+1.45+(h-z0-3)*k/(nf*2),z0+1.2+(h-z0-3)*(k+1)/(nf*2),"gls3" if WR.random()<.7 else "warm2",.2) for k in range(nf*2)]
                t+=w+2.2; continue
            if WR.random()<.16 and w>3: wall_at(b,X,Y,ux,uy,w,z0,h,other,.12); t+=w+.9; continue
            for f in range(nf):
                a,c=z0+f*fh+(.35 if f==0 else 1.0),z0+(f+1)*fh-.75; wall_at(b,X,Y,ux,uy,w+.36,a-.18,c+.18,"blkf",.1); n=max(1,round(w/1.7))
                for k in range(n): q=(k+.5)/n*w-w/2; wall_at(b,X+ux*q,Y+uy*q,ux,uy,w/n-.16,a,c,"warm2" if WR.random()<.26 else ("gls3" if WR.random()<.6 else "glassn"),.2)
            t+=w+WR.choice((.8,1.4,2.4))
    Q=P.buffer(over,join_style=2); block(b,Q,h,h+.95,"blkf","rfm" if wall=="wsid" else "rfd"); block(b,Q.difference(P.buffer(over-.95,join_style=2)),h+.95,h+1.2,"blkf","blkf"); g_=P.buffer(over-.02,join_style=2).difference(P.buffer(over-.35,join_style=2)); block(b,g_,h-.12,h,"warm2","warm2")
    if garden:
        q=sbox(x0+2,y0+2.4,x1-2,y0+2.4+(y1-y0-4.8)*garden); block(b,q,h+.95,h+1.6,"blkf","greenw"); a_,b_,c_,d_=q.bounds
        for i in range(int(q.area/9)): CUTS.append(((WR.uniform(a_+1,c_-1),WR.uniform(b_+1,d_-1)),h+1.5,i if i%9 else -1))
def skylights(b,x0,x1,y,n,h,w=3.4,d=4.6):
    for i in range(n): cx=x0+(x1-x0)*(i+.5)/n; block(b,sbox(cx-w/2,y-d/2,cx+w/2,y+d/2),h+.95,h+1.8,"blkf","glassl"); stick(b,(cx,-(y-d/2),h+1.86),(cx,-(y+d/2),h+1.86),.09,"blkf",4)
def solar(b,x0,x1,y0,y1,h):
    for x in np.arange(x0,x1-3.4,3.9):
        for y in np.arange(y0,y1-2,2.9): b.face([(x,-y-2.3,h+1.05),(x+3.5,-y-2.3,h+1.05),(x+3.5,-y,h+1.75),(x,-y,h+1.75)],"pvn")
def yz(b,x0,x1,pts,mat,side,top=None):   # a shape drawn from the side (y, z) and pulled along x
    n=len(pts)
    for i in range(n): (y,z),(y2,z2)=pts[i],pts[(i+1)%n]; b.face([(x0,-y,z),(x1,-y,z),(x1,-y2,z2),(x0,-y2,z2)],mat if i else (top or mat))
    b.face([(x0,-y,z) for y,z in pts],side); b.face([(x1,-y,z) for y,z in pts][::-1],side)
b=B()
for i,v in enumerate(VOL): vol(b,*v,garden=(0,.62,0,0,.62,0)[i],over=2.2 if v[5]=="wsid" else 1.7)
solar(b,-141,-126,411,422,13.4); solar(b,-64,-47,411,422,13.4); skylights(b,-141,-126,427,3,13.4); skylights(b,-64,-47,427,3,13.4); skylights(b,-122,-114,435,2,18,2.6,7); skylights(b,-75,-68,433.5,2,14.6,2.4,6)
block(b,sbox(-111,409.5,-77.8,424),0,9,"glassn2","blkf")
for x0,x1 in ((-141.5,-124.5),(-64.5,-47.5)): block(b,sbox(x0,450,x1,460.4 if x0<-100 else 457.4),10.15,10.35,"blkf","dkw")   # roof decks over the garden
for x,y in ((-137,455),(-130,455),(-60,453.6),(-52,453.6)): b.cyl(.09,10.3,12.8,"fwhite" if "fwhite" in MATS else "shw",cx=x,cy=-y,n=5); b.cyl(2.2,12.4,13.2,"efire" if x in (-137,-52) else "shw","shw",cx=x,cy=-y,n=8,r1=.1)
for x0,x1,yt,yb,h in SLB:
    t=1.5; d=math.hypot(yb-yt,h); ny,nz=h/d*t,(yb-yt)/d*t   # the slab leans back from the ground, with a thick lip at the top
    yz(b,x0,x1,[(yb,0),(yt,h),(yt-3.2,h),(yt-3.2,h-2.2),(yt-ny*1.1,h-2.2),(yb-t*1.6,0)],"limes","limel"); [yz(b,x-.16,x+.16,[(yb+.12,0),(yt+.12,h+.12),(yt-3.3,h+.12),(yt-3.3,h),(yt,h),(yb,0)],"limel","limel") for x in (x0+.16,x1-.16)]
    for k in range(1,7): q=k/7; b.face([(x0+.3,-(yb+(yt-yb)*q)-.05,h*q+.05),(x1-.3,-(yb+(yt-yb)*q)-.05,h*q+.05),(x1-.3,-(yb+(yt-yb)*(q+.006))-.05,h*(q+.006)+.06),(x0+.3,-(yb+(yt-yb)*(q+.006))-.05,h*(q+.006)+.06)],"blkf")
    b.face([(x0+.2,-(yt-3.2),h-.1),(x1-.2,-(yt-3.2),h-.1),(x1-.2,-409.5,h*.52),(x0+.2,-409.5,h*.52)],"glassn2"); [stick(b,(x0+.2+(x1-x0-.4)*k/4,-(yt-3.2),h),(x0+.2+(x1-x0-.4)*k/4,-409.5,h*.52+.1),.12,"blkf",4) for k in range(5)]; [b.face([(x,-(yt-3.2),h-2),(x,-409.5,h*.52),(x,-409.5,0),(x,-(yt-3.2),0)],"glassn2") for x in (x0+.2,x1-.2)]
for (a,c) in zip(SLB,SLB[1:]): b.box(c[0]-a[1]+.1,.3,0,6,"warm2",cx=(a[1]+c[0])/2,cy=-min(a[3],c[3])+.6)
block(b,sbox(-107,446.6,-81,453.6),4.4,5.2,"blkf","blkf"); block(b,sbox(-107,446.6,-81,453.6).difference(sbox(-106.6,446,-81.4,453.2)),4.45,4.7,"warm2","warm2"); [b.box(.5,.5,0,4.4,"blkf",cx=x,cy=-452.6) for x in (-106,-94,-82)]
b.done("hub"); letter("THE HUB",-94,-453,5.25,4.2,0,"ledw2",d=.6)
# ═════════ two pavilions: the lounge on the left, guest support on the right
b=B(); [vol(b,*v,garden=.5 if v[6]==1 else 0) for P_ in PV for v in P_]; skylights(b,-133,-116,485,3,9.4,3.6,9); skylights(b,-72,-54,487,3,9.4,3.6,9)
block(b,sbox(-52,500.6,-29,505),4.2,4.9,"blkf","blkf"); [b.box(.4,.4,0,4.2,"blkf",cx=x,cy=-504.4) for x in (-51,-40.5,-30)]
b.done("pavilions"); letter("GUEST SUPPORT",-40.5,-504.6,4.95,1.8,0,"ledw2",d=.4); letter("LOUNGE",-124.5,-500.8,10.5,1.8,0,"ledw2",d=.4)
# ═════════ water everywhere
b=B()
def pool(Q,z=.45,deep=True): block(b,Q.buffer(1.1),-.2,z,"shw2","shw"); plate(b,Q.buffer(-.1),z+.05,"pools"); plate(b,Q.buffer(-1.6),z+.08,"poolm"); (plate(b,Q.buffer(-4.6),z+.11,"poolb") if deep else None)
for Q in [RPOOL,LPOOL]+SPOOLS: pool(Q,deep=False)
def jet(x,y,tx,ty,h,z=.5,r=.13): tube(b,[(x+(tx-x)*k/8,-(y+(ty-y)*k/8),z+h*4*(k/8)*(1-k/8)) for k in range(9)],r,"sprayw",4,False)
def geyser(x,y,h,r=.42): tube(b,[(x,-y,.4),(x,-y,.4+h*.6),(x,-y,.4+h)],[r,r*.5,r*.12],"sprayw",7); [jet(x,y,x+1.5*math.cos(a),y+1.5*math.sin(a),h*.3,.5,.08) for a in np.arange(0,6.2,.9)]
for x in np.arange(-112,-75,2.7): jet(x,470,x,462.5,3.4,.5,.15)
for i,(x,m,h9) in enumerate(((-104,"efire",9),(-94,"ewater",12),(-84,"eearth",9))):   # three stone slabs in the pool with water running down them, one for each element
    yz(b,x-3.1,x+3.1,[(463.6,.3),(460.4,h9),(459,h9),(461,.3)],"limes","limel"); b.face([(x-2.3,-463.9,.5),(x+2.3,-463.9,.5),(x+2.3,-460.75,h9-.4),(x-2.3,-460.75,h9-.4)],"poolm"); [b.box(.3,.5,.4,h9*.99,m,m,cx=x+s_*3.2,cy=-460.6) for s_ in (-1,1)]
    geyser(x-4.9,465,3.4,.3); geyser(x+4.9,465,3.4,.3)
for y in np.arange(479,508,3.4): jet(CX-4.7,y,CX+4.7,y,3.4,.5,.15); jet(CX+4.7,y+1.7,CX-4.7,y+1.7,3.4,.5,.15)
for q in SPOOLS:
    a_,b_,c_,d_=q.bounds
    if c_-a_>20:
        for x in np.arange(a_+2.4,c_-1,3): geyser(x,(b_+d_)/2,2.4+.8*math.sin(x),.24)
    else:
        for i in range(3):
            for j in range(3): geyser(a_+2.8+i*(c_-a_-5.6)/2,b_+2.8+j*(d_-b_-5.6)/2,4.4 if i==j==1 else 2.2,.3)
b.cyl(4.6,0,1,"shw","poolm",cx=HL[0],cy=-HL[1],n=30); b.cyl(1.5,1,2.4,"shw","poolm",cx=HL[0],cy=-HL[1],n=20); geyser(HL[0],HL[1],6,.4); [jet(HL[0],HL[1],HL[0]+3.8*math.cos(a),HL[1]+3.8*math.sin(a),2.6,2) for a in np.arange(0,6.28,.45)]
b.cyl(7,0,1,"shw","poolm",cx=RL[0],cy=-RL[1],n=36); b.cyl(2.2,1,2.6,"shw","poolm",cx=RL[0],cy=-RL[1],n=24); geyser(RL[0],RL[1],8,.5); [jet(RL[0],RL[1],RL[0]+6*math.cos(a),RL[1]+6*math.sin(a),3.6,2) for a in np.arange(0,6.28,.35)]
b.cyl(1.6,0,1.6,"regol","regol",cx=20,cy=-310,n=10); ball(b,20,-310,6.4,4,4,4,"shw",26,14); b.T=move(20,-310,6.4,20,16,0); ring(b,0,0,0,6.8,.22,"copr",n=40,m=6); b.T=None; b.done("water")
# ═════════ the two bridges between the lots: stairs and an elevator at each end, flowers along both sides
b=B(); ZB=6.2
for x in mid2:
    y0,y1=286.4,320.2; b.box(6.4,y1-y0,ZB-.7,ZB,"shw","shw2",cx=x,cy=-(y0+y1)/2); [b.box(.5,y1-y0,ZB-.62,ZB-.25,"warm2","warm2",cx=x+s*3.05,cy=-(y0+y1)/2) for s in (-1,1)]
    for s in (-1,1):
        b.box(.8,y1-y0-6,ZB,ZB+.7,"shw","hedge",cx=x+s*2.7,cy=-(y0+y1)/2); [tube(b,[(x+s*3.3,-(y0+(y1-y0)*k/16),ZB-.4+5.6*math.sin(math.pi*k/16)) for k in range(17)],.3,"shw",7)]; [stick(b,(x+s*3.3,-(y0+(y1-y0)*k/16),ZB-.4),(x+s*3.3,-(y0+(y1-y0)*k/16),ZB-.4+5.6*math.sin(math.pi*k/16)),.08,"shw",4) for k in range(2,15)]
        for i,y in enumerate(np.arange(y0+4,y1-3.5,1.35)): CUTS.append(((x+s*2.7,y),ZB+.55,i))
    for y in (y0+1,304,y1-1): [b.cyl(.42,0,ZB-.6,"shw",cx=x+s*2,cy=-y,n=9) for s in (-1,1)]
    for y,s in ((y0,-1),(y1,1)):   # stairs down into the walk through the lot, and the elevator beside them
        n=16; L_=10.6
        for i in range(n): b.box(3.6,L_/n+.02,0,ZB*(1-(i+.5)/n),"shw2","shw",cx=x,cy=-(y+s*(i+.5)*L_/n))
        [stick(b,(x+t*1.8,-y,ZB+1),(x+t*1.8,-(y+s*L_),1),.09,"eblk",5) for t in (-1,1)]; ex=x+5.2; b.box(3.4,3.4,0,ZB+4,"glassl","shw",cx=ex,cy=-(y-s*1.7)); b.box(3.9,3.9,ZB+4,ZB+4.5,"shw","shw",cx=ex,cy=-(y-s*1.7)); [b.box(3.5,3.5,z,z+.25,"shw","shw",cx=ex,cy=-(y-s*1.7)) for z in (3,6.1)]
        solid+=[sbox(x-2.4,min(y,y+s*L_),x+2.4,max(y,y+s*L_)),sbox(ex-2.4,y-s*1.7-2.4,ex+2.4,y-s*1.7+2.4)]
    solid.append(sbox(x-4,y0,x+4,y1))
b.done("bridges"); STALL=[(x,y,bl) for x,y,bl in STALL if not any(q.contains(Point(x,y)) for q in solid[-12:])]
# ═════════ sign at the road
b=B(); b.box(13,1.2,0,3.4,"lime","limel",cx=-6,cy=-470.4); [b.box(4.3,1.24,0,.4,m,m,cx=-6+u,cy=-470.4) for u,m in ((-4.3,"efire"),(0,"ewater"),(4.3,"eearth"))]; solid+=[sbox(-13,467.6,1,472.4),Point(RL).buffer(11.4),rbC.buffer(11.2)]; b.done("sign"); letter("THE HUB",-6,-471.1,1.0,1.7,0,"navy",d=.2)
# ═════════ furniture
UM=[umbrella("shw","shw2"),umbrella("ewater","shw"),umbrella("efire","shw"),umbrella("eearth","shw")]; T_=[]
for q in (sbox(-168,466,-164.6,500),sbox(-116,470,-111,508),sbox(-79,472,-75,508),sbox(-130,424,-126,458) if False else sbox(-74,442,-68,470),sbox(-121,444,-113,470)):
    for _ in range(90):
        x,y=R.uniform(*q.bounds[0::2]),R.uniform(*q.bounds[1::2])
        if all((x-u)**2+(y-v)**2>30 for u,v in T_) and not any(s_.buffer(1.6).contains(Point(x,y)) for s_ in solid+GREENS): T_.append((x,y)); put(UM[len(T_)%4],x,y,1.05,0)
for f in (1,2):   # tables on the terraces
    for a in np.arange(24,160,17): t=math.radians(a); r_=RI+f*2.5-1.2+2.4; 
# ═════════ planting
NOT=unary_union([sbox(-172,509,-102,527),sbox(-86,509,-4,527),sbox(-15,466,12,487)])   # nothing tall in front of the pools and the sign
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SHR=[shrub(i) for i in range(4)]; FLW=[[shrub(20+i,(c,c,"leaf0"))] for i,c in enumerate(("efire","shw","yellow","pink","orange"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal","white","metal")]; SG=[clump(i,m) for i,m in enumerate((("sage","sage2","sagel"),("sage2","sage","sagel")))]
grn=unary_union(GREENS); pS,pH,pR=prep(unary_union([q.buffer(0) for q in solid])),prep(unary_union([plaza.difference(grn),walk])),prep(unary_union([rd,lots.buffer(1.5)])); GH={}
def far(x,y,d):
    a,c=int(x//8),int(y//8); return not any((x-u)**2+(y-v)**2<(max(d,e) if e>2.2 or d<3 else 2.2)**2 for i in range(a-2,a+3) for j in range(c-2,c+3) for u,v,e in GH.get((i,j),()))
def rem(x,y,d): GH.setdefault((int(x//8),int(y//8)),[]).append((x,y,d))
def can(x,y,r,wall,hardok=False): p=Point(x,y); return not(pR.intersects(p.buffer(r)) or pS.intersects(p.buffer(wall)) or (not hardok and pH.intersects(p.buffer(r))))
def add(k,x,y,s,d):
    if d>3 and NOT.contains(Point(x,y)): return
    rem(x,y,d); put(R.choice(k),x,y,s,R.uniform(0,6.28),0,ix=1)
def row(l,off,step,k,s,d,wall=3,r=1,hardok=False):
    for i in range(int(l.length/step)):
        t=(i+.5)*step; p,q=l.interpolate(t),l.interpolate(min(l.length,t+.3)); dx,dy=q.x-p.x,q.y-p.y; n_=math.hypot(dx,dy) or 1; x,y=p.x-dy/n_*off,p.y+dx/n_*off
        if can(x,y,r,wall,hardok) and far(x,y,d): add(k,x,y,s*R.uniform(.92,1.08),d)
for (x,y),z,i in CUTS: (put(PM[int(abs(x))%5],x,y,.6,x,z,ix=1) if i<0 else put(R.choice(FLW[(i//3)%3] if i%3 else SHR),x,y,.8,x,z,ix=1))
def tub(b,x,y,r_=1.9): b.cyl(r_,0,.8,"shw","soil" if "soil" in MATS else "greenw",cx=x,cy=-y,n=24,r1=r_*1.08); put(PM[int(abs(x*3+y))%5],x,y,.95*R.uniform(.92,1.08),x,.7,ix=1); [put(R.choice(SHR+FLW[1]),x+r_*.62*math.cos(a),y+r_*.62*math.sin(a),.6,a,.7,ix=1) for a in np.arange(0,6.2,1.25)]; rem(x,y,3)
b=B()
for x in (CX-8.4,CX+8.4): [tub(b,x,y,1.7) for y in (478,488,498,508)]
[tub(b,x,455.6,1.5) for x in (-120.5,-111,-77,-67.5)]
for x,y in ((-166,462),(-166,427),(-153,427),(-138,407),(-141,455),(-46,409),(-47,424),(-12,411.6),(-12,444),(-28,474),(-28,508),(-170,509),(-70,508),(-118,508),(-44,470),(-60,470.6)):
    if can(x,y,.6,1.9,True) and not grn.buffer(1).contains(Point(x,y)): tub(b,x,y)
b.done("tubs")
for q in GREENS:
    a_,b_,c_,d_=q.bounds; e=LineString(q.buffer(-.9).exterior.coords); c9=FLW[int(abs(a_))%3]
    for i in range(int(e.length/1.4)): p=e.interpolate(i*1.4); rem(p.x,p.y,1.2); put(R.choice(c9 if i%5 else SHR),p.x,p.y,.78,i,0,ix=1)
    for _ in range(160):
        x,y=R.uniform(a_,c_),R.uniform(b_,d_)
        if q.buffer(-1.9).contains(Point(x,y)) and far(x,y,6.4) and can(x,y,.6,2.6,True): add(TR if min(c_-a_,d_-b_)>8 and R.random()<.6 else PM,x,y,.85,6.4)
for q in polys(med): a,b_,c,d=q.bounds; L_=LineString([((a+c)/2,b_+3),((a+c)/2,d-3)]) if d-b_>c-a else LineString([(a+3,(b_+d)/2),(c-3,(b_+d)/2)]); [(put(R.choice(PM),L_.interpolate(t).x,L_.interpolate(t).y,.95,R.uniform(0,6),0,ix=1),[put(R.choice(SG),L_.interpolate(t+u).x,L_.interpolate(t+u).y,.8,u,0,ix=1) for u in (3,6)]) for t in np.arange(2,L_.length-7,10) if not bridges.buffer(2.6).contains(L_.interpolate(t))]
for q in GREEN: c=q.centroid; put(R.choice(PM if R.random()<.7 else TR),c.x,c.y-1.6,.72,R.uniform(0,6),ix=1); [put(R.choice(SHR),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
for c_,r_ in ((RL,8.6),): [put(R.choice(FLW[0] if i%2 else FLW[1]),c_[0]+rr9*math.cos(a),c_[1]+rr9*math.sin(a),.8,a,0,ix=1) for rr9 in (r_,r_+1.4) for i,a in enumerate(np.arange(0,6.28,1.5/r_))]
for a in np.arange(0,6.28,.524): put(SG[0],20+8.2*math.cos(a),310+8.2*math.sin(a),.9,a,0,ix=1)
allL=unary_union([lotS.buffer(1.5),LU.buffer(1.5)]).buffer(.1)
for l_ in (allL,LD.buffer(1.5),LV.buffer(1.5)):
    for q in polys(l_): row(LineString(q.buffer(1.7).exterior.coords),0,1.8,SHR,1.05,1.3,1.2,.8); row(LineString(q.buffer(4.7).exterior.coords).intersection(sbox(-500,216,100,600)) if l_ is not allL else LineString([(-375,292),(-375,216)]),0,12,PM,.85,6,4,1.6)
row(LineString(rr(-173,403,-3,514,8).buffer(3).exterior.coords),0,9,PM,1.0,5,3); row(LineString(rr(-173,403,-3,514,8).buffer(1.6).exterior.coords),0,1.6,SHR,.95,1.2,1.2,.7); [row(l,s*14,11,PM,.95,6) for l in (LineString([(20,336),(20,560)]),LineString([(BV,150),(BV,280)])) for s in (-1,1)]
gd=prep(sbox(-190,396,0,526))
for _ in range(240):
    x,y=R.uniform(-190,0),R.uniform(396,526)
    if can(x,y,2.6,4) and far(x,y,7): add(TR if R.random()<.5 else PM,x,y,R.uniform(.8,1.05),7)
for _ in range(26000):
    x,y=R.uniform(-446,64),R.uniform(190,580)
    if y<215 and (x>-388 or x<-412): continue   # the lawn below Azure Palms
    if not gd.contains(Point(x,y)) and can(x,y,3.6,4.8) and far(x,y,5.8): add(TR if R.random()<.7 else PM,x,y,R.uniform(.82,1.18),R.uniform(5.1,6.3))
b=B(); LP=[]
def lamp(x,y):
    if can(x,y,.05,1,True) and all((x-u)**2+(y-v)**2>110 for u,v in LP): LP.append((x,y)); b.cyl(.13,0,4.6,"shw",cx=x,cy=-y,n=5); b.cyl(.9,4.6,4.85,"shw","warm2",cx=x,cy=-y,n=12)
[lamp(e.interpolate(t).x,e.interpolate(t).y) for q in polys(plaza.buffer(-1.2)) for e in (LineString(q.exterior.coords),) for t in np.arange(4,e.length,16)]; [lamp(x,y) for x in (-117,-71) for y in (447,458,473)]; b.done("lamps"); Hr=math.pi/2
for x,y,bl in STALL:
    if R.random()<((.3 if y>400 else .4) if bl else (.62 if y>400 else .74)): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
for x,y,r_ in ((-120,299.4,-Hr),(-80,295.2,-Hr),(-110,308.8,Hr),(-20,313,Hr),(5,300,-Hr),(-280,295.2,-Hr),(-340,299.4,-Hr),(-330,313,Hr),(-220,308.8,Hr),(-160,313,Hr),(10.8,350,math.pi),(24.6,392,0),(29,440,0),(10.8,424,math.pi),(24.6,476,0),(15.4,510,math.pi),(29,524,0),(-393.2,240,0),(-407,262,math.pi),(-389,214,0),(-38,446,.6),(-24,441,-1.2)): put(R.choice(CR),x,y,1,r_)
exec(open("common_render.py").read())
