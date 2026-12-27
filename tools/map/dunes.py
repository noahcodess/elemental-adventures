"""Lunar Dunes parts: long white wings with colored panels and a glass spine, round glass pods, domes, fan palms and dry garden plants."""
import numpy as np
import shapely.affinity as aff
from steam import *
from azure import *
def space():
    M("skin","#f4f5f6",.38,.04,.25,.1,spec=.6); M("skin2","#dfe4e8",.4,.06,.25,.1,spec=.6); M("skind","#aab4be",.42,.08,.3,.1,spec=.6); M("solar","#1f3b63",.12,.2,.8,0,spec=1); M("solarl","#2d5486",.12,.2,.8,0,spec=1); M("roofd","#c9ced2",.7,.08); M("winl","#58b1d2",.05,.18,.3,0,spec=1); M("wind2","#2c5f86",.05,.2,.3,0,spec=1); M("winy","#ffdc97",.3,.1,.3,0,emit=.3)
    for n,cs in (("cab",("#0f8f96","#1fb2b0","#5ccdc4","#a5e4dc")),("ran",("#5a3da8","#7d57cf","#a583e6","#cfbaf4")),("cas",("#cf4f2c","#ea7440","#f59a62","#fbc79c"))):
        for i,c in enumerate(cs): M(n+str(i),c,.45,.05,spec=.5)
    M("cabn","#55f0ea",.4,0,1,0,emit=1.2); M("rann","#b98cff",.4,0,1,0,emit=1.2); M("casn","#ff9a52",.4,0,1,0,emit=1.2); M("mars","#c9774a",1,.3,.3,1.1); M("mars2","#dd9566",1,.26,.3,1); M("regol","#d8bb92",1,.18,.4,.8); M("sage","#93a27a",.9,.25,1.4,.6); M("sage2","#7f9468",.9,.25,1.4,.6); M("sagel","#b3bd92",.9,.2,1.4,.5); M("gold1","#d9b45e",.95,.2,1.4,.4); M("gold2","#c79a48",.95,.2,1.4,.4); M("agave","#7fae9a",.7,.18,1.2,.2); M("skirt","#b08a55",1,.25,1.4,.6); M("trunkf","#a58a6c",.95,.2,1,.5); M("fan0","#86b548",.7,.2,1.5,0,spec=.3); M("fan1","#a0c95a",.7,.2,1.5,0,spec=.3); M("fan2","#6fa03e",.7,.2,1.5,0,spec=.3)
def lunar2():
    """the calm palette: white shells, deep blue glass, a little copper"""
    M("shw","#f7f6f2",.34,.03,.2,.06,spec=.6); M("shw2","#e9e7e1",.4,.05,.25,.1,spec=.5); M("roofs","#dcd6ca",.85,.1,.4,.3); M("glassn","#3a6f98",.04,.16,.25,0,spec=1); M("glassn2","#4f90b8",.04,.16,.25,0,spec=1); M("glassl","#a9d8ea",.04,.12,.25,0,spec=1); M("warm2","#ffd08a",.3,.1,.3,0,emit=.45); M("copr","#c07f52",.4,.12,.4,.1,metal=.3,spec=.6); M("glow","#8fb4ff",.4,0,1,0,emit=1.0); M("pvn","#1c3454",.1,.14,.8,0,spec=1); M("greenw","#7da357",1,.3,1.4,1.2); M("gravel","#e8d9bd",1,.12,.6,.5)
def frames(L,s0,s1,r,step=1.3):
    T=L.length; a,e=s0-r,s1+r; N=int((e-a)/step)+1; o=[]
    for i in range(N+1):
        s=a+(e-a)*i/N; t=max(0,min(T,s)); u=max(0,min(T-.4,t-.2)); p=L.interpolate(t); q0,q1=L.interpolate(u),L.interpolate(u+.4); dx,dy=q1.x-q0.x,q1.y-q0.y; l=math.hypot(dx,dy) or 1; dx/=l; dy/=l; d=max(0,s0-s,s-s1); o.append((p.x+dx*(s-t),p.y+dy*(s-t),dx,dy,math.sqrt(max(0,1-(d/r)**2)),s))
    return o
