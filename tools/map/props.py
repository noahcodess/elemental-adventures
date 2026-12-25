"""Things that show up in more than one map piece."""
from places import *
from shapely.geometry import MultiPoint, Polygon, LineString, Point
from mathutils.geometry import tessellate_polygon
def curve(p,close=True,n=10):
    q=[];k=len(p)
    for i in range(k if close else k-1):
        g=lambda j:p[j%k] if close else p[max(0,min(k-1,j))]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n):
            t=s/n; q.append(tuple(.5*((2*b[z])+(-a[z]+c[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(-a[z]+3*b[z]-3*c[z]+d[z])*t**3) for z in (0,1)))
    if not close: q.append(p[-1])
    return q
def footprint(b):
    r=math.radians(b.rot); c,s=math.cos(r),math.sin(r); return MultiPoint([(b.at[0]+x*c-y*s,-(b.at[1]+x*s+y*c)) for x,y,z in b.v]).convex_hull
def ship(x,y,rot,S,z=0):
    b=B(x,y,rot,.3+z); L,W=28*S,5.8*S; b.T=move(z=5.2*S); hull(b,L,W,5.6*S,(("red",0,.36),("white",.36,.42),("navy",.42,.74),("cream",.74,.82),("navy",.82,.95),("gold",.95,1)),"deck",n=28,m=16,sheer=.3,stern=.8)
    for s in (-1,1):
        for i in range(13): t=-.74+i*.115; w=W*(max(0,1-max(0,t)**2.6)**.8)*(1-.2*max(0,-t)**2.2)*.985; b.box(1*S,.3*S,-1.35*S+1.6*S*t*t*.5,-.55*S+1.6*S*t*t*.5,"black","black",cx=L*t,cy=s*w)
        tube(b,[(L*t,s*(W*(max(0,1-max(0,t)**2.6)**.8)*(1-.2*max(0,-t)**2.2)+.12),5.6*S*.3*t*t*(1.3 if t>0 else .8)+.15) for t in [i/20*1.94-.97 for i in range(21)]],.2*S,"neonc",5)
    b.box(10*S,8*S,-.4,3.4*S,"woodd","deck",cx=-20*S); b.wins(b.rect(10*S,8*S,-20*S),.4*S,3*S,1,1.8*S,"glassw","gold",.6,.7); b.rim(b.rect(10*S,8*S,-20*S),3.4*S,.25*S,.8*S,"gold"); b.box(4*S,3*S,3.4*S,5.2*S,"white","deck",cx=-21*S); stick(b,(-17*S,0,3.4*S),(-17*S,0,5*S),.15*S,"gold"); ring(b,-17*S,0,5.2*S,.9*S,.13*S,"wood",axis="x",n=14,m=5)
    b.box(7*S,3.6*S,-.4,1.5*S,"white","deck",cx=1*S); b.box(4*S,2.4*S,-.4,1.1*S,"woodd","glasst",cx=-7*S); b.box(3*S,2.2*S,-.2,1.5*S,"woodd","wood",cx=14*S); b.T=move(-3*S,3.6*S,1.4*S); hull(b,2.6*S,.8*S,.9*S,(("white",0,.8),("red",.8,1)),"wood",n=8,m=5); b.T=move(-3*S,-3.6*S,1.4*S); hull(b,2.6*S,.8*S,.9*S,(("white",0,.8),("red",.8,1)),"wood",n=8,m=5); b.T=move(z=5.2*S)
    stick(b,(25*S,0,1.4*S),(39*S,0,6.4*S),.42*S); ball(b,29.4*S,0,2.2*S,1.1*S,.45*S,.7*S,"gold",10,6)
    M3=((-13.5,30),(1.5,35),(14.5,30))
    for mx,mh in M3:
        stick(b,(mx*S,0,0),(mx*S,0,mh*S),.44*S); b.cyl(1.05*S,mh*.56*S,(mh*.56+.9)*S,"woodd","deck",cx=mx*S,n=10,r1=1.35*S)
        for k in range(4):
            z0=(4.6+k*(mh-7)/4)*S; hh=((mh-7)/4-.9)*S; w0=(9.8-k*1.75)*S; w1=(8.7-k*1.75)*S; stick(b,(mx*S,-w1-1,z0+hh),(mx*S,w1+1,z0+hh),.23*S); tube(b,[(mx*S-.25,-w1-1,z0+hh+.3),(mx*S-.25,w1+1,z0+hh+.3)],.13*S,"neonc",4) if k in(1,3) else None; G=8
            P=lambda uu,vv:((mx+.9)*S+2.9*S*max(0,math.sin(uu*3.1416))*max(0,math.sin((.1+vv*.9)*3.1416))**.8,(uu*2-1)*(w0+(w1-w0)*vv),z0+hh*vv)
            for u in range(G):
                for v in range(5): q=[P(u/G,v/5),P((u+1)/G,v/5),P((u+1)/G,(v+1)/5),P(u/G,(v+1)/5)]; b.face(q,"white",True)
        for s in (-1,1):
            for d in (-2.6,-1,.6): stick(b,(mx*S,s*.3,mh*.56*S),((mx+d-1)*S,s*W*.97,.4*S),.07*S,"rope",4)
        b.face([(mx*S,0,(mh+.2)*S),((mx-4.4)*S,.4,(mh-.3)*S),(mx*S,0,(mh-1.9)*S)],"red"); b.face([(mx*S,.02,(mh+.2)*S),(mx*S,.02,(mh-1.9)*S),((mx-4.4)*S,.42,(mh-.3)*S)],"red")
    for z,xx in ((25,33),(20,29),(14,36)): b.face([(15*S,0,z*S),(xx*S,.9*S,(4.4 if xx>30 else 3)*S),(17*S,.2,4.6*S)],"sail"); b.face([(15*S,.05,z*S),(17*S,.25,4.6*S),(xx*S,.95*S,(4.4 if xx>30 else 3)*S)],"sail")
    b.T=None; f=footprint(b); b.done("ship"); return f
def boat(x,y,rot,s=1,c="white",top="teal",cab=True,z=0):
    b=B(x,y,rot,.7*s+z); hull(b,7*s,2.1*s,1.7*s,((c,0,.72),(top,.72,1)),"deck",n=14,m=8,sheer=.24,stern=.92)
    if cab: b.box(6.4*s,2.9*s,-.3,1.5*s,"glass","white",cx=-1.2*s); b.box(7.4*s,3.4*s,1.5*s,1.8*s,top,"white",cx=-1.2*s); b.box(3*s,2*s,1.8*s,2.1*s,top,top,cx=-1.8*s)
    b.done()
def fount(x,y,r,mat="stone"):
    b=B(x,y); b.cyl(r,0,1.1,mat,"trim",n=36); b.cyl(r*.88,1.1,1.15,"trim","pool",n=36); b.cyl(r*.24,1,2.4,mat,"pool"); b.cyl(r*.07,2.4,5,"white","white",r1=r*.02)
    for i in range(14): a=i*.4488; tube(b,[((r*.24+(r*.52)*k/6)*math.cos(a),(r*.24+(r*.52)*k/6)*math.sin(a),1.3+1.9*math.sin(k/6*3.1416)) for k in range(7)],.12,"white",4,False)
    f=footprint(b); b.done(); return f

def plate(b,poly,z,mat):
    """flat shape at height z, any outline"""
    for p in ([poly] if poly.geom_type=="Polygon" else [q for q in poly.geoms if q.geom_type=="Polygon"]):
        if p.area<.02: continue
        L=[[Vector((x,-y,0)) for x,y in list(r.coords)[:-1]] for r in [p.exterior]+list(p.interiors)]; F=[v for l in L for v in l]
        for t in tessellate_polygon(L):
            q=[F[i] for i in t]; a=(q[1]-q[0]).cross(q[2]-q[0]).z; b.face([(v.x,v.y,z(v.x,-v.y) if callable(z) else z) for v in (q if a>0 else q[::-1])],mat)
def block(b,poly,z0,z1,side,top):
    """solid with straight walls, any outline"""
    for p in ([poly] if poly.geom_type=="Polygon" else [q for q in poly.geoms if q.geom_type=="Polygon"]):
        if p.area<.02: continue
        for r in [p.exterior]+list(p.interiors):
            c=list(r.coords)
            for u,v in zip(c,c[1:]): b.face([(u[0],-u[1],z0),(v[0],-v[1],z0),(v[0],-v[1],z1),(u[0],-u[1],z1)],side); 
    plate(b,poly,z1,top)
def ring_of(p): c=[(x,-y) for x,y in list(p.exterior.coords)[:-1]]; return c if Polygon(c).exterior.is_ccw else c[::-1]
def bus(x,y,rot,c="teal",z=0):
    b=B(x,y,rot); b.box(12,2.7,.5,3.3,c,"white"); b.wins(b.rect(12,2.7),1.5,3,1,1.7,"glassd",None,.86,.8); b.box(5,1.6,3.3,3.7,"white","roofw",cx=-1); b.box(1.6,1.2,3.3,3.6,"metal","metal",cx=4); [b.box(1.1,2.8,0,.9,"rubber",cx=sx*3.9) for sx in (-1,1)]; b.box(12.1,2.8,.9,1.2,"white","white"); b.done()
def shelter(x,y,w=11,rot=0):
    b=B(x,y,rot); [b.cyl(.13,0,3,"steel",cx=sx*(w/2-.6),cy=.9,n=6) for sx in (-1,1)]; b.face([(-w/2,-1.5,3.5),(w/2,-1.5,3.5),(w/2,1.6,2.9),(-w/2,1.6,2.9)],"glassb"); b.box(w,.2,3.4,3.7,"tinteal",cy=-1.5); b.box(w,.2,2.8,3.1,"tinteal",cy=1.6); b.box(w-2,.12,.4,2.7,"glassb",cy=1.2); b.box(w-4,.6,.5,.7,"wood","wood",cy=.5); b.box(1.2,.3,.6,2.6,"navy",cx=w/2-1.6,cy=.9); b.done()
def pole(b,x,y,h=6.4,two=True): b.cyl(.14,0,h,"dark",cx=x,cy=-y,n=5); [b.box(1.5,.36,h,h+.2,"dark","dark",cx=x+s*.9,cy=-y) for s in ((-1,1) if two else (1,))]
def signal(b,x,y): b.cyl(.16,0,5.6,"dark",cx=x,cy=-y,n=6); b.box(4.6,.2,5.4,5.6,"dark",cx=x-2.2,cy=-y); [b.box(.6,.5,4.4,5.7,"yellow","dark",cx=x-1.6-k*2.2,cy=-y) for k in (0,1)]; [b.box(.3,.1,5.2,5.5,"red",cx=x-1.6-k*2.2,cy=-y-.3) for k in (0,1)]
