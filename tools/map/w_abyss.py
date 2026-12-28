# ═════════ Abyssal Point: a research station that runs on water. Hydro Protocol stands in the lagoon under a roof of stars, Pressure Point is half submarine and half spaceship
AQ=random.Random(41)
M("aw","#f3f6f8",.3,.04,.4,.08,spec=.7); M("awd","#cfd8df",.4,.06,.4,.12,spec=.6); M("agr","#8c9aa6",.45,.1,.5,.2,spec=.6,metal=.2); M("agd","#3b4a58",.5,.12,.5,.25,spec=.6); M("aglass","#1d5f86",.06,.2,.3,0,spec=1); M("aglow","#4fe0ff",.4,0,1,0,emit=1.5); M("aglow2","#1fa8e8",.4,0,1,0,emit=1.0); M("tankw","#3fc6ea",.08,.16,.45,.05,spec=1,emit=.32); M("tankl","#b9f3ff",.1,.05,1,0,emit=.8); M("hullm","#9aa8b2",.35,.1,.5,.2,"seam",.35,spec=.7,metal=.3); M("hulld","#5f707e",.4,.12,.5,.25,"seam",.5,spec=.6,metal=.3); M("wfall","#d8f6ff",.2,.06,.8,.1,emit=.35); M("orn","#ff9a3c",.4,.05,1,0,emit=.9)
# the roof of stars, painted once: blue and violet clouds, a red glow, thousands of stars
def galaxy(n=1400):
    r=np.random.RandomState(6); yy,xx=np.mgrid[0:n,0:n].astype(np.float32)/n
    def nz_(o,seed): q=np.random.RandomState(seed); a=np.zeros((n,n),np.float32); [a.__iadd__(cv2.resize(q.rand(2**k+2,2**k+2).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)/2**((k-2)*.8)) for k in range(2,2+o)]; a-=a.min(); return a/a.max()
    a,c,d=nz_(7,1),nz_(7,2),nz_(7,3); warp=xx*.9+yy*.7+(a-.5)*.55; band_=np.exp(-((warp-.78)/.19)**2); im=np.zeros((n,n,3),np.float32); im[:]=(.012,.016,.06); f=lambda m,col,p=1.6:im.__iadd__((np.clip(m,0,1)**p)[...,None]*np.array(col,np.float32))
    f(band_*c*1.35,(.10,.26,.95)); f(band_*d*1.2,(.42,.16,.85)); f(np.exp(-(((xx-.62)/.17)**2+((yy-.42)/.13)**2))*(.45+a),(1.0,.16,.30),1.3); f(np.exp(-(((xx-.62)/.05)**2+((yy-.42)/.04)**2)),(1.0,.65,.6),1.0); f(np.exp(-(((xx-.3)/.2)**2+((yy-.62)/.16)**2))*(.3+d),(.08,.55,.9),1.4); f(np.clip(a*c*2.2-.62,0,1),(.3,.45,1.0),1)
    st=np.zeros((n,n),np.float32); k=5200; ys,xs=r.randint(2,n-2,k),r.randint(2,n-2,k); st[ys,xs]=r.rand(k)**3*1.6+.25; big=np.zeros_like(st); m=r.rand(k)>.975; big[ys[m],xs[m]]=1; st=st*1.0+cv2.GaussianBlur(st,(0,0),1.0)*2.4+cv2.GaussianBlur(big,(0,0),2.2)*34+cv2.GaussianBlur(big,(0,0),6)*60; im+=np.clip(st,0,1.4)[...,None]*np.array((.92,.96,1.0),np.float32); cv2.imwrite("/tmp/galaxy.png",(np.clip(im,0,1)**.8*255).astype(np.uint8)[...,::-1])
