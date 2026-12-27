"""Omni Stonegate Resort: long, low walls of rough gray stone with dim warm light, curved around a pool garden like a ravine. See omni_plan.py."""
import sys, time, os, cv2, json, numpy as np
from shapely.prepared import prep
from arena import letter; from steam import metals, edge_pts, wall_at; from dunes import *; from omni_plan import *; from paint2 import Ground
PX=int(sys.argv[1]) if len(sys.argv)>1 else 1200; SPP=int(sys.argv[2]) if len(sys.argv)>2 else 6; OUT=sys.argv[3] if len(sys.argv)>3 else "o1"; GN="go"; PLAT=[]; water=Point(-9999,0).buffer(1)
R=random.Random(61); K=float(os.environ.get("K","3")); VW,VH=VIEW[2]-VIEW[0],VIEW[3]-VIEW[1]; W0=sbox(*G0)
g=Ground(*G0,k=K,seed=41); dr=lambda L,f,pts,v,w=1: cv2.polylines(L,[np.array([f(p) for p in pts],np.int32)],False,v,w,cv2.LINE_AA,4)
exec(open("common_ground.py").read())
GRN=("#6fa444","#82b653","#95c462"); SLT=("#8d9094","#9da0a4","#afb2b5"); PAV=("#a5a5a3","#b5b5b2","#c6c5c1")
def flag(s,v=70):   # big cut stones that don't line up
    def d(L,f):
        Q=random.Random(5); y=BB[1]
        while y<BB[3]:
            h=Q.choice((s*.7,s,s*1.3)); dr(L,f,[(BB[0],y),(BB[2],y)],v); x=BB[0]+Q.uniform(0,s)
            while x<BB[2]: dr(L,f,[(x,y),(x,y+h)],v); x+=Q.choice((s,s*1.4,s*2))
            y+=h
    return d
