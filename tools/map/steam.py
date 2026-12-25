"""Steampunk parts: long rounded wings with boiler roofs, gears, pipes, smokestacks, elevators, iron bridges."""
from props import *
from shapely.geometry import Polygon, LineString, Point, box as sbox
from shapely.ops import unary_union
def metals():
    M("brick","#b9633f",.92,.18,.9,.3,"course",.95); M("brickd","#8f4d38",.92,.2,.9,.3,"course",.95); M("iwall","#6f7c86",.7,.16,.5,.3,"seam",.5,spec=.4); M("iron","#33383f",.6,.14,.5,.25,spec=.5); M("ironl","#5b646d",.6,.14,.5,.25,spec=.5)
    M("brass","#d2a03c",.35,.14,.5,.12,metal=.35,spec=.7); M("cop","#c0703f",.48,.2,.22,.25,metal=.25,spec=.6); M("cop2","#a85c3a",.5,.22,.22,.25,metal=.25,spec=.6); M("patina","#4c9c8c",.6,.24,.2,.3); M("gun","#4a5560",.5,.18,.25,.25,metal=.2,spec=.6); M("gears","#8d6a3a",.5,.2,.5,.2,metal=.3,spec=.5)
    M("cliff","#8c7a68",1,.34,.28,1.3); M("cliff2","#a08d78",1,.3,.3,1.2); M("puff","#f4f4f1",.95,.06); M("fall","#dff6fb",.35,.05); M("timb2","#8a5f3c",.85,.2,.9,.4,"row",.9); M("lampw","#ffcf7a",.3,.06,1,0,emit=1.1); M("winw","#f4cf86",.3,.16,.3,0,emit=.25); M("wind","#35505f",.1,.2,.3,0,spec=.9)
def edge_pts(P,step):
    """points along every wall, holes too; the open side is always on the right of the direction given"""
    from shapely.prepared import prep
    o=[]; pp=prep(P)
    for e in [P.exterior]+list(P.interiors):
        e=LineString(e.coords); n=max(3,int(e.length/step))
        for i in range(n):
            p=e.interpolate((i+.5)*e.length/n); q=e.interpolate(((i+.5)*e.length/n+.15)%e.length); dx,dy=q.x-p.x,-(q.y-p.y); l=math.hypot(dx,dy) or 1; dx/=l; dy/=l
            if pp.contains(Point(p.x+dy*.4,p.y+dx*.4)): dx,dy=-dx,-dy
            o.append((p.x,-p.y,dx,dy))
    return o
def wall_at(b,x,y,ux,uy,w,z0,z1,mat,off):
    """a flat panel on a wall; (ux,uy) runs along the wall with the outside on its right"""
    ox,oy=uy*off,-ux*off; l=(x-ux*w/2+ox,y-uy*w/2+oy); r=(x+ux*w/2+ox,y+uy*w/2+oy); b.face([(*l,z0),(*r,z0),(*r,z1),(*l,z1)],mat)
def facade(b,P,z0,z1,rows,step=3.1,rib="iron",R=random.Random(2),skip=None,big=False):
    pts=edge_pts(P,step); rh=(z1-z0)/rows
    for i,(x,y,ux,uy) in enumerate(pts):
        if skip and skip.contains(Point(x,-y)): continue
        if uy>.75 and False: continue
        for r in range(rows):
            zc=z0+rh*(r+.5); h=rh*.29; w=step*(.5 if big else .4); wall_at(b,x,y,ux,uy,w+.34,zc-h-.17,zc+h+.17,"brass" if big else rib,.1); wall_at(b,x,y,ux,uy,w,zc-h,zc+h,"winw" if R.random()<(.6 if big else .22) else "wind",.16)
            if not big and i%4==0 and r%2: ox,oy=uy*.5,-ux*.5; b.face([(x-ux*w*.8,y-uy*w*.8,zc-h-.3),(x-ux*w*.8+ox*2,y-uy*w*.8+oy*2,zc-h-.3),(x+ux*w*.8+ox*2,y+uy*w*.8+oy*2,zc-h-.3),(x+ux*w*.8,y+uy*w*.8,zc-h-.3)],"iron")
    for i,(x,y,ux,uy) in enumerate(edge_pts(P,step*4)):   # iron columns up the walls
        ox,oy=uy,-ux; q=[(x-ux*.4,y-uy*.4),(x-ux*.4+ox*.55,y-uy*.4+oy*.55),(x+ux*.4+ox*.55,y+uy*.4+oy*.55),(x+ux*.4,y+uy*.4)]; b.prism(q,z0-.4,z1+.3,rib,rib)
