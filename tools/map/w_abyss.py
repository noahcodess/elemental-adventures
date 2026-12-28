# ═════════ Abyssal Point: a research station that runs on water. Pressure Point plays in the round theater in the lagoon, under a roof of stars. Hydro Protocol has its own big building on the edge of the park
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
hx1,hy1,hw,hd=HYDRO; b=B(hx1,hy1); sq=lambda a_,c_,m_=72,e_=.42:[(a_*math.copysign(abs(math.cos(t_))**e_,math.cos(t_)),c_*math.copysign(abs(math.sin(t_))**e_,math.sin(t_))) for t_ in np.linspace(0,6.28319,m_+1)[:-1]]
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
[tube(b,[(-6.6*math.cos(t),v,16.4+3.6*math.sin(t)) for t in np.linspace(0,math.pi,13)],.34,"aw",7,False) for v in np.linspace(-30,26,8)]; b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hydrobldg"); solid.append(sbox(hx1-hw/2-1,hy1-hd/2-1,hx1+hw/2+1,hy1+hd/2+1))
# the front: a curved glass hall, a white wing that sweeps out over the plaza, and the waterfall over the doors
gx1,gy1=LOBBY; b=B(gx1,gy1); LW=64; dep=lambda u:15.5-9.0*(abs(u)/(LW/2))**2.2   # how far the hall comes forward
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
b.names=["aw" if q=="trim" else q for q in b.names]; b.done("hydrofront"); yv=-gy1+vt; b=B(gx1,gy1); [b.box(24.6,.5,13.3,16.9,"agd","agd",cx=s*18.6,cy=vt+3.0) or b.box(24.9,.4,13.1,13.35,"aglow","aglow",cx=s*18.6,cy=vt+2.95) for s in (-1,1)]; b.done("hsign")
letter("HYDRO PROTOCOL",gx1-18.6,yv+2.7,14.0,2.1,0,"tankl",d=.2); letter("MISSION RECOVERY",gx1+18.6,yv+2.7,14.15,1.75,0,"orn",d=.2); solid.append(U([sbox(gx1-LW/2-3,gy1-14,gx1+LW/2+3,gy1-1),ell(gx1,gy1-1,30,9)]))
b=B(gx1,gy1); b.cyl(1,0,.01,"aw"); b.done("n_"); fallp=ell(gx1,gy1+10.6,9.5,3.4)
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
for L_ in WALKS: lightwalk(L_)
MW=LineString([MEET.interpolate(t) for t in np.linspace(9,MEET.length-17,40)]); lightwalk(MW,11.0,5.6); WCOV=U([L_.buffer(5.4) for L_ in WALKS]+[MW.buffer(6.8)])
# the meet and greet rooms: three low round rooms that open onto the walkway
for k,(x,y,r_) in enumerate(PODS):
    p=MW.interpolate(MW.project(Point(x,y))); yw=yaw_to(x,y,p.x,p.y); b=B(x,y); b.cyl(r_+.5,0,.6,"agd","aw",n=40); b.cyl(r_,.6,4.6,"aw","awd",n=44); b.cyl(r_+.06,1.7,3.6,"aglass","aglass",n=44); [b.box(.3,.3,.6,4.6,"aw","aw",cx=(r_+.05)*math.cos(a),cy=(r_+.05)*math.sin(a)) for a in np.arange(0,6.28,.3491)]; b.cyl(r_+.7,4.6,5.3,"aw","awd",n=44); ring(b,0,0,4.95,r_+.72,.14,"aglow",n=48,m=5); b.dome(r_-.6,5.3,1.9,"awd",n=40,k=5); b.cyl(r_*.42,6.7,7.4,"aw","aglass",n=28); ring(b,0,0,7.4,r_*.42,.12,"aglow",n=28,m=5)
    T0=move(0,0,0,yw); b.T=T0; b.box(5.0,5.4,0,4.4,"aw","aw",cy=-r_-1.0); b.box(3.6,.3,.2,3.4,"tankl","tankl",cy=-r_-3.7); b.T=None
    if k==0: b.box(11.6,.4,3.7,5.6,"agd","agd",cy=-r_-.5); b.box(11.8,.34,3.55,3.72,"aglow","aglow",cy=-r_-.5)
    b.done("meetpod"); solid.append(Point(x,y).buffer(r_+.9)); (letter("MEET FATHOM",x,-y-r_-.76,4.15,1.02,0,"tankl",d=.12) if k==0 else None)
