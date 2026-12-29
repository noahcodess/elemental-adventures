# ═════════ parts for Celestial Park: water in every shape, moon lamps, domed shelters, glass roofs
CQ=random.Random(17)
_k=open("f_kit.py").read(); exec(_k[_k.index("def people("):_k.index("def board(")].replace("FQ.","CQ.")); from PIL import ImageFont as _IF; exec(_k[_k.index("def arctext("):_k.index("def arcband(")])
for n_,c_,e_ in (("orb","#fff6da",1.4),("starl","#f3fbff",2.0),("cglow","#ffdf9a",.8),("cblue","#9fd8ff",1.0),("cviol","#c9b4ff",.9)): M(n_,c_,.4,.02,1,0,emit=e_)
M("jet","#f4fbff",.35,.02,1,0,emit=.75); M("foamw","#ffffff",.5,.02,1,0,emit=.5); M("cst","#e7e0d2",.85,.08,.5,.2); M("cst2","#d3cab8",.88,.1,.5,.25); M("cst3","#f4efe4",.8,.05); M("cnv","#26406f",.5,.12,.5,.1,spec=.5); M("cnv2","#1a2d52",.5,.12,.5,.1,spec=.5)
M("cgold","#eabf58",.32,.08,.5,.05,metal=.12,spec=.8,emit=.16); M("cbrs","#c99a4a",.4,.12,.5,.08,metal=.1,spec=.6,emit=.08); M("cteal","#5f9c9f",.65,.16,.4,.4,"seam",.55); M("cteald","#467f86",.65,.16,.4,.4,"seam",.55); M("cirn","#3a4a5e",.5,.1,spec=.5); M("cwhi","#f3f2ec",.5,.05,spec=.4)
M("gls0","#a9dcee",.06,.16,.2,0,spec=1); M("gls1","#7fc0dd",.06,.2,.2,0,spec=1); M("gls2","#c8ecf5",.06,.14,.2,0,spec=1); M("glsw","#ffe0a0",.25,.1,.4,0,emit=.5); M("cblk","#5b6fa0",.92,.14,.7,.3,"course",1.3); M("cblk2","#46588a",.92,.14,.7,.3,"course",1.3); M("cviole","#6a5a9c",.7,.16,.5,.4,"course",1.6); M("cpool","#2c74c8",.06,.2,.5,.12,spec=1); M("cpool2","#4fa5e2",.06,.2,.5,.12,spec=1); M("cred2","#c4573f",.8,.1); M("cor","#e08a3c",.7,.1); M("cpk","#e9a3b4",.7,.1); M("smk","#e9ebee",.9,.05,1,0,emit=.1)
_done1=B.done
def _done2(s,name="o",hide=False):   # water goes in an object of its own: no ink around it and no shadow under it
    o=_done1(s,name,hide); j=getattr(s,"_j",None)
    if j is not None and j.f: q=_done1(j,"jets"); q.pass_index=1; q.visible_shadow=False
    return o
B.done=_done2
def J_(b):
    if not hasattr(b,"_j"): b._j=B(); b._j.at=b.at; b._j.rot=b.rot
    b._j.T=getattr(b,"T",None); return b._j
def jet(b,x,y,h,r=.15,z=.1):   # one jet straight up. x, y are plan numbers from the middle of b
    y=-y; b=J_(b); r*=1.15; tube(b,[(x,y,z),(x,y,z+h*.6),(x,y,z+h*.9),(x,y,z+h)],[r*.8,r,r*.85,r*.2],"jet",5,False); ball(b,x,y,z+h*.97,r*1.35,r*1.35,r*1.8,"jet",6,4)
    for a in np.arange(0,6.2,1.26): c,s=math.cos(a),math.sin(a); tube(b,[(x+r*c,y+r*s,z+h*.95),(x+(r*2+h*.05)*c,y+(r*2+h*.05)*s,z+h*.86),(x+(r*2.8+h*.09)*c,y+(r*2.8+h*.09)*s,z+h*.5)],[r*.45,r*.4,r*.1],"jet",3,False)
    b.cyl(r*2.2,z-.06,z,"foamw","foamw",cx=x,cy=y,n=9)