def band(b,P,z,h,out,mat): block(b,P.buffer(out).difference(P.buffer(-.6)),z,z+h,mat,mat)
def vault_roof(b,L,w,z,h,mat,rib,every=6.4,step=1.0,n=12):
    """a rounded metal roof that follows the wing like a long boiler, closed with a dome at each end"""
    r=w/2; T=L.length; S=[-r+i*step for i in range(int((T+2*r)/step)+1)]+[T+r]; rings=[]
    for s in S:
        t=max(0,min(T,s)); p=L.interpolate(t); q=L.interpolate(min(T,t+.4)) if t<T-.4 else p; p0=p if t<T-.4 else L.interpolate(T-.4); dx,dy=(q.x-p0.x,q.y-p0.y); l=math.hypot(dx,dy) or 1; dx/=l; dy/=l; d=max(0,-s,s-T); k=math.sqrt(max(0,1-(d/r)**2)); cx,cy=p.x+dx*(s-t),p.y+dy*(s-t)
        rings.append([(cx-dy*r*k*math.cos(3.14159*j/n),-(cy+dx*r*k*math.cos(3.14159*j/n)),z+h*k*max(0,math.sin(3.14159*j/n))**.72) for j in range(n+1)])
    acc=0
    for i in range(len(rings)-1):
        for j in range(n): b.face([rings[i][j],rings[i][j+1],rings[i+1][j+1],rings[i+1][j]],mat,True)
    for s in np_range(3,T-2,every):   # riveted bands
        p=L.interpolate(s); q=L.interpolate(s+.3); dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy) or 1; dx/=l; dy/=l
        tube(b,[(p.x-dy*r*math.cos(3.14159*j/n),-(p.y+dx*r*math.cos(3.14159*j/n)),z+.12+h*max(0,math.sin(3.14159*j/n))**.72) for j in range(n+1)],.24,rib,5,False)
def np_range(a,b,s):
    while a<b: yield a; a+=s
def vault_part(b,L,s0,s1,w,z,h,mat,rib,cap0,cap1,every=6.4,step=1.0,n=12):
    """one stretch of boiler roof along a longer wing; cap0/cap1 close an end with a dome"""
    r=w/2; T=L.length; a=s0-(r if cap0 else 0); e=s1+(r if cap1 else 0); N=int((e-a)/step)+1; rings=[]
    def frame(s):
        t=max(0,min(T,s)); u=max(0,min(T-.4,t-.2)); p=L.interpolate(t); q0,q1=L.interpolate(u),L.interpolate(u+.4); dx,dy=q1.x-q0.x,q1.y-q0.y; l=math.hypot(dx,dy) or 1; return p.x+dx/l*(s-t),p.y+dy/l*(s-t),dx/l,dy/l
    for i in range(N+1):
        s=a+(e-a)*i/N; cx,cy,dx,dy=frame(s); d=max(0,s0-s if cap0 else 0,s-s1 if cap1 else 0); k=math.sqrt(max(0,1-(d/r)**2)); rings.append([(cx-dy*r*k*math.cos(3.14159*j/n),-(cy+dx*r*k*math.cos(3.14159*j/n)),z+h*k*max(0,math.sin(3.14159*j/n))**.72) for j in range(n+1)])
    for i in range(N):
        for j in range(n): b.face([rings[i][j],rings[i][j+1],rings[i+1][j+1],rings[i+1][j]],mat,True)
    def hoop(s,rad,out,m):
        cx,cy,dx,dy=frame(s); q=r+out; tube(b,[(cx-dy*q*math.cos(3.14159*j/n),-(cy+dx*q*math.cos(3.14159*j/n)),z+.12+(h+out)*max(0,math.sin(3.14159*j/n))**.72) for j in range(n+1)],rad,m,7,False)
    for s in np_range(s0+3,s1-2,every): hoop(s,.24,0,rib)
    return hoop