grounds=unary_union([bld.buffer(9),PC(list(WN.coords)+list(WS.coords)[::-1]),sbox(1116,470,1312,570).buffer(-12).buffer(12)]).difference(rd.buffer(.4)).difference(LOT)
lay(unary_union([rd.buffer(13),grounds.buffer(3)]).intersection(W0.buffer(-1)).difference(LOT),GRN,None,rim=None)
beds0=unary_union([bld.buffer(5.5)]).difference(roads.buffer(1)); lay(beds0,("#7b766c","#8d887c","#a09b8e"),None,rim="#6d6a63")   # dark gravel along the walls
[lay(aff.scale(Point(x,y).buffer(s+.8),1.25,.72),("#7b766c","#8d887c","#a09b8e"),None,rim="#6d6a63") for x,y,s in ((1146,500,7),(1164,511,5.5),(1140,522,4),(1262,512,7),(1282,503,5.5),(1291,524,5),(1246,532,3.6),(1300,488,5))]; lay(ledge1,("#77824f","#8a955c","#9aa668"),None,rim="#74777a"); lay(unary_union([deckU,deckL]),SLT,flag(2.2),rim="#5d6064")
lay(plaza,PAV,flag(2.8),rim="#74777a"); lay(walks.difference(plaza.buffer(-.1)),PAV,flag(2.2),rim="#74777a")
g.lay(rd.intersection(W0),("#6f7278","#7d8086"),(18,4),edge=.12,rim="#cfcabd"); lay(tramrd.intersection(W0),("#8b8780","#989389","#a5a095"),None,rim="#c9c4b7")
g.lay(LOT.buffer(1.5),("#767a80","#868a8f"),(22,4),edge=.08,rim="#d6d3c8"); g.lay(unary_union([l.buffer(3.9,cap_style=2) for l in (lkl,lke)]).intersection(LOT.buffer(1.6)),("#72757b","#80838a"),(18,4),edge=0,shadow=0)
for q in polys(med)+[Point(LC).buffer(LR-5.6)]: g.lay(q.intersection(W0),("#7fa84f","#9bbf66"),edge=.2,rim="#e6e3d8",shadow=.2)
jx=unary_union([o.buffer(4) for o in OPN]); 
for l in mrs: stripe(l,W_,.22,(3,4)); [stripe(par(l,d),W_,.2) for d in (-3.9,3.9)]
jx=unary_union([sbox(1314,540,1346,620),BAY.buffer(2),Point(LC).buffer(LR+7)]); [stripe(par(drv,d),Y_,.18) for d in (-.26,.26)]; stripe(LineString(Point(LC).buffer(LR).exterior.coords),W_,.18,(2,2.4),None)
tl=LineString(LineString([(1143,537),(1173,537)]).buffer(10.8,24).exterior.coords)
for o in (-.9,.9): g.line(list(LineString([(1143,537),(1173,537)]).buffer(10.8+o,24).exterior.coords),"#5e6166",.18); g.line(list(par(tramw,o).coords),"#5e6166",.18)
for a in ((1300,553.6,180),(1300,558.5,0),(1323.2,470,90),(1323.2,640,90),(1336.8,480,-90),(1336.8,630,-90),(1240,676.4,180),(1240,683.6,0)): arrow(*a)
word("BUS",1262,564.6,2.0); zebra(CX,515.5,9,"y") if False else None; zebra(CX-14,556.5,7,"y")
lot(LOT,(CX-14,),lambda x,y,s:y<585 and abs(x-CX+14)<17)
g.save("/tmp/"+GN); print("ground",round(time.process_time())); g._im=None; del g.wet
bpy.ops.wm.read_factory_settings(use_empty=True); basics(); more(); metals(); tropics(); space(); lunar2(); canal=water; CUTS=[]
for i,c in enumerate(("#7b7e82","#8b8e92","#9b9ea2","#acaeb1")): M(f"rk{i}",c,1,.3,.6,1.5); M(f"rt{i}",c,1,.2,.8,.9)
M("bldr","#8b8d8f",1,.3,.35,1.6); M("bldr2","#75787b",1,.3,.35,1.6); M("char","#686b6f",.95,.14,.4,.5); M("charl","#7d8084",.95,.12,.4,.4); M("blkf","#24272b",.5,.06); M("brnz","#7a4b2c",.42,.16,.4,.25,"seam",.3,metal=.35,spec=.6); M("brnzl","#a86a3d",.4,.1,.4,.1,metal=.35,spec=.6); M("warmd","#f0a94e",.4,.1,.3,0,emit=.55); M("gldk","#26394a",.06,.2,.3,0,spec=1); M("gldl","#4d7488",.06,.2,.3,0,spec=1); M("tealp","#1c93b4",.08,.16,.4,.12,spec=.8); M("tealm","#2fb0c8",.08,.14,.5,.12,spec=.8); M("teals","#6fd3dc",.1,.1,.6,.1,spec=.7); M("ledw2","#fff6e2",.4,0,1,0,emit=.8); M("eblk","#1d2026",.6,.1); M("mead","#74834a",1,.34,1.2,1.3)
exec(open("common_terrain.py").read()); solid=[bld.buffer(2),PORT.buffer(1.5)]+[q.buffer(1) for q in POOLS]+[Point(t).buffer(4) for t in TUBS]
# ═════════ rough stone: walls stacked from thin layers, each one a little different, the way a ravine is cut
WR=random.Random(9)
def rough(P,lo,hi,step=2.1):
    e=LineString(P.exterior.coords); n=max(8,int(e.length/step)); o=[]; k=WR.uniform(lo,hi)
    for i in range(n):
        p,q=e.interpolate(i*e.length/n),e.interpolate((i*e.length/n+.2)%e.length); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; k=.45*k+.55*WR.uniform(lo,hi); s=1 if P.exterior.is_ccw else -1; o.append((p.x+dy/l*k*s,p.y-dx/l*k*s))
    q=PC(o).buffer(0); return max(polys(q),key=lambda z:z.area) if q.geom_type!="Polygon" else q
def strata(b,P,z0,z1,lo=-.35,hi=.75,th=1.05,cap=True):
    z=z0
    while z<z1-.2:
        t=min(z1-z,th*WR.uniform(.7,1.35)); i=WR.choice((0,1,1,2,2,3)); block(b,rough(P,lo,hi),z,z+t,f"rk{i}",f"rt{min(3,i+1)}"); z+=t