def arc(b,x0,y0,x1,y1,h,r=.12,z0=.3,z1=.1,n=9):   # a jet that jumps from one spot to another
    b=J_(b); r*=1.1
    tube(b,[(x0+(x1-x0)*t,-(y0+(y1-y0)*t),z0+(z1-z0)*t+4*h*t*(1-t)) for t in np.linspace(0,1,n)],[r*(.8+.5*t) for t in np.linspace(0,1,n)],"jet",5,False); b.cyl(r*2.5,z1-.03,z1+.03,"foamw","foamw",cx=x1,cy=-y1,n=8)
def curb(b,q,w=.8,h=.6,m="cst3",m2="cst2"): block(b,q.buffer(w).difference(q),0,h,m2,m)   # the stone edge of a pool
def bowl(b,x,y,r,z,h=.5,m="cst3"): y=-y; b.cyl(r*.35,z-h*1.6,z-h,m,m,cx=x,cy=y,n=18,r1=r*.5); b.cyl(r*.5,z-h,z,m,m,cx=x,cy=y,n=26,r1=r); b.cyl(r*.9,z-.02,z+.03,"cpool2","cpool2",cx=x,cy=y,n=26)
def spill(b,x,y,r0,z0,r1,z1,n=22):   # water running over the edge of a bowl
    b=J_(b); y=-y; [tube(b,[(x+r0*math.cos(a),y+r0*math.sin(a),z0),(x+(r0+(r1-r0)*.7)*math.cos(a),y+(r0+(r1-r0)*.7)*math.sin(a),z0-(z0-z1)*.35),(x+r1*math.cos(a),y+r1*math.sin(a),z1)],[.16,.14,.10],"jet",4,False) for a in np.linspace(0,6.2832,n,endpoint=False)]
def star3(b,x,y,z,r,th=.4,m="cgold",yaw=0,k=5,q=.42,flat=False):   # a five-pointed star standing up
    P_=[(r*(1 if i%2==0 else q)*math.sin(i*math.pi/k),r*(1 if i%2==0 else q)*math.cos(i*math.pi/k)) for i in range(2*k)]; T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move(x,y,z,yaw,0,90 if not flat else 0)
    b.prism(P_[::-1],-th/2,th/2,"cbrs",m); b.face([(p[0],p[1],-th/2) for p in P_],m); b.T=T0
def sphere_(b,x,y,z,r,m,ringm=None): ball(b,x,y,z,r,r,r,m,18,12); ring(b,x,y,z,r*1.55,r*.09,ringm,n=26,m=5) if ringm else None
def mlamp(x,y,z=0,h=4.6):   # a lamp like a moon in a ring
    b=B(x,y); b.cyl(.36,z,z+.6,"cirn","cbrs",n=8,r1=.2); b.cyl(.1,z+.6,z+h,"cirn",n=6); ball(b,0,0,z+h+.5,.46,.46,.46,"orb",10,7); ring(b,0,0,z+h+.5,.72,.07,"cgold",axis="y",n=16,m=4); b.done("mlamp"); solid.append(Point(x,y).buffer(.35))
def cbench(b,x,y,yaw,L=2.3,m="wood"):   # yaw 0 looks down the page
    T0=getattr(b,"T",None); b.T=move(x,-y,0,yaw); b.box(L,.62,.40,.52,m,m); b.box(L,.1,.6,1.05,m,m,cy=.32); [b.box(.14,.62,0,.42,"cirn","cirn",cx=s*(L/2-.3)) for s in (-1,1)]; b.T=T0
def domeroof(b,r,z,h,m0,m1,rib="cgold",n=24,k=6,cx=0,cy=0,every=2,tip=True):   # a dome in slices, with gold ribs
    P_=lambda i,j:(cx+r*math.cos(j/k*1.5)*math.cos(6.2832*i/n),cy+r*math.cos(j/k*1.5)*math.sin(6.2832*i/n),z+h*math.sin(j/k*1.5)/math.sin(1.5))
    for i in range(n):
        for j in range(k): b.face([P_(i,j),P_(i+1,j),P_(i+1,j+1),P_(i,j+1)],(m0,m1)[i%2],False)
        if i%every==0: tube(b,[tuple(Vector(P_(i,j))+Vector((0,0,.06))) for j in range(k+1)],max(.05,r*.012),rib,4,False)
    b.cyl(r*.1,z+h*.98,z+h*1.02+.1,rib,rib,cx=cx,cy=cy,n=12); (b.cyl(.09,z+h,z+h+r*.25+.5,rib,cx=cx,cy=cy,n=5),ball(b,cx,cy,z+h+r*.25+.6,.05*r+.12,.05*r+.12,.05*r+.12,rib,8,6)) if tip else None
