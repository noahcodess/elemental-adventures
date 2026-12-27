"""Drawing kit for the park layout drafts. World meters, x right, y down. Height leans up the page the same way the finished map does, so south walls show."""
import math,random,numpy as np,cv2,cairocffi as C
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
from shapely import prepared,affinity
LEAN=.6745
def hx(c):
    c=c.lstrip('#'); c=''.join(k*2 for k in c) if len(c)==3 else c
    return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def sh(c,f): c=hx(c) if isinstance(c,str) else c; return tuple(min(1,max(0,v*f)) for v in c) if f<=1 else tuple(v+(1-v)*(f-1) for v in c)
def mix(a,b,t): a=hx(a) if isinstance(a,str) else a; b=hx(b) if isinstance(b,str) else b; return tuple(p+(q-p)*t for p,q in zip(a,b))
INK=(.13,.15,.17)
def smooth(P,n=14,closed=False):
    P=np.array(P,float); N=len(P); out=[]
    if N<3 and not closed: return P
    seg=N if closed else N-1
    for i in range(seg):
        p=[P[(i+k)%N] if closed else P[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*p[1])+(-p[0]+p[2])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(-p[0]+3*p[1]-3*p[2]+p[3])*t**3))
    if not closed: out.append(P[-1])
    return np.array(out)