def slots(b,P,z0,nf,fh=3.5,step=3.95,off=.86,skip=None,p=.62):
    """not many windows: narrow dark slots, some lit, and now and then a tall slit through every floor"""
    for i,(x,y,ux,uy) in enumerate(edge_pts(P,step)):
        if skip is not None and skip.contains(Point(x,-y)): continue
        if i%7==3: wall_at(b,x,y,ux,uy,1.7,z0+.5,z0+nf*fh-.8,"blkf",off); [wall_at(b,x,y,ux,uy,1.3,z0+.8+f*fh,z0+f*fh+2.95,"warmd" if WR.random()<.45 else "gldl",off+.09) for f in range(nf)]; continue
        for f in range(nf):
            if WR.random()>p: continue
            w=WR.choice((.85,1.0,2.1)); z=z0+f*fh; wall_at(b,x,y,ux,uy,w+.34,z+.62,z+3.0,"blkf",off); wall_at(b,x,y,ux,uy,w,z+.8,z+2.82,"warmd" if WR.random()<.34 else ("gldl" if WR.random()<.45 else "gldk"),off+.09)
def roofing(b,P,L,z,green=True):   # a low stone edge, dark gravel, and a strip of meadow down the middle
    block(b,P.buffer(.5).difference(P.buffer(-.75)),z,z+.95,"rk2","rt3"); block(b,P.buffer(-.7),z,z+.25,"char","char"); q=P.buffer(.62).difference(P.buffer(.3)); block(b,q,z-.32,z-.1,"warmd","warmd")
    if L is None: return
    T=L.length; s=7.
    while s<T-13:
        ln=min(WR.uniform(15,22),T-7-s); seg=part(L,s,s+ln)
        block(b,seg.buffer(3.9),z+.25,z+.8,"charl","mead"); mid_=[seg.interpolate(t) for t in np.arange(1.2,ln-1,1.5)]; [CUTS.append(((p.x+WR.uniform(-2.9,2.9),p.y+WR.uniform(-2.6,2.6)),z+.7,i)) for i,p in enumerate(mid_*2)]
        p=L.interpolate(min(T-5,s+ln+3.2)); q=L.interpolate(min(T-5,s+ln+3.5)); a=math.degrees(math.atan2(-(q.y-p.y),q.x-p.x)); b.T=move(p.x,-p.y,z,a); b.box(1.9,9,.2,1.15,"blkf","blkf"); b.box(1.5,8.6,1.15,1.25,"warmd","warmd"); b.T=None; s+=ln+6.4
b=B(); skipS=LOB.buffer(3)
for l,sk in ((WN,None),(WS,skipS)):
    (l3,n3),(l4,n4)=steps(l); P3,P4=wing(l3),wing(l4); strata(b,P3,0,3*FH); strata(b,P4,3*FH,4*FH); slots(b,P3,0,3,skip=sk); slots(b,P4,3*FH,1,skip=sk)
    for q in polys(P3.difference(P4.buffer(.4))): block(b,q,3*FH,3*FH+.25,"char","char"); block(b,q.buffer(.4).difference(q.buffer(-.7)).difference(P4.buffer(.5)),3*FH,3*FH+.9,"rk2","rt3")
    roofing(b,P4,l4,4*FH)
for l in (LKW,LKE): P=wing(l,14); strata(b,P,0,2*FH+.4); slots(b,P,0,2); roofing(b,P,l,2*FH+.4)
b.done("wings")
# ═════════ the lobby: a glass drum under a low bronze dome, tall stone towers on both sides, and three stone arches out front
b=B(); strata(b,LOB,0,11.5,-.2,.45); slots(b,LOB,0,3,3.6,4.6,.6,p=.5); roofing(b,LOB,None,11.5); dx,dy,dr_=DOM
b.cyl(dr_,0,15.2,"gldl","char",cx=dx,cy=-dy,n=48)
for k in range(48):
    a=k*.1309; b.box(.3,.3,0,15.2,"blkf",cx=dx+(dr_+.1)*math.cos(a),cy=-dy+(dr_+.1)*math.sin(a))
    if math.sin(a)<.2:
        for f in range(4):
            if WR.random()<.62: u0,u1=a+.02,a+.11; b.face([(dx+(dr_+.12)*math.cos(u),-dy+(dr_+.12)*math.sin(u),z) for u,z in ((u0,f*3.8+.4),(u1,f*3.8+.4),(u1,f*3.8+3.4),(u0,f*3.8+3.4))],"warmd")