if not os.path.exists("/tmp/galaxy.png"): galaxy()
_m=bpy.data.materials.new("galaxy"); _m.use_nodes=True; _N=_m.node_tree.nodes; _b=_N["Principled BSDF"]; _t=_N.new("ShaderNodeTexImage"); _t.image=bpy.data.images.load("/tmp/galaxy.png"); _m.node_tree.links.new(_t.outputs[0],_b.inputs["Base Color"]); _m.node_tree.links.new(_t.outputs[0],_b.inputs["Emission Color"]); _b.inputs["Emission Strength"].default_value=.75; _b.inputs["Roughness"].default_value=.25; MATS["galaxy"]=_m
hx,hy=HYD; EYE=.82   # it is wider than it is deep, like the deck around it
def E(b): b.v=[(x,y*EYE,z) for x,y,z in b.v]; return b
b=B(hx,hy); n=72; b.cyl(43.6,-2,1.0,"agd","agr",n=n); b.cyl(42.4,1.0,5.6,"aglass","awd",n=n); [b.cyl(43.2+o,z,z+h,m,m,n=n) for z,h,o,m in ((5.4,.9,.8,"aw"),(6.3,.35,.4,"aglow"),(6.6,1.5,.9,"aw"))]; b.cyl(42.0,8.1,11.4,"aglass","awd",n=n); [b.cyl(43.4+o,z,z+h,m,m,n=n) for z,h,o,m in ((11.2,1.1,1.2,"aw"),(12.3,.35,.7,"aglow"),(12.6,2.6,1.6,"aw"),(15.2,.5,1.0,"awd"))]
for k in range(n): a=k*6.28318/n; [b.box(.26,.26,z0,z1,"aw","aw",cx=42.7*math.cos(a),cy=42.7*math.sin(a)) for z0,z1 in ((1,5.6),(8,11.4))]
b.rim(b.circ(43.4,n),15.6,1.4,1.0,"aw"); ring(b,0,0,16.9,42.6,.42,"aglow",n=96,m=8); ring(b,0,0,16.3,41.2,.3,"aglow2",n=96,m=6); E(b); b.done("hydro")
me=bpy.data.meshes.new("roofstars"); n=96; Rg=41.4; vs=[(0,0,17.6)]+[(Rg*f*math.cos(6.28318*k/n),Rg*f*math.sin(6.28318*k/n)*EYE,17.6-1.5*f*f) for f in (.33,.66,1.0) for k in range(n)]; fs=[(0,1+k,1+(k+1)%n) for k in range(n)]+[(1+r_*n+k,1+(r_+1)*n+k,1+(r_+1)*n+(k+1)%n,1+r_*n+(k+1)%n) for r_ in (0,1) for k in range(n)]; me.from_pydata(vs,[],fs); uv=me.uv_layers.new(); [setattr(uv.data[l.index],"uv",(.5+me.vertices[l.vertex_index].co.x/(2*Rg),.5+me.vertices[l.vertex_index].co.y/(2*Rg*EYE))) for l in me.loops]; me.materials.append(MATS["galaxy"]); me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); o=bpy.data.objects.new("roofstars",me); o.location=(hx,-hy,0); bpy.context.scene.collection.objects.link(o); o.pass_index=1
M("pl1","#d9a25a",.7,.3,.5,.4,"course",.9,emit=.12); M("pl2","#6f8fd0",.6,.3,.6,.4,"course",1.3,emit=.12); M("pl3","#c9c2b6",.9,.4,.9,.9,emit=.08); M("sunp","#ffd77a",.4,.1,1,0,emit=1.3); M("plr","#e7d6b0",.6,.2,.6,.1)
b=B(hx,hy); b.fine=True; [ball(b,x,y,17.2,r,r,r*.86,m,26,16) for x,y,r,m in ((-19,11,4.6,"pl3"),(17,-13,3.3,"pl1"),(-25,-7,2.5,"sunp"),(-6,-19,1.9,"sunp"),(26,8,2.6,"pl2"),(4,19,1.7,"pl3"))]; k0=len(b.v); ring(b,17,-13,17.6,5.4,.0001,"plr"); b.fine=False; b.done("planets")
b=B(hx,hy); T_=move(17,-13,17.8,20,16,0); b.T=T_
for k in range(48): a0,a1=6.28318*k/48,6.28318*(k+1)/48; f=[(5.0*math.cos(a0),5.0*math.sin(a0),0),(6.7*math.cos(a0),6.7*math.sin(a0),0),(6.7*math.cos(a1),6.7*math.sin(a1),0),(5.0*math.cos(a1),5.0*math.sin(a1),0)]; b.face(f,"plr"); b.face(f[::-1],"plr")
b.T=None; o=b.done("saturn")
# white ribs that sweep from the roof down to the deck, like the ones inside
b=B(hx,hy)
for k in range(26):
    a=k*6.28318/26+.12; c,s=math.cos(a),math.sin(a)*EYE
    if any(q.buffer(2.2).contains(Point(hx+50*c,hy-50*s)) for q in BRG): continue
    P_=[(43.0,16.4),(45.2,15.6),(46.0,12.6),(45.6,8.6),(46.4,4.8),(48.8,2.0),(52.2,.5)]; P_=[(r,z) for r,z in P_]; q=smooth3([(r*c,r*s,z) for r,z in P_],5); tube(b,q,[.95-.5*i/(len(q)-1) for i in range(len(q))],"aw",8); q2=[(x+c*.55,y+s*.55,z+.25) for x,y,z in q]; b.fine=True; tube(b,q2,.13,"aglow",4,False); b.fine=False