def shell(b,L,w,z,v):
    """the roof: a white rim that curls in, a band in the village color, solar panels, and a glass spine down the middle"""
    r=w/2; F=frames(L,0,L.length,r); PR=[(-1,0),(-.96,1.3),(-.86,2.1),(-.76,2.2),(-.72,1.5),(-.58,1.5),(-.24,1.5),(-.2,2.3),(-.1,3.1),(.1,3.1),(.2,2.3),(.24,1.5),(.58,1.5),(.72,1.5),(.76,2.2),(.86,2.1),(.96,1.3),(1,0)]
    MT=["skin","skin","skin","skin2",v+"1","roofd","skin2","winl","winl","winl","skin2","roofd",v+"1","skin2","skin","skin","skin"]
    P=lambda f,u,h:(f[0]-f[3]*r*u*f[4],-(f[1]+f[2]*r*u*f[4]),z+h)
    for i in range(len(F)-1):
        A,B_=F[i],F[i+1]; edge=A[5]<2 or B_[5]>L.length-2
        for j in range(len(PR)-1):
            m=MT[j]; h0,h1=PR[j][1],PR[j+1][1]
            if edge and 5<j<11: m,h0,h1="roofd",1.5,1.5
            elif j in (7,8,9) and i%3==0: m="skin"
            b.face([P(A,PR[j][0],h0),P(A,PR[j+1][0],h1),P(B_,PR[j+1][0],h1),P(B_,PR[j][0],h0)],m,j in (0,1,2,14,15,16))
        if not edge and i%2==0 and i+1<len(F):
            for a,c in ((-.55,-.27),(.27,.55)): b.face([P(A,a,1.95 if a<0 else 1.62),P(A,c,1.62 if a<0 else 1.95),P(B_,c,1.62 if a<0 else 1.95),P(B_,a,1.95 if a<0 else 1.62)],"solar" if i%4 else "solarl")
def skinwall(b,P,z0,z1,rows,v,skip=None,step=3.9,R=random.Random(5)):
    """no balconies: smooth panels, tall rounded windows, and color that drifts across the wall in waves"""
    rh=(z1-z0)/rows
    for x,y,ux,uy in edge_pts(P,step):
        if skip and skip.contains(Point(x,-y)): continue
        for r in range(rows):
            a=z0+rh*r; k=(math.sin(x*.052+r*.55)+math.sin(y*.06-r*.4)+1.7)/3.4*3.99; m=v+str(max(0,min(3,int(k)))); s=1 if (r+int(x*.1))%2 else -1
            wall_at(b,x+ux*s*step*.31,y+uy*s*step*.31,ux,uy,step*.34,a+.12,a+rh-.12,m,.1); wall_at(b,x-ux*s*step*.17,y-uy*s*step*.17,ux,uy,step*.56,a+.5,a+rh-.45,"skind",.09); wall_at(b,x-ux*s*step*.17,y-uy*s*step*.17,ux,uy,step*.5,a+.62,a+rh-.57,"winy" if R.random()<.2 else ("winl" if R.random()<.6 else "wind2"),.16)
def podwing(b,L,w,zb,zt,rows,v,cut=None):
    P=L.buffer(w/2,16); lowP=L.buffer(w/2-1.6,16); lowP=lowP.difference(cut) if cut is not None else lowP
    for q in ([lowP] if lowP.geom_type=="Polygon" else lowP.geoms):
        block(b,q,-.5,zb,"skin2","skin2")
        for x,y,ux,uy in edge_pts(q,3.2): wall_at(b,x,y,ux,uy,2.9,.5,zb-.5,"winy" if int(x+y)%3==0 else "winl",.12)
    block(b,P,zb,zt,"skin","skin"); [block(b,P.buffer(o).difference(P.buffer(-.5)),z,z+h,m,m) for z,h,o,m in ((zb-.35,.8,.4,"skin2"),(zb+.42,.22,.42,v+"n"),(zt-.3,.7,.25,"skin2"))]; skinwall(b,P,zb+.9,zt-.4,rows,v); shell(b,L,w,zt+.3,v)