def kiosk(x,y,r=3.2,c=("cteal","cteald"),seat_=True,h=3.4):   # a round shelter with a segmented dome
    b=B(x,y); b.cyl(r*1.04,0,.18,"cst2","cst3",n=24); [b.cyl(.13,.18,h,"cwhi",cx=r*.86*math.cos(a),cy=r*.86*math.sin(a),n=7) for a in np.arange(.26,6.3,.7854)]; ring(b,0,0,h,r*.92,.14,"cgold",n=28,m=5); domeroof(b,r*1.12,h,r*.62,*c,n=16,k=4,every=2)
    if seat_: b.cyl(r*.44,.18,.65,"cst3","wood",n=14); 
    b.done("kiosk"); solid.append(Point(x,y).buffer(r*1.05))
def parasol(b,x,y,c1="cnv",c2="cwhi",r=1.7,z=2.5):
    y=-y; b.cyl(.06,0,z+.5,"cwhi",cx=x,cy=y,n=5); [b.face([(x+r*math.cos(a),y+r*math.sin(a),z),(x+r*math.cos(a+.7854),y+r*math.sin(a+.7854),z),(x,y,z+.75)],c1 if i%2 else c2) for i,a in enumerate(np.arange(0,6.2,.7854))]; b.cyl(.55,.72,.8,"cst3","wood",cx=x,cy=y,n=12); [b.cyl(.24,0,.46,"cirn","wood",cx=x+1.05*math.cos(a),cy=y+1.05*math.sin(a),n=8) for a in (0.8,2.37,3.94,5.5)]
def arcade(b,x0,x1,y,z0,z1,n,m="cwhi",gl="gls1",gold=True,lit=.35):   # a row of tall glass bays between white posts, on a front at local y
    w=(x1-x0)/n
    for i in range(n):
        u=x0+w*(i+.5); g_="glsw" if CQ.random()<lit else gl; r_=w*.38; za=z1-r_-.35; b.face([(u-r_,y-.12,z0+.15),(u+r_,y-.12,z0+.15)]+[(u+r_*math.cos(a),y-.12,za+r_*math.sin(a)) for a in np.linspace(0,math.pi,9)],g_); tube(b,[(u-r_,y-.16,z0+.15)]+[(u-r_*math.cos(a),y-.16,za+r_*math.sin(a)) for a in np.linspace(0,math.pi,9)]+[(u+r_,y-.16,z0+.15)],.09,"cgold" if gold else m,4,False); [b.box(.07,.06,z0+.1,za+r_*.8,m,m,cx=u+q,cy=y-.15) for q in (-r_*.33,r_*.33)]
    [b.box(.34,.4,z0,z1,m,m,cx=x0+w*i,cy=y-.1) for i in range(n+1)]
