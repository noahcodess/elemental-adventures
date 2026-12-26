"""More shapes for the map kit: tubes, rings, ship hulls, shells, and pieces that can be tilted or turned over."""
from kit3 import *; import kit3
from mathutils import Matrix, Vector
_f=B.face
def face(s,pts,mat,sm=False):
    T=getattr(s,"T",None)
    if T is not None: pts=[tuple(T@Vector(p)) for p in pts]
    _f(s,pts,mat,sm)
B.face=face
def move(x=0,y=0,z=0,yaw=0,pitch=0,roll=0,s=1): r=math.radians; return Matrix.Translation((x,y,z))@Matrix.Rotation(r(yaw),4,"Z")@Matrix.Rotation(r(pitch),4,"Y")@Matrix.Rotation(r(roll),4,"X")@Matrix.Scale(s,4)
def tube(b,pts,rs,mat,n=9,cap=True,alt=None,every=3):
    P=[Vector(p) for p in pts]; k=len(P); rs=rs if hasattr(rs,"__len__") else [rs]*k; e=None; rings=[]
    for i in range(k):
        d=(P[min(k-1,i+1)]-P[max(0,i-1)]).normalized(); e=(d.orthogonal() if e is None else e-d*e.dot(d)).normalized(); f=d.cross(e); rings.append([P[i]+(e*math.cos(6.28318*j/n)+f*math.sin(6.28318*j/n))*rs[i] for j in range(n)])
    for i in range(k-1): m=alt if alt and i%every==0 else mat; [b.face([rings[i][j],rings[i][(j+1)%n],rings[i+1][(j+1)%n],rings[i+1][j]],m,True) for j in range(n)]
    if cap: b.face(rings[0][::-1],mat); b.face(rings[-1],mat)
def arcpts(cx,cy,cz,r,a0,a1,n=14,axis="z",dz=0):
    o=[]
    for i in range(n+1):
        t=i/n; a=math.radians(a0+(a1-a0)*t); c,s=r*math.cos(a),r*math.sin(a); o.append((cx+c,cy+s,cz+dz*t) if axis=="z" else (cx+c,cy,cz+s) if axis=="y" else (cx,cy+c,cz+s))
    return o
def ring(b,cx,cy,cz,R0,r,mat,axis="z",n=28,m=8,alt=None,every=3): p=arcpts(cx,cy,cz,R0,0,360,n,axis); tube(b,p,r,mat,m,False,alt,every)
def ball(b,cx,cy,cz,rx,ry,rz,mat,n=14,k=8):
    g=lambda i,j:(cx+rx*math.sin(3.14159*j/k)*math.cos(6.28318*i/n),cy+ry*math.sin(3.14159*j/k)*math.sin(6.28318*i/n),cz-rz*math.cos(3.14159*j/k))
    for j in range(k):
        for i in range(n): b.face([g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)] if 0<j<k-1 else [g(i,j),g(i+1,j+1),g(i,j+1)] if j==0 else [g(i,j),g(i+1,j),g(i,j+1)],mat,True)
def vault(b,w,d,z,h,mat,wall,cx=0,cy=0,axis="x",n=12,over=.6,ribs=None,every=3):
    """barrel roof; axis is the way the ridge runs"""
    L,S=(w,d) if axis=="x" else (d,w); a=S/2+over; q=lambda u,v:(cx+u,cy+v) if axis=="x" else (cx-v,cy+u); X=L/2+over
    pr=[(-a*math.cos(3.14159*i/n),z+h*math.sin(3.14159*i/n)) for i in range(n+1)]
    for i in range(n):
        (v0,z0),(v1,z1)=pr[i],pr[i+1]; b.face([(*q(-X,v0),z0),(*q(X,v0),z0),(*q(X,v1),z1),(*q(-X,v1),z1)],ribs if ribs and i%every==1 else mat,not ribs)
    for s in (-1,1):
        p=[(*q(s*(X-.5),v),zz) for v,zz in pr]; b.face(p if s<0 else p[::-1],wall)
def hull(b,L,W,H,bands=(("red",0,.45),("navy",.45,.86),("white",.86,1)),deck="deck",n=20,m=12,sheer=.22,stern=.72,keel=False):
    """ship hull, deck at z=0 and keel at z=-H, bow toward +x. bands go from keel (0) to rail (1)"""
    w=lambda t:W*(max(0,1-max(0,t)**2.6)**.8)*(1-(1-stern)*max(0,-t)**2.2); zz=lambda t:H*sheer*t*t*(1.3 if t>0 else .8)
    def pt(i,u):  # u 0..1 keel to rail
        t=i/n*2-1; f=u**.55; x=L*t*(1-.1*(1-u)*(1 if t>0 else .3)); return x,max(.02,w(t)*f),(zz(t)+H)*u-H*(1-.25*max(0,t)**3*(1-u))
    for nm,a,c in bands:
        k=max(1,int((c-a)*m))
        for i in range(n):
            for j in range(k):
                u0,u1=a+(c-a)*j/k,a+(c-a)*(j+1)/k; A,Bb,C,D=pt(i,u0),pt(i+1,u0),pt(i+1,u1),pt(i,u1)
                for s in (-1,1): q=[(p[0],s*p[1],p[2]) for p in (A,Bb,C,D)]; b.face(q if s<0 else q[::-1],nm,True)
    A=[pt(0,u/8) for u in range(9)]; b.face([(p[0],p[1],p[2]) for p in A]+[(p[0],-p[1],p[2]) for p in A[::-1]],bands[-2][0] if len(bands)>1 else bands[0][0])
    if deck:
        for i in range(n): a,c=pt(i,1),pt(i+1,1); b.face([(a[0],-a[1]*.94,a[2]-.5),(c[0],-c[1]*.94,c[2]-.5),(c[0],c[1]*.94,c[2]-.5),(a[0],a[1]*.94,a[2]-.5)],deck)
    if keel: tube(b,[(-L*.95,0,-H),(0,0,-H*1.02),(L*.8,0,-H*.86),(L*.99,0,-H*.2)],.45,bands[0][0],6)