for z in (3.8,7.6,11.4): ring(b,dx,-dy,z,dr_+.15,.2,"blkf",n=48,m=5)
b.cyl(dr_+1.7,15.2,16.2,"rk3","rt3",cx=dx,cy=-dy,n=52); ring(b,dx,-dy,15.1,dr_+1.2,.2,"warmd",n=48,m=5); b.dome(dr_-.2,16.2,5.6,"brnz",cx=dx,cy=-dy,n=48,k=9); b.cyl(2.5,21.3,22.6,"gldl","brnzl",cx=dx,cy=-dy,n=24); b.dome(2.4,22.6,1,"brnzl",cx=dx,cy=-dy,n=24,k=4); b.cyl(.14,23.4,26,"blkf",cx=dx,cy=-dy,n=6)
for k in range(12): a=k*.5236; tube(b,[(dx+(dr_-.1)*math.cos(t)*math.cos(a),-dy+(dr_-.1)*math.cos(t)*math.sin(a),16.25+5.65*math.sin(t)) for t in np.linspace(0,1.36,9)],.17,"brnzl",5,False)
for q in PYL:
    x0,y0,x1,y1=q.bounds; cx_,cy_=(x0+x1)/2,-(y0+y1)/2; strata(b,q,0,20,-.1,.35,1.4); b.prism(b.rect(x1-x0+2.6,y1-y0+2.6,cx_,cy_),20,20.8,"blkf","rt3"); b.prism(b.rect(x1-x0+4.2,y1-y0+4.2,cx_,cy_),20.8,21.7,"blkf","charl")
    b.box(1.5,.3,1,19.2,"blkf",cx=cx_,cy=-y1-.45); b.box(1.0,.3,1.4,18.8,"warmd",cx=cx_,cy=-y1-.6); [b.box(.4,.5,.2,14,"warmd",cx=cx_+s*2.6,cy=-y1-.45) for s in (-1,1)]
x0,y0,x1,y1=PORT.bounds; HP=8.2   # the arches
def arches(y,n=3):
    w=(x1-x0)/n; r=w*.33
    for i in range(n):
        c=x0+w*(i+.5); A=[(c-r,0)]+[(c-r*math.cos(t),3.4+r*math.sin(t)) for t in np.linspace(0,math.pi,15)]+[(c+r,0)]; X0,X1=x0+w*i,x0+w*(i+1)
        for (px,pz),(qx,qz) in zip(A[1:-1],A[2:-1]): b.face([(px,-y,pz),(qx,-y,qz),(qx,-y,HP),(px,-y,HP)],"rk2"); b.face([(px,-y,pz),(qx,-y,qz),(qx,-y+1.6,qz),(px,-y+1.6,pz)],"rk0")
        for a_,c_ in ((X0,c-r),(c+r,X1)): b.box(c_-a_,1.6,0,HP,"rk1","rt2",cx=(a_+c_)/2,cy=-y+.8)
        tube(b,[(p[0],-y-.12,p[1]) for p in A],.24,"rt3",6); b.cyl(.55,4.6,5.7,"warmd","warmd",cx=c,cy=-y+3,n=10)
arches(y1); [b.box(1.6,y1-y0-1.7,0,HP,"rk1","rt2",cx=x_,cy=-(y0+y1)/2+.85) for x_ in (x0+.8,x1-.8)]; b.box(x1-x0,1.2,HP-1,HP,"rk1","rt2",cx=(x0+x1)/2,cy=-y0-.6); q=PORT.buffer(1.0,join_style=2); block(b,q,HP,HP+.8,"blkf","charl"); block(b,q.difference(PORT.buffer(.3,join_style=2)),HP+.8,HP+1.2,"rk3","rt3"); block(b,sbox(x0+5,y0+3,x1-5,y1-4),HP+.8,HP+1.5,"blkf","mead"); block(b,sbox(CX-6,494,CX+6,500),5,5.7,"blkf","charl")
b.box(33,.4,HP+.8,HP+5.2,"blkf","blkf",cx=CX,cy=-y1-.7); b.done("lobby"); letter("OMNI STONEGATE",CX,-y1-1.2,HP+1.35,3.1,0,"ledw2",d=.4)
# ═════════ the ravine garden: stone ledges that step down to the water
b=B(); IN=inside.buffer(-1.2); dk=unary_union([deckU,deckL])
r1=IN.difference(dk.buffer(3.6)); r2=IN.difference(dk.buffer(7.6))
for q,z0,z1 in [(q,0,1.0) for q in polys(r1)]+[(q,1.0,2.1) for q in polys(r2)]:
    if q.area<14: continue
    hol=[PC(h) for h in q.interiors]; out=PC(q.exterior.coords)
    edge=[LineString(h.exterior.coords) for h in hol]+[LineString(out.exterior.coords)]
    block(b,q,z0,z1,"rk1","mead"); 
    for e in edge:   # rough blocks along every edge
        for t in np.arange(0,e.length,1.9):
            p=e.interpolate(t+WR.uniform(-.3,.3)); s=WR.uniform(.8,1.4); b.T=move(p.x,-p.y,z0,WR.uniform(0,180)); b.box(s*1.7,s*1.25,-.1,(z1-z0)*WR.uniform(.95,1.35),f"rk{WR.randrange(4)}",f"rt{WR.randrange(1,4)}"); b.T=None