def glassvault(b,w,d,z,h,cx=0,cy=0,n=14,bay=3.0,rib="cwhi",big="cgold",ends=True):   # a barrel roof of glass panes in white iron, ridge along x
    a=d/2; q=lambda i:(cy-a*math.cos(math.pi*i/n),z+h*math.sin(math.pi*i/n)); k=max(2,round(w/bay)); x0=cx-w/2
    for j in range(k):
        for i in range(n): (y0,z0),(y1,z1)=q(i),q(i+1); xa,xb=x0+w*j/k,x0+w*(j+1)/k; b.face([(xa,y0,z0),(xb,y0,z0),(xb,y1,z1),(xa,y1,z1)],CQ.choice(("gls0","gls0","gls1","gls2","gls2","glsw") if CQ.random()<.5 else ("gls0","gls1","gls2")))
    for j in range(k+1): tube(b,[(x0+w*j/k,*q(i)) for i in range(n+1)],.17 if j%4==0 else .09,big if j%4==0 else rib,4,False)
    for i in range(1,n): tube(b,[(x0,*q(i)),(x0+w,*q(i))],.12 if i==n//2 else .055,big if i==n//2 else rib,4,False)
    if ends:
        for s in (-1,1): p=[(x0 if s<0 else x0+w,*q(i)) for i in range(n+1)]; b.face(p if s>0 else p[::-1],"gls1"); [tube(b,[((x0 if s<0 else x0+w)+s*.08,cy,z),((x0 if s<0 else x0+w)+s*.08,*q(i))],.07,rib,4,False) for i in range(1,n,2)]
def signb(b,x,y,w,t,z,h,yaw=0,m="cnv",mat="orb",font="cinzel",k=1.7,rim="cgold",d=.12):   # a name board in plan numbers, centered, facing yaw
    q=B(x,y,yaw); q.box(w,.34,z,z+h*k,m,m); [q.box(w+.3,.44,v-.08,v+.08,rim,rim) for v in (z,z+h*k)]; q.done("sign"); a=math.radians(yaw); sgn(t,x+.3*math.sin(a),y+.3*math.cos(a),z+h*(k-1)*.5+h*.06,h,yaw,mat,font,d)
# ═════════ second version: softer water, and the style every building in the park now shares
def mist_(n_,col,fac,em):
    m=bpy.data.materials.new(n_); m.use_nodes=True; N=m.node_tree.nodes; K_=m.node_tree.links; N.clear(); o=N.new("ShaderNodeOutputMaterial"); mx=N.new("ShaderNodeMixShader"); t=N.new("ShaderNodeBsdfTransparent"); e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=lin(col); e.inputs[1].default_value=em
    ns=N.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=1.7; ns.inputs["Detail"].default_value=4; mr=N.new("ShaderNodeMapRange"); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.68; mr.inputs[3].default_value=fac*.35; mr.inputs[4].default_value=fac*1.45; K_.new(ns.outputs[0],mr.inputs[0]); K_.new(mr.outputs[0],mx.inputs[0]); K_.new(t.outputs[0],mx.inputs[1]); K_.new(e.outputs[0],mx.inputs[2]); K_.new(mx.outputs[0],o.inputs[0]); MATS[n_]=m
mist_("mist","#ffffff",.34,.95); mist_("mist2","#eaf6ff",.20,.95); mist_("spray","#ffffff",.6,1.0)
M("moonp","#f6ebc6",.5,.10,.6,.15,emit=.28); M("lime1","#eee4cf",.85,.07,.4,.12); M("lime2","#ddd0b6",.88,.09,.4,.15); M("trimw","#faf5ea",.75,.04); M("tealm","#2b7f8c",.5,.1,.5,.1); M("teald","#1f626f",.55,.1,.5,.1); M("rooft","#cdb591",.95,.12,.35,.35); M("rooft2","#bfa680",.95,.12,.35,.35); M("teals","#3f8f8d",.55,.14,.4,.45,"seam",.62); M("teals2","#347a7c",.55,.14,.4,.45,"seam",.62)
M("bdo0","#2557b8",.10,.18,.3,0,spec=1,emit=.10); M("bdo1","#1c4699",.10,.18,.3,0,spec=1,emit=.08); M("bdo2","#3f7fd6",.08,.16,.3,0,spec=1,emit=.12); M("bdo3","#8cc3ee",.06,.12,.3,0,spec=1,emit=.15); M("bgl0","#6fa9d6",.08,.16,.2,0,spec=1); M("bgl1","#5b96c9",.08,.16,.2,0,spec=1); M("bgl2","#8fc4e4",.08,.14,.2,0,spec=1); M("bsil","#a9bfd6",.35,.12,.4,.2,metal=.3,spec=.7); M("bsil2","#8ca7c4",.35,.12,.4,.2,metal=.3,spec=.7)
M("cgla","#f0dca6",.12,.10,.3,0,spec=.9,emit=.12); M("cgla2","#e6cb8c",.12,.10,.3,0,spec=.9,emit=.10); M("wing0","#9fdcef",.05,.16,.2,0,spec=1,emit=.10); M("wing1","#79c3df",.05,.18,.2,0,spec=1,emit=.06); M("grsT","#6cb944",1,.16,1.2,.6); M("umr","#b8433a",.8,.08); M("umr2","#a03830",.8,.08)
PQ=random.Random(77)
def plume(b,x,y,h,r=.5,z=.1):   # a real jet: strands of water thrown up that fan out and fall back, with spray in the air around them
    q=J_(b); y=-y; big_=h>4; n=int(5+h*2.2) if big_ else 7; ph=PQ.uniform(0,6)
    tube(q,[(x,y,z),(x,y,z+h*.55),(x,y,z+h*.9)],[r*.30,r*.34,r*.12],"jet",6,False)
    for i in range(n):
        a=ph+6.2832*i/n+PQ.uniform(-.2,.2); R_=r*PQ.uniform(1.5,3.1)*(1 if big_ else 1.15); ht=h*PQ.uniform(.74,1.03); c,s=math.cos(a),math.sin(a); T=(0,.18,.36,.52,.68,.84,1); P_=[(x+c*R_*t**1.25,y+s*R_*t**1.25,z+ht*4*t*(1-t)*(1.0)) for t in T]
        P_=[(x+c*R_*u,y+s*R_*u,z+ht*w) for u,w in ((0.02,0),(.10,.55),(.24,.88),(.42,1),(.62,.86),(.82,.52),(1,0))]; tube(q,P_,[r*.16,r*.17,r*.17,r*.16,r*.15,r*.12,r*.07],PQ.choice(("jet","spray","jet")),4,False)
    tube(q,[(x,y,z),(x,y,z+h*.3),(x,y,z+h*.62),(x,y,z+h*.86),(x,y,z+h*1.0)],[r*2.0,r*1.75,r*1.45,r*1.0,r*.3],"mist2",9,False); q.cyl(r*2.9,z-.04,z,"mist","mist",cx=x,cy=y,n=14)
def bow(b,x0,y0,x1,y1,h,r=.13,z0=.3,z1=.1,n=12):   # an arc of water: a clean start that breaks into drops on the way down
    q=J_(b); d=math.hypot(x1-x0,y1-y0) or 1; nx,ny=-(y1-y0)/d,(x1-x0)/d
    for k,(o,g_) in enumerate(((0,1.0),(.13,.94),(-.13,.97))): P_=[(x0+(x1-x0)*t*g_+nx*o*t*2.2,-(y0+(y1-y0)*t*g_+ny*o*t*2.2),z0+(z1-z0)*t+4*h*g_*t*(1-t)) for t in np.linspace(0,1,n)]; tube(q,P_,[r*(.62 if k==0 else .42)*(1-.45*t) for t in np.linspace(0,1,n)],"jet" if k==0 else "spray",4,False)
    P_=[(x0+(x1-x0)*t,-(y0+(y1-y0)*t),z0+(z1-z0)*t+4*h*t*(1-t)) for t in np.linspace(0,1,n)]; tube(q,P_[n//3:],[r*(1.0+2.2*t) for t in np.linspace(0,1,n-n//3)],"mist2",6,False)
    for _ in range(5): ball(q,x1+PQ.gauss(0,.32),-y1+PQ.gauss(0,.32),z1+.05,PQ.uniform(.12,.3),PQ.uniform(.12,.3),.08,PQ.choice(("spray","mist","jet")),6,3)
def ccw_(p): p=[tuple(v) for v in p]; A=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))); return p if A>0 else p[::-1]
def loc_(p): return [(x,-y) for x,y in p]    # plan outline to building numbers
def archbay(b,u,y,w,z0,z1,g_=None,mull="tealm",sur="trimw"):   # one tall arched window with teal bars
    g_=g_ or CQ.choice(("bgl1","bgl0","glsw","bgl2","glsw")); r_=w/2; za=z1-r_; A=np.linspace(0,math.pi,9); b.face([(u-r_,y-.10,z0),(u+r_,y-.10,z0)]+[(u+r_*math.cos(a),y-.10,za+r_*math.sin(a)) for a in A],g_)
    with Fine(b):
        tube(b,[(u+r_,y-.13,z0)]+[(u+r_*math.cos(a),y-.13,za+r_*math.sin(a)) for a in A]+[(u-r_,y-.13,z0)],.15,sur,4,False)
        [b.box(.11,.08,z0,za+r_*(.92 if abs(q)<.1 else .72),mull,mull,cx=u+q*r_,cy=y-.15) for q in ((-.36,.36) if w<3.2 else (-.5,0,.5))]; [b.box(w,.08,z,z+.11,mull,mull,cx=u,cy=y-.15) for z in (z0+(za-z0)*.42,za)]; b.box(w,.12,z0,z0+.5,mull,mull,cx=u,cy=y-.14)
