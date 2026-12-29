# ═════════ the water. Few fountains now, but every one is big and drawn as one idea
# ── The Orrery Fountain: a sunken blue basin, green terraces stepping down to it, and a golden model of the planets in the middle
ox,oy=OR; ZW=-2.0
def wtex(name,R_,rings,foam,px=1500,seed=3):   # water for a round basin, painted from above: deep blue, fine orbits, a star chart, foam where the jets land
    Q=np.random.default_rng(seed); yy,xx=np.mgrid[0:px,0:px].astype(np.float32); u,v=(xx-px/2)/(px/2)*R_,(yy-px/2)/(px/2)*R_; r=np.hypot(u,v); t=np.clip(r/R_,0,1)[...,None]
    n=sum(cv2.resize(cv2.GaussianBlur(Q.random((k,k)).astype(np.float32),(0,0),1.2),(px,px),interpolation=cv2.INTER_CUBIC)*w for k,w in ((14,.5),(40,.3),(110,.2))); n=((n-n.mean())/n.std())[...,None]
    im=np.float32([26,82,186])*(1-t)+np.float32([18,58,150])*t; im=im*(1+.07*n); im+=np.float32([60,120,170])*np.exp(-((R_-r)/1.3)**2)[...,None]*.55
    A=np.arctan2(v,u); L=np.zeros((px,px),np.uint8); c=lambda a,q:(int((px/2+q/R_*px/2*math.cos(a))*16),int((px/2+q/R_*px/2*math.sin(a))*16)); s_=px/2/R_
    [cv2.circle(L,(px//2,px//2),int(q*s_),int(190*o),max(1,int(w*s_)),cv2.LINE_AA) for q,w,o in rings]; [cv2.line(L,c(k*.5236,5.8),c(k*.5236,R_-.8),110,max(1,int(.09*s_)),cv2.LINE_AA,4) for k in range(12)]
    im+=np.float32([110,150,150])*(L/255.)[...,None]
    for _ in range(420): a,q=Q.uniform(0,6.28),R_*math.sqrt(Q.uniform(.05,.97)); p=c(a,q); cv2.circle(im,(p[0]//16,p[1]//16),int(Q.choice((1,1,2,2,3))),(225,240,255),-1,cv2.LINE_AA)
    F=np.zeros((px,px),np.float32)
    for x,y,q,o in foam: p=(int(px/2+x*s_),int(px/2+y*s_)); w=int(q*s_*3)+2; y0,y1,x0,x1=max(0,p[1]-w),min(px,p[1]+w),max(0,p[0]-w),min(px,p[0]+w); d=np.hypot(xx[y0:y1,x0:x1]-p[0],yy[y0:y1,x0:x1]-p[1])/s_; F[y0:y1,x0:x1]=np.maximum(F[y0:y1,x0:x1],o*np.exp(-(d/q)**2)*(1+.35*n[y0:y1,x0:x1,0])); F[y0:y1,x0:x1]=np.maximum(F[y0:y1,x0:x1],o*.5*np.exp(-((d-q*1.9)/.12)**2))
    F=np.clip(F,0,1)[...,None]; im=im*(1-F)+np.float32([244,250,255])*F; cv2.imwrite(f"/tmp/{name}.png",np.clip(im,0,255).astype(np.uint8)[...,::-1]); return f"/tmp/{name}.png"
def wdisc(x,y,R_,z,path):
    n=96; P_=[(R_*math.cos(6.2832*i/n),R_*math.sin(6.2832*i/n)) for i in range(n)]; me=bpy.data.meshes.new("w"); me.from_pydata([(p[0],p[1],0) for p in P_],[],[tuple(range(n))]); uv=me.uv_layers.new(); [setattr(uv.data[i],"uv",(.5+P_[i][0]/R_/2,.5+P_[i][1]/R_/2)) for i in range(n)]
    m=bpy.data.materials.new("w"); m.use_nodes=True; N=m.node_tree.nodes; K_=m.node_tree.links; b=N["Principled BSDF"]; t=N.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(path); K_.new(t.outputs[0],b.inputs["Base Color"]); K_.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.16; b.inputs["Roughness"].default_value=.2; b.inputs["Specular IOR Level"].default_value=.35; me.materials.append(m); o=bpy.data.objects.new("w",me); o.location=(x,-y,z); bpy.context.scene.collection.objects.link(o)
ptc=lambda r,a:(r*math.cos(a),r*math.sin(a)); A24=[i*6.2832/24+.1309 for i in range(24)]; A8=[i*.7854+.3927 for i in range(8)]
wdisc(ox,oy,ORB+.3,ZW,wtex("orr",ORB+.3,((7.6,.12,1),(10.8,.10,.8),(13.6,.14,1),(17.4,.10,.8)),[(*ptc(13.6,a),.6,.75) for a in A24]+[(*ptc(10.8,a),1.5,.95) for a in A8]+[(*ptc(17.4,a),.36,.6) for a in np.arange(0,6.28,.2618)]))
cir=lambda r:Point(ox,oy).buffer(r,64); PVA=[math.radians(a) for a in (45,135,225,315)]; PVC=[(ox+30.0*math.cos(a),oy+30.0*math.sin(a)) for a in PVA]; gaps=U([sbox(ox-4.2,oy-40,ox+4.2,oy+40),sbox(ox-40,oy-4.2,ox+40,oy+4.2)]); PVB=U([Point(p).buffer(4.7) for p in PVC])
b=B(); block(b,cir(22.3).difference(cir(ORB)),-3.4,-1.45,"lime2","trimw"); ring(b,ox,-oy,-1.42,ORB+.35,.11,"cgold",n=110,m=5); block(b,cir(25.2).difference(cir(22.3)),-3.4,-1.95,"lime2","lime1")
for k in range(5):
    r0,r1=25.2+2*k,27.2+2*k; zt=-1.95+.39*(k+1); sec=lambda a,c:cir(c).difference(cir(a)).difference(U([gaps,PVB])); block(b,sec(r0,r0+.62),-3.4,zt+.02,"lime2","trimw"); block(b,sec(r0+.6,r1+.02),-3.4,zt,"lime2","grsT")
    for q in range(3): ra,rb=r0+q*.667,r0+(q+1)*.667; block(b,cir(rb+.02).difference(cir(ra)).intersection(gaps),-3.4,-1.95+.13*(3*k+q+1),"lime2","trimw" if q else "lime1")
block(b,cir(ORT+2.2).difference(cir(ORT-.02)),-1.2,.03,"lime2","lime1"); block(b,PVB.intersection(cir(ORT+.2)),-3.4,.03,"lime2","trimw")
for a in np.arange(0,6.2,math.pi/2):   # gold rails beside the four stairs
    for s in (-1,1): c_,s_=math.cos(a),math.sin(a); L_=[(ox+r*c_-s*4.2*s_,-(oy+r*s_+s*4.2*c_),-1.95+1.95*(r-25.2)/10) for r in np.linspace(25.4,35.2,6)]; tube(b,[(x,y,z+1.05) for x,y,z in L_],.08,"cgold",5,False); [b.cyl(.05,z,z+1.05,"trimw",cx=x,cy=y,n=5) for x,y,z in L_]
b.done("terraces"); solid.append(cir(ORT))
for p in PVC: pavil(*p,3.7,3.3,.02,True)
b=B(ox,oy,0,ZW)   # the middle: three round steps of white stone with water running over them, then the model
for r,z0,z1 in ((5.6,-.3,.75),(4.1,.7,1.7),(2.7,1.6,2.7)): b.cyl(r,z0,z1,"trimw","trimw",n=44); b.cyl(r-.45,z1,z1+.04,"cpool2","cpool2",n=44); ring(b,0,0,z1+.02,r-.2,.1,"cgold",n=60,m=5)
for r,z1,r2,z2 in ((5.6,.8,5.9,.03),(4.1,1.75,4.5,.8),(2.7,2.75,3.1,1.75)): q=J_(b); [q.face([((r+.02)*math.cos(a),(r+.02)*math.sin(a),z1),((r+.02)*math.cos(a+.105),(r+.02)*math.sin(a+.105),z1),(r2*math.cos(a+.105),r2*math.sin(a+.105),z2),(r2*math.cos(a),r2*math.sin(a),z2)],("spray","mist","jet","mist")[i%4]) for i,a in enumerate(np.linspace(0,6.2832,60,endpoint=False))]
b.cyl(1.3,2.7,5.2,"trimw","cgold",n=20,r1=.62); b.cyl(.34,5.2,8.2,"cgold","cgold",n=12); ball(b,0,0,9.0,2.1,2.1,2.1,"goldh",26,18); [tube(b,[(2.0*math.cos(a),2.0*math.sin(a),9.0),((3.3 if i%2==0 else 2.75)*math.cos(a),(3.3 if i%2==0 else 2.75)*math.sin(a),9.0)],[.3,.02],"cgold",5) for i,a in enumerate(np.linspace(0,6.2832,16,endpoint=False))]
b.fine=True
for r_,z_,ro,pi_,PL in ((3.9,8.9,3,-2,((38,.62,"cor",None),)),(5.5,8.7,-3,2,((205,.85,"bdo2",None),(322,.5,"cst3",None))),(7.3,8.5,3,3,((118,1.3,"cviol","cgold"),(275,.7,"cred2",None),(12,.95,"cteal","trimw")))):
    b.T=move(0,0,z_,0,pi_,ro); ring(b,0,0,0,r_,.17,"cgold",n=90,m=6); [tube(b,[(1.5*math.cos(a),1.5*math.sin(a),0),(r_*math.cos(a),r_*math.sin(a),0)],.09,"cgold",5,False) for a in [math.radians(p[0]) for p in PL]]; [sphere_(b,r_*math.cos(math.radians(a)),r_*math.sin(math.radians(a)),q*.6,q,m_,rg) for a,q,m_,rg in PL]; b.T=None
b.fine=False
for a in A24: bow(b,*ptc(20.3,a),*ptc(13.6,a),4.6,.24,.3,.05,14)
for a in A8: plume(b,*ptc(10.8,a),8.4,.5,.05)
for a in np.arange(0,6.28,.2618): plume(b,*ptc(17.4,a),1.6,.2,.05)
b.done("orrery")
for i in range(16):
    a=i*.3927+.19635; x,y=ox+37.2*math.cos(a),oy+37.2*math.sin(a); mlamp(x,y,0,4.4)
b=B()
for i in range(32):
    a=i*.19635+.098; 
    if min(abs((math.degrees(a)-q+180)%360-180) for q in (0,90,180,270))<10: continue
    cbench(b,ox+36.4*math.cos(a+.05),oy+36.4*math.sin(a+.05),math.degrees(math.atan2(-math.cos(a+.05),-math.sin(a+.05))),2.6)
b.done("benches")
b=B(); Q9=random.Random(8)   # people sitting on the grass steps
for _ in range(150):
    k=Q9.randrange(5); a=Q9.uniform(0,6.28); r=25.9+2*k+Q9.uniform(0,1); x,y=ox+r*math.cos(a),oy+r*math.sin(a)
    if gaps.contains(Point(x,y)) or PVB.contains(Point(x,y)): continue
    z=-1.95+.39*(k+1); b.cyl(.24,z,z+.75,Q9.choice(("blue","red","white","yellow","green","orange","teal")),cx=x,cy=-y,n=6); ball(b,x,-y,z+.95,.19,.19,.22,Q9.choice(("peach","woodd","sandy")),6,4)
b.done("sit")
# ── the pool Eclipse stands in: one clean curve of jets in front of the glass, arcs reaching back toward the windows, two tall plumes out in the water
ex,ey=EC; b=B(); [curb(b,p.difference(U([ECT.buffer(1),sbox(90,176,101,190)])) if 0 else p,.9,.5,"trimw","lime2") for p in (EP1,EP2)]
inp=lambda x,y,d=.8:EP1.buffer(-d).contains(Point(x,y))
for i in range(60):
    a=i*6.2832/60; c_,s_=math.cos(a),math.sin(a); x,y=ex+(ECR+2.6)*c_,ey+(ECR+2.6)*s_
    if inp(x,y) and math.cos(a+math.pi)<.72: plume(b,x,y,3.4+.8*math.sin(i*1.05),.27)
    x,y,u,v=ex+(ECR+13.6)*c_,ey+(ECR+13.6)*s_,ex+(ECR+5.6)*c_,ey+(ECR+5.6)*s_
    if i%2==0 and inp(x,y,1.2) and inp(u,v,1.2): bow(b,x,y,u,v,4.4,.2)
[plume(b,x,y,h,.5) for x,y,h in ((137.6,178.6,7.0),(144.4,166.2,5.4))]
for i in range(16): a=i*.3927; bow(b,88.6+13.6*math.cos(a),197.4+13.6*math.sin(a),88.6+6.4*math.cos(a),197.4+6.4*math.sin(a),3.0,.15)
plume(b,88.6,197.4,7.6,.55); [plume(b,88.6+3.4*math.cos(a),197.4+3.4*math.sin(a),2.6,.2) for a in np.arange(0,6.2,1.0472)]
# the low wall where the first pool spills into the second
def weir(b,x,y,w,yaw,h=.55): T0=getattr(b,"T",None); b.T=move(x,-y,0,yaw); b.box(w,1.2,-.3,h,"lime2","cpool2"); q=J_(b); q.T=b.T; [q.face([(-w/2+w*i/n_,-.62,h),(-w/2+w*(i+1)/n_,-.62,h),(-w/2+w*(i+1)/n_,-1.15,.06),(-w/2+w*i/n_,-1.15,.06)],("jet","spray","mist","spray")[i%4]) for n_ in (int(w*2.6),) for i in range(n_)]; [q.cyl(.55,.05,.1,"mist","mist",cx=u,cy=-1.7,n=10) for u in np.linspace(-w/2+.4,w/2-.4,max(3,int(w/1.1)))]; b.T=T0; q.T=T0
weir(b,98.6,184.4,8.4,-40); b.done("ecpool"); solid+=[EP1.buffer(.9),EP2.buffer(.9)]
# ── the Planet Pools: three round pools in a chain, small to large, each one spilling into the next
b=B()
for i,(x,y,r) in enumerate(PLP):
    q=Point(x,y).buffer(r,64); curb(b,q.difference(U([Point(u,v).buffer(s+.4) for k,(u,v,s) in enumerate(PLP) if k!=i])) if 0 else q,.8,.5,"trimw","lime2"); n_=(10,16,22)[i]
    for k in range(n_): a=6.2832*k/n_; bow(b,x+(r-1.1)*math.cos(a),y+(r-1.1)*math.sin(a),x+r*.44*math.cos(a),y+r*.44*math.sin(a),(1.8,2.8,3.6)[i],(.12,.14,.16)[i])
    plume(b,x,y,(4.2,6.4,8.6)[i],(.34,.48,.62)[i]); [plume(b,x+r*.24*math.cos(a),y+r*.24*math.sin(a),(1.4,2.4,3.4)[i],.2) for a in np.arange(.2,6.3,1.0472)] if i else None
    solid.append(q.buffer(.8))
for (x,y,r),(u,v,s) in zip(PLP,PLP[1:]): d=math.dist((x,y),(u,v)); t=r/(r+s); weir(b,x+(u-x)*t,y+(v-y)*t,(6.4,8.6)[1 if r>10 else 0],math.degrees(math.atan2(-(v-y),u-x))+90)
b.done("planets")
# ── the crescent in the walled garden: low and quiet
gx,gy=GEC[:2]; b=B(); curb(b,CRES,.6,.5,"trimw","lime2"); ball(b,gx+4.6,-(gy-1.4),1.6,1.6,1.6,1.6,"moonp",18,12); b.cyl(1.0,0,.3,"trimw","trimw",cx=gx+4.6,cy=-(gy-1.4),n=18); b.done("crescent"); solid+=[CRES.buffer(.6),Point(gx+4.6,gy-1.4).buffer(1.2)]
# ── the splash star: jets right out of the ground, for running through
b=B(); [plume(b,sx_+q*math.cos(a),sy_+q*math.sin(a),h,.17,.05) for q,n_,h in ((7.0,16,1.8),(4.4,8,2.8)) for a in np.linspace(0,6.2832,n_,endpoint=False)]; plume(b,sx_,sy_,4.6,.32,.05); b.done("popjets")
# where the river starts: three little pools up in the rocks, each one pouring into the next
b=B()
for k in range(26): x=374+CQ.uniform(-10,10); ball(b,x,-(126+.04*(x-374)**2+CQ.uniform(-1.5,1.5)),.4,CQ.uniform(1.1,2.3),CQ.uniform(.9,1.6),CQ.uniform(1.0,2.4),CQ.choice(("rka","rkc","rkb","moss")),8,5)
for (x,y,rx,ry,z),(lx,ly,lz) in zip(((371.6,116.2,4.6,2.7,3.6),(375.6,121.8,5.4,2.9,2.3),(373.2,127.6,6.0,3.0,1.0)),((373.6,119.2,2.3),(374.4,124.8,1.0),(373.4,131.6,WL))):
    block(b,ell(x,y,rx+.7,ry+.6),-.3,z-.12,"rkb","rka"); b.cyl(1,z-.1,z,"rka","cpool2",cx=x,cy=-y,n=4) if 0 else plate(b,ell(x,y,rx,ry),z,"cpool2")
    for a in np.arange(0,6.28,.36):
        if abs((a-math.pi/2+math.pi)%6.283-math.pi)>.52: r=CQ.uniform(.6,1.25); ball(b,x+(rx+.5)*math.cos(a),-(y+(ry+.4)*math.sin(a)),z-.25,r,r*.8,r*.75,CQ.choice(("rka","rkc","rkb","moss")),7,5)
    wd=rx*.95; n=18
    for i in range(n):
        u0,u1=x-wd/2+wd*i/n,x-wd/2+wd*(i+1)/n; yl=y+ry*.93; J_(b).face([(u0,-ly-.1*math.sin(i*1.7),lz),(u1,-ly-.1*math.sin(i*1.7),lz),(u1,-yl,z+.05),(u0,-yl,z+.05)],("jet","gls2","jet","cpool2","jet","gls0")[(i*7+int(x))%6])
    [ball(J_(b),x-wd/2+wd*CQ.random(),-ly-CQ.uniform(-.1,.7),lz+.05,CQ.uniform(.25,.5),CQ.uniform(.2,.4),.16,"foamw",7,3) for _ in range(16)]
b.done("spring"); solid.append(ell(373.4,122,8.6,9.6))