led=dk.buffer(3.45).difference(dk.buffer(3.2)).intersection(IN); [block(b,z,.12,.3,"warmd","warmd") for z in polys(led)]
UZ=1.5
def pool(Q,z,deck=None):
    if deck is not None: block(b,deck,0,z,"rk1","rt3")
    block(b,Q.buffer(1.0),z-.6,z+.32,"charl","rt3"); plate(b,Q.buffer(-.1),z+.36,"teals"); plate(b,Q.buffer(-1.5),z+.39,"tealm"); plate(b,Q.buffer(-4.6),z+.42,"tealp"); e_=Q.buffer(-.15).difference(Q.buffer(-.42)); block(b,e_,z+.3,z+.44,"warmd","warmd")
dU=deckU.difference(deckL.buffer(1.5)); block(b,max(polys(dU),key=lambda z:z.area),0,UZ-.35,"rk1","charl"); pool(UP,UZ-.35); pool(LO,0)
fx,fy=FALL; fx=(UP.bounds[2]+LO.bounds[0])/2
def rockpile(x,y,s,n=6,z=0):
    for i in range(n): a=WR.uniform(0,6.28); d=WR.uniform(0,s*1.2); r=s*WR.uniform(.45,.95); ball(b,x+d*math.cos(a),-y-d*.75*math.sin(a),z+r*.3,r*1.15,r,r*WR.uniform(.7,1.1),"bldr" if i%3 else "bldr2",7,4)
for i in range(4): y=fy-4.5+i*3; b.box(5.2,2.7,.1,1.25-.18*(i%2),"rk1","tealm",cx=fx,cy=-y); [tube(b,[(fx+1.2,-y+u,1.5),(fx+3,-y+u,1.2),(fx+4.4,-y+u,.45)],.34,"sprayw",5,False) for u in (-.8,.1,.9)]
for y,s in ((fy-8.6,2.2),(fy+8.6,2.2)): rockpile(fx,y,s)
for (x,y),z in zip(TUBS,(UZ-.35,0)): b.cyl(3.6,0,z+.9,"rk1","rt3",cx=x,cy=-y,n=22); b.cyl(2.9,z+.9,z+.95,"teals","teals",cx=x,cy=-y,n=22); ring(b,x,-y,z+.97,2.75,.1,"warmd",n=22,m=4)
# fire pits, the pool bar
for x,y in ((1176,447.5),(1239,390.5),(1262,446),(1180,391.5)):
    if not any(q.buffer(2).contains(Point(x,y)) for q in POOLS): b.cyl(1.5,0,.8,"rk0","blkf",cx=x,cy=-y,n=12); b.cyl(1,.8,1.3,"warmd","warmd",cx=x,cy=-y,n=10,r1=.4); solid.append(Point(x,y).buffer(3))
bxp=(1240,452); b.done("garden")
# ═════════ rocks at the foot of the walls, and the cascade in the arrival circle
b=B()
for P in (wing(WS),wing(WN)):
    e=LineString(P.buffer(2.7).exterior.coords)
    for t in np.arange(0,e.length,5.2):
        p=e.interpolate(t+WR.uniform(-1.5,1.5))
        if WR.random()<.55 and not (LOB.buffer(8).contains(p) or roads.buffer(2).contains(p) or bld.buffer(1.2).contains(p) or plaza.contains(p) or walks.buffer(1).contains(p) or dk.buffer(1).contains(p)): s=WR.uniform(.8,1.7); rockpile(p.x,p.y,s,4); solid.append(p.buffer(s))