_sg0=sgn
def sgn(*a,**kw): o=_sg0(*a,**kw); o.pass_index=1; return o   # light ink, so letters stay clean
def on(b,p,q):   # work on a wall from p to q (building numbers, outside on the right): local x along it, front at local y 0
    a=math.atan2(q[1]-p[1],q[0]-p[0]); T0=getattr(b,"T",None); b.T=(T0 if T0 is not None else Matrix.Identity(4))@move((p[0]+q[0])/2,(p[1]+q[1])/2,0,math.degrees(a)); return T0,math.dist(p,q)
def front_(b,p,z0,z1,bay=3.6,edges=None,g_=None,skip=()):   # arches, pilasters and a band along every side of an outline
    n=len(p)
    for i in range(n):
        u,v=p[i],p[(i+1)%n]; L=math.dist(u,v)
        if (edges is not None and i not in edges) or L<1.6: continue
        T0,L=on(b,u,v); k=max(1,round(L/bay)); w=L/k
        for j in range(k): x=-L/2+w*(j+.5); archbay(b,x,0,w*.66,z0+.35,z1-1.1,g_) if (i,j) not in skip else None
        with Fine(b): [(b.box(.5,.34,z0,z1-.7,"trimw","trimw",cx=-L/2+w*j,cy=-.12),b.box(.62,.44,z1-1.0,z1-.7,"tealm","tealm",cx=-L/2+w*j,cy=-.14)) for j in range(k+1)]; b.box(L,.26,z1-.75,z1-.45,"tealm","tealm",cy=-.12)
        b.T=T0