# ── Station Nine Galley: a glass dome with a white shell folded over it, tables outside. Nebula Floats: a little saucer with a swirl on top
gx_,gy_=GAL; b=B(gx_,gy_); b.cyl(13.4,0,1.0,"agr","awd",n=40); b.cyl(12.4,1.0,4.4,"aglass","aw",n=40); [b.box(.24,.24,1,4.4,"aw","aw",cx=12.5*math.cos(a),cy=12.5*math.sin(a)) for a in np.arange(0,6.28,.262)]; b.cyl(13.0,4.4,5.1,"aw","aw",n=40); ring(b,0,0,5.0,13.0,.16,"aglow",n=48,m=5); b.dome(12.2,5.1,7.6,"aglass",n=40,k=9)
for k in range(10): a=k*.62832; tube(b,[(12.4*math.cos(t)*math.cos(a),12.4*math.cos(t)*math.sin(a),5.1+7.8*math.sin(t)) for t in np.linspace(0,1.5,11)],.17,"aw",5,False)
for j in range(8):   # the shell on the far side
    for i in range(16): a0,a1=.25+i*2.64/16,.25+(i+1)*2.64/16; t0,t1=j/8*1.35,(j+1)/8*1.35; f=lambda a,t:(13.2*math.cos(t)*math.cos(a),13.2*math.cos(t)*math.sin(a),5.2+8.6*math.sin(t)); b.face([f(a0,t0),f(a1,t0),f(a1,t1),f(a0,t1)],"aw" if (i//2)%2 else "awd",True)
b.box(6,2.4,0,4.2,"aw","aw",cy=-12.4); b.box(4.6,.3,.2,3.5,"tankl","tankl",cy=-13.7); b.box(17,.4,4.3,6.1,"agd","agd",cy=-13.2); b.done("galley"); letter("STATION NINE GALLEY",gx_,-gy_-13.5,4.72,.92,0,"tankl",d=.12); solid.append(Point(gx_,gy_).buffer(14))
b=B(*NEB); b.cyl(3.4,0,1.1,"aw","awd",n=24); b.cyl(2.6,1.1,3.2,"aglass","aw",n=20); b.cyl(5.2,3.2,3.9,"aw","aw",n=30,r1=4.4); ring(b,0,0,3.3,5.1,.15,"aglow",n=30,m=5); b.dome(4.3,3.9,1.0,"awd",n=28,k=3)
for j in range(9): t=j/8; ring(b,0,0,5.0+j*.52,1.55*(1-t)+.12,.44*(1-t*.6),("chb1","fl5","chb3")[j%3] if "chb1" in MATS else "pinkl",n=18,m=7)
b.done("nebula"); solid.append(Point(*NEB).buffer(4.6)); letter("NEBULA FLOATS",NEB[0],-NEB[1]-5.0,3.32,.46,0,"aglow2",d=.08) if False else None
# Abyssal Station Supply: a long pod next to the ride, where the exit lets you out
x,y,w,d=SHOPA; b=B(x,y); b.box(w,d-1,0,5.0,"aw","awd"); vault(b,w,d,5.0,3.4,"aw","awd",axis="x",n=14,over=.3); [tube(b,[(u,-(d/2+.4)*math.cos(t),5.1+3.55*math.sin(t)) for t in np.linspace(0,math.pi,13)],.2,"agr",5,False) for u in np.linspace(-w/2,w/2,8)]; b.box(w*.8,1.8,8.2,8.6,"aglow","aglow"); b.box(w-3,.3,.3,4.2,"tankl","tankl",cy=-d/2+.3); [b.box(.3,.5,.2,4.8,"aw","aw",cx=u,cy=-d/2+.2) for u in np.linspace(-w/2+1.2,w/2-1.2,9)]; b.box(w-6,.4,4.6,6.4,"agd","agd",cy=-d/2-.2); b.box(w-5.8,.34,4.45,4.62,"aglow","aglow",cy=-d/2-.2); b.names=["aw" if q=="trim" else q for q in b.names]; b.done("supplya"); letter("ABYSSAL STATION SUPPLY",x,-y-d/2-.46,4.92,1.3,0,"tankl",d=.12); solid.append(sbox(x-w/2-1,y-d/2-1,x+w/2+1,y+d/2+.9))
# ── the research deck: Fathom the robot with two engineers, a sensor dish, and a little submarine tied up in the river
rx_,ry_=392,194; b=B(rx_,ry_); b.cyl(3.0,0,.5,"aw","agd",n=28); ring(b,0,0,.52,2.8,.12,"aglow",n=28,m=5); X=0; [b.cyl(.24,.5,1.7,"aw","agd",cx=s*.34,n=9) for s in (-1,1)]; [ball(b,s*.34,-.12,.62,.3,.42,.16,"agd",8,5) for s in (-1,1)]; b.cyl(.55,1.7,2.9,"aw","aw",n=12,r1=.72); ball(b,0,0,2.9,.74,.5,.3,"aw",12,7); [tube(b,[(s*.75,0,2.8),(s*1.05,-.1,2.1),(s*.95,-.5,1.6)],.16,"agd",7) for s in (-1,1)]; ball(b,0,0,3.65,.42,.4,.46,"aw",12,8); b.box(.6,.2,3.55,3.8,"aglow","aglow",cy=-.34); b.cyl(.24,2.1,2.5,"aglow","aglow",cx=0,cy=-.5,n=10)
[(b.cyl(.26,0,1.1,"orange",cx=u,cy=v,n=8),ball(b,u,v,1.45,.24,.24,.28,"peach",7,5),b.cyl(.28,1.55,1.75,"white",cx=u,cy=v,n=8)) for u,v in ((-3.9,-.6),(3.9,-.8))]; b.done("fathom"); solid.append(Point(rx_,ry_).buffer(4.4))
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
for x,y,h in [(262,150,5.2)]+[(262+5.4*math.cos(a),150+5.4*math.sin(a),2.6) for a in np.arange(0,6.28,1.0472)]+[(251.6,141,2.2),(272.6,141,2.2),(250.6,158.4,2.2),(273.4,158.4,2.2),(344,14,3.4),(182-2,97,.01)]:
    if h<.1: continue
    b.cyl(.24,-.1,.3,"aw",cx=x,cy=-y,n=7); tube(b,[(x,-y,0),(x,-y,h*.6),(x,-y,h)],[.2,.14,.05],"spw",6); [tube(b,[(x+h*.24*t*math.cos(a),-y+h*.24*t*math.sin(a),h*(.97-.25*t-.7*t**2.4)) for t in np.linspace(0,1,6)],[.05,.09,.1,.09,.07,.04],"spw",4) for a in np.arange(0,6.2,1.2566)]
b.fine=False; b.done("gjets")
# seats and lights
b=B()
for x,y in [(x,y) for x,y in ((296,96),(300,84),(230,104),(276,104),(166,84),(214,103),(168,103),(382,199),(402,199),(486,170),(510,170),(500,100),(500,132))]:
    if abyss.contains(Point(x,y)) and not any(q.contains(Point(x,y)) for q in solid): b.cyl(1.5,0,.55,"aw","agd",cx=x,cy=-y,n=18); ring(b,x,-y,.2,1.5,.1,"aglow",n=18,m=4); b.cyl(.7,.55,1.0,"leaf2","leaf0",cx=x,cy=-y,n=9)
ALMP=[]
for z_ in polys(abyss.buffer(-1.0)):
    for l_ in [z_.exterior]+list(z_.interiors):
        for t in np.arange(4,l_.length,17):
            p=l_.interpolate(t)
            if WCOV.contains(p) or any(q.contains(p) for q in solid) or any(math.dist(p.coords[0],q)<9 for q in ALMP) or U(BRG).buffer(1).contains(p): continue
            ALMP.append(p.coords[0]); b.cyl(.3,0,.5,"agd",cx=p.x,cy=-p.y,n=8); tube(b,[(p.x,-p.y,.4),(p.x,-p.y,3.6),(p.x+.5,-p.y,4.6),(p.x+1.3,-p.y,4.9)],[.13,.11,.1,.08],"aw",6); b.box(1.1,.3,4.75,4.9,"tankl","tankl",cx=p.x+1.4,cy=-p.y)
b.done("abits")