b.done("ribs"); solid.append(ell(hx,hy,45,38))
# the entrance on the south side, at the end of the bridge
b=B(388.6+3.4,hy+37.2); b.box(17,7,0,7.4,"aw","awd",cy=3.4); vault(b,17,7,7.4,2.6,"awd","aw",cy=3.4,axis="y",n=14,over=.4); b.box(11,.3,.2,5.8,"aglass","aglass",cy=-.2); b.box(10.2,.34,.4,5.5,"tankl","tankl",cy=-.18); [b.box(.35,.6,.2,6.2,"aw","aw",cx=u,cy=-.35) for u in (-5.6,-1.9,1.9,5.6)]; b.box(13.6,.4,6.3,8.5,"agd","agd",cy=-.4); tube(b,[(-7.6*math.cos(t),-.6,7.2+3.4*math.sin(t)) for t in np.linspace(0,math.pi,17)],.2,"aglow",6,False); b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hentry"); letter("HYDRO PROTOCOL",392,-(hy+37.2)-.66,6.75,1.12,0,"tankl",d=.14); solid.append(sbox(383,hy+32,401,hy+39))
def railg(P_,z=0,h=1.15,m="aw",glow=True,step=2.4):   # glass rail with a line of light along the top
    l=LineString(P_); n=max(2,int(l.length/step)); q=[l.interpolate(k/n,normalized=True) for k in range(n+1)]; zz=z if callable(z) else (lambda t:z); b=B(); b.fine=True
    for k in range(n): p,r=q[k],q[k+1]; z0,z1=zz(k/n),zz((k+1)/n); f=[(p.x,-p.y,z0+.15),(r.x,-r.y,z1+.15),(r.x,-r.y,z1+h),(p.x,-p.y,z0+h)]; b.face(f,"glassb"); b.face(f[::-1],"glassb")
    tube(b,[(p.x,-p.y,zz(k/n)+h) for k,p in enumerate(q)],.1,m,5,False); [b.cyl(.09,zz(k/n),zz(k/n)+h,m,cx=p.x,cy=-p.y,n=5) for k,p in enumerate(q)]; b.done("railg")
gate_=U(BRG).buffer(1.6); 
for ell_,w_ in ((ell(*HYD,58.4,46.4),0),(ell(*HYD,50.6,40.6),1)):
    l=ell_.exterior.difference(U([gate_,sbox(381,hy+30,402,hy+50)]) if w_==0 else sbox(381,hy+30,402,hy+50)); [railg(list(z.coords)) for z in getattr(l,"geoms",[l]) if z.length>5]
b=B(); [(b.cyl(.7,-2.4,.0,"awd","aw",cx=hx+r_*math.cos(a),cy=-(hy+r_*.8*math.sin(a)),n=10)) for r_ in (57,) for a in np.arange(0,6.28,.2)]; block(b,hring.difference(hring.buffer(-.7)),-.5,.12,"aw","aw"); [block(b,q.difference(q.buffer(-.5)).intersection(LG.buffer(4)),-.5,.12,"aw","aw") for q in BRG]; b.done("deckedge")
for x0,y0,x1,y1 in [q.bounds for q in BRG]: [railg(p) for p in ((((x0,y0+.4),(x1,y0+.4)),((x0,y1-.4),(x1,y1-.4))) if x1-x0>y1-y0 else (((x0+.4,y0),(x0+.4,y1)),((x1-.4,y0),(x1-.4,y1))))]
# ── tanks: this land runs on water, so there are towers of it everywhere, tied together with glowing pipes
def tankt(x,y,r,h):
    b=B(x,y); b.cyl(r+.9,0,1.2,"agd","aw",n=26); b.cyl(r+.5,1.2,1.7,"aw","aw",n=26); ring(b,0,0,1.8,r+.35,.14,"aglow",n=30,m=5); b.cyl(r,1.7,h,"tankw","tankw",n=30); [b.cyl(r+.16,z,z+.5,"aw","aw",n=26) for z in np.linspace(1.7+(h-1.7)/3,h-(h-1.7)/3,2)]
    for a in (-1.95,-1.75): p=[((r+.05)*math.cos(q),(r+.05)*math.sin(q)) for q in (a,a+.1)]; b.face([(*p[0],2.2),(*p[1],2.2),(*p[1],h-.8),(*p[0],h-.8)],"tankl")   # light sliding down the glass
    for _ in range(26): a=AQ.uniform(-2.9,-.2); z=AQ.uniform(2.2,h-.9); s=AQ.uniform(.08,.26); ball(b,(r+.02)*math.cos(a),(r+.02)*math.sin(a),z,s,s,s,"tankl",6,4)
    [b.box(.4,.4,1.2,h+.4,"aw","aw",cx=(r+.3)*math.cos(a),cy=(r+.3)*math.sin(a)) for a in np.arange(.4,6.6,1.5708)]; b.cyl(r+.7,h,h+1.1,"aw","awd",n=28); ring(b,0,0,h+.4,r+.75,.15,"aglow",n=30,m=5); b.cyl(r*.62,h+1.1,h+1.7,"agd","aglow2",n=20); b.cyl(.2,h+1.7,h+3.6,"aw",cx=0,n=6); ball(b,0,0,h+3.7,.3,.3,.3,"orn",6,4); b.done("wtank"); solid.append(Point(x,y).buffer(r+1.4))
for t in TANKS: tankt(*t)
def flowpipe(p,q,z=2.6,r=.62):
    b=B(); a=(p[0],-p[1],z); c=(q[0],-q[1],z); tube(b,[a,c],r,"tankw",12); L=math.dist(p,q); [tube(b,[tuple(a[i]+(c[i]-a[i])*(t-.12)/L for i in range(3)),tuple(a[i]+(c[i]-a[i])*(t+.12)/L for i in range(3))],r+.18,"aw",12) for t in np.arange(1.4,L-1,2.4)]; [b.cyl(.18,0,z,"agr",cx=a[0]+(c[0]-a[0])*t/L,cy=a[1]+(c[1]-a[1])*t/L,n=6) for t in np.arange(3,L-1,6)]; b.done("flow"); solid.append(LineString([p,q]).buffer(1.2))