def mass(b,poly,H,z0=0,roof="rooft",wall="lime1",cor=1.0,front=True,edges=None,bay=3.6,par=.9):   # a whole block in the park's style, any outline in plan numbers
    p=ccw_(loc_(list(poly.exterior.coords)[:-1])); b.prism(p,z0,H-.4,wall,roof); b.prism(moff(p,.18),z0,z0+.7,"lime2","lime2")
    if front: front_(b,p,z0+.2,H-.6,bay,edges)
    with Fine(b): corn(b,p,H-.6,.6+par,cor,"trimw",.55)
    q=moff(p,cor+.05)
    for i in range(len(q)): u,v=q[i],q[(i+1)%len(q)]; tube(b,[(*u,H+.1),(*v,H+.1)],.13,"tealm",4,False)
    return p
def bdome(b,cx,cy,r,z,h,n=20,k=7,drum=1.6,gold="cgold",legs=True,top=True,pal=("bdo0","bdo1","bdo2","bdo3")):   # a deep blue glass dome held by gold ribs that reach past its edge
    b.cyl(r*1.05,z,z+drum,"lime1","trimw",cx=cx,cy=cy,n=n*2); ring(b,cx,cy,z+drum,r*1.05,.16,gold,n=n*2,m=5)
    for i in range(n): a=6.2832*(i+.5)/n; b.box(.01,.01,z,z,"trimw") if 0 else None
    z+=drum; P_=lambda i,j:(cx+r*math.cos(j/k*1.38)*math.cos(6.2832*i/n),cy+r*math.cos(j/k*1.38)*math.sin(6.2832*i/n),z+h*math.sin(j/k*1.38)/math.sin(1.38))
    for i in range(n):
        for j in range(k): b.face([P_(i,j),P_(i+1,j),P_(i+1,j+1),P_(i,j+1)],pal[3] if j>=k-1 else pal[2] if j==k-2 else pal[1] if (j<2 and i%2) else pal[(i+j)%2 if j<4 else 0],False)
        L=[P_(i,j) for j in range(k+1)]; out=lambda p,q:(cx+(p[0]-cx)*q,cy+(p[1]-cy)*q,p[2]); s0=([out((L[0][0],L[0][1],z-drum*.9),1.17),out((L[0][0],L[0][1],z+h*.10),1.11)] if legs else []); 
        with Fine(b): tube(b,s0+[tuple(Vector(out(p,1.012))+Vector((0,0,.10))) for p in L[(1 if legs else 0):]],max(.11,r*.021),gold,5,False)
        if i%1==0 and r>6:   # little arches of light between the ribs
            u=[(cx+r*1.004*math.cos(1.38*.16+0)*math.cos(6.2832*(i+.5+.30*math.cos(t))/n),cy+r*1.004*math.cos(1.38*.16)*math.sin(6.2832*(i+.5+.30*math.cos(t))/n),z+h*(.06+.26*math.sin(t))) for t in np.linspace(0,math.pi,7)]; tube(b,[tuple(Vector(q)*1.0) for q in u],.05,"cbrs",3,False)
    ring(b,cx,cy,z+h*math.sin((k-2)/k*1.38)/math.sin(1.38)+.1,r*math.cos((k-2)/k*1.38)*1.02,max(.1,r*.018),gold,n=n*2,m=5)
    if top: rt=r*math.cos(1.38)*1.15+.25; b.cyl(rt,z+h-.1,z+h+r*.10+.3,gold,"cbrs",cx=cx,cy=cy,n=12); b.dome(rt*1.02,z+h+r*.10+.3,rt*1.0,"cbrs",cx=cx,cy=cy,n=12,k=4); b.cyl(.09+r*.006,z+h+r*.10+rt,z+h+r*.32+rt,gold,cx=cx,cy=cy,n=5); ball(b,cx,cy,z+h+r*.34+rt,.14+r*.02,.14+r*.02,.14+r*.02,gold,8,6)