class Map:
    def __init__(s,x0,y0,x1,y1,S,seed=3):
        s.x0,s.y0,s.x1,s.y1,s.S=x0,y0,x1,y1,S; s.w,s.h=round((x1-x0)*S),round((y1-y0)*S); s.R=random.Random(seed)
        s.g=C.ImageSurface(C.FORMAT_ARGB32,s.w,s.h); s.c=C.Context(s.g); s.c.scale(S,S); s.c.translate(-x0,-y0); s.c.set_line_join(C.LINE_JOIN_ROUND); s.c.set_line_cap(C.LINE_CAP_ROUND)
        s.sm=C.ImageSurface(C.FORMAT_A8,s.w,s.h); s.sc=C.Context(s.sm); s.sc.scale(S,S); s.sc.translate(-x0,-y0); s.sc.set_line_cap(C.LINE_CAP_ROUND)
        s.items=[]; s.blds=[]; s.path=[]; s.nogo=[]; s.labels=[]; s.tracks=[]; s.spr={}; s.hf=None; s.k=0
    # ── small helpers
    def add(s,y,f): s.k+=1; s.items.append((y,s.k,f))
    def poly(s,P,fill=None,line=None,lw=.25,c=None,alpha=1):
        c=c or s.c; c.new_path()
        for i,p in enumerate(P): (c.line_to if i else c.move_to)(float(p[0]),float(p[1]))
        c.close_path()
        if fill is not None: c.set_source_rgba(*(hx(fill) if isinstance(fill,str) else fill)[:3],alpha); (c.fill_preserve if line is not None else c.fill)()
        if line is not None: c.set_source_rgba(*(hx(line) if isinstance(line,str) else line)[:3],1); c.set_line_width(lw); c.stroke()
    def geom(s,g,fill,line=None,lw=.3,alpha=1):
        if g.is_empty: return
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.geom_type!='Polygon': continue
            c=s.c; c.new_path()
            for r in [q.exterior]+list(q.interiors):
                for i,p in enumerate(r.coords): (c.line_to if i else c.move_to)(p[0],p[1])
                c.close_path()
            c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
            if fill is not None: c.set_source_rgba(*(hx(fill) if isinstance(fill,str) else fill)[:3],alpha); (c.fill_preserve if line else c.fill)()
            if line: c.set_source_rgba(*(hx(line) if isinstance(line,str) else line)[:3],1); c.set_line_width(lw); c.stroke()
            c.set_fill_rule(C.FILL_RULE_WINDING)
    def clip(s,g):
        c=s.c; c.save(); c.new_path()
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.geom_type!='Polygon': continue
            for r in [q.exterior]+list(q.interiors):
                for i,p in enumerate(r.coords): (c.line_to if i else c.move_to)(p[0],p[1])
                c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(C.FILL_RULE_WINDING)
    def seg(s,P,col,lw,alpha=1,c=None,dash=None):
        c=c or s.c; c.new_path()
        for i,p in enumerate(P): (c.line_to if i else c.move_to)(float(p[0]),float(p[1]))
        c.set_source_rgba(*(hx(col) if isinstance(col,str) else col)[:3],alpha); c.set_line_width(lw); c.set_dash(dash or []); c.stroke(); c.set_dash([])
    def dot(s,x,y,r,col,line=None,lw=.2,alpha=1,ry=None):
        c=s.c; c.save(); c.translate(x,y); c.scale(1,(ry or r)/r); c.new_path(); c.arc(0,0,r,0,6.2832); c.restore(); c.set_source_rgba(*(hx(col) if isinstance(col,str) else col)[:3],alpha); (c.fill_preserve if line else c.fill)()
        if line: c.set_source_rgb(*(hx(line) if isinstance(line,str) else line)); c.set_line_width(lw); c.stroke()
    def shadow(s,P,h):
        """cast shadow of a footprint with height h: the hull of the footprint and its shifted copy"""
        q=Polygon(P).buffer(0); d=(h*.42,h*.2); u=unary_union([q,affinity.translate(q,*d)]).convex_hull
        c=s.sc; c.new_path()
        for i,p in enumerate(u.exterior.coords): (c.line_to if i else c.move_to)(*p)
        c.close_path(); c.set_source_rgba(0,0,0,1); c.fill()
    # ── paving
    def pave(s,g,base,kind="stone",edge="#e9e2d2",ew=.9,seed=1,col2=None,cell=3.2,var=.07):
        """a paved area. kinds: stone (irregular slabs), cobble, brick, dirt, plank, rainbow"""
        R=random.Random(seed); s.path.append(g)
        if edge: s.geom(g.buffer(ew*.5),sh(edge,.78)); s.geom(g.buffer(ew*.32),edge)
        s.geom(g,base); s.clip(g); x0,y0,x1,y1=g.bounds; c=s.c; b=hx(base)
        if kind in("stone","cobble","brick","rainbow"):
            cw={"stone":cell,"cobble":1.5,"brick":2.2,"rainbow":2.6}[kind]; ch=cw*{"stone":.8,"cobble":.8,"brick":.5,"rainbow":.85}[kind]
            y=y0; r=0
            while y<y1:
                x=x0-(cw/2 if r%2 else 0)
                while x<x1:
                    t=1+R.uniform(-var,var); col=b
                    if kind=="rainbow":
                        u=((x*.018+y*.05+math.sin(x*.05)*.5)%1); H=["#e0523d","#ef8a3a","#f5cf4e","#7cc06a","#4fb0c9","#6d7fd0","#a56cc0"]; i=int(u*7); col=mix(mix(H[i],H[(i+1)%7],u*7%1),"#efe2cf",.38)
                    if col2 and R.random()<.22: col=hx(col2)
                    c.set_source_rgb(*[min(1,v*t) for v in col]); w=.12 if kind!="cobble" else .1
                    c.rectangle(x+w,y+w,cw-w,ch-w); c.fill(); x+=cw
                y+=ch; r+=1
        elif kind=="dirt":
            for _ in range(int(g.area*.9)): x,y=R.uniform(x0,x1),R.uniform(y0,y1); s.dot(x,y,R.uniform(.3,1.3),sh(b,R.uniform(.86,1.12)),alpha=.45)
            for _ in range(int(g.area*.25)): s.dot(R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(.12,.3),sh(b,.7),alpha=.6)
        elif kind=="plank":
            y=y0
            while y<y1: c.set_source_rgb(*sh(b,R.uniform(.88,1.1))); c.rectangle(x0,y,x1-x0,.75); c.fill(); y+=.9
        c.restore()
    def ground(s,g,cols,seed=2,dens=.35,r=(1.2,4.5)):
        """planting: mottled greens and low plants, never a flat lawn"""
        R=random.Random(seed); s.geom(g,cols[0]); s.clip(g); x0,y0,x1,y1=g.bounds
        for _ in range(int((x1-x0)*(y1-y0)*dens/3)): s.dot(R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(*r),cols[R.randrange(len(cols))],alpha=.55)
        for _ in range(int((x1-x0)*(y1-y0)*dens)): x,y=R.uniform(x0,x1),R.uniform(y0,y1); q=R.uniform(.35,.95); k=cols[R.randrange(len(cols))]; s.dot(x+.2,y+.2,q,sh(k,.62),alpha=.8); s.dot(x,y,q*.85,sh(k,R.uniform(.95,1.2)))
        s.c.restore()
    def water(s,g,col="#1d8fc4",deep="#1668a8",edge="#8d8a7d",ew=1.3,seed=5):
        R=random.Random(seed); s.nogo.append(g); s.geom(g.buffer(ew),edge,sh(edge,.6),.2); s.geom(g,col); s.clip(g)
        for k in range(1,6): s.geom(g.buffer(-k*1.3),mix(col,deep,k/5))
        x0,y0,x1,y1=g.bounds
        for _ in range(int(g.area*.10)): x,y=R.uniform(x0,x1),R.uniform(y0,y1); s.seg([(x,y),(x+R.uniform(1,2.6),y+.15)],"#ffffff",.16,.35)
        s.c.restore()
    # ── walls and roofs
    def up(s,p,z): return (p[0],p[1]-z*LEAN)
    def wall(s,a,b,z0,z1,col,win=None,wc="#35586e",trim=None,shade=None,arch=False,ww=1.1,wh=1.6,gap=2.9,door=None,glow=.0):
        """one wall from a to b (seen from the south), with rows of windows"""
        n=(b[1]-a[1],-(b[0]-a[0])); L=math.hypot(*n) or 1; f=shade or (.93+.12*(-n[0]/L)); P=lambda u,z:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u-z*LEAN)
        s.poly([P(0,z0),P(1,z0),P(1,z1),P(0,z1)],sh(col,min(1,f)),INK,.16)
        if win:
            nx=max(1,int(L/gap));
            for r in range(win):
                zb=z0+(z1-z0)*(r+.32)/win
                for i in range(nx):
                    u=(i+.5)/nx; d=ww/2/L; k="#ffd98a" if s.R.random()<glow else wc
                    s.poly([P(u-d,zb),P(u+d,zb),P(u+d,zb+wh),P(u-d,zb+wh)],k,trim or sh(col,1.5),.16)
        if trim: s.poly([P(0,z1-.45),P(1,z1-.45),P(1,z1),P(0,z1)],trim)
    def awning(s,a,b,z,out,cols):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(2,int(L/1.1)); nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L
        if ny<0: nx,ny=-nx,-ny
        for i in range(n):
            p=[(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n) for t in(i,i+1)]; s.poly([s.up(p[0],z),s.up(p[1],z),(p[1][0]+nx*out,p[1][1]+ny*out-(z-1.1)*LEAN),(p[0][0]+nx*out,p[0][1]+ny*out-(z-1.1)*LEAN)],cols[i%len(cols)],sh(cols[0],.6),.1)
    def rect(s,cx,cy,w,d,rot=0):
        a=math.radians(rot); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); return [(cx+u[0]*p*w/2+v[0]*q*d/2,cy+u[1]*p*w/2+v[1]*q*d/2) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))]
    def bld(s,cx,cy,w,d,h,wall="#e8dcc4",roof="#7a6a5c",kind="gable",rot=0,rh=None,win=None,wc="#3b5c70",trim=None,aw=None,ridge=None,ac=True,chim=0,glow=.12,z0=0,reg=True,key=None,ww=1.1,wh=1.6,gap=2.9,dorm=False):
        P=s.rect(cx,cy,w,d,rot);
        if reg: s.blds.append(Polygon(P));
        s.shadow(P,h+z0)
        if d>w and kind in("gable","hip"): P=P[1:]+P[:1]; w,d=d,w
        def f():
            T=[s.up(p,h+z0) for p in P]
            for i in range(4):
                a,b=P[i],P[(i+1)%4]
                if a[0]-b[0]>.05 or (abs(a[0]-b[0])<=.05 and False): # south facing edges run right to left
                    s.wall(b,a,z0,z0+h,wall,win,wc,trim,None,ww=ww,wh=wh,gap=gap,glow=glow)
                    if aw and math.hypot(a[0]-b[0],a[1]-b[1])>4: s.awning(b,a,z0+3.1,1.7,aw)
            s.roof(P,h+z0,roof,kind,rh,wall,ac,dorm,trim)
            for i in range(chim):
                t=(i+.5)/chim*.8+.1; q=(P[0][0]+(P[1][0]-P[0][0])*t+(P[3][0]-P[0][0])*.3,P[0][1]+(P[1][1]-P[0][1])*t+(P[3][1]-P[0][1])*.3); x,y=s.up(q,h+z0+(rh or 2)*.7); s.poly([(x-.6,y),(x+.6,y),(x+.6,y-1.7),(x-.6,y-1.7)],"#9a5a48",INK,.12); s.poly([(x-.6,y-1.7),(x+.6,y-1.7),(x+.6,y-2.3),(x-.6,y-2.3)],"#5b4038")
        s.add(key if key is not None else max(p[1] for p in P)-.25*d,f); return P
    def roof(s,P,z,col,kind,rh=None,wall="#ddd",ac=True,dorm=False,trim=None):
        T=[s.up(p,z) for p in P]; w=math.dist(P[0],P[1]); d=math.dist(P[1],P[2]); lt=lambda a,b:1.0+.22*max(-1,min(1,(-(b[1]-a[1])*-.6+(b[0]-a[0])*-.55)/ (math.dist(a,b) or 1)))   # light from the upper left
        def face(Q,f,lines=True):
            s.poly(Q,sh(col,f),INK,.14)
            if lines and len(Q)>=3:
                a,b=Q[0],Q[1]; c,e=(Q[2],Q[3]) if len(Q)>3 else (Q[2],Q[2]); n=max(2,int(math.dist(a,b)/1.25))
                for i in range(1,n): t=i/n; s.seg([(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t),(e[0]+(c[0]-e[0])*t,e[1]+(c[1]-e[1])*t)],sh(col,f*.8),.1,.7)
        m=lambda a,b,t=.5:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        def bright(a,b): # slope that falls toward edge a-b (outward normal)
            n=(b[1]-a[1],-(b[0]-a[0])); L=math.hypot(*n) or 1; return .98+.2*(-n[0]/L*.6-n[1]/L*.55)
        if kind=="flat":
            s.poly(T,sh(col,1.12),INK,.16); cx=sum(p[0] for p in T)/4; cy=sum(p[1] for p in T)/4; k=1-1.6/max(w,2); q=1-1.6/max(d,2); ux=[(T[1][0]-T[0][0])/2,(T[1][1]-T[0][1])/2]; vx=[(T[3][0]-T[0][0])/2,(T[3][1]-T[0][1])/2]
            I=[(cx+a*k*ux[0]+b*q*vx[0],cy+a*k*ux[1]+b*q*vx[1]) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; s.poly(I,sh(col,.93),sh(col,.7),.12)
            if ac and w>10 and d>7:
                R=random.Random(int(cx*7+cy*3))
                for _ in range(int(w*d/110)+1): a,b=R.uniform(-.7,.7),R.uniform(-.6,.6); x=cx+a*ux[0]+b*vx[0]; y=cy+a*ux[1]+b*vx[1]; s.poly([(x-1.3,y-.9),(x+1.3,y-.9),(x+1.3,y+.9),(x-1.3,y+.9)],"#c9ccca",INK,.12); s.poly([(x-1.3,y+.9),(x+1.3,y+.9),(x+1.3,y+1.6),(x-1.3,y+1.6)],"#8f9593",INK,.1); s.dot(x,y,.55,"#7b8280")
        elif kind=="gable":
            r=rh or d*.38; A,B=s.up(m(P[0],P[3]),z+r),s.up(m(P[1],P[2]),z+r)
            for (g0,g1,ap) in((P[0],P[3],A),(P[2],P[1],B)):
                if (g1[0]-g0[0])*1>0 or True:
                    a,b=s.up(g0,z),s.up(g1,z); s.poly([a,b,ap],sh(wall,.9),INK,.12)
            for a,b,q in sorted([(T[0],T[1],[T[0],T[1],B,A]),(T[2],T[3],[T[2],T[3],A,B])],key=lambda k:(k[0][1]+k[1][1])): face(q,bright(a,b))
        elif kind=="hip":
            r=rh or d*.34; t=min(.5,d/2/w); A,B=s.up(m(m(P[0],P[3]),m(P[1],P[2]),t),z+r),s.up(m(m(P[0],P[3]),m(P[1],P[2]),1-t),z+r)
            for a,b,q in sorted([(T[0],T[1],[T[0],T[1],B,A]),(T[1],T[2],[T[1],T[2],B]),(T[2],T[3],[T[2],T[3],A,B]),(T[3],T[0],[T[3],T[0],A])],key=lambda k:(k[0][1]+k[1][1])): face(q,bright(a,b))
        elif kind=="mansard":
            r=rh or 4.2; cx=sum(p[0] for p in P)/4; cy=sum(p[1] for p in P)/4; k=1-3.4/w; q=1-3.4/d; I=[]
            for i,p in enumerate(P): u=((p[0]-cx),(p[1]-cy)); I.append(s.up((cx+u[0]*(k+q)/2,cy+u[1]*(k+q)/2),z+r))
            for i in sorted(range(4),key=lambda i:T[i][1]+T[(i+1)%4][1]):
                a,b=T[i],T[(i+1)%4]; face([a,b,I[(i+1)%4],I[i]],bright(a,b)*.98)
                if a[0]-b[0]>2:
                    n=max(1,int(math.dist(a,b)/4))
                    for j in range(n): t=(j+.5)/n; x=(a[0]+(b[0]-a[0])*t)*.55+(I[i][0]+(I[(i+1)%4][0]-I[i][0])*t)*.45; y=(a[1]+(b[1]-a[1])*t)*.55+(I[i][1]+(I[(i+1)%4][1]-I[i][1])*t)*.45; s.poly([(x-.7,y+.8),(x+.7,y+.8),(x+.7,y-.6),(x,y-1.2),(x-.7,y-.6)],"#f2ead8",INK,.1); s.poly([(x-.4,y+.6),(x+.4,y+.6),(x+.4,y-.4),(x-.4,y-.4)],"#35505f")
            s.poly(I,sh(col,1.18),INK,.14)
        elif kind=="barrel":
            r=rh or d*.3; n=12; prev=None
            for i in range(n+1):
                a=math.pi*i/n; t=.5-.5*math.cos(a); zz=z+r*math.sin(a); L0,L1=s.up(m(P[0],P[3],t),zz),s.up(m(P[1],P[2],t),zz)
                if prev: s.poly([prev[0],prev[1],L1,L0],sh(col,1.2-.45*(i/n)),sh(col,.75),.1)
                prev=(L0,L1)
            for g0,g1 in((P[0],P[3]),(P[1],P[2])): pass
    def cone(s,x,y,r,z,h,col,n=16,col2=None,line=True,ry=None):
        """round pointed roof: tent, turret, carousel"""
        ap=(x,y-(z+h)*LEAN); Q=[]
        for i in range(n):
            a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; am=(a0+a1)/2; Q.append((math.sin(am),i,[(x+r*math.cos(a0),y+r*math.sin(a0)-z*LEAN),(x+r*math.cos(a1),y+r*math.sin(a1)-z*LEAN),ap],1.02-.2*(math.cos(am)*.6+math.sin(am)*.3)))
        for _,i,q,f in sorted(Q): s.poly(q,sh(col2 if col2 and i%2 else col,f),INK if line else None,.1)
    def drum(s,x,y,r,z0,z1,col,win=0,wc="#3b5c70",line=INK):
        c=s.c; c.new_path(); c.arc(x,y-z0*LEAN,r,0,math.pi); c.line_to(x-r,y-z1*LEAN); c.arc_negative(x,y-z1*LEAN,r,math.pi,0); c.close_path(); g=C.LinearGradient(x-r,0,x+r,0); g.add_color_stop_rgb(0,*sh(col,1.0)); g.add_color_stop_rgb(.35,*sh(col,1.1)); g.add_color_stop_rgb(1,*sh(col,.66)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*line); c.set_line_width(.16); c.stroke()
        for i in range(win): a=math.pi*(i+.5)/win; px=x+r*math.cos(a); py=y+r*math.sin(a); w=.55*abs(math.sin(a))+.12; zz=z0+(z1-z0)*.35; s.poly([(px-w,py-zz*LEAN),(px+w,py-zz*LEAN),(px+w,py-(zz+(z1-z0)*.38)*LEAN),(px-w,py-(zz+(z1-z0)*.38)*LEAN)],wc)
        s.dot(x,y-z1*LEAN,r,sh(col,1.12),INK,.14)
    def dome(s,x,y,r,z,h,col,ribs=10,line=INK):
        for i in range(14): t=i/14; rr=r*math.cos(t*math.pi/2); zz=z+h*math.sin(t*math.pi/2); s.dot(x-t*r*.10,y-zz*LEAN,max(rr,.1),sh(col,.76+.42*t),None if i else line,.16)
        for i in range(ribs):
            a=2*math.pi*i/ribs; L=[(x+r*math.cos(t)*math.cos(a),y+r*math.cos(t)*math.sin(a)-(z+h*math.sin(t))*LEAN) for t in np.linspace(0,math.pi/2,7)]
            if math.sin(a)>-.3: s.seg(L,sh(col,.62),.1,.7)
    def row(s,line,depth,side,walls,roofs,hs=(9,13),ws=(7,12),kind="gable",seed=1,win=2,aw=None,trim=None,rh=None,chim=.4,skip=(),cover=None,glow=.15,wc="#3b5c70",flatp=0):
        """a street front: separate looking buildings, all attached, following a line. side 1 = to the right of travel"""
        R=random.Random(seed); L=LineString(line); d=0; out=[]; old=[b for b in s.blds]; sk=[LineString(line).project(Point(p)) for p in skip]
        while d<L.length-3:
            w=min(R.uniform(*ws),L.length-d)
            if L.length-d-w<4: w=L.length-d
            a,b=L.interpolate(d),L.interpolate(d+w); an=math.degrees(math.atan2(b.y-a.y,b.x-a.x)); m=((a.x+b.x)/2,(a.y+b.y)/2); nx,ny=-math.sin(math.radians(an))*side,math.cos(math.radians(an))*side; dp=depth*R.uniform(.86,1.1)
            if not any(abs(q-d-w/2)<w/2+2 for q in sk):
                q=Polygon(s.rect(m[0]+nx*dp/2,m[1]+ny*dp/2,w,dp,an))
                if not any(q.buffer(-1.8).intersects(o) for o in old) and (cover is None or cover.contains(q.centroid)):
                    i=R.randrange(len(walls)); k=kind if R.random()>flatp else "flat"
                    s.bld(m[0]+nx*dp/2,m[1]+ny*dp/2,w+.5,dp,R.uniform(*hs),walls[i],roofs[R.randrange(len(roofs))],k,an,rh=rh,win=win,aw=(aw[R.randrange(len(aw))] if aw and R.random()<.75 else None),trim=trim,chim=1 if R.random()<chim else 0,ac=False,glow=glow,wc=wc); out.append(q)
            d+=w
        return out
    def scatter(s,g,fns,n,mind,seed=1,clear=3):
        """little scenes dropped into the planting so there is always something to look at"""
        R=random.Random(seed); block=unary_union([p.buffer(clear) for p in s.path]+[b.buffer(clear) for b in s.blds]+[w.buffer(clear) for w in s.nogo]+[t.buffer(4) for t in s.tracks]); fr=prepared.prep(g.difference(block)); x0,y0,x1,y1=g.bounds; P=[]; k=0
        for _ in range(n*60):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if len(P)<n and fr.contains(Point(x,y)) and all(math.hypot(x-a,y-b)>mind for a,b in P): P.append((x,y)); fns[k%len(fns)](x,y,R); k+=1
        return P
    # ── terrain made of real heights, drawn in strips so things stand in front of and behind it properly
    def mountain(s,reg,fn,cols=("#6f7a55","#7d7b74","#8f8c86","#f3f6f8"),snow=None,sun=(-.55,-.45,.7),band=4,falls=(),seed=4):
        x0,y0,x1,y1=reg; S=s.S; W,H=int((x1-x0)*S),int((y1-y0)*S); xs=x0+(np.arange(W)+.5)/S; ys=y0+(np.arange(H)+.5)/S; X,Y=np.meshgrid(xs,ys); Z=fn(X,Y).astype(np.float32); s.hf=(getattr(s,'hf',None) or [])+[(reg,Z)]
        rs=np.random.RandomState(seed); N=np.zeros_like(Z)
        for k,a in((3,.45),(8,.9),(22,1.6)): n=cv2.GaussianBlur(rs.randn(*Z.shape).astype(np.float32),(0,0),k); N+=n/n.std()*a
        cr=cv2.GaussianBlur(np.abs(N),(0,0),1.5); Z=np.where(Z>.25,Z+N*np.clip(Z/7,0,1.25),0)
        st=np.floor(Z/3.2)*3.2; f=(Z-st)/3.2; Zt=st+3.2*np.clip(f*1.7-.35,0,1); Z=Z*.45+Zt*.55; Z=np.maximum(Z,0)
        gy,gx=np.gradient(Z*S); nn=np.sqrt(gx*gx+gy*gy+1); L=np.clip((-gx*sun[0]-gy*sun[1]+sun[2])/nn,0,1.25); sl=np.sqrt(gx*gx+gy*gy); c=[np.array(hx(q)) for q in cols]
        t=np.clip((sl-.35)/.5,0,1)[...,None]; tone=np.clip(.5+N/7,0,1)[...,None]; rock=c[1]*(1-tone)+c[2]*tone; col=c[0]*(1-t)+rock*t
        if snow is not None: q=np.clip((Z-snow+N*1.6)/3,0,1)*np.clip(1.55-sl*.55,0,1); col=col*(1-q[...,None])+c[3]*q[...,None]
        col=np.clip(col*(.38+.74*L)[...,None],0,1)
        for fx,fy0,fy1,w in falls:
            m=(np.abs(X-fx-np.sin(Y*.6)*.5)<w*(.6+.4*(Y-fy0)/(fy1-fy0)))&(Y>fy0)&(Y<fy1); v=.82+.18*np.sin(X*9+np.sin(Y*2)); col=np.where(m[...,None],np.array([.80,.93,.98])*v[...,None],col)
        for j in range(0,H,int(band*S)):
            z=Z[j:j+int(band*S)]; k=col[j:j+int(band*S)]; top=int(np.ceil(z.max()*LEAN*S))+2; im=np.zeros((z.shape[0]+top+2,W,4),np.uint8);
            for r in range(z.shape[0]):
                zr=z[r]; yy=top+r-zr*LEAN*S; nxt=(top+r+1-(z[r+1] if r+1<z.shape[0] else np.zeros(W) if j+r+1>=H else Z[j+r+1])*LEAN*S); th=np.clip(np.ceil(nxt-yy),1,60).astype(int); v=np.uint8(np.clip(k[r],0,1)*255); ok=zr>.05; iy=np.floor(yy).astype(int)
                for d in range(int(th.max())):
                    m=ok&(d<th); q=np.nonzero(m)[0]; yq=np.clip(iy[q]+d,0,im.shape[0]-1); im[yq,q,0]=v[q,2]; im[yq,q,1]=v[q,1]; im[yq,q,2]=v[q,0]; im[yq,q,3]=255
            buf=bytearray(im.tobytes()); sf=C.ImageSurface.create_for_data(buf,C.FORMAT_ARGB32,W,im.shape[0],W*4); yb=y0+(j+z.shape[0]*.5)/S
            def f(sf=sf,buf=buf,j=j,top=top): c=s.c; c.save(); c.identity_matrix(); c.set_source_surface(sf,round((x0-s.x0)*S),round((y0-s.y0)*S)+j-top); c.paint(); c.restore()
            s.add(yb,f)
        m=(Z>1.2).astype(np.uint8); cs,_=cv2.findContours(cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        gs=[Polygon([(x0+p[0][0]*4/S,y0+p[0][1]*4/S) for p in q]).buffer(0) for q in cs if len(q)>3]; s.zmap=(x0,y0,Z); return unary_union(gs)
    # ── trees, drawn once and stamped
    def sprite(s,name,w,h,fn,ax,ay):
        S=s.S; sf=C.ImageSurface(C.FORMAT_ARGB32,int(w*S)+2,int(h*S)+2); c=C.Context(sf); c.scale(S,S); c.set_line_join(C.LINE_JOIN_ROUND); old=s.c; s.c=c; fn(); s.c=old; s.spr.setdefault(name,[]).append((sf,ax,ay))
    def trees(s):
        R=random.Random(9)
        for v in range(5):
            H=R.uniform(11,17); r=H*.21
            def pine(H=H,r=r,v=v):
                cx=5; by=16; s.dot(cx,by,.5,"#4d3a2a")
                for k in range(7):
                    t=k/7; z=1.5+(H-1.5)*t; rr=r*(1-t)**.85+.25; n=11; P=[]
                    for i in range(n*2): a=math.pi*i/n+v+k*.5; q=rr*(1 if i%2 else .68); P.append((cx+q*math.cos(a),by-z*LEAN+q*.8*math.sin(a)))
                    s.poly(P,mix("#1d4a35","#5fa060",t*.9),sh("#14352a",1),.1)
                    s.poly([(p[0]*.72+cx*.28-.35*rr*.5,p[1]*.72+(by-z*LEAN)*.28-.25*rr*.5) for p in P],mix("#2c6446","#86c47a",t*.9))
                s.dot(cx,by-H*LEAN,.28,"#a9d98e")
            s.sprite("pine",10,18,pine,5,16)
            def snowpine(H=H,r=r,v=v): pine(); [s.dot(5+R.uniform(-.9,.9),16-H*LEAN*R.uniform(.35,.98),R.uniform(.25,.6),"#f6fafc",alpha=.92) for _ in range(9)]
            s.sprite("snowpine",10,18,snowpine,5,16)
        def leafy(cols,name,rr):
            for v in range(5):
                r=R.uniform(*rr); q=[(R.uniform(-1,1),R.uniform(-1,1)) for _ in range(40)]; q=[p for p in q if math.hypot(*p)<1][:22]
                def f(r=r,q=q):
                    cx,cy=6,7.6; s.dot(cx,cy,r,sh(cols[0],.55),sh(cols[0],.4),.18)
                    for i,(a,b) in enumerate(sorted(q,key=lambda p:-p[0]-p[1])): t=(1-(a+b)*.5)/2; s.dot(cx+a*r*.78,cy+b*r*.78,r*.34,mix(cols[0],cols[1],t))
                    for a,b in q[:9]: s.dot(cx+a*r*.6-.5,cy+b*r*.6-.5,r*.15,cols[2],alpha=.8)
                s.sprite(name,12,14,f,6,7.6+3)
        leafy(("#2f7a33","#63b248","#a5dd6e"),"oak",(2.6,3.9)); leafy(("#1f5f35","#3f8f45","#7fc365"),"dark",(2.4,3.6)); leafy(("#b03a22","#e0662a","#ffb04a"),"maple",(2.2,3.2)); leafy(("#b34f86","#e58db8","#ffd2e4"),"blossom",(2,2.9)); leafy(("#6a4fa8","#9a7fd6","#d6c6ff"),"jacaranda",(2,2.9)); leafy(("#6f7f2f","#a7ac4a","#dbd77a"),"acacia",(2.8,3.8)); leafy(("#24382f","#3d5546","#6d8a6c"),"gloom",(2.4,3.6))
        for v in range(4):
            n=R.randrange(9,12); r=R.uniform(2.7,3.4); H=R.uniform(8,11)
            def palm(v=v,n=n,r=r,H=H):
                cx,by=5,12; ty=by-H*LEAN; s.seg([(cx+.25,by),(cx+.1,(by+ty)/2),(cx,ty)],"#8a6b48",.6); s.seg([(cx+.1,by),(cx-.05,(by+ty)/2)],"#c7a577",.2)
                for i in range(n):
                    a=2*math.pi*i/n+v; ex,ey=cx+r*math.cos(a),ty+r*.85*math.sin(a)+.5; mx,my=cx+r*.55*math.cos(a),ty+r*.45*math.sin(a)-.35; w=.52; px,py=-math.sin(a)*w,math.cos(a)*w; g=mix("#2f8a35","#8ed651",.5-.4*math.cos(a+.6)); s.poly([(cx,ty),(mx+px,my+py),(ex,ey),(mx-px,my-py)],g,sh(g,.55),.1); s.seg([(cx,ty),(mx,my),(ex,ey)],sh(g,1.35),.12)
                s.dot(cx,ty,.4,"#6c5a34")
            s.sprite("palm",10,16,palm,5,12)
        for v in range(4):
            def bush(v=v):
                for i in range(6): a=i*1.05+v; s.dot(2+.8*math.cos(a),2+.6*math.sin(a),.75,mix("#2d6e2f","#6fb84c",i/6),"#24502a",.08)
            s.sprite("bush",4,4,bush,2,2.2)
    def tree(s,k,x,y,z=0,shadow=True):
        L=s.spr[k]; sf,ax,ay=L[s.R.randrange(len(L))]
        if shadow:
            c=s.sc; r=2.4 if k!="bush" else .9; d=3 if k!="bush" else .5; c.save(); c.translate(x+d*.7,y+d*.3-z*LEAN); c.rotate(.35); c.scale(1.35,.8); c.new_path(); c.arc(0,0,r,0,6.2832); c.restore(); c.set_source_rgba(0,0,0,.9 if z==0 else 0); c.fill()
        def f(): c=s.c; c.save(); c.identity_matrix(); c.set_source_surface(sf,round((x-s.x0-ax)*s.S),round((y-s.y0-ay-z*LEAN)*s.S)); c.paint(); c.restore()
        s.add(y,f)
    def forest(s,g,kinds,gap=4.2,seed=1,clear=1.3,tall=4.5,jit=.42,hf=None,edge=("bush",)):
        """fills a planting area. Trees keep off paths, water, roofs and the ground right in front of a building"""
        R=random.Random(seed); block=unary_union([p.buffer(clear) for p in s.path]+[b.buffer(clear) for b in s.blds]+[w.buffer(.8) for w in s.nogo]); front=unary_union([affinity.translate(b,0,tall).union(b).convex_hull for b in s.blds]) if s.blds else Polygon(); tk=unary_union([t.buffer(2.6) for t in s.tracks]+[affinity.translate(t,0,q).buffer(2.6) for t in s.tracks for q in(3.2,6.4,9)]) if s.tracks else Polygon(); tp=prepared.prep(tk); fr=g.difference(block); fp=prepared.prep(fr); ff=prepared.prep(front); x0,y0,x1,y1=g.bounds; y=y0; r=0; n=0; W=sum(w for _,w in kinds)
        while y<y1:
            x=x0+(gap/2 if r%2 else 0)
            while x<x1:
                px,py=x+R.uniform(-jit,jit)*gap,y+R.uniform(-jit,jit)*gap; p=Point(px,py)
                if fp.contains(p):
                    q=R.uniform(0,W); k=kinds[0][0]
                    for a,w in kinds:
                        q-=w
                        if q<=0: k=a; break
                    if ff.contains(p) or tp.contains(p): k="bush"
                    s.tree(k,px,py,hf(px,py) if hf else 0,shadow=hf is None); n+=1
                x+=gap
            y+=gap*.82; r+=1
        return n
    def flowers(s,g,cols,dens=1.6,seed=1,edge="#d9d2c2"):
        R=random.Random(seed); s.nogo.append(g); s.geom(g.buffer(.35),edge); s.geom(g,"#4a3a2c"); s.clip(g); x0,y0,x1,y1=g.bounds
        for _ in range(int((x1-x0)*(y1-y0)*dens)):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if R.random()<.35: s.dot(x,y,R.uniform(.35,.7),mix("#2f7d33","#79bb4c",R.random()))
            else: k=cols[int((x*.13+y*.09)%1*len(cols))]; s.dot(x,y,R.uniform(.22,.5),k); s.dot(x-.08,y-.08,.12,sh(k,1.5))
        s.c.restore()
    # ── the little things
    def umbrella(s,x,y,c1,c2="#ffffff",r=1.35):
        s.sc.new_path(); s.sc.arc(x+1,y+.5,r*.9,0,6.2832); s.sc.set_source_rgba(0,0,0,.8); s.sc.fill()
        def f():
            for i in range(8): a0,a1=i*math.pi/4,(i+1)*math.pi/4; s.poly([(x,y-2.2*LEAN),(x+r*math.cos(a0),y+r*math.sin(a0)-1.6*LEAN),(x+r*math.cos(a1),y+r*math.sin(a1)-1.6*LEAN)],sh(c1 if i%2 else c2,1.0-.12*math.cos(a0-.8)),INK,.07)
        s.add(y,f)
    def tables(s,g,cols,gap=3.6,seed=1,p=.9):
        R=random.Random(seed); q=prepared.prep(g); x0,y0,x1,y1=g.bounds; y=y0
        while y<y1:
            x=x0
            while x<x1:
                a,b=x+R.uniform(-.5,.5),y+R.uniform(-.4,.4)
                if q.contains(Point(a,b)) and R.random()<p: s.umbrella(a,b,cols[R.randrange(len(cols))])
                x+=gap
            y+=gap
    def lamp(s,x,y):
        def f(): s.seg([(x,y),(x,y-4*LEAN)],"#26292c",.22); s.dot(x,y-4.3*LEAN,.38,"#fff4cf","#26292c",.1)
        s.add(y,f)
    def lamps(s,line,off,step=11):
        L=LineString(line); d=step/2
        while d<L.length:
            a,b=L.interpolate(d),L.interpolate(min(d+.5,L.length)); n=math.hypot(b.x-a.x,b.y-a.y) or 1
            for k in(-1,1): s.lamp(a.x-(b.y-a.y)/n*off*k,a.y+(b.x-a.x)/n*off*k)
            d+=step
    def people(s,g,n,seed=1):
        R=random.Random(seed); q=prepared.prep(g.buffer(-.7)); x0,y0,x1,y1=g.bounds; bl=prepared.prep(unary_union(s.blds+s.nogo)) if s.blds else None; k=0; t=0; C_=["#d9483b","#f0b73a","#3a78c2","#ffffff","#2f3a4a","#5aa65a","#c65f9a","#e88b3a","#8fc7e8"]
        while k<n and t<n*40:
            t+=1; x,y=R.uniform(x0,x1),R.uniform(y0,y1)
            if q.contains(Point(x,y)) and not (bl and bl.contains(Point(x,y))):
                k+=1; a,b=C_[R.randrange(9)],["#5b3a29","#c99b6d","#2b211b","#e2c08d"][R.randrange(4)]
                def f(x=x,y=y,a=a,b=b): s.dot(x+.25,y+.12,.3,"#000000",alpha=.22); s.dot(x,y-.35,.33,a); s.dot(x,y-.85,.21,b)
                s.add(y,f)
    def strings(s,a,b,cols,z=6,sag=1.4,flag=.7,n=None):
        def f():
            L=math.dist(a,b); m=n or int(L/.95); P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-(z-sag*4*t*(1-t))*LEAN) for t in np.linspace(0,1,m+1)]; s.seg(P,"#3a3a3a",.08)
            for i in range(m): p=((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2); s.poly([(p[0]-flag/2,p[1]),(p[0]+flag/2,p[1]),(p[0]+flag/2,p[1]+flag),(p[0]-flag/2,p[1]+flag)],cols[i%len(cols)],None)
        s.add(max(a[1],b[1])+3,f)
    def jet(s,x,y,h,w=.8):
        def f():
            for i in range(9): t=i/8; s.dot(x+math.sin(i*2.1)*.12*w,y-h*LEAN*t,w*(.75-.5*t),"#ffffff",alpha=.55+.3*t)
            s.dot(x,y,w*1.5,"#ffffff",alpha=.5,ry=w*.8)
        s.add(y,f)
    # ── coaster track: real heights, supports, one rail pair with ties
    def coaster(s,P,rail,spine,sup,closed=True,n=16,w=1.0,step=7,seed=1,colors=None):
        """P = (x,y,z) points"""
        Q=smooth(P,n,closed); Q=np.vstack([Q,Q[:1]]) if closed else Q; T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.stack([-T[:,1],T[:,0]],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-6
        sc=s.sc; sc.new_path()
        for i,p in enumerate(Q): (sc.line_to if i else sc.move_to)(p[0]+p[2]*.42,p[1]+p[2]*.2)
        sc.set_source_rgba(0,0,0,.75); sc.set_line_width(w*1.1); sc.stroke()
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; nxt=0
        for i in range(len(Q)-1):
            x,y,z=Q[i]
            if d[i]>=nxt and z>2:
                nxt=d[i]+step
                def g(x=x,y=y,z=z): s.seg([(x,y),(x,y-(z-.6)*LEAN)],sh(sup,.7),.5); s.seg([(x-.08,y),(x-.08,y-(z-.6)*LEAN)],sup,.26); s.dot(x,y,.45,"#9a9a94")
                s.add(y-.2,g)
            def f(i=i):
                a,b=Q[i],Q[i+1]; A,B=s.up(a,a[2]),s.up(b,b[2]); na,nb=N[i]*w*.5,N[i+1]*w*.5; col=colors(d[i]/d[-1]) if colors else rail
                s.seg([(A[0],A[1]+.28),(B[0],B[1]+.28)],INK,w*.95); s.seg([(A[0],A[1]+.22),(B[0],B[1]+.22)],sh(col if colors else spine,.75),w*.7)
                for k in(-1,1): s.seg([(A[0]+na[0]*k,A[1]+na[1]*k*.8),(B[0]+nb[0]*k,B[1]+nb[1]*k*.8)],INK,.42); s.seg([(A[0]+na[0]*k,A[1]+na[1]*k*.8),(B[0]+nb[0]*k,B[1]+nb[1]*k*.8)],col,.26)
                if i%2==0: s.seg([(A[0]-na[0],A[1]-na[1]*.8),(A[0]+na[0],A[1]+na[1]*.8)],sh(col if colors else spine,.9),.2)
            s.add((Q[i][1]+Q[i+1][1])/2+.05,f)
        g=LineString(Q[:,:2]); s.tracks.append(g); return g
    def loop(s,x,y,r,z0,rot=0,span=9):
        """points for a vertical loop around (x,y), entered along direction rot"""
        a=math.radians(rot); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); out=[]
        for i in range(13): t=-math.pi/2+2*math.pi*i/12; q=(i/12-.5)*span; out.append((x+u[0]*r*math.cos(t)*1.0+v[0]*q,y+u[1]*r*math.cos(t)+v[1]*q,z0+r+r*math.sin(t)))
        return out
    # ── finish
    def label(s,x,y,t,kind="place",col="#1d2b38",dx=0,dy=0): s.labels.append((x,y,t,kind,col,dx,dy))
    def finish(s,labels=True):
        s.sm.flush(); a=np.ndarray((s.h,s.sm.get_stride()),np.uint8,bytes(s.sm.get_data()))[:,:s.w]; a=cv2.GaussianBlur(a,(0,0),.35*s.S); m=np.zeros((s.h,s.w,4),np.uint8); m[...,3]=(a*.40).astype(np.uint8); m[...,0]=(a*.40*.22).astype(np.uint8); m[...,1]=(a*.40*.10).astype(np.uint8); b=bytearray(m.tobytes()); q=C.ImageSurface.create_for_data(b,C.FORMAT_ARGB32,s.w,s.h,s.w*4); s.c.save(); s.c.identity_matrix(); s.c.set_source_surface(q); s.c.paint(); s.c.restore()
        for _,_,f in sorted(s.items,key=lambda t:t[:2]): f()
        if labels: s.draw_labels()
        s.g.flush(); return np.ndarray((s.h,s.w,4),np.uint8,bytes(s.g.get_data()))[...,:3].copy()
    def draw_labels(s):
        c=s.c; c.save(); c.identity_matrix(); S=s.S
        for x,y,t,k,col,dx,dy in s.labels:
            fs={"land":30,"place":19,"small":16}[k]*S/5; c.select_font_face("Poppins",0,1); c.set_font_size(fs); L=t.split("\n"); W=max(c.text_extents(q)[4] for q in L); px,py=(x+dx-s.x0)*S,(y+dy-s.y0)*S; lh=fs*1.16; H=lh*len(L); pad=fs*.42
            if dx or dy: gx,gy=(x-s.x0)*S,(y-s.y0)*S; c.set_source_rgb(1,1,1); c.set_line_width(fs*.2); c.move_to(px,py); c.line_to(gx,gy); c.stroke(); c.arc(gx,gy,fs*.24,0,6.2832); c.fill()
            x0,y0,w,h=px-W/2-pad*1.4,py-H/2-pad*.5,W+pad*2.8,H+pad; r=min(h/2,fs*.7);
            for off,cc,al in((fs*.12,(0,0,0),.28),(0,hx(col) if k=="land" else (1,1,1),1 if k=="land" else .95)):
                c.new_path(); X,Y=x0+off,y0+off; c.arc(X+w-r,Y+r,r,-1.5708,0); c.arc(X+w-r,Y+h-r,r,0,1.5708); c.arc(X+r,Y+h-r,r,1.5708,3.1416); c.arc(X+r,Y+r,r,3.1416,4.7124); c.close_path(); c.set_source_rgba(*cc,al); c.fill()
            c.set_source_rgb(*((1,1,1) if k=="land" else hx("#1d2b38")))
            for i,q in enumerate(L): e=c.text_extents(q); c.move_to(px-e[4]/2,py-H/2+lh*(i+.79)); c.show_text(q)
        c.restore()