x,y=LC; b.cyl(9.2,0,.8,"rk1","rt3",cx=x,cy=-y,n=36); b.cyl(8.3,.8,.85,"tealm","tealm",cx=x,cy=-y,n=36); ring(b,x,-y,.9,8.2,.12,"warmd",n=36,m=4)
for r_,z in ((5.6,1.9),(3.6,3.1),(1.8,4.4)): block(b,rough(Point(x,y).buffer(r_),-.3,.5,1.3),.5,z,"rk2","rt3"); b.cyl(r_*.72,z,z+.06,"teals","teals",cx=x,cy=-y,n=22)
for a in np.arange(0,6.28,.63): [tube(b,[(x+r0*math.cos(a+k),-y+r0*math.sin(a+k),z0),(x+(r0+.8)*math.cos(a+k),-y+(r0+.8)*math.sin(a+k),z0-.5),(x+(r0+1.1)*math.cos(a+k),-y+(r0+1.1)*math.sin(a+k),z1)],.2,"sprayw",4,False) for r0,z0,z1,k in ((1.4,4.45,3.2,0),(2.9,3.15,2,.3),(4.6,1.95,.9,.1))]
tube(b,[(x,-y,4.4),(x,-y,7),(x,-y,8.6)],[.45,.24,.05],"sprayw",7); solid.append(Point(x,y).buffer(10))
RGD=[]
for x,y,s in ((1146,500,7),(1164,511,5.5),(1140,522,4),(1262,512,7),(1282,503,5.5),(1291,524,5),(1246,532,3.6),(1300,488,5)): RGD.append((x,y,s)); solid.append(aff.scale(Point(x,y).buffer(s),1.25,.72)); [rockpile(x+u*s,y+v*s,s*w,4) for u,v,w in ((-.35,-.1,.26),(.3,-.2,.34),(.05,.25,.2))]
# the sign by the main road
sx,sy=1302,541; strata(b,sbox(sx-8,sy-1.2,sx+8,sy+1.2),0,3.6,-.1,.3,.9); solid.append(sbox(sx-10,sy-3,sx+10,sy+6)); b.box(15.4,.2,.1,.35,"warmd","warmd",cx=sx,cy=-sy-1.7)
# the tram stop
q=sbox(1144,533.6,1172,540.4); [b.cyl(.28,0,4.4,"blkf",cx=x,cy=-537,n=7) for x in (1147,1158,1169)]; block(b,q,4.4,5.1,"blkf","charl"); block(b,q.difference(q.buffer(-.6)),5.1,5.4,"rk3","rt3"); block(b,sbox(1148,535.4,1168,538.6),5.1,5.6,"blkf","mead"); [b.box(4,.9,.1,.6,"dkw" if "dkw" in MATS else "wood","wood",cx=x,cy=-537) for x in (1152,1164)]; solid.append(TLI)
def tramcar(x,y,rot,n=3):
    b.T=move(x,-y,0,rot)
    for i in range(n): u=(i-(n-1)/2)*7.4; b.box(6.8,2.5,.4,1.3,"blkf","blkf",cx=u); b.box(6.7,2.4,1.3,2.7,"gldl","gldl",cx=u); b.box(7,2.7,2.7,3.15,"rk3","rt3",cx=u); b.box(5.6,.7,3.15,3.3,"warmd","warmd",cx=u)
    b.T=None