for p,q in TLINK: flowpipe(p,q)
# ── Pressure Point: Live from Abyssal Station
px_,py_,pw,pd=PRESS; b=B(px_,py_); L,Wd,Hh=pw/2,pd/2-2,13.5; nu,nv=56,18
def P_(i,j): u=6.28318*i/nu; v=j/nv*1.5708; r=max(0,math.cos(v))**.75; return (L*r*math.copysign(abs(math.cos(u))**.86,math.cos(u)),Wd*r*math.copysign(abs(math.sin(u))**.86,math.sin(u)),1.2+Hh*math.sin(v)**.92)
for j in range(nv):
    for i in range(nu): b.face([P_(i,j),P_(i+1,j),P_(i+1,j+1),P_(i,j+1)],"hulld" if j in (3,9) else "hullm",True)
b.v0=0; [tube(b,[(p[0]*1.006,p[1]*1.006,p[2]+.05) for p in (P_(i,j) for i in range(nu+1))],.2,"aglow",5,False) for j in (4,)]; [tube(b,[(p[0]*1.004,p[1]*1.004,p[2]+.05) for p in (P_(i,j) for j in range(nv))],.17,"hulld",5,False) for i in range(0,nu,4)]
b.prism([(L*1.03*math.cos(t),Wd*1.03*math.sin(t)) for t in np.linspace(0,6.283,57)[:-1]],0,1.3,"agd","agr")
for k in range(13):   # portholes along the side you see
    u=math.pi+.42+k*(math.pi-.84)/12
    if 5<=k<=7: continue
    i=u/6.28318*nu; p=P_(i,2.0); q=P_(i,2.6); r=.95; yaw=math.degrees(math.atan2(p[1],p[0]))+90; T0=move(p[0]*1.012,p[1]*1.012,p[2]+.6,yaw); b.T=T0; ring(b,0,0,0,r+.15,.26,"aw",axis="y",n=16,m=6); b.face([(r*math.cos(t),-.12,r*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]],"tankl"); b.T=None