def octo(b,cx,cy,r,z0,z1,h,n=8,ph=.3927):   # an octagonal glass room with a silver-blue dome on top
    p=[(cx+r*math.cos(ph+6.2832*i/n),cy+r*math.sin(ph+6.2832*i/n)) for i in range(n)]; [b.cyl(.2,z0,z1,"trimw",cx=x,cy=y,n=7) for x,y in p]; q=moff(p,.7); m=[(cx+r*.5*math.cos(ph+6.2832*i/n),cy+r*.5*math.sin(ph+6.2832*i/n)) for i in range(n)]
    with Fine(b): corn(b,p,z1-.2,.5,.5,"trimw",.4)
    for i in range(n):
        j=(i+1)%n
        for t0,t1,m_ in ((0,.5,"bgl1"),(.5,1,"bgl0")): L=lambda a,c,t:(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t); b.face([(*L(q[i],m[i],t0),z1+.3+h*.42*t0),(*L(q[j],m[j],t0),z1+.3+h*.42*t0),(*L(q[j],m[j],t1),z1+.3+h*.42*t1),(*L(q[i],m[i],t1),z1+.3+h*.42*t1)],m_)
        with Fine(b): tube(b,[(*q[i],z1+.35),(*m[i],z1+.35+h*.42)],.11,"trimw",4,False); u=((q[i][0]+q[j][0])/2,(q[i][1]+q[j][1])/2); v=((m[i][0]+m[j][0])/2,(m[i][1]+m[j][1])/2); tube(b,[(*u,z1+.35),(*v,z1+.35+h*.42)],.06,"trimw",3,False)
    zt=z1+.3+h*.42; b.cyl(r*.5,zt,zt+.7,"trimw","trimw",cx=cx,cy=cy,n=n*3); domeroof(b,r*.5,zt+.7,h*.62,"bsil","bsil2","trimw",n=16,k=5,cx=cx,cy=cy,every=2)
def turret(b,x,y,z,r=2.0,h=4.6):   # a small eight-sided cream tower with a gold dome and a lantern
    P=lambda q:[(x+q*math.cos(.3927+.7854*i),y+q*math.sin(.3927+.7854*i)) for i in range(8)]; b.prism(P(r),z,z+h,"lime1","trimw"); b.prism(P(r*1.2),z+h,z+h+.5,"trimw","trimw"); [b.face([(x+(r*.93)*math.cos(a-.2),y+(r*.93)*math.sin(a-.2),z+h*.35),(x+(r*.93)*math.cos(a+.2),y+(r*.93)*math.sin(a+.2),z+h*.35),(x+(r*.93)*math.cos(a+.2),y+(r*.93)*math.sin(a+.2),z+h*.85),(x+(r*.93)*math.cos(a-.2),y+(r*.93)*math.sin(a-.2),z+h*.85)],"bdo2") for a in np.arange(0,6.2,.7854)]
    b.dome(r*.98,z+h+.5,r*.95,"cgold",cx=x,cy=y,n=16,k=5); b.cyl(r*.36,z+h+.4+r*.9,z+h+1.5+r*.9,"trimw","trimw",cx=x,cy=y,n=8); b.dome(r*.44,z+h+1.5+r*.9,r*.5,"cgold",cx=x,cy=y,n=10,k=3)