tramcar(1158,526.2,0); tramcar(1106,541.6,4,2); b.done("arrival"); letter("OMNI STONEGATE",sx,-sy-1.75,1.15,1.45,0,"ledw2",d=.2)
bus(1277,564.4,180,"navy"); shelter(1270,570,9,180); shelter(1284,570,9,180)
# ═════════ planting: soft grasses and dark leaves by the stone, trees all around
NOT=unary_union([sbox(1286,540,1318,556),sbox(1192,500,1236,520)])
TR=[tree(i) for i in range(5)]; PM=[palm(i) for i in range(5)]; SHR=[shrub(i) for i in range(4)]; SG=[clump(i,m) for i,m in enumerate((("sage","sage2","sagel"),("sage2","sage","sagel")))]; TU=[tuft(i,("gold1","gold2")) for i in range(2)]; AG=[agave(i) for i in range(2)]; FLW=[[shrub(20+i,(c,c,"leaf0"))] for i,c in enumerate(("warmd","shw"))]; CR=[car(c) for c in ("white","navy","red","metal","dark","roofw","teal","white","metal")]
pS,pH,pR=prep(unary_union([q.buffer(0) for q in solid])),prep(unary_union([plaza,walks,dk])),prep(unary_union([roads,LOT.buffer(1.5)])); GH={}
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
for (x,y),z,i in CUTS: put(R.choice(TU if i%3==0 else SG),x,y,R.uniform(.7,1.0),x,z,ix=1)
UMB=[umbrella("charl","rk3"),umbrella("brnzl","charl")]; lng=B(); lng.box(.95,2.2,.15,.4,"blkf","rt3"); lng.face([(-.47,.4,.45),(.47,.4,.45),(.47,1.2,1.1),(-.47,1.2,1.1)],"rt3"); LG=lng.done("lng",True)
for Q,z in ((UP,UZ-.35),(LO,0)):
    e=LineString(Q.buffer(3.4).exterior.coords); c=Q.centroid
    for i in range(int(e.length/1.75)):
        p,q=e.interpolate(i*1.75),e.interpolate(min(e.length,i*1.75+.3))
        if i%9>6 or abs(p.x-fx)<7 or any(Point(t).distance(p)<5 for t in TUBS): continue
        a=math.atan2(-(q.y-p.y),q.x-p.x); nx,ny=-math.sin(a),math.cos(a); a=a if nx*(p.x-c.x)-ny*(p.y-c.y)>0 else a+math.pi; put(LG,p.x,p.y,.95,a,z)
        if i%9==3: w=LineString(Q.buffer(5).exterior.coords).interpolate(LineString(Q.buffer(5).exterior.coords).project(p)); put(UMB[(i//9)%2],w.x,w.y,1.05,0,z)
LZ=lambda x,y:2.1 if r2.contains(Point(x,y)) else (1.0 if r1.contains(Point(x,y)) else 0)
S1=prep(IN.difference(dk.buffer(1.4)))
for _ in range(9000):   # the ravine garden
    x,y=R.uniform(1120,1310),R.uniform(368,474)
    if not S1.contains(Point(x,y)) or pS.contains(Point(x,y)): continue
    if R.random()<.05 and far(x,y,9) and IN.buffer(-4).contains(Point(x,y)): rem(x,y,7); put(R.choice(PM if R.random()<.55 else TR),x,y,R.uniform(.62,.85),x,LZ(x,y),ix=1)
    elif far(x,y,1.9): rem(x,y,1.7); put(R.choice(SG+TU+AG+SHR),x,y,R.uniform(.8,1.15),x,LZ(x,y),ix=1)
BD=prep(beds0.difference(bld.buffer(1.6)))
for _ in range(9000):   # along the walls
    x,y=R.uniform(1105,1322),R.uniform(350,500)
    if BD.contains(Point(x,y)) and can(x,y,.7,.6) and far(x,y,2.0): rem(x,y,1.8); put(R.choice(SG+TU+AG+SHR),x,y,R.uniform(.85,1.2),x,0,ix=1)
for a in np.arange(0,6.28,.2): put(R.choice(SG+TU),LC[0]+10.6*math.cos(a),LC[1]+10.6*math.sin(a),.85,a,0,ix=1)
for s in (-1,1):   # palms in stone boxes on the arrival plaza
    b=B()
    for x,y in ((CX+s*22,514),(CX+s*31,506),(CX+s*25,529)):
        if can(x,y,.6,1.4,True): block(b,rough(Point(x,y).buffer(1.9),-.1,.3,1),0,.9,"rk1","soil" if "soil" in MATS else "mead"); put(PM[int(x)%5],x,y,.95,x,.8,ix=1); [put(R.choice(SG),x+1.2*math.cos(a),y+1.2*math.sin(a),.65,a,.8,ix=1) for a in np.arange(0,6.2,1.25)]; rem(x,y,3)
    b.done("boxes")
for x,y,s in RGD:   # grasses and flowers between the rocks
    Q9=aff.scale(Point(x,y).buffer(s),1.25,.72); k9=[]
    for _ in range(260):
        u,v=R.uniform(x-1.3*s,x+1.3*s),R.uniform(y-s,y+s)
        if Q9.contains(Point(u,v)) and all((u-a)**2+(v-c)**2>3 for a,c in k9): k9.append((u,v)); put(R.choice(SG+TU+AG if R.random()<.7 else FLW[len(k9)%2]),u,v,R.uniform(.8,1.1),u,0,ix=1)
rem(sx,sy,9); [put(R.choice(TU+SG+FLW[0]),x,sy+3+.5*(i%2),.85,x,0,ix=1) for i,x in enumerate(np.arange(sx-9,sx+9,1.3))]
for q in polys(med):   # palms down the main road
    m_=MR; 
    for t in np.arange(4,m_.length,10):
        p=m_.interpolate(t)
        if q.buffer(-.8).contains(p) and VIEW[0]-12<p.x<VIEW[2]+12: put(R.choice(PM),p.x,p.y,.95,t,0,ix=1); [put(R.choice(SG+SHR),w.x,w.y,.8,u,0,ix=1) for u in (3,6) for w in (m_.interpolate(t+u),) if q.buffer(-.8).contains(w)]
for q in GREEN: c=q.centroid; put(R.choice(TR if R.random()<.5 else PM),c.x,c.y-1.6,.72,R.uniform(0,6),ix=1); [put(R.choice(SHR),c.x,c.y+u,.8,R.uniform(0,6),ix=1) for u in (1.6,3)]
e=LineString(LOT.buffer(3.2).exterior.coords); row(e,0,1.8,SHR,1.05,1.3,1.2,.8); row(LineString(LOT.buffer(6.2).exterior.coords),0,12,PM,.85,6,4,1.6)
for l in mrs: row(l,(-1 if l is mrs[0] else 1)*7.6,11,PM,.95,6); row(l,(1 if l is mrs[0] else -1)*7.6,11,PM,.95,6)
[row(drv,s*8,10,PM,.95,5,2.4,1.1) for s in (-1,1)]; [row(tramw,s*7,9,TR,.9,5,2.4,1.1) for s in (-1,1)]
gd=prep(grounds.buffer(2))
for _ in range(1500):
    x,y=R.uniform(1108,1322),R.uniform(350,572)
    if gd.contains(Point(x,y)) and can(x,y,2.4,4.2) and not beds0.contains(Point(x,y)) and far(x,y,8.5): add(TR if R.random()<.6 else PM,x,y,R.uniform(.75,1),8)
for _ in range(16000):
    x,y=R.uniform(1060,1400),R.uniform(300,745)
    if not gd.contains(Point(x,y)) and can(x,y,3.4,6) and far(x,y,5.8): add(TR if R.random()<.76 else PM,x,y,R.uniform(.82,1.18),R.uniform(5.1,6.3))
b=B(); LP=[]
def lamp(x,y):
    if can(x,y,.05,.8,True) and all((x-u)**2+(y-v)**2>70 for u,v in LP): LP.append((x,y)); b.cyl(.13,0,3.4,"blkf",cx=x,cy=-y,n=5); b.cyl(.55,3.4,3.7,"blkf","warmd",cx=x,cy=-y,n=10)
for q in polys(plaza)+polys(walks): e=LineString(q.buffer(.5).exterior.coords); [lamp(e.interpolate(t).x,e.interpolate(t).y) for t in np.arange(3,e.length,11)]
for q in polys(dk): e=LineString(q.buffer(-.4).exterior.coords); [lamp(e.interpolate(t).x,e.interpolate(t).y) for t in np.arange(3,e.length,12)]
b.done("lamps"); Hr=math.pi/2
for x,y,bl in STALL:
    if R.random()<(.4 if bl else .72): put(R.choice(CR),x,y,1,0 if R.random()<.5 else math.pi)
for x,y,r_ in ((1323.2,430,0),(1336.8,452,math.pi),(1326.9,520,0),(1323.2,628,0),(1333.1,600,math.pi),(1336.8,380,math.pi),(1300,553.7,-Hr),(1286,558.4,Hr),(1228,547.4,.9),(1203,524,-.8),(1190,676.4,-Hr),(1150,683.6,Hr),(1250,672.7,-Hr),(1110,676.4,-Hr)): put(R.choice(CR),x,y,1,r_)
exec(open("common_render.py").read())