def stick(b,a,c,r,mt="woodd",n=6): tube(b,[a,c],r,mt,n)
def slab(b,p,z,t,mat,top=None): b.prism(p,z,z+t,mat,top or mat)
def rrect(w,d,r,cx=0,cy=0,n=5): return [(cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(d/2-r)+r*math.sin(a)) for sx,sy,a0 in ((1,1,0),(-1,1,1.5708),(-1,-1,3.14159),(1,-1,4.71239)) for i in range(n+1) for a in [a0+1.5708*i/n]]
def steps(b,w,d,z,n,mat,cx=0,y0=0,sgn=-1):
    for i in range(n): b.box(w,d/n,0,z*(n-i)/n,mat,mat,cx=cx,cy=y0+sgn*(i+.5)*d/n)
def more():
    M("anchor","#1f2329",.38,.12,.6,.3,spec=.7); M("anchorl","#343b45",.34,.14,.6,.3,spec=.8); M("hookc","#e8622c",.4,.08,.4,.1,spec=.6); M("ledon","#e9fdff",.3,.03,.4,0,spec=.8); M("ledoff","#54bccb",.25,.06,.5,0,spec=.8); M("seat","#2b8f9c",.6,.1); M("seat2","#f1f2ee",.6,.06); M("seat3","#274b7a",.6,.1); M("stand","#d9d6cc",.9,.12,.3,.3)
    for n,c in (("sprayc","#a8f1ff"),("sprayp","#ffb3e2"),("sprayy","#ffe58a"),("sprayv","#cdb4ff"),("sprayg","#b4f7c4"),("sprayw","#f2fdff")): M(n,c,.45,.03)
    M("steel","#e9edef",.45,.05,spec=.5); M("glassb","#8fd3e6",.06,.18,.12,0,spec=1); M("glassd","#24455c",.08,.25,.15,0,spec=1); M("neonc","#45e6f5",.4,0,1,0,emit=1.4); M("neonp","#b56bff",.4,0,1,0,emit=1.2); M("neono","#ff8d3a",.4,0,1,0,emit=1.3); M("ember","#ff6a1f",.5,.2,1,0,emit=2)
    M("paver","#cfd0ca",.9,.12,.3,.3); M("concrete","#b9b8b1",.95,.18,.25,.5); M("timber","#8a5a38",.85,.22,.9,.4,"row",.8); M("slat","#b88150",.8,.18,.9,.4,"seam",1.1); M("slate","#56616b",.85,.2,.5,.6,"seam",.7); M("tin","#8fa7ab",.55,.2,.4,.5,"seam",.55,spec=.5); M("tinred","#b0392f",.6,.18,.4,.5,"seam",.55); M("tinteal","#23a3a0",.6,.14,.4,.5,"seam",.55); M("rust","#96503a",.9,.34,.35,.5)
    M("mcred","#c8261f",.55,.08); M("mcyel","#f7bd2b",.55,.06); M("sbux","#1d6b49",.7,.1); M("pink","#ee5f9f",.55,.08); M("pinkl","#f8b9d2",.6,.06); M("robin","#6fcfcb",.6,.05); M("deepgreen","#14503a",.6,.1); M("brown","#5c4030",.75,.14); M("goldm","#caa24a",.4,.12,.5,.2,"seam",1.6,spec=.6,metal=.4); M("black","#22242a",.6,.12); M("skyb","#6db7e8",.65,.08); M("lime","#9ccb3f",.7,.1); M("maroon","#7a2430",.7,.12); M("tealg","#58c2b4",.25,.2,.4,.1,spec=.8)
    M("kraken","#d0552f",.6,.24,.5,.5); M("krakend","#8f2f4a",.6,.24,.5,.5); M("sucker","#f3c9a4",.7,.1); M("lava","#ff5a1a",.5,.25,.6,.3,emit=1.2); M("volc","#6a4a3c",1,.35,.3,1.4); M("thatch","#c9a35d",.98,.25,1.2,1.0,"seam",1.6); M("dough","#e0a45c",.8,.14,.8,.3); M("stripe","#f7f5ee",.6,.04); M("copper","#3f8f80",.7,.25,.4,.4); M("oldwood","#6d5745",.92,.3,.8,.6,"row",.7); M("bluewood","#4f86a6",.85,.2,.8,.5,"seam",.8); M("stonew","#a79f8f",.95,.3,.5,.9); M("whitet","#f3f5f3",.35,.05,.4,.2,"course",.8,spec=.5); M("lawnm","#86b24f",1,.2,.6,.6)