def pod(b,x,y,r,h,v,cap=True):
    """a round glass tower with a saucer on top: lifts, lounges and laundry for each wing"""
    n=30; Y=-y; b.cyl(r*.86,0,h,"winl","skin",cx=x,cy=Y,n=n)
    for k in range(int(h/3.5)+1): z=k*3.5; b.cyl(r*.9,z,z+.7,"skin","skin",cx=x,cy=Y,n=n)
    for k in range(10): a=k*.6283; b.cyl(.35,0,h,"skin",cx=x+r*.9*math.cos(a),cy=Y+r*.9*math.sin(a),n=6)
    b.cyl(r*.9,h,h+1.6,"skin","skin",cx=x,cy=Y,n=n,r1=r*1.28); b.cyl(r*1.3,h+1.6,h+2.1,v+"n",v+"n",cx=x,cy=Y,n=n); b.cyl(r*1.28,h+2.1,h+2.7,"skin","skin",cx=x,cy=Y,n=n); b.dome(r*1.2,h+2.7,r*.34,"skin",cx=x,cy=Y,n=n,k=6); b.cyl(r*.62,h+2.7+r*.27,h+3.1+r*.3,v+"1",v+"1",cx=x,cy=Y,n=n); b.dome(r*.52,h+3.1+r*.3,r*.26,"winl",cx=x,cy=Y,n=n,k=5,ribs=None); [tube(b,[(x+r*.52*math.cos(t)*math.cos(q*.262),Y+r*.52*math.sin(t)*math.cos(q*.262),h+3.15+r*.3+r*.26*math.sin(q*.262)) for q in range(7)],.14,"skin",4,False) for t in [i*.785 for i in range(8)]]
