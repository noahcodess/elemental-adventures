# ═════════ Abyssal Point: a research station that runs on water. Pressure Point plays in the round theater in the lagoon, under a roof of stars, and a glass-roofed shopping center curves around it. Hydro Protocol has its own big building on the edge of the park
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
b=B(388.6+3.4,hy+37.2); b.box(17,7,0,7.4,"aw","awd",cy=3.4); vault(b,17,7,7.4,2.6,"awd","aw",cy=3.4,axis="y",n=14,over=.4); b.box(11,.3,.2,5.8,"aglass","aglass",cy=-.2); b.box(10.2,.34,.4,5.5,"tankl","tankl",cy=-.18); [b.box(.35,.6,.2,6.2,"aw","aw",cx=u,cy=-.35) for u in (-5.6,-1.9,1.9,5.6)]; b.box(13.6,.4,6.3,8.5,"agd","agd",cy=-.4); tube(b,[(-7.6*math.cos(t),-.6,7.2+3.4*math.sin(t)) for t in np.linspace(0,math.pi,17)],.2,"aglow",6,False); b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hentry"); letter("PRESSURE POINT",392,-(hy+37.2)-.66,6.75,1.12,0,"tankl",d=.14); solid.append(sbox(383,hy+32,401,hy+39))
def railg(P_,z=0,h=1.15,m="aw",glow=True,step=2.4):   # glass rail with a line of light along the top
    l=LineString(P_); n=max(2,int(l.length/step)); q=[l.interpolate(k/n,normalized=True) for k in range(n+1)]; zz=z if callable(z) else (lambda t:z); b=B(); b.fine=True
    for k in range(n): p,r=q[k],q[k+1]; z0,z1=zz(k/n),zz((k+1)/n); f=[(p.x,-p.y,z0+.15),(r.x,-r.y,z1+.15),(r.x,-r.y,z1+h),(p.x,-p.y,z0+h)]; b.face(f,"glassb"); b.face(f[::-1],"glassb")
    tube(b,[(p.x,-p.y,zz(k/n)+h) for k,p in enumerate(q)],.1,m,5,False); [b.cyl(.09,zz(k/n),zz(k/n)+h,m,cx=p.x,cy=-p.y,n=5) for k,p in enumerate(q)]; b.done("railg")
gate_=U(BRG).buffer(1.6); 
for ell_,w_ in ((ell(*HYD,58.4,46.4),0),(ell(*HYD,50.6,40.6),1)):
    l=ell_.exterior.difference(U([gate_,sbox(381,hy+30,402,hy+50)]) if w_==0 else sbox(381,hy+30,402,hy+50)); [railg(list(z.coords)) for z in getattr(l,"geoms",[l]) if z.length>5]
b=B(); [(b.cyl(.7,-2.4,.0,"awd","aw",cx=hx+r_*math.cos(a),cy=-(hy+r_*.8*math.sin(a)),n=10)) for r_ in (57,) for a in np.arange(0,6.28,.2)]; block(b,hring.difference(hring.buffer(-.7)),-.5,.12,"aw","aw"); [block(b,q.difference(q.buffer(-.5)).intersection(LG.buffer(4)),-.5,.12,"aw","aw") for q in BRG]; b.done("deckedge")
for x0,y0,x1,y1 in [q.bounds for q in BRG]: [railg(p) for p in ((((x0,y0+.4),(x1,y0+.4)),((x0,y1-.4),(x1,y1-.4))) if x1-x0>y1-y0 else (((x0+.4,y0),(x0+.4,y1)),((x1-.4,y0),(x1-.4,y1))))]
# ── Hydro Protocol: Mission Recovery. A full size show building on the edge of the park. Water runs down the middle of its roof and falls over the front door
hx1,hy1,hd,hw=HYDRO; b=B(hx1,hy1,90); sq=lambda a_,c_,m_=72,e_=.42:[(a_*math.copysign(abs(math.cos(t_))**e_,math.cos(t_)),c_*math.copysign(abs(math.sin(t_))**e_,math.sin(t_))) for t_ in np.linspace(0,6.28319,m_+1)[:-1]]
b.prism(sq(hw/2,hd/2),0,1.4,"agd","agd"); b.prism(sq(hw/2-.8,hd/2-.8),1.4,10.6,"awd","agr"); b.prism(sq(hw/2+.2,hd/2+.2),9.6,10.9,"aw","aw"); b.prism(sq(hw/2-.5,hd/2-.5),10.9,11.15,"aglow","agr"); b.prism(sq(hw/2-11,hd/2-10),11,15.2,"aw","awd"); b.prism(sq(hw/2-10.6,hd/2-9.6),14.4,15.5,"aw","aw"); b.prism(sq(hw/2-11.6,hd/2-10.6),15.5,15.7,"aglow","awd")
for k in range(72):   # tall fins all along the wall
    p=sq(hw/2-.5,hd/2-.5)[k]; b.box(.7,.7,1.2,9.8,"aw","aw",cx=p[0],cy=p[1]) if k%2==0 else None
for s in (-1,1):
    for u in (17,30): b.box(.35,hd-27,15.7,15.95,"agr","agr",cx=s*u); 
    for v in np.linspace(-hd/2+15,hd/2-15,7): b.box(hw/2-22,.3,15.7,15.92,"agr","agr",cx=s*(hw/4+.6),cy=v)
    for u,v,w_,d_ in ((23.5,-14,9,7),(23.5,4,9,7),(23.5,20,9,5)): b.box(w_,d_,15.7,16.9,"aw","aw",cx=s*u,cy=v); b.box(w_-1.4,d_-1.4,16.9,17.05,"aglass","aglass",cx=s*u,cy=v); [b.box(.2,d_-1.4,17.0,17.15,"aw","aw",cx=s*u+q) for q in (-2.4,0,2.4)] if False else [b.box(.22,d_-1.4,17.02,17.2,"aw","aw",cx=s*u+q,cy=v) for q in (-2.4,0,2.4)]
    for v in np.linspace(-26,26,6): b.box(3.6,4.4,11.15,12.8,"agr","agd",cx=s*(hw/2-5.4),cy=v); b.cyl(1.2,12.8,13.0,"agd","blk",cx=s*(hw/2-5.4),cy=v,n=14)