def skylight(b,L,z,mat="winw"):
    P=L.buffer(1.5); block(b,P,z-1,z+.9,"iron","iron"); block(b,P.buffer(-.35),z+.9,z+1.25,"brass",mat)
    for t in np_range(1.6,L.length,2.4): p=L.interpolate(t); q=L.interpolate(t+.2); a=math.degrees(math.atan2(-(q.y-p.y),q.x-p.x)); b.T=move(p.x,-p.y,z,a); b.box(.3,3,1,1.45,"iron"); b.T=None
def wing(b,L,w,zb,zt,wall,roof,rib,spans,ground=-5,rows=None,h=4.2,joined=None):
    P=L.buffer(w/2,16); low=P.buffer(-.5).difference(spans) if spans is not None else P.buffer(-.5); block(b,low,ground,zb,"brickd","iron"); block(b,P,zb,zt,wall,"iron"); rows=rows or round((zt-zb)/3.7)
    facade(b,P,zb+.5,zt-.5,rows,rib="iron" if wall!="iwall" else "brass",skip=joined); band(b,P,zb-.5,1,.55,"brass"); band(b,P,zt-.2,.9,.8,"iron"); band(b,P,zt+.1,.4,.95,"brass"); band(b,P,(zb+zt)/2-.2,.4,.35,"cop"); vault_roof(b,L,w-.4,zt+.5,h,roof,rib)
def gear(b,x,y,z,R,mat="gears",n=16,t=1.0,flat=False,yaw=0,hub="brass",spokes=6,turn=0):
    """a cog; standing up it faces the viewer, flat it lies on the ground"""
    o=[]
    for i in range(n):
        a=i/n*6.28318+turn; d=6.28318/n
        for k,rr in ((-.3,.84),(-.2,1),(.2,1),(.3,.84)): o.append((R*rr*math.cos(a+k*d),R*rr*math.sin(a+k*d)))
    G=Polygon(o).difference(Point(0,0).buffer(R*.62)); sp=unary_union([LineString([(0,0),(R*.7*math.cos(i*6.283/spokes+turn),R*.7*math.sin(i*6.283/spokes+turn))]).buffer(R*.075) for i in range(spokes)]+[Point(0,0).buffer(R*.24)]); G=unary_union([G,sp]); b.T=move(x,y,z,yaw,0,0 if flat else 90); block(b,G,0,t,mat,mat); block(b,Point(0,0).buffer(R*.15),t,t*1.6,hub,hub); b.T=None
def stack(b,x,y,z,h,r=1.9,puffs=True,R=random.Random(6),mat="brickd"):
    b.cyl(r*1.25,z-1,z+2.4,"iron","iron",cx=x,cy=y,n=18); b.cyl(r,z+2,z+h,mat,"iron",cx=x,cy=y,n=18,r1=r*.78); [b.cyl(r*k+.16,z+h*q,z+h*q+.5,"brass","brass",cx=x,cy=y,n=18) for q,k in ((.3,.95),(.6,.87))]; b.cyl(r*.98,z+h,z+h+1.3,"iron","black",cx=x,cy=y,n=18,r1=r*1.05)
def puff(b,x,y,z,s=1,R=random.Random(9)):
    for i in range(16): f=i/15; ball(b,x+f*7*s+R.uniform(-1,1)*(.4+f*2),y+f*3*s+R.uniform(-1,1)*(.4+f*2),z+1+f*9*s,(1+f*2.1)*s,(1+f*2.1)*s,(.9+f*1.7)*s,"puff",9,6)
def elevator(b,x,y,z0,z1,r=2.4):
    """a glass lift in a brass cage"""
    b.cyl(r+.7,z0-1,z0+.8,"iron","iron",cx=x,cy=y,n=16); b.cyl(r,z0,z1,"glassb","iron",cx=x,cy=y,n=16); [b.cyl(.22,z0,z1+.3,"brass",cx=x+(r+.15)*math.cos(k*.7854),cy=y+(r+.15)*math.sin(k*.7854),n=5) for k in range(8)]
    for z in np_range(z0+3.6,z1,3.7): ring(b,x,y,z,r+.2,.2,"iron",n=16,m=5)
    b.cyl(r+.6,z1,z1+.7,"brass","iron",cx=x,cy=y,n=16); b.dome(r+.2,z1+.7,2.2,"cop",cx=x,cy=y,n=16,k=5); b.cyl(.25,z1+2.7,z1+5,"brass",cx=x,cy=y,n=6); b.box(r*1.5,r*1.2,z0+(z1-z0)*.45,z0+(z1-z0)*.45+3,"lampw","iron",cx=x,cy=y)