def paneldome(b,x,y,r,z,h,mats=("skin","skin2"),glass=(),n=36,k=9,rib="skind"):
    """a dome made of panels; glass lists the rings (from the bottom) that are windows"""
    Y=-y; g=lambda i,j:(x+r*math.cos(6.28318*i/n)*math.cos(1.5708*j/k),Y+r*math.sin(6.28318*i/n)*math.cos(1.5708*j/k),z+h*math.sin(1.5708*j/k))
    for j in range(k):
        for i in range(n):
            m="winl" if (j in glass and i%3) else (mats[2] if len(mats)>3 and j==mats[3] else mats[(i//3)%2]); q=[g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)]; b.face(q if j<k-1 else q[:3],m,m!="winl")
    for i in range(0,n,3): tube(b,[g(i,j*.98) for j in range(k+1)],.2,rib,4,False)
    for j in range(1,k,2): ring(b,x,Y,z+h*math.sin(1.5708*j/k)+.03,r*math.cos(1.5708*j/k),.17,rib,n=n,m=4)
def fanpalm(seed):
    """the tall skinny palms you see all over Southern California"""
    R=random.Random(seed); b=B(); H=R.uniform(12.5,16.5); lx,ly=R.uniform(-.7,.7),R.uniform(-.5,.5); f=lambda t:(lx*t*t,ly*t*t,H*t); tube(b,[f(i/6) for i in range(7)],[.42,.33,.3,.28,.27,.26,.26],"trunkf",7); tx,ty,tz=f(1); b.cyl(.95,tz-2.6,tz-.2,"skirt","skirt",cx=tx,cy=ty,n=9,r1=.75)
    for j in range(24):
        a=j*2.39996+R.uniform(-.2,.2); up=R.uniform(-.55,1.15); d=Vector((math.cos(a)*math.cos(up*.8),math.sin(a)*math.cos(up*.8),math.sin(up*.8))); sd=Vector((-math.sin(a),math.cos(a),0)); o=Vector((tx,ty,tz)); q=o+d*1.5; stick(b,tuple(o),tuple(q),.05,"skirt",3); m=f"fan{R.randrange(3)}"; Lf=R.uniform(2.0,2.6)
        for i in range(8):
            t0,t1=(-1.25+i*.3125),(-1.25+(i+1)*.3125); e=lambda t:q+(d*math.cos(t)+sd*math.sin(t))*Lf*(1-.16*abs(t))+Vector((0,0,-.35*abs(t)-.18)); mid=(e(t0)+e(t1))*.5+(d*.16); b.face([q,e(t0)*.55+q*.45,mid,e(t1)*.55+q*.45],m); b.face([q,e(t1)*.55+q*.45,mid,e(t0)*.55+q*.45],m)
    return b.done("fanp",True)
def clump(seed,mats,r=1,h=.9):
    R=random.Random(seed); b=B(); ball(b,0,0,h*.42,r,r,h*.62,mats[0],10,6)
    for i in range(7): a=i*.9+R.random(); ball(b,r*.55*math.cos(a),r*.55*math.sin(a),h*R.uniform(.4,.72),r*.45,r*.45,h*.42,mats[(i+1)%len(mats)],7,4)
    return b.done("clump",True)
def tuft(seed,mats):
    R=random.Random(seed); b=B()
    for i in range(38): a=R.uniform(0,6.28); l=R.uniform(.7,1.35); c,s=math.cos(a),math.sin(a); w=.07; b.face([(-s*w,c*w,0),(s*w,-c*w,0),(c*l*.8,s*l*.8,R.uniform(.7,1.3))],mats[i%len(mats)]); b.face([(s*w,-c*w,0),(-s*w,c*w,0),(c*l*.8,s*l*.8,R.uniform(.7,1.3))],mats[i%len(mats)])
    return b.done("tuft",True)
def agave(seed):
    R=random.Random(seed); b=B()
    for i in range(20):
        a=i*2.39996; t=i/20; l=1.25*(1-t*.45); c,s=math.cos(a),math.sin(a); z=l*(.35+t*1.1); w=.17; m="agave"; b.face([(-s*w,c*w,.05),(s*w,-c*w,.05),(c*l,s*l,z)],m); b.face([(s*w,-c*w,.05),(-s*w,c*w,.05),(c*l,s*l,z)],m); b.face([(-s*w,c*w,.05),(c*l*.4,s*l*.4,z*.2),(c*l,s*l,z)],m)
    return b.done("agave",True)

def sandwing(b,L,wk,w,H,NF,cut=None,R=random.Random(8)):
    """one low building of a pair: white bands and deep blue glass wrapped around curved ends, room doors on the garden walk, a tall glass entrance and a lift tower in the middle"""
    P=L.buffer(w/2,14); fh=(H-.6)/NF; G=P if cut is None else P.difference(cut); up_=None if cut is None else P.intersection(cut)
    for q in ([G] if G.geom_type=="Polygon" else G.geoms): block(b,q,-.5,H,"shw","shw")
    if up_ is not None and not up_.is_empty:
        for q in ([up_] if up_.geom_type=="Polygon" else up_.geoms): block(b,q,5.6,H,"shw","shw")
    ins=lambda x,y,ox,oy:cut is not None and cut.contains(Point(x,-y))
    for i,(x,y,ux,uy) in enumerate(edge_pts(P,3.9)):
        nx,ny=uy,-ux; q=wk.interpolate(wk.project(Point(x,-y))); inside=(q.x-x)*nx+(-q.y-y)*ny>0 and Point(x,-y).distance(q)<34
        for r in range(NF):
            if r==0 and ins(x,y,0,0): continue
            z=r*fh; k=R.random(); m="warm2" if k<.2 else ("glassn2" if k<.6 else "glassn"); wall_at(b,x,y,ux,uy,3.62,z+.85,z+fh-.35,m,.12); wall_at(b,x,y,ux,uy,.12,z+.85,z+fh-.35,"shw",.2)
            if r==0 and inside and i%2==0: wall_at(b,x+ux*.9,y+uy*.9,ux,uy,1.35,.05,2.75,"copr",.24)
    for r in range(1,NF+1):
        z=r*fh-.32; rg_=P.buffer(.55).difference(P.buffer(-.4)); rg_=rg_ if r>1 or cut is None else rg_.difference(cut); [block(b,q,z,z+.95 if r<NF else z+.7,"shw","shw") for q in ([rg_] if rg_.geom_type=="Polygon" else rg_.geoms)]
    g_=P.buffer(.62).difference(P.buffer(.3)); block(b,g_,H+.02,H+.3,"copr","copr")
    r=w/2; F=frames(L,0,L.length,r); PR=[(-1,0),(-.98,.6),(-.92,1.1),(-.84,1.25),(-.78,.7),(.78,.7),(.84,1.25),(.92,1.1),(.98,.6),(1,0)]; MT=["shw"]*4+["roofs"]+["shw"]*4
    Pt=lambda f,u,h:(f[0]-f[3]*r*u*f[4],-(f[1]+f[2]*r*u*f[4]),H+.3+h)
    for A,B_ in zip(F,F[1:]):
        for j in range(9): b.face([Pt(A,PR[j][0],PR[j][1]),Pt(A,PR[j+1][0],PR[j+1][1]),Pt(B_,PR[j+1][0],PR[j+1][1]),Pt(B_,PR[j][0],PR[j][1])],MT[j],j not in (4,))
    T=L.length; mid=T/2; n=max(1,round((T/2-9)/34)); ln=(T/2-9-5-9*(n-1))/n
    for s0 in [5+k*(ln+9) for k in range(n)]+[mid+9+k*(ln+9) for k in range(n)]:   # long solar strips with round ends
        Z=LineString([L.interpolate(s0+ln*k/20) for k in range(21)]); block(b,Z.buffer(3.4),H+.9,H+1.35,"shw","shw"); block(b,Z.buffer(3.0),H+1.35,H+1.42,"pvn","pvn"); [block(b,LineString([Z.interpolate(t),Z.interpolate(t+.25)]).buffer(2.9,cap_style=2),H+1.42,H+1.46,"shw2","shw2") for t in np.arange(3,Z.length-2,4.4)]
    p=L.interpolate(mid); q=wk.interpolate(wk.project(p)); d=p.distance(q); nx,ny=(q.x-p.x)/d,(q.y-p.y)/d; yaw=math.degrees(math.atan2(-ny,nx))-90
    b.T=move(p.x+nx*3.4,-(p.y+ny*3.4),0,yaw); b.cyl(4.2,H-1,H+4.6,"glassl","shw",n=26); [b.cyl(.2,H,H+4.6,"shw",cx=4.25*math.cos(a),cy=4.25*math.sin(a),n=5) for a in [k*.7854 for k in range(8)]]; b.cyl(4.6,H+4.6,H+5.1,"copr","copr",n=26); b.cyl(5.3,H+5.1,H+5.6,"shw","shw",n=26); b.dome(5,H+5.6,1.5,"shw",n=26,k=5); b.cyl(1.7,H+6.9,H+7.2,"glassl","glassl",n=16)
    vault(b,9,7.5,5.2,3.4,"shw","glassl",0,w/2-3.4+3,"y",12,.5,"copr",6); [b.box(.8,7.5,0,5.2,"shw","shw",cx=s*4.6,cy=w/2-3.4+3) for s in (-1,1)]; b.face([(4.2,w/2-3.4+6.2,.1),(-4.2,w/2-3.4+6.2,.1),(-4.2,w/2-3.4+6.2,5.2),(4.2,w/2-3.4+6.2,5.2)],"warm2"); b.face([(-4.2,w/2-3.4-.1,.1),(4.2,w/2-3.4-.1,.1),(4.2,w/2-3.4-.1,5.2),(-4.2,w/2-3.4-.1,5.2)],"warm2"); b.T=None
    return (p.x+nx*(w/2+8),p.y+ny*(w/2+8)),(q.x,q.y)
def shells(b,LB,n=40,k=12):
    """overlapping shells: each one is half a dome, open at the front with a tall curved window"""
    for i,(cx,fy,w,d,h) in enumerate(LB):
        g=lambda a,t:(cx+w*math.cos(a)*max(0,math.cos(t))**.8,-(fy-d*math.sin(a)*max(0,math.cos(t))**.8),.4+h*math.sin(t)); A=[math.pi*j/n for j in range(n+1)]; Tt=[1.5708*j/k for j in range(k+1)]
        for a0,a1 in zip(A,A[1:]):
            for t0,t1 in zip(Tt,Tt[1:]): b.face([g(a0,t0),g(a1,t0),g(a1,t1),g(a0,t1)],"shw" if t0>.16 else "copr" if t0<.02 else "shw2",True)
        rim=[g(0,t) for t in Tt]+[g(math.pi,t) for t in Tt[::-1][1:]]; tube(b,[(x,y-.25,z+.1) for x,y,z in rim],.62,"shw",8); tube(b,[(x,y-.75,z+.2) for x,y,z in rim],.2,"copr",6)
        xs_=np.linspace(-w*.985,w*.985,29); zf=lambda u:.4+h*math.sqrt(max(0,1-(abs(u)/w)**2.5))*.985
        for u0,u1 in zip(xs_,xs_[1:]): b.face([(cx+u0,-fy+.5,.2),(cx+u1,-fy+.5,.2),(cx+u1,-fy+.5,zf(u1)),(cx+u0,-fy+.5,zf(u0))],"warm2" if (int(u0*3)+i)%5==0 else ("glassl" if int(u0)%2 else "glassn2")); stick(b,(cx+u0,-fy+.35,.2),(cx+u0,-fy+.35,zf(u0)),.13,"shw",4)
        for q in (-.52,0,.52):   # long slots of glass running over the back
            sl=[g(1.5708+q,t) for t in np.linspace(.42,1.36,12)]; wd=.9+.02*w
            for p0,p1,s0,s1 in zip(sl,sl[1:],np.linspace(0,1,12),np.linspace(0,1,12)[1:]): v=lambda p,s:wd*math.sin(max(.02,s)*3.1)*1.0; b.face([(p0[0]-v(p0,s0),p0[1],p0[2]+.18),(p0[0]+v(p0,s0),p0[1],p0[2]+.18),(p1[0]+v(p1,s1),p1[1],p1[2]+.18),(p1[0]-v(p1,s1),p1[1],p1[2]+.18)],"glassn2",True)

def lagoon(b,cx,cy,a=22.6,d=15.2,H=8.8):
    """the Lagoon Lobby: a low glass ring, two floors, wrapped around an open courtyard with a round pool. White bands and copper lines, like the buildings around it"""
    R=random.Random(12); el=lambda p,q,oy=0:aff.scale(Point(cx,cy+oy).buffer(1,48),p,q); O=el(a,d); I=el(9.4,5.8,.4); Rg=O.difference(I)
    block(b,O.buffer(-1.8).difference(I.buffer(1.2)),0,H-.6,"glassn2","dark"); block(b,O.buffer(-.9).difference(I.buffer(.5)),H/2-.45,H/2+.25,"shw","shw"); g_=O.buffer(-.78).difference(O.buffer(-1.1)); block(b,g_,H/2+.25,H/2+.42,"copr","copr")
    for e,o in ((O.buffer(-1.8),1),(I.buffer(1.2),-1)):
        for i,(x,y,ux,uy) in enumerate(edge_pts(e,2.3)):
            if o<0: ux,uy=-ux,-uy
            for z0,z1 in ((.1,H/2-.5),(H/2+.3,H-.7)):
                k=R.random(); wall_at(b,x,y,ux,uy,2.0,z0,z1,"warm2" if k<.24 else ("glassl" if k<.4 else ("glassn" if k<.55 else "glassn2")),.08)
            wall_at(b,x+ux*1.15,y+uy*1.15,ux,uy,.2,0,H-.6,"shw",.2)
    for i in range(20): t=i*.3142+.157; x,y=cx+(a-1)*math.cos(t),cy+(d-1)*math.sin(t); b.cyl(.2,0,H-.6,"shw",cx=x,cy=-y,n=7)
    block(b,Rg,H-.6,H+.35,"shw","shw"); block(b,O.buffer(.06).difference(O.buffer(-.3)),H+.1,H+.4,"copr","copr"); block(b,I.buffer(.3).difference(I.buffer(-.05)),H+.1,H+.4,"copr","copr")
    U=O.buffer(-1.7).difference(I.buffer(1.5)); block(b,U,H+.35,H+1.0,"shw","roofs"); block(b,U.difference(U.buffer(-.5)),H+1.0,H+1.35,"shw","shw")
    mid=lambda t,k=.5:(cx+(9.4+1.5+(a-1.7-10.9)*k)*math.cos(t),cy+.4*(1-k)+(5.8+1.5+(d-1.7-7.3)*k)*math.sin(t))
    for t0,t1 in ((-.62,.62),(math.pi-.62,math.pi+.62)):   # solar strips on both ends, curved like the ones next door
        L_=LineString([mid(t0+(t1-t0)*k/24) for k in range(25)]); block(b,L_.buffer(3.1),H+1.0,H+1.5,"shw","shw"); block(b,L_.buffer(2.7),H+1.5,H+1.58,"pvn","pvn"); [block(b,LineString([L_.interpolate(s),L_.interpolate(s+.22)]).buffer(2.6,cap_style=2),H+1.58,H+1.62,"shw2","shw2") for s in np.arange(2.6,L_.length-1,4)]
    for t in list(np.arange(1.0,2.2,.23))+list(np.arange(4.1,5.35,.23)):   # skylights fan out over the two entrances
        p,q=mid(t,.12),mid(t,.9); block(b,LineString([p,q]).buffer(.62),H+1.0,H+1.4,"shw","glassl")
    block(b,I.buffer(1.1),-.1,.25,"shw2","shw"); b.cyl(4.1,.2,.75,"shw","shw",cx=cx,cy=-cy-.2,n=40); b.cyl(3.6,.75,.8,"poolm","poolm",cx=cx,cy=-cy-.2,n=40)
    for s,yy,w in ((1,cy+d+2.6,17),(-1,cy-d-2.2,13)):   # a rounded canopy over each front door
        q=sbox(cx-w/2,yy-3.4,cx+w/2,yy+3.4).buffer(-2.6).buffer(2.6); block(b,q,4.6,5.15,"shw","shw"); block(b,q.buffer(.05).difference(q.buffer(-.25)),4.9,5.22,"copr","copr"); block(b,q.buffer(-1.3),5.15,5.35,"shw","glassl"); [b.cyl(.2,0,4.6,"shw",cx=cx+u*(w/2-1.6),cy=-(yy+s*2.2),n=7) for u in (-1,1)]
    return U