b.box(11.4,hd-16,15.6,17.0,"aw","aw",cy=-4); b.box(9.6,hd-15,16.2,17.06,"tankw","tankw",cy=-4.6)   # the river down the roof
for k in range(34): u=AQ.uniform(-4.2,4.2); v=AQ.uniform(-36,28); b.box(.18,AQ.uniform(1.2,3.6),17.06,17.12,"tankl","tankl",cx=u,cy=v)
[tube(b,[(-6.6*math.cos(t),v,16.4+3.6*math.sin(t)) for t in np.linspace(0,math.pi,13)],.34,"aw",7,False) for v in np.linspace(-30,26,8)]; b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hydrobldg"); solid.append(sbox(hx1-hd/2-1,hy1-hw/2-1,hx1+hd/2+1,hy1+hw/2+1))
# the odd-shaped part in between: the roof river runs across it and bends toward the front doors
b=B(); block(b,QHALL,0,1.2,"agd","agd"); block(b,QHALL.buffer(-.5),1.2,10.2,"awd","agr"); block(b,QHALL.buffer(.35),9.3,10.7,"aw","aw"); block(b,QHALL.buffer(-.2),10.7,10.95,"aglow","agr"); q5=QHALL.buffer(-6.5,join_style=2); block(b,q5,10.9,13.4,"aw","awd"); block(b,q5.buffer(.3,join_style=2),12.7,13.7,"aw","aw"); block(b,q5.buffer(-.7,join_style=2),13.7,13.85,"aglow","awd"); q6=QHALL.exterior
for t in np.arange(1.2,q6.length,2.6): p=q6.interpolate(t); b.box(.6,.6,1.0,9.6,"aw","aw",cx=p.x,cy=-p.y)
for t in np.arange(6,q6.length,9.5):   # seams in the roof, running in from every edge
    p=q6.interpolate(t); n_=nearest_points(q5.exterior,p)[0]; stick(b,(p.x,-p.y,11.0),(n_.x,-n_.y,11.0),.16,"aw",4)
for x_,y_ in ((180,26),(188,75),(202,79),(219,48),(177,64),(192,63.5)):
    if q5.buffer(-3.2).contains(Point(x_,y_)) and QRIV.distance(Point(x_,y_))>7.6: b.box(6,4.4,13.8,14.7,"aw","aw",cx=x_,cy=-y_); b.box(5.2,3.6,14.7,14.85,"aglass","aglass",cx=x_,cy=-y_); [b.box(.18,3.6,14.8,14.95,"aw","aw",cx=x_+q,cy=-y_) for q in (-1.3,0,1.3)]
    elif QHALL.buffer(-2.6).contains(Point(x_,y_)) and QRIV.distance(Point(x_,y_))>7.6: b.box(3.4,3.0,10.9,12.4,"agr","agd",cx=x_,cy=-y_); b.cyl(1.0,12.4,12.6,"agd","blk",cx=x_,cy=-y_,n=12)
block(b,QRIV.buffer(5.7,cap_style=2),12.6,17.0,"aw","aw"); block(b,QRIV.buffer(4.8,cap_style=2),16.2,17.06,"tankw","tankw")
for k in range(46): t=AQ.uniform(1,QRIV.length-2); o=AQ.uniform(-4.2,4.2); a_,c_=QRIV.interpolate(t),QRIV.interpolate(t+AQ.uniform(1.0,2.6)); d_=math.hypot(c_.x-a_.x,c_.y-a_.y) or 1; nx,ny=-(c_.y-a_.y)/d_*o,(c_.x-a_.x)/d_*o; stick(b,(a_.x+nx,-(a_.y+ny),17.1),(c_.x+nx,-(c_.y+ny),17.1),.08,"tankl",4)
for t in np.arange(24,QRIV.length-3,8.6): a_,c_=QRIV.interpolate(t),QRIV.interpolate(t+.5); d_=math.hypot(c_.x-a_.x,c_.y-a_.y); nx,ny=-(c_.y-a_.y)/d_,(c_.x-a_.x)/d_; tube(b,[(a_.x-nx*6.6*math.cos(q),-(a_.y-ny*6.6*math.cos(q)),16.4+3.6*math.sin(q)) for q in np.linspace(0,math.pi,13)],.34,"aw",7,False)
b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hydroline"); solid.append(QHALL.buffer(1))
# the front: a curved glass hall turned toward the plaza, a white wing that sweeps out over it, and the waterfall over the doors
gx1,gy1,gyw=LOBBY; ga=math.radians(gyw); GL=lambda u,v:(gx1+u*math.cos(ga)-v*math.sin(ga),gy1-u*math.sin(ga)-v*math.cos(ga)); b=B(gx1,gy1,gyw); LW=60; dep=lambda u:15.5-9.0*(abs(u)/(LW/2))**2.2   # how far the hall comes forward
us=np.linspace(-LW/2,LW/2,33); fr=[(u,-(dep(u)-11)) for u in us]
b.prism([(u,v) for u,v in fr]+[(LW/2,12),(-LW/2,12)],0,1.0,"agd","agd"); b.prism([(u*.985,v+.3) for u,v in fr]+[(LW/2-.5,12),(-LW/2+.5,12)],1.0,11.6,"aglass","awd")
for (u0,v0),(u1,v1) in zip(fr,fr[1:]): b.face([(u0,v0+.22,1.2),(u1,v1+.22,1.2),(u1,v1+.22,6.0),(u0,v0+.22,6.0)],"tankl") if abs(u0+u1)/2<22 and int((u0+LW)/2)%3 else None
for k,(u,v) in enumerate(fr): b.box(.34,.5,.8,11.8,"aw","aw",cx=u,cy=v)
top=[(u*1.09,v-4.6*(1-(abs(u)/(LW/2))**2)-1.4) for u,v in fr]; b.prism(top+[(LW/2+2.4,13),(-LW/2-2.4,13)],11.6,12.7,"aw","aw"); b.prism([(u*.965,v+1.5) for u,v in top]+[(LW/2+.6,12),(-LW/2-.6,12)],12.7,13.5,"awd","awd"); tube(b,[(u,v-.05,12.1) for u,v in top],.3,"aglow",7); tube(b,[(u*.965,v+1.4,13.5) for u,v in top],.2,"aglow",6)
for s in (-1,1):   # two swept fins hold the wing up
    for q in (17.5,24.5): u=s*q; v=-(dep(q)-11); tube(b,[(u*1.12,v-6.2,0),(u*1.06,v-5.0,5.0),(u,v-2.6,10.0),(u*.9,v+2.4,14.2),(u*.78,v+9,16.0)],[1.15,.95,.8,.65,.4],"aw",10); tube(b,[(u*1.12,v-7.2,.6),(u*1.06,v-5.95,5.0),(u,v-3.4,10.0)],.15,"aglow",5)