def truss(b,p,q,z,w=3.2,deck="timb2",h=1.5,z2=None):
    """an iron footbridge from p to q"""
    z2=z if z2 is None else z2; (x0,y0),(x1,y1)=(p[0],-p[1]),(q[0],-q[1]); L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy*w/2,ux*w/2; zz=lambda t:z+(z2-z)*t+.9*math.sin(t*3.1416); n=max(4,int(L/2.4)); P=lambda t,s,dz=0:(x0+ux*L*t+nx*s,y0+uy*L*t+ny*s,zz(t)+dz)
    for i in range(n):
        a,c=i/n,(i+1)/n; b.face([P(a,-1),P(c,-1),P(c,1),P(a,1)],deck)
        for s in (-1,1): b.face([P(a,s,-.7),P(c,s,-.7),P(c,s),P(a,s)][::1 if s<0 else -1],"iron"); stick(b,P(a,s,h),P(c,s,h),.13,"brass",5); stick(b,P(a,s),P(c,s,h),.08,"iron",4); stick(b,P(a,s,h),P(c,s),.08,"iron",4); stick(b,P(a,s),P(a,s,h),.1,"iron",4)
def stairs(b,x,y,w,run,z0,z1,rot,wall="brickd"):
    """broad steps from z1 at (x,y) down to z0, going the way rot points (0 is toward the viewer, 90 is left)"""
    n=max(3,round((z1-z0)/.62)); b.T=move(x,-y,0,-rot)
    for i in range(n): zt=z1-(i+1)*(z1-z0)/n+.12; b.box(w,run/n+.02,z0-1.5,zt,"trim","stand" if i%2 else "paver",cy=-(i+.5)*run/n)
    for s in (-1,1):
        X=s*(w/2+.5); q=[(-0,z1+1.1),(-run,z0+1.1),(-run,z0-2),(0,z0-2)]
        for sx,fl in ((-.45,1),(.45,-1)): b.face([(X+sx,yy,zz) for yy,zz in q[::fl]],wall)
        b.face([(X-.45,0,z1+1.1),(X-.45,-run,z0+1.1),(X+.45,-run,z0+1.1),(X+.45,0,z1+1.1)],"stand"); b.box(1.3,1.3,z0-2,z0+2,wall,"stand",cx=X,cy=-run); b.dome(.6,z0+2,.7,"lampw",cx=X,cy=-run,n=10,k=4); b.box(1.3,1.3,z0-2,z1+2,wall,"stand",cx=X,cy=0); b.dome(.6,z1+2,.7,"lampw",cx=X,cy=0,n=10,k=4)
    b.T=None
def skyway(b,L,z,r=2.5,leg=17):
    """a glass walking tube on iron legs, high over everything else"""
    n=int(L.length/1.6); P=[L.interpolate(i*L.length/n) for i in range(n+1)]; tube(b,[(p.x,-p.y,z) for p in P],r,"glassb",12); tube(b,[(p.x,-p.y,z+r*.98) for p in P],.35,"brass",5); tube(b,[(p.x,-p.y,z-r*.9) for p in P],[1.2]*len(P),"iron",6)
    for i in range(0,n,2): p,q=P[i],P[i+1]; dx,dy=q.x-p.x,q.y-p.y; l=math.hypot(dx,dy); tube(b,[(p.x,-p.y,z),(p.x+dx/l*.5,-(p.y+dy/l*.5),z)],r+.22,"cop" if i%8==0 else "iron",12,True)
def legs(b,x,y,z0,z1,w=2.4):
    for s in (-1,1): stick(b,(x+s*w,-y,z0-1),(x+s*w*.5,-y,z1),.4,"iron",7); [stick(b,(x-w*.9,-y,z0+k*(z1-z0)/4),(x+w*.9,-y,z0+(k+1)*(z1-z0)/4),.16,"brass",5) for k in range(4)] if s>0 else None