b.box(13,6,0,8.4,"aw","awd",cy=-Wd+.6); vault(b,13,6,8.4,2.4,"awd","aw",cy=-Wd+.6,axis="y",n=12,over=.4); b.box(8.6,.3,.2,6.0,"aglow2","aglow2",cy=-Wd-2.5); b.box(7.6,.34,.2,5.6,"cavd","cavd",cy=-Wd-2.52); [b.box(.5,.7,.2,7.4,"agd","agd",cx=s*4.7,cy=-Wd-2.6) for s in (-1,1)]; b.box(12.4,.4,6.7,8.9,"agd","agd",cy=-Wd-2.7)
# conning tower, the big viewing dome, dish, and two fins at the stern
b.prism([(-6+6.6*math.copysign(abs(math.cos(t))**.8,math.cos(t)),3+3.6*math.sin(t)) for t in np.linspace(0,6.283,25)[:-1]],12,19.6,"hullm","hulld"); b.prism([(-6+6.9*math.copysign(abs(math.cos(t))**.8,math.cos(t)),3+3.9*math.sin(t)) for t in np.linspace(0,6.283,25)[:-1]],17.0,17.8,"aglow","aglow"); [b.cyl(.28,19.6,z,"agr",cx=-7+q*1.6,cy=3,n=7) for q,z in ((0,24),(1,26.4),(2,23))]; b.box(1.6,.5,26,26.6,"agr","aglass",cx=-5.4,cy=2.8)
b.cyl(6.4,12.6,14.2,"aw","aw",cx=14,cy=-1,n=28); b.dome(5.8,14.2,4.6,"aglass",cx=14,cy=-1,n=28,k=7); [tube(b,[(14+5.9*math.cos(t)*math.cos(a),-1+5.9*math.cos(t)*math.sin(a),14.2+4.7*math.sin(t)) for t in np.linspace(0,math.pi,15)],.14,"aw",5,False) for a in np.arange(0,3.1,.785)]
for s in (-1,1): f=[(L*.72,s*9,8),(L*1.16,s*15.5,13),(L*1.2,s*15.5,15),(L*.94,s*8.4,11.6)]; [b.face(q,"hulld") for q in (f,f[::-1])]; tube(b,[f[1],f[2]],.4,"aglow",6)
ring(b,L*1.02,0,6.4,5.2,.8,"aw",axis="x",n=28,m=8); ring(b,L*1.02+.5,0,6.4,5.2,.25,"aglow",axis="x",n=28,m=5); [b.face(f_,"agr") for k in range(5) for f_ in [[(L*1.02,.5*math.cos(k*1.2566),6.4+.5*math.sin(k*1.2566)),(L*1.02+.5,4.6*math.cos(k*1.2566-.22),6.4+4.6*math.sin(k*1.2566-.22)),(L*1.02-.3,4.6*math.cos(k*1.2566+.3),6.4+4.6*math.sin(k*1.2566+.3))]]]
b.names=["aw" if q=="trim" else q for q in b.names]; b.done("pressure"); letter("PRESSURE POINT",px_,-py_-Wd-2.98,7.2,1.02,0,"tankl",d=.14); solid.append(ell(px_,py_,pw/2+1,pd/2)); solid.append(sbox(px_-8,py_+pd/2-6,px_+8,py_+pd/2+3))
# the floating ball of water in front of it
b=B(276,96); b.cyl(4.6,0,.7,"aw","agd",n=30); ring(b,0,0,.75,4.3,.16,"aglow",n=30,m=5); ball(b,0,0,5.0,2.9,2.9,2.8,"tankw",26,16); [ball(b,2.2*math.cos(a)*q,2.2*math.sin(a)*q-1.6,5+z,.24,.24,.24,"tankl",6,4) for a,q,z in ((.3,.5,1.4),(1.4,.8,.2),(2.9,.6,-.8),(4,.7,.9),(5.2,.8,-.4))]; [tube(b,[(3.9*math.cos(a),3.9*math.sin(a),.6),(4.3*math.cos(a+.5),4.3*math.sin(a+.5),4.6),(2.6*math.cos(a+1.1),2.6*math.sin(a+1.1),8.6)],[.42,.3,.12],"aw",7) for a in np.arange(0,6.2,2.0944)]; b.done("waterball"); solid.append(Point(276,96).buffer(5))
# ── Station Nine Galley: a glass dome with a white shell folded over it, tables outside. Nebula Floats: a little saucer with a swirl on top
gx_,gy_=GAL; b=B(gx_,gy_); b.cyl(13.4,0,1.0,"agr","awd",n=40); b.cyl(12.4,1.0,4.4,"aglass","aw",n=40); [b.box(.24,.24,1,4.4,"aw","aw",cx=12.5*math.cos(a),cy=12.5*math.sin(a)) for a in np.arange(0,6.28,.262)]; b.cyl(13.0,4.4,5.1,"aw","aw",n=40); ring(b,0,0,5.0,13.0,.16,"aglow",n=48,m=5); b.dome(12.2,5.1,7.6,"aglass",n=40,k=9)
for k in range(10): a=k*.62832; tube(b,[(12.4*math.cos(t)*math.cos(a),12.4*math.cos(t)*math.sin(a),5.1+7.8*math.sin(t)) for t in np.linspace(0,1.5,11)],.17,"aw",5,False)
for j in range(8):   # the shell on the far side
    for i in range(16): a0,a1=.25+i*2.64/16,.25+(i+1)*2.64/16; t0,t1=j/8*1.35,(j+1)/8*1.35; f=lambda a,t:(13.2*math.cos(t)*math.cos(a),13.2*math.cos(t)*math.sin(a),5.2+8.6*math.sin(t)); b.face([f(a0,t0),f(a1,t0),f(a1,t1),f(a0,t1)],"aw" if (i//2)%2 else "awd",True)
b.box(6,2.4,0,4.2,"aw","aw",cy=-12.4); b.box(4.6,.3,.2,3.5,"tankl","tankl",cy=-13.7); b.box(17,.4,4.3,6.1,"agd","agd",cy=-13.2); b.done("galley"); letter("STATION NINE GALLEY",gx_,-gy_-13.5,4.72,.92,0,"tankl",d=.12); solid.append(Point(gx_,gy_).buffer(14))
b=B(*NEB); b.cyl(3.4,0,1.1,"aw","awd",n=24); b.cyl(2.6,1.1,3.2,"aglass","aw",n=20); b.cyl(5.2,3.2,3.9,"aw","aw",n=30,r1=4.4); ring(b,0,0,3.3,5.1,.15,"aglow",n=30,m=5); b.dome(4.3,3.9,1.0,"awd",n=28,k=3)
for j in range(9): t=j/8; ring(b,0,0,5.0+j*.52,1.55*(1-t)+.12,.44*(1-t*.6),("chb1","fl5","chb3")[j%3] if "chb1" in MATS else "pinkl",n=18,m=7)
b.done("nebula"); solid.append(Point(*NEB).buffer(4.6)); letter("NEBULA FLOATS",NEB[0],-NEB[1]-5.0,3.32,.46,0,"aglow2",d=.08) if False else None
# Abyssal Station Supply: a long pod with a glass nose, where the ride lets you out
x,y,w,d=SHOPA; b=B(x,y); b.box(w-1,d,0,5.0,"aw","awd"); vault(b,w,d,5.0,3.6,"aw","awd",axis="y",n=14,over=.3); [tube(b,[(-(w/2+.4)*math.cos(t),v,5.1+3.75*math.sin(t)) for t in np.linspace(0,math.pi,13)],.2,"agr",5,False) for v in np.linspace(-d/2,d/2,6)]; b.box(2.4,d*.8,8.5,8.9,"aglow","aglow"); b.box(w-3,.3,.3,4.4,"tankl","tankl",cy=-d/2-.1); [b.box(.3,.4,.2,4.8,"aw","aw",cx=u,cy=-d/2-.2) for u in np.linspace(-w/2+1.5,w/2-1.5,5)]; b.box(w-1,.4,4.5,6.1,"agd","agd",cy=-d/2-.3); [b.box(.2,3.2,1.0,4.0,"tankl","tankl",cx=-w/2+.4,cy=v) for v in (-8,-3,2,7)]; b.names=["aw" if q=="trim" else q for q in b.names]; b.done("supplya"); letter("ABYSSAL STATION SUPPLY",x,-y-d/2-.56,4.95,.66,0,"tankl",d=.1); solid.append(sbox(x-w/2-1,y-d/2-1,x+w/2+1,y+d/2+1.4))
# ── the research deck: Fathom the robot with two engineers, a sensor dish, and a little submarine tied up in the river
rx_,ry_=392,194; b=B(rx_,ry_); b.cyl(3.0,0,.5,"aw","agd",n=28); ring(b,0,0,.52,2.8,.12,"aglow",n=28,m=5); X=0; [b.cyl(.24,.5,1.7,"aw","agd",cx=s*.34,n=9) for s in (-1,1)]; [ball(b,s*.34,-.12,.62,.3,.42,.16,"agd",8,5) for s in (-1,1)]; b.cyl(.55,1.7,2.9,"aw","aw",n=12,r1=.72); ball(b,0,0,2.9,.74,.5,.3,"aw",12,7); [tube(b,[(s*.75,0,2.8),(s*1.05,-.1,2.1),(s*.95,-.5,1.6)],.16,"agd",7) for s in (-1,1)]; ball(b,0,0,3.65,.42,.4,.46,"aw",12,8); b.box(.6,.2,3.55,3.8,"aglow","aglow",cy=-.34); b.cyl(.24,2.1,2.5,"aglow","aglow",cx=0,cy=-.5,n=10)
[(b.cyl(.26,0,1.1,"orange",cx=u,cy=v,n=8),ball(b,u,v,1.45,.24,.24,.28,"peach",7,5),b.cyl(.28,1.55,1.75,"white",cx=u,cy=v,n=8)) for u,v in ((-3.9,-.6),(3.9,-.8))]; b.done("fathom"); solid.append(Point(rx_,ry_).buffer(4.4))
b=B(404,190); b.cyl(1.0,0,.6,"agd","aw",n=12); b.cyl(.35,.6,4.4,"aw",n=8); b.T=move(0,0,5.0,30,38); b.dome(2.6,0,-1.1,"aw",n=22,k=4); [tube(b,[(2.4*math.cos(a),2.4*math.sin(a),0),(0,0,2.0)],.07,"agr",4,False) for a in (0,2.1,4.2)]; ball(b,0,0,2.0,.25,.25,.25,"orn",6,4); b.T=None; b.done("dish"); solid.append(Point(404,190).buffer(2.6))
def sub(x,y,yaw,s=1.0):
    b=B(x,y,yaw,WL); b.T=move(0,0,.4,0,0,0,s); ball(b,0,0,0,5.4,1.9,1.7,"rafty" if "rafty" in MATS else "yellow",26,14); b.cyl(1.0,1.2,2.9,"rafty" if "rafty" in MATS else "yellow","agd",cx=-.4,n=14); ring(b,-.4,0,2.8,1.0,.12,"aw",n=14,m=5); [ball(b,u,-1.72,.3,.46,.2,.46,"aglass",9,6) for u in (-2.6,0,2.4)]; ball(b,4.6,0,.2,1.1,1.0,1.0,"aglass",12,8); ring(b,-5.4,0,0,1.0,.14,"agd",axis="x",n=14,m=5); b.T=None; b.done("sub")
sub(325,180,-52); sub(318,178,-52,.8) if False else None
# ── the bridge over the river, between the desert and Copper Harbor: steel arches with brass rails
def bigbridge(x0,y0,x1,y1,w,rise,arch):
    b=B(); L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux; n=int(L/1.4); zz=lambda t:.15+rise*max(0,math.sin(math.pi*t)); P=lambda t,s,z:(x0+ux*L*t+nx*s,-(y0+uy*L*t+ny*s),z)
    for i in range(n): a,c=i/n,(i+1)/n; b.face([P(a,-w/2,zz(a)),P(c,-w/2,zz(c)),P(c,w/2,zz(c)),P(a,w/2,zz(a))][::-1],"plkr" if i%2 else "timb2"); [b.face([P(a,s*w/2,zz(a)-.8),P(c,s*w/2,zz(c)-.8),P(c,s*w/2,zz(c)),P(a,s*w/2,zz(a))][::(1 if s<0 else -1)],"iron") for s in (-1,1)]
    zq=lambda t:zz(t)+arch*max(0,math.sin(math.pi*t))**.8+.1
    for s in (-1,1):
        o=s*(w/2+.35); tube(b,[P(t,o,zq(t)) for t in np.linspace(0,1,31)],.5,"ltc",8,False); tube(b,[P(t,o,zz(t)+1.2) for t in np.linspace(0,1,25)],.12,"brass",5,False); [stick(b,P(t,o,zz(t)-.4),P(t,o,zq(t)),.14,"ltl",5) for t in np.linspace(.06,.94,19)]; [b.cyl(.06,zz(t),zz(t)+1.2,"brass",cx=P(t,o,0)[0],cy=P(t,o,0)[1],n=4) for t in np.linspace(.02,.98,40)]
        for t in (0,1): p=P(t,o,0); b.box(2.2,2.2,-1.5,2.8,"bk3","stonew",cx=p[0],cy=p[1]); b.cyl(.22,2.8,4.2,"iron",cx=p[0],cy=p[1],n=6); ball(b,p[0],p[1],4.6,.48,.48,.55,"lamplit",9,6)
    b.done("bigbridge"); solid.append(LineString([(x0,y0),(x1,y1)]).buffer(w/2+1.6))
bigbridge(233,245,307,263.4,8.4,4.2,5.2)
# ── the water taxi dock out the back
b=B(); pier=U([sbox(337.5,-52,350.5,-24),sbox(312,-55,376,-48)]); block(b,pier,-.6,.35,"aw","awd"); [b.cyl(.5,-3,.0,"agr",cx=x,cy=-y,n=8) for x in range(314,377,6) for y in (-54,-49)]; b.done("pier"); railg([(337.9,-26),(337.9,-48.4),(313,-48.4)],.3); railg([(350.1,-26),(350.1,-48.4),(375.4,-48.4)],.3)
b=B(344,-47.4); [b.cyl(.24,.35,4.6,"aw",cx=u,cy=v,n=8) for u in (-15,-5,5,15) for v in (0,4.6)]; vault(b,33,6.4,4.5,1.5,"glassb","aw",cy=2.3,axis="x",n=10,over=.5); [tube(b,[(u,2.3-3.7*math.cos(t),4.6+1.6*math.sin(t)) for t in np.linspace(0,math.pi,11)],.16,"aw",5,False) for u in np.linspace(-16.4,16.4,8)]; b.names=["aw" if q=="trim" else q for q in b.names]; b.done("taxiroof")
[boat(*q) for q in ((324,-59.5,0,1.0,"white","teal"),(362,-59.5,180,1.0,"white","navy"),(300,-52,14,.8,"white","orange"))]; solid.append(pier)
# ── the landing pad, with a survey ship on it: it scoops up water from other planets and brings it home
x,y=PAD; b=B(x,y); [b.box(.9,.9,.1,.5,"orn","orn",cx=17.6*math.cos(a),cy=16*math.sin(a)) for a in np.arange(0,6.2,.5236)]; T0=move(0,1.0,3.4,24); b.T=T0
nu,nv=30,12; prof=[(-10.5,1.5,1.1),(-9.4,2.5,1.7),(-6,3.3,2.2),(-1,3.6,2.4),(4,3.1,2.1),(8,2.2,1.5),(11,1.1,.8),(12.6,.1,.1)]
for (x0_,w0,h0),(x1_,w1,h1) in zip(prof,prof[1:]):
    for i in range(nu): a0,a1=6.28318*i/nu,6.28318*(i+1)/nu; f=lambda X,w_,h_,q_:(X,w_*math.cos(q_),h_*math.sin(q_)*(1 if math.sin(q_)>0 else .7)); b.face([f(x0_,w0,h0,a0),f(x1_,w1,h1,a0),f(x1_,w1,h1,a1),f(x0_,w0,h0,a1)],"awd" if i%6==0 else "aw",True)
b.face([(-10.5,1.5*math.cos(q_),1.1*math.sin(q_)) for q_ in np.linspace(0,6.283,17)[:-1]],"agd"); ball(b,5.4,0,1.35,3.0,1.6,1.25,"aglass",18,10)
for s in (-1,1):
    w_=[(3.5,s*2.8,.1),(-3.0,s*10.6,.9),(-7.6,s*11.2,1.0),(-8.6,s*2.8,.1)]; [b.face(f,"aw") for f in (w_,w_[::-1])]; u_=[(p[0],p[1],p[2]-.45) for p in w_]; [b.face(f,"agr") for f in (u_,u_[::-1])]; [b.face(f,"awd") for k in range(4) for f in ([w_[k],w_[(k+1)%4],u_[(k+1)%4],u_[k]],[u_[k],u_[(k+1)%4],w_[(k+1)%4],w_[k]])]; tube(b,[(3.2,s*3.1,.3),(-3.0,s*10.5,1.15)],.16,"aglow",5); tube(b,[(-9.8,s*5.4,.5),(-3.2,s*5.4,.5)],[1.25,1.05],"agr",16); ring(b,-9.9,s*5.4,.5,1.0,.28,"aglow",axis="x",n=18,m=6); tube(b,[(-6.6,s*5.4,2.4),(-2.8,s*5.4,2.4)],.0+.85,"tankw",14); [tube(b,[(u,s*5.4,2.4),(u+.25,s*5.4,2.4)],1.0,"aw",14) for u in (-6.7,-4.8,-3.0)]
    f=[(-5.6,s*1.0,2.1),(-9.8,s*1.6,2.0),(-11.4,s*2.2,5.8),(-9.2,s*2.0,5.6)]; [b.face(z_,"orange") for z_ in (f,f[::-1])]
[stick(b,(u,v,-1.0),(u*1.12,v*1.3,-3.2),.22,"agr",6) for u,v in ((6.6,0),(-6.4,-2.6),(-6.4,2.6))]; [b.cyl(.6,-3.35,-3.1,"agd","agd",cx=u*1.12,cy=v*1.3,n=10) for u,v in ((6.6,0),(-6.4,-2.6),(-6.4,2.6))]; b.T=None; b.done("ship3"); solid.append(ell(*PAD,17,15))
# ── the water reactor: water falls through a tall white ring all day and lights the whole land
x,y=REACT; b=B(x,y); b.cyl(6.6,0,1.1,"aw","tankw",n=32); ring(b,0,0,1.15,6.4,.18,"aglow",n=36,m=5); ring(b,0,0,9.4,6.6,.95,"aw",axis="y",n=44,m=10); ring(b,0,-.75,9.4,6.6,.2,"aglow",axis="y",n=44,m=5); ring(b,0,0,9.4,5.3,.24,"agr",axis="y",n=36,m=6); b.box(4.4,.5,3.2,14.9,"wfall","wfall"); [b.box(.34,.6,3.2,14.7,"tankl","tankl",cx=u) for u in (-1.7,-.4,.9)]; [b.box(3.4,3.0,0,3.4,"aw","awd",cx=s*6.2) for s in (-1,1)]; [stick(b,(s*6.2,1.4,3.2),(s*3.4,3.8,0),.3,"agr",6) for s in (-1,1)]; b.done("reactor"); solid.append(Point(x,y).buffer(8.4))
# ── the labs: white pods on legs, joined into one long shape, with the restrooms at the end
x,y=LABS; b=B(x,y)
for k,(u,v,r) in enumerate(((-2,15,5.2),(-3.4,4.6,6.0),(-2.6,-6.4,5.4),(-1,-16,4.6))):
    b.cyl(r*.8,0,1.2,"agd","agr",cx=u,cy=v,n=24); b.cyl(r*.86,1.2,2.2,"awd","aw",cx=u,cy=v,n=28,r1=r); b.cyl(r,2.2,5.0,"aw","aw",cx=u,cy=v,n=30); b.cyl(r+.06,3.0,4.3,"aglass","aglass",cx=u,cy=v,n=30); b.dome(r,5.0,2.6,"aw" if k%2 else "awd",cx=u,cy=v,n=30,k=6); ring(b,u,v,5.0,r+.05,.14,"aglow",n=32,m=5); b.cyl(r*.36,7.2,7.9,"agr","aglow2" if k%2 else "tankl",cx=u,cy=v,n=18); b.box(2.0,1.2,.2,2.9,"tankl","tankl",cx=u+r*.86,cy=v-1.2) if k!=3 else b.box(2.4,.6,.2,2.9,"tankl","tankl",cx=u,cy=v-r+.1)
[tube(b,[a,c],1.7,"awd",14) for a,c in (((-2,13,3.4),(-3.4,6,3.4)),((-3.4,3,3.4),(-2.6,-5,3.4)),((-2.6,-8,3.4),(-1,-15,3.4)))]; b.cyl(.18,7.6,12,"agr",cx=-3.4,cy=4.6,n=6); ring(b,-3.4,4.6,11,1.1,.12,"aw",n=16,m=4); b.done("labs"); solid.append(sbox(x-10.4,y-21,x+3.6,y+21))
# seats and lights
b=B()
for x,y in [(x,y) for x,y in ((300,72),(252,84),(310,110),(360,196),(420,190),(470,186),(486,176),(436,30),(470,70),(330,40))]:
    if abyss.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid): b.cyl(1.5,0,.55,"aw","agd",cx=x,cy=-y,n=18); ring(b,x,-y,.2,1.5,.1,"aglow",n=18,m=4); b.cyl(.7,.55,1.0,"leaf2","leaf0",cx=x,cy=-y,n=9)
ALMP=[]
for z_ in polys(abyss.buffer(-1.0)):
    for l_ in [z_.exterior]+list(z_.interiors):
        for t in np.arange(4,l_.length,17):
            p=l_.interpolate(t)
            if any(q.contains(p) for q in solid) or any(math.dist(p.coords[0],q)<9 for q in ALMP) or U(BRG).buffer(1).contains(p): continue
            ALMP.append(p.coords[0]); b.cyl(.3,0,.5,"agd",cx=p.x,cy=-p.y,n=8); tube(b,[(p.x,-p.y,.4),(p.x,-p.y,3.6),(p.x+.5,-p.y,4.6),(p.x+1.3,-p.y,4.9)],[.13,.11,.1,.08],"aw",6); b.box(1.1,.3,4.75,4.9,"tankl","tankl",cx=p.x+1.4,cy=-p.y)
b.done("abits")