b.box(12.4,10,12.6,16.6,"aw","aw",cy=5); b.box(9.6,24,16.0,17.06,"tankw","tankw",cy=7.1); vt=-(dep(0)-11)-6.0
for i in range(12): a0,a1=i/12,(i+1)/12; P=lambda q:(-4.8*q-1.2*q,17.06-16.4*q**1.9) if False else (vt+.4-1.4*math.sin(q*1.57),17.0-16.3*q**1.7); y0,z0=P(a0); y1,z1=P(a1); [b.face([(u0,y1,z1),(u1,y1,z1),(u1,y0,z0),(u0,y0,z0)],("wfall","tankl","tankw","wfall","tankl")[(k*3+(i//4 if k%4==1 else 0))%5]) for k,(u0,u1) in enumerate(zip(np.linspace(-4.8,4.8,10),np.linspace(-4.8,4.8,10)[1:]))]
b.box(9.6,8,16.6,17.04,"tankw","tankw",cy=vt+4.2); [b.box(.8,8.6,16.0,17.6,"aw","aw",cx=s*5.2,cy=vt+4.0) for s in (-1,1)]
for s in (-1,1): b.box(8.4,.34,.2,5.6,"cavd","cavd",cx=s*11.4,cy=vt+5.9); b.box(7.6,.4,.3,5.2,"aglow2","aglow2",cx=s*11.4,cy=vt+5.8); b.box(9.4,.8,5.4,6.2,"aw","aw",cx=s*11.4,cy=vt+5.6)
b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hydrofront"); b=B(gx1,gy1,gyw); [b.box(24.6,.5,13.3,16.9,"agd","agd",cx=s*18.6,cy=vt+3.0) or b.box(24.9,.4,13.1,13.35,"aglow","aglow",cx=s*18.6,cy=vt+2.95) for s in (-1,1)]; b.done("hsign")
for t_,s_,h_,z_,m_ in (("HYDRO PROTOCOL",-1,2.1,14.0,"tankl"),("MISSION RECOVERY",1,1.75,14.15,"orn")): p_=GL(s_*18.6,vt+2.7); letter(t_,p_[0],-p_[1],z_,h_,ga,m_,d=.2)
HFR=PC([GL(u,v) for u,v in ((-LW/2-3,2),(-16,-12),(16,-12),(LW/2+3,2),(LW/2+3,13),(-LW/2-3,13))]); solid.append(HFR); print("hydro front",[round(v,1) for v in GL(0,vt)])
# ── Pressure Point's floating ball of water, in the middle of the plaza
b=B(254,97); b.cyl(4.2,-.2,.7,"aw","agd",n=30); ring(b,0,0,.75,3.9,.16,"aglow",n=30,m=5); ball(b,0,0,4.4,2.5,2.5,2.4,"tankw",26,16); [ball(b,1.9*math.cos(a)*q,1.9*math.sin(a)*q-1.4,4.4+z,.22,.22,.22,"tankl",6,4) for a,q,z in ((.3,.5,1.2),(1.4,.8,.2),(2.9,.6,-.8),(4,.7,.8),(5.2,.8,-.4))]; [tube(b,[(3.6*math.cos(a),3.6*math.sin(a),.6),(3.9*math.cos(a+.5),3.9*math.sin(a+.5),4.2),(2.4*math.cos(a+1.1),2.4*math.sin(a+1.1),7.4)],[.42,.3,.12],"aw",7) for a in np.arange(0,6.2,2.0944)]; b.done("waterball"); solid.append(Point(254,97).buffer(4.6))
# ── the walkways of light: white ribs, a glass roof, and a line of light that runs the whole way
def lightwalk(L_,w=8.8,h=5.0,step=3.6,side=0):
    n=max(2,int(L_.length/1.2)); q=[L_.interpolate(k/n,normalized=True) for k in range(n+1)]; fr=[]
    for k,p in enumerate(q): a,c=q[max(0,k-1)],q[min(n,k+1)]; d=math.hypot(c.x-a.x,c.y-a.y); fr.append((p.x,-p.y,-( -(c.y-a.y))/d,(c.x-a.x)/d))
    m=14; pt=lambda k,t,o=0,dz=0:(fr[k][0]+fr[k][2]*(w/2+o)*math.cos(t),fr[k][1]+fr[k][3]*(w/2+o)*math.cos(t),max(0,(h+o)*math.sin(t)**.72)+dz); b=B()
    for k in range(n):
        for j in range(2,m-2):
            t0,t1=math.pi*j/m,math.pi*(j+1)/m; f=[pt(k,t0),pt(k+1,t0),pt(k+1,t1),pt(k,t1)]; mt="aw" if j in (m//2-1,m//2) else "glassb"; b.face(f,mt); b.face(f[::-1],mt)
    e=max(1,round(step/1.2))
    for k in range(0,n+1,e): tube(b,[pt(k,t,.12) for t in np.linspace(0,math.pi,15)],[.42-.2*math.sin(t) for t in np.linspace(0,math.pi,15)],"aw",7)
    for t in (math.pi*.5,): tube(b,[pt(k,t,.1,.22) for k in range(n+1)],.24,"aglow",5)
    for t in (math.pi*2/m,math.pi*(m-2)/m): tube(b,[pt(k,t,.1) for k in range(n+1)],.2,"aw",6); tube(b,[pt(k,t,.32,-.1) for k in range(n+1)],.1,"aglow",4)
    b.done("lightwalk")
# ── the shopping center. The shops stand on the outside of the curve; the glass starts at the ground by the water, climbs over the walkway and ends on top of the shops
M("gclr","#a6e3f5",.35,0,.5,0,spec=.35); 
def clear_(m,tint,glow,k):   # clean see-through glass: a tint and a little glow, with no grain
    t=MATS[m].node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputMaterial"); a=t.nodes.new("ShaderNodeAddShader"); q=t.nodes.new("ShaderNodeBsdfTransparent"); q.inputs[0].default_value=(*tint,1); g=t.nodes.new("ShaderNodeEmission"); g.inputs[0].default_value=(*glow,1); g.inputs[1].default_value=k; t.links.new(q.outputs[0],a.inputs[0]); t.links.new(g.outputs[0],a.inputs[1]); t.links.new(a.outputs[0],o.inputs[0])
clear_("gclr",(.50,.80,.90),(.20,.62,.85),.16)
for n_,c_ in dict(neb1="#6d28d9",neb2="#8b45e8",neb3="#b48cff",nebp="#e85fc4",nebb="#4c6fff",nebd="#3b1580").items(): M(n_,c_,.42,.10,.5,.12,spec=.6)
M("nebg","#ff7ae0",.4,0,1,0,emit=1.2); M("nebv","#b07cff",.4,0,1,0,emit=1.0); M("cupc","#d9c8ff",.08,.05,.5,0,spec=1); _g=MATS["cupc"].node_tree.nodes["Principled BSDF"]; _g.inputs["Alpha"].default_value=.32
nG=132; _q=[GALL.interpolate(k/nG,normalized=True) for k in range(nG+1)]; GFR=[]
for k,p in enumerate(_q): a,c=_q[max(0,k-2)],_q[min(nG,k+2)]; d_=math.hypot(c.x-a.x,c.y-a.y); nx,ny=(c.y-a.y)/d_,-(c.x-a.x)/d_; s_=1 if (p.x-388)*nx+(p.y-107.5)*ny>0 else -1; GFR.append((p.x,p.y,nx*s_,ny*s_))
gp=lambda f,o:(lambda q:(q[0]+q[2]*o,q[1]+q[3]*o))(GFR[int(round(max(0,min(1,f))*nG))]); gw3=lambda f,o,z:(lambda q:(q[0],-q[1],z))(gp(f,o)); band_=lambda f0,f1,o0,o1:PC([gp(f,o0) for f in np.linspace(f0,f1,18)]+[gp(f,o1) for f in np.linspace(f1,f0,18)]).buffer(0)
MALL=[("DEEPWEAR",.17,"aglow2","fin",8.3,1.05),("MEET FATHOM",.21,"orn","lens",8.7,1.2),("STATION NINE GALLEY",.26,"tankl","dome",9.4,1.05),("",.18,"tankl","barrel",8.5,.95),("STARLIGHT AND SALT",.18,"nebg","fin",8.3,.85)]; f0=0; MPOS={}
for nm,wf,col_,kd,H_,lh in MALL:
    f1=f0+wf; e=.004; q=band_(f0+e,f1-e,6.2,19.6); b=B(); block(b,q,0,1.0,"agd","agd"); block(b,q.buffer(-.15),1.0,H_,"awd","agr"); block(b,q.buffer(.25),H_-.9,H_+.3,"aw","aw"); block(b,q.buffer(-.5),H_+.3,H_+.5,"aglow","agr"); block(b,q.buffer(-1.6),H_+.4,H_+.95,"awd","awd"); fm=(f0+f1)/2; cx,cy=gp(fm,13.2); inx,iny=-GFR[int(fm*nG)][2],-GFR[int(fm*nG)][3]; yw=math.degrees(math.atan2(inx,iny)); T0=move(cx,-cy,H_+.9,yw); wm=GALL.length*wf*1.1
    n_=max(3,int(wm/3.4))   # lit shop windows behind the glass
    for i in range(n_): u0,u1=f0+e+(wf-2*e)*(i+.12)/n_,f0+e+(wf-2*e)*(i+.88)/n_; f=[gw3(u0,6.05,.3),gw3(u1,6.05,.3),gw3(u1,6.05,4.9),gw3(u0,6.05,4.9)]; m_=col_ if i%2==0 else "tankl"; b.face(f,m_); b.face(f[::-1],m_)
    f=[gw3(u,5.95,z) for u,z in ((f0+.01,5.2),(f1-.01,5.2),(f1-.01,5.6),(f0+.01,5.6))]; b.face(f,col_); b.face(f[::-1],col_); b.T=T0
    if kd=="dome":
        b.cyl(5.9,0,.8,"aw","aw",n=40); b.dome(5.5,.8,3.6,"aglass",n=36,k=8); [tube(b,[(5.6*math.cos(t)*math.cos(a),5.6*math.cos(t)*math.sin(a),.8+3.75*math.sin(t)) for t in np.linspace(0,1.5,9)],.13,"aw",5,False) for a in np.arange(0,6.28,.62832)]; ring(b,0,0,.85,5.8,.14,"aglow",n=44,m=5); [(b.cyl(1.7,0,.9,"aw","aglass",cx=s*9.2,cy=.6,n=22),ring(b,s*9.2,.6,.95,1.7,.1,"aglow",n=22,m=4)) for s in (-1,1)]
    elif kd=="lens": [(b.cyl(r_,0,.7,"aw","aw",cx=u,cy=v,n=34),b.dome(r_-.5,.7,r_*.26,"aglass",cx=u,cy=v,n=30,k=5),ring(b,u,v,.75,r_-.15,.13,"orn",n=34,m=5)) for u,v,r_ in ((0,0,4.6),(-7.0,.8,2.3),(7.0,.8,2.3))]
    elif kd=="barrel": b.box(wm-4.4,7.6,0,.5,"aw","aw"); vault(b,wm-4.8,7.0,.5,2.9,"aglass","aw",axis="x",n=14,over=0); [tube(b,[(u,-3.6*math.cos(t),.5+3.0*math.sin(t)) for t in np.linspace(0,math.pi,13)],.18,"aw",5,False) for u in np.linspace(-wm/2+2.4,wm/2-2.4,7)]
    else:
        for i in range(5): u=-wm/2+2.2+(wm-4.4)*i/4; tube(b,[(u,5.0,.1),(u+.4,2.4,1.5),(u+.6,-1.4,1.9),(u+.2,-5.2,.5)],[.2,.42,.42,.2],"aw",7); b.box((wm-4.4)/4-1.2,6.6,0,.35,"aglass","aglass",cx=u+(wm-4.4)/8,cy=0) if i<4 else None
    b.T=None; sx,sy=gp(fm,6.0)
    if nm: ww=len(nm)*lh*.76+1.4; sx,sy=gp(fm,6.0); b2=B(sx,sy,yw); b2.box(ww,.5,H_+.5,H_+lh+1.5,"agd","agd"); b2.box(ww+.3,.4,H_+.34,H_+.52,col_,col_); [b2.box(.3,1.4,H_,H_+lh+1.2,"aw","aw",cx=s*ww*.38,cy=.8) for s in (-1,1)]; b2.names=["aw" if q_=="trim" else q_ for q_ in b2.names]; b2.done("msign"); a_=math.radians(yw); letter(nm,sx+.34*math.sin(a_),-sy-.34*math.cos(a_),H_+.95,lh,a_,"tankl" if col_ in ("aglow2","tankl") else col_,d=.12)
    b.names=["aw" if q_=="trim" else q_ for q_ in b.names]; b.done("mall"); MPOS[nm]=(round(sx,1),round(sy,1)); f0=f1
solid.append(band_(0,1,5.9,20.2)); print("mall",MPOS,"length",round(GALL.length))
b=B(); prof=lambda s:(-4.5+10.8*s,.15+8.35*math.sin(s*math.pi/2)**.72); nS=9
GS=6; nS=6
for k in range(0,nG,GS):
    for j in range(nS): (o0,z0),(o1,z1)=prof(j/nS),prof((j+1)/nS); f=[gw3(k/nG,o0,z0),gw3((k+GS)/nG,o0,z0),gw3((k+GS)/nG,o1,z1),gw3(k/nG,o1,z1)]; b.face(f,"gclr")
b.done("mallglass"); b=B()
for k in range(0,nG+1,GS): tube(b,[gw3(k/nG,*prof(s)) for s in np.linspace(0,1,15)],[.34-.12*s for s in np.linspace(0,1,15)],"aw",7)
for s_,m_,r_ in ((.0,"aw",.34),(.52,"aw",.13),(1.0,"aw",.3)): tube(b,[(lambda q:gw3(k/nG,q[0],q[1]))(prof(s_)) for k in range(nG+1)],r_,m_,6)
[tube(b,[gw3(k/nG,o_,.1) for k in range(nG+1)],.16,m_,4) for o_,m_ in ((-3.2,"aglow"),(3.0,"aglow"),(4.4,"nebv"))]
tube(b,[gw3(k/nG,-4.9,.35) for k in range(nG+1)],.13,"aglow",5); tube(b,[gw3(k/nG,6.0,8.75) for k in range(nG+1)],.13,"aglow",5)
for f in (0,1):   # a tall white arch at both ends
    tube(b,[gw3(f,*(lambda q:(q[0]-.2,q[1]+.3))(prof(s))) for s in np.linspace(0,1,17)],.62,"aw",9); [tube(b,[gw3(f,o,0),gw3(f,o,prof((o+4.5)/10.8)[1])],.2,"aw",6) for o in (-1.6,3.4)]
for k in range(5,nG-3,9):   # round planters with little palms down the middle, and people walking through
    x_,y_=gp(k/nG,.6); b.cyl(1.0,0,.6,"aw","leaf0",cx=x_,cy=-y_,n=14); b.cyl(.12,.6,2.6,"trunk" if "trunk" in MATS else "wood",cx=x_,cy=-y_,n=5); [tube(b,[(x_,-y_,2.6),(x_+.7*math.cos(a),-y_+.7*math.sin(a),2.95),(x_+1.4*math.cos(a),-y_+1.4*math.sin(a),2.3)],[.05,.22,.03],"leaf1" if j%2 else "leaf0",4) for j,a in enumerate(np.arange(0,6.2,.785))]
for _ in range(40): x_,y_=gp(AQ.random(),AQ.choice((-2.8,-1.8,2.4,3.6,4.6))+AQ.uniform(-.4,.4)); b.cyl(.22,0,1.1,AQ.choice(("blue","red","white","yellow","green","orange","teal")),cx=x_,cy=-y_,n=6); ball(b,x_,-y_,1.32,.19,.19,.22,AQ.choice(("peach","woodd","sandy")),6,4)
b.done("mallribs"); WCOV=GALL.buffer(8.6)
# ── Nebula Floats: a purple float shop with a giant slushie on the roof
nx_,ny_=NEB; b=B(nx_,ny_); b.cyl(8.0,0,.5,"nebd","neb3",n=44); b.cyl(6.9,.5,4.5,"neb1","neb1",n=44); [b.box(2.5,.3,1.3,3.5,"nebg" if k%2 else "tankl","nebg",cx=6.9*math.sin(a),cy=-6.9*math.cos(a)) if False else None for k,a in ()]
for k in range(12):   # serving windows all around
    a=k*.5236; b.T=move(0,0,0,math.degrees(a)); b.box(2.3,.24,1.5,3.5,"nebg" if k%2 else "tankl","neb3",cy=-6.85); b.box(2.6,.8,1.2,1.4,"neb3","neb3",cy=-7.2); b.T=None
b.cyl(8.9,4.4,5.0,"neb2","neb2",n=48,r1=8.6); ring(b,0,0,4.7,8.85,.2,"nebg",n=56,m=5); b.cyl(8.2,5.0,5.5,"neb3","neb1",n=44,r1=7.6); b.dome(6.4,5.5,1.5,"neb2",n=40,k=5); ring(b,0,0,5.6,6.5,.13,"nebv",n=44,m=5)
for k in range(9): a=k*.698+.3; r_=5.0; z_=6.4; [b.face([(r_*math.cos(a)+q*.55*math.cos(t),r_*math.sin(a)+q*.55*math.sin(t),z_+.2) for q,t in [((1 if j%2==0 else .45),j*.6283) for j in range(10)]],"goldh" if "goldh" in MATS else "yellow")]   # little stars on the roof
for j in range(18):   # the cup, filled with swirls of purple, blue and pink slush
    t=j/18; z0=6.7+9.0*t; r0,r1=2.25+1.25*t,2.25+1.25*(j+1)/18; b.cyl(r0-.16,z0,z0+.5,("neb1","neb2","nebb","nebb","neb2","nebp")[j%6],("neb2",)*1 and "neb2",n=30,r1=r1-.16)
b.cyl(2.3,6.6,15.9,"cupc","cupc",n=34,r1=3.62); b.cyl(3.85,15.8,16.4,"white","white",n=36); ring(b,0,0,16.1,3.85,.16,"nebg",n=36,m=5)
for j in range(8): t=j/7; ring(b,0,0,16.6+t*2.7,2.7*(1-t)**.8+.12,.72*(1-t*.55),("neb3","nebp","nebb")[j%3],n=26,m=8)
for j in range(9): z0=14.5+j*.95; q=lambda z:(.9+(z-14.5)*.18,.5); stick(b,(*q(z0),z0),(*q(z0+.95),z0+.95),.36,"white" if j%2 else "nebp",9)
b.names=["neb3" if q=="trim" else q for q in b.names]; b.done("nebula"); b=B(nx_,ny_-0); b.box(12.6,.4,5.2,7.5,"nebd","nebd",cy=-8.5); b.box(12.9,.34,5.0,5.2,"nebg","nebg",cy=-8.5); b.done("nsign"); letter("NEBULA FLOATS",nx_,-ny_-8.8,5.7,1.18,0,"nebg",d=.14); solid.append(Point(nx_,ny_).buffer(9.4))
b=B()
for x_,y_ in ((433,210.5),(438.6,215.6),(446,217.4),(454,214.4),(458.6,207.6)): b.cyl(.7,.78,.88,"white","neb3",cx=x_,cy=-y_,n=12); b.cyl(.08,0,2.6,"white",cx=x_,cy=-y_,n=5); b.cyl(1.7,2.4,3.1,"neb2" if int(x_)%2 else "nebp","neb2",cx=x_,cy=-y_,n=10,r1=.1); [b.cyl(.24,0,.5,"neb3",cx=x_+1.1*math.cos(a),cy=-y_+1.1*math.sin(a),n=6) for a in (0,1.57,3.14,4.71)]
b.done("ntables")
# Abyssal Station Supply: attached to the end of the front hall, where the exit lets you out
x,y,w,d=SHOPA; b=B(x,y); b.box(w,d-1,0,5.0,"aw","awd"); vault(b,w,d,5.0,3.4,"aw","awd",axis="x",n=14,over=.3); [tube(b,[(u,-(d/2+.4)*math.cos(t),5.1+3.55*math.sin(t)) for t in np.linspace(0,math.pi,13)],.2,"agr",5,False) for u in np.linspace(-w/2,w/2,8)]; b.box(w*.8,1.8,8.2,8.6,"aglow","aglow"); b.box(w-3,.3,.3,4.2,"tankl","tankl",cy=-d/2+.3); [b.box(.3,.5,.2,4.8,"aw","aw",cx=u,cy=-d/2+.2) for u in np.linspace(-w/2+1.2,w/2-1.2,9)]; b.box(w-6,.4,4.6,6.4,"agd","agd",cy=-d/2-.2); b.box(w-5.8,.34,4.45,4.62,"aglow","aglow",cy=-d/2-.2); b.names=["aw" if q=="trim" else q for q in b.names]; b.done("supplya"); letter("ABYSSAL STATION SUPPLY",x,-y-d/2-.46,4.92,1.3,0,"tankl",d=.12); solid.append(sbox(x-w/2-1,y-d/2-1,x+w/2+1,y+d/2+.9))
# ── a little submarine tied up in the river
def sub(x,y,yaw,s=1.0):
    b=B(x,y,yaw,WL); b.T=move(0,0,.4,0,0,0,s); ball(b,0,0,0,5.4,1.9,1.7,"rafty" if "rafty" in MATS else "yellow",26,14); b.cyl(1.0,1.2,2.9,"rafty" if "rafty" in MATS else "yellow","agd",cx=-.4,n=14); ring(b,-.4,0,2.8,1.0,.12,"aw",n=14,m=5); [ball(b,u,-1.72,.3,.46,.2,.46,"aglass",9,6) for u in (-2.6,0,2.4)]; ball(b,4.6,0,.2,1.1,1.0,1.0,"aglass",12,8); ring(b,-5.4,0,0,1.0,.14,"agd",axis="x",n=14,m=5); b.T=None; b.done("sub")
sub(322,146,-72); sub(318,178,-52,.8) if False else None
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
# ── the water taxi terminal: six docks, two waiting halls under white shells that look like waves, and a tall one in the middle
b=B(); pier=U([TERM.intersection(sbox(270,-70,420,-23))]+FING); block(b,pier,-.6,.35,"aw","awd"); [b.cyl(.5,-3,.0,"agr",cx=x,cy=-y,n=8) for x in range(286,404,7) for y in (-45.6,)]; [b.cyl(.36,-3,1.5,"aw","aglow",cx=q.centroid.x+s*1.7,cy=-y,n=8) for q in FING for s in (-1,1) for y in (-59.6,-54,-49)]; [b.box(.5,13,.35,.5,"aglow","aglow",cx=q.centroid.x,cy=52.5) for q in FING]; b.done("pier")
_e=[(285,-45)]+[v for q in FING for v in ((q.bounds[0],-45),(q.bounds[2],-45))]+[(403,-45)]; [railg([_e[k],_e[k+1]],.35) for k in range(0,len(_e),2) if _e[k+1][0]-_e[k][0]>2]; [railg([(x,-44.4),(x,-24.6)],.35) for x in (284.6,403.4)]
def shell(x,y,w,d,h0,h1):   # a white shell, tall and open at the front, low at the back
    b=B(x,y); nu,nv=22,10; P=lambda i,j:(lambda u,v:(u*w/2*(1-.10*v),-d/2+d*v,h0+(h1-h0)*max(0,1-abs(u)**2.3)**.62*(1-.62*v**1.4)))(-1+2*i/nu,j/nv)
    for i in range(nu):
        for j in range(nv): f=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]; b.face(f,"aw" if i not in (7,14) else "awd",True); b.face([(p[0],p[1],p[2]-.3) for p in f][::-1],"awd",True)
    e=[P(i,0) for i in range(nu+1)]; tube(b,[(p[0],p[1]-.1,p[2]-.1) for p in e],.38,"aw",8,False); tube(b,[(p[0],p[1]-.5,p[2]-.1) for p in e],.13,"aglow",5,False); [tube(b,[P(i,j) for j in range(nv+1)],.16,"aw",5,False) for i in (4,11,18)]; tube(b,[(P(i,nv)[0],P(i,nv)[1]+.1,P(i,nv)[2]) for i in range(nu+1)],.26,"aw",6,False)
    for s in (-1,1): [b.cyl(.34,.35,h0+.2,"aw",cx=s*(w/2-.4)*(1-.1*(v+d/2)/d),cy=v,n=9) for v in (-d/2+.4,0,d/2-.6)]
    b.box(w*.72,.3,.4,3.6,"tankl","tankl",cy=d/2-1.6); [b.box(2.6,.9,.35,.95,"agr","aw",cx=u,cy=v) for u in np.arange(-w/2+2.6,w/2-2,3.6) for v in (-2.4,.6)]; b.done("shell"); solid.append(sbox(x-w/2,y-d/2,x+w/2,y+d/2))
for x,w,h1 in ((292.5,13.5,7.4),(306.5,14.5,8.8),(321.5,15.5,10.2),(366.5,15.5,10.2),(381.5,14.5,8.8),(395.5,13.5,7.4)): shell(x,-37.4,w,12.5,3.7,h1)
shell(344,-36.6,29,14.5,4.6,15.4); b=B(344,-30.0); b.box(15.4,.4,6.1,8.9,"agd","agd"); b.box(15.7,.34,5.9,6.12,"aglow","aglow"); [stick(b,(s*6,0,8.8),(s*5,-.2,13.0),.12,"aw",5) for s in (-1,1)]; b.done("taxisign"); letter("WATER TAXI",344,29.7,6.6,1.65,0,"tankl",d=.16)
[boat(*q) for q in ((296.6,-53,90,.92,"white","teal"),(305.6,-52.4,-90,.92,"white","navy"),(318.4,-53,90,.92,"white","orange"),(327.6,-52.6,90,.92,"white","teal"),(360.4,-53,-90,.92,"white","navy"),(369.6,-52.6,90,.92,"white","teal"),(382.4,-53,90,.92,"white","orange"),(391.4,-52.4,-90,.92,"white","navy"))]; solid.append(U(FING+[TERM]))
b=B(); [(b.cyl(1.5,0,.55,"aw","agd",cx=x,cy=-y,n=18),ring(b,x,-y,.2,1.5,.1,"aglow",n=18,m=4),b.cyl(1.0,.55,1.1,"leaf2","leaf0",cx=x,cy=-y,n=9)) for x,y in ((330,-22),(358,-22),(322,-23),(366,-23),(337,18),(351,18))]; b.done("tplant")
# ── the landing pad, with a survey ship on it: it scoops up water from other planets and brings it home
x,y=PAD; b=B(x,y); [b.box(.9,.9,.1,.5,"orn","orn",cx=15.4*math.cos(a),cy=13.4*math.sin(a)) for a in np.arange(0,6.2,.5236)]; T0=move(0,.4,3.4,204,0,0,.94); b.T=T0
nu,nv=30,12; prof=[(-10.5,1.5,1.1),(-9.4,2.5,1.7),(-6,3.3,2.2),(-1,3.6,2.4),(4,3.1,2.1),(8,2.2,1.5),(11,1.1,.8),(12.6,.1,.1)]
for (x0_,w0,h0),(x1_,w1,h1) in zip(prof,prof[1:]):
    for i in range(nu): a0,a1=6.28318*i/nu,6.28318*(i+1)/nu; f=lambda X,w_,h_,q_:(X,w_*math.cos(q_),h_*math.sin(q_)*(1 if math.sin(q_)>0 else .7)); b.face([f(x0_,w0,h0,a0),f(x1_,w1,h1,a0),f(x1_,w1,h1,a1),f(x0_,w0,h0,a1)],"awd" if i%6==0 else "aw",True)
b.face([(-10.5,1.5*math.cos(q_),1.1*math.sin(q_)) for q_ in np.linspace(0,6.283,17)[:-1]],"agd"); ball(b,5.4,0,1.35,3.0,1.6,1.25,"aglass",18,10)
for s in (-1,1):
    w_=[(3.5,s*2.8,.1),(-3.0,s*10.6,.9),(-7.6,s*11.2,1.0),(-8.6,s*2.8,.1)]; [b.face(f,"aw") for f in (w_,w_[::-1])]; u_=[(p[0],p[1],p[2]-.45) for p in w_]; [b.face(f,"agr") for f in (u_,u_[::-1])]; [b.face(f,"awd") for k in range(4) for f in ([w_[k],w_[(k+1)%4],u_[(k+1)%4],u_[k]],[u_[k],u_[(k+1)%4],w_[(k+1)%4],w_[k]])]; tube(b,[(3.2,s*3.1,.3),(-3.0,s*10.5,1.15)],.16,"aglow",5); tube(b,[(-9.8,s*5.4,.5),(-3.2,s*5.4,.5)],[1.25,1.05],"agr",16); ring(b,-9.9,s*5.4,.5,1.0,.28,"aglow",axis="x",n=18,m=6); tube(b,[(-6.6,s*5.4,2.4),(-2.8,s*5.4,2.4)],.0+.85,"tankw",14); [tube(b,[(u,s*5.4,2.4),(u+.25,s*5.4,2.4)],1.0,"aw",14) for u in (-6.7,-4.8,-3.0)]
    f=[(-5.6,s*1.0,2.1),(-9.8,s*1.6,2.0),(-11.4,s*2.2,5.8),(-9.2,s*2.0,5.6)]; [b.face(z_,"orange") for z_ in (f,f[::-1])]
[stick(b,(u,v,-1.0),(u*1.12,v*1.3,-3.2),.22,"agr",6) for u,v in ((6.6,0),(-6.4,-2.6),(-6.4,2.6))]; [b.cyl(.6,-3.35,-3.1,"agd","agd",cx=u*1.12,cy=v*1.3,n=10) for u,v in ((6.6,0),(-6.4,-2.6),(-6.4,2.6))]; b.T=None; b.done("ship3"); solid.append(ell(*PAD,16.6,14.4))
b=B(500,81.4); [b.box(.3,.3,0,3.2,"aw","aw",cx=u) for u in (-2.0,2.0)]; b.box(4.6,.34,3.0,4.3,"agd","agd"); b.box(4.7,.3,2.9,3.02,"orn","orn"); b.done("photosign"); letter("PHOTO SPOT",500,-81.62,3.3,.62,0,"tankl",d=.08); solid.append(Point(500,81.4).buffer(1.0)) if False else None
# the water garden's pools and little jets
b=B(); b.fine=True
for x,y,h in [(262,150,5.2)]+[(262+5.4*math.cos(a),150+5.4*math.sin(a),2.6) for a in np.arange(0,6.28,1.0472)]+[(251.6,141,2.2),(272.6,141,2.2),(250.6,158.4,2.2),(273.4,158.4,2.2),(344,14,3.4),(392,195.5,4.4),(388.6,195.8,2.6),(395.4,195.8,2.6)]:
    if h<.1: continue
    b.cyl(.24,-.1,.3,"aw",cx=x,cy=-y,n=7); tube(b,[(x,-y,0),(x,-y,h*.6),(x,-y,h)],[.2,.14,.05],"spw",6); [tube(b,[(x+h*.24*t*math.cos(a),-y+h*.24*t*math.sin(a),h*(.97-.25*t-.7*t**2.4)) for t in np.linspace(0,1,6)],[.05,.09,.1,.09,.07,.04],"spw",4) for a in np.arange(0,6.2,1.2566)]
b.fine=False; b.done("gjets")
# seats and lights
b=B()
for x,y in [(x,y) for x,y in ((296,96),(300,84),(242,105),(276,104),(222,106),(382,199),(402,199),(462,212),(431,212),(470,236))]:
    if abyss.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid): b.cyl(1.5,0,.55,"aw","agd",cx=x,cy=-y,n=18); ring(b,x,-y,.2,1.5,.1,"aglow",n=18,m=4); b.cyl(.7,.55,1.0,"leaf2","leaf0",cx=x,cy=-y,n=9)
ALMP=[]
for z_ in polys(abyss.buffer(-1.0)):
    for l_ in [z_.exterior]+list(z_.interiors):
        for t in np.arange(4,l_.length,17):
            p=l_.interpolate(t)
            if WCOV.contains(p) or any(q.contains(p) for q in solid) or any(math.dist(p.coords[0],q)<9 for q in ALMP) or U(BRG).buffer(1).contains(p): continue
            ALMP.append(p.coords[0]); b.cyl(.3,0,.5,"agd",cx=p.x,cy=-p.y,n=8); tube(b,[(p.x,-p.y,.4),(p.x,-p.y,3.6),(p.x+.5,-p.y,4.6),(p.x+1.3,-p.y,4.9)],[.13,.11,.1,.08],"aw",6); b.box(1.1,.3,4.75,4.9,"tankl","tankl",cx=p.x+1.4,cy=-p.y)
b.done("abits")