def crane(b,x,y,z):
    b.box(3.4,3.4,z,z+2.4,"iron","timb2",cx=x,cy=y); [stick(b,(x+a,y+c,z+2.4),(x,y,z+13),.24,"cop2") for a in (-1.4,1.4) for c in (-1.4,1.4)]; stick(b,(x-4,y,z+12.4),(x+11,y,z+14.6),.4,"brass"); stick(b,(x,y,z+16),(x+10.6,y,z+14.6),.12,"iron"); stick(b,(x,y,z+16),(x-4,y,z+12.4),.12,"iron"); stick(b,(x,y,z+12),(x,y,z+16),.3,"iron"); b.box(2.4,2,z+10.6,z+12.6,"iron","iron",cx=x-4,cy=y); stick(b,(x+10.4,y,z+14.4),(x+10.4,y,z+4.4),.1,"dark",4); b.box(2.2,2.2,z+2.4,z+4.4,"timb2","brass",cx=x+10.4,cy=y)
def engine(b,x,y,z,yaw=0):
    """an old steam engine on display"""
    b.T=move(x,y,z,yaw); [b.box(15,.3,0,.3,"iron","iron",cy=s*.9) for s in (-1,1)]; [b.box(.5,3,-.1,.15,"timb2","timb2",cx=-7+i*1.4) for i in range(11)]; b.box(12,2,1.2,1.8,"iron","iron"); tube(b,[(-1.6,0,3.1),(5.6,0,3.1)],1.35,"patina",16); [tube(b,[(u,0,3.1),(u+.3,0,3.1)],1.48,"brass",16) for u in (-.6,1.6,3.8,5.4)]; b.cyl(.5,4.2,6.4,"iron","black",cx=4.6,n=12,r1=.8); b.dome(.7,4.2,1,"brass",cx=2,n=12,k=4); b.box(3.6,2.8,1.8,5,"cop2","iron",cx=-3.6); b.box(4.2,3.4,5,5.4,"iron","iron",cx=-3.6)
    for u in (-3.6,-1.2,1.2,3.6): [ring(b,u,s*1.05,1.1,.95,.16,"brass",axis="y",n=14,m=5) for s in (-1,1)]
    b.T=None
def pipe(b,pts,r,mat="cop",joint="brass",flange=True):
    P=[Vector(p) for p in pts]; tube(b,pts,r,mat,9)
    if flange:
        for a,c in zip(P,P[1:]):
            n=int((c-a).length/5); d=(c-a).normalized()
            for i in range(n+1): m=a+d*min((c-a).length,i*5); tube(b,[tuple(m-d*.22),tuple(m+d*.22)],r*1.35,joint,9)
def wheel(b,x,y,z,R,w=3):   # water wheel, standing, facing the viewer
    for s in (-1,1): ring(b,x,y+s*w/2,z,R,.3,"iron",axis="y",n=30,m=6); ring(b,x,y+s*w/2,z,R*.55,.2,"brass",axis="y",n=20,m=5)
    for k in range(12): a=k*.5236; ux,uz=math.cos(a),math.sin(a); [stick(b,(x,y+s*w/2,z),(x+ux*R,y+s*w/2,z+uz*R),.15,"brass",5) for s in (-1,1)]; c=[(x+ux*R*1.06,y-w/2,z+uz*R*1.06),(x+ux*R*1.06,y+w/2,z+uz*R*1.06),(x+ux*R*.8,y+w/2,z+uz*R*.8),(x+ux*R*.8,y-w/2,z+uz*R*.8)]; b.face(c,"timb2"); b.face(c[::-1],"timb2")
    tube(b,[(x,y-w/2-1,z),(x,y+w/2+1,z)],.6,"iron",8)
def smooth3(P,k=6):
    o=[]; g=lambda i:P[max(0,min(len(P)-1,i))]
    for i in range(len(P)-1):
        for t in [j/k for j in range(k)]: o.append(tuple(.5*(2*g(i)[a]+(g(i+1)[a]-g(i-1)[a])*t+(2*g(i-1)[a]-5*g(i)[a]+4*g(i+1)[a]-g(i+2)[a])*t*t+(3*g(i)[a]-g(i-1)[a]-3*g(i+1)[a]+g(i+2)[a])*t**3) for a in range(3)))
    return o+[P[-1]]