def skirt(b,poly,z,w=3.4,h=1.7,m="teals"):   # a seamed teal roof that runs around the edge of a block, inside its parapet
    for q in polys(poly):
        q=q.buffer(-.4).buffer(.4); i_=q.buffer(-w,join_style=2).simplify(.2); e=q.exterior; plate(b,q.segmentize(3).difference(i_),lambda x,y:z+h*min(1,e.distance(Point(x,y))/w),m)
        for r in polys(i_):
            c=list(r.exterior.coords)
            with Fine(b): tube(b,[(x,-y,z+h+.05) for x,y in c],.17,"trimw",5,False)
            for u,v in zip(c,c[1:]): b.face([(u[0],-u[1],z-.4),(v[0],-v[1],z-.4),(v[0],-v[1],z+h),(u[0],-u[1],z+h)],"trimw")
def glight(b,x,y,w,d,z,h=2.0):   # a long arched skylight, ridge along the longer side. building numbers
    if w>=d: glassvault(b,w,d,z+.7,h,x,y,n=8,bay=2.2,rib="trimw",big="tealm")
    b.box(w+.5,d+.5,z-.4,z+.7,"trimw","trimw",cx=x,cy=y)
def pylon(b,x,y,h=9,w=2.2,orb=.8):   # a square post with teal panels and a moon on top
    b.box(w*1.35,w*1.35,0,.9,"lime2","lime2",cx=x,cy=y); b.box(w,w,.9,h,"lime1","trimw",cx=x,cy=y); [b.box(w*.62,.08,1.6,h-1,"tealm","tealm",cx=x,cy=y+s*(w/2+.03)) for s in (-1,1)]; b.box(w*1.25,w*1.25,h,h+.4,"trimw","trimw",cx=x,cy=y); b.cyl(w*.42,h+.4,h+.8,"cgold","cgold",cx=x,cy=y,n=10); ball(b,x,y,h+.8+orb*.9,orb,orb,orb,"orb",12,8)
def marquee(b,x,y,r,z=4.0,col="tealm"):   # a round canopy over a door, bulbs along the edge. b's front is local -y
    A=np.linspace(math.pi,2*math.pi,17); p=[(x+r*math.cos(a),y+r*.8*math.sin(a)) for a in A]; b.prism(p,z,z+.75,col,"teals"); [ball(b,q[0],q[1]-.03,z+.18,.13,.13,.13,"starl",5,3) for q in p[1:-1]]; tube(b,[(q[0],q[1],z+.8) for q in p],.1,"cgold",4,False); [b.cyl(.16,0,z,"tealm",cx=x+r*.86*math.cos(a),cy=y+r*.7*math.sin(a),n=8) for a in (math.pi*1.14,math.pi*1.38,math.pi*1.62,math.pi*1.86)]
def rtable(b,x,y,c="umr"): parasol(b,x,y,c,"umr2" if c=="umr" else c,1.65,2.5)
def pavil(x,y,r=3.6,h=3.3,z=0,base=True):   # a round pavilion: teal disc roof with a small cupola
    b=B(x,y,0,z); b.cyl(r*.80,0,1.15 if base else .2,"lime1","trimw",n=28); b.cyl(r*.44,1.0 if base else .2,h,"lime2","trimw",n=16) if base else None; [b.cyl(.14,.2,h,"trimw",cx=r*.76*math.cos(a),cy=r*.76*math.sin(a),n=6) for a in np.arange(.39,6.3,.7854)]
    b.cyl(r*1.12,h,h+.32,"tealm","trimw",n=36); ring(b,0,0,h+.34,r*1.12,.12,"cgold",n=36,m=4); b.cyl(r*1.08,h+.3,h+1.15,"teals","teals",n=32,r1=r*.42); b.cyl(r*.40,h+1.1,h+1.9,"trimw","trimw",n=16); domeroof(b,r*.46,h+1.9,r*.36,"teals","teals2","cgold",n=16,k=4,every=4); b.done("pavil"); solid.append(Point(x,y).buffer(r*1.05))
